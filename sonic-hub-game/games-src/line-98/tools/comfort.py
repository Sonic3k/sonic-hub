"""Is the game easy to play for hours, and still something to look at?  python3 tools/comfort.py [still flash time eyes rest long] [--looks glass,neon]

What is asked of it, and where that comes from (README, "How much is too much"):

  still   What happens at every move stays where it happens. A ball is picked, the way to a square is pointed at, the ball is put back or moved: outside the ball and its
          way no more than one dot in two hundred of the board may change by an amount that can be seen (the background standing still).
  flash   WCAG 2.3.1 lets no more than 21,824 dots within any 341 by 256 flash more than three times in a second. Here it is a twentieth of that for what happens at every
          move, and a fifth for what is rare, the grandest moments with it. What goes on by itself flashes once a second at most, on no more than a hundredth. A flash is
          what the standard says it is: a pair of opposing changes of relative luminance of a tenth or more, the darker below 0.80. A few dots always do: the grain of a
          ball that rolls by.
  time    A move is told quickly: from the click to the new balls standing there no more than 600 ms for a way of six squares, and 750 for the longest. Another game can be
          played within half a second of asking for it, and the end of a game can be cut short.
  eyes    The table is no more than three times as bright as the board (EN 12464-1, IES RP-1: 3 to 1 between what is worked at and what is next to it). The eyes are on the
          board; a table that outshines it tires them.
  rest    While the player thinks the machine rests: how many pictures a second are drawn when nothing goes on, with the background moving and with it still.
  long    Seven hundred moves one after another leave nothing behind: no memory, no elements, nothing still moving."""
import io, os, subprocess, sys
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
here = os.path.dirname(os.path.abspath(__file__)); page_file = '/tmp/line98-comfort.html'; words = [a for a in sys.argv[1:] if not a.startswith('--')]; only = next((sys.argv[i + 1].split(',') for i, a in enumerate(sys.argv) if a == '--looks'), None); words = [w for w in words if not only or w != ','.join(only)] or ['still', 'flash', 'time', 'eyes', 'rest', 'long']
if '--page' in sys.argv: page_file = sys.argv[sys.argv.index('--page') + 1]; words = [w for w in words if w != page_file] or ['still', 'flash', 'time', 'eyes', 'rest', 'long']
else: subprocess.run(['node', os.path.join(here, '..', 'game', 'build.js'), '--out', page_file, '--api', ''], check=True, stdout=subprocess.DEVNULL)
LIN = np.array([c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in np.arange(256) / 255])
bad = []; mark = lambda ok, what: '' if ok else bad.append(what) or ' TOO MUCH'
SET = """async ([look, day, rows, o]) => { const L = Lab; if (L.Page.open) { L.Page.go(''); await L.pass(1200); } if (L.Scene.look.key !== look) { L.App.change(look, 9, 9); while (!L.Scene.coming && L.Scene.look.key !== look) await new Promise(r => setTimeout(r, 20)); await L.pass(1300); }
  const g = L.band(o && o.score || 60); L.game(rows || L.some(o && o.balls || 26, 5), Object.assign({ score: g.score, pieces: g.pieces, usual: 80, best: 400, next: [[0, 80], [3, 72], [4, 8]] }, o || {})); await L.pass(1600, 40); L.Play.lit = null; if (day !== null) L.Scene.day = day; L.draw(); }"""
FULL = "() => { const L = Lab; L.game(L.full(3, 4), { score: 90, usual: 80, best: 400, next: [[0, 0], [1, 1], [2, 2]] }); return L.pass(1600, 40); }"
WAYS = "(() => { const L = Lab, s = L.Play.s, all = []; for (let f = 0; f < 81; f++) if (s.board[f] >= 0) for (const t of L.Lines.reach(s, f)) { if (s.next.some(n => n.at === t)) continue; all.push([f, t, L.Lines.path(s, f, t).length - 1]); } return all; })()"
def lab(b, size, live=False):
    pg = b.new_page(viewport={'width': size[0], 'height': size[1]}); pg.goto('file://' + page_file + ('?lab=live' if live else '?lab&seed=5'))
    if live: pg.wait_for_function("() => document.querySelector('#scene').classList.contains('on')")
    pg.fill('#page input', 'Sonic'); pg.keyboard.press('Enter'); pg.wait_for_timeout(1500) if live else pg.evaluate('() => Lab.pass(900)'); return pg
def shot(pg): return np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))

