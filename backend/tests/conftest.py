import asyncio
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

import pytest

# Redis lives only in memory. Index 15 is retained for regression checks,
# but no real Redis server is contacted or flushed by these fixtures.
_DB_INDEX_TESTS = 15


def _url_con_db(url: str, index: int) -> str:
    partes = urlsplit(url)
    # redis-py gives ?db= precedence over the path. Never retain that override.
    query = urlencode([(k, v) for k, v in parse_qsl(partes.query) if k != "db"])
    return urlunsplit((partes.scheme, partes.netloc, f"/{index}", query, partes.fragment))


def _redirigir_redis_client_a_db_de_tests() -> None:
    """Muta redis_client.connection_pool IN PLACE (no reasigna
    app.core.redis.redis_client a un objeto nuevo) porque varios modulos ya
    hicieron `from app.core.redis import redis_client` -- esa forma de
    import ata el NOMBRE local a lo que sea que la variable apuntara en el
    momento del import, asi que reasignar el atributo del modulo despues no
    los actualiza. Mutar el pool del MISMO objeto si les llega a todos,
    porque `.connection_pool` se lee en cada llamada, no se copia una vez."""
    from fakeredis import FakeServer
    from fakeredis.aioredis import FakeConnection
    from redis.asyncio import ConnectionPool
    from app.core.config import settings
    from app.core.redis import redis_client
    from redis.asyncio.connection import parse_url

    if int(parse_url(settings.REDIS_URL).get("db", 0)) == _DB_INDEX_TESTS:
        raise ValueError("La base Redis de tests no puede ser la base de la aplicacion")

    redis_client.connection_pool = ConnectionPool(
        encoding="utf-8", decode_responses=True, db=_DB_INDEX_TESTS,
        connection_class=FakeConnection, server=FakeServer(),
    )


_redirigir_redis_client_a_db_de_tests()


async def _flush_y_cerrar() -> None:
    """El cliente Redis compartido de la app (app.core.redis.redis_client) es
    un singleton a nivel de modulo: en produccion vive bajo UN solo event
    loop durante toda la vida del proceso, asi que nunca es un problema.
    Pero en tests, cada test puede correr bajo su PROPIO event loop nuevo
    (pytest-asyncio con asyncio_mode=auto, o unittest.IsolatedAsyncioTestCase
    -- dos mecanismos distintos, cada uno con su propia gestion de loop):
    si una conexion queda abierta y pooled cuando SU loop se cierra, el
    siguiente test que la reutilice revienta con "Event loop is closed" al
    intentar leer/escribir por un transporte atado a un loop muerto.

    Ademas de la conexion, los VALORES cacheados por un test contaminan al
    siguiente: varios tests usan el mismo tenant_id constante de prueba, y
    una clave como "tenant_db_name:{TENANT}" cacheada por un test con TTL de
    60s seguia viva para el siguiente test dentro de esa ventana, haciendolo
    tomar el camino de cache-hit en vez de ejercitar el mock que ese test
    arma -- un fallo intermitente segun el orden/velocidad de ejecucion, no
    un bug real del codigo bajo prueba.

    flushdb() y aclose() se hacen en la MISMA corrutina (mismo loop
    descartable via asyncio.run()) para que el pool termine realmente vacio
    y desconectado antes de que ese loop se cierre -- si se hacen en dos
    asyncio.run() separados, la conexion que abre el primero queda "viva y
    disponible" en el pool cuando SU loop se cierra, y el segundo run() (con
    un loop nuevo) hereda esa conexion huerfana en vez de una desconectada
    limpiamente.

    flushdb() solo vacia la base ACTUAL de la conexion (la que selecciono
    _redirigir_redis_client_a_db_de_tests() arriba, indice _DB_INDEX_TESTS)
    -- Redis no tiene "flush esta clave con este prefijo para toda la
    instancia", FLUSHDB siempre es por base logica completa, nunca cruza a
    otras bases del mismo servidor. La asercion de abajo es una segunda
    barrera explicita, no solo el numero de base ya seleccionado."""
    from app.core.redis import redis_client
    from fakeredis.aioredis import FakeConnection

    # Never issue even SELECT/FLUSHDB against a real Redis connection.
    connection_class = redis_client.connection_pool.connection_class
    if connection_class is not FakeConnection:
        raise ValueError("Seguridad: se rechazo FLUSHDB fuera de Redis en memoria")

    info = await redis_client.connection_pool.get_connection()
    try:
        if info.db != _DB_INDEX_TESTS:
            raise ValueError("Seguridad: se rechazo FLUSHDB fuera de la base exclusiva de tests")
    finally:
        await redis_client.connection_pool.release(info)

    try:
        await redis_client.flushdb()
    finally:
        await redis_client.aclose()


def _flush_y_cerrar_sync() -> None:
    try:
        asyncio.run(_flush_y_cerrar())
    except RuntimeError:
        # Conexion ya atada a un loop muerto de un ciclo anterior -- nada
        # util que cerrar limpiamente; el siguiente uso reconecta solo.
        pass


@pytest.fixture(autouse=True)
def _redis_fresco_por_test():
    _flush_y_cerrar_sync()
    yield
    _flush_y_cerrar_sync()


@pytest.fixture(autouse=True)
def _audit_fallback_temporal(tmp_path, monkeypatch):
    # Retry tests must never consume an actual emergency audit backlog.
    import app.core.audit as audit
    monkeypatch.setattr(audit, "_FALLBACK_ARCHIVO_ULTIMO_RECURSO", tmp_path / "audit.jsonl")
