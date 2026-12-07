"""PDF fixtures use fictional data; no database writes are required."""
import unittest
from datetime import date
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace as NS

from pypdf import PdfReader

from app.hospital.farmacia.receta_pdf import render_receta_pdf


def fixture(count=6, long=False, instructions=True):
    names = ["Paracetamol 500 mg", "Ibuprofeno 400 mg", "Amoxicilina 500 mg",
             "Loratadina 10 mg", "Omeprazol 20 mg", "Salbutamol inhalador"]
    items = []
    for i in range(count):
        name = names[i % 6] if count <= 6 else f"Producto {i + 1:02d} 500 mg"
        if long and i == 0:
            name += " denominación de prueba extensa para comprobar ajuste de columnas" * 2
        med = NS(dci=name, nombre_comercial=name, concentracion=None,
                 forma_farmaceutica="Tableta", unidad="tabletas", via_administracion="Oral")
        item = NS(cantidad=10, dosis="1 tableta", frecuencia="Cada 8 horas",
                  duracion_dias=3, indicaciones="Indicación ficticia para validar el diseño.\nSegunda línea de prueba." if instructions else None)
        if long and i == 0:
            item.frecuencia = "Frecuencia de prueba con texto largo para verificar el ajuste dentro de la columna sin truncar."
            item.indicaciones = ("Texto extenso de prueba; conservar íntegro el contenido. " * 150) + "FIN_INSTRUCCIONES"
        items.append((item, med))
    return dict(receta=NS(numero_receta="RX-DEMO-000002"),
                paciente=NS(full_name="PACIENTE FICTICIO, PEDRO ANTONIO", age=51,
                            dni="00010005", insurance_number="SIS-DEMO-00010005"),
                medico=NS(nombre_completo="Médico de prueba", numero_cmp="CMP-DEMO", numero_colegiatura=None),
                prog=NS(fecha=date(2026, 9, 24)), servicio=NS(nombre="Medicina"),
                especialidad=NS(nombre="Medicina interna"), historia=NS(record_number="00010005"),
                diagnosticos=[(NS(tipo="Presuntivo"), NS(codigo_cie10="DEMO",
                    descripcion=("Diagnóstico ficticio largo para validar la maquetación. " * 50 + "FIN_DIAGNOSTICO") if long else "Diagnóstico de prueba"))],
                items=items, tenant=NS(name="Hospital Reque", logo_url=None))


class RecetaPdfTests(unittest.TestCase):
    def check_pdf(self, count, long=False, instructions=True):
        data = render_receta_pdf(**fixture(count, long, instructions))
        reader = PdfReader(BytesIO(data))
        text = "\n".join(page.extract_text() for page in reader.pages)
        for page in reader.pages:
            self.assertAlmostEqual(float(page.mediabox.width), 595.28, places=1)
            self.assertAlmostEqual(float(page.mediabox.height), 841.89, places=1)
            page_text = page.extract_text()
            self.assertIn("RECETA MÉDICA", page_text)
            self.assertIn("Sello / Firma / Col. Profesional", page_text)
            self.assertGreater(len(page_text), 220)
        self.assertNotIn("Observaciones", text)
        self.assertEqual("Instrucciones adicionales" in text, instructions)
        if long:
            self.assertIn("FIN_INSTRUCCIONES", text)
            self.assertIn("FIN_DIAGNOSTICO", text)
        if count > 6:
            for i in range(count):
                self.assertIn(f"Producto {i + 1:02d}", text)
        return data, reader

    def test_counts_and_pagination(self):
        for count in (1, 2, 6, 10, 12, 40):
            with self.subTest(count=count):
                _, reader = self.check_pdf(count)
                if count <= 6:
                    self.assertEqual(len(reader.pages), 2)
                if count == 40:
                    self.assertGreater(len(reader.pages), 3)
                    for page in reader.pages:
                        text = page.extract_text()
                        if "Producto 40" in text and "Cada 8 horas" in text:
                            self.assertIn("Frecuencia", text)

    def test_long_fields(self):
        self.check_pdf(12, long=True)

    def test_no_detailed_instructions(self):
        _, reader = self.check_pdf(1, instructions=False)
        self.assertEqual(len(reader.pages), 1)


if __name__ == "__main__":
    output = Path("tmp/receta-diseno")
    output.mkdir(parents=True, exist_ok=True)
    for count in (1, 2, 6, 10, 12, 40):
        (output / f"receta-{count}.pdf").write_bytes(render_receta_pdf(**fixture(count)))
    (output / "receta-textos-largos.pdf").write_bytes(render_receta_pdf(**fixture(12, long=True)))
    unittest.main()
