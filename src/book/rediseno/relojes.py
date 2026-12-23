"""U5, p. 60: pone las agujas a los tres relojes de la foto de Víctor. Uso: python3 relojes.py original.png
São Paulo 10:10 · Rotterdam 15:10 · Seoul 22:10. Los nombres van en r1kit.py (tabla CLOCKS)."""
import sys, math
from PIL import Image, ImageDraw, ImageFilter
SX = 1.052   # the dials came out slightly oval (366 x 385 px): widened until they are round
Z = 2
im = Image.open(sys.argv[1]).convert('RGB')
W, H = round(im.width * SX) * Z, im.height * Z
im = im.resize((W, H), Image.LANCZOS)
R = 172 * Z
A = 4   # supersampling of the hands
def hands(cx, cy, h, m):
    global im
    for ang, ln, back, w0, w1, lift in ((h % 12 * 30 + m / 2, .54, .13, .062, .044, 5), (m * 6, .80, .16, .046, .026, 7)):
        S = int(R * 2.2); lay = Image.new('L', (S * A, S * A), 0); d = ImageDraw.Draw(lay)
        a = math.radians(ang); ux, uy = math.sin(a), -math.cos(a); px, py = -uy, ux; c = S * A / 2; r = R * A
        d.polygon([(c + ux * t * r + px * s * w * r / 2, c + uy * t * r + py * s * w * r / 2) for t, s, w in ((-back, -1, w0), (ln, -1, w1), (ln, 1, w1), (-back, 1, w0))], fill=255)
        lay = lay.resize((S, S), Image.LANCZOS); o = (round(cx - S / 2), round(cy - S / 2))
        sh = lay.filter(ImageFilter.GaussianBlur(3.2 * Z)).point(lambda v: int(v * .34))
        im.paste((60, 56, 52), (o[0] + lift * Z, o[1] + lift * Z), sh)
        im.paste((24, 25, 28), o, lay)
    k = R * .062; cap = Image.new('L', (400, 400), 0); ImageDraw.Draw(cap).ellipse((0, 0, 399, 399), fill=255)
    cap = cap.resize((round(2 * k),) * 2, Image.LANCZOS); im.paste((24, 25, 28), (round(cx - k), round(cy - k)), cap)
for x, h in ((321, 10), (958, 15), (1593.5, 22)):
    hands(x * SX * Z, 312.5 * Z, h, 10)
im.save('foto/u5-relojes.jpg', quality=92)
print(im.size)
