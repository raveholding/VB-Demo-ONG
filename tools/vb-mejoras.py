# Pone js/vb-mejoras.js dentro de index.html (la demo publicada), entre marcas. Se puede correr las veces que haga falta.
# Uso: python3 tools/vb-mejoras.py [all.js de AlmacenRAVE para tomar los íconos]
import re,sys,json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');J=R+'/js/vb-mejoras.js';x=open(J).read()
if len(sys.argv)>1:
    s=open(sys.argv[1]).read();d={}
    for e in ('🔍','🔔','✨','🌙','🌐','☀️'):
        m=re.search('"'+e.rstrip('\ufe0f')+'\ufe0f?":"(data:image/webp;base64,[A-Za-z0-9+/=]+)"',s);d[e]=m[1] if m else None
        print(e,bool(m))
    x=re.sub(r'/\*IMG\*/.*?/\*FIN\*/',lambda m:'/*IMG*/'+json.dumps({k:v for k,v in d.items() if v},ensure_ascii=False)+'/*FIN*/',x,count=1);open(J,'w').write(x)
# js/vb-asistente.js (AlmacenRAVE/tools/ong/armar.py) va primero
x=open(R+'/js/vb-asistente.js').read()+x
# js/vb-control.js (AlmacenRAVE/tools/control/armar.py) va al final
x=x.rstrip()+'\n'+open(R+'/js/vb-control.js').read().rstrip()+'\n'
# js/vb-extras.js (AlmacenRAVE/tools/ong/armar-extras.py demo) cierra: calendario, consultar, motivo, informes y avisos
x=x+open(R+'/js/vb-extras.js').read().rstrip()+'\n'
# va DENTRO del script principal (las funciones de la demo son internas), justo después del arranque
h=open(R+'/index.html').read();A='/* <vb-mejoras> */';Z='/* </vb-mejoras> */'
h=re.sub('<!-- vb-mejoras -->.*?<!-- /vb-mejoras -->\n?','',h,flags=re.S);h=re.sub(re.escape(A)+'.*?'+re.escape(Z)+'\n','',h,flags=re.S)
M='if(S.yo&&E(S.yo))entrar(E(S.yo));else{S.yo=null;rutaPublica()}\n';assert h.count(M)==1;h=h.replace(M,M+A+'\n'+x+Z+'\n');open(R+'/index.html','w').write(h);print('OK',len(h))
