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
