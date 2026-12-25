"""2026-12-19 (Chromium real, datos de ejemplo de la demo). Venta de otros rubros (Parafernalia) en Dispensar, igual que en
Cannabismática: sin paciente, descuenta stock, entra a la misma caja, la dispensa sigue pidiendo paciente, operación mixta,
anulación, cierre con totales por rubro, alta de rubro y producto desde Trazabilidad y stock, y celular.
Uso: python3 t/e2e_venta_rubros_1219.py"""
import http.server, os, socketserver, threading
from playwright.sync_api import sync_playwright
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(RAIZ)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
U = 'http://127.0.0.1:%d/index.html' % srv.server_address[1]
oks, fallas = [0], []
def chk(c, n):
    if c: oks[0] += 1; print('ok  ' + n)
    else: fallas.append(n); print('FALLA ' + n)
with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={'width': 1280, 'height': 900})
    ctx.route('**/fonts.googleapis.com/**', lambda r: r.abort()); ctx.route('**/fonts.gstatic.com/**', lambda r: r.abort())
    p = ctx.new_page(); errs = []
    p.on('pageerror', lambda e: errs.append(str(e)))
    p.goto(U); p.wait_for_timeout(600); ev = p.evaluate
    ev("localStorage.clear()"); p.goto(U + '#acceso'); p.reload(); p.wait_for_timeout(700)
    def st(x): return ev("(S=>(%s))(JSON.parse(localStorage.getItem('vbong2')))" % x)
    def ir(h): ev("location.hash='%s'" % h); p.wait_for_timeout(350)
    def dedo(quien=None):
        p.wait_for_selector('#huGo')
        if quien: p.select_option('#huQ', quien)
        p.click('#huGo'); p.wait_for_timeout(900)
    def marca(sel):  # al marcar, el sistema pide la cantidad (24/12/2026): Enter la confirma
        p.click(sel); p.wait_for_timeout(200)
        if p.locator('#fPQ').count(): p.press('#fPQ input', 'Enter'); p.wait_for_timeout(150)
    def cerrar(): p.keyboard.press('Escape'); p.wait_for_timeout(150)
    p.click('#lgHuella'); dedo('E01')
    chk(st("S.yo") == 'E01', 'entra la presidencia de la demo')
    chk(st("S.vrub.length===1&&S.vprod.length===3&&S.vprod.every(x=>/\\(ejemplo\\)/.test(x.n))"), 'datos de ejemplo de Parafernalia rotulados «(ejemplo)»')
    chk(st("S.caja.abierta"), 'la caja de la demo está abierta')
    ir('dispensar')
    chk(p.locator('[data-vprod]').count() == 3, 'Dispensar muestra los productos de venta')
    chk(p.locator('.tabs [data-cat="vr:VR-1"]').count() == 1, 'y la pestaña 🛍️ Parafernalia')
    sid = st("S.stock.find(s=>s.estado==='Disponible'&&s.tipo!=='flor'&&s.cant>0).id")
    p.click('[data-prod="%s"]' % sid); p.wait_for_timeout(200)
    chk('Tocá un producto' in p.locator('#view').inner_text(), 'un producto de cannabis sin paciente no se agrega (pide la huella)')
    s0 = st("S.vprod.find(x=>x.id==='VP-2').cant")
    marca('[data-vprod="VP-2"]'); marca('[data-vprod="VP-2"]')
    chk('2 u · Papelillos' in p.locator('#view').inner_text() and '$ 3.000' in p.locator('#view').inner_text(), 'dos toques = 2 u · $ 3.000')
    chk('Cobrar venta' in p.locator('#conf').inner_text() and p.locator('#conf').is_enabled(), 'sin paciente el botón cobra la venta')
    chk('no hace falta paciente' in p.locator('#view').inner_text(), 'avisa que no hace falta paciente')
    p.keyboard.press('F12'); p.wait_for_timeout(300)
    chk(p.locator('#fVt').count() == 1, 'F12 abre el cobro')
    p.fill('#fVt [name=rec]', '5000'); p.wait_for_timeout(100)
    chk('Vuelto' in p.locator('#vtVu').inner_text(), 'calcula el vuelto: %s' % p.locator('#vtVu').inner_text())
    p.keyboard.press('F12'); p.wait_for_timeout(400)
    chk(st("S.vprod.find(x=>x.id==='VP-2').cant") == s0 - 2, 'el stock baja de %s a %s' % (s0, st("S.vprod.find(x=>x.id==='VP-2').cant")))
    mv = st("S.caja.movs.filter(m=>m.tipo==='Venta').map(m=>[m.rub,m.importe,m.met])")
    chk(mv == [['Parafernalia', 3000, 'Efectivo']], 'entra a la misma caja con su rubro: %s' % mv)
    chk(st("S.audit[0].acc") == 'Venta de mostrador', 'queda en la auditoría')
    chk(p.locator('#md .tk').count() == 1 and 'Comprobante de venta' in p.locator('#md .tk').inner_text(), 'ticket de la venta')
    cerrar()
    # operación mixta: paciente con REPROCANN vigente
    pac = st("S.pac.find(p=>p.activo&&p.huella&&!p.rep.tramite&&p.rep.vence>=new Date().toISOString().slice(0,10)).id")
    nd = st("S.disp.length")
    p.click('#idP'); dedo(pac)
    marca('[data-prod="%s"]' % sid); marca('[data-vprod="VP-1"]')
    chk('Venta de mostrador' in p.locator('#view').inner_text(), 'el total separa aporte y venta')
    p.click('#conf'); p.wait_for_timeout(300)
    if p.locator('#huGo').count(): dedo(pac)
    p.wait_for_timeout(300)
    chk(st("S.disp.length") == nd + 1 and st("S.disp[0].items.every(x=>x.sid)"), 'la dispensa se registra sólo con el cannabis')
    chk(st("S.ventas.length") == 2 and st("S.vprod.find(x=>x.id==='VP-1').cant") == 11, 'y se cobra la venta en la misma operación')
    chk(p.locator('#md .tk').count() == 2, 'el comprobante muestra la dispensa y la venta')
    cerrar()
    # anular
    ir('caja'); p.click('[data-vanul] >> nth=0'); dedo()
    chk(st("S.ventas.filter(v=>v.anulada).length") == 1, 'se anula una venta')
    chk(st("S.vprod.find(x=>x.id==='VP-1').cant") == 12 or st("S.vprod.find(x=>x.id==='VP-2').cant") == s0, 'vuelve el stock')
    # arqueo y cierre
    p.click('[data-tc="arqueo"] >> nth=0'); p.wait_for_timeout(250)
    t = p.locator('#view').inner_text()
    t = t.lower(); chk('totales por rubro' in t and 'parafernalia' in t and 'dispensa (aportes)' in t, 'el arqueo separa Dispensa y Parafernalia')
    tot_caja = st("S.caja.movs.reduce((a,m)=>a+(m.tipo==='Egreso'?-m.importe:m.tipo==='Pendiente'?0:m.importe),0)")
    fila = p.locator('#view table.stack tr:has-text("Total")').last.inner_text()
    chk(('$ ' + format(tot_caja, ',').replace(',', '.')) in fila, 'el total de la tabla por rubro (neto) = lo que entró y salió de la caja: %s · %s' % (tot_caja, fila.replace(chr(9), ' ')))
    chk('Egresos' in p.locator('#view').inner_text() and 'Neto' in p.locator('#view').inner_text(), 'columnas Ingresos · Egresos · Neto como en Cannabismática')
    vend = st("S.ventas.filter(v=>!v.anulada).reduce((a,v)=>a+v.total,0)")
    p.click('#fCi button'); dedo()
    chk(not st("S.caja.abierta") and st("S.caja.hist[0].rub && S.caja.hist[0].rub['Parafernalia']") == vend, 'el cierre guarda Parafernalia = ventas no anuladas ($ %s)' % vend)
    chk('Totales por rubro' in p.locator('#md').inner_text() and p.locator('#tkCi').count() == 1, 'ticket del cierre con los totales por rubro')
    cerrar()
    chk('Parafernalia' in p.locator('#view').inner_text(), 'el historial de cierres muestra el rubro')
    # sin caja no se cobra
    ir('dispensar'); marca('[data-vprod="VP-3"]'); p.click('#conf'); p.wait_for_timeout(250)
    chk(p.locator('#fVt').count() == 0 and st("S.ventas.length") == 2, 'con la caja cerrada no se cobra')
    p.keyboard.press('F7'); p.wait_for_timeout(150)
    # alta de rubro y producto
    ir('stock'); p.click('[data-tst="vta"]'); p.wait_for_timeout(200)
    p.click('#vrN'); p.fill('#fVr [name=n]', 'Indumentaria'); p.click('#fVr button'); p.wait_for_timeout(200)
    chk(st("S.vrub.some(r=>r.n==='Indumentaria')"), 'nuevo rubro de venta')
    p.click('#vpN'); p.fill('#fVp [name=n]', 'Remera (prueba)'); p.select_option('#fVp [name=r]', label='Indumentaria'); p.fill('#fVp [name=p]', '9000'); p.fill('#fVp [name=c]', '4'); p.click('#fVp button.pri'); p.wait_for_timeout(200)
    chk(st("S.vprod.some(x=>x.n==='Remera (prueba)'&&x.cant===4&&x.precio===9000)"), 'nuevo producto con precio y stock')
    # XSS: el nombre del rubro se muestra escapado en Dispensar
    p.click('#vrN'); p.fill('#fVr [name=n]', '<img src=x onerror="window.__xss=1">'); p.click('#fVr button'); p.wait_for_timeout(200)
    p.click('#vpN'); p.fill('#fVp [name=n]', 'Prueba XSS'); p.select_option('#fVp [name=r]', index=2); p.fill('#fVp [name=p]', '100'); p.fill('#fVp [name=c]', '1'); p.click('#fVp button.pri'); p.wait_for_timeout(200)
    ir('dispensar'); p.wait_for_timeout(300)
    chk(ev("!window.__xss") and p.locator('.tabs img').count() == 0 and '<img' in p.locator('.tabs').first.inner_text() + ''.join(p.locator('.tabs').all_inner_texts()), 'el nombre del rubro no se ejecuta como HTML')
    # «el que dispensa puede vender»: un usuario con Dispensa y sin Caja cobra, pero no anula
    ev("(()=>{const S=JSON.parse(localStorage.getItem('vbong2'));const e=S.eq.find(x=>x.rol!=='Presidencia'&&x.huella);e.perm=['disp','pac'];S.caja.abierta=true;S.caja.desde=new Date().toISOString();S.caja.movs=[];S.yo=null;localStorage.setItem('vbong2',JSON.stringify(S));window.__eid=e.id})()")
    eid = ev("window.__eid"); p.goto(U + '#acceso'); p.reload(); p.wait_for_timeout(700); p.click('#lgHuella'); dedo(eid)
    chk(st("S.yo") == eid, 'entra un usuario de Dispensa sin permiso de Caja')
    ir('dispensar'); marca('[data-vprod="VP-3"]'); p.click('#conf'); p.wait_for_timeout(300)
    chk(p.locator('#fVt').count() == 1, 'puede cobrar la venta (mismo permiso que dispensar)')
    p.keyboard.press('F12'); p.wait_for_timeout(400); cerrar()
    nv = st("S.ventas.length")
    chk(st("S.caja.movs.some(m=>m.tipo==='Venta')"), 'la venta entra a la caja')
    chk(not errs, 'sin errores de JavaScript: %s' % errs[:2])
    p.set_viewport_size({'width': 390, 'height': 844}); ir('dispensar')
    chk(ev("document.documentElement.scrollWidth-document.documentElement.clientWidth") <= 2, 'celular: Dispensar sin desborde')
    ir('stock'); chk(ev("document.documentElement.scrollWidth-document.documentElement.clientWidth") <= 2, 'celular: Venta de otros rubros sin desborde')
    b.close()
print('%d ok · %d fallas %s' % (oks[0], len(fallas), fallas))
