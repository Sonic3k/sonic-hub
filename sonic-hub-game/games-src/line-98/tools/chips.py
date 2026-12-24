"""The small pictures of the looks, for their buttons: one ball of each on its own board, taken from the game itself.
  python3 tools/chips.py        writes game/chips/<look>.webp, which are kept in the repo. Run it again when a look has changed."""
import os, subprocess
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '..', 'game', 'chips'); page_file = '/tmp/line98-lab.html'; S = 112
subprocess.run(['node', os.path.join(here, '..', 'game', 'build.js'), '--out', page_file, '--api', ''], check=True, stdout=subprocess.DEVNULL)
WHICH = {'glass': (4, .14), 'billiards': (2, .2), 'stone': (3, .16), 'ink': (0, .16), 'wool': (1, .16), 'planets': (2, .2), 'neon': (5, .3), '98': (0, .1)}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1700, 'height': 1140}, device_scale_factor=2); pg.on('pageerror', lambda e: print('error:', e)); pg.goto('file://' + page_file + '?lab&seed=5')
    pg.evaluate("async () => { document.querySelector('#page input').value = 'Sonic'; document.querySelector('#page form').requestSubmit(); await Lab.pass(900); await document.fonts.load('700 96px \"Line Pool\"', '1'); await new Promise(r => setTimeout(r, 300)); }")
    for look, (c, day) in WHICH.items():
        box = pg.evaluate("""async ([look, c, day]) => { const L = Lab; if (L.Scene.look.key !== look) { L.App.change(look, 100, 100); await L.pass(1300); } const rows = Array(9).fill('.........'); rows[4] = '....' + c + '....'; L.game(rows, { next: [[0, 0], [1, 1], [2, 2]] }); await L.pass(1200, 40);
          const b = L.Cast.at[40]; b.seed = .37; if (look === 'billiards') { b.q = [.13, -.10, .06, .98]; } if (look === 'glass') b.q = [.35, .2, .4, .82]; L.Play.lit = null; L.Scene.day = day; L.Scene.time = 3; L.draw(); const [x, y] = L.View.toWindow(4.5, 4.5); return [x, y, L.View.cell]; }""", [look, c, day])
        f = '/tmp/_chip.png'; pg.screenshot(path=f); im = Image.open(f).convert('RGB'); x, y, cell = [v * 2 for v in box]; r = cell * (.5 if look == '98' else .56 if look == 'planets' else .485); im = im.crop((round(x - r), round(y - r), round(x + r), round(y + r))).resize((S, S), Image.LANCZOS).convert('RGBA')
        m = Image.new('L', (S * 4, S * 4), 0); d = ImageDraw.Draw(m); (d.rectangle if look == '98' else d.ellipse)((0, 0, S * 4 - 1, S * 4 - 1), fill=255); im.putalpha(m.resize((S, S), Image.LANCZOS)); im.save(os.path.join(out, look + '.webp'), quality=90, method=6)
    b.close()
sheet = Image.new('RGB', (S * len(WHICH) + 40, S + 20), '#8fa39b')
for i, k in enumerate(WHICH): im = Image.open(os.path.join(out, k + '.webp')).convert('RGBA'); sheet.paste(im, (10 + i * (S + 3), 10), im); print(k, os.path.getsize(os.path.join(out, k + '.webp')))
sheet.save('/tmp/chips.png')
