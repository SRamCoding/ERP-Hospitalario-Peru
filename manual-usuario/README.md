# Manual de usuario — ERP Hospitalario (MkDocs)

Documentación para usuarios finales de los tres portales del sistema:
Admin Central, Portal Hospital y SIGARH.

## Ver el manual en local

```powershell
cd manual-usuario
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
mkdocs serve
```

Abrir <http://127.0.0.1:8000>.

## Generar el sitio estático

```powershell
mkdocs build --strict
```

El sitio queda en `manual-usuario/site/` (listo para servir con Apache/Nginx o publicar en GitHub Pages con `mkdocs gh-deploy`).

## Estructura

```
docs/
  primeros-pasos/   acceso, interfaz, escritorio, perfil, permisos
  admin-central/    portal de administración global
  hospital/         un subdirectorio por módulo del Portal Hospital
  sigarh/           RR.HH., roles de turno, infraestructura, configuración
  anexos/           glosario
```

Para escribir o actualizar páginas, seguir `GUIA_REDACCION.md`.
