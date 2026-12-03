# w7-parapet (round 7, worker `parapet`, 3/12/2026 from 22:53 VN; branch ai/w7-parapet from main 81d9db8)

Brief /home/claude/esa/w7/parapet-brief.md. Scratch /home/claude/esa/w7/parapet (aud.py / aud1.py: the audit and the
rule run on a world's written tiles; bake0.log = the audit alone, bake1.log… = the rule; before/ = the tree at the
before bake with the old tilework.js, built, for the pictures; pics/).

## The fault, the cause
His words: "where two ramps part there is a wall now but no parapet". A deck leaves out its parapet (bits 0/1) on a side
another deck joins (world.py structure()). Round 6 (walls_closing_fill) closed the FILL where the edge is not in another
deck's fill (bits 26/27) — but drew no rail there, and left out bridge spans. So along the gore's new wall the deck's
edge dropped 6.6 m with no rail, e.g. (2428, −400). Ends of pieces: where a narrower deck meets a wider one at a merge
or a parting, the wider's end cross-section reaches past the narrower decks' edges, its corners open to the drop.

## 1. The audit (world.py edges_audit, corridor_audit; index.json edge_audit, edge_open, ends_open)
- An edge: every side of every piece as the page draws it, each half metre, FILL_SEAM (0.2 m) outside the edge: what
  lies there (beside()): another deck's surface at −KERB_UP … +DEPTH of it (joined, or its side closes it) — or the
  highest lower deck, else the ground 0. Open = the drop is more than KERB_UP (0.15 m, a kerb) and the side has neither
  a parapet (bits at both ends) nor a rail (RAIL_L/RAIL_R). Places: within 20 m one. Not counted: in a cut (its own
  walls and barriers: the cuts' audit), a deck hidden in a wider one.
- An end: first/last cross-section of a piece, 0.3 m beyond it, five points across (±0.8, ±0.4, 0 of its half
  widths), the deck more than KERB_UP up: open if any point drops. At the data's edge = a point 5 m round it is outside
  the box and the blocks built (counted apart).
- The corridor: within 60 m of esa-att, att-anza-1a/b/c, 2a/b/c (points every 2 m).
- BEFORE (bake0, code 1st commit, index.json only changed): open edge 2947.0 m in 209 places, of them on the corridor
  75 places, 1027.2 m. Ends open not at the data's edge 19 (corridor 5), at the data's edge 9.

## 2. The rail (world.py rails_on_outer_edges, after walls_closing_fill; tilework.js; decks.py; checks.mjs)
- RULE: a paved surface's outer edge carries the barrier — the edge of the decks taken together at one height. A side
  segment off the ground (not in a cut, not hidden) with no parapet gets RAIL_L / RAIL_R (bits 28/29 of its first
  point) wherever its edge, FILL_SEAM outside, has no other deck's surface at −0.15 … +1.6 m of it (bridge spans
  counted) and drops more than KERB_UP: the same test as the audit, so the audit is 0 by construction. The rail begins
  where the gap opens (FILL_SEAM, the fill rule's seam; structure() already puts points there, ~1 m). Where a parapet
  stood nothing changes; no rail where another deck goes on (the test). The page draws it exactly as a parapet (the
  0.86 m Caltrans concrete rail, grey CONC.rail — SEEN.md A: grey safety-shape barrier; its fill wall as before; a
  bridge span gets its fascia). decks.py (wheel audit) and checks.mjs / world.py parapets() (path audit) read RAIL too
  (before they counted the round-6 CLOSE wall as a parapet: now the rail, not the wall).
- THE NOSE (standard): Caltrans Standard Plans 2026, table of contents read (dot.ca.gov): the Type 60 family is A76
  ("Concrete Barrier Type 60M", …); A76HA "Concrete Barrier Type 60MS Connection to Crash Cushion"; A81A/B "Crash
  Cushion - Sand Filled (Unidirectional)". So the barrier's end at a gore is met by a crash cushion. The sheets
  themselves were NOT read: the shape is GUESSED — sand barrels 0.9 m across and high, yellow, 5 rows, as wide at the
  rails as both rails and one barrel at the front (tile key `d`). Built only at a nose: a new rail and another rail
  (new, or a parapet that stood) beginning within 3 m, each outside the other's edge, one traffic; rows only while every
  barrel is clear of every deck's travelled way. A rail beginning alone is left blunt and listed (index.json
  rail_starts, with what is there): bake2 put an array at (793, −926) where a ramp drawn from its freeway's middle line
  has its real lane on its drawn right shoulder — 10 routes held. A rail that begins where another's run ends (within
  3 m, or 8 m behind it: RAIL_ON, GUESSED) is that edge going on, no end.

## 3. The end (same function; tile key `x`, END_CLOSED bit 30)
- RULE: a piece off the ground ends against another surface at its height, at the data's edge, or closed: its end
  cross-section, 0.3 m beyond, every 0.25 m from FILL_SEAM inside its edges; each open stretch gets a wall down to the
  ground and a rail on it (`x`: A, B dm, h cm, piece). The open ends are notches where a wider deck meets narrower ones
  at a merge or a parting (its end reaches past their edges), never a whole end: a wheel cannot reach them from a lane.

## 4. Bakes (scratch bake0–bake5.log) and what each taught
- bake0 = the audit alone (before numbers above). bake1: cushions at every rail start: one stood in a ramp's lane at
  (793, −926), 10 routes held. bake2/3: cushions only at a nose — the rail itself then stood in the wheels' way there
  (bake3, 10 held): the ramp 1_-2 #0 is drawn from its freeway's middle line, its lane is on the drawn shoulder of #9,
  and the routes drive 0.4 m from #9's edge. bake4: the rail stands just OUTSIDE the paving (its face at the edge): 2
  wheel hits left, both where one segment's rail stood on the part still joined. bake5: a point put where a side goes
  from joined to open within a segment, on every deck (60 points): held 8 = the 8 Gardena routes held before.
