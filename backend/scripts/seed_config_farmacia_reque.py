"""Configuración de Farmacia del Hospital Reque (solo Reque): almacenes,
tipos de producto y catálogo de medicamentos.

- Tipos de producto: clasificación de productos farmacéuticos, dispositivos
  médicos y productos sanitarios (Ley N° 29459).
- Almacenes: almacén central, farmacia de emergencia, dispensación por dosis
  unitaria (hospitalización) y almacén de laboratorio.
- Medicamentos: completa los 5 existentes (DCI, concentración, forma, vía,
  código ATC, presentación, condición de venta) y agrega medicamentos de uso
  hospitalario frecuente, algunos controlados y con cadena de frío.

NO se inventan datos oficiales: N° de registro sanitario, laboratorio
fabricante y precio SISMED quedan vacíos para que el hospital los complete.
El "precio de referencia" es referencial de demostración.
Pasa por los esquemas y servicios de SIGARH (mismas validaciones que la
pantalla). Idempotente por código.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_config_farmacia_reque
"""
import asyncio

from sqlalchemy import select

import main  # noqa: F401
from app.core.tenant_db import get_tenant_sessionmaker
from app.sigarh.config_farmacia import service as svc
from app.sigarh.config_farmacia.models import Almacen, Medicamento
from app.sigarh.config_farmacia.schemas import AlmacenCreate, MedicamentoCreate, MedicamentoUpdate
# Los tipos de producto viven en el catálogo general de SIGARH (Infraestructura > Catálogos,
# categoría "tipos_producto"), que es el que usa la pantalla de medicamentos.
from app.sigarh.infraestructura.models import Catalogo
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID

TIPOS_PRODUCTO = [("MED", "Medicamento"), ("DM", "Dispositivo médico"), ("PS", "Producto sanitario")]

ALMACENES = [
    dict(codigo="ALM-01", nombre="Almacén Central de Medicamentos", tipo="almacen_central", fuente_financiamiento="sismed",
         ubicacion_fisica="Sótano, bloque de servicios generales", despacha_recetas=False),
    dict(codigo="FAR-02", nombre="Farmacia de Emergencia (24 horas)", tipo="farmacia", fuente_financiamiento="sismed",
         ubicacion_fisica="Primer piso, junto al servicio de Emergencia", despacha_recetas=True),
    dict(codigo="DU-01", nombre="Dispensación por Dosis Unitaria - Hospitalización", tipo="dispensacion", fuente_financiamiento="mixto",
         ubicacion_fisica="Segundo piso, estación de Hospitalización", despacha_recetas=True),
    dict(codigo="LAB-01", nombre="Almacén de Laboratorio Clínico", tipo="laboratorio", fuente_financiamiento="sismed",
         ubicacion_fisica="Primer piso, área de Laboratorio", despacha_recetas=False),
]

