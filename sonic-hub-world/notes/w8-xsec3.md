# w8-xsec3 (round 8, worker `xsec3`, 9/12/2026 from 23:50 VN; branch ai/w8-xsec = main 687f1464 + ai/w7-xsec2)

Brief /home/claude/esa/w8/xsec3-brief.md. Scratch /home/claude/esa/w8/xsec3. Goal: XSEC_ON=1 holds no route that OFF does
not (6, all Gardena), no audit worse; then ON the default. Starts where notes/w7-xsec2.md §4 ends.

## 1. #61, the Hawthorne Blvd exit: where the dip is born (the curvature dump)
- Tool: scratch py/kdump.py — builds #61's box as bench.py does (XSEC_ON=1, heights of the rule's whole map, lane hint
  and speeds from xsec2's whole bake n6 = held-n6), makes att-anza-2a's short route with `world.STAGES` set (a list
  route() appends each stage's line to; None in a bake — no effect on what a bake makes), and prints k (1/m, + right)
  from node − 150 m to node + 150 m for every stage. Out: scratch k61-a.json / k61-a.log.
- The bench reproduces the whole bake: final path −0.0054 /m at +22 m, +0.0031 at +57 (n6: −0.0055 at +21, +0.0032).
- Stage by stage, the ramp's leg (771216378), most negative k near +21…+26 m:
  - the map's ramp line as read (xs-map): −0.0175 at +24 (h 3 m), −0.0146 (h 8 m) — the mapper's vertices: the line leaves
    the freeway's at ~22° at the node and bends back left within 15–45 m;
  - the ramp's line as LAID by xsec (map + the aux move, xs-laid): NO dip (h 8 m: −0.0006 at +12, then +0.002…+0.0045 —
    it runs beside the freeway and turns out to the right; the move cancels the map's bend);
  - route(): the leg's centre = the MAP's line after 12 passes (centre12): −0.0137 at +26; the lane = that centre + offs,
    where offs = the lane's offset + xsec's shift (xs_shifts) — and offs is then smoothed max(130, 130·(v/12)²) passes
    (v 18 m/s: 292 passes of ¼·[1 2 1] on 2 m points, σ ≈ 24 m). The shift that cancels the map's bend over ~30 m is
    blurred over ~50 m while the bend itself is not: lane −0.0087 at +26 ← THE DIP IS BORN HERE;
  - the box smoothing at ≥ 15 m/s (sm15: its weight ramps 0 → 1 over points 12–20, i.e. +24…+40 m from the leg's start)
    sharpens it to −0.0106 at +24; blend(), the run-back, the 10 passes change nothing (−0.0108 / −0.0101); the car
    (drive_line) −0.0054 at +22.
- So: neither the aux move nor the S's end: the route did not drive the line the deck is laid on. With the rule OFF
  the shift is 0 and the ramp's first 27 m are cut by the exit heuristic (no dip).

## 2. The rules (all behind XSEC_ON; with it unset the bake's tiles and routes are main's)
- (a) route(): on a RAMP leg the centre is the laid line (map + xsec's shift, i.e. the aux move) before the 12 passes,
  and the lane's offset no longer carries the shift. Dump k61-b: the final path's dip is gone (+0.0032 at +43 is the
  ramp's own turn out; −0.0012 at +85 where the blend ends). First tried on every freeway leg too — bench b1: #1–#3
  sawn at 4.15–4.56 m/s³ at 105 km/h (a freeway's own shift — placement, median, eases — in 5 m samples, now under 12
  passes instead of fwy_offsets' σ 45 m): a freeway's shift is a slow lane offset and stays in the offset. XSEC_LAIDC=0
  turns (a) off (for the bench).
- (b) blend()'s S at a terminal is placed by pav_off (the S must keep within the pavements of the legs it joins). It
  measured from each way's MAP line with the map's width (hw) — with the rule on a ramp laid by design lies up to
  10 m off its map line: at #13 (exit to … from I-105 W, node (800.3, −919.3)) every candidate S was "3.40 m off", none
  fitted, the least-off = the shortest was kept (S ~29 m, k ±0.009 /m, 4.61 m/s³ at 65 km/h; with (a) off: 3.61 m
  off, the same fallback). Now pav_off reads xsec's reach, as the route's `outside` audit already does (rgrid).
- (c) xsec.py aux: the target of the ramp's lanes' middle at each sample is beside the freeway's lanes' edge AS LAID
  where the sample lies (the nearest freeway way's own shift there), not T taken once at the node. #34 (Inglewood Ave
  entrance north): the median eases ~2 m along the side-by-side stretch; the ramp's lane ran 2 m off the edge
  terminal_sides draws its deck in to (description rows: main_lane_edge ↔ ramp_lane_edge 2.06 m apart; scratch
  t34.log). XSEC_TNODE=1 gives back T at the node (for the bench).

## 3. #34: every reader of a terminal's width / edge (decision 3), what each reads today
- xsec.py plan(), aux: the ramp lanes' middle target — now (c) the nearest freeway way's laid edge + half the ramp
  (was T = the WIDER way at the node, as its outer lanes); `skip` (a lane the map adds/drops at the node for less
  than the S's length is no lane) from the two ways' widths at the node; `side` (the S's stretch) from the chain.
- world.py terminal_sides(): the deck drawn in to B = the NEAREST freeway way's lanes' edge at each row (its shift
  there); the rows → TERMINALS (line, main_lane_edge, ramp_lane_edge, nose) → index.json `terminals`.
- world.py route(): fwy_offsets (the freeway's usable lanes: xsec.usable — a tapered lane is no lane; skip), blend's
  Da/Db from xs['side']; the ramp's lane from xs_shifts (= shift_at, the aux) — now (a); pav_off — now (b).
- paint.py: only TERMINALS (main_lane_edge, ramp_lane_edge, ramp_outer_edge, nose) and the decks as drawn.
- heights_sys._ties: one surface where the lines (with shift_at) lie within (lanes_r + lanes_F)·3.66/2 + NOSE (ON).
- gore_aprons / terminal_paving: TERMINALS rows.
So after (c) the lane, the deck's drawn-in edge and the paint all read the nearest way's laid edge.

## 4. The bench table (ON; ref = xsec2's whole bake n6, held-n6; `routes` = 32 terminals the offered routes pass)
- b1 (rule (a) on every freeway leg until 00:07, then ramps only): FAIL #1, #2, #3 (the freeway-leg variant, 4.15–4.56
  m/s³ at 105 km/h — rerun in b2), #13 (4.61 m/s³ at 65 km/h: (b)), #34 (a wheel on no deck 22× at +16.5 m (2849,
  3279) where the 6-lane way ends; a wheel on a parapet 35× at −109 m (2937, 3356) 0.85 m up). #61: pass.
- b2 ((a) ramps only, (b), (c) target = nearest way's laid edge everywhere): FAIL #1 (S12: 619 wheels on no deck — the
  nearest way was the 7-lane way after the node, "beside" it two lanes out), #19 (no deck at the I-105 entrance's
  node), #34 (parapet 14× at −98 m, the 2 m gap still there), #43 (3.25 m/s³), #61 (3.25). #13 passes ((b)).
  (c) narrowed: the way BESIDE = the way on the ramp's side of the node; and the laid edge followed ONLY along the
  side-by-side stretch (side), the blend beyond starting from the edge where the stretch ends, held.
- b3 ((a), (b), narrowed (c)): 32 terminals, 1 FAIL: #34 — a wheel on a parapet 14× at −98 m (2934.5, 3354.2), 0.85 m
  up (amie-att-inglewood, anza-esa-inglewood, hueoi-att). #61 pass, S12 pass, #13 pass, #19 pass, #43 pass.
- #34's 2 m found (scratch t34.log / t34b.log: main_lane_edge ↔ ramp_lane_edge 2.06 m all along the stretch, with or
  without (c)): xsec's aux took `centre` = the ramp's map line + the ramp's OWN shift_at — which at that point still
  holds the placement handed along the ramps (c, eases) that plan() sets to 0 a few lines later (ramps laid centred).
  Without that term (XSEC_RAMPC=0) the two lane edges meet (picture b4/34-near.png) — but bench b4 (19 terminals):
  FAIL #2, #33 (a wheel on a parapet 2× at (2286.9, 2533.6), 0.88 m up: the exit #33's ramp now beside the lanes) and
  #34 (26–43 hits): the FREEWAY's outer deck-edge rail stays under the ramp's lane from the nose for ~45 m downstream.
  The rails' rule there (a rail where no deck joins at the edge's height; gore_rails is OFF since round 7) is LEFT;
  XSEC_RAMPC=0 is not the default.

## 5. Whole bake o1 (ON; b3's state; scratch world-o1, held-o1) and what followed
- o1: held 12 = the Gardena six + 6 routes ALL at #34 (a wheel on a parapet 14–15× at (2934.5, 3354.2), 0.85 m up:
  anza-att-inglewood, hueoi-att, amie-att-inglewood, anza-esa-inglewood, amie-esa-inglewood, hueoi-esa). The
  Hawthorne exit's 9 routes, the slope route (amie-att-hawthorne), S12 clean. Audits (the conductor's reading): edge_open
  0, reds 0, directions overlapping 8247.5 → 0 m; WORSE than OFF: terminal_paving overlap 1829 → 1931, ways that join
  lying over one another > 3 cm 3 → 18, decks meeting with a gap 1 → 5, paint "terminals whose nose is not described"
  10 → 17.
