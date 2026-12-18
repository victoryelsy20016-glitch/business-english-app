"""Page kit for Business English in Practice: the shared look of every Student's Book page.
Pages are A4 HTML, printed to PDF with headless Chrome and turned into 155-dpi JPGs (1281 x 1813)."""
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, 'img')          # put the AI photos here: <slot>.jpg (see photos.md)

CSS = r"""
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:210mm;height:297mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Inter,sans-serif;color:#16202e;font-size:12.3px;line-height:1.52;font-feature-settings:"cv11"}
.page{position:relative;width:210mm;height:297mm;overflow:hidden;background:#fff}
.mont{font-family:Montserrat,sans-serif}
/* header strip */
.hd{position:absolute;top:0;left:0;right:0;height:12.7mm}
.hd .nb{position:absolute;top:0;width:15mm;height:12.7mm;background:#13223a;color:#fff;font:800 22px/12.7mm Montserrat;text-align:center}
.hd .ln{position:absolute;top:9.4mm;height:1.05mm;background:linear-gradient(90deg,#1ea898 0%,#2a6fd6 55%,#e8a038 100%)}
.hd .lb{position:absolute;top:3.9mm;font:600 11.6px Montserrat;color:#5d6b7e}
.even .hd .nb{left:0}.even .hd .ln{left:15mm;right:0}.even .hd .lb{left:20mm}
.odd .hd .nb{right:0}.odd .hd .ln{left:0;right:15mm}.odd .hd .lb{right:20mm}
/* footer */
.ft{position:absolute;left:15mm;right:15mm;top:282.4mm;border-top:1px solid #e3e6ea;height:10mm}
.ft .pn{position:absolute;top:1.8mm;min-width:9.2mm;padding:0 2mm;height:6mm;border-radius:1.2mm;background:#13223a;color:#fff;font:800 12.5px/6mm Montserrat;text-align:center}
.ft .tx{position:absolute;top:2.9mm;font-size:10.4px;color:#7b8796}
.even .ft .pn{left:0}.even .ft .tx{right:0}.odd .ft .pn{right:0}.odd .ft .tx{left:0}
/* body */
.bd{position:absolute;left:15mm;right:15mm;top:21mm}
.kick{font:700 10.4px Montserrat;letter-spacing:.32em;color:#1ea898;text-transform:uppercase}
.kick.amber{color:#c0812a}
h1{font:800 31px/1.12 Montserrat;color:#16223c;letter-spacing:-.01em;margin:1.2mm 0 2.4mm}
.intro{font-size:12.6px;color:#4d5a6b;margin:-1mm 0 4.5mm;line-height:1.55}
.cols{display:flex;gap:7mm}.col{flex:1;min-width:0}.c55{flex:0 0 53.5%}.c45{flex:0 0 46.5%}
/* exercises */
.ex{position:relative;padding-left:8.3mm;margin:0 0 4mm}
.ex .n{position:absolute;left:0;top:-.4mm;width:6.1mm;height:6.1mm;border-radius:50%;background:#2a6fd6;color:#fff;font:800 12px/6.1mm Montserrat;text-align:center;letter-spacing:-.03em}
.ex .n.sm{font-size:10.5px}
.ex.au{margin-left:9mm}
.ex .hp{position:absolute;left:-9mm;top:-.9mm;width:7mm;text-align:center;color:#e8a038;font:800 8.4px Montserrat;line-height:1}
.ex .hp svg{width:6mm;height:6mm;display:block;margin:0 auto 0.4mm}
.ex .sub{position:absolute;left:8.3mm;top:0;font:800 13px Montserrat;color:#2a6fd6}
.ex.hassub>.q{padding-left:5.4mm}
.q{font-weight:600;font-size:12.9px;line-height:1.36;color:#16202e}
.meta{font-weight:400;font-size:10.4px;color:#7b8796;white-space:nowrap;margin-left:1.2mm}
.meta svg{width:3.3mm;height:3.3mm;vertical-align:-.6mm;margin-right:.6mm;stroke:#7b8796}
ol.li{margin:2mm 0 0 0;padding-left:5.6mm;font-size:12.9px;line-height:1.45}
ol.li li{margin:0 0 1.2mm;padding-left:.8mm}
ol.li.tight li{margin-bottom:.4mm}
.ex p{font-size:12.6px;margin-top:1.6mm}
.blank{display:inline-block;width:22mm;border-bottom:1px solid #6b7686;height:1em;vertical-align:-.15em}
.blank.s{width:12mm}.blank.l{width:32mm}
.model{font-style:italic;color:#2a6fd6;font-size:14px;margin-top:2mm;line-height:1.5}
.wbox{background:#f4f6f9;border-radius:2mm;padding:2mm 3mm;font-size:11.4px;color:#5d6b7e;margin:2mm 0 2.4mm;line-height:1.55}
.app{font-size:11px;color:#5d6b7e;margin-top:2mm}
.app svg{width:3.6mm;height:3.6mm;vertical-align:-1mm;margin-right:1.6mm;stroke:#5d6b7e}
/* tables */
table.t{width:100%;border-collapse:collapse;font-size:11.7px;line-height:1.42}
table.t th{background:#1ea898;color:#fff;font:700 10.2px Montserrat;letter-spacing:.12em;text-transform:uppercase;text-align:left;padding:2.1mm 2mm}
table.t td{padding:1.9mm 2mm;border-bottom:1px solid #e3e7ee;vertical-align:top}
table.t tr:nth-child(even) td{background:#f5f7fb}
table.t td.k{font-weight:700}
table.t.big td{font-size:12.6px}
table.t.mt{margin-top:2.4mm}
/* writing tables (wr): one style for every fill-in chart – teal header, tinted label column, white answer cells, full grid, equal rows */
table.t.wr{border:1px solid #aebbc9}
table.t.wr th,table.t.wr td{border:1px solid #aebbc9;vertical-align:middle}
table.t.wr th{border-color:rgba(255,255,255,.55)}
table.t.wr td{height:9.4mm;background:#fff}
table.t.wr tr:nth-child(even) td{background:#fff}
table.t.wr td:first-child,table.t.wr tr:nth-child(even) td:first-child{background:#e8eef6;font-weight:600}
table.t.wr tr.exr td,table.t.wr tr.exr:nth-child(even) td{background:#e4f3ef!important;color:#16202e;font-weight:600}
/* boxes */
.box{border-radius:2.4mm;padding:3.6mm 3.6mm 3.4mm;margin:0 0 4mm;font-size:12.4px;line-height:1.55}
.box .bh{font:800 11px Montserrat;letter-spacing:.2em;text-transform:uppercase;margin-bottom:2mm;display:flex;align-items:center;gap:2.2mm;line-height:1.35}
.box .ic{flex:0 0 6.2mm;height:6.2mm;border-radius:1.4mm;display:flex;align-items:center;justify-content:center}
.box .ic svg{width:4.2mm;height:4.2mm}
.box.cul{background:#13223a;color:#eef2f6}.box.cul .bh{color:#f0b65c}.box.cul .ic{background:#e8a038}
.box.str{background:#edf4fe}.box.str .bh{color:#2a6fd6}.box.str .ic{background:#2a6fd6}
.box.gr{background:#fffbf3;border:1.3px solid #e8bf8b}.box.gr .bh{color:#b9761f}.box.gr .ic{background:#e8a038;color:#13223a;font:800 13px Montserrat}
.box.ul{background:#f1faf8;border:1.3px solid #1ea898}.box.ul .bh{color:#13806f}.box.ul .ic{background:#1ea898}
.box.tip{background:#f4f6f9}.box.tip .bh{color:#16202e}.box.tip .ic{background:transparent}
.box.tip .ic svg{stroke:#cfd6df}
.box .sm{font-size:11px;color:#5d6b7e}
.box hr{border:none;border-top:1.2px dashed #e8a038;margin:2.4mm 0}
.box.ul table.t td{background:transparent}.box.ul table.t tr:nth-child(even) td{background:#f5f7fb}
.errs{display:grid;grid-template-columns:1fr 1fr;gap:1.4mm 4mm;font-size:11.4px;line-height:1.45}
.errs .x{color:#c0392b;text-decoration:line-through}.errs .ok{color:#1a7f4b}
/* role / small cards */
.cards{display:flex;gap:3mm;margin-top:2.4mm}
.card{flex:1;border:1.2px solid #dde3ea;border-radius:2mm;padding:2.6mm 3mm;font-size:11.8px;line-height:1.5}
.chip{display:inline-block;border:1.2px solid #dde3ea;border-radius:2mm;padding:1.6mm 3mm;margin:0 1.4mm 1.6mm 0;font-size:12.4px}
.lines div{border-bottom:1px solid #c9d2dc;height:7.6mm}
/* dark opener */
.dark{position:absolute;left:0;right:0;top:0;height:175.6mm;background:linear-gradient(180deg,#19304f 0%,#13213b 100%)}
.cbar{position:absolute;left:0;right:0;top:175.6mm;height:2.3mm;background:linear-gradient(90deg,#1ea898 0%,#2a6fd6 60%,#e8a038 100%)}
.optags{position:absolute;left:15mm;top:5.5mm;width:125mm;font:600 11.7px/1.62 Montserrat;color:#dfe6ef}
.optags b{color:#e8a038;font-weight:600;margin:0 1.2mm}
.opbig{position:absolute;right:11mm;top:3mm;font:800 172px/1 Montserrat;color:#e8a038;letter-spacing:-.04em}
.opk{position:absolute;left:15mm;top:19.5mm;font:700 11px Montserrat;letter-spacing:.32em;color:#56d1bf}
.opt{position:absolute;left:15mm;top:24.2mm;font:800 57px/1.02 Montserrat;color:#fff;letter-spacing:-.015em}
.frame{position:absolute;background:#fff;padding:1.6mm;box-shadow:0 2mm 6mm rgba(0,0,0,.28)}
.frame .ph{width:100%;height:100%}
.tag{position:absolute;width:6.2mm;height:6.2mm;border-radius:1.2mm;background:#e8a038;color:#13223a;font:800 11px/6.2mm Montserrat;text-align:center;box-shadow:0 1mm 2mm rgba(0,0,0,.2)}
.cap{position:absolute;left:1.6mm;right:1.6mm;bottom:1.6mm;background:rgba(19,34,58,.82);color:#fff;font-size:11.4px;padding:1.6mm 2.4mm}
.cap b{font-family:Montserrat;font-weight:700}
.wcard{position:absolute;background:#fff;border-radius:2.4mm;box-shadow:0 2mm 6mm rgba(0,0,0,.25);padding:3.2mm 3.6mm;font-size:12px;line-height:1.5}
.wcard .wk{font:800 10.4px Montserrat;letter-spacing:.24em;color:#1ea898;text-transform:uppercase;margin-bottom:1.4mm;line-height:1.45}
.sticky{position:absolute;background:#fff3a6;padding:4mm 4.6mm;font:500 15.5px/1.38 "Comic Relief",cursive;color:#1d2533;box-shadow:0 2mm 5mm rgba(0,0,0,.3)}
.lower{position:absolute;left:15mm;right:15mm;top:185mm}
/* photo slot */
.ph{position:relative;overflow:hidden;border-radius:0}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph.empty{background:linear-gradient(135deg,#2d4a70 0%,#1b3556 45%,#13806f 100%);display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-start;color:#d8e4f0;text-align:left;padding:4mm 5mm}
.ph.empty::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 20% 20%,rgba(255,255,255,.10),transparent 45%),radial-gradient(circle at 85% 80%,rgba(232,160,56,.18),transparent 40%)}
.ph.empty svg{width:7mm;height:7mm;stroke:#e8a038;margin-bottom:1.2mm;position:relative}
.ph.empty .pt{position:relative;font:700 9px Montserrat;letter-spacing:.24em;color:#e8a038;margin-bottom:1mm}
.ph.empty .pd{position:relative;font-size:10.6px;line-height:1.4;max-width:62mm}
.ph.round{border-radius:2.2mm}
/* connected */
.conn{display:inline-flex;align-items:center;gap:2.4mm;background:#13223a;color:#fff;border-radius:6mm;padding:1.4mm 4.4mm 1.4mm 1.4mm;font:700 12px Montserrat}
.conn .ci{width:7mm;height:7mm;border-radius:50%;background:#1ea898;display:flex;align-items:center;justify-content:center}
.conn .ci svg{width:4.2mm;height:4.2mm;stroke:#fff}
/* steps (real-world task) */
.steps{display:flex;gap:4.4mm;margin:4mm 0 4.6mm}
.steps div{flex:1;border-top:1.2mm solid #2a6fd6;padding-top:2mm;font:700 14.5px Montserrat}
.steps div:nth-child(2){border-color:#1ea898}.steps div:nth-child(3){border-color:#e8a038}.steps div:nth-child(4){border-color:#13223a}
.steps small{display:block;font:400 11px Inter;color:#7b8796;margin-top:.8mm}
.scen{background:#fff4e3;border-left:1.2mm solid #e8a038;border-radius:0 2mm 2mm 0;padding:3mm 4.4mm;font-size:12.6px;margin-top:3.6mm}
/* nutshell */
.nut{background:#f4f6f9;border-radius:2.4mm;padding:3.6mm 3.6mm 1mm}
.nut h4{font:700 14px Montserrat;color:#2a6fd6;margin:0 0 1mm}
.nut p{font-size:12px;margin:0 0 3mm;line-height:1.55}
.cando td.o{text-align:center;width:16mm}
.cando td.o span{display:inline-block;width:3.6mm;height:3.6mm;border-radius:50%;border:1.1px solid #8a95a3}
.refl{display:flex;gap:7mm;margin-top:4mm}.refl div{flex:1;font:700 14px Montserrat}
.refl .lines{margin-top:1mm}
.hl1{background:#dceefc}.hl2{background:#d9f3ec}.hl3{background:#fdeacc}.hl4{background:#ece4fb}.hl5{background:#fde0dc}.hl6{background:#e7eaef}
.doc{border:1.2px solid #d5dce5;border-radius:2mm;overflow:hidden}
.doc .dh{background:#eef1f5;padding:2mm 3.4mm;font-size:11.4px;color:#5d6b7e;line-height:1.5}
.doc .dh b{color:#16202e}
.doc .db{padding:3mm 3.4mm;font-size:12.4px;line-height:1.6}
.doc .db p{margin:0 0 2.2mm}
.text{background:#f4f6f9;border-left:1.2mm solid #1ea898;padding:4mm 4.6mm;font-size:12.6px;line-height:1.62}
.text .tk{font:700 10px Montserrat;letter-spacing:.26em;color:#1ea898;text-transform:uppercase}
.text h3{font:800 19px/1.35 Montserrat;margin:1.6mm 0 2.6mm;color:#16223c}
.text p{margin:0 0 2.6mm}
.text .pl{font:800 11px Montserrat;color:#2a6fd6;margin-right:1.4mm}
"""

