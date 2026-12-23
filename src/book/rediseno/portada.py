"""PROPUESTA de portada nueva (sin publicar): frente, lomo y contraportada. Uso: python3 portada.py [carpeta]
El color y el nivel cambian en cada libro (NIVELES); la foto y la composición son siempre las mismas."""
import os, sys
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/portada'; os.makedirs(OUT, exist_ok=True)
FD = H + '/fonts/node_modules/@fontsource/source-serif-4/files'
LOMO = 10.0   # mm · 168 páginas x 0,0596 mm (papel blanco a color de KDP); recalcular con el papel y las páginas finales
NIVELES = {'B1+': ('Intermediate', '#14233b', '#a9c4ea'), 'B2': ('Upper-Intermediate', '#a8441f', '#ffd9bf'), 'C1': ('Advanced', '#1a6ea8', '#cfe6f7')}
UN = ['Professional Introductions & Networking', 'Workplace Communication', 'Company & Roles', 'Meetings', 'Phone & Video Calls', 'Business Travel & Events',
      'Customer Service', 'Products & Services', 'Marketing & Sales', 'Negotiating', 'Presentations', 'Leadership & Career Development']
CSS = f"""@font-face{{font-family:SS;src:url(file://{FD}/source-serif-4-latin-600-normal.woff2);font-weight:600}}@font-face{{font-family:SS;src:url(file://{FD}/source-serif-4-latin-400-normal.woff2);font-weight:400}}
*{{box-sizing:border-box;margin:0}}body{{font-family:Inter,sans-serif;color:#fff}}.w{{position:relative;height:303mm;width:{426 + LOMO}mm;background:var(--c);overflow:hidden}}
.w>div{{position:absolute;top:0;height:303mm;overflow:hidden}}.b{{left:0;width:213mm}}.s{{left:213mm;width:{LOMO}mm}}.f{{left:{213 + LOMO}mm;width:213mm}}.f *,.b *{{position:absolute}}
.ph{{left:0;top:0;width:213mm;height:236mm;object-fit:cover;object-position:50% 0}}
.sh{{left:0;top:0;width:213mm;height:92mm;background:linear-gradient(rgba(10,18,32,.55),rgba(10,18,32,.32) 55%,rgba(10,18,32,0))}}
.t{{left:16mm;top:17mm;font:600 78px/.98 SS;letter-spacing:-.018em;white-space:nowrap}}
.lv{{left:15mm;top:241mm;font:600 160px/1 SS;letter-spacing:-.04em;color:#fff}}
.r{{right:19mm;text-align:right;white-space:nowrap}}.r1{{top:248.6mm;font:600 26px/1.1 SS;color:var(--a)}}.r2{{top:258.4mm;font:500 15px/1.2 Inter}}.r3{{top:276.6mm;font:600 16.5px/1.2 Inter}}
.b h2{{left:19mm;top:24mm;width:150mm;font:600 41px/1.08 SS;letter-spacing:-.012em}}.b .p{{left:19mm;top:58mm;width:146mm;font:400 15.4px/1.56 Inter;color:#e9eef6}}
.sp{{width:126mm;box-shadow:0 2mm 7mm rgba(0,0,0,.42)}}.b .u{{left:19mm;top:211mm;width:112mm}}.u b{{position:static!important;color:var(--a);display:inline-block;width:7mm;font-weight:700}}.u span{{position:static!important;display:block;font:400 12.6px/1.62 Inter;white-space:nowrap}}
.bc{{right:19mm;bottom:19mm;width:50.8mm;height:30.5mm;background:#fff;color:#5d6b7e;font:500 11px/30.5mm Inter;text-align:center}}.lb{{right:19mm;top:213mm;width:50.8mm;font:400 13px/1.5 Inter}}.lb strong{{position:static!important;display:block;font:600 21px/1.2 SS;color:var(--a);margin-bottom:1mm}}
.s div{{position:absolute;white-space:nowrap;transform-origin:0 0;transform:rotate(90deg);line-height:{LOMO}mm;left:{LOMO}mm}}.s1{{top:19mm;font-family:SS;font-weight:600;font-size:20px}}.s2{{top:141mm;font-weight:500;font-size:12.5px}}.s3{{position:absolute;left:0;width:100%;text-align:center;bottom:19mm;font:600 15px/1 SS}}"""
def html(k, foto=os.environ.get("FOTO", "portada")):   # FOTO=portada-busan o portada-lisboa: idea de la escena de la historia
    n, c, a = NIVELES[k]
    sh = "" if foto == "portada" else "<style>.sh{height:120mm;background:linear-gradient(rgba(12,24,46,.86),rgba(12,24,46,.62) 45%,rgba(12,24,46,0))}</style>"
    lu = ''.join(f'<span><b>{i + 1}</b>{u.replace("&", "&amp;")}</span>' for i, u in enumerate(UN))
    return f"""<!doctype html><meta charset=utf-8><style>{CSS}</style><div class="w" style="--c:{c};--a:{a}"><div class="b">
<h2>English for the working day you actually have</h2><div class="p">Meetings that run over. A supplier who sends the wrong boxes. A call that freezes just as you start to speak. <i style="position:static">Business English in Practice</i> takes you through real situations at work, with one story that connects São Paulo, Rotterdam and Seoul.</div>
<img class="sp" style="left:19mm;top:101mm" src="file://{OUT}/s1.jpg"><img class="sp" style="left:68mm;top:117mm" src="file://{OUT}/s2.jpg">
<div class="u">{lu}</div><div class="lb"><strong>{k} {n}</strong>12 units, 4 reviews and interactive practice in the app</div><div class="bc">ISBN</div></div>
<div class="s"><div class="s1">Business English in Practice</div><div class="s2">Victor Boada</div><span class="s3" style="color:{a}">{k}</span></div>
<div class="f"><img class="ph" src="file://{H}/foto/{foto}.jpg">{sh}<div class="sh"></div><div class="t">Business English<br>in Practice</div><div class="lv">{k}</div>
<div class="r r1">{n}</div><div class="r r2">Student’s Book</div><div class="r r3">Victor Boada</div></div></div>"""
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--allow-file-access-from-files']); pg = b.new_page(viewport={'width': 1660, 'height': 1160}, device_scale_factor=2)
        for k in NIVELES:
            f = f"{OUT}/{k.replace('+', 'plus')}"; open(f + '.html', 'w').write(html(k)); pg.goto('file://' + f + '.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            pg.locator('.w').screenshot(path=f + '.png')
        b.close()
