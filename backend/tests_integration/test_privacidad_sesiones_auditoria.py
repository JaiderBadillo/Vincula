"""
Pruebas INTEGRADAS: API real + PostgreSQL local con la identidad restringida de la aplicación.
Simulado únicamente: Supabase Storage (en memoria) y la verificación de Google.

    python -m unittest tests_integration.test_privacidad_sesiones_auditoria -v
"""

import json
import unittest
import uuid
from datetime import timedelta
from unittest.mock import patch

from tests_integration import localdb

localdb.configure_environment()

import asyncpg  # noqa: E402
import httpx  # noqa: E402
from jose import jwt  # noqa: E402

from app.core import database  # noqa: E402
from app.core.security import create_access_token  # noqa: E402
from app.integrations.supabase_storage import SupabaseStorageService  # noqa: E402
from app.main import app  # noqa: E402
from tests_integration import fixtures  # noqa: E402

API = "/api/v1/auth"
CONFIG = f"{API}/cuenta/configuracion"


class FakeStorage:
    def __init__(self):
        self.objects, self.fail = set(), False

    async def list(self, bucket, folder):
        return [p for b, p in self.objects if b == bucket and p.startswith(folder + "/")]

    async def delete(self, bucket, path):
        if self.fail:
            return False
        self.objects.discard((bucket, path))
        return True


class IntegrationCase(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        localdb.recreate()
        database.init_engine()
        self.ids = await fixtures.seed()
        self.db = await fixtures.owner()
        self.storage = FakeStorage()
        for name, fake in (("list_documents", self.storage.list), ("delete_document", self.storage.delete)):
            patcher = patch.object(SupabaseStorageService, name, new=staticmethod(fake))
            patcher.start()
            self.addCleanup(patcher.stop)

    async def asyncTearDown(self):
        await self.db.close()
        await database.engine.dispose()

    def client(self, ip="203.0.113.7"):
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://vincula.test",
                                 headers={"x-forwarded-for": ip})

    async def login(self, client, who):
        res = await client.post(f"{API}/login", json={"correo": f"{who}@prueba.example.com", "password": fixtures.PASSWORD})
        self.assertEqual(res.status_code, 200, res.text)
        client.headers["authorization"] = f"Bearer {res.json()['access_token']}"
        return res

    async def count(self, sql, *args):
        return await self.db.fetchval(sql, *args)


