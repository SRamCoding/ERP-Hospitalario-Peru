"""Un unico criterio de seleccion de panel (admin/app/sigarh), compartido
entre get_current_user() (dependencies.py, decide QUE cuenta autentica) y
_bd_fisica_sigarh() (database.py, decide A QUE hospital fisico se conecta)
-- antes cada uno implementaba su propio orden de prioridad por separado y
quedaban desincronizados: dependencies.py SI miraba el query ?panel= antes
que el header X-Panel, database.py no lo miraba en absoluto. Con las dos
cookies vivas a la vez en el mismo navegador (una sesion SIGARH de un
hospital A + una sesion admin aparte) y una peticion con ?panel=admin pero
X-Panel: sigarh, cada funcion terminaba resolviendo un panel DISTINTO:
get_current_user autenticaba como admin (respetaba el query), pero
_bd_fisica_sigarh seguia abriendo la base del hospital A (ignoraba el
query, se quedaba con el header) -- autorizacion y datos consultados
quedaban desincronizados otra vez, con otra combinacion de señales."""
from fastapi import Request
from fastapi.security import HTTPAuthorizationCredentials
from fastapi.security.utils import get_authorization_scheme_param

_PREFIJO_A_PANEL = {"/admin": "admin", "/app": "app", "/sigarh": "sigarh"}


def _panel_de_la_ruta(path: str) -> str | None:
    for prefijo, panel in _PREFIJO_A_PANEL.items():
        if path.startswith(prefijo):
            return panel
    return None


def resolver_panel(request: Request, panel_hint: str | None = None) -> str | None:
    """Orden: query ?panel= explicito > header X-Panel (el frontend lo manda
    en toda peticion, ver useApi.ts) > inferido de la URL. `panel_hint` es
    el valor ya leido del query por quien llama (dependencies.py lo obtiene
    via FastAPI Query(); database.py, que no es una dependencia inyectada,
    lo lee directo de request.query_params) -- se acepta como parametro en
    vez de leerlo aca para no forzar a database.py a pasar por el mismo
    mecanismo de Depends()."""
    return panel_hint or request.headers.get("x-panel") or _panel_de_la_ruta(request.url.path)


def resolver_token(request: Request, panel_hint: str | None = None,
                   credentials: HTTPAuthorizationCredentials | None = None) -> str | None:
    """La autenticacion y el enrutamiento usan la misma prioridad header/cookie.

    HTTPBearer acepta el esquema sin distinguir mayusculas. Un bearer
    no vacio prevalece incluso si es invalido: nunca se rescata con otra cookie.
    """
    if credentials is not None:
        scheme, token = credentials.scheme, credentials.credentials
    else:
        scheme, token = get_authorization_scheme_param(request.headers.get("authorization"))
    if scheme.lower() == "bearer" and token:
        return token
    panel = resolver_panel(request, panel_hint or request.query_params.get("panel"))
    return request.cookies.get(f"access_token_{panel}") if panel else None
