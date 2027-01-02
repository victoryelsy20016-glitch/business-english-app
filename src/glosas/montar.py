"""Une posiciones y traducciones en glosas.js. Uso: python3 src/glosas/montar.py p012 medidas.json   (falla si el texto no coincide palabra por palabra)"""
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__));pg,f=sys.argv[1:3];W=json.load(open(f));i=0;g=[]
for ln in open(f'{H}/{pg}.txt'):
    if ln.startswith('#') or not ln.strip(): continue
    for ch in ln.strip().split(' / '):
        en,es=ch.rsplit('=',1);ws=en.replace('&',' ').split()
        got=[x[0] for x in W[i:i+len(ws)]];assert got==ws,(ws,got)
        if es!='-': g.append([i,i+len(ws)-1,es])
        i+=len(ws)
assert i==len(W),(i,len(W))
open(f'{H}/../../glosas.js','w').write('/* ===== TRADUCCIÓN AL TOCAR (prueba) ===== w = [x, y, ancho, alto] de cada palabra en diezmilésimas de la página; g = [primera, última, español].\n   Generado por src/glosas (no editar a mano). Si cambia la página, volver a medir. */\nconst GLOSAS = '+json.dumps({pg:{'w':[x[1:5] for x in W],'g':g}},ensure_ascii=False,separators=(',',':'))+';\n')
print(len(g),'expresiones')