class Supresion(IntegrationCase):
    async def delete(self, client):
        return await client.post(f"{CONFIG}/eliminar-cuenta",
                                 json={"contrasena_actual": fixtures.PASSWORD, "confirmacion": "ELIMINAR"})

    async def test_reclutador_con_una_vacante_y_dos_candidatos(self):
        ids = self.ids
        async with self.client() as c:
            await self.login(c, "u_reclutador")
            res = await self.delete(c)
            self.assertEqual(res.status_code, 200, res.text)
            self.assertEqual((await c.get(f"{CONFIG}")).status_code, 401, "la sesión debe quedar revocada")
            self.assertEqual((await c.post(f"{API}/refresh")).status_code, 401)
        vacancy = await self.db.fetchrow("SELECT id_reclutador_responsable, estado::text FROM vacantes WHERE id=$1", ids["vacante"])
        self.assertEqual((vacancy["id_reclutador_responsable"], vacancy["estado"]), (ids["rec_admin"], "abierta"))
        self.assertEqual(await self.count("SELECT count(*) FROM postulaciones WHERE id_vacante=$1", ids["vacante"]), 2)
        self.assertEqual(await self.count("SELECT count(*) FROM historial_fases_postulacion WHERE cambiado_por_usuario=$1", ids["u_reclutador"]), 2)
        self.assertEqual(await self.count("SELECT count(*) FROM notas_reclutador_postulacion"), 2)
        self.assertEqual(await self.count("SELECT count(*) FROM bitacora_actividad_empresa WHERE id_usuario=$1", ids["u_reclutador"]), 1)
        user = await self.db.fetchrow("SELECT correo_electronico, estado::text, google_sub FROM usuarios WHERE id=$1", ids["u_reclutador"])
        self.assertTrue(user["correo_electronico"].endswith("@suprimido.example.com"))
        self.assertEqual((user["estado"], user["google_sub"]), ("inactivo", None))
        member = await self.db.fetchrow("SELECT nombre_completo, correo_corporativo, telefono FROM reclutadores_empresa WHERE id=$1", ids["rec"])
        self.assertEqual(member["nombre_completo"], "Cuenta suprimida")
        self.assertNotIn("rec@prueba.example.com", member["correo_corporativo"])
        self.assertEqual(await self.count("SELECT count(*) FROM notificaciones WHERE id_usuario=$1", ids["u_reclutador"]), 0)
        request = await self.db.fetchrow("SELECT * FROM solicitudes_titular WHERE id_usuario=$1 AND tipo='supresion'", ids["u_reclutador"])
        self.assertEqual(request["decision"], "aprobada")
        self.assertIsNotNone(request["ejecutado_en"])
        self.assertIsNotNone(request["cerrado_en"])
        self.assertEqual(json.loads(request["detalle"])["vacantes_reasignadas"], 1)
        self.assertEqual(await self.count("SELECT count(*) FROM registro_auditoria WHERE evento='supresion_ejecutada' AND id_usuario=$1", ids["u_reclutador"]), 1)
        async with self.client() as c:
            res = await c.post(f"{API}/login", json={"correo": "u_reclutador@prueba.example.com", "password": fixtures.PASSWORD})
            self.assertEqual(res.status_code, 401)

    async def test_egresado_borra_sus_archivos_y_no_toca_al_otro_candidato(self):
        ids = self.ids
        for letter in "ab":
            egr = ids[f"egr_{letter}"]
            self.storage.objects |= {("vincula-hojas-de-vida", f"hojas-de-vida/{egr}/h.pdf"),
                                     ("vincula-hojas-de-vida", f"hojas-de-vida/{egr}/huerfano.pdf"),
                                     ("vincula-diplomas-validados", f"diplomas/{egr}/d.pdf")}
        async with self.client() as c:
            await self.login(c, "u_egresado_a")
            res = await self.delete(c)
            self.assertEqual((res.status_code, res.json()["archivos_pendientes"]), (200, 0), res.text)
        self.assertEqual({p.split("/")[1] for _, p in self.storage.objects}, {str(ids["egr_b"])})
        self.assertEqual(await self.count("SELECT count(*) FROM egresados WHERE id=$1", ids["egr_a"]), 0)
        self.assertEqual(await self.count("SELECT count(*) FROM postulaciones WHERE id_egresado=$1", ids["egr_b"]), 1)
        self.assertEqual(await self.count("SELECT total_postulantes FROM vacantes WHERE id=$1", ids["vacante"]), 1)
        self.assertEqual(await self.count("SELECT count(*) FROM notificaciones WHERE mensaje LIKE '%Sintético A%'"), 0)

    async def test_si_storage_falla_el_tramite_queda_abierto(self):
        self.storage.fail = True
        self.storage.objects.add(("vincula-hojas-de-vida", f"hojas-de-vida/{self.ids['egr_c']}/h.pdf"))
        async with self.client() as c:
            await self.login(c, "u_egresado_c")
            res = await self.delete(c)
            self.assertGreater(res.json()["archivos_pendientes"], 0)
        request = await self.db.fetchrow("SELECT ejecutado_en, cerrado_en, detalle FROM solicitudes_titular WHERE id_usuario=$1", self.ids["u_egresado_c"])
        self.assertIsNotNone(request["ejecutado_en"])
        self.assertIsNone(request["cerrado_en"])
        self.assertTrue(json.loads(request["detalle"])["archivos_pendientes"])

    async def test_asesor_y_admin_de_empresa_se_disocian_sin_borrar_la_entidad(self):
        for who, table, key in (("u_asesor_ies", "asesores_ies", "asesor"), ("u_admin_empresa", "reclutadores_empresa", "rec_admin")):
            async with self.client() as c:
                await self.login(c, who)
                self.assertEqual((await self.delete(c)).status_code, 200)
            self.assertEqual(await self.count(f"SELECT nombre_completo FROM {table} WHERE id=$1", self.ids[key]), "Cuenta suprimida")
        self.assertEqual(await self.count("SELECT count(*) FROM vacantes"), 1)
        self.assertEqual(await self.count("SELECT count(*) FROM empresas"), 1)
        detail = json.loads(await self.count("SELECT detalle FROM solicitudes_titular WHERE id_usuario=$1 AND tipo='supresion'", self.ids["u_admin_empresa"]))
        self.assertIn("sin administrador", detail["pendiente_operativo"])

    async def test_superadmin_queda_rechazado_con_constancia(self):
        async with self.client() as c:
            await self.login(c, "u_super")
            self.assertEqual((await self.delete(c)).status_code, 400)
        self.assertEqual(await self.count("SELECT decision FROM solicitudes_titular WHERE id_usuario=$1", self.ids["u_super"]), "rechazada")

    async def test_descarga_por_rol_sin_datos_ajenos(self):
        roles = ["u_egresado_a", "u_reclutador", "u_admin_empresa", "u_admin_ies", "u_asesor_ies", "u_super"]
        for who in roles:
            with self.subTest(who=who):
                async with self.client() as c:
                    await self.login(c, who)
                    res = await c.get(f"{CONFIG}/mis-datos")
                    self.assertEqual(res.status_code, 200, res.text)
                    data = res.json()
                    self.assertEqual([x["id"] for x in data["tratamiento_resumen"]], ["cuenta", "perfil", "documentos", "actividad"])
                    self.assertEqual(data["titular"]["correo"], f"{who}@prueba.example.com")
                    body = json.dumps(data, ensure_ascii=False)
                    self.assertNotIn("personal_b@prueba.example.com", body)
                    self.assertNotIn("Biografía b", body)
                    self.assertNotIn("$2b$", body)
        self.assertEqual(await self.count("SELECT count(*) FROM solicitudes_titular WHERE tipo='exportacion' AND cerrado_en IS NOT NULL"), len(roles))