# código, nombre comercial, DCI, concentración, forma, vía, presentación, unidad, ATC, condición,
# controlado, fiscalizado DIGEMID, cadena de frío (min, max), stock mínimo, precio referencial
MEDICAMENTOS = [
    ("MED-001", "Paracetamol 500mg", "Paracetamol", "500 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "N02BE01", "sin_receta", False, False, None, 200, 0.10),
    ("MED-002", "Amoxicilina 500mg", "Amoxicilina", "500 mg", "capsula", "oral", "Caja x 100 cápsulas", "capsula", "J01CA04", "receta_simple", False, False, None, 200, 0.25),
    ("MED-003", "Ibuprofeno 400mg", "Ibuprofeno", "400 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "M01AE01", "sin_receta", False, False, None, 150, 0.15),
    ("MED-004", "Omeprazol 20mg", "Omeprazol", "20 mg", "capsula", "oral", "Caja x 100 cápsulas", "capsula", "A02BC01", "receta_simple", False, False, None, 150, 0.20),
    ("MED-005", "Loratadina 10mg", "Loratadina", "10 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "R06AX13", "sin_receta", False, False, None, 100, 0.12),
    ("MED-006", "Metformina 850mg", "Metformina", "850 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "A10BA02", "receta_simple", False, False, None, 200, 0.15),
    ("MED-007", "Enalapril 10mg", "Enalapril", "10 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "C09AA02", "receta_simple", False, False, None, 150, 0.10),
    ("MED-008", "Losartán 50mg", "Losartán", "50 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "C09CA01", "receta_simple", False, False, None, 150, 0.15),
    ("MED-009", "Amlodipino 5mg", "Amlodipino", "5 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "C08CA01", "receta_simple", False, False, None, 150, 0.12),
    ("MED-010", "Atorvastatina 20mg", "Atorvastatina", "20 mg", "tableta", "oral", "Caja x 30 tabletas", "tableta", "C10AA05", "receta_simple", False, False, None, 100, 0.30),
    ("MED-011", "Salbutamol 100mcg/dosis", "Salbutamol", "100 mcg/dosis", "inhalador", "inhalada", "Frasco inhalador x 200 dosis", "frasco", "R03AC02", "receta_simple", False, False, None, 40, 8.00),
    ("MED-012", "Ceftriaxona 1g", "Ceftriaxona", "1 g", "polvo_reconstituir", "intravenosa", "Frasco ampolla + diluyente", "frasco", "J01DD04", "receta_simple", False, False, None, 80, 2.50),
    ("MED-013", "Metronidazol 500mg/100mL", "Metronidazol", "500 mg/100 mL", "solucion", "intravenosa", "Frasco x 100 mL", "frasco", "J01XD01", "receta_simple", False, False, None, 60, 2.00),
    ("MED-014", "Ciprofloxacino 500mg", "Ciprofloxacino", "500 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "J01MA02", "receta_simple", False, False, None, 100, 0.20),
    ("MED-015", "Azitromicina 500mg", "Azitromicina", "500 mg", "tableta", "oral", "Caja x 3 tabletas", "tableta", "J01FA10", "receta_simple", False, False, None, 60, 0.80),
    ("MED-016", "Diclofenaco 75mg/3mL", "Diclofenaco", "75 mg/3 mL", "ampolla", "intramuscular", "Caja x 100 ampollas", "ampolla", "M01AB05", "receta_simple", False, False, None, 100, 0.50),
    ("MED-017", "Cloruro de sodio 0.9% 1000mL", "Cloruro de sodio", "0.9 %", "solucion", "intravenosa", "Frasco x 1000 mL", "frasco", "B05BB01", "receta_simple", False, False, None, 150, 3.00),
    ("MED-018", "Dextrosa 5% 1000mL", "Glucosa", "5 %", "solucion", "intravenosa", "Frasco x 1000 mL", "frasco", "B05BA03", "receta_simple", False, False, None, 100, 3.00),
    ("MED-019", "Sulfato ferroso 300mg", "Sulfato ferroso", "300 mg (equiv. 60 mg de hierro elemental)", "tableta", "oral", "Caja x 100 tabletas", "tableta", "B03AA07", "sin_receta", False, False, None, 200, 0.05),
    ("MED-020", "Ácido fólico 0.5mg", "Ácido fólico", "0.5 mg", "tableta", "oral", "Caja x 100 tabletas", "tableta", "B03BB01", "sin_receta", False, False, None, 200, 0.05),
    ("MED-021", "Insulina humana NPH 100 UI/mL", "Insulina humana isófana (NPH)", "100 UI/mL", "frasco_ampolla", "subcutanea", "Frasco x 10 mL", "frasco", "A10AC01", "receta_simple", False, False, (2, 8), 20, 25.00),
    ("MED-022", "Oxitocina 10 UI/mL", "Oxitocina", "10 UI/mL", "ampolla", "intramuscular", "Caja x 100 ampollas x 1 mL", "ampolla", "H01BB02", "control_medico", False, False, (2, 8), 50, 1.20),
    ("MED-023", "Diazepam 10mg/2mL", "Diazepam", "10 mg/2 mL", "ampolla", "intravenosa", "Caja x 50 ampollas", "ampolla", "N05BA01", "receta_retenida", True, True, None, 30, 1.50),
    ("MED-024", "Morfina 10mg/mL", "Morfina", "10 mg/mL", "ampolla", "intravenosa", "Caja x 50 ampollas x 1 mL", "ampolla", "N02AA01", "control_medico", True, True, None, 20, 3.50),
    ("MED-025", "Tramadol 100mg/2mL", "Tramadol", "100 mg/2 mL", "ampolla", "intravenosa", "Caja x 100 ampollas", "ampolla", "N02AX02", "receta_retenida", False, False, None, 60, 0.90),
]


async def run():
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        tipos = {}
        for orden, (codigo, nombre) in enumerate(TIPOS_PRODUCTO, 1):
            t = await db.scalar(select(Catalogo).where(Catalogo.tenant_id == TID, Catalogo.categoria == "tipos_producto",
                                                       Catalogo.codigo == codigo))
            if not t:
                t = Catalogo(tenant_id=TID, categoria="tipos_producto", codigo=codigo, nombre=nombre, orden=orden, is_active=True)
                db.add(t)
                await db.flush()
            tipos[codigo] = t.id
        await db.commit()

        nuevos_alm = 0
        for datos in ALMACENES:
            if not await db.scalar(select(Almacen.id).where(Almacen.tenant_id == TID, Almacen.codigo == datos["codigo"])):
                await svc.crear_almacen(db, TID, AlmacenCreate(**datos))
                nuevos_alm += 1

        nuevos_med = actualizados = 0
        for (cod, comercial, dci, conc, forma, via, pres, unidad, atc, cond, controlado, fisc, frio, minimo, precio) in MEDICAMENTOS:
            campos = dict(nombre_comercial=comercial, dci=dci, nombre_generico=dci, concentracion=conc, forma_farmaceutica=forma,
                          via_administracion=via, presentacion=pres, unidad=unidad, codigo_atc=atc, condicion_venta=cond,
                          requiere_receta=cond != "sin_receta", controlado=controlado, fiscalizado_digemid=fisc, reporte_sismed=True,
                          requiere_cadena_frio=bool(frio), temperatura_min=frio[0] if frio else None, temperatura_max=frio[1] if frio else None,
                          stock_minimo_alerta=minimo, precio_referencia=precio, tipo_producto_id=tipos["MED"], is_active=True)
            existente = await db.scalar(select(Medicamento).where(Medicamento.tenant_id == TID, Medicamento.codigo_interno == cod))
            if existente:
                await svc.actualizar_medicamento(db, existente.id, TID, MedicamentoUpdate(**campos))
                actualizados += 1
            else:
                await svc.crear_medicamento(db, TID, MedicamentoCreate(codigo_interno=cod, **campos))
                nuevos_med += 1
        print(f"Config. Farmacia (Reque): {len(TIPOS_PRODUCTO)} tipos de producto, {nuevos_alm} almacenes nuevos, "
              f"{nuevos_med} medicamentos nuevos, {actualizados} medicamentos completados.")


if __name__ == "__main__":
    asyncio.run(run())
