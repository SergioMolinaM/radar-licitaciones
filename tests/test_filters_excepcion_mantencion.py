"""«mantención de» no excluye cuando le sigue «software» (14-12-2026)."""

import unittest

from src.filters import excluido, matches_keywords


class TestExcepcionMantencion(unittest.TestCase):
    def test_convenio_marco_ti_2239_2_lr26(self):
        # Título según las noticias de chilecompra.gob.cl; «mantención de» lo dejaba fuera.
        titulo = ("Servicios de Desarrollo y Mantención de Software, Servicios Profesionales TI y Cloud "
                  "Computing")
        ok, kws = matches_keywords(titulo)
        self.assertTrue(ok)
        self.assertIn("software", kws)
        self.assertFalse(excluido(titulo))

    def test_mantencion_sigue_excluyendo_lo_demas(self):
        self.assertFalse(matches_keywords("Mantención de ascensores")[0])
        self.assertFalse(matches_keywords("Mantención de áreas verdes y plataforma web")[0])

    def test_otras_exclusiones_mandan(self):
        # Controles negativos del verificador: las exclusiones de licencias, ERP y obras siguen.
        self.assertFalse(matches_keywords("Renovación de licencias y mantención de software AutoCAD")[0])
        self.assertFalse(matches_keywords("Mantención de software ERP SAP Business One")[0])
        self.assertFalse(matches_keywords("Servicios profesionales titulados en construcción de viviendas")[0])


if __name__ == "__main__":
    unittest.main()
