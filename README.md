# Tu Asociación Cannábica · Sistema VB ONG (demo)

Demo de evaluación del **Sistema Vincular Business para ONG y asociaciones civiles de cannabis medicinal** (Ley N.º 27.350 · REPROCANN).
Organización ficticia, sin nube: los datos de ejemplo se guardan sólo en el navegador de quien prueba (botón «↺ Reiniciar demo» en el acceso).

- **Sitio público** (`index.html`): portada, historia clínica y solicitud de REPROCANN, servicios, agenda y turnero, preguntas frecuentes, español e inglés.
- **Acceso del equipo** (`#/acceso`): elegir un usuario de ejemplo (Administración, Supervisión, Mostrador o Voluntariado).

## Qué muestra
- **Dispensa con el facturador del Sistema VB:** atajos F1–F12 (medios de donación, Promociones, borrar operación, paciente, cantidad, quitar renglón, buscar y **F12 dispensar**), «⚡ Más dispensados», tarjetas por lote con stock y aporte sugerido, y barra inferior en el celular. F12 abre la confirmación de siempre ya completa (REPROCANN, tope mensual, stock, donación y Factura C simulada).
- **Combos editables** de flores secas: **10 + 1** y **20 + 2** con un toque en cada renglón; la administración los cambia, pausa o agrega en «Promociones» (F6).
- **Pacientes** con legajo único (ficha, documentación, REPROCANN con vencimientos y alertas, historia clínica, tarjeta de socio con QR).
- **Dispensaciones** con trazabilidad del lote de origen y **donaciones voluntarias** (promociones de la dispensa), caja, arqueo y cierres.
- **Trazabilidad / Stock** y **Cultivo** (genéticas, fases, registros), inventario de insumos.
- **Fidelización** (sellos, cupones, membresías y planes), personal y fichaje, liquidaciones, tareas y organigrama.
- Dashboard, auditoría, usuarios y permisos, periféricos y ticket, importar/exportar.

En el sistema real se conecta a la nube (Supabase), con ingreso por correo y clave, respaldo cifrado e integración con Google Drive.

## Compilar
`python3 tools/build.py` arma `index.html` desde `dev.html` y `js/` (necesita esbuild). `dev.html` abre la versión sin minificar.

Desarrollado por **Vincular Business**.

## V27.67 · Acceso del equipo con el diseño de Vincular Business (06/12/2026)
- Pantalla dividida (tarjeta de ingreso + panel violeta con lo que hace el sistema) y pie de Vincular Business. No cambia cómo se entra. Archivo `js/vb-login-skin.js` (generado por `<AlmacenRAVE>/tools/demos/vb_login_skin.py ong index.html`).
