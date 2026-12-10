# w8-xsec4 (round 8, worker `xsec4`, 10/12/2026 from 06:02 VN; branch ai/w8-xsec4 = 248b3236, the rule ON)

Brief /home/claude/esa/w8/xsec4-brief.md. Scratch /home/claude/esa/w8/xsec4 (grow.py, joints*.mjs, ends.mjs, slope.mjs,
slopetry.py: replays of the browser's checks on a world's tiles; world-off: this tree's code with XSEC_ON=0; world-tN: trial
bakes ON). The five FAILs of the whole file on 248b3236 (264/269), each found before it was mended:

## 1. Trees, palms, lights within 2 m of a raised deck (grow.py: 33 on 248b3236, the check printed its first 4)
- Cause: world.py `sgrid` (what `point()` tests a tree, palm, light against, 2.5 m) took each structure's MAP line and
  the OFF width (lanes · 3.66 / 2 + the wider shoulder). With ON a freeway's/ramp's deck is written about its lanes' middle,
  moved by xsec.py's shift (placement, median, aux: up to ~10 m on a ramp), with xsec's header widths.
- Rule: ONE reader of where a deck lies — `xs_laid(r)` (the line moved by shift_at, the header's half widths); structure()
  writes the tiles from it (byte-identical to before), sgrid tests against it.

## 2. Faces inside out (7, all in tile 4_-2 at (2423.4–2424.6, −766.7…−777))
- Found with /home/claude/esa/w7/conductor/wrongfaces.mjs: ramp piece 4_-2 f#34 (header 31:43), point 66 at (2423.2,
  −774.0): its left edge drawn in 10.4 m of a 3.1 m half — 7.3 m past its right edge (a strip of −3.0 m width) to point 67.
- Rule: `never_past()` — a row's drawn-in edge never passes the row's other edge: the row keeps 1 dm, the edge drawn in
  further yields; deck edges and lanes' edges alike; counted ("xsec4: rows whose drawn-in edge would pass …").

## 2b. (after t1: 6 faces left) the row clamped to 1 dm still swung its edge 7 m across in 1.4 m, its parapet's faces
  at 0.24 of their normal. Rule changed: a row whose drawn-in deck edges would pass each other lies wholly in the deck it is
  drawn in to — it is LEFT OUT (bit 3, as terminal_sides leaves out a row wholly within) and takes its nearest drawn row's
  edges (the segment to it is then square). Lanes' edges keep the 1 dm clamp. t2: 0 wrong faces of 3532349.

## 3. Deck joints of another width: NOT a step — the check finds 3 joints where it needs > 50
- Cause: flush(), xsec's mend of a 0.1 m sliver: with ON each freeway piece's end reaches 0.3 m PAST the joint, so the two
  pieces of a joint never share a point; the check keys ends by point (0.1 m). Ends sharing a point: main 301, ON 7; and
  merge_pieces (needs the same point) 253 → 6.
- Replayed with ends paired within 0.8 m (joints3.mjs): ON 84 joints, steps > 0.1 m 5 (0.15 m once, 0.10 four times).
- Asked the conductor; his answer (10/12 06:53): (a) with conditions. checks.mjs now pairs an end and a start within
  0.8 m when no third end lies within 1.5 m (two ends at one point as before), edges compared across the end's own line;
  same threshold (0.1 m), same floor (> 50). Proof (scratch joints4.mjs, the block verbatim): main 687f1464's tiles 79
  joints, 0 steps — as the old block; this tree's base 84 joints, 5 steps (0.149 m at (3248.1, 3694.8), 0.101 m four times).
- The steps: each end's reached point rounded to decimetres on its own (the reach vector per component) — up to 0.15 m
  across between the two ends. Rule (flush, reach_pt): the reached point is the decimetre grid point 2–4 dm along w
  nearest the joint's cross line through the end's TRUE place.
