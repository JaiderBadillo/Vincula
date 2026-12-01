"""
Base PostgreSQL local y desechable para las pruebas integradas. Nunca usa el .env ni la base de producción.

Requiere un servidor local (variables PGTEST_HOST/PGTEST_PORT/PGTEST_BIN). Cada ejecución recrea la base
`vincula_it` con el esquema único del repositorio (database/schema_vincula_completo.sql), y deja datos exclusivamente sintéticos.
"""

import os
import subprocess
import tempfile
from pathlib import Path

HOST = os.getenv("PGTEST_HOST", "127.0.0.1")
PORT = os.getenv("PGTEST_PORT", "54329")
BIN = Path(os.getenv("PGTEST_BIN", r"C:\Program Files\PostgreSQL\17\bin"))
NAME = "vincula_it"
ROOT = Path(__file__).resolve().parents[2] / "database"

assert HOST in ("127.0.0.1", "localhost"), "Las pruebas integradas solo corren contra una base local."

OWNER_URL = f"postgresql+asyncpg://postgres@{HOST}:{PORT}/{NAME}"
APP_URL = f"postgresql+asyncpg://vincula_app@{HOST}:{PORT}/{NAME}"  # la identidad restringida de la aplicación


def configure_environment():
    """Debe llamarse antes de importar `app`: apunta a la base local y desactiva todo servicio externo."""
    os.environ.update(DATABASE_URL=APP_URL, ENVIRONMENT="test", DEBUG="false",
                      JWT_SECRET_KEY="clave-solo-para-pruebas-locales", GOOGLE_CLIENT_ID="cliente-de-prueba",
                      SUPABASE_URL="", SUPABASE_SERVICE_ROLE_KEY="", SUPABASE_ANON_KEY="", GEMINI_API_KEY="",
                      SMTP_USER="", SMTP_PASSWORD="", BREVO_API_KEY="")


def _psql(database, *args, check=True):
    return subprocess.run([str(BIN / "psql"), "-h", HOST, "-p", PORT, "-U", "postgres", "-d", database,
                           "-q", *args], check=check, capture_output=True, text=True, encoding="utf-8")


def _has_pgvector():
    return _psql("postgres", "-Atc", "SELECT 1 FROM pg_available_extensions WHERE name = 'vector'").stdout.strip() == "1"


def recreate():
    _psql("postgres", "-c", f"DROP DATABASE IF EXISTS {NAME} WITH (FORCE)")
    _psql("postgres", "-c", f"CREATE DATABASE {NAME}")
    schema = (ROOT / "schema_vincula_completo.sql").read_text(encoding="utf-8")
    if not _has_pgvector():
        schema = schema.replace('CREATE EXTENSION IF NOT EXISTS "vector";', "").replace("vector(1536)", "double precision[]")
    with tempfile.TemporaryDirectory() as folder:
        local = Path(folder) / "schema.sql"
        local.write_text(schema, encoding="utf-8")
        _psql(NAME, "-v", "ON_ERROR_STOP=1", "-f", str(local))
