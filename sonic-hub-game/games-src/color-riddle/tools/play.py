# -*- coding: utf-8 -*-
"""Plays the game in a real browser, the way the portal serves it: a new player signs in, plays a row to its end with a
few mistakes on the way, finds it kept, looks at the chart and at one paint, and paints a picture by name. Says what
went wrong, if anything did. Nothing is sent to the save service.

    CHROME=/usr/bin/google-chrome python3 tools/play.py [row] [folder for pictures of it]
    ENGINE=webkit python3 tools/play.py                  in Safari's engine (playwright install webkit)"""
import functools, http.server, os, random, re, sys, threading, time
from playwright.sync_api import sync_playwright
PUBLIC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public'))

# another tab of the game adds a player (True) or takes it away again (False), as the save service's answer would; the
# list on the screen is drawn again. Gives the number of players it shows.
OTHER_TAB = """add => { const key = 'sonic-save.color-riddle', id = 'c0ffee00-0000-4000-8000-0000000000ab';
  const m = JSON.parse(localStorage.getItem(key) || '{"v":1,"current":null,"max":3,"epoch":null,"players":[],"gone":[]}');
  m.players = m.players.filter(p => p.id !== id); if (add) m.players.push({ id, name: 'Other', data: { p: {}, x: {}, art: {} }, version: 0, dirty: true, playedAt: new Date().toISOString(), full: false });
  localStorage.setItem(key, JSON.stringify(m)); dispatchEvent(new StorageEvent('storage', { key })); return document.querySelectorAll('#who li').length; }"""
# the name box is where the typing goes
TYPING = "() => document.activeElement === document.querySelector('#who input')"

