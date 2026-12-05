"""Sección «Cierra hoy, servicios» del correo del Radar (05-12-2026)."""
import unittest
from datetime import date

from src import notifier
from src.sources.undp_empleos import FUENTE as FUENTE_EMPLEOS

HOY = date(2026, 12, 7)


def item(codigo, cierre, fuente="Mercado Público"):
    return {"fuente": fuente, "codigo": codigo, "titulo": f"Servicio {codigo}", "estado": "Publicada",
            "fecha_cierre": cierre, "link": f"https://x/{codigo}", "keywords_match": ["datos"]}


class CierraHoy(unittest.TestCase):
    def test_formatos_de_cada_fuente(self):
        for texto in ("2026-12-07T15:00:00",   # Mercado Público (data/audit-2026-07-08.csv)
                      "2026-12-07 15:00",      # Compra Ágil (correo real del 02-11)
                      "2026-12-07",            # PNUD
                      "07/12/2026 15:00", "07/12/2026"):  # ChileCompra
            self.assertEqual(notifier._fecha_cierre(texto).date(), HOY, texto)
        self.assertIsNone(notifier._fecha_cierre(12345))
        self.assertIsNone(notifier._fecha_cierre("no indicado en la nota"))
        self.assertIsNone(notifier._fecha_cierre(""))
        self.assertIsNone(notifier._fecha_cierre(None))

    def test_solo_lo_de_hoy_y_sin_empleos(self):
        items = [item("A-1", "2026-12-07T12:00:00"), item("B-2", "2026-12-08T12:00:00"),
                 item("C-3", "2026-12-07", fuente=FUENTE_EMPLEOS), item("D-4", "07/12/2026 18:00")]
        html = notifier._render_cierra_hoy(items, HOY)
        self.assertIn("Cierra hoy, servicios (2)", html)
        self.assertIn("A-1", html)
        self.assertIn("D-4", html)
        self.assertNotIn("B-2", html)
        self.assertNotIn("C-3", html)

    def test_palabra_suelta_solo_se_cuenta_y_orden_por_hora(self):
        items = [item("S-1", "2026-12-07 10:00", fuente=notifier.FUENTE_PALABRA_SUELTA),
                 item("T-18", "07/12/2026 18:00"), item("T-09", "2026-12-07 09:00"),
                 item("T-15", "2026-12-07T15:00:00")]
        html = notifier._render_cierra_hoy(items, HOY)
        self.assertIn("Cierra hoy, servicios (3)", html)
        self.assertNotIn("S-1", html)
        self.assertIn("Además, 1 con cierre hoy", html)
        self.assertLess(html.index("T-09"), html.index("T-15"))
        self.assertLess(html.index("T-15"), html.index("T-18"))

    def test_otras_variantes_iso(self):
        for texto in ("2026-12-07T15:00", "2026-12-07T15:00:00.000", "2026-12-07T15:00:00-03:00"):
            self.assertEqual(notifier._fecha_cierre(texto).date(), HOY, texto)

    def test_solo_palabra_suelta_sin_lista_vacia(self):
        html = notifier._render_cierra_hoy(
            [item("S-1", "2026-12-07 10:00", fuente=notifier.FUENTE_PALABRA_SUELTA)], HOY)
        self.assertNotIn("Cierra hoy, servicios", html)
        self.assertNotIn("Además", html)
        self.assertIn("1 con cierre hoy", html)

    def test_sin_cierres_hoy_no_hay_seccion(self):
        self.assertEqual(notifier._render_cierra_hoy([item("B-2", "2026-12-08T12:00:00")], HOY), "")

    def test_va_antes_de_las_tablas(self):
        html = notifier.render_html([item("A-1", "2026-12-07T12:00:00")], hoy=HOY)
        self.assertLess(html.index("Cierra hoy, servicios"), html.index("Mercado Público <span"))


if __name__ == "__main__":
    unittest.main()
