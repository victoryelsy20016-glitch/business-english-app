"""Redesign kit (prueba, Unidad 1) · Business English in Practice.
Sits on top of kit.py / ukit.py: same content and helpers, new look.
One ink colour (navy) for the whole book; each section adds ONE accent, used only in four places:
edge tab, section label, title rule and page-number bar. Box types keep one shape and colour everywhere."""
import os, re, html
import kit, ukit
from kit import ICONS, photo, table, ol, meta

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts/node_modules/@fontsource/source-serif-4/files')

# section -> (css class, edge-tab label, edge-tab position in mm)
SECS = {'open': ('s-rea', '', None), 'voc': ('s-voc', 'Vocabulary', 40), 'gra': ('s-gra', 'Grammar', 65), 'rea': ('s-rea', 'Reading', 90),
        'spk': ('s-spk', 'Speaking', 115), 'con': ('s-voc', 'Connected', 140), 'wri': ('s-wri', 'Writing', 165),
        'tsk': ('s-gra', 'Task', 190), 'nut': ('s-rea', 'Nutshell', 215)}

SI = {  # section icons (24 x 24, stroke)
 'voc': '<svg viewBox="0 0 24 24"><text x="12" y="16.6" text-anchor="middle" font-family="Inter" font-weight="800" font-size="12.5" stroke="none" fill="currentColor">Aa</text></svg>',
 'gra': '<svg viewBox="0 0 24 24"><rect x="3" y="4.5" width="7.5" height="6" rx="1.2"/><rect x="13.5" y="4.5" width="7.5" height="6" rx="1.2"/><rect x="3" y="13.5" width="18" height="6" rx="1.2"/></svg>',
 'rea': '<svg viewBox="0 0 24 24"><path d="M12 6.2C10 4.8 7 4.3 4 4.8v13c3-.5 6 0 8 1.4 2-1.4 5-1.9 8-1.4v-13c-3-.5-6 0-8 1.4zM12 6.2v13"/></svg>',
 'spk': '<svg viewBox="0 0 24 24"><path d="M4.5 4.5h9a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2H9l-3.5 2.8V12.5h-1a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2z"/><path d="M18.5 9.5h1a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-.6v2.6L15.4 17.5h-2.9"/></svg>',
 'con': '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2.6"/><path d="M10.2 9.2v5.6l4.8-2.8z" fill="currentColor" stroke-width="1.4"/></svg>',
 'wri': '<svg viewBox="0 0 24 24"><path d="M4 20l1.2-4.4L16.4 4.4l3.2 3.2L8.4 18.8 4 20zM14 6.8l3.2 3.2"/></svg>',
 'tsk': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.4"/><circle cx="12" cy="12" r=".9" fill="currentColor"/></svg>',
 'nut': '<svg viewBox="0 0 24 24"><path d="M10 6.5h10M10 12h10M10 17.5h10M3.6 6.4l1.3 1.3 2.3-2.5M3.6 11.9l1.3 1.3 2.3-2.5M3.6 17.4l1.3 1.3 2.3-2.5"/></svg>',
}
BI = {  # box icons
 'ul': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="13" rx="2.5"/><path d="M8 21l3-4M8 9h8M8 12.5h5"/></svg>',
 'str': '<svg viewBox="0 0 24 24" fill="none" stroke="#b5411f" stroke-width="2.2" stroke-linecap="round"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>',
 'cul': '<svg viewBox="0 0 24 24" fill="none" stroke="#14233b" stroke-width="2.2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/></svg>',
 'err': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><path d="M12 6.5v7M12 17.4v.2"/></svg>',
 'note': '<svg viewBox="0 0 24 24" fill="none" stroke="#b5411f" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 19l1-4L16.5 4.5l3 3L9 18l-4 1z"/></svg>',
 'next': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 6.5v11l9-5.5z" fill="#fff"/></svg>',
 'app': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M11 18h2"/></svg>',
 'chk': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.2 4.2L19 7"/></svg>',
}

def box(kind, title, body, icon=None, style=''):
    """Fixed box types – one shape and colour each, the same in every unit:
    ul useful language (navy cap) · gr check the rules (cream, amber border) · err common errors / do–avoid (grey-blue)
    note tip / self-check (yellow notepad, coral border) · str strategy (outlined, label on the border) · cul business culture (navy)
    next 'Next in Connected' · app 'In the app'."""
    if kind == 'tip':   # the old grey "tip" box was used for four different things
        t = title.lower()
        kind = 'err' if ('error' in t or 'avoid' in t) else 'next' if 'next in' in t else 'note'
    if kind == 'app': kind = 'inapp'
    ic = 'G' if kind == 'gr' else BI.get({'note': 'chk', 'inapp': 'app'}.get(kind, kind), '')
    inner = f'<div class="bh"><span class="ic">{ic}</span><span>{title}</span></div><div class="bb">{body}</div>'
    if kind in ('str', 'note'):   # v4: torn notebook sheet floating over the page (wrapper carries shadow + tilt)
        return f'<div class="fly f-{kind}" style="{style}"><div class="bx {kind} paper">{inner}</div></div>'
    return f'<div class="bx {kind}" style="{style}">{inner}</div>'

def sechead(sec, label, h1):
    return (f'<div class="sech"><span class="si">{SI[sec]}</span><span class="sl">{label}</span></div>'
            f'<h1>{h1}</h1><div class="h1r"></div>')

_KICK = re.compile(r'<div class="kick[^"]*">(.*?)</div>\s*<h1[^>]*>(.*?)</h1>', re.S)

STEP = 23.4   # 12 tabs end above the footer line (was 24.75: the last tab ran to the bottom edge)
# v14: hero header on the left-hand pages. page -> photo, header height (mm), photo width / left / top (mm),
# navy solid until g1 and clear at g2 (mm from the left edge), gap between header and content (negative = the first element overlaps the photo)
HERO = {10: dict(img='foto/mesa.jpg', h=42, y=-53, gap=22.5),
        12: dict(img='foto/conversacion.jpg', h=57, y=-18.5, gap=17.5),
        14: dict(img='../img/u1-connected.jpg', h=50.2, y=0, gap=24),
        16: dict(img='foto/llegada.jpg', h=61, y=-30.5, gap=17)}
HERO.update({20: dict(img='foto/u2-manos.jpg', h=37, y=-35, gap=22.5), 22: dict(img='foto/u2-caminos.jpg', h=42, y=-20, gap=17.5),
             26: dict(img='foto/u2-lunes.jpg', h=44, y=-6.2, gap=17)})   # Unit 2
HERO.update({30: dict(img='foto/u3-ventanas.jpg', h=37, y=-31, gap=17), 32: dict(img='foto/u3-avena.jpg', h=68, y=-4, gap=17.5),
             36: dict(img='foto/u3-acreditaciones.jpg', h=60, y=-17, gap=17)})   # Unit 3
_V = dict(img='foto/pano-u3-verdeo-alta.jpg', h=62, y=-47.8, w=420.6)   # Unit 3: Leo, Hana and Tom look down on the Verdeo production hall (pp. 34-35)
HERO[34] = dict(_V, x=-.3, gap=28); HERO[35] = dict(_V, x=-210.3, gap=28)
HERO.update({44: dict(img='foto/u4-mesa.jpg', h=37, y=-13.5, gap=17), 46: dict(img='foto/u4-corta.jpg', h=50, y=-29, gap=17.5),
             50: dict(img='foto/u4-votar.jpg', h=52, y=-16.5, gap=17)})   # Unit 4
_W = dict(img='foto/pano-u4-equipo-ancha.jpg', h=64, y=-48.5, w=420.6)   # Unit 4: Leo, the CEO and Rafael round a short table, Hana on the screen (pp. 48-49)
HERO[48] = dict(_W, x=-.3, gap=28); HERO[49] = dict(_W, x=-210.3, gap=28)
HERO.update({54: dict(img='foto/u5-calendario.jpg', h=42, y=-22, gap=17), 56: dict(img='foto/u5-singapur.jpg', h=54, y=-19, gap=17.5),
             60: dict(img='foto/u5-relojes.jpg', h=65, y=-5.5, gap=17)})   # Unit 5
_X = dict(img='foto/pano-u5-ventanal.jpg', h=62, y=-54.6, w=420.6)   # Unit 5: Leo looks for a better Wi-Fi signal, the suitcase waits on the bed (pp. 58-59)
HERO[58] = dict(_X, x=-.3, gap=28); HERO[59] = dict(_X, x=-210.3, gap=23.4)
HERO.update({64: dict(img='foto/u6-maleta.jpg', h=36, y=-34, gap=17), 66: dict(img='foto/u6-terraza.jpg', h=54, y=-25, gap=17.5),
             70: dict(img='foto/u6-plano.jpg', h=76, y=-7, gap=17)})   # Unit 6
_Y = dict(img='foto/pano-u6-lluvia.jpg', h=66, y=-62.5, w=420.6)   # Unit 6: Leo in the rain without his suitcase, the taxi stops for him (pp. 68-69)
HERO[68] = dict(_Y, x=-.3, gap=28); HERO[69] = dict(_Y, x=-210.3, gap=28)
HERO.update({78: dict(img='foto/u7-paquete.jpg', h=46, y=-35, gap=17), 80: dict(img='foto/u7-entrega.jpg', h=50, y=-14.5, gap=17.5),
             84: dict(img='foto/u7-cascos.jpg', h=76, y=-7, gap=17)})   # Unit 7
_Z = dict(img='foto/pano-u7-almacen-pliegue.jpg', h=72, y=-51, w=420.6)   # Unit 7: Leo opens the wrong box in Seoul at night (pp. 82-83)
HERO[82] = dict(_Z, x=-.3, gap=28); HERO[83] = dict(_Z, x=-210.3, gap=28)
HERO.update({88: dict(img='foto/pano-u8-banco-ancha.jpg', h=52, y=-41.2, w=420.6, x=-.3, gap=17), 89: dict(img='foto/pano-u8-banco-ancha.jpg', h=52, y=-41.2, w=420.6, x=-210.3, gap=17), 90: dict(img='foto/u8-taladro.jpg', h=54, y=-7.5, gap=17.5),
             94: dict(img='foto/u8-demo.jpg', h=74, y=-13, gap=17)})   # Unit 8
_A8 = dict(img='foto/pano-u8-cata-cerca.jpg', h=79, y=-69.2, w=420.6)   # Unit 8: Mr Park tastes the bar; Ji-woo and Leo wait (pp. 92-93)
HERO[92] = dict(_A8, x=-.3, gap=32); HERO[93] = dict(_A8, x=-210.3, gap=23)
HERO.update({98: dict(img='foto/u9-paraguas.jpg', h=48, y=-19, gap=17), 100: dict(img='foto/u9-te.jpg', h=56, y=-19.5, gap=17.5),
             104: dict(img='foto/u9-ascensor.jpg', h=66, y=-15, gap=17)})   # Unit 9
_A9 = dict(img='foto/pano-u9-oficina-ancha.jpg', h=76, y=-21.5, w=420.6)   # Unit 9: Ji-woo shows Leo the viral video (pp. 102-103)
HERO[102] = dict(_A9, x=-.3, gap=28); HERO[103] = dict(_A9, x=-210.3, gap=28)
HERO.update({112: dict(img='foto/u10-mercado.jpg', h=56, y=-8, gap=17), 114: dict(img='foto/u10-naranja.jpg', h=48, y=-22, gap=17.5),
             118: dict(img='foto/u10-cafe.jpg', h=80, y=-6, gap=17)})   # Unit 10
