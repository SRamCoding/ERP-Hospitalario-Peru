"""PDFs de Imagenología: ticket de atención (ticketera de 80 mm) e informe del
estudio (A4).

El informe sigue las reglas generales de registro de la NTS N° 139-MINSA/2018/DGAIN
aplicables a todo documento de la historia clínica: nombres y apellidos del
paciente y N° de HC en cada hoja (4.2.6), y fecha, hora, nombres y apellidos y
colegiatura del profesional responsable (4.2.1). Horas en America/Lima.
"""
import base64
from datetime import date, datetime, timezone
from decimal import Decimal
from io import BytesIO
from xml.sax.saxutils import escape
from zoneinfo import ZoneInfo

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, Image as RLImage

from app.core.pdf_branding import logo_flowables

LIMA = ZoneInfo("America/Lima")
NAVY = colors.HexColor("#081b3d")
TEAL = colors.HexColor("#009eb2")
TEAL_SOFT = colors.HexColor("#e9f7f9")
INK = colors.HexColor("#1b2733")
INK_SOFT = colors.HexColor("#58697d")
LINE = colors.HexColor("#d5dee7")
SEXO = {"M": "Masculino", "F": "Femenino"}
SERVICIO = {"CONSULTA_EXTERNA": "Consulta externa", "APOYO_DIAGNOSTICO": "Apoyo al diagnóstico",
            "HOSPITALIZACION": "Hospitalización", "EMERGENCIA": "Emergencia"}


def lima(v):
    """Fechas del backend: naive en UTC. Se muestran en hora de Lima."""
    if not v:
        return "—"
    if isinstance(v, datetime):
        return v.replace(tzinfo=v.tzinfo or timezone.utc).astimezone(LIMA).strftime("%d/%m/%Y %H:%M")
    if isinstance(v, date):
        return v.strftime("%d/%m/%Y")
    return str(v)


def edad(nacimiento, ref):
    if not nacimiento or not ref:
        return "—"
    ref = ref.date() if isinstance(ref, datetime) else ref
    return f"{ref.year - nacimiento.year - ((ref.month, ref.day) < (nacimiento.month, nacimiento.day))} años"


def soles(v):
    return f"S/ {Decimal(str(v or 0)):,.2f}"


def _s(nombre, **kw):
    base = dict(fontName="Helvetica", fontSize=8.6, leading=11, textColor=INK)
    base.update(kw)
    return ParagraphStyle(nombre, **base)


def _p(v, st):
    return Paragraph(escape(str(v if v not in (None, "") else "—")).replace("\n", "<br/>"), st)


# ───────────────────────── Ticket (80 mm) ─────────────────────────

