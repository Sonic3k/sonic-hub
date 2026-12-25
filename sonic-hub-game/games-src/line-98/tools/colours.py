"""Can the seven colours be told apart, in every look and at every hour?  python3 tools/colours.py [looks]
Seven balls in a row are drawn and the colour of each taken; what is printed is how far apart the two nearest are (CIEDE2000; about 2 is the
least an eye can tell side by side, 20 and more cannot be mistaken), as most people see them and as they look to someone who does not tell red from green."""
import os, subprocess, sys
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
here = os.path.dirname(os.path.abspath(__file__)); page_file = '/tmp/line98-lab.html'; NAMES = ['red', 'orange', 'yellow', 'green', 'blue', 'violet', 'pale']
subprocess.run(['node', os.path.join(here, '..', 'game', 'build.js'), '--out', page_file, '--api', ''], check=True, stdout=subprocess.DEVNULL)
lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def lab(rgb): m = np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]]); x = m @ rgb / np.array([.95047, 1, 1.08883]); f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116); return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])
def deutan(rgb): return np.clip(np.array([[.367322, .860646, -.227968], [.280085, .672501, .047413], [-.011820, .042940, .968881]]) @ rgb, 0, 1)       # Machado, Oliveira and Fernandes (2009), all the way
def far(a, b):
    L1, a1, b1 = a; L2, a2, b2 = b; C = (np.hypot(a1, b1) + np.hypot(a2, b2)) / 2; G = .5 * (1 - np.sqrt(C ** 7 / (C ** 7 + 25 ** 7))); a1 *= 1 + G; a2 *= 1 + G; C1, C2 = np.hypot(a1, b1), np.hypot(a2, b2); h1, h2 = np.degrees(np.arctan2(b1, a1)) % 360, np.degrees(np.arctan2(b2, a2)) % 360
    dh = 0 if C1 * C2 == 0 else (h2 - h1 + 180) % 360 - 180; dH = 2 * np.sqrt(C1 * C2) * np.sin(np.radians(dh / 2)); L, C = (L1 + L2) / 2, (C1 + C2) / 2; h = (h1 + dh / 2) % 360
    T = 1 - .17 * np.cos(np.radians(h - 30)) + .24 * np.cos(np.radians(2 * h)) + .32 * np.cos(np.radians(3 * h + 6)) - .20 * np.cos(np.radians(4 * h - 63)); SL = 1 + .015 * (L - 50) ** 2 / np.sqrt(20 + (L - 50) ** 2); SC, SH = 1 + .045 * C, 1 + .015 * C * T
    R = -2 * np.sqrt(C ** 7 / (C ** 7 + 25 ** 7)) * np.sin(np.radians(60 * np.exp(-((h - 275) / 25) ** 2))); x, y, z = (L2 - L1) / SL, (C2 - C1) / SC, dH / SH; return float(np.sqrt(x * x + y * y + z * z + R * y * z))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); pg = b.new_page(viewport={'width': 1280, 'height': 800}); pg.goto('file://' + page_file + '?lab&seed=5')
    pg.evaluate("async () => { document.querySelector('#page input').value = 'Sonic'; document.querySelector('#page form').requestSubmit(); await Lab.pass(900); }"); looks = sys.argv[1].split(',') if len(sys.argv) > 1 else pg.evaluate('() => Lab.LOOKS.map(l => l.key)')
    for look in looks:
        out = []
        for day in (0, .14, .3, .47, .7):
            box = pg.evaluate("""async ([look, day]) => { const L = Lab; if (L.Scene.look.key !== look) { L.App.change(look, 9, 9); await L.pass(1300); } const rows = Array(9).fill('.........'); rows[2] = '.0.1.2.3.'; rows[4] = '.4.5.6...'; L.game(rows, { next: [[0, 0], [1, 1], [2, 2]] }); await L.pass(1200, 40); L.Play.lit = null; L.Scene.day = day; L.draw(); return [L.View.x, L.View.y, L.View.cell]; }""", [look, day])
            pg.screenshot(path='/tmp/_c.png'); im = np.asarray(Image.open('/tmp/_c.png').convert('RGB')) / 255; x, y, c = box; got = []
            for i in range(7): u, v = [(1, 2), (3, 2), (5, 2), (7, 2), (1, 4), (3, 4), (5, 4)][i]; cx, cy, r = x + (u + .5) * c, y + (v + .5) * c, c * .33; Y, X = np.mgrid[0:im.shape[0], 0:im.shape[1]]; q = np.hypot(X - cx, Y - cy); m = (q < r) & (q > c * .24 if look == 'neon' else q >= 0); got.append(lin(im[m]).mean(0))
            for see, name in ((lambda v: v, ''), (deutan, 'no red-green ')): d = [(far(lab(see(got[i])), lab(see(got[j]))), NAMES[i] + '/' + NAMES[j]) for i in range(7) for j in range(i)]; out.append((name, day, *min(d)))
        print(look.ljust(10), ' '.join(f'{day}: {v:.0f} {w}' for n, day, v, w in out if not n)); print(' ' * 10, 'without red-green', ' '.join(f'{day}: {v:.0f} {w}' for n, day, v, w in out if n))
    b.close()
