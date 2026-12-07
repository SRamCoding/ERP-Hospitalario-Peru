"""Run unit tests without application credentials or external TCP access."""

import os
import socket
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    os.chdir(root)
    sys.path.insert(0, str(root))
    os.environ.update(
        APP_ENV="test",
        DEBUG="false",
        DATABASE_URL="postgresql+asyncpg://test:test@127.0.0.1:1/erp_test",
        REDIS_URL="redis://127.0.0.1:1/0",
        RABBITMQ_URL="memory://",
        SECRET_KEY="isolated-unit-tests-not-an-application-secret",
    )
    original_connect = socket.socket.connect
    original_connect_ex = socket.socket.connect_ex

    def blocked_connect(sock, address):
        # Windows implements asyncio's local wake-up socketpair with TCP.
        fallback = getattr(socket, "_fallback_socketpair", None)
        if fallback and sys._getframe(1).f_code is fallback.__code__:
            return original_connect(sock, address)
        if sock.family in (socket.AF_INET, socket.AF_INET6):
            raise RuntimeError("Unit tests cannot connect to external TCP services")
        return original_connect(sock, address)

    def blocked_connect_ex(sock, address):
        if sock.family in (socket.AF_INET, socket.AF_INET6):
            raise RuntimeError("Unit tests cannot connect to external TCP services")
        return original_connect_ex(sock, address)

    socket.socket.connect = blocked_connect
    socket.socket.connect_ex = blocked_connect_ex
    import pytest

    return pytest.main(["tests/unit", "-p", "no:cacheprovider", *sys.argv[1:]])


if __name__ == "__main__":
    raise SystemExit(main())
