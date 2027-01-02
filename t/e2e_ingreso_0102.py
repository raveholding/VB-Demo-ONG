"""2027-01-02 · La demo ONG muestra las mismas formas de entrar: huella, PIN, correo y clave, y Google (ejemplo). Uso: python3 t/e2e_ingreso_0102.py [carpeta]"""
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));C=sys.argv[1] if len(sys.argv)>1 else '';F=[]
def chk(c,n):print(('ok    ' if c else 'FALLA ')+n);c or F.append(n)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for w in(1366,390):
        p=b.new_page(viewport={'width':w,'height':850});er=[];p.on('pageerror',lambda e:er.append(str(e)));dentro=lambda:p.locator('#app').is_visible() and not p.locator('#login').is_visible()
        def abre():p.goto('file://'+R+'/index.html#acceso');p.evaluate("localStorage.clear()");p.reload();p.wait_for_timeout(900)
        abre();C and p.screenshot(path=f'{C}/demo-{w}.png');chk(all(p.locator(x).is_visible() for x in('#lgHuella','#lgPin','#lgMail','#lgGoo','#lgPub')) and not p.locator('#lgMailF').is_visible() and not p.locator('#lgPinF').is_visible(),f'{w}: las cuatro formas a la vista')
        chk(p.evaluate("document.documentElement.scrollWidth-innerWidth")<=2,f'{w}: sin desborde')
        p.click('#lgPin');p.fill('#lgPinIn','1234');p.click('#lgPinF button');p.wait_for_timeout(500);chk(dentro(),f'{w}: PIN')
        abre();p.click('#lgMail');p.click('#lgMailF button');p.wait_for_timeout(500);chk(dentro(),f'{w}: correo y clave')
        abre();p.click('#lgGoo');p.wait_for_timeout(500);chk(dentro(),f'{w}: Google de ejemplo')
        abre();p.click('#lgHuella');p.wait_for_timeout(300);p.click('#huGo');p.wait_for_timeout(3000);chk(dentro(),f'{w}: huella');chk(not er,f'{w}: sin errores {er[:2]}')
print('FALLAS',F or 'ninguna');sys.exit(bool(F))
