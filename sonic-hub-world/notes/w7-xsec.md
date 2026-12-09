# w7-xsec (round 7, worker `xsec`, 9/12/2026 from 00:58 VN; branch ai/w7-xsec from ai/w7-freeway 1408981 "bake 10")

Brief /home/claude/esa/w7/xsec-brief.md. Scratch /home/claude/esa/w7/xsec (bench outputs b-*/, bake logs, cache/).

## 1. The bench (data/bench.py, tools/bench-feel.mjs)
- One terminal (index.json `terminals` number, or `@x,z`, or `routes` / `all`): world.py's own build() over a box of
  ±750 m about its node, the heights the WHOLE map's height system gives (solved once, cached by the rule's files and
  XSEC_ON), ground_with_cuts; every route of the last bake through the node made again as a short route (620 m before,
  320 m after, between the map's nodes on the route's own ways) with route(); in the zone (±250 m along the route
  from the node): the bake's wheels / parapet / pavement audits, and the drive with drive.js (bench-feel.mjs, the
  limits of route-feel.json); a picture from above. One process a terminal.
- The switch: `XSEC_ON=1` in the environment turns the cross-section rule on as `freeway` left it (xsec.ON → SHIFTS,
  TABLE; world.DECK_TAPER 50) — for the bench and for a bake, no edit.
- Short routes in the whole route's lanes: a short route starts and ends mid-way, so route()'s lane plan does not know
  the lane the whole route was in (on I-405 the car comes in on the left and moves right lane by lane: att-amie at
  the Inglewood exit 14.7 m off). world.LANE_HINT (None in a bake): on a freeway leg each point's lane, on a ramp each
  piece's first and last lane, is the one nearest the last bake's line there. With it the short routes lie within
  0.2–1 m of the whole routes in the zone (5 m at the S12 merge, where the lanes are added).
- Ground: the whole browser file on bake 10 (this tree, 1408981 + nothing): 265 of 266, 1 FAIL — "bridges: below the
  ground … every ray meets a face from its front": 1737 rays (2853 on bake 9), att-amie-inglewood 2546 m (2216, −652)
  and on: the tunnel's approach (freeway's guardrail / slope faces). (scratch whole10.log)

## 2. Faults the bench found in freeway's rule (XSEC_ON=1) — and mended
- heights_sys._ties: `lat` is + to the RIGHT of the other way (x east, z south); the shifts were added as if + were
  left — wrong by twice the two shifts. With the rule on an exit beside I-405 (moved 2.4 m towards it) was not tied to
  it and dipped under its deck: #79 (Inglewood exit) wheels 0.09–0.12 m up ×391, a rail on the overlap the path
  crosses. Fixed (no effect with the rule off: shifts 0).
- Ties held up to the physical nose with the rule on (the lanes 7 m apart, NOSE; HDM 504.2's paved gore to the 23-ft
  point): the ramp's surface is the mainline's until there.
- xsec.aux (a ramp's lanes beside its freeway's outer lanes: freeway's) was eased way by way and held up to the need by
  a max(): kinks in the line's curvature — #76 (Hawthorne exit) sideways jerk 4.94 m/s³ (freeway's bake 5: 4.97 at the
  same place). Now eased along the ramp's CHAIN as one curve: the need held AUX_HOLD 30 m past either way (running
  max), then a Gaussian of AUX_SIGMA 35 m (GUESSED; bench-tuned). XSEC_AUX=1 turns it on (with XSEC_ON=1).

## 3. A new audit: the terminals' paving (world.terminal_paving → index.json `terminal_paving`, `terminal_paving_at`)
For every described terminal, from the node to the nose (where the two lanes' near edges are NOSE_GAP 7.0 m apart —
HDM 504.2's 23-ft point; the description's rows cut there), every 2 m across between the two lanes' near edges, on the
decks as the page draws them (decks.Down, raw heights): a GAP or slit (no deck), an OVERLAP (two decks' surfaces within
3 cm of each other over one point: two strips lying on one another), a RAIL (a parapet segment, world.parapets, whose
middle lies between the two lanes' near edges before the nose: a barrier's end between lanes that join). The bench
reports it per terminal. First reading at #79 (Inglewood exit): off — overlap 37 points, gap 1, rail 12; on + aux —
overlap 25, rail 11 (the rails: the gore's V where the freeway's and the ramp's decks part, at one height, before the
lanes are 7 m apart — the paved gore of the standard is not paved here).

