# -*- coding: utf-8 -*-
"""Plays the game in a real browser, the way the portal serves it: the first page plays itself, a new player signs in,
walks into the first level, falls and comes back, takes the level to its box with the hands of the first page's demo,
finds the next one open, stops for a pause, changes a setting, leaves and finds it all kept; then the last page, and a
phone. Says what went wrong, if anything did. Nothing is sent to the save service.

    CHROME=/usr/bin/google-chrome python3 tools/play.py [folder for pictures of it]

The page is told to stand still (window.__still) and is moved on by hand, one sixtieth of a second at a time, so that a
machine without a graphics card gets through it too; only the last tick of a stretch is drawn."""
import functools, http.server, os, re, sys, threading
from playwright.sync_api import sync_playwright
PUBLIC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public'))
SWITCHES = ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']

GO = """() => { window.go = async (n, k) => { const a = window.__app, draw = Object.getPrototypeOf(a.gfx).draw;
  for (let i = 0; i < n; i++) { a.input.k = k ? { ...k } : {}; a.gfx.draw = i < n - 1 ? () => {} : draw; a.step(1 / 60); if (i % 8 === 7) await new Promise(r => setTimeout(r, 0)); }
  a.input.k = {}; return a.mode; };
window.until = async (f, most, k) => { let n = 0; while (!f(window.__app) && n < most) { await window.go(6, k); n += 6; } return !!f(window.__app); }; }"""

