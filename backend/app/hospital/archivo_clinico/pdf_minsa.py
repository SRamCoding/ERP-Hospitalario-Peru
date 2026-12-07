"""Historia clínica en PDF con la estructura de la NTS N° 139-MINSA/2018/DGAIN
"Norma Técnica de Salud para la Gestión de la Historia Clínica" (RM N° 214-2018/MINSA,
modificada por RM N° 265-2018/MINSA).

- 4.2.6: cada página lleva nombres y apellidos del paciente y N° de HC en un
  lugar uniforme (encabezado).
- 5.1.1: estructura básica: identificación del paciente (con datos de la IPRESS),
  registro de la atención e información complementaria.
- 5.2.1 (1.2, hospitales): contenido mínimo de la consulta externa: fecha y
  hora, enfermedad actual, antecedentes, examen físico (funciones vitales),
  diagnósticos CIE-10, plan de trabajo, tratamiento, próxima cita y firma, sello
  y colegiatura.
- 4.2.9: diagnósticos CIE-10 con su tipo: Presuntivo (P), Definitivo (D) o Repetitivo (R).
- 4.2.1: fecha, hora, nombres y apellidos, firma, colegiatura y registro de
  especialidad del profesional.

Un dato exigido que el sistema no captura se imprime como "No registrado", nunca
se inventa. Si la atención está firmada, su contenido sale de la evidencia de
cierre (lo que el médico firmó), no del registro vivo.
"""
import base64
import uuid
from datetime import datetime, timezone
from io import BytesIO
from xml.sax.saxutils import escape

from sqlalchemy import select
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak

from app.hospital.archivo_clinico.pdf import LIMA, scalar, label, evidence_status

NAVY = colors.HexColor("#081b3d")
TEAL = colors.HexColor("#009eb2")
TEAL_SOFT = colors.HexColor("#e9f7f9")
INK = colors.HexColor("#1b2733")
INK_SOFT = colors.HexColor("#58697d")
LINE = colors.HexColor("#d5dee7")
AMBER = colors.HexColor("#b8862b")
NR = "No registrado"
TIPO_DX = {"presuntivo": "P", "definitivo": "D", "repetitivo": "R"}
ANTECEDENTES = [("antecedente_patologico", "Patológicos"), ("antecedente_quirurgico", "Quirúrgicos"),
                ("antecedente_alergias", "Alergias"), ("antecedentes_obstetricos", "Gineco-obstétricos"),
                ("antecedente_familiares", "Familiares"), ("antecedente_otros", "Otros")]


def talla_cm(talla):
    """Triaje.talla se define en cm, pero hay registros en metros (ej. 1.65):
    ninguna persona mide menos de 3 cm, así que un valor < 3 se toma como metros."""
    if not talla:
        return None
    return round(talla * 100, 1) if talla < 3 else talla


def _edad(nacimiento, a_la_fecha):
    if not nacimiento:
        return NR
    ref = a_la_fecha.date() if isinstance(a_la_fecha, datetime) else a_la_fecha
    anios = ref.year - nacimiento.year - ((ref.month, ref.day) < (nacimiento.month, nacimiento.day))
    return f"{anios} años"


