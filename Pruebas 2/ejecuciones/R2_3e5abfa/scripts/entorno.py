"""Infraestructura de ensayo. Crea un clúster privado por invocación y verifica su identidad."""
import contextlib
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parents[2]
BACK = ROOT / "backend"
BIN = Path(os.environ.get("PGTEST_BIN", r"C:\Program Files\PostgreSQL\17\bin"))

def aislar():
    os.environ.update(PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1",
                      ENVIRONMENT="test", DEBUG="false", EMBEDDINGS_ENABLED="false",
                      DATABASE_URL="postgresql+asyncpg://nadie@127.0.0.1:1/ninguna")
    for k in ("GEMINI_API_KEY GOOGLE_CLIENT_SECRET SMTP_USER SMTP_PASSWORD BREVO_API_KEY "
              "SUPABASE_URL SUPABASE_SERVICE_ROLE_KEY SUPABASE_ANON_KEY N8N_WEBHOOK_BASE_URL").split():
        os.environ[k] = ""
    sys.path.insert(0, str(BACK))
    os.chdir(OUT)
    def solo_local(event, args):
        if event in {"socket.getaddrinfo", "socket.connect"}:
            host = args[0] if event.endswith("getaddrinfo") else args[1][0]
            if host not in {None, "", "localhost", "127.0.0.1", "::1"}:
                raise PermissionError("Conexión externa deshabilitada durante la prueba")
    sys.addaudithook(solo_local)

def puerto():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]

@contextlib.contextmanager
def cluster():
    with tempfile.TemporaryDirectory(prefix="vincula_qa_") as tmp:
        pg = Path(tmp) / "data"
        pg.mkdir()
        port = str(puerto())
        def call(tool, *args):
            return subprocess.check_output([str(BIN / (tool + ".exe")), *args],
                    stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
        call("initdb", "-D", str(pg), "-U", "postgres", "-A", "trust", "-E", "UTF8", "--locale=C")
        import time
        logpath = Path(tmp) / "postgres.log"
        with logpath.open("wb") as log:
            server = subprocess.Popen([str(BIN/"postgres.exe"), "-D", str(pg), "-h", "127.0.0.1", "-p", port],
                stdout=log, stderr=log, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        try:
            for _ in range(100):
                if server.poll() is not None:
                    raise RuntimeError(logpath.read_text(errors="replace")[-1000:])
                with socket.socket() as sock:
                    if sock.connect_ex(("127.0.0.1",int(port))) == 0:
                        break
                time.sleep(.1)
            real = call("psql", "-XAt", "-h", "127.0.0.1", "-p", port, "-U", "postgres",
                        "-d", "postgres", "-c", "SHOW data_directory").strip()
            if not Path(real).samefile(pg):
                raise RuntimeError("La base desechable no coincide con el clúster creado")
            os.environ.update(PGTEST_HOST="127.0.0.1", PGTEST_PORT=port, PGTEST_BIN=str(BIN))
            yield port
        finally:
            if server.poll() is None:
                call("pg_ctl", "-D", str(pg), "-m", "fast", "-w", "stop")
                server.wait(timeout=30)

