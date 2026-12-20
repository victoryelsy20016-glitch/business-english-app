"""Marcas de agua de la Unidad 1: dibujos de línea de monumentos de las ciudades que salen en cada página.
Cada dibujo se define en su propio sistema (base abajo), se coloca en mm sobre la página y se corta por el borde.
Uso: wm.html(num) -> <div class="wm">…</div> (o '' si la página no lleva)."""
import math

def sp(x, y, h, w=4):
    """spire: narrow pinnacle standing on (x, y)"""
    return f'M{x-w} {y} L{x} {y-h} L{x+w} {y} M{x} {y} V{y-h}'

def arch(x, y, w, h):
    """round arch opening: left foot (x, y), width w, height h (springing at y-h+w/2)"""
    r = w / 2
    return f'M{x} {y} V{y-h+r} A{r} {r} 0 0 1 {x+w} {y-h+r} V{y}'

def parch(x, y, w, h):
    """pointed arch"""
    return f'M{x} {y} V{y-h+w*.8} Q{x} {y-h+w*.2} {x+w/2} {y-h} Q{x+w} {y-h+w*.2} {x+w} {y-h+w*.8} V{y}'

def star(cx, cy, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * .42
        pts.append(f'{cx+rr*math.cos(a):.1f} {cy+rr*math.sin(a):.1f}')
    return 'M' + ' L'.join(pts) + 'Z'

def rows(x0, x1, y0, y1, n):
    if n == 1:
        return f'M{x0} {y0} H{x1}'
    return ' '.join(f'M{x0} {y0+(y1-y0)*i/(n-1):.1f} H{x1}' for i in range(n))

def hexa(cx, cy, r):
    p = [(cx, cy - r), (cx + .87 * r, cy - r / 2), (cx + .87 * r, cy + r / 2), (cx, cy + r), (cx - .87 * r, cy + r / 2), (cx - .87 * r, cy - r / 2)]
    o = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in p) + 'Z'
    return o + f' M{cx} {cy} L{p[1][0]:.1f} {p[1][1]:.1f} M{cx} {cy} L{p[3][0]:.1f} {p[3][1]:.1f} M{cx} {cy} L{p[5][0]:.1f} {p[5][1]:.1f}'

def duomo():
    b = 250
    p = [f'M0 {b} V150 L100 100 L200 150 V{b}', f'M0 150 H200',
         f'M50 {b} V{b-70}', f'M100 {b} V100', f'M150 {b} V{b-70}',
         f'M15 {b} V215 M185 {b} V215']
    for x, y, h in [(0, 150, 46), (50, 125, 52), (100, 100, 80), (150, 125, 52), (200, 150, 46), (25, 137, 30), (75, 112, 34), (125, 112, 34), (175, 137, 30)]:
        p.append(sp(x, y, h, 4 if h > 40 else 3))
    p.append('M96 20 H104 M100 12 V28')  # Madonnina
    for x in (22, 72, 122, 172):
        p.append(parch(x, 215, 12, 42))
    for x in (60, 100, 140):
        p.append(parch(x - 8, b, 16, 34))
    p.append(rows(0, 200, 215, 215, 2))
    return 200, 250, p

def galleria():
    p = ['M0 140 V50 H180 V140', 'M-6 50 H186', 'M10 50 V28 H170 V50', 'M0 36 H180',
         arch(60, 140, 60, 92), 'M72 50 V44 M108 50 V44']
    for x in range(14, 170, 22):
        p.append(f'M{x} 28 V18 M{x-4} 18 H{x+4}')
    for x in (12, 138):
        p.append(arch(x, 140, 30, 56))
        p.append(arch(x + 6, 140, 18, 40))
    p.append('M90 48 V58')
    return 180, 140, p

def willis():
    p = ['M10 240 V150 H24 V100 H36 V50 H54 V84 H66 V120 H80 V240',
         'M24 240 V100 M36 240 V50 M54 240 V50 M66 240 V120',
         'M40 50 V8 M50 50 V16', 'M38 22 H52',
         rows(10, 80, 150, 150, 2), rows(36, 54, 50, 50, 2), rows(24, 66, 110, 110, 2), rows(10, 80, 190, 190, 2), rows(10, 80, 215, 215, 2)]
    return 90, 240, p

