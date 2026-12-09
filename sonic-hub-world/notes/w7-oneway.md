# w7-oneway — round 7, worker `oneway` (9/12 from 09:00 VN; branch ai/w7-oneway from ai/w7 4290457)

Brief /home/claude/esa/w7/oneway-brief.md. Scratch /home/claude/esa/w7/oneway (b*/: bench runs; spots*.json: their
spots; refx/: lines of routes the last bake holds, from the bake that offered them — gardena-2112-att from 034eb288).

## 1. The bench (data/obench.py, tools/street-bench-feel.mjs)
- One spot (`name@x,z`, or a JSON list): world.py's own build() over ±450 m (heights from the WHOLE map's system,
  solved once, cached in the scratch's cache/ by heights.py + heights_sys.py), the tiles written as the bake writes
  them; within 150 m: streets.stretch_audit's hits and lines7.audit's on those tiles — and lines7 on the LAST WHOLE
  BAKE's tiles in the same circle (`whole`), to compare; every route of the last bake (and refx/) within 14 m of the
  spot made again as a short route (520 m before, 420 m after, between map nodes on its own ways), in its zone (±200 m)
  the bake's wheel audit (decks.wheels), the line on the pavement, the drive (drive.js, route-feel.json's limits);
  pictures from above, north up, 70 m and 240 m across (paving dark, raised light, lines in their colours, the map's
  street lines cyan dashes, the paths blue, stretch hits red x, line hits magenta o).
- (After xsec's data/bench.py on ai/w7-xsec: same short-route method; no LANE_HINT here — streets only.)
