# Historia clínica e identidad del hospital

## Funcionalidad

- Admin → Hospitales → Crear/Editar: logo opcional, vista previa, reemplazo y eliminación. PNG/JPG/WebP hasta 2 MB y 16 megapíxeles; el backend valida el contenido y lo normaliza a PNG de hasta 768 × 768 conservando proporción. Se reutiliza `Tenant.logo_url`; no requiere nueva migración.
- App y SIGARH: accesos con nombre y logo del hospital resuelto por dominio o `?tenant=UUID`, tipografía Poppins, iconos y diseño adaptable. Sin logo se muestran iniciales. Cambiar de acceso y recuperar contraseña conserva el hospital. Hospital inválido o inactivo bloquea el envío del formulario.
- Archivo clínico: descarga autenticada de ficha o HC completa. Incluye identidad institucional, datos del paciente, código de barras, atenciones, resultados, prescripciones, movimientos y evidencia de cierre disponible. El logo institucional aparece en la portada.
- Para DNI válido de ocho dígitos, el número de HC es el DNI. Otros documentos y pacientes NN usan un identificador único. La búsqueda conserva los números anteriores como alias.
- Los cierres muestran profesional, CMP, fecha y verificación SHA-256 de la evidencia registrada. Esto es un cierre interno; no implementa firma digital certificada. Los adjuntos externos se enumeran como referencias, no se incorporan sus archivos al PDF.

## Validación

- `backend/venv/Scripts/python.exe -m pytest tests/unit -q`: 241 pruebas aprobadas y 12 subtests; advertencias existentes por `datetime.utcnow()`.
- Integración `test_hospital_branding.py`: 12 pruebas aprobadas en PostgreSQL aislado `erp_hc_test_20260922`, incluyendo permisos, creación, edición, eliminación y publicación del logo, además de los casos de HC heredados. No ejecutar estas pruebas contra producción.
- Compilación Nuxt de producción en salida separada `.output-hc-validation`.
- Navegador: App/SIGARH a 1440 y 390 píxeles, con logo/sin logo, resolución por dominio y query, conservación del hospital, error de hospital inválido y ausencia de desbordamiento horizontal. Sin errores JavaScript en estas comprobaciones.
- La migración `d2e3f4a5b6c7` se probó desde base vacía y se aplicó a central y hospitales Lima/Reque. Quince historias de Reque adoptaron DNI conservando alias. No se alteraron los UUID ni las evidencias firmadas.

## Operación

- 24/09: login central ajustado a la última captura (44.8/55.2, cruz blanca, ilustración CSS de dashboard con datos de ejemplo, tarjeta blanca, campos con iconos, botón turquesa). Estilos consolidados en `frontend/assets/css/admin-login.css`. Comprobación visual 1672/820/390 px y controles, recordatorio de correo, errores de login/MFA simulados aprobados; estático y sin errores JavaScript. Publicado y HTTP 200 comprobado. Respaldo: `frontend/.output-before-hc-match-login-20260924`.

- Última referencia solicitada para login central: distribución 40/60, panel turquesa e ilustración HTML/CSS fija del ERP, franja azul y formulario blanco con acento lima. Textos y enlaces adaptados a la administración central. Sin carrusel, animaciones ni transiciones. Compilación, controles, errores de login/MFA simulados y revisión 1440/820/390 px aprobados; cero errores JavaScript y cero animaciones activas. Publicado con HTTP 200. Respaldo: `frontend/.output-before-hc-reference-login-20260923`.

- Revisión final del login central por preferencia del usuario: una columna centrada, colores neutros, nombre del ERP y formulario. Retirados el panel promocional, eslóganes y tarjetas; animaciones y transiciones desactivadas solo en este acceso. Compilación, controles y flujo MFA simulado aprobados en desktop/móvil; publicación HTTP 200 verificada. Respaldo previo: `frontend/.output-before-hc-static-login-20260923`.

- Acceso central `/login`: retirada la imagen de sala de control y sus cifras ilustrativas; nueva composición CSS con áreas del ERP, Poppins y paleta violeta/lavanda. Lógica de autenticación intacta. Compilación aprobada y navegador 1440/390 px: contraseña visible, recuperación, correo recordado, error de credenciales, paso MFA, error MFA y regreso, usando respuestas simuladas sin cuentas reales. Sin errores JavaScript. Desplegado con HTTP 200 y ausencia de la antigua imagen. Respaldo: `frontend/.output-before-hc-central-login-20260923`.

- Accesos renovados con composición fotográfica: App índigo y SIGARH ciruela. Tres mensajes deslizantes por panel, selección manual, pausa, suspensión al interactuar y respeto a `prefers-reduced-motion`. Fotografías nuevas locales y procedencia en `frontend/assets/access-images.md`. Compilación y pruebas de navegador desktop/móvil, autoplay/pausa, movimiento reducido, identidad institucional, navegación y bloqueo de hospital inválido aprobadas. Publicado y verificados ambos accesos y fotos con HTTP 200. Respaldo: `frontend/.output-before-hc-login-slider-20260923`.

- Landing rediseñada: logo y nombre institucional, Poppins, menú desplegable de servicios, tarjetas de acceso, orientación para la visita, accesos del personal, preguntas frecuentes y pie de página ampliado. Conserva las fotografías locales. Validada en navegador a 1440, 820 y 390 px, menús y diálogo funcionales, sin imágenes fallidas, desbordamiento ni errores JavaScript. Compilación y HTTP 200 de la página desplegada comprobados. Respaldo: `frontend/.output-before-hc-landing-20260923`.

- Respaldos de `clinical_records` y `alembic_version` previos a la migración: `backend/var/hc-release-20260922/`. Son respaldos de esas tablas, no de bases completas.
- Salida frontend anterior a HC: `frontend/.output-before-hc-20260922`.
- Identidad desplegada con reinicio de `HisErpBackend` y `HisErpFrontend`; ambos en ejecución. Respaldo frontend previo: `frontend/.output-before-hc-branding-20260923`. Comprobados HTTP 200 en ambos accesos y campo de logo en el endpoint público del backend activo.
- La nueva identidad no crea un logo ficticio para hospitales reales: el administrador debe cargar el archivo institucional.
- Este trabajo no certifica el ERP completo como terminado; los pendientes generales se documentan en `SCAN_ERP_2026-09-22.md`.