ICONS = {
 'person': '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>',
 'pairs': '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><circle cx="8.5" cy="8.5" r="3.5"/><circle cx="16.5" cy="9.5" r="3"/><path d="M2 20c1-3.5 3.5-5.5 6.5-5.5S14 16.5 15 20M14.5 15.2c.6-.2 1.3-.3 2-.3 2.6 0 4.6 1.8 5.5 5"/></svg>',
 'groups': '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="7.5" r="3"/><circle cx="5" cy="10" r="2.5"/><circle cx="19" cy="10" r="2.5"/><path d="M6.5 20c.8-3.2 3-5 5.5-5s4.7 1.8 5.5 5M1 19c.5-2.2 2-3.5 4-3.5M23 19c-.5-2.2-2-3.5-4-3.5"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/></svg>',
 'headph': '<svg viewBox="0 0 24 24" fill="none" stroke="#e8a038" stroke-width="2.2" stroke-linecap="round"><path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="7" rx="1.6"/><rect x="17" y="14" width="4" height="7" rx="1.6"/></svg>',
 'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="#13223a" stroke-width="2.2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/></svg>',
 'bulb': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>',
 'chat': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="13" rx="2.5"/><path d="M8 21l3-4M8 9h8M8 12.5h5"/></svg>',
 'tipb': '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>',
 'mob': '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/></svg>',
 'link': '<svg viewBox="0 0 24 24" fill="none" stroke-width="2.4" stroke-linecap="round"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1"/><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/></svg>',
 'cam': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8.5A2.5 2.5 0 0 1 5.5 6h2l1.5-2h6l1.5 2h2A2.5 2.5 0 0 1 21 8.5v9a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 17.5z"/><circle cx="12" cy="13" r="3.8"/></svg>',
}
WHO = {'i': ('person', 'Individual'), 'p': ('pairs', 'Pairs'), 'g': ('groups', 'Groups'), 'ip': ('pairs', 'Individual → pairs'),
       'ig': ('groups', 'Individual → groups'), 'c': ('groups', 'Whole class'), 'gc': ('groups', 'Groups → class')}