- (d) XSEC_RAMPC=0 is now the default with ON (§4: the lanes' edges meet at #34).
- (e) world.lane_rails, the conductor's rule (02:11): A RAIL NEVER STANDS IN A LAID LANE. After the last gore_rails,
  with ON: a deck edge's segment with a parapet or rail whose whole length (every 0.5 m) lies in another freeway's or
  ramp's laid lanes (map line + shift_at, tw + 0.3 m either side) at its level (|Δy| < 0.5 m) loses it; a point's
  parapet bit shared with a kept segment becomes that segment's RAIL bit. Counted: counts "xsec: rail left out: a lane
  lies on it" (points, m, places). First tried per POINT (the point and the half-segments' middles): 2.3 m pieces of
  edge left open past each removed point (bench #2/#33/#34: 9–16 m of open edge) — per segment: 0.
- (f) route(): the S onto/off the freeway at a terminal with a side-by-side stretch keeps the length the jerk limit
  asks at the ramp's speed ((60·3.66·v³/2.5)^(1/3), 74 m at 18 m/s); what the ramp's piece lacks (#34: 24 m left after
  the S where two ramps join) is taken past the node over the lane the map adds (drops) there, its way and the first
  half of its 50:1 taper. #34 before: k ±0.02 /m, 3.62–3.74 m/s³ at 35 km/h (with the old ramp term ±0.032 — hidden
  behind its parapet fault); 50 m (the way only): 3.85 at 60 km/h; with half the taper: pass.
- Bench #34, #33, #2 (b8): pass, no open edge. Full bench b9 and whole bake o2 started side by side at 02:17
  (the 3 terminals benched first; the 32 run with the bake for time).

## 6. Whole bakes o2, o3 (ON) and the rail rule's level
- b9 (full bench, 32 terminals the routes pass, with (d)–(f)): 0 FAIL.
- o2: held 5 (all of the Gardena six; gardena-2112-esa free) — but edge_open 0 → 72.6 m in 9 places: lane_rails took
  |Δy| < 0.5 m as "one level" while the edges' audit calls a drop of more than KERB_UP (0.15 m) open.
- o3 (lane_rails at KERB_UP; rails kept in a lane off-level counted: 6 places): held 6 = EXACTLY the Gardena six
  (03:12). edge_open still 5 places, 24.4 m ((2461.9, −2002.5), (2422.8, −2002.2), (2424.8, −775.2), (4173.9, 4429.4),
  (4995.3, 5767.8)): there the lane's line says "lane" but the drawn decks do not meet. Now a rail goes only where its
  edge is also JOINED by the edges' audit's own test (beside(): another deck's surface at its level FILL_SEAM out).
  Bench #34, #33: pass. Whole bake o4 started 03:13.
- Audits o3 against main (687f1464, OFF), the worse ones (decision 2 — to be mended or explained before the default):
  terminal_paving overlap 1829 → 2011 points (terminals with a rail 44 → 55, rail points 490 → 411, gap 56 → 29);
  decks: ways that join lying over one another > 3 cm 3 → 21 (0.03–0.08 m at ramp joins), decks meeting with a gap
  1 → 5; paint: loose ends at terminals 12 → 22, terminals whose nose is not described 10 → 16, gore EXIT panels 1 → 0
  (exits whose panel has no free place 20 → 23), signs without their panel 1 → 2 (o1); edge_open 0 → 5 places (o3).
  Better: directions overlapping 8247.5 → 0 m, terminal_paving gap 56 → 29, deck lines on another road's lanes
  4047 → 1638 m, edge lines across a ramp's mouth 3411 → 1302 m, terminals painted 66 → 67, paint off the paving
  177 → 108 m², triangles spanning two decks 39 → 18.

## 7. After ON held the six (o3, o4): the surface at the joins
- o4 (rail only where truly joined): held 6 = the six; edge_open 0; fill_open 1 → 9 (lane_rails ran after the fill's
  closing walls, which close only sides with no parapet) → lane_rails moved before walls_closing_fill (o5).
- The conductor's pictures of the merged ON build (03:37; /home/claude/esa/w8/merge/pics/sheets/a1.png, a2.png, LOOKED
  at): from above better (lane lines straight through joints at S07, S12's edge one curve, I-405's median, two
  yellows, barrier); from the driver's eye at S07 and S12 a dark, stepped, striped patch on the lanes ahead — the
  side-by-side stretch's two decks on one another, the dark shoulder showing through. CAUSE: terminal_sides' drawing-in
  is off map-wide since round 7 bake 6 (DESCRIBE_ONLY = True) — no deck ever yielded; the overlap was concrete on
  concrete with OFF. RULE (ON): DESCRIBE_ONLY = not ON; a freeway and a ramp beside it at one level as two ramps: each
  deck drawn in to the MIDDLE between the two lanes' edges (with the edges now meeting: at the lane edge; the shoulders
  come back as the lanes part toward the nose), the side opened, the edge line gives way, no 3 cm lift. The freeway's
  half is the block disabled since round 7 bake 5, now with the middle line. S07 box: 43 + 49 points yield.