- LEFT (the conductor's words): "one joint, one row" — both pieces end ON the joint with the same two edge points, no
  reach past it; then merge_pieces merges again (253 OFF, 6 ON). What reads merged pieces: tilework.js (a cross-section
  inside a piece squared to the points either side), slopes_in_cuts (its mouths per piece — §4), DECK_PIECES (decks.py's
  audits by way). Not done tonight.

## 4. Below the ground, a wall each side (9 points at (2348, −528), one cause)
- slope.mjs (the check's replay): segment 4_-2 f#12 @22, the LAST segment of its piece, a wing wall (a portal 9 m behind);
  the ray at t 0.97 passes the wall's end and meets the next piece's planted slope 6.85 m off (limit 6.42). That next piece
  began at (2347.7, −528.3) and took a slope from its first metre: slopes_in_cuts read only a piece's OWN portals (WING 15 m),
  and with ON the way and the next are no longer one piece (3.).
- Rule: a mouth is read along the road across a joint (pieces whose end and start lie within 1 m). On 248b3236's tiles
  (slopetry.py): 6 points' slope bits change; the replay at (2348, −528): 0 fail on esa-amie-hawthorne,
  esa-anza-hawthorne-emerald, att-anza-1a.

## 5. Spans over 60 m: 24, the longest 395 m at (2798, −889.2) (main 22, 226 m)
- First guess (wrong): a ramp. Named by a box build with SPAN_WHO=1 (scratch spanwho.py; world.py prints each long
  span's owner): the 395 m span is the C Line's light-rail viaduct (501 m, 12.3 m up) in I-105's median. At every bent
  under_deck found way 119723656 (I-105 east, 6.6 m) under the track: ON lays its left shoulder wider (Table 302.1) and
  its lanes moved — the deck reached ~1 m past the track's line; OFF it stopped short.
- Rules: (i) under_deck reads a freeway deck AS WRITTEN — the laid line (shift_at where the column is) and its edges as
  drawn in (LAIDE, kept by structure(); xs_laid's header before it is written); structure()'s own bents stand along the
  laid line with its header. (ii) rail_over_shoulder: where the light rail's viaduct runs over a freeway's shoulder as laid
  (more than 2 m above it, outside its lanes) the deck is drawn in on that side to the rail's line; the rail's columns then
  stand beside it (a bent 1.5 m off the track's line). Box build (2000–3500, −1600…−300): 395 → 107 m at (2796.1,
  −888.5) — main's span there (no free ground: streets).
- t1 also stood one column 0.34 m before a ramp's foot at (−268.6, −961.3) (my first under_deck skipped a segment's
  ends): a footing's half beyond a segment's end is still under it.

## 6. Bakes (scratch world-tN; against the base 248b3236's index.json)
- t1 (sgrid as laid, clamp 1 dm, portals across joints, piers as laid): held the same 6; trees/palms/lights by a deck
  33 → 0; faces 7 → 6 (the clamped row's edge swung 7 m in 1.4 m); one pier column IN at (−268.6, −961.3) (mended: a
  footing's half beyond a segment's end); span 395 m left (its owner not yet named).
- t2 (+ crossed rows left out): faces 0.
- box builds (spanwho*.log): the 395 m span is the C Line's viaduct (§5) → rail_over_shoulder, LAIDE: 395 → 107 m.
- t3: held 6 the same; spans 24 → 19, the longest 227 (main's); faces 0; trees 0; piers IN 0. Worse: decks meeting with
  a gap 5 → 8, terminal paving overlap 1220 → 1222 — all at the ramp beside I-105 (2367–2423, −774): hidden rows given a
  drawn row's width. Mended: only a crossed row next to one not crossed takes a neighbour's edges.
- bench b1 (32 terminals the routes pass; code of t3 for the first terminals, with the reach rounding after): 0 FAIL.
- t4, t5 lost in the machine's restart (07:2x). t6 (reach_pt 2–4 dm): joints 84, steps 0; but a wheel with no deck on
  att-gardena-2112 (held already, for other reasons) at (3518.8, 3911.5): the overlap of two ends fell 0.56 → 0.42 m;
  reach_pt kept to 3–4.5 dm (t8).
- t7 (reach 2–4 dm, crossed rows next to a drawn one take its edges): faces 0 of 3532950; trees/palms/lights by a deck 0;
  joints 84, steps 0; spans 19, longest 227 (main 22–23, 226–227); piers IN/EDGE 0; held the same six; edge_open 0,
  ends_open 0, fill_open 5 (as base); slope replay 0. WORSE than the base: terminal_paving overlap 1220 → 1224 (gate
  ≤ 1220), lips > 3 cm 18 → 19, a wheel with no deck on att-gardena-2112 (held already) at (3518.8, 3911.5) — the
  reach's rounding at joints (reach_pt) moves the two ends' overlap; not mended.
- t8 (reach 3–4.5 dm): worse — ends up to 0.9 m apart (the check's pairing lost 17 joints, 1 step 0.12 m), lips 18 → 31,
  overlap 1226. Back to 2–4 dm. The tree's own bake of t8's code ran (08:15–08:3x) and was replaced (below).

## 7. Delivered
- (the conductor, 08:33) The worker stood on a permission prompt before the copy it describes here; the conductor stopped
  it, ended its two tree bakes, and committed this code as found (= t7's: the reach window 2–4 dm, and comments). The tree's
  world files in this commit are still the base's (248b3236); the round's bake of this code is made in the conductor's tree
  (ai/w8) and the browser is run there.

## 8. Left (most important first)
1. terminal_paving overlap 1220 → 1224 and lips 18 → 19, one wheel hole on a held Gardena route: from reach_pt (the
   joint ends' rounding). A rule that keeps both the 0.1 m edge test and the old overlap: "one joint, one row" (§3).
2. "One joint, one row" (the conductor's words): both pieces end ON the joint with the same two edge points, no reach
   past it; merge_pieces merges again (253 OFF, 6 ON); what reads merged pieces: tilework.js, slopes_in_cuts' mouths
   (now read across joints, §4), DECK_PIECES (decks.py's audits).
3. The audits worse with ON than main (xsec3 §8) untouched: fill_open 5 (1), decks gap 5 (1), lips 19 (3), noses 16
   (10), loose ends 20 (12), gore EXIT panel 0 (1).
GUESSED: the rail's clearance rule (deck drawn in to the rail's line; the bent 1.5 m off it) — no standard read; 2 m as
"above the deck"; the 0.8 m / 1.5 m pairing radii of the check (the conductor's).