async def collect_consultas(db, tenant_id, patient_id):
    """Atenciones de consulta externa del paciente con todo lo que pide el formato."""
    from app.hospital.consulta_externa.models import (AtencionMedica, AtencionDiagnostico, Cita, ProgramacionMedica,
        Triaje, Receta, RecetaItem, OrdenLaboratorio, OrdenLaboratorioItem, OrdenImagen, OrdenImagenItem,
        Interconsulta, Referencia)
    from app.sigarh.general.models import DiagnosticoCIE10
    from app.sigarh.rrhh.models import Empleado, Especialidad, EmpleadoEspecialidad
    from app.sigarh.mantenimiento.models import Servicio
    from app.sigarh.laboratorio.models import ExamenLaboratorio
    from app.sigarh.imagenologia.models import ExamenImagenologia
    from app.sigarh.config_farmacia.models import Medicamento

    rows = (await db.execute(select(AtencionMedica, Cita, ProgramacionMedica)
        .join(Cita, Cita.id == AtencionMedica.cita_id)
        .join(ProgramacionMedica, ProgramacionMedica.id == Cita.programacion_medica_id)
        .where(AtencionMedica.tenant_id == tenant_id, Cita.patient_id == patient_id)
        .order_by(ProgramacionMedica.fecha, Cita.hora_inicio))).all()
    consultas = []
    for at, cita, prog in rows:
        ev = at.cierre_evidencia or {}
        firmado = at.estado == "firmado" and isinstance(ev.get("contenido"), dict)
        c = ev.get("contenido") if firmado else {}
        dato = (lambda k: c.get(k)) if firmado else (lambda k: getattr(at, k, None))

        medico = await db.get(Empleado, prog.medico_id) if prog.medico_id else None
        especialidad = await db.get(Especialidad, prog.especialidad_id) if prog.especialidad_id else None
        servicio = await db.get(Servicio, prog.servicio_id) if prog.servicio_id else None
        rne = await db.scalar(select(EmpleadoEspecialidad.numero_rne).where(
            EmpleadoEspecialidad.empleado_id == prog.medico_id, EmpleadoEspecialidad.especialidad_id == prog.especialidad_id)
        ) if prog.medico_id and prog.especialidad_id else None

        if firmado:
            vitales = c.get("triaje") or {}
            dx_refs = [(d.get("id"), d.get("tipo")) for d in c.get("diagnosticos") or []]
        else:
            tr = await db.scalar(select(Triaje).where(Triaje.cita_id == cita.id))
            vitales = {k: getattr(tr, k) for k in ("pulso", "temperatura", "presion_sistolica", "presion_diastolica",
                "frecuencia_cardiaca", "frecuencia_respiratoria", "peso", "talla", "saturacion_o2")} if tr else {}
            dx_refs = [(str(d.diagnostico_cie10_id), d.tipo) for d in (await db.scalars(
                select(AtencionDiagnostico).where(AtencionDiagnostico.atencion_medica_id == at.id))).all()]
        tr_vivo = await db.scalar(select(Triaje).where(Triaje.cita_id == cita.id))
        diagnosticos = []
        for dxid, tipo in dx_refs:
            try:
                cie = await db.scalar(select(DiagnosticoCIE10).where(DiagnosticoCIE10.id == uuid.UUID(str(dxid)),
                                                                   DiagnosticoCIE10.tenant_id == tenant_id))
            except (ValueError, TypeError):
                cie = None
            diagnosticos.append((cie.codigo_cie10 if cie else "—", cie.descripcion if cie else "Referencia no disponible",
                                 TIPO_DX.get((tipo or "").lower(), tipo or "—")))

        examenes = []
        for orden in (await db.scalars(select(OrdenLaboratorio).where(OrdenLaboratorio.atencion_medica_id == at.id))).all():
            nombres = (await db.scalars(select(ExamenLaboratorio.nombre).join(OrdenLaboratorioItem,
                OrdenLaboratorioItem.examen_id == ExamenLaboratorio.id).where(OrdenLaboratorioItem.orden_id == orden.id))).all()
            examenes.append(("Laboratorio", orden.numero_orden, ", ".join(nombres) or "—", orden.indicacion_clinica))
        for orden in (await db.scalars(select(OrdenImagen).where(OrdenImagen.atencion_medica_id == at.id))).all():
            nombres = (await db.scalars(select(ExamenImagenologia.nombre).join(OrdenImagenItem,
                OrdenImagenItem.examen_id == ExamenImagenologia.id).where(OrdenImagenItem.orden_id == orden.id))).all()
            examenes.append(("Imágenes", orden.numero_orden, ", ".join(nombres) or "—", orden.indicacion_clinica))

        medicacion = []
        for receta in (await db.scalars(select(Receta).where(Receta.atencion_medica_id == at.id))).all():
            for item, med in (await db.execute(select(RecetaItem, Medicamento).join(Medicamento, Medicamento.id == RecetaItem.medicamento_id)
                                              .where(RecetaItem.receta_id == receta.id))).all():
                nombre = " ".join(filter(None, [med.dci or med.nombre_comercial, med.concentracion, med.forma_farmaceutica]))
                medicacion.append((receta.numero_receta, nombre, item.cantidad, item.dosis, item.frecuencia,
                                   med.via_administracion, f"{item.duracion_dias} días" if item.duracion_dias else None, item.indicaciones))

        interconsultas = []
        for ic in (await db.scalars(select(Interconsulta).where(Interconsulta.atencion_medica_id == at.id))).all():
            esp = await db.get(Especialidad, ic.especialidad_destino_id)
            interconsultas.append(f"{esp.nombre if esp else 'Especialidad'}: {ic.motivo}{' (urgente)' if ic.urgente else ''} — {ic.estado}")
        referencias = [f"{r.numero_referencia} → {r.nombre_ipress_destino or 'IPRESS de destino'}"
                       f"{' (' + r.especialidad_destino + ')' if r.especialidad_destino else ''}: {r.motivo} — {r.estado}"
                       for r in (await db.scalars(select(Referencia).where(Referencia.atencion_medica_id == at.id))).all()]

        consultas.append({
            "fecha": prog.fecha, "hora": cita.hora_inicio, "numero_cuenta": cita.numero_cuenta,
            "servicio": servicio.nombre if servicio else None, "especialidad": especialidad.nombre if especialidad else None,
            "firmado": at.estado == "firmado", "firmado_at": at.firmado_at, "evidencia": ev,
            "motivo_consulta": dato("motivo_consulta"), "enfermedad_actual": dato("enfermedad_actual"),
            "examen_clinico": dato("examen_clinico"), "plan_tratamiento": dato("plan_tratamiento"),
            "observaciones": dato("observaciones"), "destino": dato("destino_atencion"),
            "indicaciones_alta": dato("indicaciones_alta"), "antecedentes": dato("antecedentes_snapshot") or {},
            "vitales": vitales, "perimetro_abdominal": tr_vivo.perimetro_abdominal if tr_vivo else None,
            "diagnosticos": diagnosticos, "examenes": examenes, "medicacion": medicacion,
            "interconsultas": interconsultas, "referencias": referencias,
            "medico": (ev.get("medico_nombre") if firmado else None) or (medico.nombre_completo if medico else None),
            "colegiatura": (ev.get("colegiatura") if firmado else None) or (medico.numero_cmp or medico.numero_colegiatura if medico else None),
            "rne": rne, "atencion_id": str(at.id), "cita_id": str(cita.id),
            "receta_ids": [str(r) for r in (await db.scalars(select(Receta.id).where(Receta.atencion_medica_id == at.id))).all()],
        })
    return consultas


