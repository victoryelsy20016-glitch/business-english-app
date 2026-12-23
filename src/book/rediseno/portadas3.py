"""PROPUESTAS de portada (24 dic. 2026, sin decidir) con el sistema del interior: foto limpia, título en serif sobre blanco o navy, colores de sección.
Uso: python3 portadas3.py carpeta"""
import os, sys
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); 
FD = H + '/fonts/node_modules/@fontsource/source-serif-4/files'
P = lambda f: f'file://{H}/foto/{f}.jpg'
SEC = ['#2b4c7e', '#1e5cab', '#e0a019', '#dd6a2a', '#14233b', '#1f86c9', '#b5332e', '#5f6f86']
band = '<div class="band">' + ''.join(f'<i style="background:{c}"></i>' for c in SEC) + '</div>'
CSS = f'''@font-face{{font-family:SS;src:url(file://{FD}/source-serif-4-latin-600-normal.woff2);font-weight:600}}
*{{box-sizing:border-box;margin:0}}body{{font-family:Inter}}.c{{position:relative;width:210mm;height:297mm;overflow:hidden;background:#fff;color:#14233b}}.c>*{{position:absolute}}
.band{{display:flex}}.band i{{flex:1}}.t{{font:600 80px/.96 SS;letter-spacing:-.02em;white-space:nowrap}}.lv{{font:600 104px/.8 SS;letter-spacing:-.04em}}.in{{font:600 23px/1.1 SS}}.sb{{font:500 15px/1.3 Inter}}.au{{font:600 17px/1.2 Inter}}img{{object-fit:cover;display:block}}'''
def text(top, col='#14233b', ac='#1e5cab'):
    return (f'<div class="t" style="left:15mm;top:{top}mm;color:{col}">Business English<br>in Practice</div>'
            f'<div class="lv" style="left:14.4mm;top:{top + 53}mm;color:{ac}">B1+</div><div style="left:72mm;top:{top + 53.6}mm;color:{col}"><div class="in">Intermediate</div><div class="sb">Student’s Book</div></div>'
            f'<div class="au" style="right:15mm;top:{top + 66}mm;color:{col}">Victor Boada</div>')
A = f'<div class="c"><img src="{P("tranvia")}" style="left:0;top:0;width:210mm;height:196mm;object-position:38% 50%">{band.replace("class=band","")}{text(207)}</div>'.replace('<div class="band">', '<div class="band" style="left:0;top:196mm;width:210mm;height:3mm">')
G = [('tranvia', '45% 60%'), ('u5-rotterdam', '70% 50%'), ('u3-patio', '50% 90%'), ('u4-reunion', '50% 80%'), ('u6-gamcheon', '70% 80%'), ('u7-santos', '80% 60%'), ('u12-terraza', '45% 60%'), ('u11-saopaulo', '42% 60%'), ('u8-tienda', '35% 50%')]
grid = '<div style="left:0;top:0;width:210mm;height:196mm;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);gap:1.4mm">' + ''.join(f'<img src="{P(f)}" style="width:100%;height:100%;min-height:0;object-position:{p}">' for f, p in G) + '</div>'
B = f'<div class="c" style="background:#14233b"><div style="left:0;top:0;width:210mm;height:196mm;background:#14233b"></div>{grid}{text(207, "#fff", "#a9c4ea")}</div>'
if __name__ == '__main__':
  O = sys.argv[1]; os.makedirs(O, exist_ok=True)
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files']); g = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    for k, h in (('A', A), ('B', B)):
        f = f'{O}/{k}'; open(f + '.html', 'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{h}'); g.goto(f'file://{f}.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
        g.locator('.c').screenshot(path=f + '.jpg', type='jpeg', quality=90)
