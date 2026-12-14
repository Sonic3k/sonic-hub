# w9-xsec5 (round 9, worker `xsec5`, 14/12/2026 from 03:11 VN; branch ai/w9-xsec = main 985d82ca)

Brief /home/claude/esa/w9/xsec5-brief.md. Scratch /home/claude/esa/w9/xsec5 (decks_at.py: a tile's decks near a point;
medgap.py / medgap2.py: the strip between the two directions' left edges as drawn; fillopen.py: the fill_open audit
replayed with the detail of each open half metre; probe.py: a box build's carriageways near a point, PROBE_OUT= its tiles).

## A. I-405's median: the "tan slab"

- WHICH FACE: the median barrier's traffic face — tilework.js 446–449 (bit 31: each direction draws its half, foot
  0.3 m in from the deck's left edge, top 0.08 m, 0.81 m high, CONC.median 0.84 grey). Not the ground, not a median
  strip's top, not a fill's crown: at the picture's place (2341, 2826) the two directions' decks meet at the barrier
  (tile 4_5 f#2 / f#5: 5 lanes, left edge 11.6 m from the lanes' middle = 9.15 lanes + 2.45 m shoulder to the barrier's
  foot; median ≈ 4.9 m + barrier, the `seen` 5 m). The dark shoulder is paved to the barrier's foot already.
- Shown by pictures (scratch pics-a0 = 18:00 "chieu", the page's default hour; pics-a0n = 12:00; sheets a0.png,
  a0n.png; LOOKED at): from above at 20 m the tan is a 0.2 m strip at the barrier, the other shoulder in its shadow
  (blue); from an eye 1.8 m over the deck beside it the tan band is the face standing up. Pixel at the face: 18:00
  (160, 119, 85), the lanes beside (131, 120, 123); 12:00 (82, 83, 81) — the same face dark. So: grey concrete lit by
  the low orange sun from the west, at the angle of a Type 60's face (its normal 0.9 across, 0.42 up). Every parapet
  (CONC.rail 0.86) reads the same in that light (the far parapet in a0's oblique). Nothing in the geometry to mend at
  the picture's place; the light is the engine's (engine/light.js, not this item's).
- Map-wide (medgap2.py on main's tiles): of 3476 deck points with the median bit, 3253 have the other direction's
  left edge within 0.3 m (2447 within 0.1); 26 within 0.3–3 m; 99 at 3–25 m and 98 with no other edge at their level —
  all of the latter at x ≈ 2453, z −1930 … −280 (and the end of I-405 at (5009.8, 5759.5)).
- CAUSE there (probe.py at (2453.6, −700)): a THIRD carriageway lies in the median — way 1453541198, motorway, ref
  "I 405 EXPR", 1 lane — between I-405 S (642337659, 5 lanes, h 5.79) and I-405 N (1343732183, 6 lanes, h 6.60). The
  pairing (refs equal: "I 405") found the two directions 10.1 m apart at their lanes' edges (≤ PAVED 12 m), so both
  were paved to the middle and the barrier put there: on the EXPR way's line, and the two decks meeting at it 0.81 m
  apart in height.
- RULE 1 — TRIED AND TAKEN OUT (whole bake a1): it took fill_open 5 → 1, but in the EXPR corridor it made terminal
  paving overlap 1224 → 1246 (all +22 at x 2350–2455, z −750 / −1100 / −1500), folds 2 → 4 ((2455.4, −1511.4) a 15 m
  "I 405 EXPR" link, (2455.9, −1115.7)), clearances short deck over deck 23 → 24 ((2423.6, −1971.5) 0.13 m) — the
  EXPR's own decks and links meet I-405's left shoulders there at other heights; what the median is beside a third
  carriageway at another height is a question of the source data (the map's EXPR ways and their heights), LEFT. The
  rule as it was tried (xsec.py, the gaps loop): a sample where any other carriageway's LAID line (map + shift) crosses the segment
  between the two directions' laid lines has no paved median (gap None: each keeps its own left shoulder; the edges'
  rules then give it its parapet/rail where it drops). Laid, not the map's: at (2386, 168) the EXPR way merging into
  I-405 S from the median side lies between the two only once moved (map lines: shift −4.99 / +4.16).
- The 26 points at 0.3–3 m: a LENS at (2377–2389, 155–235) (fill_open's (2388.5, 155.9) and (2377.2, 227.1) are its
  two ends): the two directions' median edges apart up to 1.8 m over ~60 m. Causes, from the tiles (4_0 f#1/f#13 S,
  f#18/f#24/f#26 N): (a) median_at held g from the nearest 5 m sample, measured to the other direction's FULL-width
  lanes: where the other direction's lane count changes (S 4 → 5 at the EXPR's merge) N's half stepped 4.1 → 2.5 m
  inside one piece; (b) S's 5-lane piece took a deck taper (TL, "drawn in where it runs on from a narrower one") on
  its median side from the EXPR's deck edge — 1.15 m at its start growing to 2.55 over 65 m.
- RULE 2: the barrier's foot is the MIDDLE between the two directions' innermost lanes' edges AS DRAWN: median_at
  measures the other direction at d itself (its line, or the way it runs on into) and corrects by both lane tapers
  (xsec.lane_in — now THE description of the lane taper; world.py's TLl/TRl for freeways read it); a paved median's
  edge is never drawn in (TL = 0 there). Box build (2300, 300) ±400: points of the median bit with the other edge within
  0.3 m 243 of 245 (one 0.75 m at an end (2276.8, 791.4), one 0.22 m); fill_open in the box 2 → 0.

## B2. Decks that meet with a gap, 'hidden'
- CAUSE (world.py terminal_sides): a ramp's row is left out (bit 3, "wholly within the other deck") when the middle
  line B lies beyond its near edge; xsec3's added test "and its FAR edge within the other's far deck edge" stands only
  in the branch for a freeway with the rule OFF (`q['cls'] == 'motorway' and not XS.ON`) — with ON every freeway–ramp
  pair takes the two-ramps branch, which has no far-edge test: the hidden rows reach past the other deck.
- RULE: the far-edge test in both branches (ON): left out only if its far edge lies within the other's far deck edge
  (+ 0.05 m).

## C. One joint, one row (the conductor's design; xsec4 §3, §8.2)
- What the tiles had (scratch joints.py on main's tiles): 474 piece ends meeting end to end, 5 sharing a point; 393 of
  them between pieces of one lane count; each end reached 2–4 dm past its joint (xsec4's reach_pt) — overlapping.
  OFF (xsec4's world-off): 312 joints, all on one point. merge_pieces merged 6 (OFF 253).
- Why a shared row cannot be written for every joint: tilework.js draws a freeway's lane lines from the row's point
  (−tw/2 + 3.66 k) and its lanes' edges only drawn IN (bits 32–47): a row shared by two lane counts would put the
  wider's lines 1.83 m off over its last segment. So:
- RULE (world.py one_row, structure's flush): a tile's edge cutting a way — both pieces end on its own point (no
  reach); two ways of ONE lane width end to end (joint_w's pair) — ONE point for both, rounded once (JPT): the map's
  node moved along the joint's normal by the mean of the two shifts (they agree within 0.15 m, else the reach stays);
  set BEFORE the point 2 m back is put, so both ends square to one cross-section. Ways of two widths, and an end with
  no room to be squared, keep the reach (LEFT). merge_pieces keeps the bits above 23 on the merged row (the median's
  barrier where both have it, the lanes' edges drawn in as the more, tunnel / slope / shared-line bits).
- a2: 494 ends written on one row; joints written as one piece 6 → 224; routes with a wheel on no deck 1 → 0 (the held
  att-gardena-2112's hole at (3518.8, 3911.5)); terminal paving overlap 1224 → 1172; lips > 3 cm 19 → 9; decks that
  meet with a gap 5 → 2 (with B2). The browser's joints check: run on the delivered bake (below).
- a2's fault, mended for a3: a 2-point piece with no room to square its ends (a1's 4_8 f#3, (4162.5–4170.1,
  4429.4–4434.7)) got the shared row and merged; its own slant then squared the joint 11° off the next piece's — a
  fold at (4162.4, 4444.3) and a joint gap at (4155.6, 4438.3). An end not squared keeps the reach now.

## D, D2. The lips; the joins' steps
- Lips (decks of ways that join over one another > 3 cm): 19 → 9 in a2, from C (the reach's overlap): the ten gone
  were 0.03–0.05 m at ramp joins. Left (a2): 0.03–0.22 m, among them 0.22 m at (3911.9, −1233.8) — NOT worked on.
- D2 (xsec_steps): main 2 / 1 → a2 3 / 1: the new one at (2378.5, 168.4) 1.26 m is the EXPR's merge (§A: the median
  edge after the merge is the middle, the EXPR's own edge its shoulder). Told to the conductor (NEED-CONDUCTOR 05:25).
- `xsec_steps` order (the conductor's 04:16): from xsec.py's walk of a set of node ids; now sorted (see there).

## E. The paint's description
- E1, noses not described 16 (10): CAUSE (paint.describe) — it measured the nose again, on the main lane edge's own
  normal from rows rounded to 0.1 m, while world.py (terminal_sides / terminals_whole) had found the nose on r's
  normal and STOPPED the rows at it: the last row read 6.95–6.99 m < NOSE_GAP (7.0): "not described" at (2279.8,
  873.1), (2836.7, 3314.7), (3303.7, −1090.1), (3910.4, 4235.2) … (scratch noses.py). RULE (decision 3: one
  description): describe() takes the nose row from the description (t['nose']) where it has one; its own measure only
  where the description has none — and not where the described nose falls at or before the theoretical gore as
  measured here (replay of a3: two left-side links of the I 405 EXPR at (2453.7, −1517.1), (2444.7, −1504.9) lost their
  paint: terminals painted 68 → 66; with the guard 68). a4: noses 16 → 7, terminals painted 67 → 68.
- paint.run now lists where paint is cut away off the paving and where triangles would span two decks (index `paint`,
  by 20 m) — added to find the two below.
- E2 loose ends 20 (12): a2 20 — NOT worked on.
- E3 the gore EXIT panel: free() asks for no deck within 1.8 m (POST_OFF) 3–25 m past the nose; with ON both decks
  have Table 302.1's shoulders and their edges are 2–3 m apart there. Not changed: where a gore panel may stand (on
  the paved gore?) is a rule for the conductor — asked? NOT YET.
## G. Small, seen
- The gore's surface: gore_aprons wrote no surface and tilework drew it concrete always. RULE: a flag after the rows
  (1: its ramp is asphalt, freeway.json's surface) — tilework draws CONC.asph then; tiles without it as before.
- The decimetre steps of the drawn-in edge at S07: the tiles hold a drawn-in edge in decimetres (bits 8–23) — NOT
  changed (a finer encoding has no bits left: 0–53 are used).

## Worse than main in the delivered bake, explained (decision 2; told to the conductor 05:25 and 06:40)
### The I-405 EXPR corridor (the conductor's decision 05:36: deliver with these explained)
- The map's one-lane ways ref "I 405 EXPR" lie in I-405's median at x ≈ 2380–2500, z −2000 … +230, between I-405 S
  (heights 5.66–5.79 there) and N (6.50–6.60) — most likely the carpool direct connectors (the conductor, from memory).
  A paved median with one barrier is not what lies there; describing such a carriageway (as data) is a later slice.
- Walls closing fill that stand through a deck below: 427 → 475 half metres. By 100 m box (main → a4; nearest
  offered route): (2400, −200) 16 → 43 (53 m); (2500, −300) 38 → 62 (56 m); (2500, −600) 38 → 68 (58 m); (2500, −700)
  75 → 32 (0 m); (2500, −800) 108 → 64 (1 m); (2500, −900) 0 → 3 (76 m); (2500, −1800 / −1900 / −2000) 12 → 13,
  16 → 67, 58 → 57 (no route). The boxes that grew lie 53–76 m from any offered route or away from all; within 60 m it fell.
- Join step (xsec_steps) at (2378.5, 168.4) 1.26 m: where the EXPR merges into I-405 S from the median side; the EXPR
  has no partner (ref), so its left edge is its own shoulder while I-405 S's after the merge is the median's middle.
  40 m from att-hueoi / att-anza-1a, which run on the connector there.
- LOOKED (the conductor's condition 1), main's build (scratch mainsite: main's world built with this tree's page) beside
  a4's: sheets look-cmp.png (L1 above z 170, L2 his lane ahead, L3 his lane looking left at the step, G1 above (2075,
  −695)) and look-cmp2.png (G2 his lane at the gore, L4 above z 240). From his lane at z +100…+250 main and a4 are the
  same picture (the step is behind his connector's left barrier and a strip of ground). G1 shows the new gore paint.
### The paint (told 06:40; not yet answered)
- Paint off the paving 125.79 → 131.43 m², triangles that would span two decks 22 → 27: all at three gores painted now
  that were left bare ("carried on along the decks" 2 → 5, since the joints meet): (2060–2100, −680…−700) — the two
  ramps parting at (1949.6, −718.6), ON att-anza-1a (s ≈ 2380) —, (2520–2540, −1200…−1220) and (2400, −1200) (no
  route within 60 m), (2540, −440) (10 m from hueoi-att). What is cut away: the channelizing lines' ends past the drawn
  decks. NOT mended (next in E).

## a4's browser: one FAIL; a5
- a4: routes part 81/81; whole file 268/269 — FAIL "no face of the streets is inside out": 6 of 3533350 (wrongfaces.mjs:
  tile 4_-2, (2417.0–2418.5, −769.5…−777.0), a parapet and a fascia). CAUSE: the ramp beside I-105 (piece 4_-2 f#22),
  rows 62–64 are xsec4's crossed rows (WL −4.2) — the middle of a run of crossed rows is not left out by xsec4's rule,
  it relied on terminal_sides having hidden it; B2's far-edge test (above) un-hid them. That test took no audit down
  (the 'hidden' gaps went with the laid-geometry rule at world.py ~1269): TAKEN OUT. B2 is now the laid-geometry rule
  alone.
- Tried and taken out (scratch bake a6): carrying a terminal's description on along the decks in world.py before the
  aprons (paint's carried_on moved there, one description). Paint off the paving stayed 131.39, spanning triangles 27,
  and terminal paving rail points rose 399 → 428: the cut-away is not under the apron. LEFT (next in E).
- What the cut-away IS (scratch offwhat.py on a5, the gore of (1949.6, −718.6)): the CHEVRONS of the neutral area,
  ~1 m² each every 9 m at (2057–2093, −689…−696), 0.2–0.9 m² of each off the drawn decks: past the description's
  own end (2051, −695) the two ramps' decks have parted and the V between them is open; the carried description
  reaches the nose (lanes 7 m apart) over that V. paint's Decks reads only the decks ('f'), not the aprons ('ga'),
  so even where a6 paved the V the chevrons were cut away and counted. Two ways to mend, for the conductor: (a) paint
  lays on the aprons too and the description is carried in world (a6 + the aprons as paint's surface) — terminal
  paving's rail count then grows over the longer descriptions (rails that stand today, newly inside the counted
  region); (b) a carried description is painted only as far as decks are drawn under it. NOT chosen alone.
- D: the remaining lips (10): the 0.22 m at (3911.9, −1233.8) and the 'leaves' gap at (3899.8, −1217.3) are in the
  OFF bake too (a street's low deck, kind 2, and a ramp — not the rule's); the other 8 are 0.03–0.04 m between ramps
  that part or join (heights_sys._ties' residuals along the side-by-side stretch). NOT mended.
- a5 = a4 without the far-edge test, baked into the tree: against a4, overlap 1170 → 1158, gap 50 → 51 (main 51),
  rail 398 → 397; nothing else in the audits.

## a5's runs (its build, e7e43a24): routes part 81/81; whole file (ROUTES=att-hueoi) 269/269; wrongfaces.mjs 0 of
   3533262. (The whole file's "no face inside out" 0 wrong; its joints check passed.)

## Delivered bake (a5, written into places/south-bay/world): every index key that differs from main's
- held: the same six. route_audit: routes with a wheel where no deck is under it 1 → 0.
- terminal_paving: overlap 1224 → 1158, gap 51 (as main), rail 399 → 397.
- xsec: joins' edge that runs on steps > 0.15 m 2 → 3 (above); deck points 12359 → 12146 (merged pieces).
- fill_open 5 → 3 (left: (2388.5, 155.9) the EXPR beside I-405 S before its merge, two motorways side by side with
  their own shoulders — a slit 0.2–0.8 m; (2453.7, −1508.5) and (2453.0, −333.1) in the EXPR corridor, as main).
- decks: meet with a gap 5 → 1 (left: 'leaves' at (3899.83, −1217.34), as OFF); lips > 3 cm 19 → 10.
- cuts: planted slope segments 167 → 165, wing walls 26 → 27, mouths read across a joint 10 → 7, open cut 11237 →
  11137 m² (pieces merged at joints: fewer mouths to read across).
- paint: noses not described 16 → 7; carried on 2 → 5; painted 67 → 68 / without 2 → 1; off paving 125.79 → 131.43
  (above); spanning triangles 22 → 27 (above); triangles 9492 → 9732; deck points whose edge line is left out 3973 →
  3733; carpool deck pieces 193 → 131 (pieces merged); "before" counts 1417.6 → 1421.5, 196 → 198, 1094.1 → 1085.9;
  the two new lists (where). Loose ends 20 (as main); gore EXIT panels 0 (as main).
- counts: joint ends on one row 494; ways written as one piece 6 → 219; the corridor's walls 427 → 475; and the
  rails/ends counts that follow from merged pieces (rails beginning at height 135 → 100, ends closed 53 → 49 …).

# Run 2 (the conductor's entry 14/12 07:57; from e7e43a24 = a5)

## E, the gore paint — choice (a)
- carry_terminals (world.py, before gore_aprons): a description that ends before its nose is carried on along the
  decks as drawn (paint's carried_on) to its nose; the apron, the rails and the paint read the carried description.
- paint's surface (paint.Apron in Decks): the paved gores (`ga`) as well as the decks — the chevrons lie on the paved
  neutral area. Other posts (entrance package, overhead panels) still read decks only (decks_only / near_decks).
- Reading changed, shown on main's tiles (scratch paintrep.py, a replay of paint.run): with the paved gore as paint's
  surface main's tiles give paint off the paving 14.87 m², spanning triangles 6 (old reading 122.08 / 20); a5's
  tiles 23.04 / 16 (old 130.3 / 27).

## F, no rail along a paved gore before its nose
- lane_rails (the rail never stands in a laid lane where truly joined) now also takes a rail off a segment every
  half metre of which has, FILL_SEAM outside its edge, a terminal's paved gore at its level (deck_segments' apron
  entries, −KERB_UP … +DEPTH): the neutral area is one paving with both decks; the rail begins at the nose. Counted
  apart ("xsec5: of those, beside a gore paved at its level before the nose").
- The rise 399 → 428 of a6 (carry alone): the same rails, a larger counted region — the newly counted rails, by 20 m
  (a5 → a6): (2060, −700) 1 → 5, (2080, −700) 0 → 5, (2080, −680) 0 → 1, (2100, −700) 0 → 1, (2100, −680) 0 → 1,
  (2400, −1200) 2 → 6, (2520, −1220) 0 → 4, (2520, −1200) 0 → 1, (2540, −1240) 0 → 1, (2540, −1220) 0 → 4,
  (2540, −1200) 0 → 2, (2540, −460) 0 → 2, (2540, −440) 6 → 10 — all at the five carried gores.
- With F (scratch bake b1): rail points 397 → 223 (main 399), terminals with a rail 57 → 54; 275 segments, 1389 m of
  parapet taken off along paved gores; edge_open 0. Left, by 20 m (most): (4080, 4340) 22, (2880, −980) 19,
  (100–120, −920) 22, (2900, −980) 6, (2360–2380, −780) 9, (2540, −440) 5, (2440, 260) 5, (2300, 500) 5 — rails
  between the lanes before a nose where no gore is paved at their level (no nose found, the apron's rows left out, or
  a deck at another height), NOT gone through one by one.
- Loose ends rose 20 → 34 in b1: a point's parapet bit serves both its segments, so the segment past the nose kept its
  rail only as a RAIL bit — and a ramp's edge line was drawn only where the parapet bits are (tilework.js, paint's
  page_lines): ~5 m of edge line lost past 7 noses. RULE: a ramp's edge line also where a rail stands on its outer
  edge (RAIL_L / RAIL_R), in tilework.js and page_lines alike. Replay on b1's tiles: loose ends 12 (OFF 12, main 20).

## E3, the gore's EXIT panel
- In the gore 3–25 m past the nose, between the two roads: its post GORE_OFF = 0.6 m clear of each deck's edge
  (guess: 2 ft lateral offset for a gore sign on a breakaway post, MUTCD from memory, not read — the conductor), no
  street paving within KERB_OFF; on the paved gore at its height, or on the ground where the decks at the nose are at
  the ground's level (≤ 0.25 m) — beside decks on fill or a bridge there is no ground at their height. tiles.js draws
  it at its height (it stood at 0 always). No audit's notion of a roadway changed.
- Result (b1): 0 placed, 23 without a free place — as main. Why (scratch survey on b1's tiles, the 24 exits): every
  exit's decks at the nose are on fill or a bridge (6.5–15.1 m up), so past the nose there is no ground at their height,
  and the paved gore ends AT the nose; the best clearance to a deck edge 3–25 m past the nose is 0.0–1.6 m (0.6 m or
  more at 11 of them). The rule as given places none; a place for the panel would need the gore past the nose to be
  something at the decks' height (fill's top, or the apron carried a few metres past the nose) — asked.
- The conductor's answer (12:20): deliver with NO gore EXIT panel and none before the nose; each roadway stands on its
  own fill and nothing lies at the decks' height past the nose — a rule about fills, a slice of its own. LEFT, with the
  numbers above (24 exits, decks 6.5–15.1 m up at the nose, best clearance 0.0–1.6 m, ≥ 0.6 m at 11). The rule's code
  (gore_free, GORE_OFF 0.6 m guess, the panel drawn at its height) stays: it places a panel only on the paved gore past
  the nose or on ground at the decks' level, which today is nowhere.
- Blunt rail ends (c1: 50 → 87, both rails beginning at the nose 3–9 m apart, each "alone"): RULE (c2) — the two rails
  beginning at the two sides of one paved gore's end (each within 3.5 m of it, at most CUSH_GORE 10 m apart, GUESSED
  bound) are one nose and get one crash cushion.

## E2, the loose ends (a5: 20 = 10 places, two ends each; OFF 12 = 6)
- Six are in the OFF bake too, at the same places: (2257.7, 544.0), (2444.3, 211.5), (2512.0, −1042.2),
  (2477.2, −2001.8), (2387.2, −346.9), (5003.1, 5789.5) (OFF (5009.6, 5800.8)).
- The four new ones belong to two terminals whose ramp's lanes run beside the main road's for the whole 250 m of
  the description (gap −1.2 … +2.1 m, never the 7 m of a nose): the entrance at (2470.2, −2031.4) — the I-105
  connector joining I-405 N with two lanes; its node lies off the decks at the map's edge, so it is not painted
  ("no deck under its description") —: (2477.2, −2001.8) a second time, (2475.8, −1858.8) 45.5 m, (2475.3, −1858.3)
  51 m, (2477.2, −1784.2) 45.5 m; and the exit at (2444.0, −1742.3) (gap −7.0 … +3.6 over 40 rows). With the rule ON
  the ramp's lane lies on the main road's shoulder, the main's edge line is left out as "on another road's lanes" and
  the ramp's near edge line too: nothing is painted between the through lanes and the added lane. A lane added or
  dropped is marked with a lane line (MUTCD 3B.04 — which kind, broken or wide dotted, NOT read); NOT mended.

## The fill sides still open (a5: 3; OFF 1 at (2379.3, 192.6))
- (2388.5, 155.9): the EXPR way (4_0 f#2) beside I-405 S (f#1) before it merges — two motorway ways side by side,
  each with its own shoulder, not drawn in to each other (terminal_sides draws ramps only): a slit 0.2–0.8 m. OFF had
  the same kind of slit 37 m on at (2379.3, 192.6). The EXPR's data (a later slice).
- (2453.7, −1508.5): I-405's median edge (4_-4 f#2, 6.6 m) at the left-side exit to the EXPR link 1561742390: the
  half median reaches the middle, no deck on the other side there.
- (2453.0, −333.1): I-405 S at 5.79 m beside the higher deck (6.6) 0.8 m out — the corridor's heights.

## The lips (10)
- 8 of 0.03–0.04 m: residuals of heights_sys._ties between ramps that part or join (no change to the solver in this
  round). The other 2: 0.22 m at (3911.9, −1233.8) — 158465706#1 (a street's low deck, kind 2) and the ramp 158465717
  at 0.27–0.54 m up — and, at the same place, the 'leaves' gap (3899.8, −1217.3): both in the OFF bake too, not the
  rule's.

## Delivered bake c2 (the code of c36a50bc; baked into the tree after the machine's restarts killed c2 and c2b)
| index key | main | a5 | c2 |
|---|---|---|---|
| held routes | 6 | 6 | 6 (the same) |
| routes with a wheel where no deck is under it | 1 | 0 | 0 |
| terminal paving: overlap / gap / terminals with a gap | 1224 / 51 / 10 | 1158 / 51 / 10 | 1165 / 45 / 7 |
| terminal paving: rail points / terminals with a rail | 399 / 57 | 397 / 57 | **535** / 58 (179 rails + 356 barrel segments) |
| fill_open | 5 | 3 | 3 |
| decks meeting with a gap / lips > 3 cm | 5 / 19 | 1 / 10 | 1 / 10 |
| xsec join steps (the edge that runs on) | 2 | 3 | 3 (EXPR, explained) |
| walls closing fill through a deck below (half m) | 427 | 475 | 475 (EXPR, explained) |
| paint: noses not described / painted / without | 16 / 67 / 2 | 7 / 68 / 1 | 7 / 68 / 1 |
| paint: off the paving m² / spanning triangles | 125.79 / 22 | 131.43 / 27 | 11.26 / 3 |
| paint: loose ends at terminals | 20 | 20 | 12 |
| gore EXIT panels / without a place | 0 / 23 | 0 / 23 | 0 / 23 (left: a rule about fills) |
| counts: blunt rail ends / crash cushions | 50 / 2 | 51 / 4 | 62 / 19 |
- The rail points 399 → 535: found with scratch tprep.py (terminal_paving replayed with and without the tiles' `d`):
  the 19 crash cushions' barrels (each a cross of two segments in world.parapets) stand in the paved neutral area
  upstream of the rails' start at the nose — 356 segments; the rails alone 179. On main's tiles both readings give 399.
  Told to the conductor before delivery (NEED-CONDUCTOR 12:55); the reading is his to change.
- c2's runs (its build): routes part 81/81; whole file (ROUTES=att-hueoi) 269/269; wrongfaces.mjs 0 of 3534651.
- LOOKED, main's build beside c2's (scratch look2-gores.png, look2-exits.png; lists look2-main.json / look2-mine.json
  made by mklist.py on each bake's routes): att-anza-1a s 1300, 2380, 3450 from above (50 m) and from his lane, the
  Inglewood Ave and Hawthorne Blvd exits from above (60 m) and from the lane. From his lane at the three gores main and
  c2 are the same picture. From above at s 2380 (the gore of (1949.6, −718.6)) the chevrons now run on over the paved
  neutral area to the nose instead of stopping at a blue-grey wedge; beyond the nose the open V shows dark. At the
  Inglewood exit the ramp's outer edge line now shows where its rail stands (it was missing); at the Hawthorne exit a
  lighter patch beside the ramp's shoulder (the paved gore of the carried description, concrete) shows from the lane.
  No EXIT panel stands (left, above).
