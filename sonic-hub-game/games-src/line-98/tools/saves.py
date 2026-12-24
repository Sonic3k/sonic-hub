"""Players and their games, on two machines at once, against a save service of your own (never the live one: it leaves players behind).

  python3 tools/saves.py --api http://127.0.0.1:8199        (sonic-hub-game-api with a database of its own; its README says how to start it)

Two browsers play at one list of players: a game is left on one and taken up on the other, is changed on the other while the first looks
away, the list fills up, a player goes, one plays without a name and takes the game along when they give one, and the line is cut and mended."""
import argparse, http.server, json, os, subprocess, tempfile, threading, urllib.request
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(); ap.add_argument('--api', required=True); a = ap.parse_args(); assert 'railway' not in a.api, 'not on the live service'
here = os.path.dirname(os.path.abspath(__file__)); folder = tempfile.mkdtemp(); subprocess.run(['node', os.path.join(here, '..', 'game', 'build.js'), '--out', folder + '/line-98.html', '--api', a.api], check=True, stdout=subprocess.DEVNULL)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *k, **o): super().__init__(*k, directory=folder, **o)
    def log_message(self, *k): pass
server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Quiet); threading.Thread(target=server.serve_forever, daemon=True).start(); URL = f'http://127.0.0.1:{server.server_port}/line-98.html'
bad = []; say = lambda ok, what: (print(('ok   ' if ok else 'BAD  ') + what), ok or bad.append(what))
kept = lambda: json.load(urllib.request.urlopen(a.api + '/api/games/line-98/players'))['players']
for p in kept(): urllib.request.urlopen(urllib.request.Request(f"{a.api}/api/games/line-98/players/{p['id']}", method='DELETE'))
MINE = "() => { const m = JSON.parse(localStorage.getItem('sonic-save.line-98') || 'null'), p = m && m.players.find(p => p.id === m.current); return p ? { name: p.name, data: p.data, dirty: p.dirty } : { name: '', data: JSON.parse(localStorage.getItem('line-98.guest') || 'null') }; }"
class Machine:
    def __init__(self, b, name): self.c = b.new_context(viewport={'width': 1000, 'height': 640}); self.c.add_init_script('const now = Date.now; window.later = 0; Date.now = () => now() + window.later;'); self.p = self.c.new_page(); self.name = name; self.p.on('pageerror', lambda e: bad.append(f'{name}: {e}')); self.p.goto(URL); self.p.wait_for_timeout(700)
    def back(self): self.p.evaluate("() => { window.later += 31000; document.dispatchEvent(new Event('visibilitychange')); }"); self.p.wait_for_timeout(2500)          # looked at again after half a minute
    def mine(self): return self.p.evaluate(MINE)
    def game(self): return (self.mine()['data'] or {}).get('game')
    def at(self, i): x, y, c = self.p.evaluate("() => ['--x', '--y', '--c'].map(k => parseFloat(getComputedStyle(document.documentElement).getPropertyValue(k)))"); return x + (i % 9 + .5) * c, y + (i // 9 + .5) * c
    def move(self, n=1):
        for _ in range(n):
            b = self.game()['b']; go = None
            for f in range(81):
                if b[f] == '.': continue
                for d, ok in ((1, f % 9 < 8), (-1, f % 9 > 0), (9, f < 72), (-9, f > 8)):
                    if ok and b[f + d] == '.': go = (f, f + d); break
                if go: break
            m = self.game()['m']
            for i in go: self.p.mouse.click(*self.at(i))
            self.p.wait_for_timeout(900); say(self.game()['m'] == m + 1, f'{self.name}: a move is written down') if self.game()['m'] != m + 1 else None
    def text(self): return self.p.inner_text('#page') if self.p.is_visible('#page') else ''
    def sent(self): self.p.wait_for_function("() => { const m = JSON.parse(localStorage.getItem('sonic-save.line-98') || 'null'); return m && m.players.every(p => !p.dirty) && !m.gone.length; }", timeout=20000)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    A = Machine(b, 'A'); say('Who is playing?' in A.text(), 'the first time, it asks who plays'); A.p.fill('#page input', 'Sonic'); A.p.keyboard.press('Enter'); A.p.wait_for_timeout(1200); say(A.p.is_hidden('#page') and A.game()['m'] == 0, 'a name, and the game is on'); say(A.p.inner_text('#who') == 'Sonic', 'the name is on the table')
    A.move(3); A.sent(); k = kept(); say(len(k) == 1 and k[0]['name'] == 'Sonic' and k[0]['data']['game']['b'] == A.game()['b'], 'the service has the game as it stands'); was = A.game(); A.p.reload(); A.p.wait_for_timeout(1200); say(A.p.is_hidden('#page') and A.game() == was, 'opened again, it goes on where it was')
    A.p.click('#looks [data-look=stone]'); A.p.wait_for_timeout(2500); A.sent()
    B = Machine(b, 'B'); say('Sonic' in B.text(), 'another machine offers the player'); B.p.click('#page [data-player]'); B.p.wait_for_timeout(1500); say(B.game()['b'] == was['b'], 'and has the game'); say(B.p.evaluate("() => document.body.dataset.look") == 'stone', 'in the look it was left in'); B.move(2); B.sent()
    A.back(); say(A.game()['b'] == B.game()['b'], 'the first machine, come back to, has what was played on the other'); A.move(1); A.sent(); say(kept()[0]['data']['game']['m'] == 6, 'and goes on from there')
    for n in ('Tails', 'Knuckles'): B.p.click('#who'); B.p.wait_for_timeout(1200); B.p.fill('#page input', n); B.p.click('#page form .go'); B.p.wait_for_timeout(1300); B.sent()
    say([x['name'] for x in sorted(kept(), key=lambda x: x['name'])] == ['Knuckles', 'Sonic', 'Tails'], 'three players'); B.p.click('#who'); B.p.wait_for_timeout(1200); say('room for three' in B.text() and not B.p.query_selector('#page input'), 'the list is full, and says so')
    d = B.p.query_selector_all('#page .drop')[[x.inner_text() for x in B.p.query_selector_all('#page [data-player]')].index('Tails')]; d.click(); say(len(kept()) == 3 and d.inner_text() == 'Remove', 'removing asks once more'); d.click(); B.p.wait_for_timeout(1500); say(sorted(x['name'] for x in kept()) == ['Knuckles', 'Sonic'], 'and then the player is gone'); say(B.p.query_selector('#page input') is not None, 'and there is room again')
    B.p.click('#page [data-player] >> text=Sonic'); B.p.wait_for_timeout(1300); say(B.p.is_hidden('#page') and B.game()['m'] == 6, 'choosing another goes to their game')
    C = Machine(b, 'C'); C.p.click('#page [data-guest]'); C.p.wait_for_timeout(1200); C.move(2); g = C.game(); say(len(kept()) == 2, 'without a name nothing is sent'); C.p.reload(); C.p.wait_for_timeout(1200); say(C.p.is_hidden('#page') and C.game() == g, 'and it goes on where it was all the same'); C.p.click('#who'); C.p.wait_for_timeout(1200); C.p.fill('#page input', 'Amy'); C.p.click('#page form .go'); C.p.wait_for_timeout(1200); C.sent(); say(C.game()['b'] == g['b'] and any(x['name'] == 'Amy' and x['data']['game']['m'] == 2 for x in kept()), 'a name given later takes the game along')
    C.c.set_offline(True); C.move(2); say(C.game()['m'] == 4, 'with the line cut it plays on'); C.p.wait_for_timeout(1200); say(any(x['name'] == 'Amy' and x['data']['game']['m'] == 2 for x in kept()), '(nothing got through)'); C.c.set_offline(False); C.p.evaluate("() => window.dispatchEvent(new Event('online'))"); C.sent(); say(any(x['name'] == 'Amy' and x['data']['game']['m'] == 4 for x in kept()), 'and is kept once the line is back')
    D = Machine(b, 'D'); i = [x.inner_text() for x in D.p.query_selector_all('#page [data-player]')].index('Amy'); x = D.p.query_selector_all('#page .drop')[i]; x.click(); x.click(); D.p.wait_for_timeout(1500); C.back(); say('Who is playing?' in C.text() and 'Amy' not in C.text(), 'a player removed elsewhere while they play: it asks who plays'); C.p.screenshot(path='/tmp/line98-gone.png'); b.close()
for x in kept(): urllib.request.urlopen(urllib.request.Request(f"{a.api}/api/games/line-98/players/{x['id']}", method='DELETE'))
print('all as it should be' if not bad else f'{len(bad)} things wrong: ' + '; '.join(bad)); raise SystemExit(bool(bad))
