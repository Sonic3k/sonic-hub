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

## B. Terminals and joins of ramps as one surface (world.py terminal_sides, xsec.py)
- A ramp beside its freeway at a terminal (the map draws both lines through one node, the ramp's at a slant of 6–26°)
  runs as an AUXILIARY LANE: its lanes are kept no nearer the freeway's line than the freeway's outer lanes — of the
  wider of its two ways there (an entrance's added lane, an exit's dropped or option lane) — along it and the ramps
  before / after it within 400 m (GUESSED reach) of the node, the move eased (Gaussian 20 m, never nearer than needed):
  xsec.py `aux`. Where the map's line has come out that far the ramp is where the map draws it. (Tried first: an ease
  of the ramp's own frame from the node at 50:1 — the ramp's lane ran an S and overshot; bake3, routes held.)
- Beside its freeway the line between the two is the freeway's lanes' edge: the ramp's deck stops there (raised 3 cm,
  bit 2, as merging decks were before), the freeway's shoulder yields, reaching 0.3 m under the ramp's lane.
- Where a ramp meets its freeway or another ramp at a node of its own end and the two decks lie side by side at one
  height, each is drawn only on its own side of the line between them: a ramp's deck and lanes stop at its freeway's
  deck edge, two ramps' at the middle between their lanes' edges; a ramp wholly inside is not drawn (bit 3); the side
  is opened (no parapet, no barrier's end between lanes that join); bit 50 marks the points drawn in. The freeway's
  edges are carried onto the ramp's normal exactly (at the map's slant they lie 1/cos further: a 0.5 m slit at 15°).
  The old test (one width a way, on the map's lines) that hid or raised a ramp inside its freeway is not used between
  two carriageways xsec.py lays.
- Lengths: HDM Figure 504.2A/B were NOT read (the survey could not read their dimensions either); the taper is 50:1
  (504.2(3), text read by the survey); the nose is where the two travelled ways are 7.0 m apart — the "23-foot point"
  of 504.2's paved gore (text read by the survey). The map's own slant of the ramp (6–26° at 30 m) is kept: the
  auxiliary lane is as long as the map's lines run side by side, not 600–1000 ft — LEFT (it would move the ramps' lines
  and the heights' system).
- Milestone 1: index.json `terminals` (format in README "Freeways' cross-sections and terminals").

### B as delivered (bake 6): the freeways' carriageways only — ramps centred as before, terminals DESCRIBED
Five bakes (bake1–bake5, scratch bakeN.log, held routes dumped in held4/, held5/) tried the place rules on ramps too:
placement handed along chains of ramps, the ramp's lanes eased from the node onto its freeway's outer lanes (bake3:
an S that overshot), then the auxiliary lane (bake4–5), ramps drawn in to the freeway's lanes' edge or its deck edge
(slits of a decimetre where two decks at two slants meet — rails stood on them, wheels fell through), shoulders
yielding at two heights. Each moved the ramps' decks and their routes' lines; the routes' audits stayed at 37 held
(against 8 before), at the Inglewood and Hawthorne exits and entrances, the first on-ramp's merge, the tunnel gore.
So in bake 6: ramps are centred on the map's line as before (Table 302.1 shoulders), the old test hides or raises a
ramp inside its freeway's deck, and terminal_sides only DESCRIBES each terminal (DESCRIBE_ONLY) for paint. The aux
lane and the drawing-in are in the code, off; LEFT for the next round with a test bench that drives one terminal
without a whole bake.

## C. A ramp's foot at a street (world.py structure)
- Every ramp whose end lies on a street's paving at ground level (not only one held level across it): its deck stops
  at the kerb (a point put there by bisection, the rest not drawn: bit 3); from there it is the street's own paving
  (HDM 504.3: ramp terminals at the local road — from memory, not read). The first on-ramp's foot is asphalt
  (freeway.json `surface.ways`, seen SEEN.md A).

## D. Walls and barriers (tilework.js, decks.py, checks.mjs, world.py parapets)
- Walls (fill, abutment, cut) grey concrete, no tan (SEEN.md A, B): CONC.wall [0.7, 0.68, 0.64] → [0.66, 0.66, 0.65].
- A parapet now stands where a rail on an outer edge stands — just outside the paving, its face at the edge — so
  where an old parapet meets a new rail there is no 0.45 m jog and never two barriers.
- The audits that rebuild parapets from the tiles (world.py parapets(), checks.mjs) take the edge as drawn (the
  header's width less the point's drawn-in), not the header's width.

## E. The tunnel's approach and light (world.py slopes_in_cuts, tilework.js, tiles.js)
- An open cut's side is a planted slope 1:2 (SEEN.md B) with a W-beam guardrail along the shoulder (posts every
  1.9 m, rail 0.53–0.84 m — GUESSED) wherever there is ROOM: its footprint, from the deck's edge out to 2 × its depth +
  0.5 m, lies over no street paving, walk, crossing, service way, building or other deck as the tiles have them, and it
  is more than 15 m (GUESSED) from a portal or a covered stretch — there the vertical wing walls stand. Bits 48/49.
  The ground is opened over the slope. checks.mjs: a side that is a slope is closed by the slope or its guardrail (the
  ray meets it within its run) as a wall closes it.
