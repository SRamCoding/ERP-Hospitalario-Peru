"""Datos de DEMOSTRACIÓN para el escritorio SIGARH del Hospital Reque (solo Reque).

Carga, sobre los empleados reales de Reque:
- Asistencia de las últimas 5 semanas (lunes a viernes, hasta hoy): presentes,
  tardanzas, algunos ausentes y justificados.
- Vacaciones, licencias y justificaciones repartidas en los últimos 6 meses,
  con aprobadas, pendientes y algunas vigentes hoy.
- Papeletas y cambios de turno en varios meses, con pendientes.
- 2 camas "RESERVADA" y 1 en "MANTENIMIENTO" (nunca "OCUPADA": eso lo da una
  hospitalización real).

Todo queda registrado por "Oficina de RR. HH." con numeración institucional (VAC/LIC/JUS/PAP/CT-2026-NNN).
Repetible: antes de cargar, borra la demo anterior.

Uso (desde backend/):
  venv/Scripts/python.exe -m scripts.seed_dashboard_sigarh_reque            # cargar
  venv/Scripts/python.exe -m scripts.seed_dashboard_sigarh_reque --borrar   # quitar la demo
"""
import asyncio
import random
import sys
from datetime import date, datetime, timedelta

from sqlalchemy import delete, select

import main  # noqa: F401
from app.core.tenant_db import get_tenant_sessionmaker
from app.sigarh.infraestructura_hosp.models import Cama
from app.sigarh.movimientos.models import CambioTurno, Papeleta
from app.sigarh.rrhh.models import Empleado, Justificacion, RegistroAsistencia
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID

MARCA = "Oficina de RR. HH."
HOY = date.today()
# Cama no tiene campo para marcar la demo: se fijan por código y solo se
# revierten si siguen en el estado que les puso la demo.
CAMAS_DEMO = {"H30118": "RESERVADA", "H30119": "RESERVADA", "H30120": "MANTENIMIENTO"}


def dias_habiles(desde, hasta):
    d = desde
    while d <= hasta:
        if d.weekday() < 5:
            yield d
        d += timedelta(days=1)


def hace_meses(n, dia):
    m, a = HOY.month - n, HOY.year
    while m <= 0:
        m, a = m + 12, a - 1
    return date(a, m, min(dia, 28))


async def borrar(db):
    for modelo in (RegistroAsistencia, Justificacion, Papeleta, CambioTurno):
        await db.execute(delete(modelo).where(modelo.tenant_id == TID, modelo.registrado_por == MARCA))
    camas = [c for c in (await db.scalars(select(Cama).where(Cama.tenant_id == TID, Cama.codigo.in_(CAMAS_DEMO)))).all()
             if c.estado == CAMAS_DEMO[c.codigo]]
    for c in camas:
        c.estado = "DISPONIBLE"
    await db.commit()
    return len(camas)


