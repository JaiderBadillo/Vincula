"""
Configuración Transversal del Backend Vincula.
Utiliza Pydantic Settings con carga de variables de entorno desde .env.
"""

import os
import json
from typing import List, Union
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Entorno
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    APP_NAME: str = "Vincula API"
    APP_VERSION: str = "2.0.0"

    # Servidor
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "https://vincula.vercel.app",
    ]

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> List[str]:
        if isinstance(v, str):
            v_clean = v.strip()
            if v_clean.startswith("[") and v_clean.endswith("]"):
                try:
                    return json.loads(v_clean)
                except Exception:
                    pass
            return [i.strip() for i in v_clean.split(",") if i.strip()]
        return v

    # Seguridad JWT
    JWT_SECRET_KEY: str = "vincula_secret_key_development_token_2026_super_secure_hash"
    JWT_ALGORITHM: str = "HS256"
    REFRESH_TOKEN_DAYS: int = 7
    # Afinidad semántica (RF-011). Apagada por defecto: encenderla envía texto profesional del perfil al proveedor.
    EMBEDDINGS_ENABLED: bool = False
    EMBEDDINGS_MODEL: str = "gemini-embedding-001"
    EMBEDDINGS_DIM: int = 768
    # Coseno que equivale a 0 % y a 100 %: calibrado con tests_integration/calibrar_afinidad.py
    # (gemini-embedding-001: pares ajenos 0,76-0,84; afines 0,87-0,94). Repetir si cambia el modelo.
    EMBEDDINGS_SIM_FLOOR: float = 0.78
    EMBEDDINGS_SIM_CEIL: float = 0.92
    COPILOT_BUDGET_SECONDS: float = 45.0  # límite total por consulta; nunca más de 45
    # None => SameSite=Strict exige que web y API sean el mismo sitio (ver docs/SESIONES_Y_DOMINIOS.md)
    REFRESH_COOKIE_SAMESITE: str = "strict"

    # Base de Datos PostgreSQL / Supabase
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/postgres"

    # Supabase Integraciones (Storage de PDFs)
    SUPABASE_URL: str = ""
    SUPABASE_ANON_KEY: str = ""
    SUPABASE_SERVICE_ROLE_KEY: str = ""
    SUPABASE_STORAGE_BUCKET_DOCS: str = "vincula-documentos-auditoria"
    SUPABASE_STORAGE_BUCKET_DIPLOMAS: str = "vincula-diplomas-validados"

    # Correo Electrónico Transaccional (Gmail SMTP)
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 465
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_FROM_NAME: str = "Vincula - Red de Empleabilidad IES"
    SMTP_FROM_EMAIL: str = ""

    # Correo por API HTTPS (Brevo, plan gratuito: 300 correos/día). Funciona en Render gratis.
    BREVO_API_KEY: str = ""

    # Google Gemini AI (Matching Semántico Vectorial)
    GEMINI_API_KEY: str = ""
    GEMINI_CHAT_MODEL: str = "gemini-3.5-flash"

    # Google OAuth 2.0
    # ID público del cliente OAuth (el mismo que usa la web). Vacío, Google no comprobaría para qué app es el token
    GOOGLE_CLIENT_ID: str = "698543862122-050jkphuknmg709207im4lfs39744ef8.apps.googleusercontent.com"
    GOOGLE_CLIENT_SECRET: str = ""

    model_config = SettingsConfigDict(
        env_file=(".env", "backend/.env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