- The covered stretch is lit: a row of amber lamps along each upper corner, every 6 m (GUESSED), 0.3 m in from the
  wall, always lit (tiles.js 'tunnel lamps'); the darkening ×0.45 stays GUESSED.

## Tile format (what changed)
- `f` piece header: f[1] bit 0 the map's bridge, bit 1 the lanes asphalt; f[2], f[3] the deck's half widths about the
  LANES' middle (the points are written there: the map's line moved by xsec.py's shift).
- A point's flags: bits 8–23 the deck's edges drawn in (as before; now also the shoulders' change along the median),
  bit 31 a median barrier on the left edge, bits 32–39 / 40–47 the lanes' left / right edge drawn in (a lane tapering
  or stopping at a line it shares with another deck), decimetres.

## Audits (index.json `xsec`, `xsec_steps`) — before → with the rule (bake 3) → as delivered (bake 7, shifts off)
Before = the old rule on the same joins (scratch proto_before.py, and before_lanes.py on ai/w7's tiles).
- joins of two ways of one road end to end where the edge that runs on (deck or lanes) steps > 0.15 m: 60 of 411 →
  1 of 387 (bake 3) → see bake 7 below.
- terminals (a mainline through a node a ramp meets) whose edge away from the ramp steps: 33 of 54 → 0 of 53 (bake 3).
- the two directions' paving overlapping (I-405): 8620 m (each direction counting half) → 0 (bake 3).
- lanes narrower than 3.3 / wider than 4.0 m (a tapering lane apart), deck points: 467 of 12038 → 16 (bake 3).
- The routes with the rule (bakes 3–6): 37 held against 8 (exits and entrances at Inglewood Ave and Hawthorne Blvd,
  the first on-ramp's merge onto I-105, the tunnel's gore): see "B as delivered".

## The high bits in the page (the conductor's caution, 21:50)
tilework.js reads every flag above bit 30 through `deckBits` (exported): `Math.floor(v / 2^k) % m` — no 32-bit
operator. checks.mjs: "a deck point's flags above bit 30 … read in the page as the bake wrote them" against
index.json `xsec_probe` (one point per kind the bake uses, with Python's reading). The bits 0–30 the page reads with
`&` / `>>` are below 2^31: ToInt32 keeps them.

## As delivered: bake 9 (ai/w7-freeway 13fad52 + the page fix 3400f33)
- Settings: xsec.SHIFTS False, xsec.TABLE False, world.DESCRIBE_ONLY True, DECK_TAPER 20 (as before). In effect: the
  decks lie where they lay; what is new is D, E, C, the page's deck in three strips (asphalt shoulders), lane lines
  3.66 m apart, the audits, and the terminals described.
- Routes: 44 offered, 8 held — the same 8 Gardena routes as before (their own causes). Feel and the red gate as the
  bake reports them; 0 routes crossing a parapet, 0 wheels with no deck.
- xsec (index.json): joins with a step of the edge that runs on 14 of 386 (before 60 of 411, the old rule — the
  difference: the taper now also at merges and partings on the side that runs on); joins with no third way whose
  other edge steps 10; terminals with a step 0 of 53 (the mainline's kept edge tapered at 20:1 like a 2-way join);
  the two directions' paving overlapping 8247.5 m (unchanged: no median is opened); lanes out of range 467 → see the
  index (tapers squeeze no lane now: lane lines are 3.66 m apart and the narrowing lane is the one that ends).
- Decks' audits (before → bake 9): gap 2 → 1, fold 0 → 2, joined decks over one another 3 → 3, clearances short deck
  over deck 22 → 24, over a way on the ground 2 → 2, climb-level-climb 4 → 4. Cuts: every audit 0 (the slopes: 148
  segments of side a planted slope, 26 kept walls for want of room, 29 wing walls by a mouth).
- Edges (parapet's audit): open edge 0 m, ends open 0 (9 at the data's edge, as before).
- Browser: PART=routes att-anza-1a,att-anza-2a on 13fad52 failed "the ground streams without a failure" (33 squares):
  the high-bit decoder lived outside makeBuilder, which tiles.js runs as text in a Worker. Fixed (3400f33); the runs
  after it: see the report.

## Left (most important first)
1. The place rule for carriageways (A) and the terminal as one surface (B) are in the code but OFF: a test bench is
   needed that builds one terminal's decks and drives its routes' lines without a whole bake (each try cost 25–40 min
   of queue). Faults met: ramps' places handed along chains wander (−5.4 m); the map's slant of a ramp makes an aux
   lane need the ramp's line moved, which moves the heights' ties; decimetre roundings at two slants leave slits.
2. I-405's directions still overlap (8.2 km); the median (5 m seen) and its barrier come with A.
3. HDM Figures 504.2A/B not read: the aux lane's lengths are not from them.
4. GUESSED: slope 1:2 ratio from SEEN (seen), its room test, WING 15 m, guardrail heights and post spacing, lamp
   spacing 6 m, the barrier's size, median_paved_max 12 m, AUX_REACH 400 m, the 7.0 m nose (HDM text via the survey).
