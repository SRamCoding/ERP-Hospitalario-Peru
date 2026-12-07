"""Presentación A4 de recetas; no consulta ni modifica datos clínicos."""
import re
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, LongTable, NextPageTemplate,
    PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle,
)

from app.core.pdf_branding import logo_flowables


NAVY = colors.HexColor("#06366E")
BLUE = colors.HexColor("#0B559F")
PALE = colors.HexColor("#EEF5FB")
LINE = colors.HexColor("#D6E2EE")
MUTED = colors.HexColor("#5F7187")
MARGIN = 14 * mm
WIDTH = A4[0] - 2 * MARGIN


def render_receta_pdf(*, receta, paciente, medico, prog, servicio,
                      especialidad, historia, diagnosticos, items, tenant):
    """Reutiliza los objetos de la consulta existente y devuelve bytes PDF."""
    styles = {
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9,
                               leading=12, textColor=NAVY),
        "cell": ParagraphStyle("cell", fontName="Helvetica", fontSize=8.5,
                               leading=11, textColor=NAVY),
        "label": ParagraphStyle("label", fontName="Helvetica", fontSize=8.5,
                                leading=11, textColor=MUTED),
        "value": ParagraphStyle("value", fontName="Helvetica-Bold", fontSize=10,
                                leading=13, textColor=NAVY),
        "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=13,
                               leading=17, textColor=NAVY),
        "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=11,
                                  leading=14, textColor=NAVY),
        "th": ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=8,
                             leading=10, textColor=colors.white),
        "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=16,
                                leading=19, alignment=2, textColor=NAVY),
        "number": ParagraphStyle("number", fontName="Helvetica", fontSize=10,
                                 leading=14, alignment=2, textColor=BLUE),
    }

    def p(value, style="body"):
        text = str(value) if value is not None and value != "" else "—"
        return Paragraph(escape(text).replace("\n", "<br/>"), styles[style])

    def section(title):
        table = Table([[p(title, "section")]], colWidths=[WIDTH],
                      style=[("BACKGROUND", (0, 0), (-1, -1), PALE),
                             ("LEFTPADDING", (0, 0), (-1, -1), 12),
                             ("TOPPADDING", (0, 0), (-1, -1), 8),
                             ("BOTTOMPADDING", (0, 0), (-1, -1), 8)],
                      cornerRadii=[5, 5, 5, 5])
        table.keepWithNext = True
        return table

    def fields(labels, values, fractions, boxed=True):
        table = Table([[ [p(label, "label"), p(value, "value")]
                         for label, value in zip(labels, values)]],
                      colWidths=[WIDTH * f for f in fractions])
        commands = [("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 12),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                    ("TOPPADDING", (0, 0), (-1, -1), 10),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                    ("LINEBEFORE", (1, 0), (-1, -1), 0.5, LINE)]
        if boxed:
            commands.append(("BOX", (0, 0), (-1, -1), 0.5, LINE))
        table.setStyle(TableStyle(commands))
        return table

    def patient_card():
        name = Table([[p(paciente.full_name, "name")]], colWidths=[WIDTH],
                     style=[("BACKGROUND", (0, 0), (-1, -1), PALE),
                            ("LEFTPADDING", (0, 0), (-1, -1), 12),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 9)])
        return KeepTogether([
            section("Datos del paciente"), name,
            fields(["Edad", "DNI", "Código del asegurado", "Historia clínica"],
                   [f"{paciente.age} años" if paciente.age is not None else None,
                    paciente.dni, paciente.insurance_number,
                    historia.record_number if historia else None], [.18, .21, .33, .28]),
            Spacer(1, 12),
        ])

    def medication_name(med):
        name = med.dci or med.nombre_comercial or ""
        strength = med.concentracion
        if not strength:
            match = re.search(r"\b\d+(?:[.,]\d+)?\s?(?:mg|mcg|g|ml|UI|%)(?!\w)",
                              med.nombre_comercial or "", re.IGNORECASE)
            strength = match.group(0) if match else None
        if strength and re.sub(r"\s+", "", strength).lower() not in re.sub(r"\s+", "", name).lower():
            name = f"{name} {strength}"
        return name, strength

    def medication_table(instructions=False):
        headers = (["Producto", "Dosis", "Vía", "Frecuencia", "Duración"] if instructions else
                   ["Medicamento / DCI", "Presentación", "Cantidad", "Dosis", "Vía", "Frecuencia", "Duración"])
        fractions = [.29, .17, .14, .25, .15] if instructions else [.21, .16, .12, .12, .10, .18, .11]
        rows = [[p(h, "th") for h in headers]]
        for item, med in items:
            name, strength = medication_name(med)
            common = [item.dosis, med.via_administracion, item.frecuencia,
                      f"{item.duracion_dias} días" if item.duracion_dias else None]
            presentation = " ".join(str(v) for v in [med.forma_farmaceutica, strength] if v)
            quantity = f"{item.cantidad:g} {med.unidad or ''}".strip()
            values = [name, *common] if instructions else [name, presentation, quantity, *common]
            rows.append([p(v, "cell") for v in values])
        if len(rows) == 1:
            rows.append([p("—", "cell") for _ in headers])
        return LongTable(rows, colWidths=[WIDTH * f for f in fractions], repeatRows=1,
                         splitByRow=1, splitInRow=0, style=[
                             ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                             ("GRID", (0, 0), (-1, -1), .4, LINE),
                             ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                             ("LEFTPADDING", (0, 0), (-1, -1), 7),
                             ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                             ("TOPPADDING", (0, 0), (-1, -1), 5 if instructions else 8),
                             ("BOTTOMPADDING", (0, 0), (-1, -1), 5 if instructions else 8),
                         ])

    footer = fields(["Médico", "CMP/CEP", "Fecha de atención", "Válido hasta"],
                    [medico.nombre_completo if medico else None,
                     (medico.numero_cmp or medico.numero_colegiatura) if medico else None,
                     prog.fecha.strftime("%d/%m/%Y") if prog and prog.fecha else None,
                     None], [.30, .23, .25, .22], boxed=False)
    footer_height = footer.wrap(WIDTH, A4[1])[1]
    footer_bottom = MARGIN + 22
    body_bottom = footer_bottom + footer_height + 14

    def header(instructions):
        logo = logo_flowables(tenant.logo_url if tenant else None, 38, 38, 0)
        brand = Table([[logo or "", p(tenant.name if tenant else "Hospital", "name")]],
                      colWidths=[44 if logo else 0, WIDTH * .34 - (44 if logo else 0)],
                      style=[("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("RIGHTPADDING", (0, 0), (-1, -1), 3)])
        title = "RECETA MÉDICA · INDICACIONES" if instructions else "RECETA MÉDICA"
        return Table([[brand, [p(title, "title"), p(f"N.° {receta.numero_receta}", "number")]]],
                     colWidths=[WIDTH * .34, WIDTH * .66],
                     style=[("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                            ("LEFTPADDING", (0, 0), (-1, -1), 0),
                            ("RIGHTPADDING", (0, 0), (-1, -1), 0)])

    headers = [header(False), header(True)]
    header_height = max(h.wrap(WIDTH, A4[1])[1] for h in headers)
    header_line = A4[1] - MARGIN - header_height - 10
    body_top = header_line - 14

    def page_decoration(instructions):
        def draw(canvas, doc):
            canvas.saveState()
            h = headers[int(instructions)]
            height = h.wrap(WIDTH, header_height)[1]
            h.drawOn(canvas, MARGIN, A4[1] - MARGIN - height)
            canvas.setStrokeColor(BLUE)
            canvas.setLineWidth(.6)
            canvas.line(MARGIN, header_line, A4[0] - MARGIN, header_line)
            canvas.line(MARGIN, footer_bottom + footer_height + 3,
                        A4[0] - MARGIN, footer_bottom + footer_height + 3)
            footer.drawOn(canvas, MARGIN, footer_bottom)
            canvas.setStrokeColor(LINE)
            canvas.line(A4[0] * .28, MARGIN + 18, A4[0] * .72, MARGIN + 18)
            canvas.setFont("Helvetica", 8.5)
            canvas.setFillColor(MUTED)
            canvas.drawCentredString(A4[0] / 2, MARGIN + 5, "Sello / Firma / Col. Profesional")
            canvas.setFont("Helvetica", 7)
            canvas.drawRightString(A4[0] - MARGIN, 7 * mm, f"Página {doc.page}")
            canvas.restoreState()
        return draw

    stream = BytesIO()
    doc = BaseDocTemplate(stream, pagesize=A4, title=f"Receta {receta.numero_receta}",
                          author=tenant.name if tenant else "Hospital")
    for name, instructions in [("receta", False), ("indicaciones", True)]:
        frame = Frame(MARGIN, body_bottom, WIDTH, body_top - body_bottom,
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        doc.addPageTemplates(PageTemplate(id=name, frames=[frame], onPage=page_decoration(instructions)))

    story = [patient_card(), section("Atención clínica")]
    dx = "; ".join(f"{cod.descripcion} ({diagnostico.tipo})" for diagnostico, cod in diagnosticos)
    codes = ", ".join(cod.codigo_cie10 for _, cod in diagnosticos)
    specialty = especialidad.nombre if especialidad else (servicio.nombre if servicio else None)
    clinical = fields(["Atención", "Especialidad", "CIE-10", "Diagnóstico"],
                      ["Consulta externa", specialty, codes, dx], [.24, .25, .17, .34])
    if clinical.wrap(WIDTH, A4[1])[1] <= 110:
        story.append(clinical)
    else:
        # Long diagnoses use the full width and may flow across pages.
        story.extend([fields(["Atención", "Especialidad", "CIE-10"],
                             ["Consulta externa", specialty, codes], [.30, .40, .30]),
                      p("Diagnóstico", "label"), p(dx)])
    story.extend([Spacer(1, 12), section("Prescripción"), medication_table()])
    detailed = [(i, item, med) for i, (item, med) in enumerate(items, 1)
                if item.indicaciones and item.indicaciones.strip()]
    if detailed:
        story.extend([NextPageTemplate("indicaciones"), PageBreak(), patient_card(),
                      section("Indicaciones de farmacia"),
                      medication_table(True), Spacer(1, 12), section("Instrucciones adicionales")])
        instruction_rows = []
        for number, item, med in detailed:
            name, _ = medication_name(med)
            instruction_rows.append([p(number, "value"), p(name, "value"), p(item.indicaciones, "cell")])
        # Only narrative instructions may split within a row if longer than a page;
        # prescription/pharmacy medication rows always remain intact.
        story.append(LongTable(instruction_rows, colWidths=[28, WIDTH * .29, WIDTH * .71 - 28],
                               splitByRow=1, splitInRow=1, style=[
                                   ("BACKGROUND", (0, 0), (0, -1), PALE),
                                   ("LINEBELOW", (0, 0), (-1, -1), .4, LINE),
                                   ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                   ("LEFTPADDING", (0, 0), (-1, -1), 7),
                                   ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                                   ("TOPPADDING", (0, 0), (-1, -1), 5),
                                   ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                               ]))
    doc.build(story)
    return stream.getvalue()