def ticket_pdf(d, hospital):
    import qrcode
    o = d["orden"]
    ancho, margen = 80 * mm, 4 * mm
    util = ancho - 2 * margen - 12  # el Frame resta 6 pt de padding por lado
    s = {
        "hosp": _s("th", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=NAVY, alignment=TA_CENTER),
        "meta": _s("tm", fontSize=6.5, leading=8.5, textColor=INK_SOFT, alignment=TA_CENTER),
        "tit": _s("tt", fontName="Helvetica-Bold", fontSize=9, leading=11, textColor=TEAL, alignment=TA_CENTER),
        "big_l": _s("tbl", fontName="Helvetica-Bold", fontSize=6.5, leading=8, textColor=INK_SOFT, alignment=TA_CENTER),
        "big": _s("tb", fontName="Helvetica-Bold", fontSize=13, leading=15, textColor=NAVY, alignment=TA_CENTER),
        "big2": _s("tb2", fontName="Helvetica-Bold", fontSize=8, leading=10, textColor=TEAL, alignment=TA_CENTER),
        "lbl": _s("tl", fontName="Helvetica-Bold", fontSize=6, leading=7.5, textColor=INK_SOFT),
        "val": _s("tv", fontSize=8.3, leading=10.3),
        "valb": _s("tvb", fontName="Helvetica-Bold", fontSize=9.3, leading=11.5, textColor=NAVY),
        "td": _s("ttd", fontSize=7.8, leading=9.6),
        "tdb": _s("ttdb", fontName="Helvetica-Bold", fontSize=7.8, leading=9.6),
        "txt": _s("ttx", fontSize=7, leading=9, textColor=INK_SOFT),
        "pie": _s("tp", fontSize=6, leading=8, textColor=INK_SOFT, alignment=TA_CENTER),
    }

    def sep(color=LINE, dash=(2, 2)):
        return Table([[""]], colWidths=[util], rowHeights=[1],
                     style=TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.6, color, None, dash)]))

    def fila(*campos):
        celdas = [[_p(k.upper(), s["lbl"]), _p(v, s["valb"] if k == "Paciente" else s["val"])] for k, v in campos]
        t = Table([celdas], colWidths=[util / len(celdas)] * len(celdas))
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 3), ("TOPPADDING", (0, 0), (-1, -1), 2.5),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
        return t

    destacado = Table([[[_p("FECHA PROGRAMADA", s["big_l"]), _p(lima(d["fecha"]), s["big"])],
                        [_p("N° DE ATENCIÓN", s["big_l"]), _p(d["numero"], s["big2"])]]], colWidths=[util * 0.42, util * 0.58])
    destacado.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL_SOFT), ("LINEAFTER", (0, 0), (0, 0), 0.6, colors.white),
                                   ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 6),
                                   ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))

    estudios = [[_p("ESTUDIO", s["lbl"]), _p("CANT.", s["lbl"]), _p("IMPORTE", s["lbl"])]]
    for i in d["items"]:
        estudios.append([Paragraph(f"<b>{escape(i['nombre'])}</b><br/><font color='#58697d' size='6.5'>"
                                   f"{escape(' · '.join(filter(None, [i.get('modalidad'), i.get('parte_cuerpo'), i.get('codigo')])))}</font>", s["td"]),
                         _p(i["cantidad"], s["td"]), _p(soles(i["subtotal"]), s["td"])])
    estudios.append([_p("TOTAL REFERENCIAL", s["tdb"]), "", _p(soles(d["total"]), s["tdb"])])
    t_est = Table(estudios, colWidths=[util * 0.6, util * 0.12, util * 0.28])
    t_est.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.3, LINE),
                               ("LINEABOVE", (0, -1), (-1, -1), 0.8, NAVY), ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 1),
                               ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("SPAN", (0, -1), (1, -1))]))

    qr_buf = BytesIO()
    qrcode.make(f"{d['numero']}|{o['numero_orden']}", box_size=6, border=1).save(qr_buf, format="PNG")
    qr_buf.seek(0)
    bloque_qr = Table([[RLImage(qr_buf, width=19 * mm, height=19 * mm),
                        [_p("N° DE ORDEN", s["lbl"]), _p(o["numero_orden"], s["valb"]),
                         _p("Presente este ticket y su DNI en el servicio de Imágenes.", s["txt"])]]],
                      colWidths=[21 * mm, util - 21 * mm])
    bloque_qr.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))

    datos_hosp = " · ".join(filter(None, [f"RUC {hospital.ruc}" if hospital and hospital.ruc else None,
                                          hospital.address if hospital and hospital.address else None,
                                          f"Tel. {hospital.phone}" if hospital and hospital.phone else None]))
    story = [*logo_flowables(hospital.logo_url if hospital else None, max_width=40 * mm, max_height=16 * mm, spacer_after=2 * mm),
             _p((hospital.name if hospital else "Establecimiento de salud").upper(), s["hosp"])]
    if datos_hosp:
        story += [Spacer(1, 1 * mm), _p(datos_hosp, s["meta"])]
    story += [
        Spacer(1, 3 * mm), sep(), Spacer(1, 2.5 * mm), _p("TICKET DE ATENCIÓN · IMAGENOLOGÍA", s["tit"]),
        Spacer(1, 2.5 * mm), destacado, Spacer(1, 3 * mm), sep(), Spacer(1, 1.5 * mm),
        fila(("Paciente", o["paciente"])),
        fila(("DNI", o.get("dni")), ("Historia clínica", o["historia"])),
        fila(("Sexo / edad", f"{SEXO.get(o['sexo'], o['sexo'] or '—')} / {edad(o['fecha_nacimiento'], d['fecha'])}"),
             ("Tipo de atención", SERVICIO.get(o.get("tipo_servicio"), o.get("tipo_servicio")))),
        fila(("Médico solicitante", o["medico"])),
        fila(("Procedencia", o["servicio"]), ("N° de cuenta", o["numero_cuenta"])),
        fila(("Financiamiento", o["fuente_financiamiento"]), ("Tecnólogo responsable", d["tecnico"])),
        Spacer(1, 1.5 * mm), sep(), Spacer(1, 2 * mm), t_est,
        Spacer(1, 1 * mm), _p("Importe referencial: no es comprobante de pago.", s["txt"]),
    ]
    if d.get("observaciones"):
        story += [Spacer(1, 1.5 * mm), fila(("Observaciones", d["observaciones"]))]
    story += [Spacer(1, 2.5 * mm), sep(), Spacer(1, 2.5 * mm), bloque_qr, Spacer(1, 3 * mm), sep(TEAL, None), Spacer(1, 1.5 * mm),
              _p(f"Emitido el {datetime.now(LIMA).strftime('%d/%m/%Y %H:%M')} · {d['numero']}", s["pie"])]

    alto = 2 * margen + 12 + sum(f.wrap(util, 10_000)[1] for f in story) + 3 * mm
    out = BytesIO()
    SimpleDocTemplate(out, pagesize=(ancho, alto), leftMargin=margen, rightMargin=margen, topMargin=margen, bottomMargin=margen,
                      title=f"Ticket de imagenología {d['numero']}", author=hospital.name if hospital else "Hospital").build(story)
    return out.getvalue()


