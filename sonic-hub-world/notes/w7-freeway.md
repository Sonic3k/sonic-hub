# w7-freeway (round 7, worker `freeway`, 8/12/2026 from 19:44 VN; branch ai/w7-freeway from ai/w7 9148800)

Brief /home/claude/esa/w7/freeway-brief.md. Scratch /home/claude/esa/w7/freeway (proto.py, proto_before.py: the rule
and the audits' "before" on the survey's cached map; before_lanes.py: the lanes in the tiles of ai/w7; bakeN.log; pics/).

## The faults (survey: REPORT.md B, C2, kinds 1, 6, 9; SEEN.md A, B, D, F)
Decks were laid symmetric about the map's line (`placement` never read): edges and lane lines stepped at 33 of the 54
terminals; I-405's two directions overlapped 2.9–9.3 m; a lane added or dropped narrowed every lane (DECK_TAPER, both
sides); a ramp's deck lay over its freeway's lanes where the map's lines converge; fill walls tan; the tunnel's cut
between vertical tan walls, unlit.

## A. The carriageway's cross-section — data/xsec.py (the rule), data/freeway.json (the facts, seen / guess)
- Lanes `lanes` × 3.66 m (HDM 301.1, read) placed as the map's `placement` says (middle_of / left_of / right_of lane k
  from the left). `transition` or none: the position that keeps the edge running on from the way it joins end to end —
  the edge away from a third way at that node (a ramp), else the left (a lane added or dropped on the right); at a
  parting of two ramps each branch keeps its own outer edge, at a join likewise. Where both ways say and the kept edge
  still steps (the map's line moves to another lane at the node: 17 joins), the later way is eased from the earlier's
  edge at 50:1 (HDM 504.2(3)).
- Shoulders: HDM Table 302.1 (READ, dot.ca.gov chp0300): freeway 6+ lanes 10/10 ft, 4 lanes 5/10, ramps 4/8,
  freeway-to-freeway connectors of 1–2 lanes 5/10, of 3 lanes 10/10.
- The two directions of one road (one-way motorways of one ref, opposite, lines within 30 m): kept at least the
  median's width apart between their innermost lanes (DATA: I-405 5.0 m `seen` SEEN.md D/F; elsewhere 6.7 m = HDM
  305.1(3)(a) 22 ft, `guess`), each moved outward by half of what is missing, eased 50:1 along the road and across
  its ways' joins; where the median is ≤ 12 m (`guess`) it is paved — each direction's left shoulder reaches the middle
  — with a concrete barrier down its middle (bit 31; each direction draws its half, 0.3 × 0.81 m, Type 60 from memory).
- A lane added or dropped tapers as ONE lane on its own side at 50:1 (DECK_TAPER 20 → 50, the lanes' edges apart from
  the deck's: bits 32–47); the page draws lane lines 3.66 m apart, never squeezed.
- Material: lanes concrete (asphalt where the map's `surface` says: f[1] bit 1), shoulders and the median dark asphalt
  (SEEN.md D, F). Page: the deck in three strips.
- The routes: every lane's line moved with its carriageway (world.py xs_shifts → the lane offsets and fwy_offsets).

## Tile format (what changed)
- `f` piece header: f[1] bit 0 the map's bridge, bit 1 the lanes asphalt; f[2], f[3] the deck's half widths about the
  LANES' middle (the points are written there: the map's line moved by xsec.py's shift).
- A point's flags: bits 8–23 the deck's edges drawn in (as before; now also the shoulders' change along the median),
  bit 31 a median barrier on the left edge, bits 32–39 / 40–47 the lanes' left / right edge drawn in (a lane tapering
  or stopping at a line it shares with another deck), decimetres.

## Audits (index.json `xsec`, `xsec_steps`) — before → after
(filled in below as each bake is read)