class Sesiones(IntegrationCase):
    async def test_cookie_expiracion_rotacion_reutilizacion_y_salida(self):
        async with self.client() as c:
            res = await self.login(c, "u_egresado_a")
            cookie = res.headers["set-cookie"].lower()
            for flag in ("httponly", "secure", "samesite=strict", "path=/api/v1/auth"):
                self.assertIn(flag, cookie)
            claims = jwt.get_unverified_claims(res.json()["access_token"])
            self.assertEqual(claims["exp"] - claims["iat"], 900)
            self.assertNotIn("refresh", json.dumps(res.json()))
            first = c.cookies["vincula_rt"]

            expired = create_access_token({k: v for k, v in claims.items() if k not in ("iat", "exp")}, timedelta(seconds=-1))
            self.assertEqual((await c.get(f"{API}/me", headers={"authorization": f"Bearer {expired}"})).status_code, 401)

            renewed = await c.post(f"{API}/refresh")
            self.assertEqual(renewed.status_code, 200, renewed.text)
            second = c.cookies["vincula_rt"]
            self.assertNotEqual(first, second)
            self.assertEqual(renewed.json()["rol"], "egresado")

        async with self.client() as thief:  # presenta el token ya usado
            thief.cookies.set("vincula_rt", first, domain="vincula.test", path="/api/v1/auth")
            self.assertEqual((await thief.post(f"{API}/refresh")).status_code, 401)
        async with self.client() as c:
            c.cookies.set("vincula_rt", second, domain="vincula.test", path="/api/v1/auth")
            self.assertEqual((await c.post(f"{API}/refresh")).status_code, 401, "toda la familia queda revocada")
        self.assertEqual(await self.count("SELECT count(*) FROM registro_auditoria WHERE evento='refresco_reutilizado'"), 1)

        async with self.client() as c:
            res = await self.login(c, "u_egresado_a")
            token = c.cookies["vincula_rt"]
            self.assertEqual((await c.post(f"{API}/logout")).status_code, 200)
            self.assertEqual((await c.get(f"{API}/me")).status_code, 401, "el token de acceso de esa sesión también")
            c.cookies.set("vincula_rt", token, domain="vincula.test", path="/api/v1/auth")
            self.assertEqual((await c.post(f"{API}/refresh")).status_code, 401)

    async def test_suspension_impide_renovar(self):
        async with self.client() as c:
            await self.login(c, "u_egresado_b")
            await self.db.execute("UPDATE usuarios SET estado='suspendido' WHERE id=$1", self.ids["u_egresado_b"])
            self.assertEqual((await c.post(f"{API}/refresh")).status_code, 401)

    async def test_google_conserva_el_acceso_y_entrega_cookie(self):
        info = {"email": "u_egresado_a@prueba.example.com", "name": "Sintético", "sub": "google-1", "email_verified": True}
        async with self.client() as c:
            with patch("app.modules.iam.services.id_token.verify_oauth2_token", return_value=info):
                res = await c.post(f"{API}/google", json={"credential": "credencial-simulada"})
            self.assertEqual(res.status_code, 200, res.text)
            self.assertIn("httponly", res.headers["set-cookie"].lower())
            self.assertEqual((await c.post(f"{API}/refresh")).status_code, 200)


