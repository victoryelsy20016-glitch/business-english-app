"""Crea shadow.js desde las palabras alineadas (align_shadow.py -> al.json). Uso: python3 src/shadow/build_shadow.py al.json
Parte cada intervención en frases cortas para repetir: fin de oración, o coma con pausa si la frase pasa de 4,5 s."""
import json,sys
D=json.load(open(sys.argv[1]))
INFO={'1.1':'Four people introduce themselves at a conference','1.2':'Two people meet during a break','1.4':'Leo, Hana and Tom meet at the summit'}
rows=[]
for id,L in D.items():
    out=[]
    for r in L:
        W=r['w'];T=[i for i,x in enumerate(W) if x[1] is not None];cuts=[0]
        end=lambda i:W[[j for j in T if j<i][-1]][2]
        for i in T[1:]:
            prev=W[i-1][0];gap=W[i][1]-end(i);dur=end(i)-W[next(j for j in T if j>=cuts[-1])][1]
            if (prev[-1] in '.?!' and dur>=.9) or (prev[-1] in ',–' and dur>=2.6 and gap>=.12): cuts.append(i)
        # una cola muy corta (menos de 0,9 s) se queda con la frase anterior
        if len(cuts)>1 and W[T[-1]][2]-W[cuts[-1]][1]<.8: cuts.pop()
        out.append([r['sp'].title(),' '.join(x[0] for x in W),[v for x in W for v in ((x[1],x[2]) if x[1] is not None else (0,0))],cuts])
    rows.append('  '+json.dumps({'id':id,'unit':int(id.split('.')[0]),'about':INFO[id],'lines':out},ensure_ascii=False,separators=(',',':')))
open('shadow.js','w').write('''/* ===== SHADOWING: diálogos con el segundo exacto de cada palabra =====
   Generado por src/shadow (no editar a mano). lines = [personaje, texto, [inicio, fin de cada palabra…], [palabra con la que empieza cada frase para repetir]]
   Si cambias un mp3, hay que volver a alinearlo: los tiempos son de ese archivo. */
const SHADOW = [
'''+',\n'.join(rows)+'\n];\n')
for id,L in D.items():
    pass