def meta(who, mins):
    ic, lab = WHO[who]
    return f'<span class="meta">{ICONS[ic]}{lab} · {mins} min</span>'

PHOTOS = []   # (slot, description, prompt) – collected while building, written to photos.md

def photo(slot, desc, prompt, cls='', style='', pos='center'):
    PHOTOS.append((slot, desc, prompt))
    for ext in ('jpg', 'png', 'webp', 'jpeg'):
        p = os.path.join(IMG, f'{slot}.{ext}')
        if os.path.exists(p):
            return f'<div class="ph {cls}" style="{style}"><img src="file://{p}" style="object-position:{pos}"></div>'
    return (f'<div class="ph empty {cls}" style="{style}">{ICONS["cam"]}<div class="pt">PHOTO</div>'
            f'<div class="pd">{html.escape(desc)}</div></div>')

def ex(n, q, who=None, mins=None, body='', sub=None, audio=None, hs=None, cls='', style=''):
    """One numbered activity. hs = id of the interactive exercise (app hotspot); audio = track id."""
    m = meta(who, mins) if who else ''
    nc = 'n sm' if len(str(n)) > 1 else 'n'
    attrs = ''
    if hs: attrs += f' data-ex="{hs}"'
    if audio: attrs += f' data-audio="{audio}"'
    hp = f'<div class="hp">{ICONS["headph"]}{audio}</div>' if audio else ''
    sb = f'<span class="sub">{sub}</span>' if sub else ''
    c = 'ex' + (' au' if audio else '') + (' hassub' if sub else '') + (' ' + cls if cls else '')
    return f'<div class="{c}" style="{style}"{attrs}>{hp}<span class="{nc}">{n}</span>{sb}<div class="q">{q}{m}</div>{body}</div>'

