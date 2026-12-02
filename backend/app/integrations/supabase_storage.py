"""
Conector con Supabase Storage (Almacenamiento S3 de Documentos Oficiales en PDF).
Gestiona buckets:
- 'vincula-documentos-auditoria': PDFs corporativos e institucionales (RUT, Cámara de Comercio, SNIES, Actas)
- 'vincula-diplomas-validados': Diplomas oficiales y actas de grado de egresados.
"""

import re
from typing import Dict, Any, Optional
from urllib.parse import unquote
import httpx
from app.core.config import settings


_STORAGE_URL = re.compile(r"/storage/v1/object/(?:public/|sign/|authenticated/)?([^/]+)/([^?]+)")


def storage_object(url):
    """(bucket, ruta) de una URL de Supabase Storage; None para data URI o enlaces externos."""
    match = _STORAGE_URL.search(url or "")
    return (match.group(1), unquote(match.group(2))) if match else None


class SupabaseStorageService:
    @staticmethod
    def get_public_url(bucket_name: str, file_path: str) -> str:
        """
        Genera la URL pública estándar para un objeto del bucket.
        """
        clean_path = file_path.lstrip("/")
        return f"{settings.SUPABASE_URL}/storage/v1/object/public/{bucket_name}/{clean_path}"

    @staticmethod
    async def create_signed_url(bucket_name: str, file_path: str, expires_in: int = 3600) -> str:
        """
        Genera una URL firmada temporal de descarga protegida para documentos de auditoría (Super Admin).
        Vigencia por defecto: 1 hora (3600s).
        """
        if not settings.SUPABASE_URL or not settings.SUPABASE_SERVICE_ROLE_KEY:
            raise RuntimeError("Supabase Storage no está configurado; no se puede abrir el documento.")

        clean_path = file_path.lstrip("/")
        url = f"{settings.SUPABASE_URL}/storage/v1/object/sign/{bucket_name}/{clean_path}"
        headers = {
            "Authorization": f"Bearer {settings.SUPABASE_SERVICE_ROLE_KEY}",
            "apikey": settings.SUPABASE_SERVICE_ROLE_KEY,
            "Content-Type": "application/json"
        }

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                res = await client.post(url, headers=headers, json={"expiresIn": expires_in})
                if res.status_code == 200:
                    signed_path = res.json().get("signedURL", "")
                    if not signed_path:
                        raise RuntimeError("Supabase Storage no devolvió un enlace firmado.")
                    if signed_path and not signed_path.startswith("/storage/v1"):
                        signed_path = f"/storage/v1{signed_path}"
                    return f"{settings.SUPABASE_URL}{signed_path}"
                raise RuntimeError(f"Supabase Storage rechazó el enlace firmado ({res.status_code}).")
        except httpx.HTTPError as exc:
            raise RuntimeError("No se pudo consultar Supabase Storage para abrir el documento.") from exc

    @staticmethod
    async def upload_document_pdf(
        bucket_name: str,
        file_bytes: bytes,
        destination_path: str,
        content_type: str = "application/pdf"
    ) -> Dict[str, Any]:
        """
        Sube un PDF a Supabase Storage con sobrescritura automática (upsert=true).
        """
        clean_path = destination_path.lstrip("/")

        if not file_bytes or not file_bytes.startswith(b"%PDF-"):
            raise ValueError("Se requiere un archivo PDF real y no vacío.")

        if not settings.SUPABASE_URL or not settings.SUPABASE_SERVICE_ROLE_KEY:
            raise RuntimeError("Supabase Storage no está configurado; el documento no fue guardado.")

        url = f"{settings.SUPABASE_URL}/storage/v1/object/{bucket_name}/{clean_path}"
        headers = {
            "Authorization": f"Bearer {settings.SUPABASE_SERVICE_ROLE_KEY}",
            "apikey": settings.SUPABASE_SERVICE_ROLE_KEY,
            "Content-Type": content_type,
            "x-upsert": "true"
        }

        async with httpx.AsyncClient(timeout=15.0) as client:
            res = await client.post(url, headers=headers, content=file_bytes)
            if res.status_code not in (200, 201):
                raise RuntimeError(
                    f"Error al subir archivo a Supabase Storage [{res.status_code}]: {res.text}"
                )

        public_url = SupabaseStorageService.get_public_url(bucket_name, clean_path)

        return {
            "success": True,
            "simulated": False,
            "bucket": bucket_name,
            "path": clean_path,
            "url": public_url,
            "size_bytes": len(file_bytes)
        }

    @staticmethod
    async def download_document(
        bucket_name: str,
        file_path: str,
        max_bytes: Optional[int] = None,
    ) -> bytes:
        """
        Descarga los bytes de un objeto almacenado en Supabase Storage (incluidos buckets privados)
        utilizando la clave de servicio del servidor.
        """
        if not settings.SUPABASE_URL or not settings.SUPABASE_SERVICE_ROLE_KEY:
            raise RuntimeError("Supabase Storage no está configurado; no se puede descargar el documento.")

        clean_path = file_path.lstrip("/")
        url = f"{settings.SUPABASE_URL}/storage/v1/object/{bucket_name}/{clean_path}"
        headers = {
            "Authorization": f"Bearer {settings.SUPABASE_SERVICE_ROLE_KEY}",
            "apikey": settings.SUPABASE_SERVICE_ROLE_KEY,
        }

        async with httpx.AsyncClient(timeout=20.0) as client:
            res = await client.get(url, headers=headers)
            if res.status_code != 200:
                raise RuntimeError(f"No se pudo descargar el documento desde Storage ({res.status_code}).")
            data = res.content
            if max_bytes is not None and len(data) > max_bytes:
                raise ValueError("El archivo supera el tamaño máximo permitido.")
            return data

    @staticmethod
    async def list_documents(bucket_name: str, folder: str) -> Optional[list]:
        """Rutas de todos los objetos bajo una carpeta (incluye subcarpetas). None si no se pudo consultar."""
        if not settings.SUPABASE_URL or not settings.SUPABASE_SERVICE_ROLE_KEY:
            return None
        headers = {"Authorization": f"Bearer {settings.SUPABASE_SERVICE_ROLE_KEY}",
                   "apikey": settings.SUPABASE_SERVICE_ROLE_KEY}
        url = f"{settings.SUPABASE_URL}/storage/v1/object/list/{bucket_name}"
        found, folders = [], [folder.strip("/")]
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                while folders:
                    current = folders.pop()
                    res = await client.post(url, headers=headers, json={"prefix": current, "limit": 1000})
                    if res.status_code != 200:
                        return None
                    for item in res.json():
                        path = f"{current}/{item['name']}"
                        (found if item.get("id") else folders).append(path)
        except Exception:
            return None
        return found

    @staticmethod
    async def delete_document(bucket_name: str, file_path: str) -> bool:
        """
        Elimina un documento de Supabase Storage.
        """
        if not settings.SUPABASE_URL or not settings.SUPABASE_SERVICE_ROLE_KEY:
            return False  # sin configurar no se borró nada: quien llama debe saberlo

        clean_path = file_path.lstrip("/")
        url = f"{settings.SUPABASE_URL}/storage/v1/object/{bucket_name}"
        headers = {
            "Authorization": f"Bearer {settings.SUPABASE_SERVICE_ROLE_KEY}",
            "apikey": settings.SUPABASE_SERVICE_ROLE_KEY
        }

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                res = await client.request("DELETE", url, headers=headers, json={"prefixes": [clean_path]})
                return res.status_code == 200
        except Exception:
            return False
