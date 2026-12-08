# w7-streets — round 7, worker `streets` (8/12 from 19:44 VN; branch ai/w7-streets from ai/w7 9148800)

Brief /home/claude/esa/w7/streets-brief.md. Scratch /home/claude/esa/w7/streets (probe.py / probe2.py: the bake run up
to the streets' layout and its audits, NOA=1 without the stretch rule; proto.py, rule_a.py: the rule tried offline on
the road records; l7.py: the tiles' audits on a world folder; cor.py: corridor counts).

## The audits (index.json `street_audit`: {kind: {map, corridor, at (corridor places, x z)}}, and `stretch rule`)
- From the road records after the layout (streets.py `stretch_audit`): kerb steps > 0.3 m between two ways of one
  street away from a crossing (not counted: two measured widths, a real change of lanes on both sides); lanes
  narrower than 2.7 m or wider than 4.5 m; driven lanes whose middle is not inside their paving; trees or palms of a
  median or an island whose bed is gone (`bedless`: a spot of `medians` no raised outline holds).
- From the tiles (lines7.py = the survey's tools/w7_lines.py made part of the bake, + planted things): loose end,
  jump, off paving, on raised, crossing; planted on a carriageway (a tree or palm on street or crossing paving, no
  raised strip under it).
- Corridor: 60 m round esa-att, att-anza-1a…2c (as the survey's).

## Where the kerb of a stretch can be read (for `poles`)
- Tiles `k` kind 3 (walk) and 5 (apron): their LEFT edge is the kerb face, as before (README TILE). Kind 6/7 halves of a
  median: left edge = its kerb. `w` outlines: their kerb runs. Nothing changed in kind; the kerb now lies at the
  stretch's width (`hw` = w/2 of the stretch either side of the map's line).

## A. One width per stretch (streets.py stretch_ways / stretch_widths / lane_split; world.py before `hw`)
- Cause: world.py make_roads lays each way `lanes × LANE` wide about the map's line; the map gives a way with a turn
  pocket one lane more than its neighbours → the kerb bulged 1.7 m each side at every pocket (survey C1: 63 jumps on
  the routes' streets; whole map 835 steps > 0.3 m away from a crossing, 119 in the corridor — probe of this code
  without the rule).
- Rule: a stretch = the ways of one street (name, class, one-way or not) that go on one into the next where nothing
  else meets them, or across a crossing where their through lanes (lane_split: left-only inner lanes and the middle
  lane are the middle; right-only outer lanes the right pockets) are the same both sides and the width differs by two
  lanes at most. Its width: a measured one it holds (WIDTHS, the hotel place's streets: `seen`, the nearest along it;
  those ways untouched), else the widest way's (`map` where the way has `width`, else `guess`). A narrower two-way way
  gets the lanes it lacks painted: a missing right-turn lane as a shoulder 's' (solid white edge line), the rest as a
  flush median 'm' in the middle (two double yellows; next to a middle lane one yellow). A quiet street's narrower way
  gets parking strips (≥ 1.8 m) or only wider lanes (no lines). ONE-WAY ROADWAYS ARE NOT IN IT (below).
- One-way roadways, tried three ways and undone (a divided road's pocket is cut into its median and its outer kerb
  runs straight; a roadway laid symmetric about the map's line cannot do that — it needs the roadway's lanes placed
  off its line, the map's `placement` or a rule for it: left, D):
  bake 1 (one-way roadways laid with the pocket lane painted at the left): Inglewood Ave's southbound roadway, where
  the divided road begins at s 7595 of att-anza-1a, put its through lanes 1.7 m further from the two-way street's lanes;
  13 routes held (side jerk 3.5–4.0 at 29 km/h). Bake 2: half the room painted either side (r['mw'], r['sw'] in
  lane_edges; the lanes unmoved): kerb steps 835 → 10 but the lines jogged at every pocket — jumps 291 → 1195 (corridor
  24 → 199), loose ends 334 → 727. Bake 3: those lines led across to the next way's by the kerb lane's edge (yellows of
  a one-way roadway): jumps 1393, on raised 297, centre lines stepping 25. Undone: one-way roadways keep the map's
  per-way widths (their kerb steps are what the audit still counts).
- Standards read: MUTCD 2009 (= CA MUTCD 2014 Part 3) 3B.03 ¶03, ¶06; 3B.04 ¶25; 3B.06 ¶03–04; Figure 3B-7 (TWLTL).
  Caltrans Standard Plans A20A–D / A24A–E: NOT read (drawings); line widths as before.

## B. Islands (streets.py ISLE, own_skip in roadway_first)
- Cause (survey A3): roadway_first cut every band lying on a roadway; an island lies on its own street's paving and
  only a divided road's median was exempt (own_pair) — Maple's 7 islands were cut away whole, 13 palms left in the lane.
- Rule: a band that is an island's half (ISLE) is not cut by its own street's paving (as a median by its two
  roadways); what is planted on it stands on it. Audits: `trees or palms of a median or an island whose bed is gone`
  (a `medians` spot no raised outline holds within 5 cm), `planted on a carriageway` (tiles: tree/palm on street or
  crossing paving, 0.3 m in, no raised strip within 5 cm).

## E. The railway across a street at grade (streets.py, after the bands)
- The map's railway=level_crossing nodes on a street (33 on the map): per approach a stop line 15 ft (+0.75 m half
  track) from the node, two 24-in transverse lines 50 ft apart beginning 50 ft before the stop line, the RXR legend
  in each arriving lane between them: X 20 ft long, 16-in lines, 8 ft across with the R's, R's 6 ft high (MUTCD 2009
  Figures 8B-6, 8B-7 example 1, read in the figures' descriptions). The R's stroke 30 cm and width 0.6 m: from
  memory, not read. No gates or lamps (not done).

## C. The lines' audits — looked at (bake 2, 30 m from above, /home/claude/esa/w7/streets/pics/sheet-s2-1…3.png)
- Set apart by rule, not counted: a line under a deck more than 2 m up (tiles f, the light rail's e) — lines7.py
  `overhead` (bake 2: loose ends 32, jumps 18, off paving 5, on raised 2, crossing 1); a transverse line or legend
  (30 cm and wider) has no ends to meet.
- crossing: FAULT — Inglewood Ave where its divided roadways become one (3119–3127, 6004–6015): the roadways' yellow
  edges fan out across the white lane lines over ~30 m (the divided pair's kind, D, left); FAULT, fixed — the RXR
  transverse lines drawn across the centre line (now across the approach's own lanes only); FAULT (survey) Hawthorne
  Blvd (3911.0, 5297.6), a broken white dash across a lane line — not traced.
- loose end: NOT a fault where a broken line ends 2–3 m short of a crossing without a limit line ((2304, 126),
  (2301, 152)); not judged elsewhere.
- jump: NOT a fault at an island's nose (Maple (255, −443): the pocket line begins beside the island's yellow); small
  FAULT where Mariposa's middle-lane lines jog (162, −80), (266, −76) — not traced.
- off paving / on raised: FAULT at the Atwood Way / Parkview Dr N corners (910, −620), (1082, −865): a lane line runs
  on over the corner's walk — not traced (the way's lines are cut by the crossing's own reach, the corner by another).
- planted on a carriageway: FAULT (trees on street paving: (2201, 1767), (3145, 6151), (3180, 6098); a tree in a
  crossing's paving where Hawthorne's median opens (3926, 5338)) — rule plant7.py: not planted there.
- trees or palms whose bed is gone: the 13/7 of bake 2 were median spots of streets that plant nothing in their median
  (Hawthorne Blvd) or under I-105's deck — counted now only where the street plants its medians (MEDIANS,
  MEDIAN_PALMS), as world.py plants them.

## State at bake 5 (f1a245e; = bake 4 339ec90 but the yellow crossings) — the numbers (index.json street_audit, whole map / corridor)
| audit | ai/w7 (before) | bake 4 |
|---|---|---|
| kerb steps > 0.3 m between two ways of one street away from a crossing | 835 / 119 | 365 / 70 (all one-way roadways: left) |
| lanes narrower than 2.7 m or wider than 4.5 m | 5 / 0 | 5 / 0 (North Pacific Coast Hwy pieces next to the hotel place's measured width) |
| driven lanes whose middle is not inside their paving | 0 / 0 | 0 / 0 |
| trees or palms of a planted median or island whose bed is gone | (Maple: 13 palms in the lane) | 3 / 0 |
| planted on a carriageway | 51 / 17 | 0 / 0 (34 not planted, plant7.py) |
| loose end | 334 / 67 | 336 / 52 (+22 / 14 under a deck) |
| jump | 291 / 24 | 301 / 26 (+4 / 0) |
| off paving | 442 / 89 | 416 / 81 (+15 / 6) |
| on raised | 378 / 67 | 356 / 62 (+9 / 4) |
| crossing | 35 / 3 | 35 / 3 |
- Routes: 45 offered, 7 held (ai/w7 44 / 8). Freed: anza-gardena-2112, hueoi-gardena-2112. Newly held:
  gardena-2112-att — a wheel on a corner at (2212.7, −896.4) (W Imperial Hwy) and "does not go straight" over 3858 m;
  cause NOT traced (the ways there are unchanged by the rule: the route's lanes moved on a widened two-way stretch before).
- Browser on bake 4: PART=routes ROUTES=esa-att,att-anza-1a 64/64 PASS; ROUTES=att-anza-2a PART=routes 48/48 PASS;
  whole file (ROUTES=att-hueoi) 265/266 — FAIL "two yellow lines never cross": other 6, 10 X in the tiles at (8682, 3510),
  (3164, 5957), (3011, 9060), (4222, 5236), (4306, 5203): where a way's double yellow opens into a flush median (led),
  both lines of each of its doubles began on one point. Fixed in bake 5 (f1a245e): the inner line runs `beside` its
  outer one and ends where they meet → other 0; all 45 route files identical to bake 4.
  Whole file on bake 5 (ROUTES=att-hueoi, no PART): 266/266 PASS (doors built in the dark 2970 / 378 / 1008 ms).
- Pictures (/home/claude/esa/w7/streets/pics): after/ (north up, 70 m: maple-1…3, ingl-4197, ingl-6336, rail-ingl,
  pair-ingl-start, pair-ingl-end, hawth-5298, w190, anza; the driver's eye eye-1a-8350, -11450), sheet-after-1.png;
  before/ = the survey's pictures of ai/w7's streets (strips top 70 × 45 m route-up, eye, a/A-palm-1), sheet-before-1.png.
  Seen: W 190th St's kerbs straight (before: bulging at the pockets), its lines led across where its lanes move over;
  Maple's islands back with their palms ON them (before: palms on the double yellow); RXR legends and stop lines on
  Inglewood Ave either side of the track at (3112, 3777) — the track itself is not drawn on the street (not mine).

## Left, most important first
1. D — the divided pair: one-way roadways keep the map's per-way widths (365 / 70 kerb steps). What it needs: a
   roadway laid off its map line (the pocket cut into the median, the outer kerb straight), and the lanes lined up
   where two one-way roadways become one street (Inglewood Ave (3120, 6000): the yellow edges fan across the white lane
   lines — the corridor's 3 crossings). The 8 held Gardena routes: 2 freed, 1 newly held (above).
2. C — loose ends, jumps, off paving, on raised are near their old counts: looked at and classified (above), not fixed.
3. E — gates and lamps at the railway crossings not built; the track not drawn across the street.
4. Bike lanes (cycleway:*=lane on Anza Ave) and parking:*=lane not read into strips; `placement` not read.
