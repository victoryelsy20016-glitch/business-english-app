"""REDISEÑO (prueba, sin publicar) · Review 3 (pp. 106-109) con el aspecto de r1kit.py, sin fotos.
El contenido sale de ../reviews.py (R3) tal cual; el aspecto, de review1r.py; los ejercicios resueltos (EX), de unit9r.py.
Aqui solo se quita la foto de la p. 109 y se anaden lineas para escribir donde sobraba sitio."""
import re
import review1r, reviews, r1kit
import unit9r as u9
reviews.H.update(ex=u9.ex, abc=u9.abc, nums=u9.nums, gx=u9.gx, EXL=u9.EXL, model=u9.model)
r1kit.CSS += """
#p106 .q .meta{margin-left:1mm}
#p107 .doc{margin-top:2.4mm!important}#p107 .doc .db{padding-top:2.6mm;padding-bottom:2.6mm;line-height:1.52}
#p107 .ex,#p109 .ex{margin-bottom:6.4mm!important}#p107 table.t.wr td{height:12.4mm}
#p107 .col:last-child .abc{gap:2.6mm 5mm!important}
.p-rev .abc>div>span:has(.wl){flex:1}.p-rev .wl{display:block;border-bottom:1px solid #aeb8c6;height:7.4mm;margin-bottom:1.2mm}
#p108 .lines>div{height:7.6mm!important}#p108 .text .tk{margin-bottom:1.8mm;line-height:1.5}
"""
def wl(h, qs):   # a writing line under each open question (not under the worked example)
    for q in qs:
        assert q in h, q
        h = h.replace(q, q + '<span class="wl"></span>', 1)
    return h
def skills(): return wl(reviews.skills_page(R), R['read_items'][1:])
def mediation():
    h = reviews.mediation_page(R); a = '<div class="lines"><div></div><div></div></div>'
    assert a in h
    h = h.replace(a, '<div class="lines">' + '<div></div>' * 7 + '</div>', 1)
    m = u9.model(R['med2_model']); assert m in h
    return h.replace(m, m + '<div class="lines">' + '<div></div>' * 4 + '</div>', 1)
def culture():
    h = wl(reviews.culture_page(R), R['cul_items'][1:])
    i = h.index('<div class="ph')
    k = h.index('<div class="col">', i)   # the photo is the last thing in the left column
    p = reviews.box('tip', 'My progress', f'<p>{R["progress"]}</p><div class="lines"><div></div><div></div></div>')
    assert p in h                      # "My progress" moves under the text, with more room to write
    return h[:i] + p.replace('<div></div><div></div>', '<div></div>' * 6) + '</div>' + h[k:].replace(p, '')
R = dict(reviews.R3)
# p. 108: the bars start on one line and their length follows the figures (38 % and 24 % looked the same)
v = R['med2_visual']; pct = [int(x) for x in re.findall(r'(\d+)%</', v)]; assert len(pct) == 5, pct
it = iter(pct)
v = re.sub(r'height:5mm;width:[\d.]+mm;', lambda m: f'height:5mm;flex:none;width:{next(it) * .86:.1f}mm;', v)
R['med2_visual'] = v.replace('width:30mm;text-align:right', 'flex:0 0 31mm;white-space:nowrap;text-align:right')
PAGES = [(106, u9.pg(lambda: reviews.game_page(R)), 'Review 3 · Game'), (107, u9.pg(skills), 'Review 3 · Skills'),
         (108, u9.pg(mediation), 'Review 3 · Mediation'), (109, u9.pg(culture), 'Review 3 · Culture')]
