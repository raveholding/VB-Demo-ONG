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

## Novedades (2026-12-19) · Venta de otros rubros (parafernalia)
Igual que en Cannabismática (en `index.html`, que es la demo publicada):
- **Trazabilidad y stock → «Venta de otros rubros»**: rubros de venta (viene **Parafernalia** con 3 productos rotulados «(ejemplo)») y productos con precio, stock, mínimo y código de barras; ingreso/egreso de stock y ventas del día.
- **Dispensar**: pestaña 🛍️ Parafernalia y tarjetas de productos. Se venden como cualquier producto de mostrador: **no piden paciente**, descuentan stock y entran a **la misma caja** (movimiento «Venta» con su rubro). F12 «Cobrar venta» con medio y vuelto; ticket opcional. Con cannabis + productos, F12 dispensa (con paciente y huella) y cobra la venta en la misma operación.
- **Quién cobra**: el que dispensa (permiso de Dispensa, como en Cannabismática); anular pide permiso de Caja y huella.
- **Caja**: «Anular venta» (devuelve el stock y registra el egreso). **Arqueo y cierre con totales por rubro**: Ingresos · Egresos · Neto (🌿 Dispensa · 🛍️ Parafernalia · otros ingresos y egresos) y el Total, que cierra con lo que entró y salió de la caja; se guardan en el historial y en el **ticket del cierre**.
- Prueba: `t/e2e_venta_rubros_1219.py` (37 controles). Nota: la versión modular (`dev.html` + `js/`) es anterior y no es la publicada; no se tocó ni se volvió a armar (`tools/build.py` reemplazaría la demo publicada).

## Acceso del equipo con el diseño de Vincular Business (06/12/2026)
- Pantalla dividida (tarjeta de ingreso + panel violeta con lo que hace el sistema) y pie de Vincular Business. No cambia cómo se entra. Archivo `js/vb-login-skin.js` (generado por `<AlmacenRAVE>/tools/demos/vb_login_skin.py ong index.html`).

## Mejoras de Vincular Business (24/12/2026)
Barra superior con los mismos íconos que las demás demos, menú lateral que se pliega (botón «Dejar fijo») y asistente con voz (✨). Archivo `js/vb-mejoras.js`; se pone en `index.html` con `python3 tools/vb-mejoras.py`. Es una capa: no cambia dispensas, caja ni datos.

## Asistente de Vincular Business (25/12/2026)
- Mismo asistente que Almacén RAVE (núcleo y cambio de precios compartidos): pestañas «Hablar» y «Avisos», voz con Alt + V mantenido o 🎤, y cambio de aportes y precios con confirmación y registro en la auditoría.
- Respeta los permisos de cada usuario, no muestra historias clínicas, no da indicaciones de dosis y los avisos no nombran pacientes. Las respuestas se arman en el equipo; el micrófono usa el servicio de voz del navegador.
- Se genera con `python3 <AlmacenRAVE>/tools/ong/armar.py js/vb-asistente.js` y después `python3 tools/vb-mejoras.py`. Los datos se conectan en `js/vb-mejoras.js`. Prueba: `t/e2e_asistente_1225.py`.

## Control de caja (25/12/2026)
- **Quien no puede cerrar la caja** no ve lo esperado y tiene «🧮 Contar la caja» en Gestión de caja: cuenta billetes, tarjetas y transferencias. Si no coincide cuenta una vez más, sin que se le diga cuánto falta. No cierra la caja: el cierre se hace como siempre.
- **Quien puede cerrarla** tiene «🔎 Control de caja»: operaciones sin terminar por persona (productos quitados, cantidades bajadas, dispensas borradas o en pausa descartadas), conteos contra lo esperado y pérdidas del mes.
- Todo queda en la auditoría («Control: …»); no se modifica ningún dato anterior. El conteo a ciegas se apaga con un botón en la misma pantalla (permiso de Configuración).
- Se genera desde `AlmacenRAVE/tools/control` (`actualizar.sh`).

## Funciones de Vincular Business 1.0 (29/12/2026)
- Calendario con recordatorios (Alt + A), «Consultar» aporte y stock sin cargar (Alt + P), motivo si la dispensa entera queda sin entregar, Informes, avisos y sonidos del equipo y la versión en Configuración. Se prenden o apagan en Configuración → Funciones.
- Se genera con `<AlmacenRAVE>/tools/ong/armar-extras.py demo js/vb-extras.js` y después `python3 tools/vb-mejoras.py`. Prueba: `t/e2e_extras_1229.py`.
