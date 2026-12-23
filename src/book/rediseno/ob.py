"""Objetos reales (fotos de Gemini recortadas con su sombra, obj/*.png) en la cabecera de cada página. Unidades: mm de página.
page -> (file, object box in px: left, top, right, bottom, right edge mm, bottom mm, object height mm, clip bottom mm or None)"""
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'obj')
OB = {10: ('voc', 246, 136, 894, 740, 195, 45.5, 40, None),
      14: ('con', 309, 105, 893, 781, 194, 44, 38, None), 15: ('wri', 131, 133, 1032, 765, 195, 44, 33, None),
      16: ('tsk', 223, 182, 948, 683, 194, 43.6, 34.5, None), 17: ('nut', 189, 215, 985, 687, 194, 43.4, 30.5, None)}
FULL = {'gra': (864, 1152)}
def html(num):
    if num not in OB: return ''
    n, l, t, r, b, X, Y, H, clip = OB[num]
    w, h = FULL.get(n, (1152, 864)); k = H / (b - t)
    x, y = X - r * k, Y - b * k
    hh = (clip - y) if clip else h * k
    return (f'<div class="ob" style="position:absolute;z-index:2;overflow:hidden;pointer-events:none;left:{x:.2f}mm;top:{y:.2f}mm;width:{w*k:.2f}mm;height:{hh:.2f}mm">'
            f'<img src="file://{D}/{n}.png" style="display:block;width:{w*k:.2f}mm;height:{h*k:.2f}mm"></div>')