def hancock():
    p = ['M6 240 L22 60 H48 L64 240', 'M22 60 L22 52 H48 V60', 'M30 52 V4 M40 52 V10',
         'M12 190 L48 112 M58 190 L22 112', 'M8 215 L58 150 M62 215 L10 150', 'M16 160 L50 100 M54 160 L18 100']
    return 70, 240, p

def bean():
    p = ['M0 90 C3 40 32 8 80 8 C128 8 157 40 160 90 Z', 'M58 90 C58 62 102 62 102 90',
         'M22 66 C50 40 110 40 138 66', 'M34 52 C60 30 100 30 126 52']
    return 160, 90, p

def frankfurt():
    p = ['M0 250 V120 H30 V250', 'M15 120 V96 M4 130 V250 M26 130 V250', rows(0, 30, 140, 240, 8),
         'M40 250 V74 L58 50 L76 74 V250', 'M58 50 V6', 'M48 250 V74 M58 250 V74 M68 250 V74', rows(40, 76, 94, 244, 11),
         'M88 250 V120 L106 78 L124 120 V250', 'M106 78 V54', rows(88, 124, 140, 244, 8),
         'M134 250 V170 H164 V250', rows(134, 164, 186, 246, 5)]
    return 170, 250, p

def accra():
    b = 150
    p = [arch(0, b, 150, 112), arch(20, b, 110, 100), arch(40, b, 70, 82), 'M-10 150 H160', 'M0 150 V160 H150 V150',
         star(75, 6, 18), 'M75 24 V36', 'M-4 38 H154']
    return 150, 160, p

def hamburg():
    p = ['M0 120 V70 H200 V120', 'M0 70 L40 44 Q70 24 100 40 Q130 58 160 26 L200 36 V70',
         rows(0, 200, 86, 112, 4), 'M40 70 V44 M100 70 V40 M160 70 V26',
         # Michel tower
         'M232 120 V60 H262 V120', 'M232 60 L240 40 H254 L262 60', 'M240 40 Q247 12 254 40', 'M247 20 V-10', parch(240, 120, 14, 34),
         rows(232, 262, 72, 72, 2)]
    return 270, 120, p

def erasmus():
    p = ['M0 160 H260', 'M0 168 H260', 'M70 160 V30 L84 0', 'M64 160 V30 L84 0 M78 160 V40',
         'M82 6 L110 160 M82 12 L130 160 M82 18 L150 160 M82 24 L170 160 M82 30 L190 160 M82 36 L210 160 M82 42 L230 160',
         'M80 8 L40 160 M80 14 L20 160']
    return 260, 168, p

def cubes():
    return 130, 130, [hexa(35, 40, 34), 'M35 74 V130', hexa(95, 62, 34), 'M95 96 V130', 'M0 130 H130']

def tram():
    p = ['M6 80 V26 Q6 12 20 12 H120 Q134 12 134 26 V80 Z', 'M26 12 V0 H114 V12', 'M44 0 L60 -14 H100 L112 0',
         'M14 36 H126 V56 H14Z', 'M14 36 V56 M42 36 V56 M70 36 V56 M98 36 V56 M126 36 V56', 'M6 66 H134',
         'M0 95 H160', 'M0 100 H160']
    p.append('M36 80 m-9 0 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0 M104 80 m-9 0 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0')
    return 160, 100, p

def belem():
    p = ['M20 220 V80 H80 V220', 'M14 80 H86', 'M14 80 V70 H86 V80', 'M26 70 V58 H74 V70',
         'M20 80 m0 0 V72', 'M8 70 V44 Q8 30 22 30 Q36 30 36 44 V70', 'M64 70 V44 Q64 30 78 30 Q92 30 92 44 V70',
         'M26 58 V50 H34 V58 M42 58 V50 H50 V58 M58 58 V50 H66 V58', 'M30 30 V14 H38 V30',
         parch(30, 150, 18, 36), parch(52, 150, 18, 36), 'M20 118 H80', 'M14 220 H86', 'M0 230 H100', 'M44 70 V58']
    return 100, 230, p