class Shelf(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = super().translate_path(path); return p + '.html' if not os.path.exists(p) and os.path.exists(p + '.html') else p
    def log_message(self, *a): pass

# what is on the table, and what is asked
LOOK = """() => { const $ = q => document.querySelector(q), all = q => [...document.querySelectorAll(q)]; return { q: window.__q || null, next: !!$('.page > .next'), mix: !!$('.tray.is-mix:not(.off)'), sum: !!$('.sum'), head: $('.label.head b') ? $('.label.head b').textContent : '',
  pans: all('.pan').map((p, i) => [i, p.item.id || p.item.hex, p.disabled]), names: all('.cell .sticker').map((e, i) => [i, e.querySelector('b').textContent, e.disabled || e.classList.contains('gone')]), loose: all('.loose .sticker').map((e, i) => [i, e.pid, e.classList.contains('placed')]), cards: all('.choice .tap').map((e, i) => [i, e.parentNode.pid, e.disabled]) }; }"""

def main(row='greens', out=None):
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Shelf, directory=PUBLIC)); threading.Thread(target=srv.serve_forever, daemon=True).start(); wrong = []; random.seed(7)
    with sync_playwright() as p:
        b = p.webkit.launch() if os.environ.get('ENGINE') == 'webkit' else p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox'])
        c = b.new_context(viewport={'width': 390, 'height': 664}, device_scale_factor=2, has_touch=True, is_mobile=True, locale='en-GB'); c.route(re.compile(r'/api/games/'), lambda r: r.abort()); g = c.new_page(); g.on('pageerror', lambda e: wrong.append(f'page error: {e}'))
        def check(name, ok): print('  ok  ' if ok else ' WRONG', name, flush=True); ok or wrong.append(name)
        def shot(n): out and g.screenshot(path=os.path.join(out, n + '.png'))
        tap = lambda q, i: g.locator(q).nth(i).click(force=True, timeout=3000)
        g.goto(f'http://127.0.0.1:{srv.server_address[1]}/games/color-riddle'); g.wait_for_function('document.documentElement.classList.contains("ready")'); check('it asks who is playing', g.is_visible('#who input')); g.type('#who input', 'Te'); n = g.evaluate(OTHER_TAB, True); check('a name half typed stays, and keeps the cursor, when the list of players changes under it', n == 1 and g.input_value('#who input') == 'Te' and g.evaluate(TYPING)); n = g.evaluate(OTHER_TAB, False); check('and again when that player goes', n == 0 and g.input_value('#who input') == 'Te' and g.evaluate(TYPING)); g.fill('#who input', 'Test'); g.click('#who .go'); g.wait_for_timeout(700); shot('1-tins')
        colour = g.evaluate('Object.fromEntries(PAINTS.map(p => [p.id, [p.name, p.hex]]))'); check('three tins, and the name of the game: a word in five paints, and a label', g.locator('.tin-box').count() == 3 and g.locator('.cover h1 .label').count() == 1 and g.locator('.cover h1 canvas').count() == 5); g.evaluate('() => { for (const k of Object.keys(Modes)) { const f = Modes[k]; Modes[k] = q => { window.__q = q; return f(q); }; } const d = Sketch.draw; window.__drawn = []; Sketch.draw = async (o, ms) => { await d(o, ms); const c = o.c, a = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < a.length; i += 4) if (a[i] > 60) n++; window.__drawn.push([o.id, !!c.closest("#play") && c.getBoundingClientRect().width > 60 && n > 300]); }; }')
        g.click(f'[data-row={row}]'); t0 = time.time(); seen = []; slips = 0
        while time.time() - t0 < 240:
            s = g.evaluate(LOOK); q = s['q']
            if s['sum']: break
            if q and q != (seen[-1] if seen else None): seen.append(q); shot(f'2-{len(seen):02}-{q["kind"]}')
            slip = random.random() < .18
            try:
                if s['mix'] and not s['next']: g.locator('.field').click(position={'x': 90, 'y': 60})
                elif s['next']: g.click('.page > .next', timeout=3000)
                elif not q: pass
                elif q['kind'] == 'stray':
                    live = [x for x in s['cards'] if not x[2]]; hit = [x for x in live if x[1] == q['id']]
                    if len(s['cards']) == 4 and hit: pick = random.choice(live) if slip else hit[0]; slips += pick[1] != q['id']; tap('.choice .tap', pick[0])
                elif q['kind'] == 'labels':
                    for i, pid, placed in s['loose']:
                        if not placed: tap('.loose .sticker', i); tap('.pan', next(j for j, d, _ in s['pans'] if d == pid))
                elif s['pans']:
                    want = next(k for k, v in colour.items() if v[0] == s['head']) if q['kind'] == 'quarrel' else colour[q['id']][1] if q.get('hexes') else q['id']; live = [x for x in s['pans'] if not x[2]]; hit = [x for x in live if x[1] == want]
                    if hit: pick = random.choice(live) if slip else hit[0]; slips += pick[1] != want; tap('.pan', pick[0])
                elif s['names']:
                    want = colour[q['id']][0]; live = [x for x in s['names'] if not x[2]]; hit = [x for x in live if x[1] == want]
                    if hit: pick = random.choice(live) if slip else hit[0]; slips += pick[1] != want; tap('.cell .sticker', pick[0])
            except Exception as e: 'Timeout' in str(e) or wrong.append(str(e)[:200])   # the question changed under the finger
            g.wait_for_timeout(260)
        kinds = [q['kind'] for q in seen]; g.wait_for_timeout(1200); shot('3-end'); check(f'a row to its end: {len(kinds)} questions, {slips} slips, {len(set(kinds))} ways of asking ({", ".join(dict.fromkeys(kinds))})', g.locator('.sum .chip').count() == 6 and len(kinds) >= 14 and {'pick', 'name', 'labels', 'stray'} <= set(kinds))
        made = g.evaluate('window.__drawn'); check('its drawing comes up on every right answer', [m[0] for m in made] == [q['id'] for q in seen if q['kind'] not in ('labels', 'quarrel')] and all(m[1] for m in made))
        kept = g.evaluate("JSON.parse(localStorage.getItem('sonic-save.color-riddle')).players[0].data"); check('what was learned is kept', len(kept['p']) == 6 and all(v[0] >= 1 for v in kept['p'].values())); check('the next row is offered', g.locator('.cell .sticker').count() == 3); tap('.sticker', 2); g.wait_for_timeout(800); check('back at the tins', g.is_visible('#box .tins') and g.locator('.way').count() == 3)
        tap('.way', 2); g.wait_for_timeout(1200); check('the chart has the six that were met', g.locator('#chart .chip').count() == 6); tap('#chart .chip', 0); g.wait_for_timeout(900); shot('4-card'); check('a paint, looked at closely: ' + g.inner_text('#card p'), g.locator('#card .near button').count() == 3); g.click('#card .next'); g.click('.back'); g.wait_for_timeout(600)
        tap('.way', 1); g.wait_for_timeout(700); g.click('[data-pic=jug]'); g.wait_for_timeout(1000); parts = g.evaluate("PICTURES.find(p => p.key === 'jug').parts.map(q => [q[0], q[2], q[3]])"); k = g.locator('.picture').bounding_box(); z = k['width'] / g.evaluate("PICTURES.find(p => p.key === 'jug').w"); pans = [d for _, d, _ in g.evaluate(LOOK)['pans']]
        for i, (pid, x, y) in enumerate(parts):
            for want in ([pans[(pans.index(pid) + 1) % len(pans)]] if i == 2 else []) + [pid]: tap('.pan', pans.index(want)); g.mouse.click(k['x'] + x * z, k['y'] + y * z); g.wait_for_timeout(1000)
        g.wait_for_selector('.page > .next', timeout=8000); shot('5-picture'); check('a picture painted by name: ' + g.inner_text('#play .note'), g.inner_text('#play .note').startswith(f'{len(parts) - 1} of {len(parts)}')); g.click('.page > .next'); g.wait_for_timeout(900); check('and it hangs among the others', 'Best' in g.inner_text('[data-pic=jug] small'))
        b.close()
    srv.shutdown(); print('nothing wrong' if not wrong else 'WRONG: ' + '; '.join(wrong)); return 1 if wrong else 0

if __name__ == '__main__': sys.exit(main(*sys.argv[1:3]))
