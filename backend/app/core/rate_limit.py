"""Limitador de intentos de login, respaldado por Redis (ventana deslizante
via sorted sets) -- ANTES vivia solo en memoria del proceso, lo que no
protegia nada si el backend corre en mas de una instancia detras de un
balanceador: cada instancia tenia su propio contador, asi que un atacante
distribuyendo sus intentos entre instancias nunca tocaba ningun limite real.
Redis es el almacen compartido correcto porque ya es infraestructura
obligatoria de este stack (cache de tenants, entitlements, etc. -- ver
app/core/redis.py), no una dependencia nueva.

Se limita por tres combinaciones distintas, no solo IP+correo:
- IP+correo (la mas estricta): frena el reintento directo contra UNA cuenta
  desde UNA IP.
- Solo correo (cualquier IP): sin esto, un atacante rotando de IP podia
  seguir probando contraseñas contra una cuenta puntual sin nunca tocar el
  limite de IP+correo.
- Solo IP (cualquier correo): sin esto, una sola IP podia probar credenciales
  contra muchas cuentas distintas (credential spraying) sin tocar ningun
  limite, porque cada combinacion IP+correo empieza su propio contador en
  cero.
"""
import time
import uuid
from fastapi import HTTPException, status

from app.core.redis import redis_client

_VENTANA_SEGUNDOS = 15 * 60
_MAX_POR_IP_Y_CORREO = 5
_MAX_POR_CORREO = 10
_MAX_POR_IP = 20


def _normalizar_email(email: str) -> str:
    return email.strip().lower()


async def _contar_vigentes(clave: str, ahora: float) -> int:
    """Poda los intentos vencidos de la ventana (ZREMRANGEBYSCORE) y cuenta
    los que quedan (ZCARD). EXPIRE acota la clave en Redis para que, si deja
    de recibir intentos, no quede residual para siempre."""
    await redis_client.zremrangebyscore(clave, 0, ahora - _VENTANA_SEGUNDOS)
    total = await redis_client.zcard(clave)
    await redis_client.expire(clave, _VENTANA_SEGUNDOS)
    return total


async def verificar_limite_login(ip: str | None, email: str) -> None:
    email = _normalizar_email(email)
    ip = ip or "-"
    ahora = time.time()

    if await _contar_vigentes(f"ratelimit:ipcorreo:{ip}|{email}", ahora) >= _MAX_POR_IP_Y_CORREO:
        raise HTTPException(
            status.HTTP_429_TOO_MANY_REQUESTS,
            "Demasiados intentos fallidos. Espera unos minutos antes de volver a intentar.",
        )
    if await _contar_vigentes(f"ratelimit:correo:{email}", ahora) >= _MAX_POR_CORREO:
        raise HTTPException(
            status.HTTP_429_TOO_MANY_REQUESTS,
            "Demasiados intentos fallidos contra esta cuenta. Espera unos minutos.",
        )
    if await _contar_vigentes(f"ratelimit:ip:{ip}", ahora) >= _MAX_POR_IP:
        raise HTTPException(
            status.HTTP_429_TOO_MANY_REQUESTS,
            "Demasiados intentos fallidos desde esta red. Espera unos minutos.",
        )


async def registrar_intento_fallido(ip: str | None, email: str) -> None:
    email = _normalizar_email(email)
    ip = ip or "-"
    ahora = time.time()
    # El member debe ser unico por intento (no solo el timestamp): dos
    # intentos en el mismo milisegundo colisionarian en el sorted set y ZADD
    # los des-duplicaria, subcontando los intentos reales.
    for clave in (f"ratelimit:ipcorreo:{ip}|{email}", f"ratelimit:correo:{email}", f"ratelimit:ip:{ip}"):
        await redis_client.zadd(clave, {f"{ahora}:{uuid.uuid4().hex}": ahora})
        await redis_client.expire(clave, _VENTANA_SEGUNDOS)


async def limpiar_intentos(ip: str | None, email: str) -> None:
    # Solo se limpia el contador IP+correo (el mas especifico a ESTE login
    # exitoso). Los contadores solo-correo y solo-IP NO se tocan: existen
    # justamente para detectar patrones a traves de otras IPs/cuentas, y un
    # login exitoso puntual no es evidencia de que esos otros intentos
    # (desde otra IP contra esta cuenta, o desde esta IP contra otra cuenta)
    # no sigan siendo un ataque en curso.
    email = _normalizar_email(email)
    ip = ip or "-"
    await redis_client.delete(f"ratelimit:ipcorreo:{ip}|{email}")
