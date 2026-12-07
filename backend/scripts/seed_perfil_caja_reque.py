"""Perfil de Caja en el Hospital Reque (pruebas).

Reutiliza el rol SIGARH CAJERO ya existente (módulo caja: consulta de cuentas,
apertura/cierre de turno, cobros, comprobantes y reportes). Caja exige que la
cuenta esté vinculada a un empleado para abrir turno, así que crea un empleado
cajero y la cuenta 'cajero.qa' vía SIGARH (hospital_users.guardar), y una caja
física si el hospital no tiene ninguna (sin caja no se puede abrir turno).
No crea tarifas: los precios los define el hospital en SIGARH > Tarifario.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_perfil_caja_reque
"""
import asyncio
import json

from sqlalchemy import select

from app.core.tenant_db import get_tenant_sessionmaker
from app.sigarh.config_financiera.models import Caja
from app.sigarh.mantenimiento.models import PerfilUsuario, Profesion, RolSistema
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID, cuenta, empleado

MODULOS = ["caja"]


async def run():
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        rol = await db.scalar(select(RolSistema).where(RolSistema.tenant_id == TID, RolSistema.tipo_usuario == "cajero",
                                                       RolSistema.is_active.is_(True)))
        if not rol:
            rol = RolSistema(tenant_id=TID, codigo="CAJERO", nombre="Cajero", panel="app", tipo_usuario="cajero",
                             grupos_ocupacionales_permitidos="[]", permisos_accion="[]", is_active=True)
            db.add(rol)
        rol.modulos_permitidos = json.dumps(MODULOS)
        await db.commit()
        perfil = await db.scalar(select(PerfilUsuario).where(PerfilUsuario.tenant_id == TID, PerfilUsuario.rol_sistema_id == rol.id))
        if not perfil:
            perfil = PerfilUsuario(tenant_id=TID, rol_sistema_id=rol.id, is_active=True, nombre="Cajero(a)")
            db.add(perfil)
        perfil.nombre = "Cajero(a)"
        perfil.descripcion = "Consulta de cuentas, apertura y cierre de turno, cobros, comprobantes y reportes de caja"
        perfil.modulos_acceso = json.dumps(MODULOS)
        await db.commit()

        if not await db.scalar(select(Caja.id).where(Caja.tenant_id == TID, Caja.is_active.is_(True)).limit(1)):
            db.add(Caja(tenant_id=TID, nombre="Caja 01 - Admisión", codigo="CJ-01", estado="cerrada", monto_apertura=0.0, is_active=True))
            await db.commit()
            print("Caja física creada: Caja 01 - Admisión (CJ-01)")

        adm = await db.scalar(select(Profesion).where(Profesion.tenant_id == TID, Profesion.codigo == "ADM"))
        emp = await empleado(db, "00009984", nombres="MARCO ANTONIO", apellido_paterno="LOPEZ", apellido_materno="RIVERA",
            sexo="M", profesion_id=adm.id, grupo_ocupacional_id=adm.grupo_ocupacional_id, cargo_laboral="Cajero - Caja Central")
        user, password = await cuenta(db, emp, perfil.id, "cajero.qa")
        print(f"Rol {rol.codigo} / perfil '{perfil.nombre}' con módulos {MODULOS}")
        print(f"Empleado vinculado: {emp.nombre_completo}")
        if password:
            print(f"Cuenta de Caja (Reque): cajero.qa  ó  cajero.qa@hospitalreque.test  /  {password}")
        else:
            print("La cuenta cajero.qa ya existía; no se cambió su contraseña.")


if __name__ == "__main__":
    asyncio.run(run())
