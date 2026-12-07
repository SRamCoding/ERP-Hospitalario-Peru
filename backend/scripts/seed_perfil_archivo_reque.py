"""Perfil de Archivo Clínico en el Hospital Reque (pruebas).

Crea, si faltan: el SystemRole central 'archivo', el RolSistema/PerfilUsuario
ARCHIVO del panel hospitalario (módulo archivo_clinico), un empleado de prueba
y su cuenta 'archivo.qa' vía SIGARH (hospital_users.guardar). La contraseña se
imprime una sola vez.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_perfil_archivo_reque
"""
import asyncio
import json

from sqlalchemy import select

from app.admin.roles.models import SystemRole
from app.core.database import AsyncSessionLocal
from app.core.tenant_db import get_tenant_sessionmaker
from app.sigarh.mantenimiento.models import PerfilUsuario, Profesion, RolSistema
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID, cuenta, empleado

MODULOS = ["archivo_clinico"]


async def run():
    async with AsyncSessionLocal() as central:
        if not await central.scalar(select(SystemRole.id).where(SystemRole.name == "archivo")):
            central.add(SystemRole(name="archivo", label="Archivo clínico", panel="app", allowed_modules=None, is_active=True))
            await central.commit()
            print("SystemRole central 'archivo' creado")

    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        rol = await db.scalar(select(RolSistema).where(RolSistema.tenant_id == TID, RolSistema.codigo == "ARCHIVO"))
        if not rol:
            rol = RolSistema(tenant_id=TID, codigo="ARCHIVO", nombre="Archivo clínico", panel="app", tipo_usuario="archivo",
                             modulos_permitidos=json.dumps(MODULOS), grupos_ocupacionales_permitidos="[]", permisos_accion="[]",
                             descripcion="Custodia, traslados y digitalización de historias clínicas", is_active=True)
            db.add(rol)
            await db.commit()
        perfil = await db.scalar(select(PerfilUsuario).where(PerfilUsuario.tenant_id == TID, PerfilUsuario.rol_sistema_id == rol.id))
        if not perfil:
            perfil = PerfilUsuario(tenant_id=TID, nombre="Archivo clínico", rol_sistema_id=rol.id,
                                   modulos_acceso=json.dumps(MODULOS), is_active=True)
            db.add(perfil)
            await db.commit()

        adm = await db.scalar(select(Profesion).where(Profesion.tenant_id == TID, Profesion.codigo == "ADM"))
        emp = await empleado(db, "00009983", nombres="JULIA ESTHER", apellido_paterno="CAMPOS", apellido_materno="VILCHEZ",
            sexo="F", profesion_id=adm.id, grupo_ocupacional_id=adm.grupo_ocupacional_id,
            cargo_laboral="Responsable de Archivo Clinico")
        user, password = await cuenta(db, emp, perfil.id, "archivo.qa")
        print(f"Perfil '{perfil.nombre}' con módulos {MODULOS}")
        if password:
            print(f"Cuenta de Archivo (Reque): archivo.qa  ó  archivo.qa@hospitalreque.test  /  {password}")
        else:
            print("La cuenta archivo.qa ya existía; no se cambió su contraseña.")


if __name__ == "__main__":
    asyncio.run(run())
