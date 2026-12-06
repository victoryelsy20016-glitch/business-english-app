import sys, json, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import doc, PHOTOS
from render import render
OUT = sys.argv[2] if len(sys.argv) > 2 else '/tmp/out'
mods = sys.argv[1].split(',')
pages = []
for m in mods:
    mod = importlib.import_module(m)
    for num, fn, lab in mod.PAGES:
        pages.append((f'p{num:03d}', doc(fn())))
spots = render(pages, OUT)
json.dump(spots, open(os.path.join(OUT, 'spots.json'), 'w'), indent=1)
print(json.dumps(spots))
