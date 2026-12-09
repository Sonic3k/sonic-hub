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
- Lines cut at tapers: a laid-off one-way roadway's lane lines are no longer cut over the 12 m of a taper (they keep
  their places past a pocket and up to a crossing) — commit 3d634ab.
- The routes (world.py route()): the pavement test (`outside`) and the hand's room (lo/hi) were measured about the
  map's line — they now read the roadway where it is laid (sh). Without it anza-gardena-2112 "left the pavement by
  1.57 m" on Hawthorne Blvd north of (3950, 5523) on the bench (b3); with it, passes (b4).

## 3. The lines' audit counts faults (lines7.py)
- Looked at (bench pictures b3/c3929-6127.png, b2/ingl-4140.png): the "loose ends" the rule added were lane lines
  ending 2 m short of a crossing's paving where the kerb returns begin — not a fault (CA MUTCD 3B.04: lane lines are
  not carried through an intersection). Before, such ends were "near a paving edge" only because a tapering strip is
  cut into 2 m pieces (an artefact of the tiles). Rule: an end with a crossing's own paving (tiles `o`) within 3 m on
  along its direction stops at the crossing (AHEAD).

## 4. Bench over the corridor (spots2.json: the 6 of the brief + 36 clusters of the last bake's corridor hits)
| 42 spots, within 150 m | ai/w7 (base2, ONEWAY=0) | this rule (b4) |
|---|---|---|
| kerb steps > 0.3 m | 103 | 17 |
| loose end (new audit) / jump / off paving / on raised / crossing | 21 / 38 / 116 / 93 / 6 (whole bake's tiles) | 13 / 27 / 29 / 4 / 2 |
| routes FAIL | 6 spots | the same 6 |
- The 6 FAILs are the same with the rule off: gardena-2112-att's corner, and five bench artefacts — a deck that the
  ±450 m box cuts (c1114−883, c3600 3934, c690−822: "no deck under it" at the zone's edge), a short route that takes
  other ways than the whole one (c690−822, c3012 8657), a short route that cannot stop at its first line (c3908 6268).
- Pictures (b4/ vs base0/, 70 m, north up): ingl-4197 — kerbs straight, the pockets cut into the median, which narrows
  to a nose beside each (before: the outer kerbs bulged 1.7 m at each pocket, the paths wandered); ingl-join-6000 — the
  outer kerbs run straight into the two-way street; the yellows of the two roadways still fan across 10 m south of the
  join (no white line crossed now).

## 5. Bake 1 (760d57f; log scratch bake1.log) — index.json, whole map / corridor
| audit | ai/w7 4290457 | bake 1 |
|---|---|---|
| kerb steps > 0.3 m away from a crossing | 365 / 70 | 78 / 12 |
| loose end (lines7 now passes an end 3 m short of a crossing's paving) | 336 / 52 | 63 / 7 |
| jump | 301 / 26 | 421 / 30 |
| off paving | 416 / 81 | 108 / 18 |
| on raised | 356 / 62 | 41 / 4 |
| crossing | 35 / 3 | 18 / 4 |
| routes | 45 offered, 7 held | 47 offered, 5 held — freed esa-gardena-2112, gardena-2112-esa; none newly held |
| standing (IN/EDGE/WALK) | street light 0/0/0 | street light 0/1/0: one at a service aisle's edge (869.2, 741.7), not in the corridor → NEED-CONDUCTOR |
| frontage: things on paving | 4 | 4 |
- Held still: gardena-2112-att (its corner, below), gardena-2112-amie (side jerk 3.66), gardena-2112-anza-spencer-earl
  (Del Amo's split, NOTES gardena), amie-gardena-2112 (a walk at (4689.8, 5274.1)), att-gardena-2112 (now: "the car
  would not stop at the line" at 2269 m — before: a walk at (3943.5, 3946) and side jerk 3.58).
- Jumps grew on the map. Looked at (bench b5, j4634 / j6422 / j4032): a T on the OUTER side of a divided road whose
  median runs on past it — the roadway's left edge stepped at that node (the rule kept each edge its own at every
  crossing), the yellow left edge jogging there. Rule: at a crossing where no street comes in from the median's side,
  a pair roadway's left edge tapers as between two ways (its outer edge stays its own).
- Browser on bake 1 (dist built 10:43): PART=routes ROUTES=att-anza-1a,att-anza-2a — 65/65 PASS (scratch chk-routes1.log).

## 6. The conductor's answer (9/12 10:50): the outer kerb is the fact kept; a pocket short of room takes, in order
(1) the median down to its nose NOSE_W 0.6 m — and where even that does not fit the median is PAINTED there (flush:
`flush()`, no raised median laid beside the pocket, the two yellow left edges stand); (2) the lanes' width, the same
over the whole roadway (its ways one into the next), down to LANE_MIN 3.05 m (POCKET_MIN 3.0; GUESSED: 10 ft,
Caltrans HDM 301.1 / AASHTO from memory, not read); (3) the roadway outward, SHIFT_MAX 0.5 m; what is still short
comes from that way's outer kerb (a step the audit counts). Narrowing keeps the through lanes' outer edge where it
was (a right-turn bay's way: sh less rp·dl — without it the lines jogged 0.4 m at Hawthorne Blvd's bays: bench b7
c3821 8032 12 jumps → b8 0). Every roadway where (2) or (3) was needed: index.json street_audit
'pockets short of room' (street, ways, shortfall, lane width, outward, bulge, lat/lon) and its count among the audits.
- kerb_widths.json (DATA, read before WIDTHS: the way of the street passing within 15 m of the point is laid at that
  width and lanes): one entry, SEEN F — Inglewood Ave in Lawndale (33.8880, −118.3614), 18 m, 'bbcff', `seen`. Bench
  b7 lawndale-3859: routes pass; 20 line jumps there (the cross street's divided roadways and the 18 m way's ends) —
  to be looked at on the bake.

## 7. Bakes 2 and 3 (the conductor's order) — index.json, whole map / corridor
| audit | ai/w7 | bake 1 (outward ≤ 2 m) | bake 2 (order) | bake 3 (+ lines led across) |
|---|---|---|---|---|
| kerb steps > 0.3 m | 365 / 70 | 78 / 12 | 147 / 17 | 147 / 17 |
| loose end | 336 / 52 | 63 / 7 | 70 / 10 | 70 / 10 |
| jump | 301 / 26 | 421 / 30 | 681 / 48 | 497 / 42 |
| off paving | 416 / 81 | 108 / 18 | 153 / 28 | 150 / 28 |
| on raised | 356 / 62 | 41 / 4 | 52 / 8 | 52 / 8 |
| crossing | 35 / 3 | 18 / 4 | 25 / 4 | 25 / 4 |
| roadways short of room (new) | — | — | 79 / 7 | 79 / 7 |
| routes | 45 / 7 held | 47 / 5 | 47 / 5 | 47 / 5 |
- Bake 3's 79 roadways short of room: 61 still bulge their outer kerb (1–5.7 m: the map's two lines of Rosecrans
  Ave, Torrance Blvd, Prairie Ave, Hawthorne Blvd at 190th St … lie closer than two roadways and a pocket need) —
  the list is in NEED-CONDUCTOR.md "kerb-to-kerb to be seen". The kerb steps left are those bulges (and the T's).
- A roadway's lanes are narrowed over its whole chain of ways (onr, across crossings): on Hawthorne Blvd that is
  126 ways, 3.05 m lanes over its length for one short crossing (190th St). A stretch between real changes would be
  the better unit — left.
- Jumps left on the corridor (bake 3): Inglewood Ave's join (3115–3122, 6000) ×6 (the divided pair's beginning, item
  3: not done); Artesia Blvd × Inglewood (3080.6, 5526–5529) ×4; Hawthorne Blvd at 6422 ×8 and near 190th St
  (3836–3839, 7100–7113) ×8 — lane lines stepping at a T / a crossing where two ways are laid off their line by
  different amounts (the lead-across is only between crossings — tried on the bench, not baked); (3111.7, 4634.7) ×2;
  the 18 m seen way in Lawndale (3114, 3842/3877) ×2; Mariposa (161.8, −80.5), (266.1, −76.5) — not traced.
- standing: street light 0/0/0 (bake 1's one light at (869.2, 741.7) is gone); pier column EDGE 27/9 → 33/14, pier
  column (rail) 13/8 → 14/9 → NEED-CONDUCTOR. frontage things on paving 4 → 4.

## 8. Browser on bake 3 (eb6f34d; dist built 11:33)
- PART=routes ROUTES=att-anza-1a,att-anza-2a: 65/65 PASS (chk-routes3b.log; bake 1: 65/65 too).
- Whole file ROUTES=att-hueoi: 266/267 — FAIL "bridges: over an open cut … a street over a covered tunnel runs on
  unbroken": `a street broken over a covered tunnel (metres)` 0 → 23. Cause (read, not run): world.py
  ground_with_cuts' audit samples a street's roadway as `w/2` either side of its MAP line; a one-way roadway laid off
  its line (sh) is read a metre or two to the side of where it is — so its edges are read as median / walk. The fix is
  to read it at line + sh (as route()'s tests now do); not baked (the last bake had already started) — left.

## 9. The conductor's 11:46: lines first (jumps corridor 26 → 42 on bake 3)
- (1) lines led across where two ways' lanes lie apart (offset or lane width): each line's place on the next way found
  from the through lanes' outer edge (anchor) and the lane width, each way taking half, over 30 m or 1:20 (GUESSED);
  also through a crossing where lines run on (a T on the outer side). Limited to 1.2 m (a bigger difference — a
  bulge of metres — stays a counted jump). (2) Inglewood's join: not done. (3) lanes narrowed per crossing-to-crossing
  stretch (STRETCH_UNIT): on the bench (b10) off paving +15, on raised +12 over 46 spots (crosswalks running onto
  corners where widths change at a crossing) — left off.
- The bench does NOT agree with a whole bake for the chain-wide narrowing: a box of ±450 m holds only part of a
  roadway's chain (Hawthorne Blvd: 126 ways), so the lanes are narrowed by another amount — bench b13off (= bake 3's
  code) shows 2 jumps where bake 3 has 8 at (3922, 6422). Judged on the whole bake only (bake 4).

## 10. Bake 4 (abb68ff) — the last; browser on it (dist built 12:39)
- index.json map / corridor: kerb steps 147 / 17 · loose end 70 / 10 · jump 395 / 32 (bake 3: 497 / 42; ai/w7: 301 / 26)
  · off paving 153 / 28 (bake 3: 150 / 28) · on raised 52 / 8 · crossing 26 / 4 (bake 3: 25 / 4) · roadways short of
  room 79 / 7. Routes 47 offered, 5 held (as bake 3). standing as bake 3 (pier column EDGE 33/14, rail 14/9);
  frontage things on paving 4.
- PART=routes ROUTES=att-anza-1a,att-anza-2a,esa-att: 81/81 PASS. Whole file ROUTES=att-hueoi: 266/267 — the one
  FAIL: "a street over a covered tunnel runs on unbroken": 23 m (the audit reads a roadway about its map line, §8).
- Corridor jumps left (32): Inglewood's join (3118–3122, 5999) ×4; Hawthorne at (3933–3941, 4402) ×6; Mariposa,
  Maple, Atwood (9 as before); Artesia × Inglewood (3080.6, 5529) ×2; Lawndale's seen way (3114, 3842/3877) ×2; (3109,
  3966) ×2; T's at (3111.7, 4634.7), (3922, 6422) ×2 each; 190th St (3839, 7113) ×2; (3011.6, 8657).

## Left, most important first
1. Corridor jumps 32 (target ≤ 26): the pair's beginning on Inglewood Ave (item 3 of the brief: not done), the T's
   where a pair's two ways differ, Hawthorne at 4402 (not looked at).
2. ground_with_cuts' "street broken over a covered tunnel" must read a roadway at line + sh (23 m; one FAIL in the
   whole file).
3. 61 roadways bulge their outer kerb for pockets short of room (NEED-CONDUCTOR "kerb-to-kerb to be seen"); lanes are
   narrowed over a roadway's whole chain (a stretch unit was tried: worse at crossings).
4. gardena-2112-att's corner at (2212.7, −896.4): traced, not mended — W Imperial Hwy's westbound roadway (3 lanes,
   inset 2 m: the map's two roadways overlap there) runs into the 7-lane two-way way at (2209, −884); the lane plan
   puts the car into the two-way's kerb lane right at the node and the S's crest passes over the side street's corner
   kerb at (2213, −896.5). The lane plan where a divided road joins a wider two-way way (NOTES gardena) — deeper.
5. The bench cannot judge the chain-wide narrowing (a box holds part of a chain); driver's-eye pictures not made.
