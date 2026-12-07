"""Niveles identificados en D.S. 245-2022-EF; no contiene importes salariales.

`TIPOS` mezcla dos ejes distintos, ambos consumidos por
`categorias_de_empleados()` (app/sigarh/creacion_roles/service.py) para
decidir a que categoria de Rol de Turno pertenece un empleado:
- Condicion laboral (Nombrado/Contratado/CAS), D.S. 245-2022-EF -- vinculada
  a `vinculos_codigos`, sin categoria_personal propia (la categoria de rol la
  da la profesion/grupo ocupacional del empleado).
- Etapa de formacion (Residente/Interno) -- estos SI fijan categoria_personal
  directamente, porque una etapa de formacion prevalece sobre la profesion
  base al clasificar el rol (ver el comentario de
  GrupoOcupacional.categoria_personal en models.py). Residentado: Ley N°
  30453 (Ley del Sistema Nacional de Residentado Medico - SINAREME). Interno
  de Medicina: no tiene una ley nacional unica -- se rige por el convenio
  docente-asistencial de cada universidad con el hospital; no se cita una
  norma especifica para no inventarla, se deja como "verificar convenio".
"""
import uuid,json
from sqlalchemy import select
NAMESPACE=uuid.UUID("937bbdc2-36cb-40a8-81fe-702043fbf818")
FUENTE_URL="https://busquedas.elperuano.pe/dispositivo/NL/2120504-2"
TIPOS=(
 ("TT-NOMBRADO","Nombrado",["276_NOMBRADO"],None,"Condicion laboral; verificar contrato o resolucion."),
 ("TT-CONTRATADO","Contratado",["276_CONTRATADO","728_CONTRATADO"],None,"Condicion laboral; verificar contrato o resolucion."),
 ("TT-CAS","Contratado CAS",["1057_CONTRATADO"],None,"Condicion laboral; verificar contrato o resolucion."),
 ("TT-RESIDENTE","Residente",None,"residentes","Etapa de formacion del Sistema Nacional de Residentado Medico (Ley N 30453 - SINAREME); verificar resolucion de ingreso al residentado y sede docente."),
 ("TT-INTERNO","Interno",None,"internos","Etapa de formacion (internado medico); verificar convenio docente-asistencial y resolucion de la universidad/hospital."),
)
PROF_NIVELES={
 "MED":("1","2","3","4","5"),"ENF":("10","11","12","13","14"),
 "ODO":("I","II","III","IV","V"),"OBS":("I","II","III","IV","V"),
 "TME":("1","2","3","4","5"),"TES":("I","II","III","IV","V"),
 **{p:("IV","V","VI","VII","VIII") for p in ("QFA","ISA","VET","BIO","PSI","NUT","TSO","QMC")},
 **{p:tuple(prefix+suffix for prefix in ("SP","ST","SA") for suffix in "ABCDEF") for p in ("TAS","AAS")},
}

def id_catalogo(tid,code): return uuid.uuid5(NAMESPACE,str(tid)+":"+code)

async def asegurar_escalas(db,tid):
 from app.sigarh.mantenimiento.models import TipoTrabajador,NivelRemunerativo
 from app.sigarh.mantenimiento.profesiones_catalogo import PROFESIONES
 nombres={p[0]:p[1] for p in PROFESIONES}
 for code,name,links,categoria,desc in TIPOS:
  if not await db.scalar(select(TipoTrabajador.id).where(TipoTrabajador.tenant_id==tid,TipoTrabajador.codigo==code)):
   db.add(TipoTrabajador(id=id_catalogo(tid,code),tenant_id=tid,codigo=code,nombre=name,descripcion=desc,vinculos_codigos=links,categoria_personal=categoria,is_active=True))
 for prof,levels in PROF_NIVELES.items():
  for level in levels:
   code=prof+"-"+level
   if not await db.scalar(select(NivelRemunerativo.id).where(NivelRemunerativo.tenant_id==tid,NivelRemunerativo.codigo==code)):
    db.add(NivelRemunerativo(id=id_catalogo(tid,code),tenant_id=tid,codigo=code,nombre=nombres[prof]+" - Nivel "+level,descripcion="Nivel identificado en D.S. 245-2022-EF. No fija remuneracion vigente; verificar plaza y AIRHSP.",profesion_codigo=prof,fuente_url=FUENTE_URL,is_active=True))
 await db.flush()