_A10 = dict(img='foto/pano-u10-cara-ancha.jpg', h=69, y=-71.5, w=420.6)   # Unit 10: Leo and Rafael face to face with Ms Han (pp. 116-117)
HERO[116] = dict(_A10, x=-.3, gap=28); HERO[117] = dict(_A10, x=-210.3, gap=28)
HERO.update({122: dict(img='foto/u11-escalera.jpg', h=64, y=-21, gap=17), 124: dict(img='foto/u11-aburridos.jpg', h=66, y=-13.5, gap=17.5),
             128: dict(img='foto/u11-resultados.jpg', h=64, y=-19, gap=17)})   # Unit 11
_A11 = dict(img='foto/pano-u11-pitch.jpg', h=74, y=-45, w=420.6)   # Unit 11: Leo pitches online from Seoul at night, Ji-woo beside him (pp. 126-127)
HERO[126] = dict(_A11, x=-.3, gap=28); HERO[127] = dict(_A11, x=-210.3, gap=23.4)
HERO.update({132: dict(img='foto/u12-cima.jpg', h=48, y=-32, w=290, x=-48, gap=17), 134: dict(img='foto/u12-escuchar.jpg', h=74, y=-7, gap=17.5),
             138: dict(img='foto/u12-entrevista.jpg', h=86, y=-1.5, gap=17)})   # Unit 12
_A12 = dict(img='foto/pano-u12-brindis-ancha.jpg', h=76, y=-18.5, w=420.6)   # Unit 12: the toast in Seoul, Leo in his lucky white shirt (pp. 136-137)
HERO[136] = dict(_A12, x=-.3, gap=28); HERO[137] = dict(_A12, x=-210.3, gap=23.4)
if os.environ.get('PANO'):   # prueba: one panoramic photo across the open spread 14-15 (the fold falls between Leo and Hana)
    _y = {'salon': -70.5, 'terraza': -58, 'terraza-azul': -58, 'copas': -74}.get(os.environ['PANO'])   # mm the 21:9 photo is moved up: which strip is seen
    _P = dict(img=f"foto/pano-{os.environ['PANO']}.jpg", h=57, y=_y, w=420.6) if _y else dict(img='../img/u1-connected.jpg', h=52, y=-20.5, w=468)
    _x = -.3 if _y else -5
    HERO[14] = dict(_P, x=_x, gap=23.4); HERO[15] = dict(_P, x=_x - 210, gap=23.4)
    _Q = dict(img='foto/pano-u2-saopaulo.jpg', h=55, y=-72, w=420.6)   # Unit 2: Leo (morning, São Paulo) and Hana (night, Seoul)
    HERO[24] = dict(_Q, x=-.3, gap=23.4); HERO[25] = dict(_Q, x=-210.3, gap=23.4)
if os.environ.get('READ') == 'mapa':   # prueba: p. 12, lights from the characters' cities meet in Lisbon (px on the 1493 px photo, label side)
    HERO[12] = dict(img='foto/mapa-conexiones.jpg', h=63, y=-20.4, x=-.3, w=210.6, gap=17.5, cities=[
        ('Lisbon', 294, 374, 'l'), ('Hamburg', 554, 228, 'b'), ('Casablanca', 295, 437, 'l'), ('Bangalore', 1400, 559, 'l')])
def citylabels(d):
    k = d.get('w', 210) / 1493; o = ''
    for n, x, y, side in d.get('cities', ()):
        X, Y = d.get('x', 0) + x * k, d['y'] + y * k
        pos = f'right:{210 - X + 2.2:.2f}mm;top:{Y - 2.1:.2f}mm' if side == 'l' else f'left:{X:.2f}mm;top:{Y + .55:.2f}mm;transform:translateX(-46%)'
        o += f'<span style="position:absolute;{pos};font:600 10.6px/4.2mm Inter,sans-serif;color:#fff;text-shadow:0 0 1mm rgba(6,14,28,.9),0 0 .4mm rgba(6,14,28,.9);white-space:nowrap">{n}</span>'
    return o
def sunmoon(num):
    """Unit 2 hidden detail: a tiny sun beside page number 24 (Leo's morning), a tiny moon beside 25 (Hana's night)."""
    if num not in (24, 25) or not os.environ.get('PANO'): return ''
    import math
    if num == 24:
        cx, cy = 28.6, 287.4
        p = f'<circle cx="{cx}" cy="{cy}" r="1"/>'
        for i in range(8):
            a = math.radians(i * 45)
            p += f'<path d="M{cx+1.6*math.cos(a):.2f} {cy+1.6*math.sin(a):.2f}L{cx+2.2*math.cos(a):.2f} {cy+2.2*math.sin(a):.2f}"/>'
        col = '#dcc48a'
    else:
        p = '<path d="M181.7 285.6A1.9 1.9 0 1 0 183.3 288.3A1.6 1.6 0 0 1 181.7 285.6Z"/>'
        col = '#a9bdd6'
    return f'<svg viewBox="0 0 210 297" style="position:absolute;left:0;top:0;width:210mm;height:297mm;z-index:0" fill="none" stroke="{col}" stroke-width=".22" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
CLOCKS = [(321, 'São Paulo', '10.10 a.m.'), (958, 'Rotterdam', '3.10 p.m.'), (1593.5, 'Seoul', '10.10 p.m.')]   # x on the original 1915 px photo
def clocks(num):
    """Unit 5, p. 60 (idea de Víctor): city names under the three wall clocks; relojes.py draws the hands."""
    if num != 60: return ''
    return ''.join(f'<div style="position:absolute;left:{x / 1915 * 210 - 25:.2f}mm;top:51.4mm;width:50mm;text-align:center;color:#2a2c30;font:600 12px/1.3 Inter">{c}<br><span style="font-weight:400;font-size:10.6px;color:#5a5a58">{t}</span></div>' for x, c, t in CLOCKS)
def mics(num):
    """Unit 2, pp. 24-25 (idea de Víctor): two small microphones on the panorama, Leo's muted (red), Hana's on. They replace the video-call screen."""
    if num not in (24, 25) or not os.environ.get('PANO'): return ''
    off = num == 24
    return (f'<div style="position:absolute;{"left" if off else "right"}:15mm;bottom:3.6mm;width:6.4mm;height:6.4mm;border-radius:50%;background:{"#d9443a" if off else "rgba(255,255,255,.26)"};display:flex;align-items:center;justify-content:center">'
            '<svg viewBox="0 0 24 24" style="width:3.9mm;height:3.9mm" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3' + ('M3 3l18 18' if off else '') + '"/></svg></div>')
def hero_head(num):
    """v16: clean photo across the top of the page (left, top and right edges); the title goes under it, on the white page. No panels."""
    if num not in HERO: return ''
    d = HERO[num]
    return f'<div class="hh" style="height:{d["h"]}mm"><img src="file://{os.path.normpath(os.path.join(HERE, d["img"]))}" style="left:{d.get("x", 0)}mm;top:{d["y"]}mm;width:{d.get("w", 210)}mm">{citylabels(d)}{mics(num)}{clocks(num)}</div>'
_INTRO = re.compile(r'\s*<div class="intro">.*?</div>', re.S)

def page(num, unit_no, unit_title, label, body, sec, opener=False):
    side = 'even' if num % 2 == 0 else 'odd'
    cls, tab, pos = SECS[sec]
    ftx = f'Business English in Practice · Unit {unit_no} · {html.escape(unit_title)}'
    if num in HERO:   # v14: label, title and intro sit on the photo header; the content starts at its lower edge
        m = _KICK.search(body); rest = body[m.end():]; mi = _INTRO.match(rest)
        intro = mi.group(0) if mi else ''; rest = rest[mi.end():] if mi else rest
        d = HERO[num]
        body = body[:m.start()] + f'<div class="hht" style="padding-top:{d["h"] - 21.6 + 4.4:.1f}mm;height:{d["h"] - 21.6 + d["gap"]:.1f}mm;box-sizing:border-box">{sechead(sec, m.group(1), m.group(2))}{intro}</div>' + rest
    else:
        body = _KICK.sub(lambda m: sechead(sec, m.group(1), m.group(2)), body, count=1)
    # v12: escalera. Color = section, height = unit (12 steps of 24.75 mm down the outer edge)
    et = f'<div class="stp" style="top:{(unit_no - 1) * STEP:.2f}mm;height:{STEP}mm"><b>{unit_no}</b><span>{tab or "Opener"}</span></div>'
    hd = '' if opener else f'<div class="hd"><div class="lb">{label}</div></div>'
    bd = body if opener else f'<div class="bd">{body}</div>'
    import wm
    bd = bd.replace('<div class="opband"></div>', f'<div class="opband">{wm.dark(num)}</div>', 1)
    return (f'<div class="page {side} {cls} p-{sec}{" hashero" if num in HERO else ""}" id="p{num}">{wm.html(num)}{sunmoon(num)}{hero_head(num)}{hd}{et}{bd}<div class="ft"><div class="pn">{num}</div><div class="tx">{ftx}</div></div></div>')

SECOF = {}   # page number -> section, filled by the unit file

class RUnit(ukit.Unit):
    def P(self, num, label, body, dark=False):
        return page(num, self.u, self.title, label, body, SECOF[num], opener=dark)

    def reading_text(self, tk, title, paras, letters=True):
        ps = ''.join(f'<p>{f"<span class=pl>{chr(65 + i)}</span>" if letters else ""}{p}</p>' for i, p in enumerate(paras))
        return f'<div class="text art"><div class="tk">{tk}</div><h3>{title}</h3>{ps}</div>'

    def nutshell(self, num, sections, gr_title, gr_rows, gr_note, app, cans):
        nut = box('ul', 'Useful language', '<div class="nutl">' + ''.join(f'<h4>{h}</h4><p>{p}</p>' for h, p in sections) + '</div>')
        gr = box('gr', gr_title, table([], gr_rows, 't keycol', ['30%', '70%']) + f'<p class="sm" style="margin-top:2mm">{gr_note}</p>')
        ap = box('app', 'In the app', f'<p>{app}</p>')
        rows = ''.join(f'<tr><td>{c}</td><td class="o"><span></span></td><td class="o"><span></span></td><td class="o"><span></span></td></tr>' for c in cans)
        body = f'''<div class="kick">In a nutshell</div><h1>Useful language and grammar</h1>
<div class="cols nutc"><div class="col">{nut}</div><div class="col">{gr}{ap}</div></div>
<div class="subk">How well can you do these things now?</div>
<table class="t cando" data-ex="u{self.u}can"><tr><th>I can …</th><th style="text-align:center">Not yet</th><th style="text-align:center">With help</th><th style="text-align:center;width:24mm">Confidently</th></tr>{rows}</table>
<div class="refl"><div>The most useful thing I learned:<div class="lines"><div></div><div></div></div></div><div>Where I will use it this month:<div class="lines"><div></div><div></div></div></div></div>'''
        return self.P(num, 'in a nutshell', body)


