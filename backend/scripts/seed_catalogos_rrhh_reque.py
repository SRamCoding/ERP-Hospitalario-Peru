"""Catálogos de RR.HH. del Hospital Reque (solo Reque): motivos de justificación
y tolerancias de asistencia.

Son valores de CONFIGURACIÓN institucional de referencia, no normativa: cada
hospital los ajusta a su reglamento interno desde SIGARH > Recursos Humanos.
Idempotente (identifica motivos por código y tolerancias por grupo ocupacional).
También vincula a su motivo las vacaciones/licencias/justificaciones de la demo
del escritorio SIGARH (registrado_por = "Oficina de RR. HH.") que no tengan uno.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_catalogos_rrhh_reque
"""
import asyncio

from sqlalchemy import select

import main  # noqa: F401
from app.core.tenant_db import get_tenant_sessionmaker
from app.sigarh.mantenimiento.models import GrupoOcupacional
from app.sigarh.rrhh.models import Justificacion, MotivoJustificacion, Tolerancia
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID

MOTIVOS = [
    ("VAC", "Vacaciones", "Goce del descanso vacacional programado en el rol anual."),
    ("DM", "Descanso médico", "Incapacidad temporal para el trabajo sustentada con certificado médico."),
    ("ENF-FAM", "Enfermedad grave de familiar directo", "Atención de familiar directo con enfermedad grave, sustentada con documento médico."),
    ("FALL", "Fallecimiento de familiar", "Duelo por fallecimiento de familiar directo, sustentado con acta o certificado de defunción."),
    ("MAT", "Licencia por maternidad", "Descanso pre y post natal de la trabajadora gestante."),
    ("PAT", "Licencia por paternidad", "Licencia del trabajador por nacimiento de su hijo(a)."),
    ("LACT", "Permiso por lactancia materna", "Permiso diario de la madre trabajadora durante el periodo de lactancia."),
    ("CAP", "Capacitación oficializada", "Participación en capacitación autorizada por la institución."),
    ("COM", "Comisión de servicio", "Actividad oficial fuera de la sede, autorizada por el jefe inmediato."),
    ("CIT", "Citación judicial, policial o administrativa", "Asistencia a citación de autoridad, sustentada con la notificación."),
    ("ONO", "Onomástico", "Día libre por onomástico, según reglamento interno."),
    ("OTR", "Otros debidamente sustentados", "Otros motivos con sustento documentario, a evaluación del jefe inmediato."),
]
# (minutos por marcación, minutos acumulados por día) — referenciales, por grupo ocupacional.
TOLERANCIA = (10, 15)
# Motivo para las justificaciones de la demo según su descripción.
MOTIVO_DEMO = {
    "Vacaciones programadas (rol anual)": "VAC", "Vacaciones programadas": "VAC", "Solicitud de vacaciones": "VAC",
    "Licencia por enfermedad con certificado médico": "DM", "Licencia por capacitación": "CAP",
    "Licencia por motivos familiares": "ENF-FAM", "Justificación de inasistencia": "DM", "Justificación de tardanza": "CIT",
}


async def run():
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        motivos = {}
        for codigo, nombre, desc in MOTIVOS:
            m = await db.scalar(select(MotivoJustificacion).where(MotivoJustificacion.tenant_id == TID, MotivoJustificacion.codigo == codigo))
            if not m:
                m = MotivoJustificacion(tenant_id=TID, codigo=codigo, is_active=True)
                db.add(m)
            m.nombre, m.descripcion = nombre, desc
            motivos[codigo] = m
        await db.flush()

        grupos = (await db.scalars(select(GrupoOcupacional).where(GrupoOcupacional.tenant_id == TID).order_by(GrupoOcupacional.nombre))).all()
        for g in grupos:
            t = await db.scalar(select(Tolerancia).where(Tolerancia.tenant_id == TID, Tolerancia.grupo_ocupacional_id == g.id,
                                                         Tolerancia.dependencia_id.is_(None)))
            if not t:
                t = Tolerancia(tenant_id=TID, grupo_ocupacional_id=g.id, is_active=True)
                db.add(t)
            t.nombre = f"Tolerancia de ingreso - {g.nombre}"
            t.minutos_tolerancia, t.minutos_tolerancia_dia = TOLERANCIA

        vinculadas = 0
        for j in (await db.scalars(select(Justificacion).where(Justificacion.tenant_id == TID, Justificacion.registrado_por == "Oficina de RR. HH.",
                                                               Justificacion.motivo_id.is_(None)))).all():
            codigo = MOTIVO_DEMO.get(j.descripcion or "")
            if codigo:
                j.motivo_id = motivos[codigo].id
                vinculadas += 1
        await db.commit()
        print(f"Reque: {len(MOTIVOS)} motivos de justificación, {len(grupos)} tolerancias "
              f"({TOLERANCIA[0]} min por marcación / {TOLERANCIA[1]} min al día), {vinculadas} justificaciones demo vinculadas a su motivo.")


if __name__ == "__main__":
    asyncio.run(run())
