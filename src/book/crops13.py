"""Photos for Units 1–3 and the first pages, cut out of the original page images (pages/pNNN.jpg, 1281 x 1813).
The original photo files were not kept, so the pages were rebuilt around these crops.
Run once: python3 src/book/crops13.py  (writes src/book/img/<slot>.jpg; existing files are kept)."""
import os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
CROPS = {
 # slot: (page, (left, top, right, bottom)) in pixels of the 1281-px page
 'u1-sofia': (8, (106, 316, 506, 738)), 'u1-james': (8, (697, 300, 1157, 754)),
 'u1-mark': (9, (104, 184, 606, 612)), 'u1-kofi': (9, (697, 331, 1133, 764)),
 'u1-reading': (12, (722, 228, 1186, 469)),
 'u1-connected': (15, (95, 309, 1186, 570)),
 'av-leo': (15, (106, 611, 190, 695)), 'av-hana': (15, (481, 611, 565, 695)), 'av-tom': (15, (853, 611, 937, 695)),
 'u1-task': (16, (95, 223, 1186, 400)),
 'u2-office': (18, (100, 390, 596, 1000)), 'u2-team': (19, (104, 168, 668, 648)), 'u2-phone': (19, (742, 254, 1148, 672)),
 'u2-reading': (22, (722, 228, 1186, 468)), 'u2-call-leo': (25, (112, 328, 560, 520)), 'u2-call-hana': (25, (652, 328, 1100, 520)),
 'u2-task': (26, (95, 222, 1186, 402)),
 'u3-hero': (28, (100, 376, 1180, 988)), 'u3-ana': (29, (112, 182, 610, 510)), 'u3-rafael': (29, (680, 268, 1172, 600)),
 'u3-helena': (29, (112, 632, 610, 968)), 'u3-diego': (29, (680, 718, 1172, 968)), 'u3-reading': (32, (722, 228, 1186, 456)),
 'u3-connected': (35, (95, 337, 1186, 686)), 'u3-task': (36, (95, 222, 1186, 424)),
 'r1-culture': (41, (104, 228, 1182, 530)),
 'fm-thumb1': (1, (100, 1648, 444, 1756)), 'fm-thumb2': (1, (468, 1648, 812, 1756)), 'fm-thumb3': (1, (838, 1648, 1180, 1756)),
 'fm-leo': (4, (142, 378, 288, 528)), 'fm-hana': (4, (142, 658, 288, 808)), 'fm-tom': (4, (142, 938, 288, 1088)), 'fm-emma': (4, (142, 1218, 288, 1368)),
}
def run(only=None):
    for slot, (n, box) in CROPS.items():
        if only and slot not in only: continue
        out = os.path.join(HERE, 'img', slot + '.jpg')
        if os.path.exists(out) and not only: continue   # never cut again from a rebuilt page
        Image.open(os.environ.get('ORIG_PAGES', os.path.join(ROOT, 'pages'))+f'/p{n:03d}.jpg').convert('RGB').crop(box).save(out, quality=94)
if __name__ == '__main__':
    run(sys.argv[1:] or None)
