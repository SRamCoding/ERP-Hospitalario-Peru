"""Regresiones aisladas: no abre conexiones ni modifica datos reales."""
import uuid
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.core.exceptions import register_exception_handlers
from app.sigarh.config_financiera import service as fin
from app.sigarh.config_financiera import router as fin_router
from app.sigarh.movimientos import router as mov_router
from app.sigarh.config_financiera.schemas import SeguroUpdate, CajaUpdate, CajaCreate, TarifarioUpdate
from app.sigarh.general.schemas import PaqueteUpdate, TiempoProcedimientoUpdate, DiagnosticoCIE10Update
from app.sigarh.laboratorio.schemas import ExamenLaboratorioUpdate
from app.sigarh.imagenologia.schemas import ExamenImagenologiaUpdate

SCHEMAS = [
    (SeguroUpdate, ('nombre', 'requiere_fua', 'is_active')),
    (CajaUpdate, ('nombre', 'estado', 'monto_apertura', 'is_active')),
    (TarifarioUpdate, ('descripcion_servicio', 'precio', 'is_active')),
    (PaqueteUpdate, ('nombre', 'precio_total', 'is_active')),
    (TiempoProcedimientoUpdate, ('nombre', 'duracion_minutos', 'is_active')),
    (ExamenLaboratorioUpdate, ('nombre', 'precio', 'requiere_ayuno', 'is_active')),
    (ExamenImagenologiaUpdate, ('modalidad', 'nombre', 'duracion_min', 'precio', 'requiere_contraste', 'is_active')),
    (DiagnosticoCIE10Update, ('descripcion', 'sexo', 'morbilidad', 'intrahospitalario', 'gestacion', 'is_active')),
]

@pytest.mark.parametrize('schema,field', [(s, f) for s, fields in SCHEMAS for f in fields])
def test_null_obligatorio_rechazado(schema, field):
    with pytest.raises(ValidationError):
        schema.model_validate({field: None})

@pytest.mark.parametrize('schema', [s for s, _ in SCHEMAS])
def test_omitir_campos_sigue_permitido(schema):
    assert schema().model_dump(exclude_unset=True) == {}

@pytest.mark.parametrize('schema,field', [(SeguroUpdate, 'codigo'), (CajaUpdate, 'cajero_id'), (TarifarioUpdate, 'seguro_id'), (PaqueteUpdate, 'descripcion'), (ExamenImagenologiaUpdate, 'preparacion')])
def test_null_opcional_permitido(schema, field):
    assert schema.model_validate({field: None}).model_dump(exclude_unset=True) == {field: None}

def test_duracion_negativa_rechazada():
    with pytest.raises(ValidationError):
        TiempoProcedimientoUpdate(duracion_minutos=-1)

async def test_cajero_valida_id_y_hospital():
    db = AsyncMock()
    db.scalar.return_value = None
    tenant, empleado = uuid.uuid4(), uuid.uuid4()
    with pytest.raises(fin.ReglaNegocioError):
        await fin._validar_cajero(db, tenant, empleado)
    params = db.scalar.call_args.args[0].compile().params
    assert tenant in params.values() and empleado in params.values()
    db.scalar.return_value = empleado
    await fin._validar_cajero(db, tenant, empleado)

async def test_crear_caja_invalida_no_guarda():
    db = AsyncMock()
    db.scalar.return_value = None
    with pytest.raises(fin.ReglaNegocioError):
        await fin.crear_caja(db, uuid.uuid4(), CajaCreate(nombre='Caja', cajero_id=uuid.uuid4()))
    db.add.assert_not_called()
    db.commit.assert_not_awaited()

async def test_actualizar_caja_invalida_no_muta():
    db = AsyncMock()
    db.scalar.return_value = None
    item = SimpleNamespace(nombre='Original', cajero_id=None)
    with patch.object(fin, '_obtener', AsyncMock(return_value=item)):
        with pytest.raises(fin.ReglaNegocioError):
            await fin.actualizar_caja(db, uuid.uuid4(), uuid.uuid4(), CajaUpdate(nombre='Cambio', cajero_id=uuid.uuid4()))
    assert item.nombre == 'Original' and item.cajero_id is None
    db.commit.assert_not_awaited()

async def test_desasignar_cajero_permitido():
    db = AsyncMock()
    await fin._validar_cajero(db, uuid.uuid4(), None)
    db.scalar.assert_not_awaited()

def client_aislado(module):
    app = FastAPI()
    register_exception_handlers(app)
    app.include_router(module.router)
    app.dependency_overrides[module.get_db] = lambda: AsyncMock()
    app.dependency_overrides[module.get_current_user] = lambda: {'tenant_id': str(uuid.uuid4())}
    for name, value in vars(module).items():
        if name.startswith('_MOD_') and callable(value):
            app.dependency_overrides[value] = lambda: {}
    return TestClient(app)

@pytest.mark.parametrize('ruta', ['vacaciones', 'licencias'])
def test_rechazo_movimientos_responde_409(ruta):
    with patch.object(mov_router.rrhh_svc, 'actualizar_justificacion', AsyncMock(side_effect=mov_router.rrhh_svc.ReglaNegocioError('Solicitud decidida'))):
        response = client_aislado(mov_router).patch(f'/{ruta}/{uuid.uuid4()}', json={})
    assert response.status_code == 409
    assert response.json()['message'] == 'Solicitud decidida'

@pytest.mark.parametrize('method,name,path,payload', [
    ('post', 'crear_caja', '/cajas', {'nombre': 'Caja'}),
    ('patch', 'actualizar_caja', f'/cajas/{uuid.uuid4()}', {}),
])
def test_cajero_invalido_responde_409(method, name, path, payload):
    with patch.object(fin_router, name, AsyncMock(side_effect=fin.ReglaNegocioError('Cajero invalido'))):
        response = getattr(client_aislado(fin_router), method)(path, json=payload)
    assert response.status_code == 409

def test_null_financiero_responde_422():
    with patch.object(fin_router, 'actualizar_caja', AsyncMock()) as guardar:
        response = client_aislado(fin_router).patch(f'/cajas/{uuid.uuid4()}', json={'nombre': None})
    assert response.status_code == 422
    guardar.assert_not_awaited()
