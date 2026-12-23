"""REDISEÑO (prueba, sin publicar) · Review 2 (pp. 72-75) con el aspecto de r1kit.py, sin fotos.
El contenido sale de ../reviews.py (R2) tal cual; el aspecto, de review1r.py; los ejercicios resueltos (EX), de unit6r.py.
Aqui solo se quita la foto de la p. 75 y se anaden lineas para escribir donde sobraba sitio."""
import re
import review1r, reviews, r1kit
import unit6r as u6
reviews.H.update(ex=u6.ex, abc=u6.abc, nums=u6.nums, gx=u6.gx, EXL=u6.EXL, model=u6.model)
r1kit.CSS += """
#p72 .q .meta{margin-left:1mm}
#p73 .doc{margin-top:2.4mm!important}#p73 .doc .db{padding-top:2.6mm;padding-bottom:2.6mm;line-height:1.52}
#p73 .ex,#p75 .ex{margin-bottom:6.4mm!important}#p73 table.t.wr td{height:12.4mm}
#p73 .col:last-child .abc{gap:2.6mm 5mm!important}
.p-rev .abc>div>span:has(.wl){flex:1}.p-rev .wl{display:block;border-bottom:1px solid #aeb8c6;height:7.4mm;margin-bottom:1.2mm}
#p74 .lines>div{height:7.6mm!important}#p74 .text .tk{margin-bottom:1.8mm;line-height:1.5}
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
    m = u6.model(R['med2_model']); assert m in h
    return h.replace(m, m + '<div class="lines">' + '<div></div>' * 4 + '</div>', 1)
def culture():
    h = wl(reviews.culture_page(R), R['cul_items'][1:])
    i = h.index('<div class="ph')
    k = h.index('<div class="col">', i)   # the photo is the last thing in the left column
    p = reviews.box('tip', 'My progress', f'<p>{R["progress"]}</p><div class="lines"><div></div><div></div></div>')
    assert p in h                      # "My progress" moves under the text, with more room to write
    return h[:i] + p.replace('<div></div><div></div>', '<div></div>' * 6) + '</div>' + h[k:].replace(p, '')
R = reviews.R2
PAGES = [(72, u6.pg(lambda: reviews.game_page(R)), 'Review 2 · Game'), (73, u6.pg(skills), 'Review 2 · Skills'),
         (74, u6.pg(mediation), 'Review 2 · Mediation'), (75, u6.pg(culture), 'Review 2 · Culture')]