- AFTER (bake5, 49c5d71): open edge 0 m, 0 places (corridor 0); ends open not at the data's edge 0; at the data's edge
  9 (left: the map goes on). Rails on outer edges 3142 m (726 segments); ends closed 45 (128 m); crash cushions 14 (70
  barrels); rail starts facing traffic 83: 22 go on from another rail's end, 46 left blunt (a rail beginning alone — no
  gore; listed in index.json rail_starts), the rest at the 14 noses (some noses take two).
- Driving: routes.json and all 44 route files byte-identical; index.json `feel` identical; held the same 8 (Gardena,
  held before for their own reasons); routes' audit: path crosses a parapet 0, wheel where no deck 0, wheel on a kerb or
  parapet 4 (the Gardena 4, as before).
- Other counts moved by the 60 points: walls closing fill 3117 → 3116 m, within another's fill 189 → 190 m, sides closed
  by the underside 692 → 708 m, wall through a lower deck 50 → 51 half metres (the Hawthorne knot (3901, −1220), (2154,
  2524): the same places); decks' audits same counts, two places' point numbers by one.
- Tiles changed: 30 — -1_-2 df, -1_-3 f, 0_-2 fx, 1_-2 fx, 2_-2 fx, 3_-2 dfx, 4_-1 dfx, 4_-2 dfx, 4_-3 dfx, 4_-4 fx,
  4_0 fx, 4_1 fx, 4_2 dfx, 4_3 fx, 4_4 dfx, 4_5 dfx, 5_-1 fx, 5_-2 dfx, 5_-3 fx, 5_6 fx, 6_-3 dfx, 6_6 f, 6_7 dfx,
  7_-3 fx, 7_8 dfx, 8_8 df, 8_9 dfx, 9_10 fx, 9_11 f, 9_9 f. Everything else byte-identical (esa streets.js too).
- bake6 (code after 49c5d71): end closures carry a fascia flag (`x`[6]: a bridge drawn or a foot on paving → a 1.6 m
  fascia, no wall to the ground); the page keeps the fill wall and fascia at the deck's edge under an outer rail.
  24 tiles changed, key x only; index.json only `tiles` sizes; audits and feel as bake5.

## 5. The browser (scratch whole*.log, routes*.log)
- On 49c5d71: PART=routes ROUTES=att-anza-1a,att-anza-2a,hueoi-att (the corridor's two gores — Inglewood exit, Hawthorne
  exit — and the knot at (790, −927) where bake1–4 failed): 82/82. Whole file ROUTES=att-hueoi (passes the gore at
  (2429, −403) at s ≈ 2802): 264/265 — the edge check PASS, the rays from the driver's eye 228096 PASS; the one FAIL: "no
  wall … stands on a street" 8 — end closures' walls down onto streets under bridge ends ((800, −911), (1012, −906),
  (1520, −867), (2291, 2333), (2517, −1055) …) and outer rails' walls moved 0.45 m out: fixed in bake6 (above).
- On bake6 (the final build): whole file ROUTES=att-hueoi 265/265 (whole2.log; doors built in the dark 1.1 / 0.4 / 0.8 s,
  black 4.5 / 4.2 / 3.0 s, limit 9 s, beside other jobs); PART=routes att-anza-1a, att-anza-2a, hueoi-att 82/82 (routes2.log).

## 6. Pictures (/home/claude/esa/w7/parapet/pics/{before,after}, mosaic-before1.png, mosaic-after1.png; LOOKED AT)
- Gore (2428, −400) from above 60 m / 25 m: before the deck's west edge bare; after a dark rail line along it to where
  the two decks part. Oblique e1: before the near parapet stops ~25 m and the edge runs bare over the new wall, then a
  parapet again; after the rail runs on unbroken (a 0.45 m jog where the old parapet, inside the edge, meets the new
  rail, outside it). From the driver's eye (s 2812 toward it): the far wall's top, notched before, is whole.
- Hawthorne exit (3686, 4055): a yellow cushion of five barrels in front of the nose where the two rails begin (c3, e2).
  Inglewood exit (2851, 3338): the rail start at (2922.9, 3404.4) begins alone (no partner within 3 m) — left blunt.
- Closed end (2259, 906): before the fill's end open, the ground seen inside; after a wall and rail across it (d2: the
  closure is a dark fascia block — the end is drawn as a bridge there; plain, looks heavy).

## Left (most important first)
1. 46 rail starts left blunt (index.json rail_starts, 'begins alone'), the Inglewood exit's among them: they begin where
   a deck's edge comes out past another's whose own parapet/rail ends further off than 3 m / 8 m, or at an exit whose
   ramp keeps its old parapet: the nose rule pairs only within 3 m. Ramps drawn from their freeway's middle line (1_-2
   #0 at (790, −927)) make the outer edge jump: the shape of entrances and exits (another worker's) is the cause.
2. The jog (0.45 m) where an old parapet (inside the edge) meets a new rail (outside it).
3. GUESSED: the cushion's shape (A81A not read), CUSH_D 0.9, 5 rows, CUSH_PAIR 3 m, RAIL_ON 8 m, KERB_UP 0.15 (HDM, from
   memory, not read); barrels as boxes square to the axes.
4. The 9 ends at the data's edge; the 51 half metres of wall through a lower deck (as round 6: same places).
