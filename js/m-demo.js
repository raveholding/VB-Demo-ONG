/* Demo pública del Sistema VB ONG: sin nube, con datos ficticios guardados sólo en este navegador.
   El ingreso del equipo muestra los usuarios de ejemplo para entrar con un toque (como en las demás demos de Vincular Business). */
(function (g) {
  'use strict';
  var CM = g.CM; if (!CM) return;
  var cfg = g.CM_CFG || {}; if (cfg.url && cfg.key) return; /* con nube configurada no se toca nada */
  var esc = CM.esc || function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); };
  var V = CM.VIEWS, base = V && V.acceso;
  function ini(n) { return String(n || '?').replace(/\(.*?\)/g, '').trim().split(/[\s,]+/).slice(0, 2).map(function (w) { return w.charAt(0).toUpperCase(); }).join(''); }
  if (V) V.acceso = function () {
    var ya = CM.usuarioActual && CM.usuarioActual();
    if (ya && base) return base();
    var us = (CM.db.users || []).filter(function (u) { return u.activo; });
    return '<div class="pubpage"><div class="card login"><div style="text-align:center"><img src="assets/logo.png" alt="Tu Asociación Cannábica" style="max-width:240px;height:auto"></div>' +
      '<h1>Acceso del equipo</h1><div class="note" style="margin:10px 0 14px"><b>Demo.</b> Elegí un usuario para probar el sistema con su rol. Los datos son ficticios y se guardan sólo en este navegador; en el sistema real el ingreso es con correo y clave.</div>' +
      '<div class="demo-us" style="display:grid;gap:10px">' + us.map(function (u) {
        return '<button type="button" class="btn" data-act="demo-entrar" data-v="' + esc(u.id) + '" style="justify-content:flex-start;gap:12px;padding:12px 14px;border-radius:14px;text-align:left;width:100%"><span style="display:inline-grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--ac);color:var(--ac-ink);font-weight:700;flex:none">' + esc(ini(u.nombre)) + '</span><span><b>' + esc(u.nombre) + '</b><br><small style="color:var(--mu)">' + esc((CM.ROLES && CM.ROLES[u.rol]) || u.rol) + '</small></span></button>';
      }).join('') + '</div>' +
      '<div class="row" style="justify-content:space-between;margin-top:14px"><a class="btn sm" href="#/m">Volver al sitio</a><button type="button" class="btn sm" data-act="demo-reiniciar">↺ Reiniciar demo</button></div>' +
      '<p class="hint" style="margin-top:12px">Desarrollado por <b>VINCULAR BUSINESS</b> · <i>Tu idea, en buenas manos.</i></p></div></div>';
  };
  CM.acts['demo-entrar'] = function (t) {
    var u = (CM.db.users || []).filter(function (x) { return x.id === t.getAttribute('data-v') && x.activo; })[0]; if (!u) return;
    CM.ses.set(u.id); CM.db.cfg.rol = u.rol; CM.db.cfg.operador = u.nombre;
    if (CM.audit) CM.audit('Ingreso al sistema', u.nombre + ' · rol ' + u.rol + ' (demo)'); CM.save();
    g.location.hash = '#/inicio'; CM.render();
  };
  CM.acts['demo-reiniciar'] = function () {
    if (!g.confirm('¿Volver a los datos de ejemplo? Se borra lo que cargaste en esta demo.')) return;
    try { Object.keys(g.localStorage).forEach(function (k) { if (/^cm/i.test(k)) g.localStorage.removeItem(k); }); } catch (e) { /* nada */ }
    try { g.indexedDB.databases && g.indexedDB.databases().then(function (l) { l.forEach(function (d) { if (d.name) g.indexedDB.deleteDatabase(d.name); }); g.location.reload(); }); } catch (e) { g.location.reload(); }
    CM.ses.clear(); setTimeout(function () { g.location.reload(); }, 400);
  };
})(window);
