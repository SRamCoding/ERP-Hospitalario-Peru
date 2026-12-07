import uuid

from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.sigarh.infraestructura_hosp.models import Piso, Sala, Cama
from app.sigarh.mantenimiento.models import Servicio


class ReglaNegocioError(Exception):
    """Operación bloqueada por una regla de negocio (se traduce a HTTP 409)."""


# ─── Helper ───────────────────────────────────────────────────────────────────

async def _obtener(db: AsyncSession, modelo, id: uuid.UUID, tenant_id: uuid.UUID, for_update: bool = False):
    q = select(modelo).where(modelo.id == id, modelo.tenant_id == tenant_id)
    if for_update:
        q = q.with_for_update()
    result = await db.execute(q)
    return result.scalar_one_or_none()


def _cols(obj) -> dict:
    return {k: v for k, v in obj.__dict__.items() if not k.startswith("_")}


# ─── Pisos ────────────────────────────────────────────────────────────────────

async def _conteos_piso(db: AsyncSession, tenant_id: uuid.UUID):
    salas = dict((await db.execute(
        select(Sala.piso_id, func.count()).where(Sala.tenant_id == tenant_id).group_by(Sala.piso_id)
    )).all())
    servicios = dict((await db.execute(
        select(Servicio.piso_id, func.count()).where(Servicio.tenant_id == tenant_id).group_by(Servicio.piso_id)
    )).all())
    return salas, servicios


async def listar_pisos(db: AsyncSession, tenant_id: uuid.UUID) -> list[dict]:
    result = await db.execute(
        select(Piso).where(Piso.tenant_id == tenant_id).order_by(Piso.orden, Piso.nombre)
    )
    pisos = result.scalars().all()
    salas, servicios = await _conteos_piso(db, tenant_id)
    return [
        {**_cols(p), "total_salas": salas.get(p.id, 0), "total_servicios": servicios.get(p.id, 0)}
        for p in pisos
    ]


