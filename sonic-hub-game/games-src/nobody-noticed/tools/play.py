# -*- coding: utf-8 -*-
"""Plays the game in a real browser, the way the portal serves it: a new player mends the first picture, undoes a
stroke, asks the glass, wipes a patch off and paints it again, sees it hung, and starts a night shift. Says what went
wrong, if anything did. Nothing is sent to the save service. With ENGINE=webkit it is played in WebKit, as on an iPhone.

    CHROME=/usr/bin/google-chrome python3 tools/play.py [folder for pictures of it]
    ENGINE=webkit python3 tools/play.py [folder for pictures of it]"""
import functools, http.server, math, os, re, sys, threading
from playwright.sync_api import sync_playwright
PUBLIC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public'))

class Shelf(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = super().translate_path(path); return p + '.html' if not os.path.exists(p) and os.path.exists(p + '.html') else p
    def log_message(self, *a): pass

# the paints of the recipe for the patch at hand, squeezed out in the right amounts
LAY_OUT = """() => { const s = Bench.state, want = Paint.fromHex(s.panel.spots[s.at].L.to), r = Paint.recipe(s.slab.rack, want); s.slab.wipe(s.slab.w);
  r.parts.forEach((v, t) => { for (let need = v * 3600, k = 0; need > 8 && k < 30; k++) { const p = s.slab.room(); s.slab.open(t, p.x, p.y); need -= Math.max(1, s.slab.feed(Math.min(need, 900))); s.slab.coil = null; } }); }"""

# the bench is open and the first bare place is in front of the player
AT_WORK = "Bench.state.panel && Bench.state.at === 0 && !document.getElementById('bench').hidden"
# a browser whose graphics card will not have the shader
NO_LIGHT = "for (const k of ['WebGL2RenderingContext']) if (window[k]) window[k].prototype.getProgramParameter = () => false;"

def main(out):
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Shelf, directory=PUBLIC)); threading.Thread(target=srv.serve_forever, daemon=True).start(); wrong = []
    with sync_playwright() as p:
        phone = p.devices['iPhone 15'] if os.environ.get('ENGINE') == 'webkit' else {'viewport': {'width': 390, 'height': 664}, 'device_scale_factor': 2, 'has_touch': True, 'is_mobile': True}
        b = p.webkit.launch() if os.environ.get('ENGINE') == 'webkit' else p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        c = b.new_context(**phone); c.route(re.compile(r'/api/games/'), lambda r: r.abort()); g = c.new_page(); g.on('pageerror', lambda e: wrong.append(f'page error: {e}'))
        def check(name, ok): print('  ok  ' if ok else ' WRONG', name, flush=True); ok or wrong.append(name)
        def shot(n): out and g.screenshot(path=os.path.join(out, n + '.png'))
        state = lambda: g.evaluate("() => { const s = Bench.state; return { phase: s.phase, at: s.at, volume: s.slab ? s.slab.volume : 0, match: s.load && s.at >= 0 ? Paint.match(s.load.light, Paint.fromHex(s.panel.spots[s.at].L.to)) : null }; }")
        def press(tube, ms): q = g.locator(f'#bench .tubes [data-tube={tube}]').bounding_box(); g.mouse.move(q['x'] + q['width'] / 2, q['y'] + 30); g.mouse.down(); g.wait_for_timeout(ms); g.mouse.up()
        def stir(turns):
            q = g.locator('#bench .slab').bounding_box(); cx, cy = q['x'] + q['width'] / 2, q['y'] + q['height'] * .52; g.mouse.move(cx + 40, cy); g.mouse.down()
            for i in range(int(turns * 22)): a = i / 22 * 6.283; r = 46 * (.75 + .5 * math.sin(a * .31)); g.mouse.move(cx + math.cos(a) * r, cy + math.sin(a) * r * .85)
            g.mouse.up()
        def mend(): g.evaluate(LAY_OUT); stir(8); g.wait_for_timeout(120); m = state()['match']; g.click('#bench .paint'); g.wait_for_function('Bench.state.phase === "told"', timeout=15000); return m
        g.goto(f'http://127.0.0.1:{srv.server_address[1]}/games/nobody-noticed'); g.wait_for_selector('.pic canvas', timeout=15000); g.wait_for_timeout(800); shot('1-notice')
        check('the notice asks for a name', g.is_visible('.sign input')); g.fill('.sign input', 'Test'); g.click('.sign button'); g.wait_for_function(AT_WORK, timeout=40000); g.wait_for_timeout(900); check('a new player goes straight to the bench', g.is_visible('#bench .note.on'))
        press('cerulean', 500); press('white', 300); v = state()['volume']; check('two tubes give paint', v > 300); stir(3); check('stirred, there is a colour on the knife', state()['match'] is not None); shot('2-stirred')
        g.click('#bench .hint'); g.wait_for_timeout(200); check('the glass has something to say: ' + g.inner_text('.note'), len(g.inner_text('.note')) > 8); g.click('#bench .back-one'); g.click('#bench .back-one'); g.wait_for_timeout(100); check('two steps back leave one dab', 0 < state()['volume'] < v)
        m = mend(); check(f'the recipe, squeezed and stirred, comes to {m}', m > 90); shot('3-told'); g.click('#bench .off'); g.wait_for_timeout(700); check('wiped off, it is bare again', state()['phase'] == 'mix' and not g.evaluate('Bench.state.panel.spots[0].hex'))
        for i in range(g.evaluate('Bench.state.panel.spots.length')): mend(); g.click('#bench .keep'); g.wait_for_timeout(1500)
        g.wait_for_function("document.getElementById('walk').classList.contains('stamped')", timeout=40000); g.wait_for_timeout(400); shot('4-report'); check('a visitor has come, and the report is stamped: ' + g.inner_text('#walk .stamp'), g.is_visible('#walk .hang-it')); g.click('#walk .hang-it'); g.wait_for_timeout(900); shot('5-hung')
        check('it is back on the wall, and kept', g.evaluate("JSON.parse(localStorage.getItem('sonic-save.nobody-noticed')).players[0].data.pics.lemons.c.length") == 3 and g.is_visible('[data-pic=lemons].up .steps'))
        g.click('.doors button:last-child'); g.wait_for_timeout(900); g.click('.crates'); g.wait_for_function('Bench.state.job && Bench.state.at === 0 && document.getElementById("busy").hidden', timeout=40000); g.wait_for_timeout(800); shot('6-crate'); check('a crate is open on a clean slab: ' + g.inner_text('#bench .of'), state()['volume'] == 0); mend(); g.click('#bench .keep'); g.wait_for_timeout(2600); check('and the next one after it: ' + g.inner_text('#bench .name'), g.inner_text('#bench .name') == 'Crate 2')
        c.close(); c = b.new_context(**phone); c.route(re.compile(r'/api/games/'), lambda r: r.abort()); c.add_init_script(NO_LIGHT); g = c.new_page(); g.on('pageerror', lambda e: wrong.append(f'page error: {e}')); g.goto(f'http://127.0.0.1:{srv.server_address[1]}/games/nobody-noticed'); g.wait_for_selector('.pic canvas', timeout=15000); g.fill('.sign input', 'Test'); g.click('.sign button'); g.wait_for_function(AT_WORK, timeout=40000); g.wait_for_timeout(900)
        press('cerulean', 500); press('white', 300); stir(3); g.wait_for_timeout(200); shot('7-plain'); check('where the light cannot be drawn, the knife still works', state()['match'] is not None and g.evaluate("!document.querySelector('#bench .slab').getContext('webgl2')"))
        b.close()
    srv.shutdown(); print('nothing wrong' if not wrong else 'WRONG: ' + '; '.join(wrong)); return 1 if wrong else 0

if __name__ == '__main__': sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
