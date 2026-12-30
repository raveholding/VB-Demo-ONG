"""Vincular Business 1.0 · calendario, consultar, motivo, informes y avisos en la demo ONG. Uso: python3 t/e2e_extras_1229.py"""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fallas=[]
def chk(c,n,x=''):
    print(('ok    ' if c else 'FALLA ')+n,'' if c else x);c or fallas.append(n)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for w in(1366,390):
        p=b.new_page(viewport={'width':w,'height':850});er=[];p.on('pageerror',lambda e:er.append(str(e)));W=lambda t=250:p.wait_for_timeout(t);S=lambda:p.evaluate("JSON.parse(localStorage.getItem('vbong2'))")
        F=lambda n:p.screenshot(path='/tmp/xd-%d-%s.png'%(w,n));des=lambda n:chk(p.evaluate("document.documentElement.scrollWidth-innerWidth")<=2,'sin desborde: '+n)
        def entra(q='E01'):
            p.goto('file://'+R+'/index.html#acceso');p.reload();W(800);p.click('#lgHuella');W(200)
            if p.locator('#huQ').count():p.select_option('#huQ',q)
            p.click('#huGo');W(3000)
        ir=lambda h:(p.evaluate("h=>{location.hash=h}",h),W(350))
        p.goto('file://'+R+'/index.html');p.evaluate("localStorage.clear()");entra()
        chk(p.locator('#vbxBtn .vbx-n').count()==1,'botón de calendario con contador');chk(p.locator('#vbxCalc').count()==(1 if w>900 else 0),'calculadora arriba')
        F('inicio');p.keyboard.press('Alt+a');W();chk(p.locator('#vbxCal').is_visible(),'Alt + A abre');t=p.inner_text('#vbxCal');chk('Llamar a los pacientes' in t and 'atrasado' in t.lower(),'muestra recordatorios y atrasados',t[-500:]);F('cal')
        p.click('#vbxCal [data-nu]');p.fill('#vx-t','Prueba <b>uno');p.fill('#vx-h','10:30');p.click('#vbxCal form [type=submit]');W();r=[x for x in S()['recs'] if 'Prueba' in x['t']];chk(len(r)==1 and '<' not in r[0]['t'] and r[0]['h']=='10:30','guarda el recordatorio',r)
        p.locator('#vbxCal li',has_text='Prueba').locator('input').check();W();chk([x for x in S()['recs'] if 'Prueba' in x['t']][0]['done']==1,'marca hecho');p.keyboard.press('Escape');W();chk(not p.locator('#vbxCal').is_visible(),'Esc cierra')
        if w>900:p.click('#vbxCalc');W();chk(p.locator('#vbkalc').is_visible(),'abre la calculadora');p.click('#vbxCalc');W();chk(not p.locator('#vbkalc').is_visible(),'y la cierra')
        ir('dispensar');n=len(S()['disp']);p.keyboard.press('Alt+p');W();p.fill('#vx-c','indica');W(400);t=p.inner_text('#vx-r');chk('$' in t,'consulta por nombre',t);F('con')
        if p.locator('#vx-r [data-ve]').count():p.locator('#vx-r [data-ve]').first.click();W()
        chk('Quedan' in p.inner_text('#vx-r') and p.locator('[data-del]').count()==0,'muestra aporte y stock sin cargar');F('con2');p.keyboard.press('Escape');W()
        chk(not any('Control' in a['acc'] for a in S()['audit']),'consultar no figura como producto quitado')
        p.click('[data-vxc]');W();p.fill('#vx-c','7790000000017');p.press('#vx-c','Enter');W();chk('Picador' in p.inner_text('#vx-r'),'lee el código de barras');p.click('#vx-r [data-ag]');W(500);chk(p.locator('#fPQ').count()==1,'agregar pasa a la cantidad');p.keyboard.press('Enter');W(400)
        chk(p.locator('[data-del]').count()==1,'queda en la dispensa');p.click('[data-del]');W();chk(p.locator('.vbx-m').count()==1,'quitar el único pide motivo');p.click('.vbx-m form [type=submit]');W(100);chk('obligatorio' in p.inner_text('.vbx-m .vbx-e'),'el motivo es obligatorio');F('mot')
        p.click('.vbx-m .vbx-3 [data-x]');W();chk(p.locator('[data-del]').count()==1,'«Volver» no borra nada')
        p.click('[data-fk=F7]') if w>900 else p.evaluate("document.querySelector('[data-fk=F7]').click()");W();p.locator('.vbx-m [name=mt]').nth(3).check();p.click('.vbx-m form [type=submit]');W(1600);chk(p.locator('[data-del]').count()==0,'F7 borra con motivo');au=S()['audit'];chk(any(a['acc']=='Control: motivo' and 'consulta' in a['det'] for a in au),'motivo en la auditoría',au[:4])
        ir('caja');p.click('[data-ctla]');W();chk('Era una consulta' in p.inner_text('.vbctrl'),'el motivo se ve en Control de caja',p.inner_text('.vbctrl')[:500]);F('ctl');p.click('.vbctrl [data-x]')
        ir('informes');t=p.inner_text('.vbx-i');chk('Pacientes atendidos' in t and '$' in t,'informes');des('informes');F('inf')
        for k in('pac','usr','dia','med','prod'):p.click('[data-itab=%s]'%k);W(150);chk(p.locator('.vbx-i tbody tr').count()>0,'informe por '+k)
        for k in('hoy','7','ant','otro','mes'):p.click('[data-iper="%s"]'%k);W(150);chk(p.locator('.vbx-i').count()==1 and 'NaN' not in p.inner_text('.vbx-i'),'fechas: '+k)
        tot=p.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('vbong2')),m=new Date(),k=m.getFullYear()+'-'+String(m.getMonth()+1).padStart(2,'0');return s.disp.filter(d=>!d.anulada&&d.fecha.startsWith(k)).reduce((a,d)=>a+d.items.reduce((x,i)=>x+i.aporte,0),0)+(s.ventas||[]).filter(v=>!v.anulada&&v.fecha.startsWith(k)).reduce((a,v)=>a+v.total,0)})()");chk('{:,}'.format(round(tot)).replace(',','.') in p.inner_text('.vbx-i .k4'),'el total coincide con las dispensas',[tot,p.inner_text('.vbx-i .k4')])
        with p.expect_download() as dl:p.click('[data-icsv]')
        c=open(dl.value.path(),encoding='utf-8-sig').read();chk(c.startswith('"Producto";') and len(c.split('\n'))>1,'descarga la planilla',c[:200])
        p.locator('.vbx-i tbody tr').first.click();W();chk('Últimas entregas' in p.inner_text('.vbx-m'),'detalle de una fila');F('det');p.keyboard.press('Escape');W()
        ir('config');chk('Vincular Business 1.0' in p.inner_text('#view'),'versión 1.0 en Configuración');p.locator('[data-sc=avisos]').click();W();p.select_option('[data-av=pos]','arriba');p.click('[data-avp]');W(200);bx=p.locator('#toast').bounding_box();chk(bx['y']<200,'avisos arriba',bx);F('avi');des('configuración')
        p.locator('[data-sc=funciones]').click();W();p.locator('label.sw:has([data-cfg=x_calendario])').click();W(300);ir('inicio');chk(p.locator('#vbxBtn').count()==0,'se puede apagar el calendario')
        p.evaluate("document.querySelector('#salir').click()");W();entra('E05');ir('informes');chk('no tenés permiso' in p.inner_text('#view').lower(),'Dispensario no ve informes',p.inner_text('#view')[:200]);chk(p.locator('#nav a[href="#informes"]').count()==0,'ni en el menú');chk(not er,'sin errores',er);p.close()
print('FALLAS:',fallas or 'ninguna')
