# -*- coding: utf-8 -*-
"""Makes the pictures and the pieces of Nobody Noticed and puts them where the portal serves them from:
../../../public/games/nobody-noticed-art/<key>.webp, and for each picture a small one for the wall (<key>-s.webp).

    pip install playwright
    python3 art/render.py                 # all of them (about four minutes)
    python3 art/render.py lemons palm     # only these

They are drawn in a browser page (make.html) from scenes-*.js and pieces.js. With no Chromium of Playwright's own at
hand, CHROME=/usr/bin/google-chrome names one. After a picture changes, run tools/measure.py too."""
import base64, functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.normpath(os.path.join(ROOT, '..', '..', 'public', 'games', 'nobody-noticed-art'))

def serve(root):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=root)); threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_address[1]

def browser(p):
    return p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox'])

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); port = serve(ROOT); total = 0
    with sync_playwright() as p:
        b = browser(p); pg = b.new_page(); pg.on('pageerror', lambda e: print('page error:', e)); pg.goto(f'http://127.0.0.1:{port}/art/make.html')
        scenes, pieces = pg.evaluate('[Object.keys(SCENES), Object.keys(PIECES)]'); want = sys.argv[1:] or scenes + pieces
        for k in want:
            jobs = [(k, "k => { window.C = make(k); return C.toDataURL('image/webp', .8); }"), (k + '-s', "k => sized(C, Math.round(SCENES[k].w * .42), Math.round(SCENES[k].h * .42)).toDataURL('image/webp', .84)")] if k in scenes else [(k, "k => piece(k, k === 'stone' ? 'plain' : '').toDataURL('image/webp', .86)")]
            for name, js in jobs:
                raw = base64.b64decode(pg.evaluate(js, k).split(',')[1]); total += len(raw)
                with open(os.path.join(OUT, name + '.webp'), 'wb') as f: f.write(raw)
                print(f'{name}.webp {len(raw) // 1024} KB', flush=True)
        b.close()
    print(f'{total // 1024} KB in all')