CSS = r"""
@font-face{font-family:"Source Serif 4";src:url(file://FD/source-serif-4-latin-400-normal.woff2) format("woff2");font-weight:400;font-style:normal}
@font-face{font-family:"Source Serif 4";src:url(file://FD/source-serif-4-latin-400-italic.woff2) format("woff2");font-weight:400;font-style:italic}
@font-face{font-family:"Source Serif 4";src:url(file://FD/source-serif-4-latin-600-normal.woff2) format("woff2");font-weight:600;font-style:normal}
@font-face{font-family:"Source Serif 4";src:url(file://FD/source-serif-4-latin-600-italic.woff2) format("woff2");font-weight:600;font-style:italic}
@font-face{font-family:"Source Serif 4";src:url(file://FD/source-serif-4-latin-700-normal.woff2) format("woff2");font-weight:700;font-style:normal}
@font-face{font-family:"Source Serif 4";src:url(file://FD/source-serif-4-latin-700-italic.woff2) format("woff2");font-weight:700;font-style:italic}
:root{--ink:#14233b;--tx:#1b2535;--mute:#687488;--line:#dbe1e9;--soft:#f3f5f8;--soft2:#e9eef4;
--teal:#0f8a83;--teal-d:#0a6b66;--amber:#e9a820;--amber-d:#8f6000;--blue:#2c6db5;--blue-d:#215690;--coral:#dc5a37;--coral-d:#b5411f;--green:#4c9547;--green-d:#38742f}
body{color:var(--tx)}
.page{--ac:var(--ink);--acd:var(--ink);--acf:#fff}
.page.s-voc{--ac:var(--teal);--acd:var(--teal-d)}
.page.s-gra{--ac:var(--amber);--acd:var(--amber-d);--acf:var(--ink)}
.page.s-rea{--ac:var(--blue);--acd:var(--blue-d)}
.page.s-spk{--ac:var(--coral);--acd:var(--coral-d)}
.page.s-wri{--ac:var(--green);--acd:var(--green-d)}

/* ---------- page frame ---------- */
.hd{height:15mm}
.hd .nb{width:14mm;height:15mm;background:var(--ink);font:800 19px/15.4mm Inter;letter-spacing:-.02em}
.hd .lb{top:6.3mm;font:500 10.4px Inter;color:var(--mute)}
.even .hd .lb{left:18.6mm}.odd .hd .lb{right:18.6mm}
.etab{position:absolute;width:6.2mm;height:30mm;background:var(--ac);color:var(--acf);display:flex;align-items:center;justify-content:center}
.even .etab{left:0;border-radius:0 1.3mm 1.3mm 0}.odd .etab{right:0;border-radius:1.3mm 0 0 1.3mm}
.etab span{writing-mode:vertical-rl;font:800 7.4px Inter;letter-spacing:.24em;text-transform:uppercase;white-space:nowrap}
.even .etab span{transform:rotate(180deg)}
.bd{top:21.6mm}
.ft{border-top:1px solid var(--line)}
.ft .pn{background:none;color:var(--ink);font:800 13px/6mm Inter;min-width:0;padding:0;top:2mm;border-radius:0}
.ft .pn::before{content:"";position:absolute;top:-2.55mm;width:8mm;height:1.1mm;background:var(--ac)}
.even .ft .pn::before{left:0}.odd .ft .pn::before{right:0}
.ft .tx{font-size:9.8px;color:#8a94a4;top:3mm}

/* ---------- section head ---------- */
.sech{display:flex;align-items:center;gap:2.6mm;margin-bottom:1.5mm}
.sech .si{flex:0 0 7.2mm;height:7.2mm;border-radius:1.7mm;background:var(--ac);color:var(--acf);display:flex;align-items:center;justify-content:center}
.sech .si svg{width:4.7mm;height:4.7mm;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.sech .sl{font:800 10px/1 Inter;letter-spacing:.24em;text-transform:uppercase;color:var(--acd)}
h1{font:600 31px/1.1 "Source Serif 4",serif;color:var(--ink);letter-spacing:-.014em;margin:0 0 2.6mm}
.h1r{height:1px;background:var(--line);position:relative;margin:0 0 4mm}
.h1r::before{content:"";position:absolute;left:0;top:-.55mm;width:18mm;height:1.2mm;background:var(--ac)}
.intro{font-size:12.4px;color:#536074;margin:-1.4mm 0 4.4mm}
.kick,.subk{font:800 10px Inter;letter-spacing:.24em;text-transform:uppercase;color:var(--ink)}
.subk{margin:5mm 0 2.6mm;display:flex;align-items:center;gap:3mm}
.subk::after{content:"";flex:1;height:1px;background:var(--line)}

/* ---------- activities ---------- */
.ex .n{border-radius:1.4mm;background:var(--ink);font:800 11.4px/6.1mm Inter;letter-spacing:-.02em}
.ex .n.sm{font-size:10.4px}
.ex .sub{color:var(--coral);font:800 13px Inter}
.q{color:var(--ink)}
.meta{color:var(--mute)}.meta svg{stroke:var(--mute)}
.ex .q .ach{background:#fff1cc;color:#8a5a00;font:800 9.4px/1.5 Inter}
.model{font:italic 400 14.4px/1.5 "Source Serif 4",serif;color:var(--blue-d)}
.model small,.exl{font-family:Inter;color:#7b8796}
.app{color:var(--mute)}
.lbox{border-color:#5d6b7e;font-family:Inter}
.lbox.x,.tf i.on{background:#fff4c9}
.tf{font-family:Inter!important}
.hint{font-size:11.2px!important;color:#536074;margin-top:2mm!important;padding-left:2.6mm;border-left:.6mm solid #c5ceda}

/* ---------- tables ---------- */
table.t{font-size:11.7px}
table.t th{background:var(--soft2);color:var(--ink);font:800 9.4px Inter;letter-spacing:.14em;border-top:1.4px solid var(--ink);border-bottom:1px solid #c5ceda}
table.t td{border-bottom:1px solid #e1e6ed}
table.t tr:nth-child(even) td{background:transparent}
table.t tr:last-child td{border-bottom:1px solid #c5ceda}
table.t td.k{color:var(--ink)}
table.t:not(.wr) td+td,table.t:not(.wr) th+th{border-left:1px solid #dbe1e9}
table.t:not(.wr) th+th{border-left-color:#c5ceda}
table.t.wr{border:1px solid #a9b6c6;border-top:1.4px solid var(--ink)}
table.t.wr th,table.t.wr td{border:1px solid #a9b6c6}
table.t.wr th{border-color:#a9b6c6;border-top:none}
table.t.wr td:first-child,table.t.wr tr:nth-child(even) td:first-child{background:#f3f5f8;color:var(--ink)}
table.t.wr tr.exr td,table.t.wr tr.exr:nth-child(even) td,table.t.wr td.exc{background:#fff5d2!important;font-weight:600}
table.t.cando th{padding:2.4mm 2mm}
.cando td.o span{border-color:#7d8a9b}

/* ---------- boxes: one shape per type ---------- */
.bx{position:relative;margin:0 0 4mm;font-size:12.3px;line-height:1.55;border-radius:1.8mm}
.bx .bh{display:flex;align-items:center;gap:2.2mm;font:800 9.6px/1.35 Inter;letter-spacing:.2em;text-transform:uppercase}
.bx .ic{flex:0 0 5.6mm;height:5.6mm;border-radius:1.3mm;display:flex;align-items:center;justify-content:center}
.bx .ic svg{width:3.9mm;height:3.9mm}
.bx .sm{font-size:11px;color:#5d6b7e}
.bx.ul{border:1px solid #cdd5e0;background:#f5f7fa;overflow:hidden}
.bx.ul .bh{background:var(--ink);color:#fff;padding:1.7mm 3.4mm}
.bx.ul .ic{flex-basis:4.6mm;height:4.6mm}
.bx.ul .bb{padding:3mm 3.6mm}
.bx.ul table.t th{background:transparent;border-top:none;padding-top:.6mm}
.bx.ul table.t tr:last-child td{border-bottom:none}
.bx.gr{background:#fff8e2;border:1.3px solid var(--amber);padding:3.4mm 3.6mm 3.2mm}
.bx.gr .bh{color:var(--amber-d);margin-bottom:2.4mm}
.bx.gr .ic{background:var(--amber);color:var(--ink);font:800 12.4px Inter;letter-spacing:0}
.bx.gr hr{border:none;border-top:1.1px dashed #e2b24a;margin:2.4mm 0}
.bx.gr table.t th{background:transparent}.bx.gr table.t td{border-color:#ecd9a8}.bx.gr table.t tr:last-child td{border-bottom-color:#ecd9a8}
.bx.gr table.t td+td{border-left-color:#ecd9a8!important}
.bx.err{background:#edf1f6;padding:3.4mm 3.6mm}
.bx.err .bh{color:var(--ink);margin-bottom:2.4mm}
.bx.err .ic{background:#fff;border:1.2px solid #b9c4d2}
.errs .x{color:#c23a2b}.errs .ok{color:#1d7d48}
.bx.str{background:#fff4b5;border:1.2px solid var(--coral);border-radius:1.2mm;padding:5.4mm 3.8mm 3mm}
.bx.str::before{content:"";position:absolute;left:3mm;right:3mm;top:1.5mm;height:2.1mm;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='8' viewBox='0 0 24 8'%3E%3Ccircle cx='12' cy='4' r='2.7' fill='%23fff' stroke='%23c9603f' stroke-width='1'/%3E%3C/svg%3E") center/6.3mm 2.1mm repeat-x}
.bx.str .bh{color:var(--coral-d);margin-bottom:1.8mm}
.bx.str .ic{flex-basis:4.6mm;height:4.6mm}
.bx.note{border:1.3px solid var(--ink);background:#fff;padding:4.6mm 3.8mm 3.4mm;margin-top:2.8mm}
.bx.note .bh{position:absolute;top:-2.9mm;left:2.6mm;background:#fff;padding:0 2mm;color:var(--ink)}
.bx.note .ic{background:var(--ink)}
.bx.cul{background:var(--ink);color:#eef2f6;padding:3.8mm 4mm}
.bx.cul .bh{color:#f3c253;margin-bottom:2.2mm}
.bx.cul .ic{background:var(--amber)}
.bx.next,.bx.inapp{background:#f3f5f8;padding:3.2mm 3.6mm;border-left:1.2mm solid var(--ink);border-radius:0 1.8mm 1.8mm 0}
.bx.next .bh,.bx.inapp .bh{color:var(--ink);margin-bottom:1.6mm}
.bx.next .ic,.bx.inapp .ic{background:var(--ink);flex-basis:5mm;height:5mm}
.nutl h4{font:700 12.6px Inter;color:var(--ink);margin:0 0 .6mm}
.nutl p{font-size:12px;margin:0 0 2.8mm;line-height:1.55}
.nutl p:last-child{margin-bottom:0}

/* ---------- reading text: an article on paper ---------- */
.text{background:#f5f7fa;border-left:1.2mm solid var(--ac)}
.text .tk{font:800 9.4px Inter;letter-spacing:.22em;color:var(--acd)}
.text.art{background:#fbf8f1;border:1px solid #e8e0cf;border-radius:1mm;padding:4.6mm 5.4mm 2.6mm;font:400 12.5px/1.5 "Source Serif 4",serif;box-shadow:0 .5mm 1.6mm rgba(20,35,59,.07)}
.text.art h3{font:600 20.5px/1.18 "Source Serif 4",serif;letter-spacing:-.01em;color:var(--ink);margin:1.4mm 0 2.8mm;padding-bottom:2.6mm;border-bottom:1px solid #e3dac6}
.text.art p{margin-bottom:2.2mm!important}
.text.art p:first-of-type::first-letter{float:left;font:600 40px/.84 "Source Serif 4",serif;color:var(--blue);padding:1.3mm .9mm 0 0}
.doc{border-color:#cdd5e0}.doc .dh{background:var(--soft2)}

/* ---------- photos, cards ---------- */
.ph.round{border-radius:1.6mm}
.card{border:1px solid #cdd5e0;border-top:1.5mm solid var(--ink);border-radius:1.6mm}
.chip{border-color:#cdd5e0}
.lines div{border-bottom:1px solid #b9c4d2}
.cb{border-color:#5d6b7e}

/* ---------- real-world task ---------- */
.scen{background:#f3f5f8;border-left:1.2mm solid var(--ink);border-radius:0 1.8mm 1.8mm 0}
.steps{gap:0}
.steps div,.steps div:nth-child(n){border-top:1.3px solid var(--ink);padding-top:3mm;position:relative;font:700 13.6px Inter;color:var(--ink)}
.steps div::before{content:"";position:absolute;left:0;top:-1.75mm;width:3.2mm;height:3.2mm;border-radius:50%;background:#fff;border:1.3px solid var(--ink);box-sizing:border-box}
.steps div:first-child::before{background:var(--ink)}
.steps small{font:400 10.6px Inter;color:var(--mute)}
.refl div{font:700 13px Inter;color:var(--ink)}

/* ---------- unit opener (white page, soft band, no dark panel) ---------- */
.opband{position:absolute;left:0;right:0;top:57mm;height:119mm;background:#eef2f6}
.opband::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:#d9e0e8}
.opband::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:#d9e0e8}
.opu{position:absolute;left:15mm;top:11.5mm;font:800 9.6px Inter;letter-spacing:.34em;color:var(--ink)}
.opn{position:absolute;left:13.4mm;top:13.4mm;font:700 128px/1 "Source Serif 4",serif;color:var(--amber);letter-spacing:-.03em}
.opv{position:absolute;left:41.5mm;top:17mm;height:30mm;border-left:1px solid #cdd5e0}
.opk2{position:absolute;left:47mm;top:17.4mm;font:800 9.6px Inter;letter-spacing:.24em;color:var(--teal-d);text-transform:uppercase}
.opt2{position:absolute;left:46.4mm;top:22.6mm;font:600 58px/1.05 "Source Serif 4",serif;color:var(--ink);letter-spacing:-.02em;white-space:nowrap}
.goals{position:absolute;left:15mm;right:15mm;top:17.4mm}
.goals .gk{font:800 9.6px Inter;letter-spacing:.24em;color:var(--ink);text-transform:uppercase;display:flex;align-items:center;gap:3mm;margin-bottom:3.4mm}
.goals .gk::after{content:"";flex:1;height:1px;background:var(--line)}
.goals ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:2.2mm 8mm;font:500 13px Inter;color:var(--tx)}
.goals li{display:flex;align-items:center;gap:2.6mm}
.goals li i{flex:0 0 2.6mm;height:2.6mm;border-radius:.7mm}
.frame{box-shadow:0 1.2mm 4.6mm rgba(20,35,59,.2)}
.tag{background:var(--amber);color:var(--ink);font:800 11px/6.2mm Inter;box-shadow:0 .8mm 1.6mm rgba(20,35,59,.18)}
.pnote{position:absolute;background:#fff;padding:2.6mm 3.4mm;font-size:11.8px;line-height:1.45;color:var(--tx);box-shadow:0 1.2mm 4.2mm rgba(20,35,59,.2);z-index:2;border-top:1.1mm solid var(--ink)}
.pnote b{font-family:Inter;color:var(--ink)}
.lower{top:184mm}
.model.bubble{display:inline-block;margin-top:3mm;background:#e8f0fa;border-radius:3mm;padding:1.5mm 4.4mm;position:relative}
.bubble::before{content:"";position:absolute;left:8mm;top:-1.9mm;width:4mm;height:2mm;background:#e8f0fa;clip-path:polygon(50% 0,100% 100%,0 100%)}

/* ---------- connected ---------- */
.epwrap{position:relative;margin-bottom:3.4mm}
.epb{position:absolute;left:3mm;top:3mm;display:flex;align-items:center;gap:1.8mm;background:var(--ink);color:#fff;border-radius:5mm;padding:1.1mm 3.6mm 1.1mm 1.2mm;font:800 9.4px Inter;letter-spacing:.18em;text-transform:uppercase}
.epb i{width:5mm;height:5mm;border-radius:50%;background:var(--amber);display:flex;align-items:center;justify-content:center}
.epb svg{width:2.6mm;height:2.6mm}
.cast{display:flex;margin-bottom:4.6mm;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.cast>div{flex:1;display:flex;align-items:center;gap:3.2mm;padding:2mm 0 2mm 3.4mm}
.cast>div+div{border-left:1px solid var(--line)}
.cast>div:first-child{padding-left:1.2mm}
.cast .av{width:13.6mm;height:13.6mm;border-radius:50%;overflow:hidden;flex:0 0 13.6mm;box-shadow:0 0 0 .5mm #fff,0 0 0 .9mm var(--ink)}
.cast .nm{font:700 13px Inter;color:var(--ink)}.cast .ct{font-size:11px;color:var(--mute)}
""".replace('FD', FD)

