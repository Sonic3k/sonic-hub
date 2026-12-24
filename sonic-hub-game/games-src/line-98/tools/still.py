"""Pictures of the game, one at a time, for judging it.

  python3 tools/still.py glass --day .14 --size 1280x800 --out /tmp/a.jpg [--crop x,y,w,h] [--dpr 2] [--balls 34] [--js "..."] [--tail 400]

--js runs in the page once the game stands (Lab is there: see game/src/99-lab.js) and --tail lets that many ms go by after it.
Several days or looks (a,b,c) come out side by side."""
import argparse, os, subprocess, time
from PIL import Image
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(); ap.add_argument('look'); ap.add_argument('--day', default=''); ap.add_argument('--size', default='1280x800'); ap.add_argument('--out', default='/tmp/still.jpg'); ap.add_argument('--crop'); ap.add_argument('--dpr', type=float, default=1)
ap.add_argument('--balls', type=int, default=34); ap.add_argument('--seed', type=int, default=5); ap.add_argument('--points', type=int, default=96); ap.add_argument('--js', default=''); ap.add_argument('--tail', type=int, default=0); ap.add_argument('--touch', action='store_true'); ap.add_argument('--cols', type=int, default=2)
a = ap.parse_args(); here = os.path.dirname(os.path.abspath(__file__)); page_file = '/tmp/line98-lab.html'
subprocess.run(['node', os.path.join(here, '..', 'game', 'build.js'), '--out', page_file, '--api', ''], check=True, stdout=subprocess.DEVNULL)
START = """async o => { const L = Lab; if (!L.Keep.d) { document.querySelector('#page input').value = 'Sonic'; document.querySelector('#page form').requestSubmit(); await L.pass(900); }
  if (L.Scene.look.key !== o.look) { L.App.change(o.look, 100, 100); await L.pass(1300); }
  if (o.balls >= 0) { const b = L.band(o.points); L.game(L.some(o.balls, o.seed), { score: b.score, pieces: b.pieces, next: [[2, 3], [5, 40], [0, 77]].map(([c, at], i) => { const g = L.some(o.balls, o.seed).join(''); while (g[at] !== '.') at = (at + 1) % 81; return [c, at]; }) }); await L.pass(1300, 40); }
  if (o.day !== '') { L.Play.lit = null; L.Scene.day = +o.day; } L.draw(); }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    w, h = map(int, a.size.split('x')); shots = []
    for look in a.look.split(','):
        for day in a.day.split(','):
            c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=a.dpr, has_touch=a.touch, is_mobile=a.touch); pg = c.new_page(); pg.on('console', lambda m: 'GL Driver' in m.text or print('console:', m.text)); pg.on('pageerror', lambda e: print('error:', e))
            pg.goto('file://' + page_file + f'?lab&seed={a.seed}'); t = time.time(); pg.evaluate(START, {'look': look, 'day': day, 'balls': a.balls, 'seed': a.seed, 'points': a.points})
            if a.js: r = pg.evaluate('async () => { const L = Lab, { App, Play, Scene, Cast, Clock, View, Band, Page, Keep } = L; ' + a.js + ' }'); r is not None and print('->', r)
            if a.tail: pg.evaluate('ms => Lab.pass(ms)', a.tail)
            pg.evaluate('() => Lab.draw()'); f = f'/tmp/_still{len(shots)}.png'; pg.screenshot(path=f); shots.append(Image.open(f).convert('RGB')); c.close()
    b.close()
if a.crop: x, y, cw, ch = [int(float(v) * a.dpr) for v in a.crop.split(',')]; shots = [s.crop((x, y, x + cw, y + ch)) for s in shots]
n = min(a.cols, len(shots)); W, H = shots[0].size; sheet = Image.new('RGB', (W * n, H * ((len(shots) + n - 1) // n)))
for i, s in enumerate(shots): sheet.paste(s, ((i % n) * W, (i // n) * H))
sheet.save(a.out, quality=90); print(a.out, sheet.size)
