-- ============================================================================
-- PARA REVISIÓN ANTES DE DESPLEGAR. No se ha aplicado a producción.
-- RNF-006 (auditoría inmutable), RF-002/RNF-004 (refresco rotativo), RF-035/RNF-013 (trámites del titular).
-- Aplicar con el propietario de la base (en Supabase: rol postgres). Es repetible.
-- ============================================================================
BEGIN;

-- 1. Auditoría: solo inserción. Sin claves foráneas, para no alterar el historial al disociar una cuenta.
CREATE TABLE IF NOT EXISTS registro_auditoria (
    id BIGSERIAL PRIMARY KEY,
    ocurrido_en TIMESTAMPTZ NOT NULL DEFAULT now(),
    evento VARCHAR(60) NOT NULL,
    id_usuario UUID,                 -- seudónimo; deja de identificar al titular cuando la cuenta se disocia
    ip_origen VARCHAR(45),
    registro JSONB NOT NULL          -- {"fecha": ISO 8601 UTC, "usuario", "ip", "evento", ...}
);
CREATE INDEX IF NOT EXISTS ix_registro_auditoria_fecha ON registro_auditoria (ocurrido_en DESC);
CREATE INDEX IF NOT EXISTS ix_registro_auditoria_usuario ON registro_auditoria (id_usuario, ocurrido_en DESC);

CREATE OR REPLACE FUNCTION impedir_cambios_auditoria() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    RAISE EXCEPTION 'registro_auditoria es de solo inserción';
END $$;
DROP TRIGGER IF EXISTS trg_auditoria_inmutable ON registro_auditoria;
CREATE TRIGGER trg_auditoria_inmutable BEFORE UPDATE OR DELETE ON registro_auditoria
    FOR EACH ROW EXECUTE FUNCTION impedir_cambios_auditoria();
DROP TRIGGER IF EXISTS trg_auditoria_sin_truncate ON registro_auditoria;
CREATE TRIGGER trg_auditoria_sin_truncate BEFORE TRUNCATE ON registro_auditoria
    FOR EACH STATEMENT EXECUTE FUNCTION impedir_cambios_auditoria();

-- 2. Tokens de refresco rotativos. Solo se guarda el SHA-256 del token.
CREATE TABLE IF NOT EXISTS sesiones_refresco (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_usuario UUID NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    familia UUID NOT NULL,           -- una por inicio de sesión; la rotación conserva la familia
    token_hash CHAR(64) NOT NULL UNIQUE,
    creado_en TIMESTAMPTZ NOT NULL DEFAULT now(),
    expira_en TIMESTAMPTZ NOT NULL,
    usado_en TIMESTAMPTZ,
    revocado_en TIMESTAMPTZ
);
CREATE INDEX IF NOT EXISTS ix_sesiones_refresco_familia ON sesiones_refresco (familia);
CREATE INDEX IF NOT EXISTS ix_sesiones_refresco_usuario ON sesiones_refresco (id_usuario);

-- 3. Trámites del titular (descarga y supresión). Sin datos personales ni FK: es la constancia que se conserva.
CREATE TABLE IF NOT EXISTS solicitudes_titular (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_usuario UUID NOT NULL,
    rol VARCHAR(30) NOT NULL,
    tipo VARCHAR(20) NOT NULL CHECK (tipo IN ('exportacion', 'supresion')),
    solicitado_en TIMESTAMPTZ NOT NULL DEFAULT now(),
    autenticacion VARCHAR(30) NOT NULL,       -- cómo se verificó al titular
    decision VARCHAR(30),                     -- 'aprobada' | 'rechazada'
    justificacion TEXT,
    ejecutado_en TIMESTAMPTZ,
    cerrado_en TIMESTAMPTZ,                   -- queda vacío mientras haya archivos por borrar
    detalle JSONB NOT NULL DEFAULT '{}'::jsonb
);
CREATE INDEX IF NOT EXISTS ix_solicitudes_titular_abiertas ON solicitudes_titular (solicitado_en) WHERE cerrado_en IS NULL;

-- 3b. Vectores semánticos (RF-011) con modelo, versión y huella del texto de origen.
CREATE TABLE IF NOT EXISTS vectores_ia (
    tipo VARCHAR(10) NOT NULL CHECK (tipo IN ('egresado', 'vacante')),
    id_entidad UUID NOT NULL,
    version VARCHAR(100) NOT NULL,           -- modelo/dimensión/versión del texto
    hash_texto CHAR(64) NOT NULL,            -- si los datos cambian, se recalcula antes de usarlo
    vector REAL[] NOT NULL,
    actualizado_en TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (tipo, id_entidad)
);

-- 4. Identidad de la aplicación: puede agregar y leer auditoría, nunca modificarla ni borrarla.
--    La contraseña NO va en el repositorio: ALTER ROLE vincula_app WITH PASSWORD '...'; (a mano)
--    y luego DATABASE_URL del servidor debe usar este rol en vez del propietario.
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'vincula_app') THEN
        CREATE ROLE vincula_app LOGIN;
    END IF;
END $$;
GRANT USAGE ON SCHEMA public TO vincula_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO vincula_app;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO vincula_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO vincula_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT USAGE, SELECT ON SEQUENCES TO vincula_app;
REVOKE ALL ON registro_auditoria FROM PUBLIC, vincula_app;
GRANT SELECT, INSERT ON registro_auditoria TO vincula_app;
-- En Supabase, además: REVOKE ALL ON registro_auditoria, sesiones_refresco, solicitudes_titular FROM anon, authenticated;
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'anon') THEN
        REVOKE ALL ON registro_auditoria, sesiones_refresco, solicitudes_titular, vectores_ia FROM anon, authenticated;
    END IF;
END $$;

-- Tablas con seguridad por filas (p. ej. accesos_asesor_ies, codigos_recuperacion): el propietario las usa sin
-- políticas, vincula_app no. Se le da el mismo alcance que tenía la aplicación; para anon/authenticated no cambia nada.
DO $$
DECLARE t record;
BEGIN
    FOR t IN SELECT relname FROM pg_class
             WHERE relrowsecurity AND relkind = 'r' AND relnamespace = 'public'::regnamespace LOOP
        EXECUTE format('DROP POLICY IF EXISTS vincula_app_total ON public.%I', t.relname);
        EXECUTE format('CREATE POLICY vincula_app_total ON public.%I FOR ALL TO vincula_app USING (true) WITH CHECK (true)', t.relname);
    END LOOP;
END $$;

COMMIT;

-- Si más adelante se activa RLS en otra tabla, vuelve a ejecutar este archivo (es repetible).
