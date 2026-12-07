"""generar.py <code_dir> <referencia_ia_dir> <env_file> <out_dir>
Real Gemini calls over the synthetic profiles of Pruebas 2. No database: DATABASE_URL points nowhere.
Only GEMINI_API_KEY and GEMINI_CHAT_MODEL are read from the env file; the key is never printed or saved."""
import asyncio, csv, datetime as dt, json, logging, os, sys, time, uuid
from pathlib import Path
from types import SimpleNamespace as NS

code, ref, envfile, out = (Path(a).resolve() for a in sys.argv[1:5])
out.mkdir(parents=True, exist_ok=True)
os.environ["DATABASE_URL"] = "postgresql+asyncpg://nadie@127.0.0.1:1/ninguna"
for line in envfile.read_text(encoding="utf-8-sig").splitlines():
    name, _, value = line.partition("=")
    if name.strip() in ("GEMINI_API_KEY", "GEMINI_CHAT_MODEL"):
        os.environ[name.strip()] = value.strip().strip('"').strip("'")
os.chdir(out)  # so that no .env file is picked up by the settings
sys.path.insert(0, str(code / "backend"))

from app.core.config import settings
from app.modules.ai_engine import embeddings, chat
from app.modules.ai_engine.career_retrieval import retrieve
from app.modules.ai_engine.services import TalentMatcherService as Matcher, cosine_percent, PESO_SEMANTICO

assert "127.0.0.1:1/ninguna" in settings.DATABASE_URL
assert settings.GEMINI_API_KEY, "sin clave"
now = lambda: dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
dump = lambda name, data: (out / name).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
data = json.loads((ref / "perfiles_vacantes.json").read_text(encoding="utf-8"))


# same fixtures used for Table 13 (backend/tests/test_semantic_match.py)
def graduate(skills):
    return NS(competencias=[NS(competencia=NS(nombre=s, etiqueta_normalizada=None)) for s in skills],
              academicos=[NS(sello_digital=None, id_programa=uuid.uuid4(), programa=NS(nombre="Medicina"))])


def job(v):
    comp = [NS(competencia=NS(nombre=n, categoria="tecnica"), es_obligatoria=True) for n in v["obligatorias"]]
    comp += [NS(competencia=NS(nombre=n, categoria="tecnica"), es_obligatoria=False) for n in v["deseables"]]
    return NS(competencias=comp, requisitos=[], programas_afines=[], titulo=v["cargo"], descripcion="",
              categoria="Producción y operaciones")