def render(record, patient, entries, lookup, hospital, complete=True, consultas=None):
    output = BytesIO()
    st = {
        "sec": ParagraphStyle("sec", fontName="Helvetica-Bold", fontSize=9.5, leading=12, textColor=colors.white),
        "sub": ParagraphStyle("sub", fontName="Helvetica-Bold", fontSize=9, leading=11.5, textColor=NAVY, spaceBefore=6, spaceAfter=3, keepWithNext=1),
        "lbl": ParagraphStyle("lbl", fontName="Helvetica-Bold", fontSize=6.8, leading=8.5, textColor=INK_SOFT, keepWithNext=1),
        "val": ParagraphStyle("val", fontName="Helvetica", fontSize=8.6, leading=11, textColor=INK),
        "nr": ParagraphStyle("nr", fontName="Helvetica-Oblique", fontSize=8.3, leading=11, textColor=AMBER),
        "txt": ParagraphStyle("txt", fontName="Helvetica", fontSize=8.6, leading=11.8, textColor=INK),
        "th": ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=7.5, leading=9, textColor=NAVY),
        "td": ParagraphStyle("td", fontName="Helvetica", fontSize=8, leading=10, textColor=INK),
        "cap": ParagraphStyle("cap", fontName="Helvetica-Bold", fontSize=9.2, leading=12, textColor=NAVY),
        "nota": ParagraphStyle("nota", fontName="Helvetica-Oblique", fontSize=7, leading=9, textColor=INK_SOFT),
        "gen": ParagraphStyle("gen", fontName="Helvetica", fontSize=8, leading=10.5, textColor=INK, spaceAfter=2),
        "genh": ParagraphStyle("genh", fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=NAVY, spaceBefore=5, spaceAfter=2),
    }
    ancho = A4[0] - 2 * 16 * mm
    story = []

    def P(text, style="val"):
        return Paragraph(escape(str(text)).replace("\n", "<br/>"), st[style])

    def V(value):
        """Valor o 'No registrado' resaltado (dato exigido que el sistema no tiene)."""
        texto = scalar(value) if not isinstance(value, str) else (value.strip() or NR)
        return P(texto, "nr" if texto == NR else "val")

    def seccion(titulo):
        t = Table([[P(titulo, "sec")]], colWidths=[ancho])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), NAVY), ("LEFTPADDING", (0, 0), (-1, -1), 6),
                               ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        story.extend([Spacer(1, 8), t, Spacer(1, 5)])

    def grilla(pares, cols=3):
        celdas = [[P(k.upper(), "lbl"), V(v)] for k, v in pares]
        while len(celdas) % cols:
            celdas.append("")
        filas = [celdas[i:i + cols] for i in range(0, len(celdas), cols)]
        t = Table(filas, colWidths=[ancho / cols] * cols)
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), 0.3, LINE),
                               ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                               ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        return t

    def tabla(cabecera, filas, anchos):
        data = [[P(h, "th") for h in cabecera]] + [[P(scalar(c) if c not in (None, "") else "—", "td") for c in f] for f in filas]
        t = Table(data, colWidths=anchos, repeatRows=1)
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), TEAL_SOFT), ("GRID", (0, 0), (-1, -1), 0.3, LINE),
                               ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 3),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
        return t

    def ubigeo(*keys):
        partes = [lookup.get((fk_tabla(k), str(patient.get(k)))) for k in keys if patient.get(k)]
        return " / ".join(p.split(" / ")[-1] if p else "" for p in partes if p) or None

    def fk_tabla(key):
        from app.core.database import Base
        col = Base.metadata.tables["patients"].c[key]
        return next(iter(col.foreign_keys)).column.table.name

    nombre = ", ".join(filter(None, [" ".join(filter(None, [patient.get("last_name_paterno"), patient.get("last_name_materno")])),
                                     " ".join(filter(None, [patient.get("first_name"), patient.get("second_name")]))]))
    ahora = datetime.now(timezone.utc)
    sexo = {"M": "Masculino", "F": "Femenino"}.get(patient.get("gender"), patient.get("gender"))
    domicilio = ", ".join(filter(None, [patient.get("address"), ubigeo("district_id", "province_id", "department_id")]))
    nacimiento_lugar = (domicilio if patient.get("birth_same_as_address") else
                        ubigeo("birth_district_id", "birth_province_id", "birth_department_id") or patient.get("birth_country"))

    # ── I. IDENTIFICACIÓN (NTS 139, 5.1.1) ──────────────────────────────
    story.append(P("HISTORIA CLÍNICA", "cap"))
    story.append(P("Formato conforme a la NTS N° 139-MINSA/2018/DGAIN — Gestión de la Historia Clínica", "nota"))
    seccion("I. IDENTIFICACIÓN DEL PACIENTE")
    story.append(grilla([
        ("Apellidos y nombres", nombre), ("Tipo y N° de documento", f"{patient.get('document_type') or 'DNI'} {patient.get('dni') or ''}".strip() if patient.get("dni") else None),
        ("N° de historia clínica", record.record_number),
        ("Sexo", sexo), ("Fecha de nacimiento", patient.get("birth_date")), ("Edad", _edad(patient.get("birth_date"), ahora.astimezone(LIMA))),
        ("Lugar de nacimiento", nacimiento_lugar), ("Procedencia / domicilio", domicilio or None), ("Estado civil", patient.get("marital_status")),
        ("Grado de instrucción", patient.get("education_level")), ("Ocupación", patient.get("occupation")), ("Pertenencia étnica", patient.get("ethnicity")),
        ("Idioma", patient.get("language")), ("Religión", None), ("Grupo sanguíneo y factor Rh", None),
        ("Teléfono", patient.get("phone")), ("Seguro", patient.get("insurance_type")), ("N° de afiliación", patient.get("insurance_number")),
        ("Familiar / acompañante responsable", None), ("Apertura de la HC", getattr(record, "created_at", None)), ("Ubicación del archivo", getattr(record, "location", None)),
    ]))
    if record.previous_record_numbers:
        story.append(Spacer(1, 3))
        story.append(P("N° de HC anteriores: " + ", ".join(record.previous_record_numbers), "nota"))
    story.append(Spacer(1, 4))
    story.append(P("DATOS DE LA IPRESS", "sub"))
    story.append(grilla([("Establecimiento", hospital.get("name")), ("RUC", hospital.get("ruc")),
                         ("Categoría / nivel", hospital.get("hospital_level")), ("Código RENIPRESS", None),
                         ("Dirección", hospital.get("address")), ("Teléfono", hospital.get("phone"))]))

    story.append(Spacer(1, 3))
    story.append(grilla([("Observaciones de la historia clínica", record.notes)], cols=1))

    if complete:
        seccion("II. ANTECEDENTES (registro vigente del paciente)")
        story.append(grilla([(t, patient.get(k)) for k, t in ANTECEDENTES], cols=2))

        seccion("III. REGISTRO DE LA ATENCIÓN — CONSULTA EXTERNA")
        if not consultas:
            story.append(P("No hay atenciones de consulta externa registradas.", "txt"))
        for c in consultas or []:
            estado = "Firmada" if c["firmado"] else "BORRADOR — SIN FIRMA"
            cab = Table([[P(f"{scalar(c['fecha'])}  ·  {c['hora']}", "cap"),
                          P(" · ".join(filter(None, [c["especialidad"], c["servicio"], f"Cuenta {c['numero_cuenta']}" if c["numero_cuenta"] else None, estado])), "val")]],
                        colWidths=[ancho * 0.32, ancho * 0.68])
            cab.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TEAL_SOFT), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                     ("LINEABOVE", (0, 0), (-1, 0), 1.2, TEAL), ("TOPPADDING", (0, 0), (-1, -1), 5),
                                     ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
            story.extend([Spacer(1, 6), cab])

            story.append(P("1. Enfermedad actual", "sub"))
            story.append(grilla([("Motivo de consulta", c["motivo_consulta"]), ("Tiempo de enfermedad", None),
                                 ("Funciones biológicas", None)]))
            story.append(Spacer(1, 2))
            story.append(grilla([("Síntomas y signos principales / relato", c["enfermedad_actual"])], cols=1))

            story.append(P("2. Antecedentes documentados en la atención", "sub"))
            story.append(grilla([(t, (c["antecedentes"] or {}).get(k)) for k, t in ANTECEDENTES], cols=3))

            story.append(P("3. Examen físico", "sub"))
            v = c["vitales"] or {}
            pa = f"{v.get('presion_sistolica')}/{v.get('presion_diastolica')} mmHg" if v.get("presion_sistolica") else None
            talla = talla_cm(v.get("talla"))
            imc = round(v["peso"] / ((talla / 100) ** 2), 1) if v.get("peso") and talla else None
            story.append(tabla(["P. arterial", "F. cardiaca", "F. respiratoria", "Temperatura", "Sat. O2", "Peso", "Talla", "IMC"],
                [[pa, f"{v['frecuencia_cardiaca']} lpm" if v.get("frecuencia_cardiaca") else None,
                  f"{v['frecuencia_respiratoria']} rpm" if v.get("frecuencia_respiratoria") else None,
                  f"{v['temperatura']} °C" if v.get("temperatura") else None, f"{v['saturacion_o2']} %" if v.get("saturacion_o2") else None,
                  f"{v['peso']} kg" if v.get("peso") else None, f"{talla:g} cm" if talla else None, imc]],
                [ancho / 8] * 8))
            story.append(Spacer(1, 3))
            story.append(grilla([("Examen general y regional", c["examen_clinico"])], cols=1))

            story.append(P("4. Diagnósticos (CIE-10)  —  P: presuntivo · D: definitivo · R: repetitivo", "sub"))
            story.append(tabla(["Código", "Descripción", "Tipo"], c["diagnosticos"] or [["—", "Sin diagnósticos registrados", "—"]],
                               [ancho * 0.14, ancho * 0.74, ancho * 0.12]))

            story.append(P("5. Plan de trabajo", "sub"))
            story.append(P("Exámenes de ayuda diagnóstica", "lbl"))
            if c["examenes"]:
                story.append(tabla(["Área", "N° de orden", "Estudios / exámenes", "Indicación clínica"], c["examenes"],
                                   [ancho * 0.13, ancho * 0.22, ancho * 0.33, ancho * 0.32]))
            else:
                story.append(P("Ninguno solicitado.", "td"))
            story.append(Spacer(1, 3))
            story.append(grilla([("Interconsultas", "\n".join(c["interconsultas"]) or "Ninguna"),
                                 ("Referencia a otra IPRESS", "\n".join(c["referencias"]) or "Ninguna")], cols=2))

            story.append(P("6. Tratamiento", "sub"))
            story.append(grilla([("Plan terapéutico", c["plan_tratamiento"])], cols=1))
            if c["medicacion"]:
                story.append(Spacer(1, 3))
                story.append(tabla(["Receta", "Medicamento (DCI, concentración, forma)", "Cant.", "Dosis", "Frecuencia", "Vía", "Duración"],
                                   [m[:7] for m in c["medicacion"]],
                                   [ancho * 0.14, ancho * 0.32, ancho * 0.07, ancho * 0.12, ancho * 0.13, ancho * 0.1, ancho * 0.12]))

            story.append(P("7. Destino e indicaciones", "sub"))
            story.append(grilla([("Destino", c["destino"]), ("Fecha de próxima cita", None),
                                 ("Indicaciones", c["indicaciones_alta"])]))

            ev = c["evidencia"] or {}
            firma = [[P("PROFESIONAL RESPONSABLE", "lbl"), P("COLEGIATURA / RNE", "lbl"), P("FIRMA", "lbl")],
                     [V(c["medico"]), P(f"CMP {c['colegiatura'] or '—'}  ·  RNE {c['rne'] or '—'}", "val"),
                      Paragraph(f"Firmada electrónicamente {escape(scalar(c['firmado_at']))}<br/>{escape(evidence_status(ev))}"
                                f"<br/>SHA-256 {escape((ev.get('sha256') or '')[:24])}…", st["td"]) if c["firmado"] else P(estado, "nr")]]
            tf = Table(firma, colWidths=[ancho * 0.36, ancho * 0.26, ancho * 0.38])
            tf.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, LINE), ("LINEBELOW", (0, 0), (-1, 0), 0.3, LINE),
                                    ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 4),
                                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
            story.extend([Spacer(1, 5), KeepTogether([tf, Spacer(1, 2),
                P("Firma electrónica simple (Ley N° 27269); no constituye firma digital con certificado.", "nota")])])

        # ── IV. INFORMACIÓN COMPLEMENTARIA (5.1.1) ─────────────────────
        # Solo se omiten los registros ya presentados en la sección III; una
        # atención que no se pudo estructurar sigue apareciendo aquí.
        hechos = {"atenciones_medicas": {c["atencion_id"] for c in consultas or []},
                  "triajes": {c["cita_id"] for c in consultas or []},
                  "recetas": {r for c in consultas or [] for r in c["receta_ids"]}}
        def presentado(e):
            d = e["data"]
            if e["table"] == "atenciones_medicas":
                return str(d["id"]) in hechos["atenciones_medicas"]
            if e["table"] == "triajes":
                return str(d.get("cita_id")) in hechos["triajes"]
            if e["table"] == "atencion_diagnosticos":
                return str(d.get("atencion_medica_id")) in hechos["atenciones_medicas"]
            if e["table"] == "recetas":
                return str(d["id"]) in hechos["recetas"]
            if e["table"] == "receta_items":
                return str(d.get("receta_id")) in hechos["recetas"]
            return False
        otros = [e for e in entries if not presentado(e)]
        story.append(PageBreak())
        seccion("IV. INFORMACIÓN COMPLEMENTARIA Y OTROS REGISTROS")
        story.append(P("Resultados de exámenes auxiliares, emergencias, hospitalización, referencias, consentimientos y "
                       "demás registros vinculados al paciente, en orden cronológico. Fechas y horas en Lima.", "nota"))
        _complementaria(story, st, sorted(otros, key=lambda e: (str(e["data"].get("created_at") or ""), e["table"])), lookup)

    generado = scalar(datetime.now(timezone.utc))
    logo = None
    if (hospital.get("logo_url") or "").startswith("data:image/png;base64,"):
        try:
            logo = ImageReader(BytesIO(base64.b64decode(hospital["logo_url"].split(",", 1)[1])))
        except (ValueError, OSError):
            logo = None

    def pagina(canvas, doc):
        canvas.saveState()
        w, h = A4
        x0, x1 = 16 * mm, w - 16 * mm
        if logo:
            iw, ih = logo.getSize()
            esc = min(26 / ih, 60 / iw)
            canvas.drawImage(logo, x0, h - 14 * mm - ih * esc + 8, iw * esc, ih * esc, mask="auto")
        tx = x0 + (66 if logo else 0)
        canvas.setFillColor(NAVY)
        canvas.setFont("Helvetica-Bold", 10)
        canvas.drawString(tx, h - 12 * mm, (hospital.get("name") or "Hospital").upper()[:60])
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(INK_SOFT)
        canvas.drawString(tx, h - 16 * mm, "HISTORIA CLÍNICA · Documento confidencial (Ley N° 29733)")
        # NTS 139, 4.2.6: nombres y apellidos y N° de HC visibles en cada hoja.
        canvas.setFillColor(TEAL_SOFT)
        canvas.roundRect(x1 - 78 * mm, h - 19 * mm, 78 * mm, 12 * mm, 2 * mm, stroke=0, fill=1)
        canvas.setFillColor(NAVY)
        canvas.setFont("Helvetica-Bold", 8)
        canvas.drawRightString(x1 - 3 * mm, h - 11.5 * mm, f"N° HC {record.record_number}")
        canvas.setFont("Helvetica", 7.5)
        canvas.drawRightString(x1 - 3 * mm, h - 15.5 * mm, nombre[:48])
        canvas.setStrokeColor(TEAL)
        canvas.setLineWidth(1)
        canvas.line(x0, h - 21 * mm, x1, h - 21 * mm)
        canvas.setStrokeColor(LINE)
        canvas.line(x0, 14 * mm, x1, 14 * mm)
        canvas.setFont("Helvetica", 7)
        canvas.setFillColor(INK_SOFT)
        canvas.drawString(x0, 10 * mm, f"Exportado: {generado}")
        canvas.drawRightString(x1, 10 * mm, f"Página {doc.page}")
        canvas.restoreState()

    SimpleDocTemplate(output, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=25 * mm, bottomMargin=18 * mm,
                      title=f"Historia clínica {record.record_number}", author=hospital.get("name") or "Hospital"
                      ).build(story, onFirstPage=pagina, onLaterPages=pagina)
    return output.getvalue()


