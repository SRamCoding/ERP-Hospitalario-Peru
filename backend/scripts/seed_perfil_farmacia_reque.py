"""Perfil de Farmacia en el Hospital Reque (pruebas).

Reutiliza el rol SIGARH FARMACEUTICO ya existente (módulo farmacia completo:
recetas y dispensación, movimientos de almacén, saldos, farmacotecnia y
reportes), deja el perfil con un nombre institucional y crea la cuenta
'farmaceutico.qa' vinculada al Químico Farmacéutico real del catálogo
(profesión QFA, colegiado y habilitado) vía SIGARH (hospital_users.guardar).
La contraseña se imprime una sola vez.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_perfil_farmacia_reque
"""
import asyncio
import json

from sqlalchemy import select

from app.sigarh.mantenimiento.models import PerfilUsuario, Profesion, RolSistema
from app.sigarh.rrhh.models import Empleado
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID, cuenta

MODULOS = ["farmacia"]


async def run():
    async with get_sm()() as db:
        rol = await db.scalar(select(RolSistema).where(RolSistema.tenant_id == TID, RolSistema.tipo_usuario == "farmaceutico",
                                                       RolSistema.is_active.is_(True)))
        if not rol:
            rol = RolSistema(tenant_id=TID, codigo="FARMACEUTICO", nombre="Farmacéutico", panel="app", tipo_usuario="farmaceutico",
                             modulos_permitidos=json.dumps(MODULOS), grupos_ocupacionales_permitidos="[]", permisos_accion="[]", is_active=True)
            db.add(rol)
            await db.commit()
        if json.loads(rol.modulos_permitidos or "[]") != MODULOS:
            rol.modulos_permitidos = json.dumps(MODULOS)
        perfil = await db.scalar(select(PerfilUsuario).where(PerfilUsuario.tenant_id == TID, PerfilUsuario.rol_sistema_id == rol.id))
        if not perfil:
            perfil = PerfilUsuario(tenant_id=TID, rol_sistema_id=rol.id, is_active=True, nombre="Químico farmacéutico")
            db.add(perfil)
        perfil.nombre = "Químico farmacéutico"
        perfil.descripcion = "Dispensación de recetas, almacén, saldos, farmacotecnia y reportes de farmacia"
        perfil.modulos_acceso = json.dumps(MODULOS)
        await db.commit()

        qfa = await db.scalar(select(Profesion).where(Profesion.tenant_id == TID, Profesion.codigo == "QFA"))
        emp = await db.scalar(select(Empleado).where(Empleado.tenant_id == TID, Empleado.profesion_id == qfa.id,
            Empleado.is_active.is_(True), Empleado.habilitado_colegio.is_(True)).order_by(Empleado.created_at))
        if not emp:
            raise SystemExit("No hay Químico Farmacéutico (QFA) activo y habilitado en SIGARH > RR.HH.")
        user, password = await cuenta(db, emp, perfil.id, "farmaceutico.qa")
        print(f"Rol {rol.codigo} / perfil '{perfil.nombre}' con módulos {MODULOS}")
        print(f"Empleado vinculado: {emp.nombre_completo} (colegiatura {emp.numero_colegiatura})")
        if password:
            print(f"Cuenta de Farmacia (Reque): farmaceutico.qa  ó  farmaceutico.qa@hospitalreque.test  /  {password}")
        else:
            print("La cuenta farmaceutico.qa ya existía; no se cambió su contraseña.")


def get_sm():
    from app.core.tenant_db import get_tenant_sessionmaker
    return get_tenant_sessionmaker(DB_REQUE)


if __name__ == "__main__":
    asyncio.run(run())