- A ramp's deck taken as wholly inside its freeway's (bit 8, not drawn) only if its FAR edge is inside the freeway's
  far deck edge too (decks that meet with a gap 'hidden' 1 → 5 in o3).
- Drawn in map-wide (DESCRIBE_ONLY off, o6): bench b13 failed #0 (two ramps part at (1949.6, −718.6): a wheel on a
  parapet 3×, 0.86 m up) — the ramp–ramp drawing-in round 7 had turned off. Now with ON only a freeway and a ramp
  beside it are drawn in (DRAW_FWY); two ramps and decks at another height stay described only. Bench b14: #0–#3 pass.
- Whole bakes: o5 (lane_rails before the fill walls): held 6, edge_open 0, fill_open 3. o6 (one surface, map-wide
  drawing): held 6 = the six; terminal_paving overlap 1829 (OFF) → 1220; gap points 56 → 51; edge_open 0; fill_open
  1 → 5; decks over one another > 3 cm 3 → 18; decks meeting with a gap 1 → 5; paint nose not described 10 → 16, loose
  ends 12 → 20. o7 (freeway–ramp only, = cba720e3) baking at 04:20.

## 8. What is left (numbers from o6 unless said)
1. Holes: fill_open 1 → 5; decks meeting with a gap 1 → 5 ('hidden' ramps at (2431.8, −1686…−1731) and (3145.2,
   3534.7), and a 'leaves' at (3899.8, −1217.3) as OFF) — the far-edge test on 'whole' did not take them away: not
   found.