def hassan():
    p = ['M10 280 V70 H44 V280', 'M10 70 L27 54 L44 70', 'M27 54 V30 M27 30 m-6 0 a6 6 0 1 0 12 0 a6 6 0 1 0 -12 0', 'M27 24 V8',
         'M10 96 H44 M10 120 H44', 'M18 96 V120 M27 96 V120 M36 96 V120',
         arch(18, 150, 16, 32), arch(22, 190, 10, 22), 'M10 280 H260', 'M60 280 V200 H260 V280', 'M54 200 H266',
         'M130 200 V176 H190 V200', 'M150 176 Q160 154 170 176']
    for x in range(72, 250, 34):
        p.append(arch(x, 280, 22, 50))
    return 270, 280, p

def seoul():
    p = ['M54 340 L58 120 H62 L66 340', 'M44 120 H76', 'M34 112 H86 Q86 96 60 94 Q34 96 34 112', 'M40 112 L48 124 H72 L80 112',
         'M60 94 V20', 'M52 62 H68', 'M46 340 H74', 'M30 100 H90']
    return 120, 340, p

def hanok():
    p = ['M0 90 Q30 90 44 70 H206 Q220 90 250 90', 'M20 70 Q40 66 56 50 H194 Q210 66 230 70', 'M56 50 V30 H194 V50',
         'M70 30 Q78 14 125 12 Q172 14 180 30', 'M44 70 V150 M206 70 V150', 'M30 90 V150 M220 90 V150', 'M0 150 H250',
         arch(98, 150, 54, 50), 'M60 70 V150 M190 70 V150']
    return 250, 150, p

def madrid():
    p = ['M0 120 V44 H170 V120', 'M-6 44 H176', 'M20 44 V22 H150 V44', 'M60 22 V10 H110 V22', 'M70 10 V0 H100 V10',
         arch(62, 120, 46, 66), arch(14, 120, 32, 50), arch(124, 120, 32, 50), 'M6 120 V60 M164 120 V60', 'M55 44 V120 M115 44 V120',
         'M28 44 V30 M142 44 V30', 'M82 22 V14']
    return 170, 120, p

def kio():
    p = ['M0 250 L20 250 L60 40 L40 40 Z', 'M100 250 L120 250 L80 40 L60 40 Z'.replace('60 40 Z', '40 40 Z') if False else
         'M120 250 L140 250 L100 40 L80 40 Z', 'M40 40 L60 40 M80 40 H100', rows(6, 14, 90, 240, 12), rows(124, 132, 90, 240, 12),
         'M40 40 H100 M40 52 H100']
    p[0] = 'M0 250 H22 L64 40 H42 Z'
    return 140, 250, p

def pyramids():
    p = ['M0 120 L90 10 L180 120', 'M90 10 L110 120', 'M100 120 L170 40 L240 120', 'M170 40 L190 120', 'M200 120 L240 70 L280 120', 'M-10 120 H300',
         rows(18, 162, 80, 80, 1)]
    return 290, 120, p

def minaret():
    p = ['M14 260 V70 H34 V260', 'M10 70 H38', 'M16 70 V58 H32 V70', 'M12 58 H36', 'M18 58 V44 H30 V58', 'M24 44 Q24 30 24 22 M20 44 Q24 28 28 44', 'M24 22 V6',
         'M10 150 H38 M10 175 H38', arch(18, 150, 12, 24), 'M8 260 H40']
    return 48, 260, p

def vidhana():
    p = ['M0 120 V50 H240 V120', 'M-6 50 H246', 'M70 50 V38 H170 V50', 'M80 38 Q120 -20 160 38', 'M120 -8 V-26', 'M112 -14 H128',
         'M70 120 V50 M170 120 V50', rows(70, 170, 92, 92, 1), 'M0 120 H240 M-8 128 H248 M-16 136 H256']
    for x in range(76, 170, 14):
        p.append(f'M{x} 120 V56')
    for x in (10, 30, 190, 210):
        p.append(arch(x, 120, 14, 40))
    return 240, 136, p

def glass():
    p = ['M0 120 V60 Q0 30 40 30 H220 Q260 30 260 60 V120', 'M0 120 H260', 'M80 30 Q130 -30 180 30', 'M0 60 H260',
         rows(0, 260, 90, 90, 1)]
    for x in range(20, 260, 24):
        p.append(f'M{x} 120 V60')
    return 260, 120, p

