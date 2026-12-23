"""Ilustraciones de línea (prueba): objetos del tema de la unidad, trazo navy con toques vino tinto. Unidades en mm de página."""
import math
N, W, P, B, S = '#14233b', '#7b1e34', '#ffffff', '#dfe8f7', '#f6eee6'

def hatch(x0, y0, x1, y1, n, dx=0, dy=0):
    """n parallel fine strokes, first x0,y0-x1,y1, each one shifted dx,dy"""
    return ''.join(f'M{x0+i*dx:.2f} {y0+i*dy:.2f}L{x1+i*dx:.2f} {y1+i*dy:.2f}' for i in range(n))

def cards(y):
    def card(cx, cy, rot, inner, fill=P):
        return (f'<g transform="translate({cx} {cy}) rotate({rot})"><rect x="-9.5" y="-5.8" width="19" height="11.6" rx=".6" fill="{fill}" class="c"/>{inner}</g>')
    back = card(140.2, y-11.6, -13, '', B)
    mid = card(143.6, y-10.6, 9, f'<path class="f" d=""/>', S)
    front = card(141.6, y-8.2, -3, f'<rect x="-9.5" y="-5.8" width="2.6" height="11.6" fill="{W}" stroke="none"/><path class="c" d="M-6.9 -5.8V5.8" /><rect x="-9.5" y="-5.8" width="19" height="11.6" rx=".6" class="c"/>'
        f'<text x="-5.1" y="-1.9" font-size="2.25" font-weight="600">Leo Martins</text><text x="-5.1" y=".5" font-size="1.4" class="s">Marketing Manager</text>')
    tray = (f'<path class="c" fill="{B}" d="M130.6 {y-5.2}L131.7 {y}H151.7L152.8 {y-5.2}Z"/><path class="f" d="M131.1 {y-4.1}H152.3"/>'
            f'<path class="h" d="{hatch(144.2, y-.3, 146.6, y-3.7, 6, 1.1)}"/>')
    return back + mid + front + tray

def cup(cx, y):
    t, b = 6.3, 4.6; top = y-20
    hw = lambda yy: b + (t-b)*(y-yy)/20
    a, c = y-14.2, y-5.6
    return (f'<path class="c" fill="{P}" d="M{cx-t} {top}L{cx-b} {y-.7}Q{cx} {y+.7} {cx+b} {y-.7}L{cx+t} {top}Z"/>'
            f'<path class="c" fill="{W}" d="M{cx-hw(a)-.35:.2f} {a}Q{cx} {a+1.5} {cx+hw(a)+.35:.2f} {a}L{cx+hw(c)+.35:.2f} {c}Q{cx} {c+1.4} {cx-hw(c)-.35:.2f} {c}Z"/>'
            f'<path d="M{cx-1.9} {y-9.7}a1.9 1.9 0 0 0 3.8 0ZM{cx+1.8} {y-9.4}q1.5 -.1 1.1 1q-.4 .8 -1.6 .7M{cx-.7} {y-10.6}q-.5 -.7 0 -1.3M{cx+.6} {y-10.6}q-.5 -.7 0 -1.3" stroke="{P}" stroke-width=".28"/>'
            f'<path class="h" d="{hatch(cx+3.0, y-1.3, cx+3.4, y-4.6, 3, .62, -.1)}{hatch(cx+3.7, y-15.0, cx+4.1, y-19.2, 4, .6, -.05)}"/>'
            f'<path class="c" fill="{B}" d="M{cx-t-.7} {top}Q{cx} {top+1.7} {cx+t+.7} {top}V{top-1.3}Q{cx} {top+.4} {cx-t-.7} {top-1.3}Z"/>'
            f'<path class="c" fill="{B}" d="M{cx-t+.1} {top-1}L{cx-t+.9} {top-3.4}Q{cx} {top-4.7} {cx+t-.9} {top-3.4}L{cx+t-.1} {top-1}Q{cx} {top+.6} {cx-t+.1} {top-1}Z"/>'
            f'<path class="f" d="M{cx-t+.9} {top-3.4}Q{cx} {top-2.1} {cx+t-.9} {top-3.4}M{cx-3.6} {top-3.35}h1.7"/>'
            f'<path class="f" d="M{cx-1.8} {top-6}q-1.5 -1.7 0 -3.4t0 -3.4M{cx+1.4} {top-6.2}q-1.3 -1.5 0 -3t0 -3"/>')

