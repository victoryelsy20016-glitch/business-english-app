"""Render HTML pages to JPG (1281 x 1813, like the rest of the book) and measure the app hotspots."""
import os, subprocess, tempfile, json
from playwright.sync_api import sync_playwright

CHROME = '/usr/bin/google-chrome'

def render(pages, outdir, dpi=155):
    """pages: list of (filename_without_ext, full_html). Returns {name: [hotspots]}."""
    os.makedirs(outdir, exist_ok=True)
    spots = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 794, 'height': 1123})
        for name, html in pages:
            tmp = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, dir='/tmp'); tmp.write(html); tmp.close()
            pg.goto('file://' + tmp.name); pg.wait_for_load_state('networkidle')
            pg.evaluate('document.fonts.ready')
            spots[name] = pg.evaluate('''() => {
              const P = document.querySelector('.page').getBoundingClientRect(); const out = [];
              document.querySelectorAll('[data-ex],[data-audio]').forEach(el => {
                const n = el.querySelector(':scope > .n') || el; const r = n.getBoundingClientRect();
                const x = (r.left + r.width/2 - P.left) / P.width * 100, y = (r.top + r.height/2 - P.top) / P.height * 100;
                const right = x > 50;
                if (el.dataset.audio) out.push({x: right ? 96.4 : 3.6, y: +y.toFixed(1), audio: el.dataset.audio, ...(el.dataset.lex ? {lex: el.dataset.lex} : {})});
                if (el.dataset.ex) out.push({x: right ? 96.4 : 3.6, y: +(y + (el.dataset.audio ? 4.6 : 0)).toFixed(1), ex: el.dataset.ex});
              }); return out; }''')
            pdf = tmp.name[:-5] + '.pdf'
            pg.pdf(path=pdf, width='210mm', height='297mm', print_background=True, prefer_css_page_size=True)
            subprocess.run(['pdftoppm', '-r', str(dpi), '-jpeg', '-jpegopt', 'quality=88', '-singlefile', pdf, os.path.join(outdir, name)], check=True)
            os.unlink(tmp.name); os.unlink(pdf)
        b.close()
    return spots

def pdf(html, path):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
        pg = b.new_page()
        tmp = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, dir='/tmp'); tmp.write(html); tmp.close()
        pg.goto('file://' + tmp.name); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready')
        pg.pdf(path=path, width='210mm', height='297mm', print_background=True, prefer_css_page_size=True)
        b.close(); os.unlink(tmp.name)
