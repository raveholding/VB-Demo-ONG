"""Lotes en la demo ONG: quien preside edita, une, borra y restaura aunque ya se haya dispensado; el resto no. Uso: python3 t/e2e_lotes_1230.py"""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fallas=[]
def chk(c,n,x=''):print(('ok    ' if c else 'FALLA ')+n,'' if c else x);c or fallas.append(n)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for w in(1366,390):
        p=b.new_page(viewport={'width':w,'height':850});er=[];p.on('pageerror',lambda e:er.append(str(e)));W=lambda t=250:p.wait_for_timeout(t);S=lambda:p.evaluate("JSON.parse(localStorage.getItem('vbong2'))")
        def entra(q):
            p.goto('file://'+R+'/index.html#acceso');p.reload();W(800);p.click('#lgHuella');W(200)
            for _ in(1,2):
                if p.locator('#huQ').count():p.select_option('#huQ',q)
            p.click('#huGo');W(3000);p.evaluate("location.hash='stock'");W(500)
        p.goto('file://'+R+'/index.html');p.evaluate("localStorage.clear()");entra('E01');s=S();c={}
        for d in s['disp']:
            for x in d['items']:c[x.get('sid')]=c.get(x.get('sid'),0)+1
        G=[x for x in s['stock'] if x['unidad']=='g'];A=max(G,key=lambda x:c.get(x['id'],0));Bb=[x for x in G if x is not A][0];n=len([d for d in s['disp'] if any(x.get('sid')==A['id'] for x in d['items'])]);nb=len([d for d in s['disp'] if any(x.get('sid')==Bb['id'] for x in d['items'])])
        g=lambda i:[x for x in S()['stock'] if x['id']==i][0]
        chk(n>0 and p.locator('[data-led]').count()==len(s['stock']),'presidencia ve Editar y Borrar');chk(p.evaluate("document.documentElement.scrollWidth-innerWidth")<=2,'sin desborde')
        p.click(f"[data-led='{A['id']}']");W();p.screenshot(path=f'/tmp/lt/demo{w}.png');p.fill('#fLed [name=n]','Corregido <b>');p.fill('#fLed [name=c]','77.5');p.fill('#fLed [name=m]','mal cargado');p.click('#fLed button');W(400);z=g(A['id'])
        chk(z['nombre']=='Corregido <b>' and z['cant']==77.5 and all(x['nombre']=='Corregido <b>' for d in S()['disp'] for x in d['items'] if x.get('sid')==A['id']),'corrige nombre, stock y dispensas')
        p.click(f"[data-led='{A['id']}']");W();p.click('#mdBox summary');p.select_option('#fLun [name=d]',Bb['id']);p.fill('#fLun [name=m]','repetido');p.click('#fLun button');W(400);k=S();chk(g(A['id'])['cant']==0 and abs(g(Bb['id'])['cant']-Bb['cant']-77.5)<.01 and bool(g(A['id'])['baja']) and not any(x.get('sid')==A['id'] for d in k['disp'] for x in d['items']),'une dos lotes sin perder nada')
        p.click(f"[data-lbo='{Bb['id']}']");W();p.fill('#fLbo [name=m]','error de carga');p.click('#fLbo button');W(400);chk(g(Bb['id'])['cant']==0 and p.locator(f"[data-lbo='{Bb['id']}']").count()==0,'borra un lote dispensado');p.click('#main details summary, main details summary, .card details summary');p.click(f"[data-lre='{Bb['id']}']");W(400);chk(not g(Bb['id']).get('baja') and g(Bb['id'])['cant']>0,'y lo restaura')
        p.evaluate("location.hash='dispensar'");W(500);chk('Corregido' not in p.inner_text('body'),'el lote de baja no se ofrece al dispensar');o=[e for e in s['eq'] if e['rol']!='Presidencia'][0]['id'];p.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('vbong2'));s.yo=null;localStorage.setItem('vbong2',JSON.stringify(s))})()");entra(o);chk(p.locator('[data-led],[data-lbo]').count()==0,'el resto del equipo no puede');chk(not er,'sin errores',er);p.close()
print('FALLAS',fallas or 'ninguna')