# ───────────────────────── Informe (A4) ─────────────────────────

def informe_pdf(d, hospital, validador):
    """validador: dict con nombre, profesion y colegiatura de quien validó (o None)."""
    o = d["orden"]
    ancho = A4[0] - 2 * 16 * mm
    s = {
        "cap": _s("ic", fontName="Helvetica-Bold", fontSize=13, leading=16, textColor=NAVY),
        "capsub": _s("ics", fontSize=8.5, leading=11, textColor=INK_SOFT),
        "sec": _s("isec", fontName="Helvetica-Bold", fontSize=9, leading=11.5, textColor=colors.white),
        "lbl": _s("il", fontName="Helvetica-Bold", fontSize=6.8, leading=8.5, textColor=INK_SOFT),
        "val": _s("iv", fontSize=8.8, leading=11.2),
        "est": _s("ies", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=NAVY),
        "mod": _s("imo", fontName="Helvetica-Bold", fontSize=7, leading=9, textColor=colors.white, alignment=TA_CENTER),
        "h": _s("ih", fontName="Helvetica-Bold", fontSize=8, leading=10, textColor=TEAL, spaceBefore=5, spaceAfter=2, keepWithNext=1),
        "txt": _s("it", fontSize=9.2, leading=13.2),
        "imp": _s("iim", fontName="Helvetica-Bold", fontSize=9.4, leading=13.2, textColor=NAVY),
        "nota": _s("in", fontName="Helvetica-Oblique", fontSize=7, leading=9, textColor=INK_SOFT),
    }

    def seccion(t):
        tb = Table([[_p(t, s["sec"])]], colWidths=[ancho])
        tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), NAVY), ("LEFTPADDING", (0, 0), (-1, -1), 6),
                                ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        return [Spacer(1, 7), tb, Spacer(1, 4)]

    def grilla(pares, cols=3):
        celdas = [[_p(k.upper(), s["lbl"]), _p(v, s["val"])] for k, v in pares]
        while len(celdas) % cols:
            celdas.append("")
        t = Table([celdas[i:i + cols] for i in range(0, len(celdas), cols)], colWidths=[ancho / cols] * cols)
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), 0.3, LINE),
                               ("LEFTPADDING", (0, 0), (-1, -1), 2), ("TOPPADDING", (0, 0), (-1, -1), 3),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        return t

    ref = d.get("toma_at") or d["fecha"]
    story = [_p("INFORME DE IMAGENOLOGÍA", s["cap"]),
             _p(f"Atención {d['numero']} · Orden {o['numero_orden']} · Informe validado el {lima(d.get('validado_at'))}", s["capsub"])]
    story += seccion("DATOS DEL PACIENTE")
    story.append(grilla([("Apellidos y nombres", o["paciente"]), ("DNI", o.get("dni")), ("N° de historia clínica", o["historia"]),
                         ("Sexo", SEXO.get(o["sexo"], o["sexo"])), ("Edad al estudio", edad(o["fecha_nacimiento"], ref)),
                         ("Financiamiento", o["fuente_financiamiento"])]))
    story += seccion("DATOS DEL ESTUDIO")
    story.append(grilla([("Médico solicitante", o["medico"]), ("Procedencia", o["servicio"]),
                         ("Tipo de atención", SERVICIO.get(o.get("tipo_servicio"), o.get("tipo_servicio"))),
                         ("Fecha programada", lima(d["fecha"])), ("Toma del estudio", lima(d.get("toma_at"))),
                         ("Tecnólogo responsable", d["tecnico"])]))
    story.append(Spacer(1, 3))
    story.append(grilla([("Indicación clínica", o.get("indicacion_clinica"))], cols=1))

    story += seccion("RESULTADO")
    for i in d["items"]:
        chip = Table([[_p((i.get("modalidad") or "ESTUDIO").upper(), s["mod"])]], colWidths=[34 * mm])
        chip.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL), ("TOPPADDING", (0, 0), (-1, -1), 2),
                                  ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
        cab = Table([[chip, _p(" · ".join(filter(None, [i["nombre"], i.get("parte_cuerpo")])), s["est"])]],
                    colWidths=[37 * mm, ancho - 37 * mm])
        cab.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                 ("LINEBELOW", (0, 0), (-1, -1), 0.8, TEAL), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        imp = Table([[[_p("IMPRESIÓN DIAGNÓSTICA", s["lbl"]), Spacer(1, 2), _p(i.get("impresion_diagnostica"), s["imp"])]]], colWidths=[ancho])
        imp.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL_SOFT), ("LINEBEFORE", (0, 0), (0, -1), 3, TEAL),
                                 ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6),
                                 ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
        story += [Spacer(1, 4), cab, _p("TÉCNICA", s["h"]), _p(i.get("tecnica") or "No consignada.", s["txt"]),
                  _p("HALLAZGOS", s["h"]), _p(i.get("hallazgos"), s["txt"]), Spacer(1, 5), imp, Spacer(1, 6)]

    v = validador or {}
    firma = Table([[_p("INFORME VALIDADO POR", s["lbl"]), _p("PROFESIÓN / COLEGIATURA", s["lbl"]), _p("FECHA Y HORA", s["lbl"])],
                   [_p(v.get("nombre") or d.get("validado_por"), s["val"]),
                    _p(" · ".join(filter(None, [v.get("profesion"), v.get("colegiatura")])) or "—", s["val"]),
                    _p(lima(d.get("validado_at")), s["val"])]], colWidths=[ancho * 0.4, ancho * 0.35, ancho * 0.25])
    firma.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, LINE), ("LINEBELOW", (0, 0), (-1, 0), 0.3, LINE),
                               ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 4),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    story += [Spacer(1, 6), KeepTogether([firma, Spacer(1, 2),
              _p("Validación electrónica registrada en el sistema; no constituye firma digital con certificado. "
                 "Este informe forma parte de la historia clínica del paciente y es confidencial (Ley N° 29733).", s["nota"])])]

    logo = None
    if hospital and (hospital.logo_url or "").startswith("data:image/png;base64,"):
        try:
            logo = ImageReader(BytesIO(base64.b64decode(hospital.logo_url.split(",", 1)[1])))
        except (ValueError, OSError):
            logo = None
    nombre_hosp = (hospital.name if hospital else "Hospital").upper()
    emitido = datetime.now(LIMA).strftime("%d/%m/%Y %H:%M")

    def pagina(c, doc):
        c.saveState()
        w, h = A4
        x0, x1 = 16 * mm, w - 16 * mm
        if logo:
            iw, ih = logo.getSize()
            k = min(26 / ih, 60 / iw)
            c.drawImage(logo, x0, h - 14 * mm - ih * k + 8, iw * k, ih * k, mask="auto")
        tx = x0 + (66 if logo else 0)
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(tx, h - 12 * mm, nombre_hosp[:60])
        c.setFont("Helvetica", 7.5)
        c.setFillColor(INK_SOFT)
        c.drawString(tx, h - 16 * mm, "SERVICIO DE IMAGENOLOGÍA · Documento confidencial")
        # NTS 139, 4.2.6: nombres y apellidos y N° de HC en cada hoja.
        c.setFillColor(TEAL_SOFT)
        c.roundRect(x1 - 78 * mm, h - 19 * mm, 78 * mm, 12 * mm, 2 * mm, stroke=0, fill=1)
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 8)
        c.drawRightString(x1 - 3 * mm, h - 11.5 * mm, f"N° HC {o['historia'] or '—'}")
        c.setFont("Helvetica", 7.5)
        c.drawRightString(x1 - 3 * mm, h - 15.5 * mm, (o["paciente"] or "")[:48])
        c.setStrokeColor(TEAL)
        c.line(x0, h - 21 * mm, x1, h - 21 * mm)
        c.setStrokeColor(LINE)
        c.line(x0, 14 * mm, x1, 14 * mm)
        c.setFont("Helvetica", 7)
        c.setFillColor(INK_SOFT)
        c.drawString(x0, 10 * mm, f"{d['numero']} · Emitido: {emitido} (Lima)")
        c.drawRightString(x1, 10 * mm, f"Página {doc.page}")
        c.restoreState()

    out = BytesIO()
    SimpleDocTemplate(out, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=25 * mm, bottomMargin=18 * mm,
                      title=f"Informe de imagenología {d['numero']}", author=hospital.name if hospital else "Hospital"
                      ).build(story, onFirstPage=pagina, onLaterPages=pagina)
    return out.getvalue()