CSS += """
.hl1{background:#d6e6fb}.hl2{background:#c9ece8}.hl3{background:#fde5a2}.hl4{background:#dcefc6}.hl5{background:#f9cba6}.hl6{background:#e3e7ed}
"""

CSS += """
/* ---------- page-level fitting (same rules, tighter rhythm on the dense pages) ---------- */
.p-rea .col:last-child .ex{margin-bottom:3.1mm}
.p-rea .bx.cul{padding:3.2mm 3.8mm 3mm;font-size:12px;line-height:1.5;margin-bottom:0}
.p-rea .bx.cul .bh{margin-bottom:1.6mm}
.p-gra .bx{margin-bottom:3.2mm}.p-gra .bx.gr hr{margin:2mm 0}.p-gra .bx:last-child{margin-bottom:0}
.p-spk .bx.ul .bb{padding:2mm 3.6mm 1mm}.p-spk .bx.ul{margin-bottom:3.6mm}
.p-wri .ex{margin-bottom:3.2mm}
.p-wri .lines div{height:7.2mm}
.p-wri .bx.err{margin-bottom:0;padding:3mm 3.6mm}
.p-tsk .bx.note{margin-top:1.6mm;margin-bottom:0}
.p-nut table.cando td{padding:2.8mm 2mm}
.p-nut .subk{margin:7mm 0 3mm}
.p-nut .refl{margin-top:8mm}
.p-nut .lines div{height:9mm}
.p-nut .nutl p{margin-bottom:3.2mm}
"""

# ---------- v2: more colour. Every page takes the colour of its section (number squares, table heads, unit block,
# page number); every box type has its own tint. Still one accent per page, no purple, no pink, no dark pages.
CSS += """
.page{--ac:var(--blue);--acd:var(--blue-d);--acf:#fff;--acl:#e4eefa;--acm:#bcd4ef}
.page.s-voc{--ac:var(--teal);--acd:var(--teal-d);--acl:#e0f3f0;--acm:#b3dcd7}
.page.s-gra{--ac:var(--amber);--acd:var(--amber-d);--acf:var(--ink);--acl:#fff2d2;--acm:#f3d892}
.page.s-rea{--ac:var(--blue);--acd:var(--blue-d);--acl:#e4eefa;--acm:#bcd4ef}
.page.s-spk{--ac:var(--coral);--acd:var(--coral-d);--acl:#feeddf;--acm:#f6c9aa}
.page.s-wri{--ac:var(--green);--acd:var(--green-d);--acl:#e7f4e3;--acm:#bfdeb7}
.hd .nb{background:var(--ac);color:var(--acf)}
.ex .n{background:var(--ac);color:var(--acf)}
.h1r::before{height:1.5mm;top:-.7mm;width:20mm}
.ft .pn{background:var(--ac);color:var(--acf);min-width:9.2mm;padding:0 2mm;height:6mm;border-radius:1.2mm;font:800 12.5px/6mm Inter;top:1.8mm}
.ft .pn::before{display:none}
table.t th{background:var(--acm);color:var(--ink);border-top:1.6px solid var(--ac);border-bottom:none}
table.t:not(.wr) th+th{border-left-color:rgba(255,255,255,.7)}
table.t.vt td.k,table.t.keycol:not(.wr) td.k{background:var(--acl)}
table.t.wr{border-top:1.6px solid var(--ac)}
table.t.wr th{border-color:rgba(255,255,255,.7);border-top:none;border-left:none}
table.t.wr th+th{border-left:1px solid rgba(255,255,255,.7)}
table.t.wr td:first-child,table.t.wr tr:nth-child(even) td:first-child{background:var(--acl)}
table.t.wr.free td:first-child,table.t.wr.free tr:nth-child(even) td:first-child{background:#fff}
.cando td.o span{border-color:var(--ac);border-width:1.3px}
.subk{color:var(--acd)}.subk::after{background:var(--acm)}
.hint{border-left-color:var(--ac)}
.text{background:var(--acl)}
.text.art{background:#fbf8f1}
.card{border-top-color:var(--ac)}
.steps div,.steps div:nth-child(n){border-top:1.6px solid var(--ac)}
.steps div::before{border-color:var(--ac);border-width:1.6px;top:-1.9mm}
.steps div:first-child::before{background:var(--ac)}
.scen{background:#fff2d2;border-left-color:var(--amber)}
.cast .av{box-shadow:0 0 0 .5mm #fff,0 0 0 1mm var(--ac)}
.cast,.cast>div+div{border-color:var(--acm)}
.pnote{border-top-color:var(--ac)}
.opband{background:#e1ecf8}.opband::before,.opband::after{background:#c6d8ee}
.goals .gk::after{background:var(--acm)}
.nutl h4{color:var(--blue-d)}
/* boxes: each type its own tint */
.bx.ul{background:#e8f1fb;border-color:#bdd2ea}
.bx.ul table.t td{border-bottom-color:#c9dbef}.bx.ul table.t td+td,.bx.ul table.t th+th{border-left-color:#c9dbef!important}
.bx.ul table.t th{color:var(--blue-d)}
.bx.ul table.t td.k{background:transparent}
.bx.gr table.t td.k{background:transparent}
.bx.err{background:#e9f0f8}
.bx.err .ic{background:#c23a2b;border:none}
.bx.next{background:#e0f3f0;border-left-color:var(--teal)}
.bx.next .bh{color:var(--teal-d)}.bx.next .ic{background:var(--teal)}
.bx.inapp{background:#e4eefa;border-left-color:var(--blue)}
.bx.inapp .bh{color:var(--blue-d)}.bx.inapp .ic{background:var(--blue)}
.bx.note{border:1.3px solid var(--green);background:#edf7ea}
.bx.note .bh{background:var(--green);color:#fff;padding:.9mm 3mm .9mm 1.6mm;border-radius:1.2mm;top:-3.4mm;left:3mm}
.bx.note .ic{background:transparent;flex-basis:4.2mm;height:4.2mm}
.bx.note{padding-top:5.2mm}
"""

