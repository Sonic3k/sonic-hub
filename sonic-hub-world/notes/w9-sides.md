# w9-sides — the two sides of Emerald St and Amie Ave (round 9, item 2; worker `sides`, from 14/12 03:14 VN)

Branch `ai/w9-sides` from main 985d82ca. Brief /home/claude/esa/w9/sides-brief.md. Scratch /home/claude/esa/w9/sides
(osmcut.py → cut.json: the map cut to x 2900…4500, z 8500…9550; survey.py → lots.json; plan.py → plan/*.png;
audit.py → the audit's tables).

## 1. The survey sheet (delivered 14/12, see notes/w9-sides-audit.md)

- lots.json, notes/w9-sides-audit.md (ids, tables, numbers, the QUESTIONS FOR THE SURVEY), plan sheets
  /home/claude/esa/w9/sides/plan/plan-E1…E6.png, plan-A1…A4.png (looked at: E2, E4, E5, E6, A2 — every id readable;
  labels kept inside the frame; a second-row building is grey).
- Found while auditing (the base the kit is measured against): the walk is 1.8 m at the kerb on both sides of both
  streets (streets.py WALKW; no strip); no paint but STOP lines and Hawthorne's crosswalks ("a quiet street of two
  lanes has no lines", streets.py); every wall and roof colour on both streets is a guess by kind; the map has no
  trees, no lamps, no poles here; aprons only at the map's drives (houses on Amie Spencer → Garnet have none).
- Found in the hand-built place's own data: amie.json `fronts.src` records the grass strip as SEEN by the conductor
  (BOARD 'SEEN for amie (2)', satellite 30/11/2026): **Amie 1.8 m, Emerald 1.3 m** — the only strip widths measured.
  And amie.js's ground begins at today's walk's back (x 4225.0 on Amie, z 9009.9 on Emerald): a strip + walk wider
  than 1.8 m would run under its banks and fence. So no row widens the walk before the Amie home (Amie east side
  south of z 8895, Emerald north side x 4223 → 4317): the seen strip waits there until amie.js is moved back
  (asked of the conductor).

## 2. The kit (each rule reads rows; no row → the bake's files as main's)

Data: `places/south-bay/data/frontage_seen.json` (the file of what was SEEN along the streets) gets `walks`, `paint`,
`street_trees`, (`drives`, `buildings`: read, no row yet); each row `src: seen: …` or `guess: <rule>`; `round9: true`
on the rows added this round.

- a. CROSS-SECTION (commit 9e72680e). WALKS moved whole out of world.py into `walks` (its two rows, Continental 1.5 and
  Nash west 2.5, with their sources). A row may carry `strip` (the grass strip, m) and `cuts` (the street's ways cut
  where its stretch begins: a row takes a way by its middle point, as WALKS did). streets.py: the walk's strip (`k` 3)
  is laid as strip + walk — its left edge is still the kerb for every reader (standing.py, frontage's Ground, decks,
  the corners, the trees' rule, kerb spots) — and the grass from the kerb `strip` m in is a band of its own (PARKWAYS
  → tiles `ks`, kind 4; a piece on a roadway left out, counted `grass strips: pieces on a roadway left out`);
  the apron across a drive is concrete through both (it spans the walk's whole width). tilework.js draws `ks`: turf
  6 mm over the walk's top, its shade varied piece by piece (±12 %), a 6 cm kerb top and a 10 cm concrete edge.
  PROOF INERT: scratch bake world-1 (this code, the two old rows only) against main's world: 248 files, 0 differ
  (cmpworld.py).
- b. STREET TREES (3bc51447): `street_trees` rows {street, box, side, kind palm/fig/round/gum, every, first, h} stand in
  the strip (its middle, at least 0.75 m from the kerb's face: standing.py's 0.45 m + a trunk of 0.2 + 0.1) along the
  walk's runs (not on an apron: the runs stop there; 1.5 m kept from a run's end), in place of the street's own rule
  (TREES / TREE_KIND, behind the walk) on that side.
- c. DRIVES: the map's service ways already get an apron (streets.py); with a strip it crosses strip and walk. `drives`
  rows {street, at, width} join DRIVES for the ways in the map lacks (none yet: the survey's Q1.3, Q2.2, Q4).
- d. A BUILDING AS SEEN: `buildings` {map id: kind, storeys, walls, roof, roof_colour (palette names or #hex), src}
  over the map's and the stretch's (frontage.py `as_seen`; its kind first, then its kind's numbers, then the row's);
  the table says `row: <src>`. Builders exist for: walls by kind with storeys and bays, roofs flat/hipped/gabled/
  skillion/pyramidal/mansard, garage doors (flag 2), balconies (flag 4), sign bands with plain letters, fences/walls/
  hedges along a line (frontage `bl`). MISSING (for the survey's answers): tuck-under carports under the upper floor,
  an outside stair and gallery, a lot's front lawn/hedge as a row, a name board on a post. No row yet: nothing seen.
- e. PAINT: `paint` rows {street, box, line} give a quiet street (no lines by the rule) its middle line — 'yellow',
  'double yellow', 'broken yellow' — between its two ways, cut at crossings like any centre line. Red kerbs: no row
  (none seen with a place).
- f. Small standing things: none added (none seen with a place).
- Checks (checks.mjs): a grass strip where a row says one, as wide as it says; where a row lays a strip, an apron
  wherever a drive (`r` kind 1) crosses the walk, nothing standing (tree, palm, light, STOP post) on an apron, within
  1 m of a corner's ramp pad, or on the walk behind a strip leaving < 1.2 m — 0 within the rows' boxes, the map's
  counts shown. On main's tiles (kitcheck.py): 218 places where a service way crosses a walk with no apron (corners,
  ways along walks — 7 in the box of the two streets, none on them), 8 things on an apron, 3 by a pad.