def badge(cx):
    r = (f'<path class="c" fill="{W}" d="M{cx-9.2} -1L{cx-1.3} 11.2L{cx+1.2} 9.6L{cx-6.2} -1Z"/>'
         f'<path class="c" fill="{W}" d="M{cx+9.2} -1L{cx+1.3} 11.2L{cx-1.2} 9.6L{cx+6.2} -1Z"/>'
         f'<path d="{hatch(cx+6.9, .8, cx+5.6, 1.6, 7, -.95, 1.35)}" stroke="{P}" stroke-width=".16" opacity=".55"/>')
    clip = (f'<rect class="c" fill="{B}" x="{cx-1.6}" y="10" width="3.2" height="2.1" rx=".5"/><circle class="c" cx="{cx}" cy="13.2" r="1.1"/>'
            f'<path class="c" fill="{B}" d="M{cx-.75} 14.1h1.5v2.5a.75 .75 0 0 1 -1.5 0Z"/>')
    y0 = 14.9
    body = (f'<g transform="rotate(4 {cx} 13.2)"><rect class="c" fill="{P}" x="{cx-9.2}" y="{y0}" width="18.4" height="23" rx="1.5"/>'
            f'<rect class="c" fill="{P}" x="{cx-2.2}" y="{y0+1.1}" width="4.4" height="1.2" rx=".6"/>'
            f'<path fill="{N}" stroke="none" d="M{cx-9.2} {y0+3.6}h18.4v6.6h-18.4Z"/>'
            f'<text x="{cx}" y="{y0+7.2}" font-size="3.1" text-anchor="middle" class="s" style="fill:#fff;font-weight:700;letter-spacing:.35px">HELLO</text>'
            f'<text x="{cx}" y="{y0+9.2}" font-size="1.45" text-anchor="middle" class="s" style="fill:#fff">my name is</text>'
            f'<text x="{cx}" y="{y0+15.6}" font-size="4" text-anchor="middle" font-style="italic" font-weight="600" style="fill:{W}">Hana</text>'
            f'<path class="f" d="M{cx-6.4} {y0+17.2}H{cx+6.4}"/><text x="{cx}" y="{y0+20.1}" font-size="1.5" text-anchor="middle" class="s">Talent Consultant</text>'
            f'<path class="h" d="{hatch(cx+9.5, y0+3, cx+10.4, y0+2.4, 20, 0, 1.03)}{hatch(cx-8, y0+23.3, cx-8.6, y0+24.2, 17, 1.03)}"/></g>')
    return r + body + clip