# ---------- v3: a deeper, more "senior" range (petrol instead of turquoise, richer gold, royal blue, terracotta, forest green)
# and a little more colour overall: solid table heads, stronger box tints.
CSS += """
:root{--teal:#0b6570;--teal-d:#084c55;--amber:#e0a019;--amber-d:#815500;--blue:#1e5cab;--blue-d:#164687;--coral:#cc4c28;--coral-d:#a53a1a;--green:#2f7b3b;--green-d:#245f2d}
.page{--acl:#dbe8f8;--acm:#a9c6ec}
.page.s-voc{--acl:#d8edef;--acm:#a3d1d6}
.page.s-gra{--acl:#ffedbd;--acm:#f1cf76}
.page.s-rea{--acl:#dbe8f8;--acm:#a9c6ec}
.page.s-spk{--acl:#fde3d2;--acm:#f1b99a}
.page.s-wri{--acl:#dcefd8;--acm:#a9d3a4}
table.t th{background:var(--ac);color:var(--acf);border-top:none}
table.t.wr{border-top:1px solid #a9b6c6}
.bx.ul table.t th,.bx.gr table.t th{background:transparent}
.bx.ul table.t th{color:var(--blue-d)}.bx.gr table.t th{color:var(--amber-d)}
.sech .si{flex-basis:7.6mm;height:7.6mm}
.h1r{background:var(--acm)}
.intro{color:#48566b}
.opband{background:#d6e4f6}.opband::before,.opband::after{background:#b4cdec}
.opk2{color:var(--teal)}
.model.bubble{background:var(--acl)}.bubble::before{background:var(--acl)}
.bx.ul{background:#e0ebf9;border-color:#a9c6ec}
.bx.ul table.t td{border-bottom-color:#b9d0ee}.bx.ul table.t td+td,.bx.ul table.t th+th{border-left-color:#b9d0ee!important}
.bx.gr{background:#fff3cf;border-color:var(--amber)}
.bx.err{background:#e2ebf6}
.bx.str{background:#ffee9c}
.bx.next{background:#d8edef}
.bx.inapp{background:#dbe8f8}
.bx.note{background:#e2f2de}
.scen{background:#ffedbd}
.text.art{background:#fbf6ea;border-color:#e6dabd}
.hl1{background:#cfe0fa}.hl2{background:#bfe6e6}.hl3{background:#fddf8e}.hl4{background:#d3ecb9}.hl5{background:#f8c198}.hl6{background:#dde2e9}
.lbox.x,.tf i.on{background:#ffec9c}
table.t.wr tr.exr td,table.t.wr tr.exr:nth-child(even) td,table.t.wr td.exc{background:#fff0b8!important}
.ex .q .ach{background:#ffe9b0}
.cb,.cbx{border-color:var(--acd)}
.nutl h4{color:var(--blue-d)}
"""

# ---------- v4 (19 dic. 2026): wine red instead of petrol green; depth. Boxes float over the page with soft shadows,
# strategy / tips / photo notes are sheets torn from a spiral notebook (ragged top edge, punched holes, ruled lines).
_TEAR = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='65' height='50' viewBox='0 0 65 50'%3E"
         "%3Cpath fill-rule='evenodd' d='M0 11 L6 7 L11 12 L17 8 L22 11 L28 6 L33 10 L39 7 L44 12 L50 8 L55 11 L60 7 L65 11 V50 H0 Z "
         "M32.5 20 a10 10 0 1 0 0.01 0 Z'/%3E%3C/svg%3E")
CSS += """
:root{--teal:#2b4c7e;--teal-d:#1f3a63}
.page.s-voc{--acl:#e6edf6;--acm:#b9cbe2}
/* small solid shapes get a little relief */
.hd .nb,.ex .n,.sech .si,.etab,.ft .pn{background:linear-gradient(180deg,color-mix(in srgb,var(--ac) 78%,#fff) 0%,var(--ac) 55%,color-mix(in srgb,var(--ac) 88%,#000) 100%)}
.ex .n,.sech .si,.ft .pn{box-shadow:0 .45mm .9mm rgba(20,35,59,.22),inset 0 1px 0 rgba(255,255,255,.28)}
.hd .nb{box-shadow:0 .8mm 2.2mm rgba(20,35,59,.22)}
.etab{box-shadow:0 .6mm 1.8mm rgba(20,35,59,.25)}
.tag{background:linear-gradient(180deg,#f3c14b,var(--amber));box-shadow:0 .8mm 1.8mm rgba(20,35,59,.28)}
table.t th{background:linear-gradient(180deg,color-mix(in srgb,var(--ac) 84%,#fff),var(--ac))}
.bx table.t th{background:transparent}
.bd>table.t,.col>table.t,.ex table.t.wr{box-shadow:0 1mm 3.2mm rgba(20,35,59,.10)}
/* boxes: a calm colour each, lifted off the page */
.bx.ul,.bx.gr,.bx.err,.bx.cul,.bx.next,.bx.inapp{box-shadow:0 .35mm .7mm rgba(20,35,59,.08),0 2.2mm 6mm rgba(20,35,59,.14),inset 0 1px 0 rgba(255,255,255,.6)}
.bx.ul{background:linear-gradient(180deg,#eaf1fb,#dbe7f7);border:none}
.bx.ul .bh{background:linear-gradient(180deg,#24406a,var(--ink))}
.bx.gr{background:linear-gradient(180deg,#fff8e1,#ffefc4);border:none;border-left:1.3mm solid var(--amber)}
.bx.gr .ic{box-shadow:0 .4mm .8mm rgba(20,35,59,.25)}
.bx.err{background:linear-gradient(180deg,#eef3f9,#dfe8f3)}
.bx.err .ic{box-shadow:0 .4mm .8mm rgba(120,20,10,.3)}
.bx.cul{background:linear-gradient(160deg,#22395c,var(--ink) 70%)}
.bx.next{background:linear-gradient(180deg,#faf4ee,#f1e6dc);border-left-color:var(--teal)}
.bx.inapp{background:linear-gradient(180deg,#e9f1fb,#d9e6f7)}
.text.art{box-shadow:0 .5mm 1mm rgba(20,35,59,.08),0 2.6mm 7mm rgba(20,35,59,.13)}
.card{box-shadow:0 1.6mm 4.6mm rgba(20,35,59,.12)}
/* torn notebook sheets: the wrapper floats (shadow + tilt), the paper is cut by the mask (ragged edge + holes) */
.fly{position:relative;margin:0 0 4mm;filter:drop-shadow(0 .5mm .6mm rgba(20,35,59,.18)) drop-shadow(0 3mm 4mm rgba(20,35,59,.16))}
.fly>.bx{margin:0!important}
.paper{-webkit-mask:url("TEAR") 0 0/6.5mm 5mm repeat-x,linear-gradient(#000,#000) 0 4.9mm/100% calc(100% - 4.9mm) no-repeat;
       mask:url("TEAR") 0 0/6.5mm 5mm repeat-x,linear-gradient(#000,#000) 0 4.9mm/100% calc(100% - 4.9mm) no-repeat}
.f-str{transform:rotate(-.9deg)}
.f-note{transform:rotate(.8deg)}
.bx.str,.bx.note{border:none;border-radius:0 0 1mm 1mm;padding:7.4mm 4mm 3.2mm 9.6mm;margin:0}
.bx.str::before,.bx.note::before{content:"";position:absolute;left:6.6mm;top:4.9mm;bottom:0;width:.35mm;background:rgba(204,76,40,.55);height:auto;right:auto}
.bx.str{background:linear-gradient(180deg,#fff6c4,#ffef9e)}
.bx.str .bb{line-height:19px;background:repeating-linear-gradient(180deg,transparent 0 18px,rgba(30,92,171,.20) 18px 19px)}
.bx.str .bh{color:var(--coral-d);margin-bottom:1.4mm}
.f-str::after{content:"";position:absolute;right:7mm;top:-1.6mm;width:17mm;height:5.6mm;background:rgba(236,226,196,.82);transform:rotate(4deg);
  box-shadow:0 .3mm .6mm rgba(20,35,59,.12);clip-path:polygon(2% 8%,6% 0,12% 10%,18% 2%,100% 0,98% 30%,100% 62%,97% 100%,10% 100%,4% 92%,0 60%,3% 30%)}
.bx.note{background:linear-gradient(180deg,#ffffff,#f6faf4)}
.bx.note .bb{background:repeating-linear-gradient(180deg,transparent 0 18px,rgba(47,123,59,.18) 18px 19px)}
.bx.note .bh{position:static;display:inline-flex;margin:0 0 1.6mm;background:var(--green);color:#fff;padding:.9mm 3mm .9mm 1.6mm;border-radius:1.2mm;box-shadow:0 .4mm .8mm rgba(20,35,59,.2)}
.f-note::after{content:"";position:absolute;left:50%;top:-.6mm;width:4.2mm;height:4.2mm;margin-left:-2.1mm;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,#ef8a7a,#c0392b 55%,#7d1a12);box-shadow:0 .7mm 1mm rgba(20,35,59,.35)}
/* photo notes on the opener: small torn sheets */
.pfly{position:absolute;z-index:2;filter:drop-shadow(0 .5mm .6mm rgba(20,35,59,.2)) drop-shadow(0 3.2mm 4.4mm rgba(20,35,59,.2))}
.pnote.paper{position:relative;left:auto!important;top:auto!important;width:auto!important;box-shadow:none;border-top:none;padding:6.6mm 3.6mm 3mm;
  background:linear-gradient(180deg,#fff,#f7f9fc)}
.pnote.paper b{color:var(--teal)}
""".replace('TEAR', _TEAR)
CSS += """
.p-tsk .fly{margin:.6mm 0 0}.p-tsk .f-note{transform:rotate(.3deg)}
.p-tsk .bx.note{padding:5.8mm 4mm 1.6mm 9.6mm}.p-tsk .bx.note .bh{margin-bottom:1mm}
"""

# ---------- v4b: same look without filter / mask (Chrome rasterises text under them in the PDF).
# Ragged edge = small vector strip above the sheet; holes = vector circles in the sheet's background.
def _strip(fill):
    f = fill.replace('#', '%23')
    return ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='65' height='24' viewBox='0 0 65 24' preserveAspectRatio='none'%3E"
            f"%3Cpath fill='{f}' d='M0 10 L6 4 L11 11 L17 5 L22 10 L28 2 L33 9 L39 4 L44 11 L50 5 L55 10 L60 3 L65 10 V24 H0 Z'/%3E%3C/svg%3E")
_HOLE = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='65' height='40' viewBox='0 0 65 40'%3E"
         "%3Ccircle cx='32.5' cy='20' r='10' fill='%23e4e9f0'/%3E%3Cpath d='M23.6 15.5 A10 10 0 0 1 41.4 15.5' fill='none' stroke='rgba(20,35,59,.38)' stroke-width='3'/%3E%3C/svg%3E")
CSS += """
.fly,.pfly{filter:none}
.paper{-webkit-mask:none;mask:none}
.fly{margin-top:2.4mm}
.fly .paper,.pfly .paper{position:relative;overflow:visible}
.fly .paper::after,.pfly .paper::after{content:"";position:absolute;left:0;right:0;top:-2.3mm;height:2.4mm;background:url("SW") 0 0/6.5mm 100% repeat-x}
.bx.str.paper::after{background-image:url("SY")}
.bx.str,.bx.note{padding-top:5.6mm;
  box-shadow:0 .3mm .5mm rgba(20,35,59,.16),0 2.6mm 5mm rgba(20,35,59,.17)}
.bx.str::before,.bx.note::before{top:0}
.bx.str{background:url("HO") 0 .5mm/6.5mm 4mm repeat-x,linear-gradient(180deg,#fff6c4,#ffef9e)}
.bx.note{background:url("HO") 0 .5mm/6.5mm 4mm repeat-x,linear-gradient(180deg,#ffffff,#f6faf4)}
.pnote.paper{padding-top:5.4mm;background:url("HO") 0 .5mm/6.5mm 4mm repeat-x,linear-gradient(180deg,#fff,#f7f9fc);
  box-shadow:0 .4mm .6mm rgba(20,35,59,.18),0 3mm 6mm rgba(20,35,59,.2)}
.f-str::after{top:-3.4mm}
.f-note::after{top:-2.2mm}
.p-spk .f-str{transform:rotate(-.3deg)}
.p-tsk .fly{margin-top:2.6mm}.p-tsk .bx.note{padding-top:5mm}
""".replace('SW', _strip('#ffffff')).replace('SY', _strip('#fff6c4')).replace('HO', _HOLE)
CSS += """
.p-tsk .fly{margin-top:2mm}.p-tsk .bx.note{padding:4.8mm 4mm 1mm 9.6mm}
"""

