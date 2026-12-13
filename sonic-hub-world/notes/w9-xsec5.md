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
- RULE (xsec.py, the gaps loop): a sample where any other carriageway's line crosses the segment between the two
  directions' points has no paved median (gap None: each keeps its own left shoulder; the edges' rules then give it
  its parapet/rail where it drops).