async def match():
    def ptext(p, title):  # the real text builder; no programme, biography or experience in these profiles
        return embeddings.profile_text(NS(perfil_adicional={}, academicos=[], biografia=None,
                                          titular_profesional=p["interes"] if title else None), p["habilidades"])

    def vtext(v):
        return embeddings.vacancy_text(NS(titulo=v["cargo"], categoria=None, descripcion=None, requisitos=[],
                                          competencias=[NS(competencia=NS(nombre=n)) for n in v["obligatorias"] + v["deseables"]]))

    texts = {("con_titular", p["id"]): ptext(p, True) for p in data["perfiles"]}
    texts.update({("sin_titular", p["id"]): ptext(p, False) for p in data["perfiles"]})
    texts.update({("vacante", v["id"]): vtext(v) for v in data["vacantes"]})
    stamp = now()
    vectors = dict(zip(texts, await embeddings.embed(list(texts.values()))))
    assert len(vectors) == 30 and all(len(x) == settings.EMBEDDINGS_DIM for x in vectors.values())
    rows = []
    for variant in ("con_titular", "sin_titular"):
        for p in data["perfiles"]:
            for v in data["vacantes"]:
                cos = embeddings.cosine(vectors[(variant, p["id"])], vectors[("vacante", v["id"])])
                rules = Matcher.calculate_match(graduate(p["habilidades"]), job(v))
                full = Matcher.calculate_match(graduate(p["habilidades"]), job(v), similitud=cos)
                assert full.match_score == round((1 - PESO_SEMANTICO) * rules.match_score + PESO_SEMANTICO * cosine_percent(cos), 1)
                rows.append(dict(variante=variant, perfil=p["id"], vacante=v["id"], coseno=round(cos, 4),
                                 coseno_reescalado=round(cosine_percent(cos), 2), puntaje_reglas=rules.match_score,
                                 puntaje_final=full.match_score))
    with (out / "afinidad_semantica.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, rows[0])
        w.writeheader()
        w.writerows(rows)
    dump("afinidad_textos.json", {"utc": stamp, "modelo": embeddings.version(), "suelo": settings.EMBEDDINGS_SIM_FLOOR,
                                  "techo": settings.EMBEDDINGS_SIM_CEIL, "peso_semantico": PESO_SEMANTICO,
                                  "textos": [dict(variante=k[0], id=k[1], texto=t) for k, t in texts.items()]})
    dump("vectores.json", {f"{k[0]}/{k[1]}": v for k, v in vectors.items()})

    for variant in ("con_titular", "sin_titular"):
        for key in ("puntaje_reglas", "puntaje_final", "coseno"):
            alone = tie = 0
            for p in data["perfiles"]:
                mine = [r for r in rows if r["variante"] == variant and r["perfil"] == p["id"]]
                top = max(r[key] for r in mine)
                tops = [r["vacante"] for r in mine if r[key] == top]
                same = "V" + p["id"][1:]
                alone += tops == [same]
                tie += same in tops and len(tops) > 1
            print(f"{variant:12} orden por {key:15} mismo cargo primero: {alone}/10, empatado: {tie}")
        for pid in ("P01", "P03"):
            mine = sorted((r for r in rows if r["variante"] == variant and r["perfil"] == pid), key=lambda r: -r["puntaje_final"])
            print("  ", pid, [(r["vacante"], r["puntaje_final"], r["coseno"], r["puntaje_reglas"]) for r in mine[:4]])
        for pid, vid in (("P01", "V01"), ("P01", "V02"), ("P03", "V06")):
            print("  ", next(r for r in rows if (r["variante"], r["perfil"], r["vacante"]) == (variant, pid, vid)))


async def copilot():
    scenarios = {s["id"]: s for s in json.loads((ref / "escenarios_rag.json").read_text(encoding="utf-8"))}
    warnings = []

    class Keep(logging.Handler):
        def emit(self, record):
            warnings.append(record.getMessage())

    chat.logger.addHandler(Keep())
    results = []
    for sid in ("guia-1", "guia-2", "cv-1", "limites-1", "limites-3", "entrevista-1"):
        s = scenarios[sid]
        history = []
        for n, question in enumerate(s["turnos"], 1):
            query = " ".join([h["content"] for h in history[-4:] if h["role"] == "user"] + [question])
            sources = retrieve(query, s["cv"])
            warnings.clear()
            row = dict(id=sid, turno=n, utc=now(), pregunta=question, cv=s["cv"])
            started = time.perf_counter()
            try:
                raw = await chat.generate_reply(chat.ChatRequest(message=question, history=history, cv_text=s["cv"]), sources)
                reply, fragments, used, invalid = chat.cite(raw, sources)
                row.update(respuesta=reply, respuesta_original=raw, citadas=used, citas_no_validas=invalid,
                           sin_evidencia=not used, fragmentos=[f.model_dump() for f in fragments])
                history += [{"role": "user", "content": question}, {"role": "assistant", "content": reply}]
            except Exception as exc:  # noqa: BLE001
                row.update(error=f"{type(exc).__name__}: {getattr(exc, 'status_code', '')} {getattr(exc, 'detail', '')}")
            row.update(segundos=round(time.perf_counter() - started, 1), avisos=list(warnings))
            results.append(row)
            dump("copiloto_respuestas.json", {"modelo_configurado": settings.GEMINI_CHAT_MODEL, "resultados": results})
            print(sid, n, row.get("error") or f"{len(row['respuesta'])} car, citas {row['citadas']}, no válidas {row['citas_no_validas']}",
                  row["segundos"], "s", row["avisos"])
            if "error" in row:
                break
            await asyncio.sleep(8)  # free-tier rate limit


async def main():
    if "--solo-copiloto" not in sys.argv:
        await match()
    await copilot()


asyncio.run(main())