# ---------- v5 (19 dic. 2026, noche): "le falta diseño" → fine near-black outlines, hard offset shadows (printed 3D),
# ochre as second accent, stronger box tints. Torn sheets stay realistic (no outline).
CSS += """
:root{--k:#1b2130;--ocre:#c47f12;--ocre-d:#8c5a07;--ocre-l:#f7e3b8}
/* solid shapes: outline + small hard shadow, like pressed buttons */
.ex .n,.sech .si{border:1.1px solid var(--k);box-shadow:.7mm .7mm 0 var(--k)}
.ex .n{line-height:calc(6.1mm - 2.2px)}
.ft .pn{border:1.1px solid var(--k);box-shadow:.6mm .6mm 0 var(--k);line-height:calc(6mm - 2.2px)}
.etab{border:1.1px solid var(--k);box-shadow:none}.even .etab{border-left:none}.odd .etab{border-right:none}
.hd .nb{border-right:1.2px solid var(--k);border-bottom:1.2px solid var(--k);box-shadow:1.2mm 1.2mm 0 var(--ocre)}
.odd .hd .nb{border-right:none;border-left:1.2px solid var(--k);box-shadow:-1.2mm 1.2mm 0 var(--ocre)}
.tag{background:var(--ocre);color:#fff;border:1.1px solid var(--k);box-shadow:.7mm .7mm 0 var(--k)}
/* title: section bar + ochre stub + hairline */
.h1r{background:var(--k);height:.9px}
.h1r::after{content:"";position:absolute;left:21mm;top:-.7mm;width:7mm;height:1.5mm;background:var(--ocre)}
.sech .sl{color:var(--k)}
.sech .sl::first-letter{color:inherit}
/* tables: framed, lifted */
.bd>table.t,.col>table.t,.ex table.t.wr{border:1.2px solid var(--k);box-shadow:1.5mm 1.5mm 0 var(--acm)}
table.t th{border-bottom:1.2px solid var(--k)!important}
table.t.wr th,table.t.wr td{border-color:#7f8ba0}
table.t.wr tr.exr td,table.t.wr tr.exr:nth-child(even) td,table.t.wr td.exc{background:var(--ocre-l)!important}
.lbox.x,.tf i.on{background:var(--ocre-l);border-color:var(--k)}
.lbox{border-color:var(--k)}
/* boxes: outline, a firmer tint, hard shadow + soft shadow */
.bx.ul,.bx.gr,.bx.err,.bx.cul,.bx.next,.bx.inapp{border:1.2px solid var(--k);border-radius:1.6mm}
.bx.ul{background:linear-gradient(180deg,#e3edfb,#cfe0f6);box-shadow:1.6mm 1.6mm 0 #9fbce4,0 3mm 6mm rgba(20,35,59,.12)}
.bx.ul .bh{border-bottom:1.2px solid var(--k);background:linear-gradient(180deg,#2a4a7a,var(--ink))}
.bx.ul .bh .ic{background:var(--ocre);border:1px solid #0d1626}
.bx.gr{background:linear-gradient(180deg,#fff4d3,#ffe7a8);border-left:1.2px solid var(--k);box-shadow:1.6mm 1.6mm 0 var(--ocre),0 3mm 6mm rgba(20,35,59,.12)}
.bx.gr .ic{border:1px solid var(--k);box-shadow:.5mm .5mm 0 var(--k)}
.bx.gr hr{border-top-color:var(--ocre)}
.bx.err{background:linear-gradient(180deg,#e8eff8,#d4e1f0);box-shadow:1.6mm 1.6mm 0 #b5c4d8,0 3mm 6mm rgba(20,35,59,.12)}
.bx.err .ic{border:1px solid var(--k)}
.bx.cul{background:linear-gradient(160deg,#27426b,var(--ink) 70%);box-shadow:1.6mm 1.6mm 0 var(--ocre),0 3mm 6mm rgba(20,35,59,.16)}
.bx.cul .bh{color:#f4c45c}
.bx.next{background:linear-gradient(180deg,#f8efe6,#efdfd0);border-left:2mm solid var(--teal);box-shadow:1.6mm 1.6mm 0 #e0c2b0,0 3mm 6mm rgba(20,35,59,.12)}
.bx.next .ic{border:1px solid var(--k)}
.bx.inapp{background:linear-gradient(180deg,#e3edfb,#d0e0f6);border-left:2mm solid var(--blue);box-shadow:1.6mm 1.6mm 0 #a9c6ec}
/* reading article, cards, photos, scenario */
.text.art{border:1.2px solid var(--k);box-shadow:1.8mm 1.8mm 0 var(--acm),0 3mm 7mm rgba(20,35,59,.12)}
.text.art p:first-of-type::first-letter{color:var(--ocre)}
.card{border:1.2px solid var(--k);border-top:1.6mm solid var(--ac);box-shadow:1.3mm 1.3mm 0 var(--k)}
.ph.round,.frame,.epwrap .ph{outline:1.2px solid var(--k);outline-offset:0}
.frame{box-shadow:1.8mm 1.8mm 0 var(--ocre),0 2mm 6mm rgba(20,35,59,.2)}
.cast .av{box-shadow:0 0 0 .5mm #fff,0 0 0 1.1mm var(--k)}
.scen{border:1.2px solid var(--k);border-left:2mm solid var(--ocre);background:linear-gradient(180deg,#fff4d3,#ffe7a8);box-shadow:1.5mm 1.5mm 0 var(--ocre)}
.steps div,.steps div:nth-child(n){border-top-color:var(--k)}
.steps div::before{border-color:var(--k)}
.steps div:first-child::before{background:var(--ocre)}
.epb{border:1px solid #000;box-shadow:.6mm .6mm 0 #000}
.epb i{background:var(--ocre)}
.ex .q .ach{background:var(--ocre-l);color:var(--ocre-d);border:1px solid var(--ocre)}
.opn{color:var(--ocre);text-shadow:1.6mm 1.6mm 0 rgba(27,33,48,.12)}
.opband{border-top:1.2px solid var(--k);border-bottom:1.2px solid var(--k)}
.opband::before,.opband::after{display:none}
/* torn sheets: a touch more lift */
.bx.str,.bx.note{box-shadow:0 .3mm .5mm rgba(20,35,59,.2),0 3.4mm 6mm rgba(20,35,59,.22)}
.bx.str .bh .ic svg path,.bx.str .bh svg{stroke:var(--ocre-d)}
.bx.str .bh{color:var(--ocre-d)}
.bx.str::before,.bx.note::before{background:rgba(196,127,18,.6)}
"""

# ---------- v6: every box shape says what the box is for.
_GLOBE = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23f4c45c' stroke-opacity='.28' stroke-width='1'%3E"
          "%3Ccircle cx='12' cy='12' r='9'/%3E%3Cpath d='M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18M5 7.5h14M5 16.5h14'/%3E%3C/svg%3E")
_PHONE = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231e5cab' stroke-width='1.3' stroke-linecap='round'%3E"
          "%3Crect x='6.5' y='2.5' width='11' height='19' rx='2.5'/%3E%3Cpath d='M11 18h2M9 6h6M9 9h6M9 12h4'/%3E%3C/svg%3E")
CSS += """
/* Check the rules = a file card: the label is the folder tab */
.bx.gr{margin-top:6.6mm;border-top-left-radius:0;padding-top:3.2mm}
.bx.gr .bh{position:absolute;left:-1.2px;top:-6.5mm;height:6.5mm;box-sizing:border-box;margin:0;padding:0 3.6mm 0 1.6mm;
  background:#fff4d3;border:1.2px solid var(--k);border-bottom:none;border-radius:1.6mm 1.6mm 0 0}
.bx.gr .bh .ic{flex-basis:4.6mm;height:4.6mm;font-size:10.6px}
/* Useful language = what you say: a speech bubble */
.bx.ul{overflow:visible;margin-bottom:6mm}
.bx.ul .bh{border-radius:1.3mm 1.3mm 0 0}
.bx.ul::after{content:"";position:absolute;left:30mm;bottom:-2.35mm;width:4mm;height:4mm;background:#cfe0f6;
  border-right:1.2px solid var(--k);border-bottom:1.2px solid var(--k);transform:rotate(45deg)}
/* Common errors = a marked exercise sheet: squared paper, red margin, a teacher's stamp */
.bx.err{background:linear-gradient(rgba(30,92,171,.09) 1px,transparent 1px) 0 0/4mm 4mm,linear-gradient(90deg,rgba(30,92,171,.09) 1px,transparent 1px) 0 0/4mm 4mm,#fbfdff;
  box-shadow:1.6mm 1.6mm 0 #b5c4d8,0 3mm 6mm rgba(20,35,59,.12)}
.bx.err::after{content:"CHECK!";position:absolute;right:3mm;top:2.4mm;font:800 8.4px/1 Inter;letter-spacing:.18em;color:#c23a2b;
  border:1.4px solid #c23a2b;border-radius:1mm;padding:1mm 1.6mm .9mm 2mm;transform:rotate(8deg);opacity:.85}
/* Business culture = the world: a globe in the corner */
.bx.cul{background:url("GLB") right -5mm bottom -7mm/27mm 27mm no-repeat,linear-gradient(160deg,#27426b,var(--ink) 70%)}
.bx.cul .bb{position:relative}
/* Next in Connected = an episode player: progress bar */
.bx.next{padding-bottom:6.6mm}
.bx.next::after{content:"";position:absolute;left:3.6mm;right:3.6mm;bottom:2.6mm;height:1.1mm;border-radius:1mm;
  background:linear-gradient(90deg,var(--teal) 0 34%,rgba(123,30,52,.18) 34%)}
.bx.next::before{content:"";position:absolute;left:calc(3.6mm + (100% - 7.2mm) * .34 - 1.4mm);bottom:2.05mm;width:2.2mm;height:2.2mm;border-radius:50%;
  background:#fff;border:1.2px solid var(--k);z-index:1}
/* In the app = a phone */
.bx.inapp{background:url("PHN") right 3mm center/11mm 11mm no-repeat,linear-gradient(180deg,#e3edfb,#d0e0f6);padding-right:16mm}
/* Scenario = a mission ticket: punched notches */
.scen{position:relative;border-left:1.2px solid var(--k);padding-left:7mm}
.scen::before,.scen::after{content:"";position:absolute;top:50%;width:4.6mm;height:4.6mm;margin-top:-2.3mm;border-radius:50%;background:#fff;border:1.2px solid var(--k)}
.scen::before{left:-2.4mm;clip-path:inset(0 0 0 50%)}
.scen::after{right:-2.4mm;clip-path:inset(0 50% 0 0)}
/* role cards = conference badges: a lanyard slot */
.card{position:relative}
.card::before{content:"";position:absolute;left:50%;top:-1.3mm;width:8mm;height:1.1mm;margin-left:-4mm;border-radius:.6mm;background:#fff;border:1px solid var(--k)}
""".replace('GLB', _GLOBE).replace('PHN', _PHONE)
CSS += """
.scen{padding-left:7mm!important;padding-right:7mm!important}
.p-tsk .scen{margin-top:2.2mm!important}.p-tsk .bx.note{padding-bottom:.4mm}
"""