2. Lips: ways that join lying over one another > 3 cm 3 → 18 (0.03–0.08 m, mostly where two ramps meet: 398789097 /
   38329836, 759190624 / 759190625, 28943162 / 758006796 0.08 m …) — the heights' ties at a terminal row by row along
   the stretch: NOT done.
3. The paint's description as laid with ON: terminals whose nose is not described 10 → 16, loose ends 12 → 20–22, the
   gore EXIT panel 1 → 0 (exits whose panel has no free place 20 → 23) — NOT done (terminal_sides' rows are taken with
   the lanes as laid; why six more noses are not found there is not found).
4. Bench: its reference routes are xsec2's n6 dump (rule ON then); with the routes of o6/o7 as reference it should be
   run again before it is trusted further (decision 4).
GUESSED: AUX_J 2.5 m/s³; the S's length at the ramp's posted speed; half the 50:1 taper usable for the S (HDM 504.2
not read); the 0.3 m wheel margin and KERB_UP as "one level" for a rail in a lane (the conductor's rule's figures).
- o7 (= cba720e3, freeway–ramp drawn in only): held 6 = the Gardena six; audits as o6 (overlap 1220, gap 51, edge_open
  0, fill_open 5, decks > 3 cm 18, decks gap 5, noses not described 16, loose ends 20, terminals painted 67). Bench
  b14 on this code (#0, #1, #2, #3, #8): pass.

## 9. The conductor's pictures of o6 (04:43; sheets b1–b3, b3 LOOKED at) and the last mend
- DECISION (conductor): ON the default for this round on o7's rule; he merges ai/w8-xsec + the ON-default change
  (507ed7bd on ai/w8-xsec-on) and makes the default bake, the browser runs and the pictures.
- (g) tilework.js: inside a terminal — where its description gives a side's edge line way (paint's bits 51/52 on the
  deck's points, for freeway–ramp and ramp–ramp alike) — the shoulder on that side takes the lanes' own colour, so
  what two decks lay on one another (two ramps that part or join, still drawn whole; the wedge to the nose) is the same
  colour, not the dark shoulder through the other's lanes (S10 in b2; the dark wedge at S07, S12). With OFF (shoulder =
  concrete) nothing changes. NOT looked at: no pictures made by me (the conductor's).
- LEFT: I-405's median top is a tan slab between the dark shoulders (I405xs, b3) — not found which face that is (the
  ground between the two decks, or the median's top) — NOT mended; the gore apron itself is concrete already (CONC.fwy;
  asphalt where its ramp is asphalt is not done: ga carries no surface); small steps of the drawn-in edge at S07 from
  above (decimetre rounding of TL/TR per row) — NOT smoothed. Holes (fill_open 5, deck gaps 5), lips (18), the paint's
  description (noses 16, loose ends 20) as §8.
