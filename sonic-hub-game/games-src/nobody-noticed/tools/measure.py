# -*- coding: utf-8 -*-
"""Reads off each picture the colour every loss had before it came away, writes it into src/40-content.js (`to`), and
says how near the picture's own tubes can come to it. Run it after a picture, a loss or a tube changes.

    CHROME=/usr/bin/google-chrome python3 tools/measure.py

The colour is what most of the patch is: a line or a leaf that crosses it does not count."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'art'))
from render import ROOT, browser, serve
from playwright.sync_api import sync_playwright

JS = """async () => {
  const load = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = u; }), out = [];
  for (const P of PICTURES) {
    const c = document.createElement('canvas'); c.width = P.w; c.height = P.h; const g = c.getContext('2d', { willReadFrequently: true }); g.imageSmoothingQuality = 'high'; g.drawImage(await load('/art-out/' + P.key + '.webp'), 0, 0, P.w, P.h);
    const d = g.getImageData(0, 0, P.w, P.h).data, rk = Paint.rack(P.tubes);
    for (const L of P.losses) {
      const px = []; for (let y = Math.max(0, Math.floor(L.y - L.ry)); y < Math.min(P.h, L.y + L.ry); y++) for (let x = Math.max(0, Math.floor(L.x - L.rx)); x < Math.min(P.w, L.x + L.rx); x++) if (((x - L.x) / L.rx) ** 2 + ((y - L.y) / L.ry) ** 2 <= 1) { const i = (y * P.w + x) * 4; px.push([d[i], d[i + 1], d[i + 2]]); }
      let c = [0, 1, 2].map(k => Paint.dec(px.map(p => p[k]).sort((a, b) => a - b)[px.length >> 1] / 255)), same = 0;
      for (let n = 0; n < 4; n++) { const q = Paint.ok(c), s = [0, 0, 0]; let m = 0; for (const p of px) { const l = p.map(v => Paint.dec(v / 255)), o = Paint.ok(l); if (Math.hypot(o[0] - q[0], (o[1] - q[1]) * 1.6, (o[2] - q[2]) * 1.6) > 0.075) continue; m++; for (let k = 0; k < 3; k++) s[k] += l[k]; } c = s.map(v => v / m); same = m / px.length; }
      const to = Paint.hex(c), r = Paint.recipe(rk, Paint.fromHex(to)); out.push({ p: P.key, x: L.x, y: L.y, of: L.of, to, same, best: r.match, how: P.tubes.map((t, i) => r.parts[i] > 0.004 ? t + ' ' + Math.round(r.parts[i] * 100) : '').filter(Boolean).join(', ') });
    }
  }
  return out; }"""

if __name__ == '__main__':
    # the page needs the sources and the finished pictures from one place
    link = os.path.join(ROOT, 'art-out'); art = os.path.normpath(os.path.join(ROOT, '..', '..', 'public', 'games', 'nobody-noticed-art'))
    if not os.path.exists(link): os.symlink(art, link)
    try:
        port = serve(ROOT)
        with sync_playwright() as p:
            b = browser(p); pg = b.new_page(); pg.goto(f'http://127.0.0.1:{port}/art/make.html'); pg.add_script_tag(url='/src/40-content.js'); rows = pg.evaluate(JS); b.close()
    finally: os.remove(link)
    path = os.path.join(ROOT, 'src', '40-content.js'); text = open(path, encoding='utf-8').read(); worst = 100
    for r in rows:
        pat = re.compile(r"(\{ x: %d, y: %d, rx: \d+, ry: \d+, of: '%s')(?:, to: '#[0-9a-f]{6}')?( \})" % (r['x'], r['y'], re.escape(r['of']))); text, n = pat.subn(lambda m: f"{m[1]}, to: '{r['to']}'{m[2]}", text); assert n == 1, r
        worst = min(worst, r['best']); print(f"{r['p']:9} {r['of']:26} {r['to']}  same {r['same']:.2f}  best {r['best']:5}  {r['how']}")
    open(path, 'w', encoding='utf-8').write(text); print('the hardest to reach:', worst)
