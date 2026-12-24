"""Plays the game as hands would, at the speed it runs at, and holds it to its own rules:

  python3 tools/play.py [--moves 120] [--looks glass,ink] [--touch] [--fast] [--badly] [--undo .3] [--seed 2]

Balls are tapped and drawn, some to squares they cannot get to, moves are made while the last is still being shown, moves
are taken back, looks are changed and the board is turned over in the middle. When all is still, every ball must be seen
where the rules have it, the points written must be the points made, and the band must be as long as they are."""
import argparse, os, random, subprocess
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(); ap.add_argument('--moves', type=int, default=120); ap.add_argument('--looks', default=''); ap.add_argument('--touch', action='store_true'); ap.add_argument('--seed', type=int, default=1); ap.add_argument('--fast', action='store_true'); ap.add_argument('--badly', action='store_true'); ap.add_argument('--undo', type=float, default=.06); ap.add_argument('--size', default='900x600')
a = ap.parse_args(); here = os.path.dirname(os.path.abspath(__file__)); page_file = '/tmp/line98-play.html'; random.seed(a.seed); bad = []
subprocess.run(['node', os.path.join(here, '..', 'game', 'build.js'), '--out', page_file, '--api', ''], check=True, stdout=subprocess.DEVNULL)
STATE = """() => { const L = Lab, s = L.Play.s, seen = L.Cast.at.map(b => b ? b.c : -1), sum = L.Band.points; return { board: s.board, seen, score: s.score, moves: s.moves, over: s.over, shown: +document.querySelector('#score').textContent, band: sum, waiting: L.Play.waiting, busy: L.Clock.busy, loose: L.Cast.loose.size, trails: L.Band.trails.size, off: L.Cast.at.map((b, i) => b && (Math.abs(b.pull[0]) + Math.abs(b.pull[1]) > .35 && L.Play.picked !== i || Math.abs(b.x + b.dx - i % 9 - .5) + Math.abs(b.y + b.dy - Math.floor(i / 9) - .5) > .01 || (Math.abs(b.r * b.s - .4) > .01 || b.z > .01) && L.Play.picked !== i || b.fade < 1 || b.fx > 0) ? i : -1).filter(i => i >= 0), small: L.Cast.small.map(b => b && [b.c, Math.floor(b.y) * 9 + Math.floor(b.x)]), next: s.next.map(n => [n.c, n.at]), marked: s.shown, page: L.Page.open, picked: L.Play.picked, hurry: L.Clock.hurry, saved: L.Keep.d.game && L.Keep.d.game.s, back: !!s.back }; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    w, h = map(int, a.size.split('x')); c = b.new_context(viewport={'width': w, 'height': h}, has_touch=a.touch); pg = c.new_page(); pg.on('pageerror', lambda e: bad.append('error: ' + str(e))); pg.on('console', lambda m: m.type == 'error' and 'Failed to load' not in m.text and bad.append('console: ' + m.text))
    pg.goto('file://' + page_file + '?lab=live'); pg.fill('#page input', 'Sonic'); pg.click('#page .go'); pg.wait_for_function('() => !Lab.Page.open && !Lab.Clock.busy')
    at = lambda i: pg.evaluate('i => Lab.View.toWindow(i % 9 + .5, Math.floor(i / 9) + .5)', i)
    def press(i): x, y = at(i); (pg.touchscreen.tap(x, y) if a.touch else pg.mouse.click(x, y))
    def draw(i, j): x, y = at(i); u, v = at(j); pg.mouse.move(x, y); pg.mouse.down(); pg.mouse.move((x + u) / 2, (y + v) / 2, steps=3); pg.mouse.move(u, v, steps=3); pg.mouse.up()
    def still(): pg.wait_for_function('() => !Lab.Clock.busy && !Lab.Play.waiting && !Lab.Cast.bits.length', timeout=60000)
    def check(what):
        still(); s = pg.evaluate(STATE)
        for ok, say in [(s['over'] or s['board'] == s['seen'], 'a ball is not where the rules have it'), (not s['off'], f"balls not at rest: {s['off']} " + str(pg.evaluate('l => l.map(i => { const b = Lab.Cast.at[i]; return b && [b.x + b.dx - i % 9 - .5, b.y + b.dy - Math.floor(i / 9) - .5, b.z, b.r, b.s, b.fade, b.fx, b.pull, b.busy].map(v => typeof v === "number" ? +v.toFixed(3) : v); })', s['off'][:3]))), (s['score'] == s['shown'], f"points {s['score']} but {s['shown']} is written"), (s['band'] == s['score'], f"the band says {s['band']}, the points are {s['score']}"), (not s['loose'] and not s['trails'], 'something was left flying'), (s['hurry'] == 1, 'still hurried'), (s['over'] or s['small'] == (s['next'] if s['marked'] else [None] * 3), f"the three to come: {s['small']} for {s['next']}"), (s['over'] or s['saved'] == s['score'], 'what is saved is not the game')]:
            if not ok: bad.append(f'{what}: {say}')
        return s
    looks = [l for l in a.looks.split(',') if l] or pg.evaluate('() => Lab.LOOKS.map(l => l.key)'); done = games = 0
    while done < a.moves and len(bad) < 8:
        s = pg.evaluate(STATE)
        if s['over']:
            pg.wait_for_function("() => Lab.Page.open === 'over'", timeout=60000); pg.click('#page [data-again]'); pg.wait_for_function('() => !Lab.Page.open && !Lab.Play.s.over && !Lab.Play.starting', timeout=60000); games += 1; check('after a new game'); continue
        balls = [i for i in range(81) if s['board'][i] >= 0]; free = [i for i in range(81) if s['board'][i] < 0]; best = pg.evaluate("""badly => { const L = Lab, s = L.Play.s, rate = (b, at) => { const c = b[at], x = at % 9, y = Math.floor(at / 9); let m = 0; for (const [u, v] of [[1, 0], [0, 1], [1, 1], [1, -1]]) { let n = 1; for (const k of [1, -1]) for (let i = 1; i < 9; i++) { const p = x + u * i * k, q = y + v * i * k; if (p < 0 || q < 0 || p > 8 || q > 8 || b[q * 9 + p] !== c) break; n++; } m += n * n; } return m; };
          let top = null; for (let f = 0; f < 81; f++) if (s.board[f] >= 0) for (const t of L.Lines.reach(s, f)) { const b = s.board.slice(), was = rate(b, f); b[t] = b[f]; b[f] = -1; const v = badly ? Math.random() : rate(b, t) - was + Math.random(); if (!top || v > top[2]) top = [f, t, v]; } return top; }""", a.badly)
        roll = random.random(); done += 1; did = 'nothing'
        if roll < .06: did = 'wherever'; press(random.choice(balls)); press(random.choice(free))                    # wherever: perhaps it cannot get there
        elif random.random() < a.undo and s['back']: did = 'undo'; pg.click('[data-act=undo]')
        elif roll < .19:                                                                                         # another look: with nothing in hand, with a ball picked, or with one on its way
            did = random.choice(['look', 'look with a ball picked', 'look on the way']); look = f'#looks [data-look="{random.choice(looks)}"]'
            if did == 'look with a ball picked': press(balls[0]) if s['picked'] < 0 else None
            if did == 'look on the way' and best: press(best[0]); press(best[1])
            pg.click(look)
            if did != 'look' and random.random() < .6: pg.wait_for_function('() => !Lab.Scene.coming', timeout=60000)
            if did == 'look with a ball picked' and best and random.random() < .5: press(best[0]); press(best[1])
        elif roll < .22: did = 'games'; pg.click('[data-act=games]'); pg.wait_for_timeout(200); pg.wait_for_function('() => Lab.Page.open === "games" && !Lab.Page.moving'); pg.click('#page .go'); pg.wait_for_function('() => !Lab.Page.open && !Lab.Page.moving')
        elif best and roll < .5 and not a.touch: did = 'drawn'; draw(best[0], best[1])
        elif best: did = 'tapped'; press(best[0]); press(best[1])
        if not a.fast or random.random() < .15: check(f'after {done} ({did}; {sum(c < 0 for c in s["board"])} were free)')
    s = check('at the end'); print(f"{done} turns, {games} games ended, {s['score']} points, {s['moves']} moves in this one, look {pg.evaluate('() => Lab.Scene.look.key')}"); b.close()
for x in bad: print('BAD', x)
print('all as it should be' if not bad else f'{len(bad)} things wrong'); raise SystemExit(bool(bad))
