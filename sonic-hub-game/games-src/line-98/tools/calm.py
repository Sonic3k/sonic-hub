"""Is the board easy on the eyes?  python3 tools/calm.py [looks]

A game is played for hours, so what happens at every move has to stay where it happens. In every look, at three hours, a ball is picked, the way to a square is
pointed at, the ball is put back, nothing is done for a while, and the ball is moved. All the time the board is compared with what it was: outside the ball and its way (and
the squares where new balls come up) no more than one dot in two hundred may change by an amount that can be seen."""
import io, os, subprocess, sys
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
here = os.path.dirname(os.path.abspath(__file__)); page_file = '/tmp/line98-calm.html'; SEEN, MOST = 9, .5
subprocess.run(['node', os.path.join(here, '..', 'game', 'build.js'), '--out', page_file, '--api', ''], check=True, stdout=subprocess.DEVNULL); bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); pg = b.new_page(viewport={'width': 900, 'height': 600}); pg.goto('file://' + page_file + '?lab&seed=5')
    pg.evaluate("async () => { document.querySelector('#page input').value = 'Sonic'; document.querySelector('#page form').requestSubmit(); await Lab.pass(900); }")
    for look in (sys.argv[1].split(',') if len(sys.argv) > 1 else pg.evaluate('() => Lab.LOOKS.map(l => l.key)')):
        for day in (.14, .47, .72):
            x, y, c, at, to, way, coming = pg.evaluate("""async ([look, day]) => { const L = Lab; if (L.Scene.look.key !== look) { L.App.change(look, 9, 9); while (!L.Scene.coming && L.Scene.look.key !== look) await new Promise(r => setTimeout(r, 20)); await L.pass(1300); }
              const g = L.band(60); L.game(L.some(26, 5), { score: g.score, pieces: g.pieces }); await L.pass(1500, 40); L.Play.lit = null; L.Scene.day = day; L.draw(); const s = L.Play.s; let best = [0, 0, []]; for (let f = 0; f < 81; f++) if (s.board[f] >= 0 && f % 9 > 1 && f % 9 < 7) for (const t of L.Lines.reach(s, f)) { const w = L.Lines.path(s, f, t); if (w.length > best[2].length) best = [f, t, w]; } return [L.View.x, L.View.y, L.View.cell, ...best, s.next.map(n => n.at)]; }""", [look, day])
            shot = lambda: np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert('RGB')).astype(int); was = shot(); Y, X = np.mgrid[0:was.shape[0], 0:was.shape[1]]; mid = lambda i: (x + (i % 9 + .5) * c, y + (i // 9 + .5) * c); near = lambda i, r: np.hypot(X - mid(i)[0], Y - mid(i)[1]) < r * c; board = (X > x) & (X < x + 9 * c) & (Y > y) & (Y < y + 9 * c) & ~near(at, 2.1); marks = np.zeros_like(board)
            for i in way: marks |= near(i, .56)
            out = {}
            for what, do, where in (('picked', 'L.Play.pick(at)', board), ('pointed at', 'L.Play.aim(to)', board & ~marks), ('put back', 'L.Play.unpick()', board & ~marks), ('left alone', '0', board)):
                pg.evaluate('([at, to]) => { const L = Lab; ' + do + '; }', [at, to]); most = 0
                for _ in range(9): pg.evaluate('() => Lab.pass(90, 30)'); most = max(most, 100 * float(((np.abs(shot() - was).max(2) > SEEN) & where).sum()) / where.sum())
                out[what] = most; bad += most > MOST
            pg.evaluate('([at, to]) => { const L = Lab; L.had = L.Play.s.board.slice(); L.Play.pick(at); L.Play.go(to); }', [at, to]); shots = []
            for _ in range(14): pg.evaluate('() => Lab.pass(90, 30)'); shots.append(shot())
            rest = board.copy()
            for i in way + coming + pg.evaluate('() => { const s = Lab.Play.s; return [...s.next.map(n => n.at), ...s.board.map((c, i) => c === Lab.had[i] ? -1 : i).filter(i => i >= 0)]; }'): rest &= ~near(i, 2.1)
            out['moved'] = max(100 * float(((np.abs(s - was).max(2) > SEEN) & rest).sum()) / max(1, rest.sum()) for s in shots); bad += out['moved'] > MOST
            print(look.ljust(10), str(day).ljust(5), '  '.join(f"{k}: {v:.2f}%{' TOO MUCH' if v > MOST else ''}" for k, v in out.items()))
    b.close()
print('calm' if not bad else f'{bad} times too much'); raise SystemExit(bool(bad))
