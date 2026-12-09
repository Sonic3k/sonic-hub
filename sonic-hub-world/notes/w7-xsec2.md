# w7-xsec2 (round 7, worker `xsec2`, 9/12/2026 from 12:03 VN; branch ai/w7-xsec2 from ai/w7-int a983bab7)

Brief /home/claude/esa/w7/xsec2-brief.md. Scratch /home/claude/esa/w7/xsec2. Goal: XSEC_ON=1 holds no more routes than OFF
(the Gardena seven), no audit worse; then ON the default.

## 1. The bench at the route's real speed (bench.py, tools/bench-feel.mjs)
- Cause: a short route started from rest; at S12 it came to the merge at 38 km/h where the whole route is at 45
  (sideways jerk grows with v³: 2.24 against 4.1 m/s³) — the bench passed what the bake failed.
- Now: bench-feel.mjs drives the WHOLE reference route (the file of BENCH_REF_ROUTES, else the last bake's) from its
  start as the bake does, takes its speed at the point nearest the short route's start, and begins the short route
  there AT that speed (drive.js jump(0), then v; the sideways push's previous value is the one the wheel there gives).
  Each row's `feel.v0` says the speed it began at.
- The old construction is kept behind switches for the proof only: XSEC_BELL=1 (xsec's bell), XSEC_REFLECT=0 (without
  its variant (c), the reflection past the node). The bench's cache key carries them.
- Proof (12:20, scratch p1/p1b/p2): xsec's rule as delivered (bell + (c)), reference = whole bake t5 (same rule):
  #34 Inglewood Ave entrance north (node (2854.1, 3304.5); brief's "#40"): a wheel meets a parapet 48 times at
  (2843.3, 3276.1), the line 1.81 m off the paving — t5: 48 times at (2843.4, 3276.2), 1.81 m: the same.
  #40 the I-105 entrance (node (1521.4, −876.7); brief's "#46"): 4.19 m/s³ at 65 km/h — t5 4.77 at 65 (−12 %).
  S12 (#1): 2.88 at 50 km/h — t5 3.15 at 52 (−9 %).
  Bell WITHOUT (c) against bake-final3 (S12 4.0–4.1 at 45–46): the bench gave 2.25 at 38 km/h — NOT reproduced: the
  short route took the connector's other lane (the lane hint, read off final3's line, picks the nearest lane of
  THIS build: final3's code is not this tree's — merged since; the short route lies 3.6 m left of the whole one at
  −100 m and runs straight into the outer lane, the whole one merges from the lane beside over 200 m). So the speed
  is now right; the lane is right only where the reference bake was made by the same code. Hence the bench is proved
  again against a whole bake of THIS code with the new construction (n1, §3).

## 2. The construction (xsec.py, the aux block; XSEC_ON=1)
- At each terminal (a ramp's end at a node of its freeway) the ramp's chain of ways is walked from the node; at each
  sample E = (T − the map line's place across the freeway) / cos θ: the move that puts the ramp's lanes' middle at T
  (beside the freeway's outer lanes), measured across the freeway, along the ramp's normal (θ the slant).
- For AUX_SIDE m from the node the move is E itself: the lane IS the freeway's line offset (parallel by construction).
  AUX_SIDE per terminal = the length of the lane change the route makes there, a quintic S: (60·d·v³/J)^(1/3), d the
  ramp's far lane to the freeway's lane beside (tw/2 + 3.66/2), v the ramp's posted speed (map maxspeed, else world.py
  ROAD's class speed: 18 m/s for a link), J = 2.5 m/s³ — the auxiliary lane (HDM 504.2's acceleration / deceleration
  lane; its figures NOT read: the length here is the jerk limit's, not the standard's).
- Beyond, one septic blend w = 1 − (35u⁴ − 84u⁵ + 70u⁶ − 20u⁷) from E to the map's line (move w·E), its length
  L = (52.5·d·v³/J)^(1/3), d = |E| where it begins. No fixed σ. Where the map's line leaves its freeway's reach (90 m,
  or E jumps: the nearest freeway segment changes), the blend ends there and is counted (audit `xsec` "blends shorter
  than the limit asks"). Two terminals on one short chain: their moves added (each smooth).
- First bake (n1, AUX_SIDE 0 then): S12 clean (bench 1.63 m/s³ at 65 km/h; whole bake no fault there), the I-105
  entrance (#40) clean; held 31 — new faults at the Inglewood exit (4.6 m/s³ at 54 km/h, 14 m before the node: the
  S into the exit lane squeezed), the Hawthorne exit (3.02–3.06 at 64), and the Inglewood Ave entrance north (#34):
  the route's S laid on the freeway PAST the node where the freeway's deck has no lane beside: 78 wheels on no deck,
  a parapet, 3.75 m/s³. Bench (same code) against it: #34 the same 78 / 74 / 2.46 m / 3.76; #61 3.07 vs 3.02–3.06.
- So: the route's S is laid on the side-by-side stretch, the ramp's side of the node (world.py: xs['side']), 5 m
  into the freeway's side. Bench (n-b, ref held-n1): #34 better (23 wheels on no deck, no jerk), #64 Inglewood exit
  passes, #40 passes — but S12 FAILS (a parapet at −111 m, 4.23 m/s³) and #61 the Hawthorne exit worse (its ramp is
  111 m before two ramps part: side 80 + blend 30, the blend too short: a parapet, 3.83).
- Why S12 differed: there the MAP adds the lane — I-405 S goes from 5 lanes to 7 at the node for 166 m (the connector's
  two lanes): the lane beside is the freeway's own; at #34 the map adds one lane for 29 m only. One rule (xsec.py):
  the S lies on the freeway's own lane beside where the way on the ramp's side of the node is wider than the other for
  at least the S's length (then side 0, the S as xsec laid it on the freeway), else on the ramp's side-by-side stretch
  (side = the S's length); the blend keeps the length it needs first, the stretch gets what the chain has left, and
  under half the S's length the S goes on the freeway after all (counted). Probe: 22 terminals S on the freeway, 33
  on the ramp, 13 stretches shorter than asked.

## 3. Whole bakes with XSEC_ON=1 (scratch world-nN, held-nN; OFF = a983bab7: 7 held, the Gardena seven)
- n1 (offset + blend, side 0, S on the freeway as xsec laid it): 31 held. S12 clean. New: Inglewood exit 4.6 m/s³,
  Hawthorne exit 3.02–3.06, Inglewood Ave entrance north (#34) off the deck.
- n2 (S on the paved side-by-side stretch, by the rule of §2): 21 held = the Gardena 7 + the Hawthorne exit (#61:
  3.02–3.07 m/s³ at 64 km/h, 18 m past the node; 8 routes) + #34 (9–37 wheels on no deck 16 m past the node, a
  parapet; 6 routes). Audits n2 against OFF: terminal_paving overlap 1829 → 2060 (worse), gap 56 → 42, rail 490 → 342;
  xsec directions overlapping 8247.5 → 0 m, lanes out of width 18 → 3, joins whose edge steps 0 → 13 (+10 "other edge")
  — the NOTAPER bends; paint terminals painted 66 → 68, loose ends 12 → 10; decks: ways that join lying over one
  another > 3 cm 3 → 17, decks meeting with a gap 1 → 5, clearances short 23 → 24; edge_open 0, ends_open 0.
- n2b (tried: at #34 the ramp laid on the through lanes) 25 held: its lane crossed the gore's rail at the nose — the
  bench (n-d) had said so (37 parapet hits there; the bake 34–37). Undone.
- #34's cause: the map adds a 6th lane for 29 m at the node; the route came in on it (fwy_offsets: the outermost lane)
  and ran off the deck where it ends. Rule: a lane the map adds (drops) at the node for less than the S's length is no
  lane to change into: the car comes in on (leaves from) the through lane beside it (xs['skip'] → fwy_offsets).
- #61's cause: NOT the blend's length (J 2.0 on the bench: 3.09, no better). The ramp parts in two 111 m from the
  node; the chain walk now goes on along every branch (never shorter than up to the first parting).
- NOTAPER: at the 13 joins at a bend over 15° the DECK now tapers into the bend as anywhere (no lane does: usable()).
- n3 (skip + branches + NOTAPER taper): 21 held. xsec's join steps 13 / 10 → 0 (tapered). #34's routes now "do not go
  straight" — the path looped (k 0.24 /m) at the node: fwy_offsets' skip counted the lane from the right on EVERY way,
  so past the 6-lane way it named a lane one further left. Mended: the skip holds on the added (dropped) way only.
- n4 (+ the per-way skip; + no exit/entrance cut of a ramp laid by design): 25 held — the no-cut opened new faults at
  (3273, 3652) on I-405 N (a parapet); #34's loops gone, but a wheel on the gore's rail at (2937, 3356), 110 m before
  the node (bench the same: 27 hits). No-cut is OFF (XSEC_NOCUT=1 to try).
- #61, the Hawthorne Blvd exit, what the formula leaves out — tried on the bench, each against 3.07 m/s³: J 2.0 → 3.03–
  3.09; the slant terms of (w·E)''' in the blend's length (move_jerk: E fitted by a quadratic) → L 107.6 → 110.5, no
  change; a blend begun before the node where the chain is short → no change; the move sampled every 2 m and at the
  map's vertices → 3.07; the blend begun only where the map's line has come out to the offset → 3.18 (off:
  XSEC_BSTART). The left-then-right (k −0.0055 /m at +21 m, +0.003 at +57 m, 64 km/h) is the same in every variant:
  it is NOT the aux move. Left: find it — candidates the S's end on the ramp (Db 5 m, blend()'s run-back of B) and the
  leg's smoothing passes; the OFF route has no such dip there (its ramp line is cut 27 m in by the exit heuristic).
- n5 (on the merged base; + moves sampled every 2 m and at the map's vertices, + the blend's length from the move's
  third derivative, + blends begun before the node where the chain is short): 35 held — new: the first on-ramp to
  I-105 at (903, −813) 565–650 wheels on no deck, and (4032, 4244). All three are now behind switches, OFF
  (XSEC_DENSE, XSEC_SLANT, XSEC_PRE); n6 = n3's rule + the per-way skip, the last whole bake.
- n6 (n3's rule + the per-way skip, on the merged base 8b04e154; scratch world-n6, held-n6): 17 held against OFF's 6 =
  the six + esa-gardena-2112 (3.06 m/s³ at the Hawthorne exit) + the Hawthorne Blvd exit #61 (att-anza-2a/2b/2c,
  att-amie, esa-anza-hawthorne ×3, esa-amie-hawthorne: 3.02–3.05 m/s³ at 64 km/h, node + 15 m, limit 3) + #34
  anza-att-inglewood (a wheel on a parapet twice, 0.25 m up, at (2847, 3278)) + amie-att-hawthorne (a change of slope
  over the freeways 1.52 m/s², limit 1.5). S12 clean (all 18 routes of xsec's bake-final3 there pass), the I-105
  entrance clean, the Inglewood exit clean.
  Audits n6 against OFF (8b04e154): reds 0; edge_open 0 m, ends_open 0; terminal_paving overlap 1829 → 2060 (WORSE),
  gap 56 → 42, rail 490 → 342; xsec: directions overlapping 8247.5 → 0 m, lanes out of width 18 → 3, joins whose edge
  steps 0 (the NOTAPER bends tapered); paint: terminals painted 66 → 68, loose ends 12 → 10, lines across a ramp's
  mouth and on another road's lanes (before the rule) 3409 → 1781 m and 4046 → 2436 m, signs without their panel
  1 → 2 (WORSE); decks: ways that join lying over one another > 3 cm 3 → 17 (WORSE; 0.03–0.08 m, one 0.22 m as OFF),
  decks meeting with a gap 1 → 5 (WORSE).

## 4. Decision (15:30) and what is left
ON does NOT hold: 17 > 6, and four audits are worse. The default stays OFF (xsec.ON, bench.py's ON); with XSEC_ON
unset the bake is the merged one tile for tile (every change here is behind XSEC_ON; only the `xsec` audit's rule
counts gain the new lines). Left, in order:
1. #61 Hawthorne Blvd exit (node (3674.1, 4033.0), ramp 771216378; 9 routes): 3.02–3.07 m/s³ against 3 at node + 15 m,
   64 km/h — a left-then-right in the route's line (k −0.0055 /m at +21 m) that is the same whatever the aux move does
   (5 variants, above): look at the S's end on the ramp (Db 5 m) and blend()'s run-back of B; OFF has no dip there.
2. #34 Inglewood Ave entrance north (node (2854.1, 3304.5)): T taken from the map's 29 m 6-lane way while the ramp's
   deck is drawn in to the 5-lane way's edge (terminal_sides) — one of them must follow the other.
3. amie-att-hawthorne: a change of slope over the freeways 1.52 m/s² (limit 1.5): the heights' ties with the rule on.
4. Audits: terminal_paving overlap (the strips on one another in the side-by-side stretch — the brief's apron);
   decks lying on one another / with a gap at joins (cm; heights' ties); a sign without its panel.
GUESSED: AUX_J 2.5 m/s³ (a margin under the gate), the ramp's speed for the lengths = its posted speed (the class's
65 km/h where the map has none), the side-by-side stretch = the jerk limit's length (HDM 504.2 figures not read).
- #34, the Inglewood Ave entrance north, left: the ramp's lane is laid at T of the 6-lane way (the map's 29 m added
  lane) while terminal_sides draws the ramp's deck in to the 5-lane way's outer lane edge — the rail on that edge is
  within the car's track 110 m before the node. Laying T on the through lanes (n2b) moved the hit to the nose.