# ---- one scene per page; A = section colour, L = its light tint ----
def T(x, y, size, t, cls='', st='', anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" class="{cls}" style="{st}">{t}</text>'
def pt(cx, cy, r, deg):   # clock angle: 0 = 12 o'clock
    a = math.radians(deg); return cx + r*math.sin(a), cy - r*math.cos(a)
def tick(cx, cy, r0, r1, degs):
    return ''.join('M%.2f %.2fL%.2f %.2f' % (*pt(cx, cy, r0, d), *pt(cx, cy, r1, d)) for d in degs)
def ground(x0, x1, y): return f'<path class="h" d="M{x0} {y-.45}H{x1}M{x0} {y-.95}H{x1-1.1}M{x0} {y-1.45}H{x1-2.4}"/>'

def bigben(cx, y, A, L):
    g = f'<g transform="translate({cx} {y}) scale(.96)">'
    g += f'<path class="c" fill="{P}" d="M-4.2 -1.6V-14.5H4.2V-1.6Z"/><path class="c" fill="{L}" d="M-5.2 0V-1.6H5.2V0Z"/>'
    g += '<path class="f" d="M-2.8 -1.6V-14.5M2.8 -1.6V-14.5M-4.2 -5.6H4.2M-4.2 -6.1H4.2M-4.2 -10H4.2M-4.2 -10.5H4.2"/>'
    for yy in (-2.1, -6.6, -11):
        g += ''.join(f'<path class="h" d="M{x-.55} {yy}v-2.1q.55 -.8 1.1 0v2.1Z"/>' for x in (-1.7, 0, 1.7))
    g += f'<path class="h" d="{hatch(3, -2.2, 4, -3.2, 13, 0, -.95)}"/>'
    g += f'<path class="c" fill="{L}" d="M-4.9 -14.5V-20.9H4.9V-14.5Z"/><path class="f" d="M-5.2 -14.5H5.2M-5.2 -20.9H5.2"/>'
    g += f'<circle class="c" cx="0" cy="-17.7" r="2.6" fill="{P}"/><path class="h" d="{tick(0, -17.7, 2.0, 2.45, range(0, 360, 30))}"/><path class="f" style="stroke-width:.28" d="M0 -17.7V-19.5M0 -17.7L1.2 -17"/>'
    g += f'<path class="c" fill="{P}" d="M-4.4 -20.9V-23H4.4V-20.9Z"/>' + ''.join(f'<path class="f" d="M{x-.5} -20.9v-1q.5 -.9 1 0v1"/>' for x in (-3.2, -1.6, 0, 1.6, 3.2))
    g += f'<path class="c" fill="{A}" d="M-4.8 -23L-2.1 -25.4H2.1L4.8 -23Z"/><path class="c" fill="{P}" d="M-1.9 -25.4V-26.6H1.9V-25.4Z"/><path class="f" d="M-.7 -25.4v-1.2M.7 -25.4v-1.2"/>'
    g += f'<path class="c" fill="{A}" d="M-2.2 -26.6L0 -30.4L2.2 -26.6Z"/><path class="f" d="M0 -30.4V-31.4"/></g>'
    return g

def calendar(x, y, A, L):
    w, h, t = 17, 15.2, y - 16
    g = f'<path class="c" fill="{L}" d="M{x+w} {t}L{x+w+2.6} {y}H{x+w-.4}Z"/><rect class="c" x="{x}" y="{t}" width="{w}" height="{h+.8}" rx=".7" fill="{P}"/>'
    g += f'<path class="c" fill="{A}" d="M{x} {t+4.3}V{t+.7}q0 -.7 .7 -.7H{x+w-.7}q.7 0 .7 .7V{t+4.3}Z"/>' + T(x+w/2, t+3.3, 2.7, '2019', 's', 'fill:#fff;font-weight:700;letter-spacing:.2px')
    for i in range(6): g += f'<path class="c" d="M{x+2+i*2.6:.1f} {t+.9}v-1.9" style="stroke-width:.4"/>'
    for r in range(4):
        for c in range(6):
            if (r, c) == (0, 0) or (r == 3 and c > 3): continue
            on = (r, c) == (2, 3)
            g += f'<rect class="h" x="{x+1.5+c*2.45:.2f}" y="{t+5.6+r*2.45:.2f}" width="1.7" height="1.6" fill="{A if on else P}"/>'
    return g + f'<ellipse cx="{x+9.7}" cy="{t+11.3}" rx="1.9" ry="1.75" stroke="{W}" stroke-width=".32"/>'

def lectern(cx, y, A, L):
    return (f'<path class="c" d="M{cx+1} {y-17}C{cx+2.4} {y-22} {cx-1.6} {y-22.5} {cx-3.2} {y-24.6}" style="stroke-width:.5"/><g transform="translate({cx-3.9} {y-25.6}) rotate(-38)"><rect class="c" x="-1.3" y="-2.6" width="2.6" height="4" rx="1.3" fill="{N}"/></g>'
            f'<path class="c" fill="{P}" d="M{cx-6.4} {y-13.6}L{cx-5} {y-1.4}H{cx+5}L{cx+6.4} {y-13.6}Z"/><path class="c" fill="{L}" d="M{cx-7} {y}v-1.4h14v1.4Z"/>'
            f'<path class="c" fill="{L}" d="M{cx-8.8} {y-13.6}L{cx-6.4} {y-17.6}H{cx+6.4}L{cx+8.8} {y-13.6}Z"/><path class="c" fill="{P}" d="M{cx-4.6} {y-14.4}L{cx-3.4} {y-17.1}H{cx+3.2}L{cx+4.2} {y-14.4}Z"/><path class="h" d="M{cx-3} {y-16.3}H{cx+2.4}M{cx-3.4} {y-15.5}H{cx+2.8}"/>'
            f'<path class="c" fill="{L}" d="M{cx-8.8} {y-13.6}h17.6v1.1h-17.6Z"/>'
            f'<rect class="c" x="{cx-3.8}" y="{y-10}" width="7.6" height="5" fill="{A}"/>' + T(cx, y-7.05, 1.3, 'KEYNOTE', 's', f'font-weight:700;fill:{N}') +
            f'<path class="h" d="{hatch(cx+4.2, y-2, cx+5.4, y-3.8, 6, .17, -1.6)}"/>')

def wallclock(cx, cy, r, A, L):   # 8.45, the time in the first line of the text
    hx, hy = pt(cx, cy, r*.45, 262.5); mx, my = pt(cx, cy, r*.68, 270)
    num = ''.join(T(round(pt(cx, cy, r*.55, d)[0], 2), round(pt(cx, cy, r*.55, d)[1]+.75, 2), 2, n, 's', 'font-weight:600') for d, n in ((0, 12), (90, 3), (180, 6)))
    return (f'<circle class="c" cx="{cx}" cy="{cy}" r="{r}" fill="{A}"/><circle class="c" cx="{cx}" cy="{cy}" r="{r-1.1}" fill="{P}"/><path class="f" d="{tick(cx, cy, r-2.1, r-1.5, range(0, 360, 30))}"/>{num}'
            f'<path d="M{cx} {cy}L{hx:.2f} {hy:.2f}" stroke-width=".7"/><path d="M{cx} {cy}L{mx:.2f} {my:.2f}" stroke-width=".35"/><circle cx="{cx}" cy="{cy}" r=".55" fill="{N}"/>'
            f'<path class="h" d="{tick(cx+.3, cy+.3, r+.4, r+1.3, range(100, 172, 5))}"/>')

def espresso(cx, y, A, L):
    return (f'<path class="c" d="M{cx+3.9} {y-6.6}q3.2 -.5 2.7 1.7q-.5 1.9 -3.5 1.7"/><path class="c" fill="{P}" d="M{cx-4.6} {y-7.8}H{cx+4.6}Q{cx+4.4} {y-1.7} {cx+1.6} {y-1.4}H{cx-1.6}Q{cx-4.4} {y-1.7} {cx-4.6} {y-7.8}Z"/>'
            f'<path fill="{A}" stroke="none" d="M{cx-4.35} {y-5.9}H{cx+4.35}L{cx+4} {y-4.4}H{cx-4}Z"/><path class="f" d="M{cx-4.35} {y-5.9}H{cx+4.35}M{cx-4} {y-4.4}H{cx+4}"/>'
            f'<path class="c" fill="{L}" d="M{cx-7} {y-1.4}H{cx+7}Q{cx+5.6} {y} {cx+3.4} {y}H{cx-3.4}Q{cx-5.6} {y} {cx-7} {y-1.4}Z"/>'
            f'<path class="f" d="M{cx-1.4} {y-9.2}q-1.3 -1.4 0 -2.8t0 -2.8M{cx+1.4} {y-9.2}q-1.3 -1.4 0 -2.8t0 -2.8"/>')

def croissant(cx, y, A, L):
    return (f'<path class="c" fill="{L}" d="M{cx-9} {y-1.5}H{cx+9}Q{cx+7} {y} {cx+4.4} {y}H{cx-4.4}Q{cx-7} {y} {cx-9} {y-1.5}Z"/>'
            f'<path class="c" fill="{A}" d="M{cx-6.9} {y-1.6}Q{cx-7.6} {y-4.6} {cx-4.9} {y-6.2}Q{cx-3} {y-8.6} {cx} {y-8.6}Q{cx+3} {y-8.6} {cx+4.9} {y-6.2}Q{cx+7.6} {y-4.6} {cx+6.9} {y-1.6}Q{cx+5} {y-1.4} {cx+3.9} {y-2.6}Q{cx} {y-4.4} {cx-3.9} {y-2.6}Q{cx-5} {y-1.4} {cx-6.9} {y-1.6}Z"/>'
            f'<path class="f" d="M{cx-4.9} {y-6.2}Q{cx-3.7} {y-4.6} {cx-3.9} {y-2.6}M{cx+4.9} {y-6.2}Q{cx+3.7} {y-4.6} {cx+3.9} {y-2.6}M{cx-1.9} {y-8.4}Q{cx-.9} {y-6} {cx-1.4} {y-3.5}M{cx+1.9} {y-8.4}Q{cx+.9} {y-6} {cx+1.4} {y-3.5}"/>'
            f'<path class="h" d="M{cx-3.1} {y-7.2}q.7 1.2 .8 2.6M{cx+3.1} {y-7.2}q-.7 1.2 -.8 2.6M{cx-6.2} {y-4}q.6 .5 .9 1.3M{cx+6.2} {y-4}q-.6 .5 -.9 1.3"/>')

def bubbles(A, L):
    return (f'<path class="h" d="{hatch(153, 24.8, 152.2, 25.7, 21, 1.02)}"/>'
            f'<path class="c" fill="{A}" d="M153.6 12H173.4a2.6 2.6 0 0 1 2.6 2.6V21.6a2.6 2.6 0 0 1 -2.6 2.6H160L155.4 28.6L156 24.2H153.6a2.6 2.6 0 0 1 -2.6 -2.6V14.6a2.6 2.6 0 0 1 2.6 -2.6Z"/>'
            + T(163.5, 17.5, 3.1, 'Great talk,', '', 'fill:#fff;font-style:italic;font-weight:600') + T(163.5, 21.1, 3.1, 'wasn’t it?', '', 'fill:#fff;font-style:italic;font-weight:600') +
            f'<path class="c" fill="{L}" d="M168.6 23.4H192a2.6 2.6 0 0 1 2.6 2.6V32.4a2.6 2.6 0 0 1 -2.6 2.6H190L190.8 39.6L185.6 35H168.6a2.6 2.6 0 0 1 -2.6 -2.6V26a2.6 2.6 0 0 1 2.6 -2.6Z"/>'
            + T(180.3, 30.4, 3.3, 'Yes! I’m Leo.', '', 'font-style:italic;font-weight:600') + f'<path class="h" d="{hatch(168.6, 35.6, 167.8, 36.5, 16, 1.02)}"/>')

def headphones(cx, y, A, L):
    g = f'<path class="c" fill="{A}" d="M{cx-10.6} {y-10}C{cx-11.5} {y-30} {cx+11.5} {y-30} {cx+10.6} {y-10}H{cx+8.8}C{cx+9.4} {y-26.6} {cx-9.4} {y-26.6} {cx-8.8} {y-10}Z"/><path d="M{cx-6.6} {y-21.7}Q{cx} {y-26.3} {cx+6.6} {y-21.7}" stroke="#fff" stroke-width=".25" stroke-dasharray=".7 .8"/>'
    for s in (-1, 1):
        g += (f'<rect class="c" x="{cx+s*8.1-2.1:.2f}" y="{y-13.4}" width="4.2" height="12.4" rx="2" fill="{L}"/><path class="c" fill="{P}" d="M{cx+s*10.2} {y-12.4}q{s*4.2} .6 {s*4.2} 5.2t{-s*4.2} 5.2Z"/><path class="h" d="M{cx+s*11.6} {y-10.2}q{s*1.3} 3 0 6"/>')
    return g + f'<path class="f" d="M{cx+8} {y-1}q.4 .9 2 .8t4.6 0h6"/>'

def mic(cx, y, A, L):
    t = y - 27.5
    g = f'<path class="c" d="M{cx-6.6} {t+7}V{t+11.5}Q{cx-6.6} {t+18.2} {cx} {t+18.2}Q{cx+6.6} {t+18.2} {cx+6.6} {t+11.5}V{t+7}" style="stroke-width:.65"/><path class="c" fill="{L}" d="M{cx-.9} {t+18.2}h1.8V{y-2.4}h-1.8Z"/><path class="c" fill="{A}" d="M{cx-7} {y}Q{cx-6.6} {y-2.6} {cx-2.4} {y-2.6}H{cx+2.4}Q{cx+6.6} {y-2.6} {cx+7} {y}Z"/>'
    g += f'<rect class="c" x="{cx-4.7}" y="{t}" width="9.4" height="15.6" rx="4.5" fill="{P}"/><path class="f" d="M{cx-1.6} {t+.4}V{t+6.2}M{cx+1.6} {t+.4}V{t+6.2}M{cx-1.6} {t+9.6}V{t+15.3}M{cx+1.6} {t+9.6}V{t+15.3}M{cx-4.2} {t+2.5}h2.6M{cx+4.2} {t+2.5}h-2.6M{cx-4.7} {t+4.4}h3.1M{cx+4.7} {t+4.4}h-3.1M{cx-4.7} {t+11.2}h3.1M{cx+4.7} {t+11.2}h-3.1M{cx-4.2} {t+13.1}h2.6M{cx+4.2} {t+13.1}h-2.6"/><rect class="c" x="{cx-5}" y="{t+6.2}" width="10" height="3.4" rx=".5" fill="{W}"/>' + T(cx, t+8.6, 1.9, 'ON AIR', 's', 'fill:#fff;font-weight:700;letter-spacing:.12px')
    return g + ''.join(f'<path class="f" d="M{cx+s*(8.6+i*2)} {t+4.4-i*1.2}q{s*(1.5+i*.4)} {3.4+i*1.2} 0 {6.8+i*2.4}"/>' for s in (-1, 1) for i in (0, 1))

def laptop(cx, y, A, L):
    t = y - 25.5; g = f'<rect class="c" x="{cx-17.5}" y="{t}" width="35" height="23.6" rx="1.4" fill="{N}"/><rect class="c" x="{cx-16.2}" y="{t+1.4}" width="32.4" height="20.8" fill="{P}"/><rect x="{cx-16.2}" y="{t+1.4}" width="32.4" height="5.4" fill="{A}" stroke="none"/>'
    g += f'<circle class="c" cx="{cx-10.4}" cy="{t+7.6}" r="3.5" fill="{L}"/><path class="f" fill="{N}" d="M{cx-12.7} {t+10.2}q.4 -2 2.3 -2t2.3 2q-2.3 1.7 -4.6 0Z"/><circle class="f" cx="{cx-10.4}" cy="{t+6.5}" r="1.25" fill="{P}"/>'
    g += T(cx-5.2, t+10.2, 2.7, 'Marta Ruiz', '', 'font-weight:600', 'start') + T(cx-5.2, t+12.6, 1.4, 'Learning and Development', 's', '', 'start')
    g += f'<path d="M{cx-14} {t+15}h23M{cx-14} {t+16.9}h26.6M{cx-14} {t+18.8}h17" stroke="{A}" stroke-opacity=".45" stroke-width=".55"/><rect class="f" x="{cx+7}" y="{t+18}" width="7.4" height="2.8" rx="1.4" fill="{W}"/>' + T(cx+10.7, t+19.9, 1.4, 'Connect', 's', 'fill:#fff;font-weight:600')
    return g + f'<path class="c" fill="{L}" d="M{cx-21} {y-1.9}H{cx+21}Q{cx+20.4} {y} {cx+18} {y}H{cx-18}Q{cx-20.4} {y} {cx-21} {y-1.9}Z"/><path class="f" d="M{cx-3} {y-1.9}q.3 .8 1 .8h4q.7 0 1 -.8"/>'

def penpot(cx, y, A, L):
    g = f'<g transform="rotate(-9 {cx-2} {y-6})"><path class="c" fill="{A}" d="M{cx-3.2} {y-6}V{y-18.6}h2.4V{y-6}Z"/><path class="c" fill="{P}" d="M{cx-3.2} {y-18.6}L{cx-2} {y-22.2}L{cx-.8} {y-18.6}Z"/><path fill="{N}" d="M{cx-2.4} {y-21}L{cx-2} {y-22.2}L{cx-1.6} {y-21}Z"/><path class="h" d="M{cx-2.4} {y-18.4}V{y-6}M{cx-1.6} {y-18.4}V{y-6}"/></g>'
    g += f'<g transform="rotate(12 {cx+2} {y-6})"><rect class="c" x="{cx+1}" y="{y-20.4}" width="2" height="16" rx=".8" fill="{N}"/><path class="c" fill="{W}" d="M{cx+1} {y-20.4}h2v5h-2Z"/><path class="f" d="M{cx+3} {y-20}h.8v4.4"/></g>'
    return g + f'<path class="c" fill="{L}" d="M{cx-5.2} {y-10.6}H{cx+5.2}L{cx+4.6} {y}H{cx-4.6}Z"/><path class="f" d="M{cx-5.1} {y-9.2}H{cx+5.1}"/><path class="h" d="{hatch(cx+2, y-.6, cx+3.2, y-8.6, 4, .62)}"/>'

def stopwatch(cx, y, A, L):   # 15 minutes: the time limit of the task
    r = 10.6; cy = y - r; ex, ey = pt(cx, cy, r-2.3, 90)
    g = f'<rect class="c" x="{cx-1.3}" y="{cy-r-2.2}" width="2.6" height="2.6" fill="{P}"/><rect class="c" x="{cx-2.5}" y="{cy-r-4.4}" width="5" height="2.4" rx=".7" fill="{A}"/><g transform="rotate(42 {cx} {cy})"><rect class="c" x="{cx-1.1}" y="{cy-r-1.7}" width="2.2" height="2.2" rx=".4" fill="{L}"/></g>'
    g += f'<circle class="c" cx="{cx}" cy="{cy}" r="{r}" fill="{L}"/><circle class="c" cx="{cx}" cy="{cy}" r="{r-1.5}" fill="{P}"/><path d="M{cx} {cy}V{cy-r+2.3}A{r-2.3} {r-2.3} 0 0 1 {ex:.2f} {ey:.2f}Z" fill="{A}" fill-opacity=".9" class="f"/>'
    g += f'<path class="f" d="{tick(cx, cy, r-2.7, r-1.8, range(0, 360, 30))}"/><path class="h" d="{tick(cx, cy, r-2.2, r-1.8, range(0, 360, 6))}"/><path d="M{cx-1.6} {cy}H{ex-.8:.2f}" stroke-width=".55"/><circle cx="{cx}" cy="{cy}" r=".8" fill="{N}"/>'
    return g + T(cx, cy+5.6, 3.1, '15 min', 's', 'font-weight:700')

def bell(cx, y, A, L):
    return (f'<path class="c" fill="{L}" d="M{cx-10.4} {y}v-1.6q0 -.9 .9 -.9h19q.9 0 .9 .9V{y}Z"/><path class="c" fill="{A}" d="M{cx-8.8} {y-2.5}Q{cx-8.6} {y-12} {cx} {y-12}Q{cx+8.6} {y-12} {cx+8.8} {y-2.5}Z"/>'
            f'<path d="M{cx-6.4} {y-5.4}Q{cx-5.6} {y-9.4} {cx-2} {y-10.4}" stroke="#fff" stroke-width=".5"/><path class="c" fill="{P}" d="M{cx-1} {y-12}v-1.9h2v1.9Z"/><path class="c" fill="{N}" d="M{cx-2.3} {y-13.9}q0 -1.7 2.3 -1.7t2.3 1.7Z"/>'
            f'<path class="f" d="{tick(cx, y-6, 12.2, 14.8, (-62, -46, -30, 30, 46, 62))}"/>')

def clipboard(cx, y, A, L):
    t = y - 25
    g = f'<g transform="rotate(-3 {cx} {y})"><rect class="c" x="{cx-9.4}" y="{t}" width="18.8" height="24.9" rx="1.2" fill="{A}"/><rect class="c" x="{cx-7.9}" y="{t+2}" width="15.8" height="21.4" fill="{P}"/><path class="c" fill="{L}" d="M{cx-4} {t+2.8}v-2.2q0 -.6 .6 -.6h1.7q.3 -1.8 1.7 -1.8t1.7 1.8h1.7q.6 0 .6 .6v2.2Z"/>'
    for i in range(4):
        yy = t+5.6+i*4.3
        g += f'<rect class="f" x="{cx-6.2}" y="{yy}" width="2.4" height="2.4" rx=".3" fill="{P}"/><path class="f" d="M{cx-2.2} {yy+.7}h{(7.6, 6.2, 8, 5.4)[i]}M{cx-2.2} {yy+1.9}h{(5, 7.4, 4.2, 6.6)[i]}" stroke-opacity=".55"/>'
        if i < 3: g += f'<path d="M{cx-5.8} {yy+1.1}l.9 1l1.9 -2.7" stroke="{W}" stroke-width=".5"/>'
    return g + '</g>'

def walnut(cx, y, A, L):   # "in a nutshell": open half (kernel) in front of a whole one
    K, D = '#c9a27a', '#f0e0c9'
    sh = 'M-9.6 0C-8.6 -3.2 -5.6 -6.7 0 -6.7C5.6 -6.7 8.4 -3.4 9.8 0C8.4 3.4 5.6 6.7 0 6.7C-5.6 6.7 -8.6 3.2 -9.6 0Z'
    whole = (f'<g transform="translate({cx+5.6} {y-9.4}) rotate(-32) scale(.98)"><path class="c" fill="{K}" d="{sh}"/><path class="c" d="M-9.6 0C-5 -1.5 4.6 -1.5 9.8 0"/>'
             '<path class="f" d="M-9.3 .6C-5 -.6 4.6 -.6 9.4 .7"/><path class="f" d="M-6.4 -2.6q2 -1.7 4 -1.3t3 -1.2M-1.4 -2.4q2.2 .4 3.6 -.7t3.8 .3M-3 -5q1.6 -.5 2.8 0M3 -4.9q1.7 .2 2.6 1.2M-6.8 2.2q2 1.5 4.2 1.1t3.4 .9M.8 2q2.2 -.2 3.6 .6t3 -.5M-3.4 4.8q1.8 .7 3.4 .3M3.4 4.5q1.2 0 2 -.8"/></g>')
    lobe = 'M-7.4 -.5C-7.3 -2.4 -5.7 -3.3 -4.6 -3C-3.9 -4.8 -1.7 -5 -.8 -3.9C.2 -5.2 2.6 -4.9 3 -3.4C4.7 -3.8 6.6 -2.4 7.2 -.5Z'
    half = (f'<g transform="translate({cx-3.4} {y-6.6}) rotate(8)"><path class="c" fill="{K}" d="{sh}"/><path class="c" fill="{P}" transform="scale(.86 .82)" d="{sh}"/>'
            + ''.join(f'<g transform="scale(1 {k}) translate(0 -.15)"><path class="c" fill="{D}" d="{lobe}"/><path class="f" d="M-4.6 -3q.3 1 -.5 1.6M-.8 -3.9q.6 1.1 -.2 2.2M3 -3.4q-.4 1 .4 1.9M-3.2 -2.4q.8 -.3 1.1 .5M1.2 -2.6q.8 -.2 1 .7M5 -2q.6 .1 .7 .8"/></g>' for k in (1, -1))
            + '<path class="f" d="M-8 0H8.2"/></g>')
    return whole + half

COL = {10: (W, S), 11: ('#1e5cab', '#dfe9f7'), 12: ('#e0a019', '#fff1cf'), 13: ('#dd6a2a', '#fdeadb'), 14: (N, '#d5dfee'), 15: ('#1f86c9', '#e3f1fb'), 16: ('#b5332e', '#fbeae4'), 17: ('#5f6f86', '#e9edf2')}

def scene(num, y):
    c = COL[num]
    if num == 10: return f'{ground(152.9, 156.6, y)}{ground(166.4, 170.6, y)}{cards(y)}{cup(161.6, y)}{badge(184.6)}'
    if num == 11: return ground(181, 183.6, y) + calendar(161, y, *c) + bigben(189.4, y, *c)
    if num == 12: return ground(135, 140, y) + lectern(127.5, y, *c) + wallclock(148.5, 22.5, 8.4, *c) + ground(172, 175.4, y) + espresso(165.6, y, *c) + croissant(185.4, y, *c)
    if num == 13: return bubbles(*c)
    if num == 14: return headphones(142, y, *c) + ground(188, 192.6, y) + mic(181, y, *c)
    if num == 15: return laptop(147, y, *c) + ground(191, 194.6, y) + penpot(185, y, *c)
    if num == 16: return ground(151, 156, y) + stopwatch(143.5, y, *c) + ground(189.6, 194, y) + bell(179, y, *c)
    if num == 17: return ground(163, 167, y) + clipboard(153, y, *c) + ground(191.4, 194.6, y) + walnut(180.6, y, *c)

def html(num, rule):
    if num not in COL: return ''
    return (f'<svg class="il" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 297" fill="none" stroke="{N}" stroke-linecap="round" stroke-linejoin="round" '
            'style="position:absolute;left:0;top:0;width:210mm;height:297mm;z-index:2;pointer-events:none">'
            f"<style>.il .c{{stroke-width:.3}}.il .f{{stroke-width:.2}}.il .h{{stroke-width:.13}}.il text{{stroke:none;fill:{N};font-family:'Source Serif 4',serif}}.il text.s{{font-family:Inter,sans-serif;font-weight:500}}</style>"
            f'{scene(num, rule + .25)}</svg>')
