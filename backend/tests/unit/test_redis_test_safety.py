"""Verifica barreras de tests sin abrir conexiones Redis."""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch
import pytest
from redis.asyncio.connection import parse_url
from fakeredis.aioredis import FakeConnection
from tests import conftest as isolation


@pytest.mark.parametrize("url", ["redis://localhost/0", "redis://localhost/0?db=0", "rediss://localhost/3?db=2&socket_timeout=3"])
def test_query_cannot_override_test_database(url):
    assert parse_url(isolation._url_con_db(url, 15))["db"] == 15


def test_refuses_application_using_test_database():
    with patch("app.core.config.settings", SimpleNamespace(REDIS_URL="redis://localhost/0?db=15")):
        with pytest.raises(ValueError, match="no puede ser"):
            isolation._redirigir_redis_client_a_db_de_tests()


def test_flush_refuses_wrong_database_without_issuing_command():
    client = AsyncMock()
    client.connection_pool.connection_class = FakeConnection
    client.connection_pool.get_connection.return_value = SimpleNamespace(db=0)
    with patch("app.core.redis.redis_client", client):
        with pytest.raises(ValueError, match="rechazo FLUSHDB"):
            asyncio.run(isolation._flush_y_cerrar())
    client.flushdb.assert_not_awaited()
    client.connection_pool.release.assert_awaited_once()


def test_real_pool_is_rejected_before_connecting():
    from redis.asyncio.connection import Connection
    client = AsyncMock()
    client.connection_pool.connection_class = Connection
    with patch("app.core.redis.redis_client", client):
        with pytest.raises(ValueError, match="Redis en memoria"):
            asyncio.run(isolation._flush_y_cerrar())
    client.connection_pool.get_connection.assert_not_called()
    client.flushdb.assert_not_called()