# ---------- v7 (19 dic. 2026, noche): navy replaces ochre everywhere; the unit opener is loaded with navy
# (full-bleed panel on the first page, navy band on the second), like the openers of the big publishers.
CSS += """
:root{--ocre:#14233b;--ocre-d:#14233b;--ocre-l:#dfe9f7;--navy2:#1d3a66}
.hd .nb{box-shadow:1.2mm 1.2mm 0 var(--ink)}.odd .hd .nb{box-shadow:-1.2mm 1.2mm 0 var(--ink)}
.h1r::after{background:var(--ink)}
.tag{background:var(--ink);color:#fff}
.bx.gr{box-shadow:1.6mm 1.6mm 0 var(--ink),0 3mm 6mm rgba(20,35,59,.12)}
.bx.gr hr{border-top-color:#d9a635}
.bx.cul{box-shadow:1.6mm 1.6mm 0 #7d9fd0,0 3mm 6mm rgba(20,35,59,.16)}
.bx.ul .bh .ic{background:#3f6db0}
.frame{box-shadow:1.8mm 1.8mm 0 var(--ink),0 2mm 6mm rgba(20,35,59,.2)}
.scen{border-left:2mm solid var(--ink);box-shadow:1.5mm 1.5mm 0 var(--ink)}
.steps div:first-child::before{background:var(--ink)}
.epb i{background:#3f6db0}
.ex .q .ach{background:#dfe9f7;color:var(--ink);border-color:#7d9fd0}
.text.art p:first-of-type::first-letter{color:var(--ink)}
.bx.str .bh{color:var(--ink)}
.bx.str::before,.bx.note::before{background:rgba(204,76,40,.55)}
/* ---- opener: navy ---- */
.p-open .opband{background:linear-gradient(160deg,#1f3d6b 0%,#14233b 62%,#0f1b2e 100%);border-color:#0b1422}
.p-open .opband::before{display:block;content:"";position:absolute;inset:0;height:auto;
  background:radial-gradient(circle,rgba(255,255,255,.075) .32mm,transparent .4mm) 0 0/4.2mm 4.2mm}
.p-open .opband::after{display:block;content:"";position:absolute;left:0;right:0;bottom:0;top:auto;height:1.6mm;background:linear-gradient(90deg,var(--teal) 0 33%,#e0a019 33% 66%,#1e5cab 66%)}
.even.p-open .opband{top:0;height:176mm;border-top:none}
.p-open .opu{color:#a9c6ec;z-index:1}
.p-open .opn{color:#fff;text-shadow:2mm 2mm 0 #3f6db0;z-index:1}
.p-open .opv{border-left-color:rgba(255,255,255,.28);z-index:1}
.p-open .opk2{color:#a9c6ec;z-index:1}
.p-open .opt2{color:#fff;z-index:1}
.p-open .frame{box-shadow:1.8mm 1.8mm 0 #5f86c2,0 3mm 8mm rgba(0,0,0,.35);outline-color:#0b1422}
.p-open .tag{background:#fff;color:var(--ink);box-shadow:.8mm .8mm 0 #5f86c2}
.p-open .pnote.paper{box-shadow:0 .4mm .6mm rgba(0,0,0,.3),0 3.4mm 7mm rgba(0,0,0,.35)}
.p-open .pfly .paper::after{filter:none}
"""

# ---------- v8 (19 dic. 2026): prueba "vino tinto por azul navy": Vocabulary y Connected pasan de vino tinto a navy.
CSS += """
:root{--teal:#1a2d4d;--teal-d:#14233b}
.page.s-voc{--acl:#e4eaf3;--acm:#b8c5d9}
.bx.next{background:linear-gradient(180deg,#eef2f8,#dde5f0);box-shadow:1.6mm 1.6mm 0 #b8c5d9,0 3mm 6mm rgba(20,35,59,.12)}
.bx.next::after{background:linear-gradient(90deg,var(--teal) 0 34%,rgba(26,45,77,.18) 34%)}
.p-open .opband::after{background:linear-gradient(90deg,#7d9fd0 0 33%,#e0a019 33% 66%,#1e5cab 66%)}
"""

# ---------- v9: watermarks (wm.py): line-art landmarks of the cities on each page, navy at ~8 %, cut by the page edge
CSS += """
.page{isolation:isolate}
.wm{position:absolute;left:0;top:0;width:210mm;height:297mm;z-index:-1;pointer-events:none}
.wm path{vector-effect:non-scaling-stroke}
"""

CSS += """
.p-open .opband{overflow:hidden}
.wmd{position:absolute;left:0;top:0;width:100%;height:100%;z-index:0;pointer-events:none}
.wmd path{vector-effect:non-scaling-stroke}
"""

# ---------- v10 (20 dic. 2026): "verde no": Writing (and the tips label) in wine red instead of forest green
CSS += """
:root{--green:#2b4c7e;--green-d:#1f3a63}
.page.s-wri{--acl:#e6edf6;--acm:#b9cbe2}
.bx.note{background:linear-gradient(180deg,#ffffff,#f4f7fb)}
.bx.note .bb{background:repeating-linear-gradient(180deg,transparent 0 18px,rgba(43,76,126,.18) 18px 19px)}
.bx.err .ok,.bx.err .r{color:#2f7b3b}
"""

# ---------- v11 (20 dic. 2026): calmer. One effect only: outline + hard shadow for BOXES; everything else flat.
# Sections pulled apart (Reading = lighter cerulean, Speaking = warmer orange). Wide notes straight, small ones tilted.
CSS += """
:root{--blue:#1f86c9;--blue-d:#176a9f;--coral:#dd6a2a;--coral-d:#b4511c}
.page.s-rea{--acl:#e3f1fb;--acm:#b3d7ef}
.page.s-spk{--acl:#fdeadb;--acm:#f4c39d}
/* flat solids: no gradients, no shadows */
.hd .nb,.ex .n,.sech .si,.etab,.ft .pn,.tag{background:var(--ac);box-shadow:none}
.ex .n,.sech .si,.ft .pn{border:none;line-height:6.1mm}
.ft .pn{line-height:6mm}
.hd .nb,.odd .hd .nb{border:none;box-shadow:none}
.etab{border:none}
.tag{background:var(--ink);border:none}
table.t th{background:var(--ac)}
/* tables: framed but not lifted */
.bd>table.t,.col>table.t,.ex table.t.wr{box-shadow:none}
/* boxes: flat tint + outline + hard shadow, no soft shadow / gradient */
.bx.ul{background:#d9e6f7;box-shadow:1.4mm 1.4mm 0 #9fbce4}
.bx.ul .bh{background:var(--ink)}
.bx.ul::after{background:#d9e6f7}
.bx.gr{background:#ffefc4;box-shadow:1.4mm 1.4mm 0 var(--ink)}
.bx.gr .bh{background:#ffefc4}
.bx.gr .ic{box-shadow:none}
.bx.err{box-shadow:1.4mm 1.4mm 0 #b5c4d8}
.bx.cul{background:url("GLB") right -5mm bottom -7mm/27mm 27mm no-repeat,var(--ink);box-shadow:1.4mm 1.4mm 0 #7d9fd0}
.bx.next{background:#e6ecf5;box-shadow:1.4mm 1.4mm 0 #b8c5d9}
.bx.inapp{background:url("PHN") right 3mm center/11mm 11mm no-repeat,#dbe8f8;box-shadow:1.4mm 1.4mm 0 #a9c6ec}
.scen{background:#ffefc4}
.card{box-shadow:1.2mm 1.2mm 0 var(--k)}
/* reading text and photos: outline only */
.text.art{box-shadow:none}
.frame{box-shadow:none}
.p-open .frame{box-shadow:1.6mm 1.6mm 0 #5f86c2}
/* torn sheets: lighter shadow; wide ones straight */
.bx.str,.bx.note{box-shadow:0 .3mm .5mm rgba(20,35,59,.16),0 2mm 4mm rgba(20,35,59,.14)}
.p-spk .f-str,.p-tsk .f-note{transform:none}
.f-str{transform:rotate(-.6deg)}
""".replace('GLB', _GLOBE).replace('PHN', _PHONE)
CSS += """
.bx.cul{background:url("GLB") right -9mm bottom -11mm/25mm 25mm no-repeat,var(--ink)}
""".replace('GLB', _GLOBE)

# ---------- v12 (22 dic. 2026, prueba): outer-edge staircase; one colour per section (no green, purple or pink)
def _sec(c, d, l, m, f='#fff'): return f'{{--ac:{c};--acd:{d};--acl:{l};--acm:{m};--acf:{f};--tab:{c}}}'
CSS += ('.page.p-open{--tab:#8fb0de}'
  + '.page.p-voc' + _sec('#2b4c7e', '#1f3a63', '#e6edf6', '#b9cbe2')
  + '.page.p-gra' + _sec('#1e5cab', '#174883', '#dfe9f7', '#adc6e8')
  + '.page.p-rea' + _sec('#e0a019', '#946506', '#fff1cf', '#f0d48c', '#14233b')
  + '.page.p-spk' + _sec('#dd6a2a', '#b4511c', '#fdeadb', '#f4c39d')
  + '.page.p-con' + _sec('#14233b', '#14233b', '#e4eaf3', '#b8c5d9')
  + '.page.p-wri' + _sec('#1f86c9', '#176a9f', '#e3f1fb', '#b3d7ef')
  + '.page.p-tsk' + _sec('#b5332e', '#8f2521', '#fbeae4', '#ecc3b6')
  + '.page.p-nut' + _sec('#5f6f86', '#46546a', '#e9edf2', '#c3ccd8')
  + """
.stp{position:absolute;width:8mm;background:var(--tab);color:var(--acf);z-index:3;overflow:hidden}
.p-open .stp{color:#14233b}
.even .stp{left:0;border-bottom-right-radius:1.6mm}.odd .stp{right:0;border-bottom-left-radius:1.6mm}
.stp b{position:absolute;left:0;right:0;top:1.7mm;text-align:center;font:800 15px/1 Inter}
.stp span{position:absolute;left:0;right:0;top:7mm;bottom:1.4mm;display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;font:800 7.4px/1 Inter;letter-spacing:.1em;text-transform:uppercase}
.even .stp span{transform:rotate(180deg)}
.even .hd .lb{left:15mm}.odd .hd .lb{right:15mm}
""")
CSS += ".p-nut .bx.gr .bh{font-size:8.6px;letter-spacing:.08em;white-space:nowrap}"

# ---------- v13 (22 dic. 2026, prueba): big photos of the city of the unit (Lisbon) in the opener; Priya and Daniel in Reading
CSS += """
.hero{position:absolute;left:0;top:0;width:210mm;height:145mm;overflow:hidden;background:#14233b;border-bottom:1.6mm solid #14233b}
.hero img{position:absolute;left:0;width:210mm;display:block}
.hero i{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,27,46,.93) 0,rgba(15,27,46,.8) 26mm,rgba(15,27,46,.42) 44mm,rgba(15,27,46,0) 62mm)}
.pcard{position:absolute;top:129mm;width:87mm;height:49mm;background:#fff;border:1.2px solid var(--k);border-radius:1.6mm;box-shadow:1.4mm 1.4mm 0 #7d9fd0;display:flex;z-index:2}
.pcard .pp{overflow:hidden;border-radius:1.4mm 0 0 1.4mm;border-right:1.2px solid var(--k)}
.pcard .ph,.pcard .ph img{width:100%;height:100%;border-radius:0;outline:none;object-fit:cover;display:block}
.pcard .pt2{flex:1;padding:3.4mm 3.2mm 2mm 3.6mm;font-size:12px;line-height:1.46}
.pcard .pt2 b{font-weight:800}.pcard .pt2 p{margin:1mm 0 0}
.pcard .tg{position:absolute;left:-2mm;top:-2.4mm;width:7mm;height:7mm;border-radius:1.6mm;background:var(--ink);color:#fff;font:800 13px/7mm Inter;text-align:center}
.p-open .goals .gk,.p-open .goals li{color:#fff}
.p-open .goals li i{outline:1px solid rgba(255,255,255,.85)}
.p-open .goals .gk::after{background:rgba(255,255,255,.35)}
.rphoto{position:absolute;left:118.3mm;top:0;width:76.7mm;height:81.4mm;overflow:hidden;border:1.2px solid var(--k);border-top:none;border-radius:0 0 1.6mm 1.6mm;z-index:2}
.rphoto img{position:absolute;height:81.4mm;left:-17mm;top:0;max-width:none}
.cphoto{position:absolute;right:0;top:0;width:59mm;height:41.7mm;overflow:hidden;border-left:1.2px solid var(--k);border-bottom:1.2px solid var(--k);border-radius:0 0 0 1.6mm;z-index:2}
.cphoto img{position:absolute;width:62mm;left:-2mm;top:-3mm}
#p13 .hd .lb{right:64mm}
"""