async def obtener_piso(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> dict | None:
    p = await _obtener(db, Piso, id, tenant_id)
    if not p:
        return None
    salas, servicios = await _conteos_piso(db, tenant_id)
    return {**_cols(p), "total_salas": salas.get(p.id, 0), "total_servicios": servicios.get(p.id, 0)}


async def crear_piso(db: AsyncSession, tenant_id: uuid.UUID, data) -> dict:
    item = Piso(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return {**_cols(item), "total_salas": 0, "total_servicios": 0}


async def actualizar_piso(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> dict | None:
    item = await _obtener(db, Piso, id, tenant_id)
    if not item:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    await db.commit()
    return await obtener_piso(db, id, tenant_id)


async def eliminar_piso(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    item = await _obtener(db, Piso, id, tenant_id, for_update=True)
    if not item:
        return False
    from app.sigarh.infraestructura.models import Consultorio
    if await db.scalar(select(func.count()).select_from(Consultorio).where(
        Consultorio.piso_id == id, Consultorio.tenant_id == tenant_id,
    )):
        raise ReglaNegocioError("No se puede eliminar: el piso tiene consultorios asociados.")
    n_salas = await db.scalar(
        select(func.count()).select_from(Sala).where(Sala.piso_id == id, Sala.tenant_id == tenant_id)
    )
    n_serv = await db.scalar(
        select(func.count()).select_from(Servicio).where(Servicio.piso_id == id, Servicio.tenant_id == tenant_id)
    )
    if n_salas or n_serv:
        raise ReglaNegocioError(
            f"No se puede eliminar: el piso tiene {n_serv or 0} servicio(s) y {n_salas or 0} sala(s) asociados."
        )
    await db.delete(item)
    await db.commit()
    return True


# ─── Salas ────────────────────────────────────────────────────────────────────

async def _enriquecer_salas(db: AsyncSession, tenant_id: uuid.UUID, salas: list[Sala]) -> list[dict]:
    if not salas:
        return []
    pisos = dict((await db.execute(
        select(Piso.id, Piso.nombre).where(Piso.tenant_id == tenant_id)
    )).all())
    servicios = dict((await db.execute(
        select(Servicio.id, Servicio.nombre).where(Servicio.tenant_id == tenant_id)
    )).all())
    camas = (await db.execute(
        select(Cama.sala_id, Cama.estado, func.count())
        .where(Cama.tenant_id == tenant_id)
        .group_by(Cama.sala_id, Cama.estado)
    )).all()
    total: dict = {}
    disp: dict = {}
    ocup: dict = {}
    for sala_id, estado, n in camas:
        total[sala_id] = total.get(sala_id, 0) + n
        if estado == "DISPONIBLE":
            disp[sala_id] = disp.get(sala_id, 0) + n
        elif estado == "OCUPADA":
            ocup[sala_id] = ocup.get(sala_id, 0) + n
    return [
        {
            **_cols(s),
            "piso_nombre": pisos.get(s.piso_id),
            "servicio_nombre": servicios.get(s.servicio_id),
            "total_camas": total.get(s.id, 0),
            "camas_disponibles": disp.get(s.id, 0),
            "camas_ocupadas": ocup.get(s.id, 0),
        }
        for s in salas
    ]


async def listar_salas(db: AsyncSession, tenant_id: uuid.UUID, piso_id: uuid.UUID | None = None) -> list[dict]:
    query = select(Sala).where(Sala.tenant_id == tenant_id)
    if piso_id:
        query = query.where(Sala.piso_id == piso_id)
    salas = (await db.execute(query.order_by(Sala.nombre))).scalars().all()
    return await _enriquecer_salas(db, tenant_id, salas)


async def obtener_sala(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> dict | None:
    s = await _obtener(db, Sala, id, tenant_id)
    if not s:
        return None
    return (await _enriquecer_salas(db, tenant_id, [s]))[0]


async def _validar_relaciones_sala(db: AsyncSession, tenant_id: uuid.UUID, piso_id, servicio_id) -> None:
    # Sin esto, un piso_id/servicio_id inexistente llegaba crudo a la FK y
    # asyncpg lanzaba un IntegrityError sin capturar (500 con texto de
    # Postgres) en vez de un 409/422 legible.
    if piso_id is not None and not await db.scalar(select(Piso.id).where(Piso.id == piso_id, Piso.tenant_id == tenant_id)):
        raise ReglaNegocioError("El piso indicado no existe en este hospital.")
    if servicio_id is not None and not await db.scalar(select(Servicio.id).where(Servicio.id == servicio_id, Servicio.tenant_id == tenant_id)):
        raise ReglaNegocioError("El servicio indicado no existe en este hospital.")


async def crear_sala(db: AsyncSession, tenant_id: uuid.UUID, data) -> dict:
    await _validar_relaciones_sala(db, tenant_id, data.piso_id, getattr(data, "servicio_id", None))
    item = Sala(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    await db.commit()
    return await obtener_sala(db, item.id, tenant_id)


async def actualizar_sala(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> dict | None:
    # for_update=True: generar_camas()/crear_cama() bloquean esta MISMA fila
    # de Sala antes de leer su piso_id/servicio_id para las Camas nuevas --
    # sin bloquearla tambien aca, una edicion de sala (que cascada
    # piso_id/servicio_id a las Camas existentes) podia correr concurrente
    # con una generacion/alta de cama que lee el piso/servicio VIEJO justo
    # antes de que el cambio se confirme, dejando camas nuevas con un
    # piso/servicio ya obsoleto para esa sala.
    item = await _obtener(db, Sala, id, tenant_id, for_update=True)
    if not item:
        return None
    cambios = data.model_dump(exclude_unset=True)
    piso_cambio = "piso_id" in cambios and cambios["piso_id"] != item.piso_id
    servicio_cambio = "servicio_id" in cambios and cambios["servicio_id"] != item.servicio_id
    if "piso_id" in cambios or "servicio_id" in cambios:
        await _validar_relaciones_sala(
            db, tenant_id,
            cambios.get("piso_id", item.piso_id), cambios.get("servicio_id", item.servicio_id),
        )
    for field, value in cambios.items():
        setattr(item, field, value)
    if piso_cambio or servicio_cambio:
        # Cama duplica piso_id/servicio_id (y sus *_texto) de su Sala. Si no
        # se propaga aqui el cambio, las Camas ya existentes quedan con un
        # piso/servicio distinto al de la Sala a la que dicen pertenecer --
        # justo la inconsistencia que _validar_relaciones_cama rechaza al
        # crear/editar una Cama directamente.
        piso_nombre = None
        servicio_nombre = None
        if item.piso_id:
            piso_nombre = await db.scalar(select(Piso.nombre).where(Piso.id == item.piso_id))
        if item.servicio_id:
            servicio_nombre = await db.scalar(select(Servicio.nombre).where(Servicio.id == item.servicio_id))
        camas = (await db.execute(
            select(Cama).where(Cama.sala_id == id, Cama.tenant_id == tenant_id).with_for_update()
        )).scalars().all()
        for cama in camas:
            if piso_cambio:
                cama.piso_id = item.piso_id
                cama.piso_texto = piso_nombre
            if servicio_cambio:
                cama.servicio_id = item.servicio_id
                cama.servicio_texto = servicio_nombre
    await db.commit()
    return await obtener_sala(db, id, tenant_id)


async def eliminar_sala(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    item = await _obtener(db, Sala, id, tenant_id)
    if not item:
        return False
    ocupadas = await db.scalar(
        select(func.count()).select_from(Cama).where(
            Cama.sala_id == id, Cama.tenant_id == tenant_id, Cama.estado == "OCUPADA"
        )
    )
    if ocupadas:
        raise ReglaNegocioError(f"No se puede eliminar: la sala tiene {ocupadas} cama(s) ocupada(s).")
    await db.delete(item)
    await db.commit()
    return True


async def generar_camas(db: AsyncSession, tenant_id: uuid.UUID, sala_id: uuid.UUID, data) -> dict:
    # with_for_update() bloquea la fila de la Sala mientras se calculan los
    # codigos faltantes e inserta las Camas -- sin esto, dos llamadas
    # concurrentes (o una concurrente con un alta individual de Cama) leian
    # la misma capacidad/codigos usados y generaban codigos duplicados
    # porque ninguna de las dos veia los inserts de la otra hasta el commit.
    sala = (await db.execute(
        select(Sala).where(Sala.id == sala_id, Sala.tenant_id == tenant_id).with_for_update()
    )).scalar_one_or_none()
    if not sala:
        return None
    existentes = (await db.execute(
        select(Cama).where(Cama.sala_id == sala_id, Cama.tenant_id == tenant_id)
    )).scalars().all()
    faltan = (sala.capacidad or 0) - len(existentes)
    if faltan <= 0:
        return {"creadas": 0, "total": len(existentes), "capacidad": sala.capacidad}

    piso_nombre = None
    servicio_nombre = None
    if sala.piso_id:
        piso_nombre = await db.scalar(select(Piso.nombre).where(Piso.id == sala.piso_id))
    if sala.servicio_id:
        servicio_nombre = await db.scalar(select(Servicio.nombre).where(Servicio.id == sala.servicio_id))

    base = (data.prefijo or sala.codigo or (sala.nombre[:6] if sala.nombre else "C")).upper().strip()
    # crear_cama() valida unicidad de codigo en TODO el tenant (_codigo_duplicado,
    # sin filtro de sala) -- generar_camas() solo miraba los codigos de esta
    # sala, así que dos salas con el mismo prefijo terminaban con camas de
    # codigo duplicado que el alta individual sí habría rechazado.
    codigos_usados = {
        c.upper() for c in (await db.scalars(
            select(Cama.codigo).where(Cama.tenant_id == tenant_id)
        )).all()
    }
    creadas = 0
    n = 1
    while creadas < faltan:
        codigo = f"{base}{n:02d}"
        if codigo not in codigos_usados:
            db.add(Cama(
                tenant_id=tenant_id,
                sala_id=sala_id,
                piso_id=sala.piso_id,
                servicio_id=sala.servicio_id,
                codigo=codigo,
                nombre=f"Cama {n:02d} - {sala.nombre}",
                sala_texto=sala.nombre,
                piso_texto=piso_nombre,
                servicio_texto=servicio_nombre,
                tipo_cama=data.tipo_cama,
                estado="DISPONIBLE",
                is_active=True,
            ))
            codigos_usados.add(codigo)
            creadas += 1
        n += 1
    try:
        await db.commit()
    except IntegrityError:
        # El lock de mas arriba solo serializa llamadas sobre ESTA sala --
        # dos salas DISTINTAS generando camas al mismo tiempo con el mismo
        # prefijo pueden seguir calculando codigos_usados sin verse entre
        # si (cada una bloquea una fila de Sala distinta), y competir por
        # el mismo codigo. El UNIQUE(tenant_id, codigo) de la migracion
        # d3e4f5a6b7c8 ya evita que ese duplicado quede guardado; esto solo
        # traduce ese rechazo en un 409 legible en vez de un 500 crudo. Se
        # deja al llamador reintentar (volvera a ver los codigos ya
        # confirmados por la otra sala).
        await db.rollback()
        raise ReglaNegocioError(
            "No se pudieron generar las camas por un conflicto de código con otra operación simultánea; reintente."
        )
    return {"creadas": creadas, "total": len(existentes) + creadas, "capacidad": sala.capacidad}


# ─── Camas ────────────────────────────────────────────────────────────────────

async def listar_camas(
    db: AsyncSession,
    tenant_id: uuid.UUID,
    sala_id: uuid.UUID | None = None,
    piso_id: uuid.UUID | None = None,
    estado: str | None = None,
) -> list[Cama]:
    query = select(Cama).where(Cama.tenant_id == tenant_id)
    if sala_id:
        query = query.where(Cama.sala_id == sala_id)
    if piso_id:
        query = query.where(Cama.piso_id == piso_id)
    if estado:
        query = query.where(Cama.estado == estado)
    result = await db.execute(query.order_by(Cama.codigo))
    return result.scalars().all()


async def obtener_cama(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> Cama | None:
    return await _obtener(db, Cama, id, tenant_id)


async def _codigo_duplicado(db: AsyncSession, tenant_id: uuid.UUID, codigo: str, excluir: uuid.UUID | None = None) -> bool:
    query = select(func.count()).select_from(Cama).where(
        Cama.tenant_id == tenant_id, func.upper(Cama.codigo) == codigo.upper()
    )
    if excluir:
        query = query.where(Cama.id != excluir)
    return bool(await db.scalar(query))


async def _validar_relaciones_cama(db: AsyncSession, tenant_id: uuid.UUID, sala_id, piso_id, servicio_id) -> None:
    # Cama.sala_id/piso_id/servicio_id tienen ForeignKey en la BD, pero la FK
    # solo comprueba que el id exista en la tabla -- no que sea de este
    # hospital, asi que un id de otro tenant en la misma base fisica pasaba
    # sin problema. Ademas, cuando la cama SI trae sala_id, su piso_id/
    # servicio_id (duplicados en la propia fila) deben coincidir con los que
    # tiene la Sala: si no, la cama queda con un piso/servicio distinto al de
    # la sala a la que dice pertenecer.
    sala = None
    if sala_id is not None:
        sala = await db.scalar(select(Sala).where(Sala.id == sala_id, Sala.tenant_id == tenant_id))
        if not sala:
            raise ReglaNegocioError("La sala indicada no existe en este hospital.")
    if piso_id is not None:
        if not await db.scalar(select(Piso.id).where(Piso.id == piso_id, Piso.tenant_id == tenant_id)):
            raise ReglaNegocioError("El piso indicado no existe en este hospital.")
        if sala is not None and sala.piso_id is not None and piso_id != sala.piso_id:
            raise ReglaNegocioError("El piso indicado no coincide con el piso de la sala seleccionada.")
    if servicio_id is not None:
        if not await db.scalar(select(Servicio.id).where(Servicio.id == servicio_id, Servicio.tenant_id == tenant_id)):
            raise ReglaNegocioError("El servicio indicado no existe en este hospital.")
        if sala is not None and sala.servicio_id is not None and servicio_id != sala.servicio_id:
            raise ReglaNegocioError("El servicio indicado no coincide con el servicio de la sala seleccionada.")


async def crear_cama(db: AsyncSession, tenant_id: uuid.UUID, data) -> Cama:
    if data.sala_id is not None:
        # Misma fila que bloquea generar_camas(): sin esto, un alta
        # individual concurrente con una generacion masiva podia calcular
        # el mismo codigo "libre" y ambas insertar antes de que la otra
        # confirmara.
        await db.execute(
            select(Sala.id).where(Sala.id == data.sala_id, Sala.tenant_id == tenant_id).with_for_update()
        )
    if await _codigo_duplicado(db, tenant_id, data.codigo):
        raise ReglaNegocioError(f"Ya existe una cama con el código {data.codigo}.")
    await _validar_relaciones_cama(db, tenant_id, data.sala_id, data.piso_id, data.servicio_id)
    item = Cama(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    try:
        await db.commit()
    except IntegrityError:
        # El pre-chequeo de _codigo_duplicado() no cierra la ventana contra
        # un alta/generacion concurrente en OTRA sala (el lock de mas arriba
        # es solo sobre esta sala) -- el UNIQUE(tenant_id, codigo) es la
        # ultima linea de defensa; esto solo la traduce a un 409 legible.
        await db.rollback()
        raise ReglaNegocioError(f"Ya existe una cama con el código {data.codigo}.")
    await db.refresh(item)
    return item


async def actualizar_cama(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> Cama | None:
    cambios = data.model_dump(exclude_unset=True)
    if "estado" in cambios:
        # El PATCH general tambien puede cambiar `estado` -- sin este
        # chequeo era una segunda via para liberar una cama con
        # hospitalizacion activa, evadiendo la misma proteccion que ya
        # tiene el endpoint dedicado /camas/{id}/estado.
        item = await _bloquear_cama_y_validar_sin_hospitalizacion(db, id, tenant_id)
    else:
        item = await _obtener(db, Cama, id, tenant_id)
    if not item:
        return None
    if cambios.get("codigo") and await _codigo_duplicado(db, tenant_id, cambios["codigo"], excluir=id):
        raise ReglaNegocioError(f"Ya existe una cama con el código {cambios['codigo']}.")
    if "sala_id" in cambios or "piso_id" in cambios or "servicio_id" in cambios:
        await _validar_relaciones_cama(
            db, tenant_id,
            cambios.get("sala_id", item.sala_id),
            cambios.get("piso_id", item.piso_id),
            cambios.get("servicio_id", item.servicio_id),
        )
    for field, value in cambios.items():
        setattr(item, field, value)
    await db.commit()
    await db.refresh(item)
    return item


async def _bloquear_cama_y_validar_sin_hospitalizacion(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> Cama | None:
    """Bloquea la fila de la Cama (misma fila que ocupan admision/
    hospitalizacion al asignarla, con with_for_update()) y comprueba que no
    tenga una Hospitalizacion "internado" activa. Se llama desde CUALQUIER
    camino que pueda cambiar `estado`, no solo el endpoint dedicado --
    antes el PATCH general (/camas/{id}) aplicaba `estado` sin este chequeo
    en absoluto, siendo una segunda puerta trasera igual de abierta que la
    que ya se habia cerrado en cambiar_estado_cama(). Sin bloquear tambien
    la fila de la Cama (no solo la de Hospitalizacion), dos transacciones
    concurrentes que todavia no ven ninguna Hospitalizacion (porque una
    admision esta a mitad de crearla) podian leer y escribir el mismo
    `estado` sin serializarse entre si."""
    item = (await db.execute(
        select(Cama).where(Cama.id == id, Cama.tenant_id == tenant_id).with_for_update()
    )).scalar_one_or_none()
    if not item:
        return None
    from app.hospital.consulta_externa.models import Hospitalizacion
    tiene_internado = await db.scalar(
        select(Hospitalizacion.id).where(
            Hospitalizacion.tenant_id == tenant_id,
            Hospitalizacion.cama_id == id,
            Hospitalizacion.estado == "internado",
        ).with_for_update()
    )
    if tiene_internado:
        raise ReglaNegocioError(
            "Esta cama tiene una hospitalización activa; el alta del paciente debe "
            "registrarse desde el módulo de Hospitalización, no cambiando el estado aquí."
        )
    return item


async def cambiar_estado_cama(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, estado: str) -> Cama | None:
    item = await _bloquear_cama_y_validar_sin_hospitalizacion(db, id, tenant_id)
    if not item:
        return None
    item.estado = estado
    await db.commit()
    await db.refresh(item)
    return item


async def eliminar_cama(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    item = await _obtener(db, Cama, id, tenant_id)
    if not item:
        return False
    if item.estado == "OCUPADA":
        raise ReglaNegocioError("No se puede eliminar una cama ocupada.")
    await db.delete(item)
    await db.commit()
    return True
