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