class Permisos(IntegrationCase):
    async def status(self, who, method, url, **kwargs):
        async with self.client() as c:
            if who:
                await self.login(c, who)
            return (await c.request(method, url, **kwargs)).status_code

    async def test_afinidad_exige_rol_y_pertenencia(self):
        ids, ia = self.ids, "/api/v1/ia"
        evaluate = f"{ia}/matching/evaluar/{ids['vacante']}?egresado_id={ids['egr_a']}"
        for who, expected in (("u_egresado_a", 200), ("u_egresado_b", 403), ("u_reclutador", 200), ("u_admin_empresa", 200),
                              ("u_asesor_ies", 200), ("u_otro_ies", 403), ("u_super", 200), (None, 401)):
            with self.subTest(who=who):
                self.assertEqual(await self.status(who, "GET", evaluate), expected)
        # La empresa no puede consultar a quien no se postuló con ella.
        self.assertEqual(await self.status("u_reclutador", "GET", f"{ia}/matching/evaluar/{ids['vacante']}?egresado_id={ids['egr_c']}"), 403)
        self.assertEqual(await self.status("u_egresado_b", "GET", f"{ia}/vacantes-recomendadas?egresado_id={ids['egr_a']}"), 403)
        body = {"vacante_id": str(ids["vacante"]), "egresado_id": str(ids["egr_a"])}
        self.assertEqual(await self.status("u_egresado_b", "POST", f"{ia}/matching/evaluar-candidato", json=body), 403)

    async def test_extraccion_de_pensum_ya_no_es_publica(self):
        files = {"file": ("p.pdf", b"%PDF-1.4", "application/pdf")}
        for url in ("/api/v1/ia/trazabilidad/upload-pensum-pdf", "/api/traceability/upload-pensum-pdf"):
            self.assertEqual(await self.status(None, "POST", url, files=files), 401, url)
            self.assertEqual(await self.status("u_egresado_a", "POST", url, files=files), 403, url)