def still(pg, look):
    for day in (.14, .47, .72):
        pg.evaluate(SET, [look, day, None, None]); pg.evaluate('() => { Lab.Keep.d.air = 0; }'); x, y, c = pg.evaluate('() => [Lab.View.x, Lab.View.y, Lab.View.cell]'); at, to, _ = max((w for w in pg.evaluate(WAYS) if 1 < w[0] % 9 < 7), key=lambda w: w[2]); way = pg.evaluate('([a, b]) => Lab.Lines.path(Lab.Play.s, a, b)', [at, to]); was = shot(pg).astype(int)
        Y, X = np.mgrid[0:was.shape[0], 0:was.shape[1]]; near = lambda i, r: np.hypot(X - x - (i % 9 + .5) * c, Y - y - (i // 9 + .5) * c) < r * c; whole = (X > x) & (X < x + 9 * c) & (Y > y) & (Y < y + 9 * c); board = whole & ~near(at, 2.1); marks = np.logical_or.reduce([near(i, .56) for i in way]); out = {}
        change = lambda where, n, ms: max(100 * float(((np.abs(shot(pg).astype(int) - was).max(2) > 9) & where).sum()) / max(1, where.sum()) for _ in range(n) if pg.evaluate(f'() => Lab.pass({ms}, 30)') is None)
        for what, do, where in (('picked', 'L.Play.pick(at)', board), ('pointed at', 'L.Play.aim(to)', board & ~marks), ('put back', 'L.Play.unpick()', board & ~marks)): pg.evaluate('([at, to]) => { const L = Lab; ' + do + '; }', [at, to]); out[what] = change(where, 6, 120)
        pg.evaluate('([at, to]) => { const L = Lab; L.had = L.Play.s.board.slice(); L.Play.pick(at); L.Play.go(to); }', [at, to]); shots = []
        for _ in range(12): pg.evaluate('() => Lab.pass(100, 30)'); shots.append(shot(pg).astype(int))
        rest = whole.copy()
        for i in way + pg.evaluate('() => { const s = Lab.Play.s; return [...s.next.map(n => n.at), ...s.board.map((c, i) => c === Lab.had[i] ? -1 : i).filter(i => i >= 0)]; }') + [0, 8, 72, 80]: rest &= ~near(i, 2.1)
        out['moved'] = max(100 * float(((np.abs(s - was).max(2) > 9) & rest).sum()) / max(1, rest.sum()) for s in shots); print('still ', look.ljust(10), str(day).ljust(5), '  '.join(f'{k} {v:.2f}%' + mark(v <= .5, f'{look}: {k}') for k, v in out.items()), flush=True)
    pg.evaluate('() => { Lab.Keep.d.air = 1; }')

FIVE = ['.........', '.1.......', '..5..0...', '.........', '.1111....', '...2..1..', '.4.......', '......6..', '.........']; NINE = ['.........', '.1.......', '..5..0...', '.........', '1111.1111', '...2.....', '.4.......', '......6..', '.........']
# Counted in the page itself, dot by dot, 25 pictures a second: how often each dot's light has turned round by a tenth or more within the last second (two turns are one flash): the most there is, and how many dots at once have turned `many` times within any 341 by 256 of them (counted in squares of 64, so rather too many than too few).
COUNT = """async ([secs, fps, go, many]) => { const L = Lab, gl = L.GLX.gl, W = gl.drawingBufferWidth, H = gl.drawingBufferHeight, S = W * H, px = new Uint8Array(S * 4), R = new Float32Array(256), lo = new Float32Array(S), hi = new Float32Array(S), way = new Int8Array(S), n = new Uint8Array(S), last = [], A = (W >> 6) + 1, B = (H >> 6) + 1, part = new Int32Array(A * B), count = (i, d) => { part[(Math.floor(i / W) >> 6) * A + (i % W >> 6)] += d; };
  for (let i = 0; i < 256; i++) { const c = i / 255; R[i] = c <= .04045 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); } const see = () => gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, px), at = i => .2126 * R[px[i * 4]] + .7152 * R[px[i * 4 + 1]] + .0722 * R[px[i * 4 + 2]];
  await L.pass(1, 1); see(); for (let i = 0; i < S; i++) lo[i] = hi[i] = at(i); let most = 0, much = 0; eval(go);
  for (let f = 0; f < secs * fps; f++) {
    await L.pass(1000 / fps, 1000 / fps); see(); const turned = []; if (last.length >= fps) for (const i of last.shift()) { if (n[i] === many) count(i, -1); n[i]--; }
    for (let i = 0; i < S; i++) { const v = at(i); if (v < lo[i]) lo[i] = v; if (v > hi[i]) hi[i] = v; const up = way[i] !== 1 && v - lo[i] >= .1 && lo[i] < .8, down = !up && way[i] !== -1 && hi[i] - v >= .1 && v < .8; if (up || down) { way[i] = up ? 1 : -1; lo[i] = hi[i] = v; turned.push(i); if (++n[i] === many) count(i, 1); if (n[i] >> 1 > most) most = n[i] >> 1; } }
    last.push(turned); for (let y = 0; y < B; y++) for (let x = 0; x < A; x++) { let sum = 0; for (let v = y; v < Math.min(B, y + 5); v++) for (let u = x; u < Math.min(A, x + 6); u++) sum += part[v * A + u]; if (sum > much) much = sum; }
  } return [most, much]; }"""
ALLOWED = 21824                                     # dots within any 341 by 256: a quarter of them (WCAG 2.3.1)
END = "const s = L.Play.s; out: for (let f = 0; f < 81; f++) if (s.board[f] >= 0) for (const t of L.Lines.reach(s, f)) { L.Play.pick(f); if (L.Play.go(t)) break out; }"
def flash(pg, look):
    other = 'glass' if look != 'glass' else 'stone'; out = []
    for what, secs, rows, o, do in (('left alone', 4, None, None, '0'), ('a move', 1.6, None, None, f"const w = {WAYS}.filter(w => w[2] >= 5 && w[2] <= 7)[0]; L.Play.pick(w[0]); L.Play.go(w[1]);"), ('no way there', 1, None, None, 'const s = L.Play.s; L.Play.pick(s.board.findIndex(c => c >= 0)); L.Play.mv.refuse(L.Cast.at[L.Play.picked]);'),
                                          ('five', 2.4, FIVE, None, 'L.Play.pick(10); L.Play.go(41);'), ('nine', 3, NINE, None, 'L.Play.pick(10); L.Play.go(40);'), ('a new best', 4, NINE, {'score': 118, 'best': 121}, 'L.Play.pick(10); L.Play.go(40);'),
                                          ('the end', 4, 'full', None, END), ('another game', 2.4, None, {'score': 90}, 'L.Play.again();'), ('another look', 1.4, None, None, f"L.App.change('{other}', 900, 600);"), ('the board turns', .8, None, None, "L.Page.go('more');")):
        pg.evaluate(SET, [look, .3, rows if rows != 'full' else None, o])
        if rows == 'full': pg.evaluate(FULL)
        alone = what == 'left alone'; n, area = pg.evaluate(COUNT, [secs, 25, do, 2 if alone else 8]); out.append(f'{what} {n}/s' + (f' ({area} dots)' if alone and n else f' ({area} dots over 3)' if n > 3 else '') + mark(n <= 1 and area <= ALLOWED / 100 if alone else area <= ALLOWED / (20 if what in ('a move', 'no way there') else 5), f'{look}: {what} flashes {n} times a second, {area} dots'))
    print('flash ', look.ljust(10), ' · '.join(out), flush=True)

OVER = """async cut => { const L = Lab, game = L.Play.s, until = async f => { let t = 0; for (; t < 9000 && !f(); t += 20) await L.pass(20, 20); return t; }; """ + END + """
  await until(() => L.Play.ending); if (cut) L.Play.hasten(); const shown = await until(() => L.Page.open === 'over' && !L.Page.moving && !L.Play.ending); L.Play.again(); const again = await until(() => L.Play.s !== game && !L.Page.open && !L.Page.moving); return [shown, again]; }"""
def time(pg, look):
    out = []
    for what, lo, hi, most in (('six squares', 6, 6, 600), ('the longest', 11, 16, 750)):
        pg.evaluate(SET, [look, .3, None, None]); ms = pg.evaluate("""async ([lo, hi]) => { const L = Lab, w = """ + WAYS + """.filter(w => w[2] >= lo && w[2] <= hi)[0]; if (!w) return null; L.Play.pick(w[0]); await L.pass(300, 10); const n = L.Play.s.board.filter(c => c >= 0).length; L.Play.go(w[1]); let t = 0; for (; t < 3000; t += 10) { await L.pass(10, 10); const b = L.Cast.at.filter(Boolean); if (b.length === n + 3 && b.every(b => !b.busy && Math.abs(b.r * b.s - .4) < .02)) break; } return [w[2], t]; }""", [lo, hi])
        if ms: out.append(f'{what}: {ms[1]} ms' + mark(ms[1] <= most, f'{look}: a move of {ms[0]} squares takes {ms[1]} ms'))
    pg.evaluate(SET, [look, .3, None, None]); pg.evaluate(FULL)
    end = pg.evaluate(OVER, False); pg.evaluate(FULL); cut = pg.evaluate(OVER, True)
    print('time  ', look.ljust(10), ' · '.join(out + [f'the end of a game: {end[0]} ms, cut short {cut[0]} ms' + mark(cut[0] <= 500, f'{look}: the end cut short still takes {cut[0]} ms'), f'another game: {max(end[1], cut[1])} ms' + mark(max(end[1], cut[1]) <= 500, f'{look}: another game takes {max(end[1], cut[1])} ms')]), flush=True)

def eyes(pg, look):
    out = []
    for day in [i / 10 for i in range(10)]:
        pg.evaluate(SET, [look, day, None, None]); x, y, c, m = pg.evaluate('() => [Lab.View.x, Lab.View.y, Lab.View.cell, Lab.View.rim.m]'); a = shot(pg); L = .2126 * LIN[a[..., 0]] + .7152 * LIN[a[..., 1]] + .0722 * LIN[a[..., 2]]; Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        out.append(L[(X < x - (m + .4) * c) | (X > x + (9 + m + .4) * c)].mean() / L[(X > x) & (X < x + 9 * c) & (Y > y) & (Y < y + 9 * c)].mean())
    print('eyes  ', look.ljust(10), f'the table is {min(out):.2f} to {max(out):.2f} times as bright as the board' + mark(max(out) <= 3, f'{look}: the table is {max(out):.1f} times as bright as the board'), flush=True)

# Plays by itself as a fair player does: the move that puts the most of one colour in a row.
BOT = """async moves => { const L = Lab, N = 9, ways = [[1, 0], [0, 1], [1, 1], [1, -1]]; let games = 0, taken = 0;
  for (let i = 0; i < moves; i++) { const s = L.Play.s; if (s.over) { games++; await L.pass(4200, 60); L.Play.again(); await L.pass(1500, 60); continue; } let best = null, top = -1;
    for (let f = 0; f < 81; f++) if (s.board[f] >= 0) for (const t of L.Lines.reach(s, f)) { let v = Math.random() * .5; for (const [dx, dy] of ways) { let n = 0; for (const d of [1, -1]) for (let k = 1; k < 5; k++) { const x = t % N + dx * k * d, y = Math.floor(t / N) + dy * k * d, at = y * N + x; if (x < 0 || y < 0 || x >= N || y >= N || at === f || s.board[at] !== s.board[f]) break; n++; } v = Math.max(v, n * n); } if (v > top) { top = v; best = [f, t]; } }
    if (!best) { await L.pass(200, 40); continue; } const was = s.score; L.Play.pick(best[0]); L.Play.go(best[1]); if (s.score > was) taken++; await L.pass(i % 7 ? 420 : 1400, 60); }
  await L.pass(4000, 60); if (window.gc) { gc(); gc(); } const C = L.Cast; return { games, taken, jobs: L.Clock.jobs.length, loose: C.loose.size, bits: C.bits.length, trails: L.Band.trails.size, sheets: L.Scene.sheets.size, elements: document.querySelectorAll('*').length, memory: Math.round(performance.memory.usedJSHeapSize / 1e5) / 10 }; }"""
def long(pg, look):
    pg.evaluate(SET, [look, None, None, None]); a = pg.evaluate(BOT, 40); b = pg.evaluate(BOT, 700); left = {k: b[k] for k in ('jobs', 'loose', 'bits', 'trails')}
    print('long  ', look.ljust(10), f"700 moves, {b['taken']} lines, {b['games']} games: {a['memory']} MB, then {b['memory']}; {a['elements']} elements, then {b['elements']}; left over {left}" + mark(b['memory'] < a['memory'] + 3 and b['elements'] <= a['elements'] + 12 and not any(left.values()) and b['sheets'] <= 1, f'{look}: something piles up'), flush=True)

def rest(pg, look):
    pg.evaluate(f"() => {{ if (Lab.Scene.look.key !== '{look}') Lab.App.change('{look}', 9, 9); }}"); pg.wait_for_function(f"() => Lab.Scene.look.key === '{look}' && !Lab.Clock.busy", timeout=60000); pg.wait_for_timeout(1200); count = "async () => { const S = Lab.Scene, d = S.draw; let n = 0; S.draw = function () { n++; return d.call(S); }; await new Promise(r => setTimeout(r, 3000)); S.draw = d; return n / 3; }"; a = pg.evaluate(count)
    has = pg.evaluate("() => 'air' in Lab.Keep.d"); b = None
    if has: pg.evaluate("() => { Lab.Keep.d.air = 0; }"); pg.wait_for_timeout(300); b = pg.evaluate(count); pg.evaluate("() => { Lab.Keep.d.air = 1; Lab.App.wake(); }")
    print('rest  ', look.ljust(10), f'{a:.0f} pictures a second while thinking' + (f', {b:.0f} with the background still' + mark(b < 1, f'{look}: it draws with nothing to draw') if has else ''), flush=True)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--js-flags=--expose-gc', '--enable-precise-memory-info'])
    for w in words:
        pg = lab(b, (900, 600) if w == 'still' else (640, 420) if w == 'rest' else (1024, 768), w == 'rest')
        for look in only or pg.evaluate('() => Lab.LOOKS.map(l => l.key)'): {'still': still, 'flash': flash, 'time': time, 'eyes': eyes, 'rest': rest, 'long': long}[w](pg, look)
        pg.close()
    b.close()
print('comfortable' if not bad else f'{len(bad)} things too much:\n  ' + '\n  '.join(bad)); raise SystemExit(bool(bad))
