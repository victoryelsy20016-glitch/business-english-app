"""REDISEÑO (prueba, sin publicar) · Review 4 (pp. 140-143) con el aspecto de r1kit.py, sin fotos.
El contenido sale de ../reviews.py (R4) tal cual; el aspecto, de review1r.py; los ejercicios resueltos (EX), de unit12r.py.
Aqui solo se quita la foto de la p. 143 y se anaden lineas para escribir donde sobraba sitio."""
import re
import review1r, reviews, r1kit
import unit12r as u12
reviews.H.update(ex=u12.ex, abc=u12.abc, nums=u12.nums, gx=u12.gx, EXL=u12.EXL, model=u12.model)
r1kit.CSS += """
#p140 .q .meta,#p142 .q .meta,#p143 .q .meta{margin-left:1.6mm}
#p141 .doc{margin-top:2.4mm!important}#p141 .doc .db{padding-top:2.6mm;padding-bottom:2.6mm;line-height:1.52}
#p141 .ex,#p143 .ex{margin-bottom:6.4mm!important}#p141 table.t.wr td{height:12.4mm}
#p141 .col:last-child .abc{gap:2.6mm 5mm!important}
.p-rev .abc>div>span:has(.wl){flex:1}.p-rev .wl{display:block;border-bottom:1px solid #aeb8c6;height:7.4mm;margin-bottom:1.2mm}
#p142 .lines>div{height:7.6mm!important}#p142 .text .tk{margin-bottom:1.8mm;line-height:1.5}
"""
def wl(h, qs):   # a writing line under each open question (not under the worked example)
    for q in qs:
        q = q if q in h else '&nbsp;'.join(q.rsplit(' ', 1))   # unit12r.abc joins the last two words
        assert q in h, q
        h = h.replace(q, q + '<span class="wl"></span>', 1)
    return h
def skills(): return wl(reviews.skills_page(R), R['read_items'][1:])
def mediation():
    h = reviews.mediation_page(R); a = '<div class="lines"><div></div><div></div></div>'
    assert a in h
    h = h.replace(a, '<div class="lines">' + '<div></div>' * 7 + '</div>', 1)
    m = u12.model(R['med2_model']); assert m in h
    return h.replace(m, m + '<div class="lines">' + '<div></div>' * 4 + '</div>', 1)
def culture():
    h = wl(reviews.culture_page(R), R['cul_items'][1:])
    i = h.index('<div class="ph')
    k = h.index('<div class="col">', i)   # the photo is the last thing in the left column
    p = reviews.box('tip', 'My progress', f'<p>{R["progress"]}</p><div class="lines"><div></div><div></div></div>')
    assert p in h                      # "My progress" moves under the text, with more room to write
    return h[:i] + p.replace('<div></div><div></div>', '<div></div>' * 6) + '</div>' + h[k:].replace(p, '')
R = dict(reviews.R4)
R['med2_visual'] = R['med2_visual'].replace('#1ea898', '#1e5cab')   # no green
PAGES = [(140, u12.pg(lambda: reviews.game_page(R)), 'Review 4 · Game'), (141, u12.pg(skills), 'Review 4 · Skills'),
         (142, u12.pg(mediation), 'Review 4 · Mediation'), (143, u12.pg(culture), 'Review 4 · Culture')]
