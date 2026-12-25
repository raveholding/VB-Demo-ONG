"""2026-12-25 · Asistente de Vincular Business en la demo ONG. Uso: python3 t/e2e_asistente_1225.py"""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fallas=[]
def chk(c,n,x=''):
    print(('ok    ' if c else 'FALLA ')+n,'' if c else x);c or fallas.append(n)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for w in(1280,390):
        p=b.new_page(viewport={'width':w,'height':850});er=[];p.on('pageerror',lambda e:er.append(str(e)))
        p.goto('file://'+R+'/index.html');p.wait_for_timeout(900);S=lambda:p.evaluate("JSON.parse(localStorage.getItem('vbong2'))")
        p.evaluate("localStorage.clear()");p.goto('file://'+R+'/index.html#acceso');p.reload();p.wait_for_timeout(800);p.click('#lgHuella');p.wait_for_timeout(200)
        if p.locator('#huSel').count():p.select_option('#huSel','E01')
        p.click('#huGo');p.wait_for_timeout(3200)
        chk(p.locator('#asisBtn .n2').count()==1,'contador de avisos (%d px)'%w);p.click('#asisBtn');p.wait_for_timeout(250)
        def di(t):p.fill('#asQ',t);p.press('#asQ','Enter');p.wait_for_timeout(200);return p.locator('#asis .am:not(.yo)').last.inner_text()
        r=di('cambiá el aporte de la índica a 4000');chk('$ 3.500 a $ 4.000' in r,'antes y después',r);p.click('#asis .asok .si');p.wait_for_timeout(300);chk([x for x in S()['stock'] if x['id']=='S1'][0]['aporte']==4000,'cambia al confirmar')
        r=di('subí el picador metálico 10%');chk('$ 9.350' in r,'porcentaje',r);r=di('no');chk(S()['vprod'][0]['precio']==8500,'con «no» queda igual')
        r=di('qué dosis de aceite tomo');chk('equipo médico' in r,'no da dosis',r);r=di('¿cuánto se dispensó hoy?');chk('ispens' in r,'consulta',r);r=di('¿qué hay pendiente?');chk('[' in r,'avisos con etiqueta',r);print('   ',r[:400])
        p.click('#asis [data-t=avisos]');p.wait_for_timeout(200);n=p.locator('#asis .asv').count();chk(n>0,'pestaña avisos %d'%n);p.screenshot(path='/tmp/ong-demo-%d.png'%w)
        p.locator('#asis [data-x=ir]').first.click();p.wait_for_timeout(300);chk(not p.locator('#asis').is_visible(),'«Abrir» lleva a la pantalla: '+p.evaluate("location.hash"))
        chk(p.evaluate("document.documentElement.scrollWidth-innerWidth")<=2,'sin desborde');chk(not er,'sin errores',er);p.close()
print('FALLAS:',fallas or 'ninguna')
