"""Alinea cada palabra de los diálogos con el audio (gratis, pocketsphinx). Uso: python3 src/shadow/align_shadow.py CARPETA, con CARPETA/<id>.wav (16 kHz mono).\nSTART = segundo en que acaba la locución de Daniel. Escribe CARPETA/al.json."""
import json,re,sys,subprocess,wave
import numpy as np
from pocketsphinx import Decoder,get_model_path
W=sys.argv[1]
js='const s=require("fs").readFileSync("book.js","utf8");const B=new Function(s+";return BOOK")();console.log(JSON.stringify(B.units[0].tracks))'
T={t['id']:t for t in json.loads(subprocess.check_output(['node','-e',js]))}
START={'1.1':14.9,'1.2':12.5,'1.4':18.7}
EXTRA={'rania':'R AA N IY AH','aziz':'AH Z IY Z','ferreira':'F ER EH R AH','mei':'M EY','novak':'N OW V AE K','ahmed':'AA M EH D','hana':'HH AE N AH','fintech':'F IH N T EH K','taipei':'T AY P EY','paulo':'P AW L UW','são':'S AW','cairo':'K AY R OW','hr':'EY CH AA R','it~':'AY T IY','plant-based':'P L AE N T B EY S T','food-tech':'F UW D T EH K','start-up':'S T AA R T AH P','email\'s':'IY M EY L Z','lin':'L IH N','kim':'K IH M','martins':'M AA R T IH N Z','seoul':'S OW L','lucas':'L UW K AH S','lisbon':'L IH Z B AH N','prague':'P R AA G','madrid':'M AH D R IH D','sara':'S AA R AH','rotterdam':'R AA T ER D AE M','tom':'T AA M','leo':'L IY OW','network':'N EH T W ER K'}
out={}
for id,st in START.items():
    d=Decoder(lm=None,samprate=16000,beam=1e-80,wbeam=1e-60,pbeam=1e-80,loglevel='FATAL')
    for w,p in EXTRA.items():
        p=p.replace('AA R T IH N Z','AA R T IH N Z')
        d.add_word(w if d.lookup_word(w) is None else w+'(9)',p,True)
    w=wave.open(f'{W}/{id}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16)
    off=int(st*16000);pcm=a[off:].tobytes()
    lines=[];words=[]
    for ln in T[id]['script'].split('\n'):
        sp,tx=ln.split(': ',1);tx=re.sub(r'\[.*?\]\s*','',tx).replace(' … ',' ')
        toks=[x for x in tx.split(' ')];lines.append((sp,toks))
        for k,x in enumerate(toks):
            c=re.sub(r"^[^\wã]+|[^\wã]+$",'',x).replace('’',"'")
            if not c: continue
            c='it~' if c=='IT' else c.lower()
            words.append((len(lines)-1,k,c))
    miss=[c for _,_,c in words if d.lookup_word(c) is None];print(id,'miss',miss)
    d.set_align_text(' '.join(c for *_,c in words))
    d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    seg=[s for s in d.seg() if not re.match(r'^(<|\[|\()|^\+\+',s.word)]
    print(len(seg),len(words))
    res=[dict(sp=s,w=[[t,None,None] for t in k]) for s,k in lines]
    for (l,k,c),s in zip(words,seg):
        assert re.sub(r'\(\d+\)$','',s.word)==c,(s.word,c)
        res[l]['w'][k][1:]=[round(st+s.start_frame/100,2),round(st+(s.end_frame+1)/100,2)]
    out[id]=res
    for r in res:
        v=[x for x in r['w'] if x[1] is not None];print(r['sp'],v[0][1],v[-1][2],' '.join(f"{x[0]}@{x[1]}-{x[2]}" for x in v)[:230])
json.dump(out,open(W+'/al.json','w'),ensure_ascii=False)