def copan():
    p = []
    for i in range(7):
        y = 20 + i * 24
        p.append(f'M0 {y} Q40 {y-22} 80 {y} T160 {y}')
        p.append(f'M0 {y+7} Q40 {y-15} 80 {y+7} T160 {y+7}')
    p.append('M0 188 H160 M0 20 V188 M160 20 V188')
    return 160, 200, p

def octavio():
    p = ['M0 190 H280', 'M0 196 H280', 'M95 190 L130 0 M165 190 L130 0', 'M118 60 L142 60']
    for i in range(1, 8):
        p.append(f'M130 {4+i*3} L{130-i*17} 190 M130 {4+i*3} L{130+i*17} 190'.replace('-', '-') )
    return 280, 196, p

def globe():
    p = ['M50 0 m-50 0 a50 50 0 1 0 100 0 a50 50 0 1 0 -100 0'.replace('M50 0', 'M50 50').replace('m-50 0', 'm-50 0'),
         'M50 0 V100', 'M0 50 H100', 'M10 25 H90 M10 75 H90', 'M50 0 C80 20 80 80 50 100 M50 0 C20 20 20 80 50 100']
    return 100, 100, p

LAND = dict(duomo=duomo, galleria=galleria, willis=willis, hancock=hancock, bean=bean, frankfurt=frankfurt, accra=accra,
            hamburg=hamburg, erasmus=erasmus, cubes=cubes, tram=tram, belem=belem, hassan=hassan, seoul=seoul, hanok=hanok,
            madrid=madrid, kio=kio, pyramids=pyramids, minaret=minaret, vidhana=vidhana, glass=glass, copan=copan, octavio=octavio, globe=globe)

# page -> [(landmark, x_mm, y_mm of its BASE-LEFT corner, height_mm)]   (negative x / y past 297 = cut by the page edge)
PLACE = {
    8:  [('duomo', -8, 299, 70), ('bean', 128, 298, 22), ('willis', 168, 298, 66)],
    9:  [('frankfurt', 172, 92, 80), ('accra', 150, 300, 56)],
    10: [('hamburg', 104, 301, 44)],
    11: [('erasmus', 82, 301, 46), ('cubes', -8, 140, 40)],
    12: [('tram', -18, 299, 32), ('belem', 170, 301, 74)],
    13: [('madrid', -14, 299, 38), ('kio', 178, 299, 76)],
    14: [('seoul', 180, 118, 100), ('copan', 6, 297, 52), ('octavio', 40, 297, 40)],
    15: [('pyramids', 96, 301, 42), ('minaret', -4, 299, 70)],
    16: [('hassan', 106, 303, 58)],
    17: [('vidhana', -14, 299, 46), ('glass', 106, 300, 32)],
}

def html(num, stroke='#14233b', op=.12):
    items = PLACE.get(num)
    if not items:
        return ''
    g = []
    for name, x, ybase, hmm in items:
        w, h, paths = LAND[name]()
        s = hmm / h
        g.append(f'<g transform="translate({x} {ybase - hmm}) scale({s:.4f})"><path d="{" ".join(paths)}"/></g>')
    return (f'<div class="wm"><svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297" '
            f'fill="none" stroke="{stroke}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" opacity="{op}" '
            f'style="vector-effect:non-scaling-stroke">{"".join(g)}</svg></div>')

# navy areas (unit opener): light lines inside the navy panel / band; coords are local to the band (mm)
DARK = {
    8: (176, [('galleria', -16, 177, 50), ('hancock', 188, 96, 92), ('bean', 82, 178, 18)]),
    9: (119, [('frankfurt', -26, 121, 74), ('accra', 176, 121, 62)]),
}

def dark(num, stroke='#ffffff', op=.13):
    d = DARK.get(num)
    if not d:
        return ''
    H, items = d
    g = []
    for name, x, ybase, hmm in items:
        w, h, paths = LAND[name]()
        s = hmm / h
        g.append(f'<g transform="translate({x} {ybase - hmm}) scale({s:.4f})"><path d="{" ".join(paths)}"/></g>')
    return (f'<svg class="wmd" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 {H}" preserveAspectRatio="none" '
            f'fill="none" stroke="{stroke}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" opacity="{op}">{"".join(g)}</svg>')