async def run(solo_borrar=False):
    rnd = random.Random(20260925)
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        liberadas = await borrar(db)
        if solo_borrar:
            print(f"Demo SIGARH eliminada de Reque ({liberadas} camas devueltas a DISPONIBLE).")
            return
        emps = (await db.scalars(select(Empleado).where(Empleado.tenant_id == TID, Empleado.is_active.is_(True))
                                 .order_by(Empleado.apellido_paterno, Empleado.nombres))).all()
        por_nombre = {e.nombres.split()[0]: e for e in emps}

        def e(nombre):
            return por_nombre.get(nombre) or emps[0]

        # ── Vacaciones / licencias / justificaciones (tipo en sigarh_justificaciones) ──
        movs = [
            # (empleado, tipo, inicio, fin, estado, descripción)
            ("PATRICIA", "vacacion", HOY - timedelta(days=4), HOY + timedelta(days=10), "aprobado", "Vacaciones programadas (rol anual)"),
            ("DIEGO", "vacacion", HOY - timedelta(days=2), HOY + timedelta(days=12), "aprobado", "Vacaciones programadas (rol anual)"),
            ("KAREN", "vacacion", hace_meses(3, 3), hace_meses(3, 17), "aprobado", "Vacaciones programadas"),
            ("JORGE", "vacacion", hace_meses(2, 5), hace_meses(2, 19), "aprobado", "Vacaciones programadas"),
            ("LUCIA", "vacacion", hace_meses(1, 10), hace_meses(1, 24), "aprobado", "Vacaciones programadas"),
            ("MIGUEL", "vacacion", HOY + timedelta(days=20), HOY + timedelta(days=34), "pendiente", "Solicitud de vacaciones"),
            ("ANA", "vacacion", HOY + timedelta(days=35), HOY + timedelta(days=49), "pendiente", "Solicitud de vacaciones"),
            ("ROSA", "licencia", HOY - timedelta(days=1), HOY + timedelta(days=6), "aprobado", "Licencia por enfermedad con certificado médico"),
            ("JOSE", "licencia", hace_meses(4, 8), hace_meses(4, 12), "aprobado", "Licencia por capacitación"),
            ("KAREN", "licencia", hace_meses(1, 2), hace_meses(1, 4), "aprobado", "Licencia por motivos familiares"),
            ("ELISBETH", "licencia", HOY + timedelta(days=7), HOY + timedelta(days=9), "pendiente", "Licencia por capacitación"),
            ("MIGUEL", "justificacion", HOY - timedelta(days=3), HOY - timedelta(days=3), "pendiente", "Justificación de inasistencia"),
            ("ANDREA", "justificacion", HOY - timedelta(days=8), HOY - timedelta(days=8), "pendiente", "Justificación de inasistencia"),
            ("JORGE", "justificacion", hace_meses(5, 14), hace_meses(5, 14), "aprobado", "Justificación de tardanza"),
        ]
        ausencias = {}
        for i, (nom, tipo, ini, fin, estado, desc) in enumerate(movs, 1):
            emp = e(nom)
            db.add(Justificacion(tenant_id=TID, empleado_id=emp.id, tipo=tipo, numero_documento=f"{tipo[:3].upper()}-{HOY.year}-{i:03d}",
                fecha_tramite=min(ini, HOY) - timedelta(days=rnd.randint(3, 10)), fecha_inicio=ini, fecha_fin=fin, descripcion=desc,
                estado=estado, registrado_por=MARCA, revisado_por=MARCA if estado != "pendiente" else None,
                revisado_at=datetime.utcnow() if estado != "pendiente" else None))
            if estado == "aprobado" and tipo != "justificacion":
                ausencias.setdefault(emp.id, []).append((ini, fin))

        # ── Asistencia: últimas 5 semanas, lunes a viernes ──
        lunes = HOY - timedelta(days=HOY.weekday() + 28)
        n_asist = 0
        for dia in dias_habiles(lunes, HOY):
            for emp in emps:
                if any(a <= dia <= b for a, b in ausencias.get(emp.id, [])):
                    continue
                r = rnd.random()
                estado, tarde = "presente", 0
                entrada, salida = f"07:{rnd.randint(15, 30):02d}", f"13:{rnd.randint(30, 45):02d}"
                if r < 0.08:
                    estado, tarde = "tardanza", rnd.randint(5, 25)
                    entrada = f"07:{30 + tarde:02d}" if 30 + tarde < 60 else f"08:{30 + tarde - 60:02d}"
                elif r < 0.12:
                    estado, entrada, salida = "ausente", None, None
                elif r < 0.14:
                    estado, entrada, salida = "justificado", None, None
                db.add(RegistroAsistencia(tenant_id=TID, empleado_id=emp.id, fecha=dia, servicio_texto=None,
                    hora_entrada_programada="07:30", hora_salida_programada="13:30",
                    hora_entrada_real=entrada, hora_salida_real=salida if estado != "ausente" else None,
                    minutos_tardanza=tarde, estado=estado, registrado_por=MARCA))
                n_asist += 1

        # ── Papeletas ──
        motivos = ["asuntos_particulares", "comision", "salud", "tramite_personal"]
        papeletas = [(5, "aprobado"), (4, "aprobado"), (3, "aprobado"), (2, "rechazado"), (1, "aprobado"), (0, "aprobado"), (0, "pendiente"), (0, "pendiente")]
        for i, (meses, estado) in enumerate(papeletas, 1):
            emp = emps[(i * 5) % len(emps)]
            f = hace_meses(meses, rnd.randint(2, 24)) if meses else HOY - timedelta(days=rnd.randint(0, 6))
            db.add(Papeleta(tenant_id=TID, empleado_id=emp.id, motivo=motivos[i % len(motivos)], numero_documento=f"PAP-{HOY.year}-{i:03d}",
                fecha_tramite=f, detalle="Salida durante la jornada", estado=estado,
                hora_salida="10:00" if estado == "aprobado" else None, hora_retorno="11:30" if estado == "aprobado" else None,
                registrado_por=MARCA, revisado_por=MARCA if estado != "pendiente" else None,
                motivo_rechazo="No cuenta con reemplazo en el servicio" if estado == "rechazado" else None, mes_actual=meses == 0))

        # ── Cambios de turno ──
        cambios = [(4, "aprobado"), (2, "aprobado"), (1, "rechazado"), (0, "pendiente")]
        for i, (meses, estado) in enumerate(cambios, 1):
            a, b = emps[(i * 3) % len(emps)], emps[(i * 3 + 1) % len(emps)]
            f = hace_meses(meses, 10 + i) if meses else HOY + timedelta(days=5)
            db.add(CambioTurno(tenant_id=TID, servicio_id=a.servicio_id, numero_documento=f"CT-{HOY.year}-{i:03d}", solicitante_id=a.id,
                fecha_original=f, modalidad_solicitante=a.modalidad, aceptante_id=b.id, fecha_reemplazo=f + timedelta(days=2),
                modalidad_aceptante=b.modalidad, estado=estado, registrado_por=MARCA,
                revisado_por=MARCA if estado != "pendiente" else None,
                motivo_rechazo="Cruce con la programación del servicio" if estado == "rechazado" else None))

        # ── Camas: reservadas y en mantenimiento (nunca "OCUPADA") ──
        camas_txt = []
        for cama in (await db.scalars(select(Cama).where(Cama.tenant_id == TID, Cama.codigo.in_(CAMAS_DEMO),
                                                         Cama.estado == "DISPONIBLE"))).all():
            cama.estado = CAMAS_DEMO[cama.codigo]
            camas_txt.append(f"{cama.codigo}={cama.estado}")
        await db.commit()
        print(f"Demo SIGARH cargada en Reque: {len(emps)} empleados, {n_asist} marcaciones de asistencia, "
              f"{len(movs)} vacaciones/licencias/justificaciones, {len(papeletas)} papeletas, {len(cambios)} cambios de turno.")
        print("Camas:", ", ".join(sorted(camas_txt)) or "sin cambios")


if __name__ == "__main__":
    asyncio.run(run(solo_borrar="--borrar" in sys.argv))
