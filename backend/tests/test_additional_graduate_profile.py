import importlib
import unittest
import uuid
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

from fastapi import HTTPException
from app.modules.graduates.schemas import GraduateProfileUpdate

router = importlib.import_module('app.modules.graduates.router')


class AdditionalProfileTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.owner = uuid.uuid4()
        self.graduate = SimpleNamespace(id=uuid.uuid4(), id_usuario=self.owner, perfil_adicional={})
        result = MagicMock()
        result.scalar_one_or_none.return_value = self.graduate
        self.db = SimpleNamespace(execute=AsyncMock(return_value=result), commit=AsyncMock())

    async def test_persists_extra_only_for_authenticated_owner(self):
        extra = {'skills': [{'name': 'Python'}], 'photo': None, 'preferences': {'modes': ['Remoto']}}
        with patch.object(router.GraduateService, 'get_profile_async', new_callable=AsyncMock, return_value={'perfil_adicional': extra}):
            result = await router.update_my_profile(GraduateProfileUpdate(perfil_adicional=extra), {'sub': str(self.owner)}, self.db)
        self.assertEqual(self.graduate.perfil_adicional, extra)
        self.assertEqual(result['perfil_adicional'], extra)
        self.db.commit.assert_awaited_once()

    async def test_rejects_unknown_fields_and_oversized_images(self):
        for extra in ({'isAdmin': True}, {'photo': 'data:image/jpeg;base64,' + 'A' * 350_000}):
            with self.assertRaises(HTTPException) as error:
                await router.update_my_profile(GraduateProfileUpdate(perfil_adicional=extra), {'sub': str(self.owner)}, self.db)
            self.assertEqual(error.exception.status_code, 422)
        self.db.commit.assert_not_awaited()


class ExperienceDatesTests(unittest.IsolatedAsyncioTestCase):
    """D-03: una experiencia que termina antes de empezar se rechaza y no queda guardada."""

    def setUp(self):
        self.owner = uuid.uuid4()
        self.kept = {'role': 'Auxiliar', 'company': 'Acme', 'start': '2023-02', 'end': '2024-01', 'current': False}
        self.graduate = SimpleNamespace(id=uuid.uuid4(), id_usuario=self.owner, perfil_adicional={'experience': [self.kept]})
        result = MagicMock()
        result.scalar_one_or_none.return_value = self.graduate
        self.db = SimpleNamespace(execute=AsyncMock(return_value=result), commit=AsyncMock())

    async def save(self, experience):
        with patch.object(router.GraduateService, 'get_profile_async', new_callable=AsyncMock, return_value={}):
            return await router.update_my_profile(GraduateProfileUpdate(perfil_adicional={'experience': experience}),
                                                  {'sub': str(self.owner)}, self.db)

    async def test_end_before_start_is_rejected_and_nothing_changes(self):
        bad = {'role': 'Analista', 'company': 'Beta', 'start': '2025-06', 'end': '2025-01', 'current': False}
        with self.assertRaises(HTTPException) as error:
            await self.save([self.kept, bad])
        self.assertEqual(error.exception.status_code, 422)
        self.assertIn('termina antes de empezar', error.exception.detail)
        self.assertEqual(self.graduate.perfil_adicional, {'experience': [self.kept]})  # estado guardado intacto
        self.db.commit.assert_not_awaited()

    async def test_valid_current_and_same_month_are_saved(self):
        good = [self.kept, {'role': 'Analista', 'company': 'Beta', 'start': '2025-06', 'end': '2025-06'},
                {'role': 'Líder', 'company': 'Gama', 'start': '2025-07', 'end': '', 'current': True}]
        await self.save(good)
        self.assertEqual(self.graduate.perfil_adicional['experience'], good)

    async def test_missing_or_malformed_dates_are_rejected(self):
        for item in ({'role': 'X', 'start': '', 'end': '2025-01'}, {'role': 'X', 'start': '2025-13', 'end': '2025-12'},
                     {'role': 'X', 'start': '2025-01', 'end': ''}):
            with self.assertRaises(HTTPException):
                await self.save([item])

    async def test_an_old_invalid_item_already_stored_does_not_block_other_changes(self):
        old_bad = {'role': 'Viejo', 'company': 'Z', 'start': '2022-05', 'end': '2021-01'}
        self.graduate.perfil_adicional = {'experience': [old_bad]}
        await self.save([old_bad, self.kept])
        self.assertEqual(len(self.graduate.perfil_adicional['experience']), 2)


class HigherEducationTests(unittest.IsolatedAsyncioTestCase):
    """Un posgrado exige el PDF del título subido por el mismo egresado y siempre nace sin verificar."""

    def setUp(self):
        self.owner = uuid.uuid4()
        self.graduate = SimpleNamespace(id=uuid.uuid4(), id_usuario=self.owner, perfil_adicional={})
        result = MagicMock()
        result.scalar_one_or_none.return_value = self.graduate
        self.db = SimpleNamespace(execute=AsyncMock(return_value=result), commit=AsyncMock())

    def url(self, graduate_id):
        return f"https://x.supabase.co/storage/v1/object/public/vincula-diplomas-validados/posgrados/{graduate_id}/a.pdf"

    async def save(self, items):
        with patch.object(router.GraduateService, 'get_profile_async', new_callable=AsyncMock, return_value={}):
            return await router.update_my_profile(GraduateProfileUpdate(perfil_adicional={'otherEducation': items}),
                                                  {'sub': str(self.owner)}, self.db)

    async def test_master_without_pdf_is_rejected(self):
        with self.assertRaises(HTTPException) as error:
            await self.save([{'id': 'e1', 'type': 'Maestría', 'degree': 'Maestría en Logística', 'institution': 'UIS'}])
        self.assertEqual(error.exception.status_code, 422)
        self.assertIn('PDF del título', error.exception.detail)
        self.db.commit.assert_not_awaited()

    async def test_pdf_of_another_graduate_is_rejected(self):
        item = {'id': 'e1', 'type': 'Doctorado', 'degree': 'Doctorado', 'diploma': {'url': self.url(uuid.uuid4())}}
        with self.assertRaises(HTTPException):
            await self.save([item])

    async def test_own_pdf_is_saved_and_marked_pending_even_if_client_says_verified(self):
        item = {'id': 'e1', 'type': 'Especialización', 'degree': 'Esp. en Gerencia', 'verificacion': 'verificado',
                'diploma': {'url': self.url(self.graduate.id), 'nombre': 'titulo.pdf'}}
        await self.save([item])
        self.assertEqual(self.graduate.perfil_adicional['otherEducation'][0]['verificacion'], 'pendiente')

    async def test_courses_do_not_need_a_pdf(self):
        await self.save([{'id': 'e2', 'type': 'Diplomado', 'degree': 'Diplomado en Excel'}])
        self.assertEqual(len(self.graduate.perfil_adicional['otherEducation']), 1)
