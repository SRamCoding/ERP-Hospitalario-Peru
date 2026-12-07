"""Regresiones de seleccion de identidad, sin conexiones externas."""
import asyncio
import pytest
from starlette.requests import Request
from fastapi.security import HTTPBearer
from app.core.panel import resolver_token


def request(authorization=None, query=b"", panel="sigarh"):
    headers = [(b"cookie", b"access_token_sigarh=hospital-a; access_token_admin=admin-token"),
               (b"x-panel", panel.encode())]
    if authorization is not None:
        headers.append((b"authorization", authorization.encode()))
    return Request({"type": "http", "path": "/sigarh/mantenimiento/actividades",
                    "headers": headers, "query_string": query})


@pytest.mark.parametrize("header,expected", [
    ("Bearer header-token", "header-token"),
    ("bearer header-token", "header-token"),
    ("BEARER header-token", "header-token"),
    ("bEaReR invalid-token", "invalid-token"),
    ("Bearer", "hospital-a"),
    ("Basic other-token", "hospital-a"),
    (None, "hospital-a"),
])
def test_authentication_and_database_choose_same_token(header, expected):
    req = request(header)
    credentials = asyncio.run(HTTPBearer(auto_error=False)(req))
    assert resolver_token(req, credentials=credentials) == expected
    assert resolver_token(req) == expected


def test_query_precedes_header_for_both_consumers():
    req = request(query=b"panel=admin")
    assert resolver_token(req, panel_hint="admin") == "admin-token"
    assert resolver_token(req) == "admin-token"


def test_absent_token_is_not_rescued_with_another_panel():
    assert resolver_token(request(panel="app")) is None