## 4. The terminal as one surface: the paved gore (world.gore_aprons, gore_rails; tiles' `ga`; tilework.js; decks.py)
- Cause (bench pictures, #79 Inglewood exit, as delivered): from where the ramp's lanes run beside the freeway's to the
  nose the two decks are two strips; where their edges part (lanes 4.3 m apart: shoulders 3.05 + 1.22) a V opens
  BEFORE the nose (lanes 7 m apart), a hole with a rail on each side — "a barrier's end between lanes that join" — and
  in the delivered state a slit where the ramp's deck is drawn in.
- Rule: from the side-by-side row to the nose the paving between the two lanes' near edges is ONE polygon (`ga`: rows
  of the two edges with the decks' heights there), drawn 1 cm under the decks (their shoulders show where they cover
  it; in the V it is the surface); no rail on a deck's edge over it. Heights: the ramp is tied to the main road's
  surface to the nose (heights_sys NOSE), so the two edges are at one height.
- NOT done: the two strips still lie on one another where the ramp's lanes overlap the freeway's shoulder (the paving
  audit's `overlap`); the brief's full apron (the strips ending on shared vertices at the zone's ends, the apron's
  outline the only edges) is LEFT — the gore polygon is the step that removes the holes and the rails before the nose.
- The description (paint's request): terminals_whole — rows taken on along the ramp's chain of ways to the nose,
  two ramps that part or join described once, none of fewer than 3 rows (index.json `terminals_whole` counts).

## 5. The bench against whole bakes
- OFF (snapshot of b4000442's rule = bake 10's): the 42 terminals the 44 offered routes pass (scratch p-off/): no route
  fault in any zone — as bake 10, which held none there (its 8 held are the Gardena routes, causes away from any
  terminal). 8 terminals came out "FAIL" for the bench's own reason only (a short route's end on a lot found no node;
  #51 a short route that took another way) — mended (an end on a lot snaps to the map's nearest node, as route()'s
  plan does). Times: 25–60 s a terminal with the machine shared, up to 270 s in the I-105/I-405 knot (#0, #2).

## 6. Resumed 9/12 09:00 (the server stopped 02:53) — the rule ON, whole bakes
- Baseline (freeway's rule as it was, XSEC_ON=1 on b4000442's snapshot; scratch world-on, bake-on3.log): 37 held —
  freeway's number reproduced. Their faults cluster at the Inglewood exit (2900, 3400), the Hawthorne exit
  (3700, 4100), the Hawthorne entrance north (3950, 4250), I-405 joints (3000, 3400) and (3350, 3750), #51, #72, #65.
  The bench on the same rule (scratch p-on, the terminals it reached before the stop) failed #79 and #76 with the
  bake's own faults (the parapet the exit's path crosses at (2918, 3403) / (3727, 4097)).
- 82d09c2 (rule on + aux + ties' sign + gore): whole bake (bake-final2): still 37 held, but the two exits clean; left:
  the S12 merge (18 routes: the S between the connector's lane and the freeway's laid 70 m back over the gore, off the
  connector's deck at (2245, 855)), the Inglewood Ave entrance north (6), the Hawthorne entrance north (joint slivers),
  and the wheel sawn after the entrances. Open edges 0 → 1040 m (the gore's rails taken off a segment too many).
- Mended (rule): at a terminal laid by design the car keeps the lane the ramp's lane becomes — the S wholly on the
  freeway after an entrance's node, before an exit's; deck ends reach 3 dm past every joint (squared or not); a gore's
  rail is taken off only where both its segments lie over the gore.
- The bench was wrong once: with the lane hint read off the bake-10 (rule off) routes it passed #1 where the whole bake
  with the rule on failed — the hint chose the connector's right lane, the whole route the left one. Now the hint reads
  a bake's HELD_DUMP made with the rule on (BENCH_REF_ROUTES): it fails #1 as the bake did, and passes after the mend.

## 7. The tunnel's approach seen from behind (bake 10's browser FAIL, now mine)
The check's own code replayed in node on the tiles (scratch js/rays.mjs): 1737 rays from behind — the ground's
underside (567) and the backs of walls and barriers 100–170 m off, seen past the END of a planted slope where the next
stretch has a wall or a mouth (the slope's end, its guardrail's ends and the wall-top barrier's ends were open). Each
end now closed by a face each way, 3 cm apart (tilework.js): 1737 → 1 on bake 10's tiles (a ray grazing a corner).

## 8. What the rule ON still needs (for the next round; XSEC_ON=1, aux on with it)
Whole bakes with it on (scratch): baseline (freeway's rule) 37 held; bake-final2 (aux, ties' sign, gore) 37 — the
Inglewood (#79, node at (2836.7, 3314.7), exit 771216386 from I-405 S 771216387) and Hawthorne (#76, (3674.1, 4033.0),
exit 771216378) exits clean; bake-final3 (+ the S kept on the freeway at aux terminals, deck ends 3 dm past joints):
26 held = the Gardena 8 + 18 at ONE place:
- S12, the connector 121195126 joining I-405 S 49218175 at node (2258.7, 905.7) (terminal #1 of bake 10's list; its
  nose (2243.4, 858.4)): the wheel sawn — sideways jerk 4.0–4.1 m/s³ (limit 3) at s 4158 (z ≈ 885, 20 m before the
  node) at 45–46 km/h: att-anza-1a/1b/1c, 2a/2b/2c, att-amie, att-amie-inglewood, att-hueoi, esa-hueoi (4614 m),
  esa-amie-*, esa-anza-* (inglewood and hawthorne, 3 each). Cause: the aux move here is large (the map's line runs
  17° into the freeway's middle: 2.3 → 13.9 m over the connector's 92 m) and its Gaussian, cut off at the node, leaves
  the ramp's lane NOT parallel to the freeway's outer lane there — the route's curvature swings −7·10⁻³ → +12·10⁻³ /m
  over 18 m (held-final3/att-anza-1a.json, k at s 4146–4170).
  Tried: (a) the S back-cut 8 m short of the nose instead of 5 m — no change at S12 (the kink is in the ramp's lane,
  not the S); it cut over the gore at two entrances north (below). (b) the ramp's lane change on a ramp over 5 s,
  quintic — no change (no lane change there). (c) the move run on past the node by its point reflection (keeps value
  and slope at the node): S12 4.04 → 3.15 m/s³ (still over), but broke the two entrances north: Inglewood Ave entrance
  north #40 (node (2854.1, 3304.5), ramp 758006785 → I-405 N 758006787): a wheel on a parapet 47 times at
  (2843, 3276), line 1.81 m off the pavement, jerk 4.78 at 65 km/h (anza-att-inglewood s 6246 / 11501,
  amie-att-inglewood 7616 / 12872); and the I-105 entrance #46 (node (1521.4, −876.7), ramp 759190620): jerk 6.1 at
  48 km/h (amie-att-inglewood 12899, amie-att-hawthorne 12278, at (1500.9, −886.1)). (c) is in the code for entrances
  (xsec.py, `e == 1`), (a) is undone (back = 5 m).
- Next: derive lengths from the limit, not fixed σ: a quintic S of lateral d at v needs L ≥ (60·d·v³/J)^(1/3) for
  sideways jerk J (S12: d ≈ 11.6 m, v 13 m/s, J 2.5 → L ≈ 116 m, against the connector's 92 m — so the aux move must
  start on the way BEFORE 121195126 and run along the chain; the chain walk does that, but the hold/σ must follow L).
  Constrain the move at the node to the freeway's direction (value AND slope given) rather than reflecting it; check
  each entrance with the bench (BENCH_REF_ROUTES = a rule-on HELD_DUMP, held-final3) before baking.
- Also with ON: paving audit (bake-final3) overlap 1320 points / rail 92 / gap 43; joins whose edge steps 13 (1.83 m,
  half a lane, at bends over 15° with no taper — freeway's NOTAPER, xsec_steps lists them); lanes out of width 27;
  directions' overlap 8247.5 → 0 m; the median and its barrier come with it. Taking the gore's rails off
  (GORE_RAILS_OFF) opened 718–1040 m of edge beyond gores: the gore polygon from the description's rows is not exact.
- The bench's fidelity: its short routes start from rest; at S12 it measured 2.24 m/s³ at 38 km/h where the whole
  route had 4.1 at 45 km/h (v³ ×1.66) — it passed what the bake failed. Start the short route at the whole route's
  speed (drive.js state v) before trusting it on an entrance.

## 9. In the tiles as delivered (rule OFF, 8d3ac1c2) vs only with the rule ON
- OFF, new at a terminal: the paved gore `ga` (68 terminals described, 55 with a nose → a gore each), lying 1 cm under
  the decks, rails on the deck edges over it kept; the description made whole (index.json `terminals`, 68: chain-followed,
  pairs once); the open cut's slope ends, guardrail ends and wall-top barrier ends closed (page); audits
  `terminal_paving`, `terminals_whole`. No aux lanes, no moved carriageways, no median, shoulders the lanes' concrete.
- Only with ON: carriageways from `placement`, Table 302.1 shoulders (dark asphalt), I-405's directions apart with the
  paved median and its barrier, the aux lane (ramps beside the outer lanes), ties to the nose, the S kept on the
  freeway at aux terminals, deck ends 3 dm past joints, the entrance's reflected ease.

## 10. Numbers of the delivered bake (8d3ac1c2, scratch bake-off2.log)
held 8 (the Gardena 8; routes unchanged from bake 10); parapet audit open edge 0 m, ends open 0; decks' audits as bake
10; cuts all 0; terminal_paving: 68 looked at, overlap 1829 points (68), rail 490 (44), gap 56 (7); rays from behind
at the tunnel (the browser check replayed in node on these tiles): 1 (bake 10: 1737). Browser runs NOT made on it.