def _complementaria(story, st, entries, lookup):
    """Registros de otros módulos, legibles y sin claves internas. Para
    atenciones firmadas usa la evidencia de cierre (lo firmado), igual que el
    expediente anterior."""
    from app.core.database import Base

    def P(text, style="gen"):
        return Paragraph(escape(str(text)).replace("\n", "<br/>"), st[style])

    def valor(tabla, key, value):
        table = Base.metadata.tables.get(tabla) if tabla else None
        if table is not None and key in table.c:
            for fk in table.c[key].foreign_keys:
                return lookup.get((fk.column.table.name, str(value)))
        return value

    def campos(data, tabla=None, nivel=0):
        for key, value in data.items():
            if key in {"id", "tenant_id", "patient_id", "cierre_evidencia", "created_at", "updated_at"} or value in (None, "", [], {}):
                continue
            if key.endswith("_id"):
                value = valor(tabla, key, value)
                if not value:
                    continue
            if isinstance(value, dict):
                story.append(P(label(key), "genh"))
                campos(value, None, nivel + 1)
            elif isinstance(value, list):
                story.append(P(label(key), "genh"))
                for item in value:
                    if isinstance(item, dict):
                        if key == "diagnosticos" and item.get("id"):
                            story.append(P("Diagnóstico (catálogo): " + lookup.get(("sigarh_diagnosticos_cie10", str(item["id"])), str(item["id"]))))
                        campos({k: v for k, v in item.items() if k != "id"}, None, nivel + 1)
                    else:
                        story.append(P("• " + scalar(item)))
            else:
                story.append(P(f"{label(key)}: {scalar(value)}"))

    if not entries:
        story.append(P("Sin otros registros."))
    for e in entries:
        data = e["data"]
        story.append(P(f"{e['title']} — {scalar(data.get('created_at'))}", "genh"))
        ev = data.get("cierre_evidencia")
        es_atencion = e["table"] in {"atenciones_emergencia", "atenciones_medicas"}
        if es_atencion and data.get("estado") == "firmado" and ev and isinstance(ev.get("contenido"), dict):
            story.append(P("ATENCIÓN CERRADA — cierre interno sin certificado digital · " + evidence_status(ev)))
            campos({k: v for k, v in ev["contenido"].items() if k != "estado"})
            campos({k: ev.get(k) for k in ("medico_nombre", "colegiatura")})
        else:
            if es_atencion:
                story.append(P("BORRADOR — SIN FIRMA"))
            campos(data, e["table"])
