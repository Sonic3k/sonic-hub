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
- Agreement with the last whole bake (base0: this code with ONEWAY=0 = ai/w7's rule; 6 spots, 8–36 s each): the
  routes' verdicts the whole bake's — every offered route through the spots passes; gardena-2112-att FAILS at its
  corner (2212.7, −896.4), "a wheel meets a corner" (the bake: 8 times at 11104 m; the bench 24 within its zone). The
  lines' counts within 150 m: bench / whole bake — loose 4/4, jump 7/10, off paving 6/7, on raised 6/8, crossing 5/5
  (the differences: at the box's own edge the bench builds less of what lies 450 m off; at the join (3120, 6000) and
  gardena's corner). Kerb steps: the bake's index lists the corridor only; ingl-4197's 5 are the index's 5 there.

## 2. One-way roadways: the pocket in the median (streets.py layout, ONEWAY; world.py trees/cars/lights by sh)
- Cause (probe tools/probe.py at (3108, 4197)): Inglewood Ave's divided roadways are ways of 3 lanes (w 11.0) and,
  where a pocket is, of 4 (`turn:lanes` left|none|none|none, w 14.4); each laid symmetric about its map line, so the
  outer kerb stepped out 1.7 m at every pocket. The map's two lines there are 14.2 m apart: room between the 3-lane
  roadways 3.1–3.4 m, beside a pocket 1.2–1.7 m.
- Rule: r['sh'] = how far the middle of a one-way roadway's lanes lies right of its map line: −half its left-only lanes
  (a pocket), +half its right-only lanes (a bay); and where the median would be narrower than NOSE_W (0.6 m, GUESSED)
  beside a pocket, the WHOLE roadway (its ways one into the next, `onr`, across crossings) is laid that much further
  out (≤ SHIFT_MAX 2 m): one outer kerb line, the through lanes in one place. Each edge tapers on its own between
  two ways (r['ee'], kedge/hws), not at a crossing. Everything laid across the road takes its offsets from the lanes'
  middle (frame, on_way, paint add sh); the median is the room between the two LEFT edges as laid (mroom), at least
  NOSE_W where a pocket is beside it; a divided road's left edge line follows its kerb into the pocket's taper (kerb=-1).
  lane_offsets (the routes) add sh. stretch_audit compares each edge on its own, a pair's outer edge only.
- Bench b1 (pocket only, no roadway shift): kerb steps 5 → 5 at (3108, 4197) — the room was not there (the pocket
  took 0.7–1.0 m of its 1.7 m). b2 (roadway laid out): 5 → 0; kerbs straight, medians narrowing to noses; but 14
  loose ends of lane lines at the ways' joints (z 4128, 4152) — next.