# ---------- v14 (22 dic. 2026, prueba): photos integrated like the opener. One photo per spread, as a full-bleed header on the
# left-hand page (10, 12, 14, 16): navy on the left under the label and the white title, the subject on the right, a line in the
# section colour closing it, and one element of the page overlapping its lower edge. No loose objects, no corner photos.
CSS += """
#p13 .hd .lb{right:15mm}
.hh{position:absolute;left:0;top:0;width:210mm;box-sizing:border-box;overflow:hidden;background:#14233b;border-bottom:1.4mm solid var(--ac)}
.hh img{position:absolute;display:block;max-width:none}
/* navy veil: solid under the title, clear over the subject; a little shade along the top edge */
.hh i{position:absolute;inset:0;background:linear-gradient(90deg,#14233b 0,#14233b var(--g1),rgba(20,35,59,.72) calc(var(--g1)*.62 + var(--g2)*.38),rgba(20,35,59,0) var(--g2)),
  linear-gradient(180deg,#14233b 0,#14233b var(--t1),rgba(20,35,59,0) var(--t2)),linear-gradient(180deg,rgba(15,27,46,.5) 0,rgba(15,27,46,0) 14mm)}
.hashero .hd .lb{color:rgba(255,255,255,.78);z-index:1}
.hht{position:relative}
.hht .sech .sl{color:#fff}
.hht .sech .si{box-shadow:0 0 0 1px rgba(255,255,255,.9)}
.hht h1{color:#fff}
.hht .h1r{display:none}
.hht .intro{color:rgba(255,255,255,.9);margin:0;max-width:98mm}
"""
CSS += """
/* p. 12: the article sheet overlaps the photo (paper on navy); the activities start under it */
.p-rea.hashero .text.art{position:relative;z-index:1}
.p-rea.hashero .cols>.col:last-child{padding-top:14mm}
/* p. 14: the three name badges become one card over the lower edge, like the cards of the opener */
.p-con.hashero .cast{position:relative;z-index:1;background:#fff;border:1.2px solid var(--k);border-radius:1.6mm;box-shadow:1.4mm 1.4mm 0 #7d9fd0;margin-bottom:6.4mm}
.p-con.hashero .cast>div{padding:3mm 0 3mm 4.4mm;gap:4mm}.p-con.hashero .cast>div:first-child{padding-left:4.4mm}
.p-con.hashero .cast .av{width:18mm;height:18mm;flex-basis:18mm}.p-con.hashero .cast .nm{font-size:15px}.p-con.hashero .cast .ct{font-size:12px;margin-top:.6mm}
.p-con.hashero .cast>div+div{border-left:1.2px solid var(--k)}
.p-con.hashero .epb{left:auto;right:0;top:.9mm;z-index:1;border-color:rgba(255,255,255,.85);box-shadow:none}
/* p. 14 has room: more air between activities, taller writing rows, the teaser closes the left column */
.p-con.hashero .cols{align-items:stretch}.p-con.hashero .col{display:flex;flex-direction:column}
.p-con.hashero .ex{margin-bottom:7mm}
.p-con.hashero .col:first-child .bx.next{margin-top:auto!important;margin-bottom:0}
.p-con.hashero .col:last-child .ex:last-child{margin-bottom:0}
.p-con.hashero table.t.wr td{height:12mm}
.p-con.hashero .chk{min-height:5.8mm}
.p-con.hashero .qo{font-size:0}.p-con.hashero .qo>span{display:block;font-size:12.9px}
.p-con.hashero .col:first-child .abc{row-gap:4.4mm!important}.p-con.hashero .qo{line-height:1.55}
/* p. 16: the Scenario ticket sits on the lower edge of the photo */
.p-tsk.hashero .scen{margin-top:0!important;z-index:1}
"""
CSS += ".p-nut .refl{margin-top:6mm}"   # v14: p. 17 back inside the 278 mm limit
CSS += ".p-rea.hashero .bx.cul{padding-bottom:7mm;background-size:19mm 19mm;background-position:right -7mm bottom -9mm,0 0}"   # v14: the globe no longer runs under the last line

# ---------- v16 (22 dic. 2026, prueba): photo on top, title under it on white. No navy, no fade, no panels beside the photo
CSS += """
.hashero .hd .lb{display:none}
.hh{background:none}
.hht h1{color:var(--ink);margin:0;line-height:1.12}
.hht .sech{position:absolute;right:0;bottom:auto;margin:1mm 0 0}
.hht .sech .sl{color:var(--acd)}.hht .sech .si{box-shadow:none}
.hht .intro{color:#48566b;max-width:none;margin:1.4mm 0 0}
.p-con.hashero .epb{display:none}
#p10 .bd>table.t td,#p10 .bd>table.t th{padding-top:.82mm;padding-bottom:.82mm}
.p-rea.hashero .text.art{line-height:1.44!important}.p-rea.hashero .text.art p{margin-bottom:2mm!important}
.p-rea.hashero .cols>.col:last-child{padding-top:0}
.p-rea.hashero .bx.cul{padding-bottom:4mm}
"""
CSS += """
.p-rea.hashero .cols>.col:first-child{flex-basis:56.6%!important}
.p-rea.hashero .text.art{font-size:12.25px!important;line-height:1.41!important;padding-top:3.8mm!important}
.p-rea.hashero .text.art h3{margin-bottom:2.2mm!important;padding-bottom:2mm!important}
#p16 .card{padding-top:1.6mm!important;padding-bottom:1.4mm!important}
#p16 .scen{padding-top:1.8mm!important;padding-bottom:1.8mm!important}#p16 .steps{margin:2.6mm 0 2.4mm!important}
#p16 .ex{margin-bottom:2.8mm}
"""
CSS += ".p-rea.hashero .text.art{line-height:1.455!important}.p-rea.hashero .bx.cul{background-size:13mm 13mm;background-position:right -5mm bottom -7mm,0 0}"
CSS += ".hashero .hh{border-bottom:none}"   # v17: no coloured line under the photos; wine red -> blue everywhere (22 dic. 2026)
CSS += ".bx.note::before{background:rgba(43,76,126,.45)}"
if os.environ.get('SIMPLE'): CSS += open(os.path.join(HERE, 'simple.css'), encoding='utf8').read()   # prueba B: tres familias de cuadro
if os.environ.get('PANO'): CSS += """
#p15 .cols>.col:first-child{flex-basis:56.5%!important}
#p15 .cols{gap:6mm}
#p15 .ex{margin-bottom:2.4mm}
#p15 table.t.wr td:first-child{white-space:nowrap}#p15 table.t.wr th:first-child{width:49%!important}
#p15 table.t.wr td{padding-top:1.7mm;padding-bottom:1.7mm}#p15 .bx.ul{margin-bottom:4mm}
#p15 .lines div:nth-child(n+8){display:none}
#p15 .ex .abc{grid-template-columns:1.2fr 1fr!important}#p15 .cols>.col:first-child>.ex{margin-bottom:4mm}
"""
if os.environ.get('PANO'): CSS += """
#p25 .cols>.col:first-child{flex-basis:56.5%!important}
#p25 .cols{gap:6mm}
#p25 .ex{margin-bottom:2.4mm}
#p25 table.t.wr td:first-child{white-space:nowrap}#p25 table.t.wr th:first-child{width:49%!important}
#p25 table.t.wr td{padding-top:1.7mm;padding-bottom:1.7mm}#p25 .bx.ul{margin-bottom:4mm}
#p25 .lines div:nth-child(n+7){display:none}
#p25 .ex .abc{grid-template-columns:1.2fr 1fr!important}#p25 .cols>.col:first-child>.ex{margin-bottom:4mm}
"""

if os.environ.get('PANO'): CSS += """
#p24 .cols>.col .abc{row-gap:1.5mm!important;margin-top:1.2mm!important}
#p24 .cols>.col .ex{margin-bottom:4.8mm}
#p24 .doc .db{padding:2mm 3.6mm!important;line-height:1.5!important}#p24 .doc .dh{padding-top:1.4mm;padding-bottom:1.4mm}
#p24 .cols>.col:first-child{flex:0 0 51.5%}
#p24 .cols>.col:last-child .bx.next{margin-top:2mm!important}
#p24 .doc,#p25 .doc{background:#fff;position:relative}
"""

# Colour-coded model texts (Writing, ex. 21): every part also carries a number, so the task works in black and white too (24 dic. 2026).
CSS += """.page{counter-reset:hlc}
.page span[class^="hl"]::before{counter-increment:hlc;content:counter(hlc);display:inline-block;min-width:3.3mm;height:3.3mm;margin-right:1.1mm;border-radius:50%;background:#14233b;color:#fff;font:700 8px/3.3mm Inter;text-align:center;vertical-align:.4mm;font-style:normal}
.ckey .sw{font:700 8.4px/4mm Inter;text-align:center;color:#14233b}"""

# ---- Typography for print (24 dic. 2026): typographic apostrophes and quotes; quotations always in double quotes.
import re as _re, html as _html
_BLOCK = _re.compile(r'</?(p|div|td|th|li|br|h[1-6]|tr|table|ol|ul|section|small)\b', _re.I)
def curly(h):
    out = []; skip = 0; prev = ' '; open1 = False
    for tok in _re.split(r'(<[^>]+>)', h):
        if not tok: continue
        if tok.startswith('<'):
            m = _re.match(r'<(/?)(style|script|svg)\b', tok, _re.I)
            if m: skip += -1 if m.group(1) else 1
            if _BLOCK.match(tok): prev = ' '; open1 = False
            out.append(tok); continue
        if skip > 0: out.append(tok); continue
        t = tok.replace('&#39;', "'").replace('&quot;', '"').replace('&#x27;', "'")
        t = _re.sub(r'(?<=[A-Za-z0-9])–(?=[A-Za-z0-9])', '\u2060–\u2060', t)   # a–h, 1–7, 14.00–16.00 never break at the dash
        res = []; i = 0; n = len(t)
        while i < n:
            ch = t[i]
            if ch == '&':
                j = t.find(';', i)
                if j != -1 and j - i <= 8:
                    ent = t[i:j + 1]; res.append(ent); prev = ' ' if ent == '&nbsp;' else 'x'; i = j + 1; continue
            nxt = t[i + 1] if i + 1 < n else ' '
            if nxt == '&' and t.startswith('&nbsp;', i + 1): nxt = ' '
            sp = prev.isspace() or prev in '([{–—-/'
            if ch == '"': ch = '“' if sp else '”'
            elif ch == "'":
                if sp and nxt.isalnum(): ch = '“'; open1 = True
                elif open1 and not nxt.isalnum(): ch = '”'; open1 = False
                else: ch = '’'
            res.append(ch); prev = ch; i += 1
        out.append(''.join(res))
    return ''.join(out)
CSS += ".page p,.page li,.page td,.page .q,.page .intro,.page .abc span,.page .bb,.page .db,.page h1,.page h2,.page h3{text-wrap:pretty}"
