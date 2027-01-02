"""Mide dónde está cada palabra de una página (en milésimas del ancho/alto). Uso: python3 src/glosas/medir.py unit1r 12 salida.json"""
import sys,os,json,importlib
os.environ.update(SIMPLE='1',PANO='terraza-azul',READ='mapa')
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','book');sys.path[:0]=[os.path.join(R,'rediseno'),R]
import kit,r1kit
from playwright.sync_api import sync_playwright
JS='''()=>{const P=document.querySelector('.page').getBoundingClientRect(),out=[];
const w=document.createTreeWalker(document.querySelector('.page'),NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const e=n.parentElement;if(e.closest('style,script,svg,.ft,.meta,.n,.wm,.tab,.edge'))continue;
 for(const m of n.data.matchAll(/[^\\s\\u00a0]+/g)){const r=document.createRange();r.setStart(n,m.index);r.setEnd(n,m.index+m[0].length);
  const q=[...r.getClientRects()].filter(x=>x.width>0&&x.height>0);if(!q.length)continue;const z=q[q.length-1],l=Math.min(...q.map(x=>x.left));
  const f=parseFloat(getComputedStyle(e).fontSize),c=z.top+z.height/2;
  out.push([m[0],Math.round((l-P.left)/P.width*1e4),Math.round((c-f*.62-P.top)/P.height*1e4),Math.round((z.right-l)/P.width*1e4),Math.round(f*1.24/P.height*1e4),e.className||e.tagName])}}return out}'''
mod=importlib.import_module(sys.argv[1]);num=int(sys.argv[2]);fn=next(f for n,f,_ in mod.PAGES if n==num)
body=r1kit.curly(fn().replace('Montserrat','Inter'));base=kit.CSS.replace('Montserrat','Inter')
t=f'/tmp/glosa{num}.html';open(t,'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{base}</style></head><body>{body}<style>{r1kit.CSS}</style></body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':794,'height':1123})
    pg.goto('file://'+t);pg.wait_for_load_state('networkidle');pg.evaluate('document.fonts.ready');pg.emulate_media(media='print');o=pg.evaluate(JS);b.close()
json.dump(o,open(sys.argv[3],'w'),ensure_ascii=False)
