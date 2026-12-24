"""A run of pictures of something moving, side by side:

  python3 tools/strip.py glass --js "Play.pick(3); Play.go(40)" --every 80 --shots 12 [--crop x,y,w,h] [--rows "9 rows of 9"] [--cols 4] --out /tmp/s.jpg"""
import argparse, os, subprocess
from PIL import Image
from playwright.sync_api import sync_playwright
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument('look'); ap.add_argument('--js', default=''); ap.add_argument('--every', type=int, default=80); ap.add_argument('--shots', type=int, default=12); ap.add_argument('--cols', type=int, default=4); ap.add_argument('--crop'); ap.add_argument('--size', default='1280x800'); ap.add_argument('--dpr', type=float, default=1); ap.add_argument('--rows'); ap.add_argument('--points', type=int, default=60); ap.add_argument('--day', default=''); ap.add_argument('--out', default='/tmp/strip.jpg'); ap.add_argument('--scale', type=float, default=1); ap.add_argument('--touch', action='store_true'); ap.add_argument('--start', type=int, default=0)
a = ap.parse_args(); here = os.path.dirname(os.path.abspath(__file__)); page_file = '/tmp/line98-lab.html'
subprocess.run(['node', os.path.join(here, '..', 'game', 'build.js'), '--out', page_file, '--api', ''], check=True, stdout=subprocess.DEVNULL)
ROWS = (a.rows or '......... .3....... ..5..0... ......... .1111.... ...2..1.. .4....... ......6.. .........').split()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    w, h = map(int, a.size.split('x')); c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=a.dpr, has_touch=a.touch, is_mobile=a.touch); pg = c.new_page(); pg.on('console', lambda m: 'GL Driver' in m.text or 'Failed to load' in m.text or print('console:', m.text)); pg.on('pageerror', lambda e: print('error:', e))
    pg.goto('file://' + page_file + '?lab&seed=5'); pg.evaluate("""async o => { const L = Lab; document.querySelector('#page input').value = 'Sonic'; document.querySelector('#page form').requestSubmit(); await L.pass(900); if (L.Scene.look.key !== o.look) { L.App.change(o.look, 100, 100); await L.pass(1300); }
      const b = L.band(o.points); L.game(o.rows, { score: b.score, pieces: b.pieces, next: [[2, 0], [5, 8], [0, 80]] }); await L.pass(1300, 40); if (o.day !== '') { L.Play.lit = null; L.Scene.day = +o.day; } L.draw(); }""", {'look': a.look, 'rows': ROWS, 'points': a.points, 'day': a.day})
    r = pg.evaluate('async () => { const L = Lab, { App, Play, Scene, Cast, Clock, View, Band, Page, Keep, Lines } = L; ' + a.js + ' }'); r is not None and print('->', r)
    if a.start: pg.evaluate('ms => Lab.pass(ms)', a.start)
    shots = []
    for i in range(a.shots):
        if i: pg.evaluate('ms => Lab.pass(ms)', a.every)
        f = '/tmp/_strip.png'; pg.screenshot(path=f); im = Image.open(f).convert('RGB')
        if a.crop: x, y, cw, ch = [int(float(v) * a.dpr) for v in a.crop.split(',')]; im = im.crop((x, y, x + cw, y + ch))
        if a.scale != 1: im = im.resize((int(im.width * a.scale), int(im.height * a.scale)), Image.LANCZOS)
        shots.append(im)
    b.close()
W, H = shots[0].size; n = a.cols; sheet = Image.new('RGB', (W * n, H * ((len(shots) + n - 1) // n)))
for i, s in enumerate(shots): sheet.paste(s, ((i % n) * W, (i // n) * H))
sheet.save(a.out, quality=88); print(a.out, sheet.size)