def ol(items, cls='li'):
    return f'<ol class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'

def table(head, rows, cls='t', widths=None):
    cg = '<colgroup>' + ''.join(f'<col style="width:{w}">' for w in widths) + '</colgroup>' if widths else ''
    th = '<tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' if head else ''
    tr = ''.join('<tr>' + ''.join(f'<td{" class=k" if (j == 0 and "keycol" in cls) else ""}>{c}</td>' for j, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<table class="{cls}">{cg}{th}{tr}</table>'

def box(kind, title, body, icon=None, style=''):
    ic = {'cul': ICONS['globe'], 'str': ICONS['bulb'], 'gr': 'G', 'ul': ICONS['chat'], 'tip': ICONS['tipb'], 'app': ICONS['mob']}
    i = icon or ic.get(kind, '')
    k = 'tip' if kind == 'app' else kind
    extra = ' style="background:#13223a"' if kind == 'app' else ''
    return f'<div class="box {k}" style="{style}"><div class="bh"><span class="ic"{extra}>{i}</span><span>{title}</span></div>{body}</div>'

B = lambda w='': f'<span class="blank {w}"></span>'

def page(num, unit_no, unit_title, label, body, dark=False):
    side = 'even' if num % 2 == 0 else 'odd'
    ftx = f'Business English in Practice · Unit {unit_no} · {html.escape(unit_title)}'
    hd = '' if dark else f'<div class="hd"><div class="nb">{unit_no}</div><div class="ln"></div><div class="lb">{label}</div></div>'
    bd = body if dark else f'<div class="bd">{body}</div>'
    return f'<div class="page {side}">{hd}{bd}<div class="ft"><div class="pn">{num}</div><div class="tx">{ftx}</div></div></div>'

def doc(pages_html):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{pages_html}</body></html>'


# ---- no orphan gaps (used by the units in pg()) ----
import re as _re
_NW = '<span style="white-space:nowrap">'
_GAPS = [r'<span class="blank" style="width:[\d.]+mm"></span>(?:&nbsp;\(\d\))?',
         _NW + r'<span class="blank" style="width:[\d.]+mm"></span>&nbsp;\(\d\)</span>',
         _NW + r'<span class="exl">EX</span>&nbsp;<span class="blank f" style="width:[\d.]+mm">[^<]*</span></span>']
def nogap(h):
    """A gap never starts a line on its own: the word before it stays with it."""
    for g in _GAPS[::-1]:
        h = _re.sub(r'([^\s<>;]+)&nbsp;(' + g + ')', lambda m: _NW + m.group(1) + '&nbsp;' + m.group(2) + '</span>', h)
    return h
