"""Lógica del OCR de pénsums escaneados que no depende del modelo: columnas y renglones."""
import unittest

from app.services.pensum_extractor import PensumPDFExtractor as P


class ColumnGridTest(unittest.TestCase):
    def test_fills_missing_headers_and_fixes_misread_number(self):
        # Malla UTS: el OCR leyó "II" (era III), "IV" y "VI"; I, II y V no salieron
        cards = [556, 844, 1131, 1433, 1733, 2040]
        cols, nums = P._column_grid([1131, 1433, 2038], [2, 4, 6], cards)
        self.assertEqual(nums, [1, 2, 3, 4, 5, 6])
        self.assertAlmostEqual(cols[0], 1131 - 2 * 302, delta=1)

    def test_does_not_extend_where_there_are_no_cards(self):
        # Página que empieza en VII: a la izquierda solo hay rótulos de área, no tarjetas
        cols, nums = P._column_grid([607, 974, 1360, 1725], [7, 8, 9, 10], [600, 980])
        self.assertEqual(nums, [7, 8, 9, 10])
        self.assertEqual(len(cols), 4)

    def test_irregular_headers_are_left_alone(self):
        self.assertIsNone(P._column_grid([100, 400, 520], [1, 2, 3], []))
        # Regular, pero la numeración no cuadra (daría semestre 0): mejor no inventar columnas
        self.assertIsNone(P._column_grid([100, 400, 550], [1, 2, 3], []))

    def test_head_value(self):
        self.assertEqual(P._head_value("x"), 10)
        self.assertEqual(P._head_value("SEMESTRE 3"), 3)
        self.assertIsNone(P._head_value("Semestre"))


class OcrLinesTest(unittest.TestCase):
    def test_boxes_on_the_same_height_form_one_line(self):
        items = [("2", 1177, 557, 1208, 595), ("PCP708 AUDITORIA DE GESTION", 320, 556, 717, 592),
                 ("PCP707 CONTABILIDAD FINANCIERA IV", 322, 600, 788, 631), ("4", 1575, 601, 1600, 632)]
        self.assertEqual(P._ocr_lines(items), ["PCP708 AUDITORIA DE GESTION 2", "PCP707 CONTABILIDAD FINANCIERA IV 4"])

    def test_list_lines_go_through_the_sequential_reader(self):
        lines = ["SEMESTRE VII", "PCP708 AUDITORIA DE GESTION 2 2 4 2", "SEMESTRE VIII", "PCP801 AUDITORIA FINANCIERA 2 2 4 2"]
        result = P._sequential_from_lines(lines, "Contaduría", 1)
        self.assertEqual(result["total_semesters"], 2)



class RestoreAccentsTest(unittest.TestCase):
    def test_only_the_accent_letter_changes_and_case_is_kept(self):
        from app.services.pensum_extractor import restore_accents
        self.assertEqual(restore_accents("Cølculo Diferencial"), "Cálculo Diferencial")
        self.assertEqual(restore_accents("Clculo Diferencial"), "Cálculo Diferencial")
        self.assertEqual(restore_accents("Gestin de Proyectos"), "Gestión de Proyectos")
        self.assertEqual(restore_accents("Estadøstica Aplicada"), "Estadística Aplicada")
        self.assertEqual(restore_accents("ALGEBRA SUPERIOR"), "ÁLGEBRA SUPERIOR")
        self.assertEqual(restore_accents("Diseno de Planta"), "Diseño de Planta")
        # otra letra distinta no se toca: no es la misma palabra
        self.assertEqual(restore_accents("Gestor de Proyectos"), "Gestor de Proyectos")
        self.assertEqual(restore_accents("Bases de Datos"), "Bases de Datos")


class ScannedPensumD01Test(unittest.TestCase):
    """D-01: las 24 asignaturas del pénsum escaneado, con el nombre impreso exacto, semestre y posición."""

    def test_all_names_exact(self):
        try:
            import rapidocr  # noqa: F401
        except ImportError:
            self.skipTest("OCR local no instalado")
        from tests_integration.medir_documentos import SUBJECTS, pensum_pdf
        result = P.extract_from_bytes(pensum_pdf(True))
        got = {s["semester_number"]: [x["name"] for x in s["subjects"]] for s in result["semesters"]}
        expected = {sem + 1: [SUBJECTS[(sem + i) % 8][:22] for i in range(6)] for sem in range(4)}
        self.assertEqual(got, expected)


if __name__ == "__main__":
    unittest.main()