class Shelf(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = super().translate_path(path); return p + '.html' if not os.path.exists(p) and os.path.exists(p + '.html') else p
    def log_message(self, *a): pass

def main(out=None):
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Shelf, directory=PUBLIC)); threading.Thread(target=srv.serve_forever, daemon=True).start(); wrong = []
    if out: os.makedirs(out, exist_ok=True)
    def check(name, ok): print('  ok  ' if ok else ' WRONG', name, flush=True); ok or wrong.append(name)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=SWITCHES)
        def come_in(w, h, **o):
            c = b.new_context(viewport={'width': w, 'height': h}, locale='en-GB', **o); c.route(re.compile(r'/api/games/'), lambda r: r.abort()); g = c.new_page(); g.set_default_timeout(240000)
            g.on('pageerror', lambda e: wrong.append(f'page error: {e}')); g.add_init_script('window.__still = true;'); return c, g
        def load(g): g.goto(f'http://127.0.0.1:{srv.server_address[1]}/games/palace-post'); g.wait_for_function('window.__ready === true'); g.evaluate(GO)
        c, g = come_in(1280, 720); shot = lambda n: out and g.screenshot(path=os.path.join(out, n + '.png'))
        load(g); g.evaluate('go(260)'); check('the first page plays the first level by itself', g.evaluate('__app.mode === "title" && __app.world.hero.x > 6') and g.is_visible('#title .play')); shot('1-title')
        g.keyboard.press('Enter'); g.evaluate('go(4)'); check('it asks who is playing', g.is_visible('.sign input')); g.fill('.sign input', 'Ngọc'); g.click('.sign .big'); g.evaluate('go(110)'); check('the map, with the first level to walk into', g.evaluate('__app.mode') == 'map' and g.inner_text('#map h2') == 'Palm Coast' and g.is_disabled('#map .next') and g.inner_text('#map .who') == 'Ngọc'); shot('2-map')
        g.click('#map .go'); check('into the level', g.evaluate('until(a => a.mode === "play" && a.world.hero.state === "play" && !a.busy, 400)')); shot('3-level')
        check('nobody has moved yet', g.evaluate('!__app.world.begun')); g.evaluate('__app.world.hero.x = 13.2; __app.stage.jump()'); check('he can fall in the water', g.evaluate("until(a => a.world.hero.state === 'dead', 300, { ArrowRight: 'r' })")); check('and is back at the start, a cap the poorer', g.evaluate("until(a => a.mode === 'play' && a.world.hero.state === 'play' && a.d.up === 4 && !a.busy, 600)")); 
        # the demo's own hands, given the size it was made with
        g.evaluate("(async () => { const a = __app; a.d.size = 1; a.begin(-1); while (a.world.hero.state === 'intro') await go(1); })()")
        done = g.evaluate("""(async () => { const a = __app, w = a.world, D = %s; const K = ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Space', 'ShiftLeft'], V = ['l', 'r', 'u', 'd', 'jump', 'act']; const draw = Object.getPrototypeOf(a.gfx).draw; a.acc = 0; let n = 0;
            for (const [m, t] of D) for (let i = 0; i < t && w.hero.state !== 'goal'; i++) { const k = {}; K.forEach((c, j) => { if (m >> j & 1) k[c] = V[j]; }); a.input.k = k; a.gfx.draw = () => {}; a.acc = 0; a.step(1 / 60 + 1e-9); if (++n %% 8 === 0) await new Promise(r => setTimeout(r, 0)); } a.gfx.draw = draw; a.input.k = {}; return w.hero.state; })()""" % re.search(r'DEMO = (\[.*\]);', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'app', 'demo.js'), encoding='utf8').read()).group(1))
        check('the first level can be played to its box in the page', done == 'goal'); g.evaluate('go(40)'); shot('4-delivered'); check('back on the map, with the second level open', g.evaluate("until(a => a.mode === 'map' && a.d.open === 1 && a.d.at === 1 && !a.go, 900)")); shot('5-next'); check('the first has its time', g.evaluate('__app.d.best[0] > 20 && __app.d.best[0] < 60'))
        g.keyboard.press('Enter'); check('Enter goes in', g.evaluate("until(a => a.mode === 'play' && a.i === 1 && !a.busy, 400)")); g.keyboard.press('Escape'); g.evaluate('go(3)'); check('Escape stops the game', g.evaluate('__app.paused') and g.is_visible('#sheet .paper')); shot('6-pause')
        t = g.evaluate('__app.world.t'); g.evaluate('go(40)'); check('and nothing moves meanwhile', g.evaluate('__app.world.t') == t); g.click('#sheet [role=switch] >> nth=2'); g.click('#sheet .row >> nth=2'); check('it can be left for the map', g.evaluate("until(a => a.mode === 'map' && !a.busy, 400)"))
        load(g); g.evaluate('go(4)'); g.click('#title .play'); g.evaluate('go(3)'); check('the next day he is on the list', 'Ngọc' in g.inner_text('.who-list .row')); shot('7-who'); g.click('.who-list .row'); check('where he was, with what he had set', g.evaluate("until(a => a.mode === 'map' && !a.busy, 300)") and g.evaluate('__app.d.open === 1 && __app.d.run === 1 && __app.input.alwaysRun'))
        g.evaluate("(() => { const a = __app; a.d.open = 20; a.d.at = 20; a.d.got = Array(21).fill(7); a.keep(); a.toMap(); })()"); g.evaluate('go(130)'); shot('8-palace'); g.click('#map .go'); g.evaluate("until(a => a.mode === 'play' && a.i === 20 && !a.busy && a.world.hero.state === 'play', 700)"); g.evaluate("(() => { const w = __app.world; for (const f of w.foes) if (f.k === 'king') f.dead = true; w.begun = true; w.hero.x = w.L.box.x + 0.5; w.hero.y = w.L.box.y - 3; w.finish(); __app.stage.jump(); })()")
        check('the last box opens on the letter', g.evaluate("until(a => a.mode === 'end', 900)") and 'cake' in g.inner_text('.letter .words')); g.wait_for_timeout(6800); g.evaluate('go(2)'); shot('9-letter'); check('it counts the letters found', '63 of 63' in g.inner_text('.letter .end')); g.click('.letter .big'); check('and leads back to the map', g.evaluate("until(a => a.mode === 'map' && !a.busy, 400)")); c.close()
        c, g = come_in(390, 844, has_touch=True, is_mobile=True, device_scale_factor=1); shot = lambda n: out and g.screenshot(path=os.path.join(out, n + '.png')); load(g); g.evaluate('go(120)'); shot('a-phone-title'); g.tap('#title .play'); g.evaluate('go(3)'); g.fill('.sign input', 'Phone'); g.tap('.sign .big'); g.evaluate('go(100)'); check('on a phone nothing sticks out at the side', g.evaluate('document.documentElement.scrollWidth <= innerWidth && [...document.querySelectorAll("#map .card, #map .card *")].every(e => { const r = e.getBoundingClientRect(); return r.right <= innerWidth + 1 && r.left >= -1; })')); shot('b-phone-map'); g.tap('#map .go'); g.evaluate("until(a => a.mode === 'play' && a.world.hero.state === 'play' && !a.busy, 400)"); check('the thumbs have something to hold', g.is_visible('#touch .stick') and g.is_visible('#touch .b-jump') and not g.is_visible('#touch .b-act'))
        x = g.evaluate('__app.world.hero.x'); g.evaluate("""(() => { const z = document.querySelector('.stick'), say = (n, x, y) => z.dispatchEvent(new PointerEvent(n, { pointerId: 5, pointerType: 'touch', bubbles: true, cancelable: true, clientX: x, clientY: y })); say('pointerdown', 90, 700); say('pointermove', 140, 702); const b = document.querySelector('.b-jump'); b.dispatchEvent(new PointerEvent('pointerdown', { pointerId: 6, pointerType: 'touch', bubbles: true, cancelable: true })); })()"""); g.evaluate('go(16)'); check('a thumb to the right and one on the button: he runs and jumps', g.evaluate('__app.world.hero.x') > x + 0.5 and g.evaluate('__app.world.hero.y') > 1); shot('c-phone-play'); c.close(); b.close()
    print('\n'.join(['', 'WRONG:'] + wrong) if wrong else '\nall as it should be'); return 1 if wrong else 0

if __name__ == '__main__': sys.exit(main(*sys.argv[1:2]))