class Auditoria(IntegrationCase):
    async def test_eventos_json_utc_con_ip_y_sin_secretos(self):
        async with self.client(ip="198.51.100.9") as c:
            res = await self.login(c, "u_egresado_a")
            token, cookie = res.json()["access_token"], c.cookies["vincula_rt"]
            await c.post(f"{API}/login", json={"correo": "u_egresado_a@prueba.example.com", "password": "Incorrecta-999*"})
            await c.post(f"{CONFIG}/eliminar-cuenta", json={"contrasena_actual": fixtures.PASSWORD,
                         "confirmacion": "ELIMINAR", "motivo": "mi tarjeta 4111 1111 1111 1111"})
        rows = await self.db.fetch("SELECT evento, id_usuario, ip_origen, registro FROM registro_auditoria ORDER BY id")
        events = [r["evento"] for r in rows]
        for expected in ("inicio_sesion", "inicio_sesion_fallido", "cambio_estado", "supresion_ejecutada"):
            self.assertIn(expected, events)
        for r in rows:
            record = json.loads(r["registro"])
            self.assertTrue(record["fecha"].endswith("Z") and "T" in record["fecha"])
            self.assertEqual((record["ip"], record["evento"]), ("198.51.100.9", r["evento"]))
        dump = " ".join(r["registro"] for r in rows)
        solicitud = await self.count("SELECT detalle::text FROM solicitudes_titular WHERE tipo='supresion'")
        for secret in (fixtures.PASSWORD, "Incorrecta-999*", token, cookie, "@prueba.example.com", "4111", "$2b$"):
            self.assertNotIn(secret, dump)
        self.assertNotIn("4111", solicitud)

    async def test_cambios_de_estado_de_empresa_vacante_y_postulacion_quedan_auditados(self):
        ids = self.ids
        await self.db.execute("UPDATE empresas SET estado='pendiente' WHERE id=$1", ids["empresa"])
        for kind in ("rut", "camara_comercio", "cedula_rep_legal"):
            await fixtures.insert(self.db, "documentos_empresa", id=uuid.uuid4(), id_empresa=ids["empresa"], tipo_documento=kind,
                                  nombre_archivo=f"{kind}.pdf", tamano_kb=1, archivo_cargado_por_usuario=True,
                                  url_archivo=f"https://x.supabase.co/storage/v1/object/public/vincula-documentos-auditoria/{kind}.pdf")
        async with self.client() as c:
            await self.login(c, "u_super")
            res = await c.post(f"/api/v1/admin/empresas/{ids['empresa']}/aprobar", json={})
            self.assertEqual(res.status_code, 200, res.text)
            res = await c.post(f"/api/v1/moderacion/vacantes/{ids['vacante']}/inhabilitar", json={"motivo": "Prueba sintética"})
            self.assertEqual(res.status_code, 200, res.text)
        rows = await self.db.fetch("SELECT evento, id_usuario, registro FROM registro_auditoria WHERE id_usuario=$1", ids["u_super"])
        entries = [json.loads(r["registro"]) for r in rows]
        self.assertTrue(any(e["evento"] == "cambio_estado" and e["entidad"] == "empresas" and e["nuevo"] == "aprobado" for e in entries), entries)
        self.assertIn("vacante_inhabilitada", [e["evento"] for e in entries])

    async def test_la_aplicacion_restringida_sigue_usando_tablas_con_seguridad_por_filas(self):
        async with self.client() as c:
            await self.login(c, "u_asesor_ies")
        self.assertEqual(await self.count("SELECT count(*) FROM accesos_asesor_ies WHERE id_usuario=$1", self.ids["u_asesor_ies"]), 1)

    async def test_la_identidad_de_la_aplicacion_solo_puede_agregar(self):
        app_db = await asyncpg.connect(localdb.APP_URL.replace("+asyncpg", ""))
        try:
            await app_db.execute("INSERT INTO registro_auditoria (evento, registro) VALUES ('prueba', '{}')")
            for sql in ("UPDATE registro_auditoria SET evento='otro'", "DELETE FROM registro_auditoria",
                        "TRUNCATE registro_auditoria", "ALTER TABLE registro_auditoria DISABLE TRIGGER ALL",
                        "DROP TABLE registro_auditoria"):
                with self.subTest(sql=sql), self.assertRaises(asyncpg.InsufficientPrivilegeError):
                    await app_db.execute(sql)
        finally:
            await app_db.close()
        # Defensa adicional: ni el propietario modifica filas sin retirar antes el disparador.
        for sql in ("UPDATE registro_auditoria SET evento='otro'", "DELETE FROM registro_auditoria", "TRUNCATE registro_auditoria"):
            with self.subTest(owner=sql), self.assertRaises(asyncpg.RaiseError):
                await self.db.execute(sql)


if __name__ == "__main__":
    unittest.main()
