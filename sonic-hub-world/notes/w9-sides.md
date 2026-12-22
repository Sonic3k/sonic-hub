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

## 3. Slice 1 built (scratch world-2, then world-4 = the delivered bake, 310ae7e0)

Rows (all `round9`; see frontage_seen.json): walks — Emerald x 3821–4217 both sides and x 4217–4330 south: strip 1.3
(seen by the home) + walk 1.5 (guess); Amie west Garnet → Emerald and east Garnet → z 8895: strip 1.8 (seen by the
home) + walk 1.5 (guess). street_trees: a round-headed tree every 15 m in each of those strips (guess). paint: a double
yellow middle line on Emerald x 3821–4330 (seen: a yellow line; kind and extent guessed). No building row, no drive
row, no lot row (nothing seen).

- world-2 found a fault of rule b: `paved(x, z, 0.8)` counted the tree's own street (a strip tree stands within 0.8 m of
  its own kerb by nature): 15 trees of ~65. Fixed (the street's own ways skipped: f01f55ba); world-4: 65.
- world-4 against main's index: tiles 7_18, 8_17, 8_18 and routes anza-amie, amie-anza-sau-nha differ (Amie's way cut at
  z 8816, 8895, 9016 for the rows: anza-amie's feel wheelOnStraight 0.882 → 0.983°, yawOnStraight 0.153 → 0.184 °/s —
  within the limits, a little rougher; amie-anza-sau-nha 1.306 → 1.312). Held routes: main's six exactly. counts: cars at
  the kerb 26502 → 26498, roads 4202 → 4205, ways cut 7 → 10, street trees a row plants 65, standing: trees moved off a
  roadway's edge 73 → 85; standing kinds tree n 41519 → 41584, IN/EDGE/WALK 0/0/0; streets: grass strips 975 m, middle
  lines 472 m, corners whose walk follows the kerb at one width 3916 → 3911 (5 corners now join a 2.8 m walk to a
  1.8 m one); street_audit "stretches of more than one way" 358 → 359; index.xsec_steps: order only. No audit worse.
- kitcheck.py on world-4: strips by row — Emerald both 651.7 m at 1.30, Emerald s east of Amie 102.6 m at 1.30, Amie w
  164.7 m at 1.80, Amie e 61.6 m at 1.80; nothing on the walk behind a strip; map counts as main (218 / 8 / 3).
- Pictures (scratch pics/: base-*/ = main, w4-*/ = world-4; hours `sang` (9 h, the nearest to midday the page has) and
  `chieu` (18 h); cmp-w4-*.png): from above, the strip runs green between kerb and walk on both sides, broken by the
  drives' aprons, trees in it every 15 m, the double yellow line Hawthorne → x 4320; from the driver's eye the street
  reads as a residential street at last (line, trees both sides casting shade on the road in the afternoon); from the
  walk, kerb – turf – walk – lot, the trees' trunks in the strip clear of the walk.
  STILL BARE OR WRONG: the turf is too bright a green in the morning light (to be toned down: tilework.js only); the
  lots between walk and buildings are the same flat dark green as before (no front lawns, hedges, fences — no row:
  survey Q1.1/Q2.1); the buildings are the same beige blocks (no row: nothing seen); every tree is the same kind and
  spacing (guess); the strip stops at the Amie home's corners (amie.js's ground, asked); no street lights (the map has
  none, none seen); the walk east of x 4330 and south of Emerald on Amie is as before (outside slice 1).

## 4. The browser and the frame on world-4's build (scratch chk-*-4.log)

- Routes part (`PART=routes ROUTES=esa-att,att-anza-1a,att-anza-2a`): 81 of 81.
- Whole file (`ROUTES=att-hueoi`): 271 of 272 — the three new checks PASS (grass strips by row: Emerald both 652 m at
  1.30, Emerald s 103 m at 1.30, Amie w 165 m at 1.80, Amie e 62 m at 1.80; aprons: 0 in the rows' stretches, 768 over
  the map by the page's 0.5 m sampling — kitcheck.py's polygon test says 218; on an apron 0 (map 8), by a pad 0 (map 3),
  behind a strip 0). The one FAIL: "door · esa-el-segundo-2015: built in the dark" — black 9240 ms beside other heavy
  jobs; read again alone (`ROUTES=none PART=foot`): 158 of 158, black 5082 ms, PASS.
- Drive `PART=routes ROUTES=amie-hueoi,anza-amie`: 60 of 60 (main's build: 60 of 60). Frame at most — anza-amie: main
  170 calls / 580k triangles → 170 / 580k; amie-hueoi: main 228 / 773k → 228 / 784k (ceiling 460 / 1.2 M).
- wrongfaces.mjs: 3 533 592 faces, 0 wrong.
- After these runs the turf was toned down (tilework.js colours only: TURF #6a8a48 → #5c7443, DRY #9c9a5e → #8c8a5c;
  no geometry): it was a bright lawn green in the morning light; looked at again (pics/cmp-w4b.png): it now sits with the
  lots' ground.

## 5. Run 2 (the conductor's message of 14/12 ~05:20, and his answers of 04:16 / 04:37 in NEED-CONDUCTOR.md)

### 5.1 The Amie home's front laid from the street's row (answer 1 as corrected)
- Rows (frontage_seen.json `walks`, `seen: satellite 30/11/2026 at 13.9 px/m + Street View`, SEEN-9 A "MEASURED at the
  Amie home"): Amie east side z 8895–9016.5: strip 1.8, walk 1.4; Emerald north side x 4217–4330: strip 1.3, walk 1.3.
  Amie east z 8816–8895 now walk 1.4 too (guess: as measured just south). street_trees: the one street tree SEEN in the
  Emerald strip before the home (row with `at`: its place along the strip and its kind guessed). The grey utility box:
  not built (no builder for it yet, its place not recorded).
- Red kerbs (rule e, a new kind of row: `paint` rows with `kerb: red`, `at`, `length`; world.py red_kerbs → tiles `rk`,
  drawn on the kerb's top and face): the four corners of the all-way stop (10 m each round the arc: length guess) and
  both returns of the Emerald drive (3 m each: length guess).
- amie.js reads the SAME rows (it imports data/frontage_seen.json): walk back = kerb (amie.json `front.kerb`, the
  tiles' kerb as baked) + strip + walk; every front part between the old walk back (`front.w0`: Amie x 4225.0, Emerald
  z 9008.1) and the wall's line (`front.wall`: Amie x 4228.4, Emerald z 9003.1, the board fence) is moved to lie
  between the row's walk back and the wall, in proportion; the six steps keep the gate's end and start at the walk's
  back. The walls do not move. Numbers (scratch amiefront.mjs runs amie.js's own code on the JSON):
  · Amie walk back: x 4226.75 (z 8900) … 4226.48 (the entry, z 8942.6) … 4226.05 (z 9005) — the tiles' kerb is not
    straight (x 4223.6 → 4222.85), the walk follows it. Emerald walk back z 9007.25 (measured 9007.6: the tiles' kerb
    lies at 9009.85, the measured one at 9010.2).
  · Banks: Amie north of the entry 3.40 → 1.85 m deep; Amie south of the entry (before the tan fence) 1.10 → 0.70 m
    (above the 0.6 m limit); Emerald (both, before the brown fence) 4.90 → 4.07 m. The tan fence on Amie moves from
    x 4226.2 to 4227.14 (north end) … 4226.89 (south end); the ground-floor patios behind it lose that much (2.7 → about
    1.8 m deep).
  · The six steps: run 2.70 → 1.92 m, tread 0.45 → 0.32 m (≥ 0.28: they fit); the landing before them 0.70 → 0 m.
  · The place's walk area (amie.json walk.area) moves with it: the public walks to the row's walk back. The browser's
    Amie check reads the plan's area as the page holds it (live.plan.walk.area) — the same check, reading the plan
    amie.js now lays (it read the JSON from disk, which no longer is what the page draws).

### 5.2 The shops' coloured bands (question 3)
- What drew them: engine/world/tiles.js, the façade sheet's row 10 (the ground row of kind shop / strip mall / petrol
  kiosk, ROWOF 5): the band over each bay's glass was painted `['#b5553c', '#3f6f8f', '#5e7d4a', '#c79a3c'][b]` —
  red, blue, green, gold, bay by bay — so every shop front showed a run of four coloured stripes. Not the map, not the
  sign band (tilework.js draws the sign band one colour, the wall's).
- Rule now: that band is ONE plain colour in every bay (SHOP_BAND #3d4f5c, BOARDS' dark slate); names stay on their
  plain boards. No bake (the façade sheet is drawn in the page). Buildings that wear that row map-wide: 1195 (shop 1130,
  strip mall 57, petrol kiosk 8; in the corridor 141).
- LOOKED at (scratch pics/cmp-shops.png, before = main's façade sheet on the same tiles): on Emerald by Hawthorne
  (Em-walkS-across-x3900) the shop west of the corner shop wore red / blue / green / gold bays — now one slate band;
  Em-eyeW-x3890: the orange band of the shop at Hawthorne's corner now slate. Two shops on Hawthorne Blvd (ways
  442295020, 442269616) show no change: their sign band (tilework, one colour) covers that row.

### 5.3 The lot's front as rows (frontage.py lot_fronts)
- Reads `lots` {map id: ground lawn/bed/paving, bed m along the wall, path 0…1, drive {at, w}, close {kind, stuff, h},
  src}; draws the ground between the front edge and the walk's back (found along the front's outward normal) into
  the tiles' `a` (1 green, 2 concrete, 3 bare = a bed), the closing line into `bl` through the same laying and test as
  the map's barriers (0.3 m behind the walk). No row → nothing (world-5 = main).
- Rows of slice 1, guess: 25 apartment blocks of the first row — a 1 m planted bed along the front wall, lawn to the
  walk; 2 houses — lawn. No path (the builder's door is itself placed by a guess: a path would miss it), no closes
  (none seen). world-6: 27 rows, 52 areas.

### 5.4 A block's front parts (kit d `parts`, tilework.js, bx[7] bits 64–512; detail only)
- Already there: balconies (flag 4, slabs and rails), garage doors on houses (flag 2), doors with trim, sign bands and
  boards in plain letters, roofs by shape — a "tile skirt round a flat roof" IS the mansard shape (roof: mansard with a
  tile colour), fences/walls/hedges along a line.
- Added: `carports` (the ground floor's front a dark bay on posts every ~2.8 m under a beam), `stair` (an outside stair
  of ~0.18 m risers up one end of the front to a gallery along the floor above, its railing, posts), `canopy` (an entry
  canopy on two posts at the front's middle), `ramp` (a garage's dark mouth at the front — the slope down is not drawn),
  `name` (a board in plain letters on the wall, from the row; only when SEEN on the building — so none is shown).
  Cost: boxes and panels, tens of triangles each.
- Test rows (guess, one each, not spread): carports ES-61, stair ES-67, canopy ES-69; San Bonito (EN-74) 2 storeys
  (read: listing text, B0) with the garage mouth (guess); Mikado (ES-76) and Castellana II (EN-67) 2 storeys (read).
- LOOKED at (pics/cmp-parts.png, driver's eye from the far side of Emerald): the stair and gallery read as such; the
  carports' dark bay reads; the garage mouth on San Bonito reads; the canopy is hardly seen from the road (small,
  under the tree). WRONG: a block given 2 storeys by a row keeps the map's height (San Bonito 10.2 m → two floors of
  ~5 m, tall windows; Mikado 8.2, Castellana 8.5 m) — the row needs a height (or the half-sunk garage counted) — asked.

### 5.5 Pictures of the home (pics/cmp-home.png; before = world-4 with main's amie.js; after = world-6)
- From above: the strip now runs past the home on both streets, red paint on the corners' kerbs; the bank on
  Emerald is narrower, the fence and sign where they were. From the walk on Amie looking at the entry: kerb – strip –
  walk – the bank and the gum tree's trunk right at the walk's back; the steps and gate as before (shorter treads).
  From the walk on Emerald: strip, walk, bank, boulders, the brown fence. STILL WRONG, not mine: the name board on its
  post shows its letters mirrored from the walk (amie.js's sign: its back face carries the texture reversed) — before
  and after alike. The grey utility box is not built.

### 5.6 The browser on world-6's build, and the home's sign
- Routes part 81/81; whole file 272/272 (every Amie check: walk held to the tiles, six even steps 0.147 m, both streets
  kerb to kerb, the stall, on foot to both streets; the three kit checks: strips by row, aprons 0 in the rows' stretches,
  nothing on an apron / by a pad / behind a strip); drive amie-hueoi + anza-amie 60/60 — frame anza-amie 170 calls /
  580k, amie-hueoi 228 / 784k (main 228 / 773k); wrongfaces 3 533 380 faces, 0 wrong.
- The sign "EMERALD VICTORIA" read mirrored from the walk (main too). Cause: amie.js laid the board's one lettered face
  (facing the street, `sign.facing`) with its texture's start (u = 0) at u = −w·uL where uL = −s for a board along x:
  for a face turned to +z (Emerald, south), seen looking north with east on the right, that put the text's start at
  the EAST end — the letters ran east to west. The face was the right one; its u ran the wrong way. Now uL = ax ? s : −s
  (a board along z, facing +x, likewise). The board is read from one side only (the street's); its back is plain. Also its post stood in front of the letters (the post 0.05 m out, the face 0.04): the board is now 0.13 m thick round its post, the face 0.07 m out. LOOKED at (pics/sign-after2/home-emerald-walk-across.png): "EMERALD VICTORIA / 20710 Amie Ave" reads right from the walk, nothing across it.
- Other lettered boards on these streets: anza.js has none with letters (the church's pillar, the business park's
  low sign are plain); the tiles' name boards (tilework.js letters(): its right-hand direction (o.z, −o.x) is the
  viewer's right for a face turned to o) read right — "7-ELEVEN" on EN-54 seen from Emerald's south walk; the pylon
  signs carry their own letters on each face (the same rule).

## 6. Run 3 (sides-run3.md, the conductor 14/12 07:10; his word on the storeys rule 07:16)

### A. Proportion — a storey is 2.9 m
- Data: frontage_seen.json `storeys` {height by kind (apartments, house, terraced home: 2.9), parapet 0.5, half level
  1.2} — guess, from memory (9 ft 6 in).
- A ROW's storeys give the height: walls' top = base (1.2 where the row names a half-sunk garage — `ramp` — or its
  own `base`) + storeys × 2.9 (+ the parapet on a flat roof). The map's height stays beside; where they differ by more
  than 1.5 m the building is listed for the survey (index.json frontage.heights_disagree).
- The map-wide rule (ON on the conductor's word): a house's, terraced home's or block's storeys guessed from the map
  were round(height to the ridge / 3.0); now max(1, round((walls' top − parapet) / 2.9)), the walls' top being the
  eaves tile_row already works out (a pitched roof's ridge less its rise; a flat roof's height). The walls do not move.
  My estimate before turning it on (main's table, eaves guessed): 21 777 of 40 234 change map-wide, 340 of 580 such in
  the corridor's 1 312 buildings (26 %); the bake's own counts below.
- tilework.js: a home or block near a route whose bake wrote its door/base/parapet (bx[12–16]) lays its storeys
  between a base and a parapet, each floor storey-high, on its own façade rows: windows of 1.2 m glass on a sill
  0.95 m over the floor, widths 1.2 / 1.8 / 2.4 m by bay.

### B. The front every home and block has (detail only: frontage.py rule F)
- Already: balconies (slabs), garage doors, doors (a panel), sign boards, roof shapes, fences/walls/hedges.
- Added (each a parameter with a plain default by kind and a seed): window frames (light), sills with their shadow,
  glass with the sky's tone and a reflection, a pale curtain in some bays, a mullion on the wider ones; a door with a
  frame (the row's `trim`, else one of three by seed), two panels, a stoop (or steps up to a base), a small lamp —
  at the door's place the bake writes (bx[12]: a house's by the rule tilework used, beside its garage; a block's at
  its front's middle, guess); the roof's edge: a fascia band at a flat roof's parapet in the trim's colour; a darker
  base band 0.45 m (half the buildings, by seed); a long block's walls in two or three tints of its colour; balcony
  rails as iron (top and bottom rail, pickets 0.25 m) unless the row says `balcony: panels`. Not now: downpipes,
  meter boxes, wall lamps.

### C. Parked cars (tiles.js carShape; one rule for every parked car; the driven car and his own car untouched)
- Four shapes: saloon (4.75 m), hatchback (4.15), sport-utility (4.7, high), pick-up (5.35, a cab and an open bed);
  each a body with bonnet and boot, a glass house with B and C pillars in the body's colour, wheels under dark
  arches, pale front lamps and red rear lamps, a dark bumper line. No badge, grille or plate. Colours as before
  (white, silver, black, greys, a blue, a red, a beige, a green). The shape by place (carKindAt: 40 / 20 / 28 / 12 %).
- Two levels: the page already switched a parked car's geometry by the tile's distance (90 m); now within 90 m four
  instanced meshes (a shape each, +3 draw calls a near tile), beyond one plain saloon without wheels (as before).
  The hand-built places' parked cars (Amie, Anza, Phở Huế Ơi, the garage) take the saloon.

### D. The path to the door, the drive's width
- Lot rows may say `path: door`: the path meets the door the builder draws (one place). Slice 1's 27 lot rows now
  carry it (guess, as their door is).
- drives rows with `way` give that map way's apron its `width`: the Amie home's two drives SEEN — Emerald 6.0 m (it
  was 6.4 in DRIVES), Amie 7.0 m (it was 2 × half width + 1.4).

### E. Tree forms
- The kit had: fig (a wide spreading broadleaf), round (round-headed), gum (tall eucalyptus), the fan palm (tall and
  thin by its height). Added: upright (a narrow upright broadleaf), cypress (a dark column), flowering (a small
  spreading tree in bloom, purple). Not yet: a feather palm, a thick date palm, a pine (each needs its own crown
  geometry in plants.js — fronds on a feather rachis, a heavy crown on a thick trunk, tiers of needle sprays — and a
  far blob; about a day's work each to look right). No slice-1 tree was changed.

### F. The shops' band by tenant
- The texture cannot know tenants (one sheet for all). So the band is now geometry over the shop's ground row when it
  is one storey: the row's glass part from the sheet, the band (its top 30/128) a strip in ONE plain BOARDS colour
  (not the cream) chosen by the building's seed; a strip mall, or a building with several names, gives each tenant
  its own colour along its front edge (as many as its names, at least two), its other walls the first tenant's.
  A two-storey shop keeps the sheet's slate band.

### The delivered bake of run 3 (world-7, 0c79382c) against main
- Files: 161 of 248 differ (every tile with a home or a block near a route: bx gains door, base, parapet, trim,
  balcony; storeys re-guessed map-wide). Held routes: main's six exactly. No audit worse; index keys that differ:
  counts (cars at the kerb 26502 → 26500, red kerbs 34 m, street trees 66, trees moved off a roadway's edge 73 → 86,
  ways cut 7 → 10, roads 4202 → 4205), feel of anza-amie and amie-anza-sau-nha (Amie's cuts, as in run 1),
  frontage.audit (the counts below, lot fronts 27 rows / 131 areas, rows 6, heights disagreeing 3),
  frontage.heights_disagree, standing (parked cars 73638 → 73636, trees moved 73 → 86), street_audit stretch rule
  (358 → 359), streets (grass 1166 m, middle lines 472 m, corners at one width 3916 → 3910, ways joined 922 → 923),
  index.tiles, xsec_steps (order only).
- The storeys rule, the bake's own counts (map / corridor): 24 513 / 332 re-guessed — house 2→1 19 984 / 277,
  house 3→2 2 763 / 24, house 4→3 136 / 2, house 2→3 39 / 0, terraced 3→2 788 / 12, terraced 2→1 76 / 1, terraced 3→1
  20 / 0, flats 2→1 396 / 8, flats 3→2 255 / 7, flats 4→3 30 / 1, a few others.
- Heights a row and the map disagree on (FOR THE SURVEY — count the floors, look for a podium): Castellana II (EN-67)
  map 8.5 m, listing 2 storeys → 6.3 m; San Bonito (EN-74) map 10.2 m, 2 storeys over a half-sunk garage → 7.5 m;
  The Mikado (ES-76) map 8.2 m (to its ridge), 2 storeys → 5.8 m to the eaves.
- Frame (drive amie-hueoi + anza-amie, 60 / 60): amie-hueoi 228 calls / 784k → 231 / 1003k triangles; anza-amie
  170 / 580k → 173 / 748k (ceiling 460 / 1.2 M). Tiles in node (8_18, 7_18, 8_17, 6_11): 140k → 171k triangles after
  the pickets were made flat bars (217k with boxes). The rest is the cars' four shapes near the eye (~98 triangles a
  car against ~62). Under the ceiling, but the heaviest frame on these routes rose by about a fifth.
- LOOKED at (scratch pics/cmp-r3-a…d.png, main beside world-7, 18 h): the corridor's spots (Hawthorne at 190th, Inglewood
  at Artesia, Inglewood in Lawndale, Anza north of Spencer, Nash, Hawthorne at Emerald): nothing worse — from the road
  the houses there stand too far back to show the change. The houses on Amie between Spencer and Garnet now read as
  one-storey houses (a door with its stoop, framed windows) — but the first build showed a one-storey home's window
  stretched over a 4 m wall (the row stretched to the eaves): mended (the row at 2.9–3.1 m, plain wall above), the
  pictures after it in pics/r3-final-*. Flats 2 → 1: three of the corridor's eight looked at — 442272925 (Hawthorne,
  a long low block, map height 4.6 m, flat roof: one storey reads right with that height), 442283319 and 442322572
  (Inglewood, 4.7 m): the map's heights are a single storey's; kept (the rule follows the map's height). The blocks
  on Emerald: framed windows on sills, picket rails, the tuck-under bay, the stair and gallery, San Bonito two storeys
  on a base with its garage mouth. STILL WRONG: San Bonito's walls end at 7.5 m where the map has 10.2 (the survey);
  the cars read better close (lamps, pillars, sloped glass) but from 30 m are still plain boxes; the trees' new forms
  stand nowhere yet (rows only).
- The browser on world-7's build (with the one-storey mend): routes part 81/81; whole file 272/272 (Amie's frame at
  most 199 calls / 931k triangles from above at night); wrongfaces 3 678 580 faces, 0 wrong. The two drives (60/60,
  frame above) ran on the build just before the one-storey mend (a few quads a house).
- Morning light (pics/cmp-r3-sang.png): the houses on Amie read as one-storey houses — framed windows at a storey's
  height, a door with its frame, stoop and lamp, a darker base band; the blocks on Emerald with picket rails; the
  turf, the trees, the double line; the cars close up show lamps, pillars and sloped glass.

## 7. Run 4 (sides-run4.md, the conductor 14/12 15:35): slice 1 made TRUE from SEEN-9 B1 (satellite 14/12) and B2 (street 5/2025)

Base: f62f8ca9 (the third union, baked). Rows are written by scratch scripts (/home/claude/esa/w9/sides/rows1.py … rows7.py,
rows2b.py; seenio.py rewrites a section of frontage_seen.json one row a line, the rest byte for byte). Every row carries
`seen: satellite 14/12 (SEEN-9 B1)` / `seen: street 5/2025 (SEEN-9 B2)` with the words it rests on, or `guess: …`.

### Rules added (each reads rows; no row → nothing)
1. (7cc9e85c) A `paint` line row may carry `along` [[x, z], [x, z]]: the middle line only between the two points' projections
   on the street's ways it lies along (streets.py). A building row may carry `pieces` [{x or z: [from, to], storeys, roof, …}]:
   world.py cuts the footprint there, each piece a building row of its own (id `<map id>#k`), the rest keeps the map's id.
   A row's `height` (seen) is the walls' top; the base is what is left under the storeys.
2. (9bfb8756) Trees and palms by KIND: forms added in engine/plants.js — `pine` (tufts on short limbs up a bare trunk, 256 tris),
   `umbrella` (a forked trunk, a flat canopy, 174), `lollipop` (a clipped ball on a stem, 172), and a queen palm's feather head
   (164; the tiles' palms carry a kind: `p` [1, x, z, kind, h], `palms` stride 6, a near pool a palm kind). One rule for a tree row:
   kind, place, height, source — `trees` (a lot's: where it says) and street_trees `at` entries (taken to the strip's middle).
   A row's height h → the tiles' size h / the form's unit height (world.py TREE_UNIT_H = plants.js UNIT).
3. (ae50a389) WHAT CLOSES A FRONT: `closes` rows {street, side, from, to, kind, h, colour, base, back} laid along the walk's back
   found every 0.5 m from the street's line (frontage.py closes; open where no walk is found: aprons), tested as the map's
   barriers (lay_line). New `bl` kinds: 7 stucco wall with cap, 8 split-face block (courses near a route), 9 breeze-block
   screen (its holes near a route), 10 cable railing; bits 5–9 a colour (CLOSE_COL), bits 10– a raised foot (dm). Walk rows may
   carry `strip_kind` and `strip_kinds` [{from, to, kind}]: grass, grasses, earth, red pavers, dry grass (the tiles' `ks` kind
   4, 9–12; tilework.js STRIP_GROUND). Lot rows may carry `path_at`, `ground_at`; a building row `door` [x, z] (the builder's
   door and the lot's path both there).
4. (e7a35a0e) A building row's `make` (frontage.py MAKE_BIT → bx[17], its numbers bx[18–23]; tilework.js one builder each):
   garages, board band, deck rail, two bands, battens, stone panels, brick arches, canopies, portico, eave, ridge across,
   stairs, ramp at, tall mansard; `accent`, `accent2`, `count`, `eave`, `ramp_at`, `garage` (false: no garage door on a house).
5. (1df662a7) Paint rows `stop` [x, z] (an arm's limit line where seen; `lanes: inner` across its own lane only; `word` m
   behind), `figure` (left/through/right arrow, STOP at [x, z] facing deg), `mark` (a white or yellow line along two points).
6. (ef978990) `poles` rows {id, at, kind one/two crossarms, line, to, light deg} (frontage.py things: settled clear as the
   map's, wired along their line and to `to`, a cobra-head on a pole where `light`; `pw` kind 4 a pole with two crossarms,
   ARMS[4] three levels); `things` rows {kind parking sign / speed limit / hydrant / cabinet / mailbox / name board /
   pedestal, at, facing, h, w, text, colour} → tiles `sk`; a building row's `names` (several tenants' boards). A new check:
   the SEEN rows stand where they say.
7. (1487a62d) amie.json: trees may carry a tint, banks a ground colour, front plants a tint; the sign its board's and letters'
   colours; treeAt knows `pine` and `umbrella`.

### Scratch bake r4a (slices 1–3 rows, 15:56–16:31) against f62f8ca9's world
- Files: 16 of 248 differ — index.json, the three slice tiles (7_18, 8_17, 8_18) and 12 routes over Emerald/Amie (the cuts).
  Held: the six exactly. No standing kind IN/EDGE/WALK > 0.
- Index keys: counts (buildings 58668 → 58673: the 4 pieces of the walled complex + …; cars at the kerb 26500 → 26491; roads
  4205 → 4212 and ways cut 10 → 17: Emerald cut at x 3862, 3877, 3902, 3913, 3922, 4111, 4168 for the walk rows; street trees
  a row plants 66 → 25 (the guessed every-15-m rows out); trees a row places 57, 9 left out within 0.8 m of a roadway — of the
  map's drives (moved for r4c); trees moved off a roadway's edge 86 → 73), feel of 6 routes over Emerald (wheelOnStraight
  e.g. amie-esa-hawthorne 1.544 → 1.593, yawOnStraight 0.317 → 0.332: within limits — the new cuts' joints), streets (middle
  lines a row asks for 472 → 39 m: the three stubs, cut at the crossings' lines; grass strips 1168 → 1027 m, other strips:
  dry grass 20, earth 29, grasses 33, red pavers 13 m; corners at one width 3910 → 3911; ways joined 923 → 930; driveways
  5116 → 5118), frontage.audit (buildings as seen by a row 6 → 22; heights a row and the map disagree on 3 → 18 — the walled
  complex's single-storey ranges, whose map heights 6.9–8.2 m are no storey's: FOR THE SURVEY as the rule says, not a fault;
  lot fronts areas 131 → 46 (no guessed bed and path), rows 27 → 29; closes 24 rows, 625.5 m laid, 1 piece of 4 m left out
  over a walk), frontage.kinds (apartments +5: pieces), standing (palm +46, tree −30), index.tiles (the three tiles' sizes).
- Pictures (pics/r4a/, list-r4.json: the survey's own viewpoints, driver's eye 1.25 m, 9 h; LOOKED at in r4a-sheet1…3.png):
  the short doubles at Hawthorne and at the stop, none between; the red-tipped hedge and black picket fence before the car
  park; the split-face wall with the picket fence 3 m back at EN-58; the tan stucco wall along the complex with a two-storey
  gable block behind it; the white picket fence at EN-64; the earth strip before ES-77/78; the fan-palm cluster at EN-60.
  WRONG (and mended for r4c, 49196949 — with the conductor's notes of 16:37): the tall pine read as a pole with tufts; the
  purple-leaf plum violet; the big broadleafs light; hedges flat green; a white stair of 20 steps from San Bonito's door to
  the kerb (its 3.4 m base); 12 tree rows not standing (9 by the map's drives, 3 east of x 4330 with no row on that way).

### Scratch bakes r4b … r4f (all seven slices), what each found
- r4b (16:31, slices 4–7 rows as first written) and r4c stopped at the end: the poles' audit in `finish` had no radius for
  the new pole kind 4 (81fba782). r4d (16:58): whole file 271/273 — FAIL "a tree is leaves all the way in" (the clipped ball
  had a solid core: 240 faces; f71cb193, engine only) and the new SEEN-rows check (2 trees not standing; its apron test took
  the map's own poles — scoped to the rows, 92320338); its pictures LOOKED at (pics/r4d-sheet1…3.png, below). Pole, thing and
  tree rows the bake settled more than 1.5 m from their point were put where they stand, each with its reason (3580afe8,
  e0efe15a, 0e422505): five poles and two things off the map's drives and the walk's clear width, palms and pines off
  AW-26's, AE-28's and EN-68's drives, pines spaced 2.8 m (at 1–1.7 m apart the bake keeps one). The second pine north of
  AE-30's apron is taken out: the map's drive lies where the words put it (FOR THE SURVEY).
- r4f: routes part 81/81, whole file 272/273 (one pine 0.73 m from AE-28's paving: moved for r4g).

### The conductor's notes of 16:37 (on r4a) — taken in (49196949)
Pine a dense dark oval crown from a third of its height, 0.4 × it wide (the tiles' form; the home's pines r = 0.19 h); the
plum burgundy; the big broadleafs' crowns dark glossy by a row's tint (p[5]: 6 dark glossy, 7 dark); a row's hedge dark green
in clipped pieces with an uneven top, the red-tipped one rust-red on top; the home's hedges dark green; San Bonito's door no
longer stepped out 20 steps to the kerb (a door over a base of more than a half level stands at the ground). NOT done: the big
broadleafs' trunks (the fig/round forms are the whole map's street trees: a form of their own would be another pool).

### Pictures of r4d (the survey's own viewpoints, driver's eye 1.25 m, 9 h; pics/r4d/, sheets r4d-sheet1…3.png), LOOKED at
Right against B1/B2: EN-51's two red canopies and plain boards (WINGSTOP), its grey panels, the cable railing on the low wall,
the grey-green cabinet, the red kerb from Hawthorne; the two poles at x 3888/3892 with wires; EN-58 two storeys under red tile
with a dark stair, its split-face wall and picket fence 3 m back; the complex's tan wall with the two-storey gable blocks
behind it; Castellana II's stone panels, eave, queen palms; EN-69's door and steps; The Emerald's dark battens and eave; EN-71's
orange shake mansard with its windows in the slope; The Mikado peach with its garage mouth and dark hedge; SAN BONITO's board at
the corner, the stop sign, red returns, the stop bars on the inner lanes; the garage ranges ES-77…81 (doors, board bands in
their colours, the gable set back); Garnet Arms' two red bands and its four umbrella pines; AW-24's portico, galleries and the
parking under it; AE-27's blank wall and hedge; the SPEED LIMIT 25 sign; the home's sea-green sign.
STILL DIFFERENT from SEEN-9: EN-61's brick-and-arches make is drawn on a short piece of its front only (the edge the bake takes
as its front is a jog of ~6 m), so it reads as a red box; the big broadleafs' trunks chunky (above); the garage ranges carry a
door between their garages (the block's entry rule); EN-69's dark wood middle panel, San Bonito's recessed balconies and its
script on the Amie wall, AW-27's awning, the gates set back in the walled complex, the guys and the lean of the pole at Amie
z 8997, the agaves of the earth strip, the tall grasses (colour only), the raised lots behind retaining walls (the ground not
raised) — not built. Balconies stand on blocks where none were seen (the kind's default) — the conductor's 18:08 notes, run 5.

### Still guessed in slice 1
Walk widths where no one was measured (most rows: 1.5 m), the strips' widths taken as one figure per stretch (1.6 / 2.4 / 2.0),
the heights of most trees and their place across a lawn, the kinds of B1-only trees (round, x 4325/4336/4339/4349; z 8914),
colours' shades (from the words), closings' heights where not stated (EN-60's), red kerbs' lengths at drive returns, the
sizes and turns of the name boards, which side the storey stairs and doors stand, and every building's storeys not named in B2.

### The delivered bake (r4g, 14/12 19:10–19:47, copied whole into places/south-bay/world) and its runs
- Against f62f8ca9's world: index.json, tiles 7_18, 8_17, 8_18 and 12 routes over Emerald and Amie differ (the routes: the 8 new
  cuts on Emerald). Held: main's six exactly. data/frontage_table.csv.gz: its content changed (the rows) — committed.
- Index keys that differ, each with its reason: counts (buildings 58668 → 58677 and "pieces a row cuts" 8: the walled
  complex's and the garage ranges' pieces; red kerbs 34 → 225 m; roads 4205 → 4213, ways cut 10 → 18: the walk rows' cuts and
  Eastwood Ct; cars at the kerb 26500 → 26489; street trees a row plants 66 → 28, trees a row places 65; trees moved off a
  roadway's edge 86 → 73), feel (15 routes over Emerald/Amie, the cuts' joints and the limit lines placed where seen: stops
  move 0.3 m, e.g. amie-att-hawthorne wheelOnStraight 0.781 → 0.837, amie-esa-hawthorne 1.544 → 1.593 — within the limits),
  frontage.audit (rows' buildings 6 → 48, closes 24 rows / 625.5 m / 1 piece left out over a walk, lot fronts 131 → 46
  areas, poles a row places 20 (14 with two crossarms), wire spans +14, street lights on poles 4, small things 23;
  WORSE, told at 17:40: "a roof drawn flat where the map says otherwise" 0 → 5 — the SEEN flat garage-range fronts and EN-69 —
  and the survey list "heights a row and the map disagree on" 3 → 35), standing (palm 11309 → 11358, tree 41584 → 41559;
  IN/EDGE/WALK 0), street_audit (loose end 72 → 73, corridor 10: the SEEN lane line's start at Hawthorne, told at 17:40;
  stretch rule +1/+1), streets (middle lines a row asks for 472 → 40 m; grass strips 1168 → 1088 m and other strips: dry grass
  20, earth 29, grasses 33, red pavers 42 m; limit lines a row places 5, figures 2, lines 12 m; driveways 5116 → 5118; ways
  joined 923 → 930; parked cars kept off a crossing 771 → 769), index.tiles (the three tiles' sizes).
- Browser on its build: routes part 81/81; whole file 273/273 (the new SEEN-rows check: trees and palms 93/93, poles 20/20,
  small things 23/23, on an apron 0, closings short 0 of 24; the kit's three: strips as wide as their rows, aprons 0, nothing on
  an apron / by a pad / behind a strip); drive amie-hueoi + anza-amie 60/60; wrongfaces 3 688 404 faces, 0 wrong.
- Frame (budget 1 050k / 780k, calls not above run 3's): amie-hueoi 231 calls / 1 003k → 231 / 1 016k triangles; anza-amie
  173 / 748k → 173 / 760k. Tiles in node (merged meshes, 7_18 + 8_18 + 8_17): 100.1k → 107.8k triangles.

## 8. Run 5 (sides-run5.md; the conductor's 18:08 notes and his answers of the evening)

Base: 65319ade (run 4 delivered, taken into ai/w9). Rows by scratch scripts rowsA.py (part A), rowsB.py (part B).

### Part A — the eight notes of 18:08 (4c9a445f)
1. Roofs: a row's pitched roof (hipped, gabled, skillion, pyramidal) is built with its eave — the roof laid over the walls'
   rectangles grown by 0.5 m on every side (its foot lower by the pitch over that, the ridge where it was), a soffit in the
   wall's shade facing down, a fascia along its edge (frontage.py PITCHED/EAVE_M → make bit 256 with bx[22]; tilework.js
   roofOn `eave`). Flat roofs stay flat.
2. Rows may say `balconies: false` (ES-73, AE-24, AW-27, San Bonito; part B: ES-03, ES-34, ES-36, EN-01, EN-24).
3. The walled complex's wall: `pinkish tan stucco` (#e6cdb8), the stucco wall kind now in the plain smooth material with a
   lighter cap; its three gates: `closes` rows at given points (`line`) — black steel gates across the drives set back
   (ES-60 8 m, 7 m wide; ES-64 6 m, x 4013…4020.5; ES-68 6 m, guess) and the wall's returns from the walk's back to them.
4. EN-51: make `metal panels` — pale grey panels (accent2) over every wall above the storefront with fine joints every
   1.2 m, its band in the same grey, plain.
5./6. A make covers the WHOLE street face: every edge facing as the front does within 3.5 m of its line (EN-61's face is two
   edges, 21.4 + 7.7 m: the run-4 make stood on the 7.7 m jog only); the once-only builders (garages, stairs, portico,
   mouth, wood panel) on the main edge. EN-69: `wood panel` (a full-height dark brown board panel at the mouth's place), the
   garage mouth at the face's middle (ramp_at), `door: false`.
7. The two name boards were built (run 4's check found them): Castellana II's stood behind the queen palm's trunk at x 4065
   (moved to 4067.6); The Emerald's (1.4 m high, 2 m behind the walk) is hidden from the roadway by the cars parked at its
   kerb — pictures from the walk in list-r5a.json.
8. The big row-trees: a form of their own, `glossy` (kind 9: a dense dark glossy crown on a slim pale trunk, 0.6 m for a
   12 m tree; 362 triangles), the fig at Amie z 8968 (dark rough bark, heavy low limbs) stays a fig. And the garage ranges'
   pieces `door: false` (no door between their garage doors); San Bonito `recessed balconies` (dark openings with a solid
   parapet across their foot).

### Part B — the rest of the two streets (db1af54b), rows from B3 (where) and B4 (what)
New: a `weeping` form (a pepper tree: gum's hanging sprays round a wide light crown, 422 triangles); a strip kind `paved`
(drawn as the walk — the walk at the kerb with tree wells, by Hawthorne); a wall colour `slate blue`; `things` kinds `pole
sign` (a pale board on a pole, its name on both faces) and `street light` (the tiles' own steel light, `p` 2). anza.js
(hand-built, its data): the park's row along Emerald is anza.js's — now `rowKind: weeping`, four trees (B3: four, at x 3263…
3290; the two east of x 3292 taken out); the storage's wall (anza.js's) grey and 3 m. NOT laid, for the conductor: B4's black
picket fence between brick piers on Emerald's north side x 3133…3199 — anza.js's alley wall runs along that walk's back to
x 3180 (part A); no walk row on the north side x 3000…3213.5 nor x 3213.5…3312 (anza.js's ground begins at today's walk's
back there: the alley wall, the park); the south side x 3213.5…3312 likewise (the storage's gravel bed).

Width (kerb to kerb, m): laid (part A, WIDTHS) against B3 (which reads 0.5–1 m narrow by its own check):
| stretch | laid | B3 | |
|---|---|---|---|
| Anza → alley (x 3012…3114) | 14.7 | 11.8 | B3 2.9 narrower: for the survey |
| alley → Ladeene (3114…3213.5) | 14.7 | 13.5 | within B3's bias + 0.2 |
| Ladeene → lawn's end (3213.5…3312) | 15.1 | 14.5 | within |
| lawn's end → Earl (3312…3415) | 16.5 | 14.4 | B3 2.1 narrower: for the survey |
| Earl → Hawthorne (3415…3810) | 13.3 | about 12 | B3 1.3 narrower: borderline |
Part A and B3 nowhere agree against the laid width (part A IS the laid one): no width changed.

### Scratch bakes r5a (part A) and r5b (A + B), the delivered bake r5c
- r5a: 5 files differ from r4g (index, the four tiles of the two streets): part A only. Pictures (pics/r5a, r5a-sheet1.png,
  roof.png) LOOKED at: EN-51's grey panels; the complex's pinkish smooth wall, its two-storey gable blocks with eaves, a gate
  set back between the wall's returns (E4012-S); EN-69's dark wood panel and garage mouth, no door; ES-73's battens, no
  balconies; the glossy slim-trunked tree at x 4288. From higher (roof.png) the row roofs stand with their eaves (AW-15's and
  AW-17's red tile hips, EN-64's brown hip); from the driver's eye a two-storey low hip shows only as a band — as in reality
  at that distance.
- r5b: 147/152 trees, 31/34 poles standing; the rest settled off drives by the bake — put where they stand (30a696f4).
  Pictures (pics/r5b, r5b-along.png = B4's along-views, r5b-side.png) LOOKED at, against B4: the stub, lane line and arrows
  at Hawthorne west, the car park's rust-red trees, the weeping tree in its well; the red-brick wall with the white pierced
  balustrade and the white picket fence at 3911–3915; the tan block wall at the motor yard; the white church and the tall
  steel light; the storage's grey wall with its red band and the STOR-MOR pole sign, the weeping pepper trees; the tunnel
  of glossy broadleafs with the black picket fence; the navy-banded white blocks with the slate-blue planter; EN-01's
  yellow-cream block; Amie's single-storey houses with their hipped roofs, its west poles with three cobra-heads, the STOP at
  Spencer, no. 20502's low wall and pickets.
- r5c (21:30–22:05, 14/12): every row standing (152 trees, 34 poles, things in place). Its first runs died with the
  machine (22:15); they had shown 1528 wrong faces — the eaves' soffits wound against their normal (fixed in tilework.js by
  their own cross product: page code, no bake) — and one FAIL: the car at Emerald under the church lawn's trees, 2 within
  15 m — my anza.json row of FOUR (B3) where the row of SIX measured on 28/11 was right (the conductor 15/12 17:34).
- Restored (15/12): anza.json's park row of six (kind weeping kept); and, looking for the same mistake, the home's "tall pine
  before the north wing's west end" (SEEN-9 A, measured 30/11) that run 4 had taken out — back as a pine at its place.
  Neither file is read by the bake: r5c stays the delivered bake.

### Delivered (r5c's world in the tree, the page built 15/12 with the soffit fix and the restorations)
- Against run 4's delivered bake (r4g): held routes main's six exactly; index keys counts, feel, frontage, standing,
  streets, tiles differ. counts: red kerbs 225 → 448 m, street trees a row plants 28 → 57, trees a row places 65 → 95;
  streets: grass strips 1088 → 2372 m (+ earth 49, grasses 60, paved 50, red pavers 83 m), middle lines a row asks for
  40 → 88 m (the stubs), limit lines a row places 5 → 13, corners at one width 3910 → 3900 (the walk rows); feel of 16 routes
  over Emerald/Amie (the limit lines placed where seen move their stops) — within the limits. WORSE, told 14/12 21:30:
  "a standing thing of frontage on a roadway" 4 → 7 (the complex's three gates across their drives), "a roof drawn flat
  where the map says otherwise" 5 → 7 (ES-42/43: B3 flat), the survey list "heights a row and the map disagree on" 35 → 67;
  closes left out over a walk 1 → 2 (corridor 0 → 1). Loose line ends 73 as run 4.
- Runs on its build: routes part 81/81; whole file 273/273 (the SEEN rows: trees and palms 152/152, poles 34/34, small
  things 30/30, on an apron 0; the car at Emerald under the church lawn's trees: 4 within 15 m); drive amie-hueoi +
  anza-amie 60/60; wrong faces 3 693 377, 0 wrong (1528 before the soffit fix).
- Frame (budget run 5: 1 100k / 800k, calls ≤ 240 / 180): amie-hueoi 231 calls / 1 016k → 231 / 1 024k; anza-amie
  173 / 760k → 173 / 771k.
- Pictures of the delivered bake (pics/r5c, from the survey's viewpoints; sheets r5c-1-along-emerald.png (B4's along-views),
  r5c-2-amie-and-sides.png, r5c-3-part-A.png, r5c-4-tops.png) LOOKED at. walk-E4140-S stands inside a wall (my viewpoint,
  wrong): The Emerald's board is in the tiles (the check finds it) but not pictured from the walk.
- Still guessed in part B: every walk width (1.5) and most strip widths (1.5), tree heights where not given, which footprint
  is the church's red-brick part and the second craftsman house, the gates' set-back at ES-68, the paint arrows' exact
  places across, red kerbs' lengths where not given, sign sizes. Still different from SEEN-9 (not built): the pollarded
  trees' knobs (drawn round), the stacked-stone bases and porches of the craftsman houses, the glass wall of ES-34, the
  coloured balcony fronts of ES-01 (one colour), the brick piers and ball lights at Emerald Woods, the half-round planted
  islands, the long pinkish wall across Spencer, the solar panels, the poles' leans and guys, the wall script at San Bonito.

## 9. Run 6 (sides-run6.md, the conductor 15/12 19:05; Chrome not connected: what the file calls a guess stays a guess)

### C first — the new test on run 5's delivered bake (r5c), before any change
No SEEN tree, palm, pole or small thing inside a building's outline (the tiles' `b` and amie.json building.outer,
anza.json house.outline): it caught SEVEN rows — San Bonito's broadleaf (4173, 9002.5), AW-17's conifer (4203, 8850),
ES-69's second tree (4105, 9031), ES-76's second pine (4178, 9029) and its corner tree (4203, 9031), B4's redwood-like
conifer (3150, 9000.25), The Emerald's name board (4138.5, 9029). Each is a row whose words put it "in the lawn",
"in its yard", "in front", "before" a building, with no place across given.
- The LAWN RULE (frontage.py lawn_at): such a thing stands midway between the walk's back and the building's face;
  the row keeps its place along the street, carries `lawn` (the side of the street its lot is on) and its src says how
  the other was got. Applied by its words, not only to the seven: 22 rows (also EN-67's five queen palms and its
  flat-crowned tree, EN-74's thin palm, AW-20's lollipop, AW-17's purple tree, ES-69's other two, ES-76's first pine,
  B3's row before the white-roofed building at x 3681 and a front-yard tree at 3502.5, the Castellana II board).
  Kept as their words give them: rows whose place across is SEEN (satellite points, "z 9006" — EN-58, EN-60, EN-64,
  EN-70). A street-look "about (4203, 9031)" counted as an estimate, the lawn its words. ES-69: B1's crowns at z 9027
  lie over the wall's line, the trunks behind it by B2's words. One row found no lawn (3515, front yard): kept.
- The Emerald: between the walk's back (z 9026.24) and the map's outline (z 9027.9) the bake has 1.66 m — B2 has
  "Lawn 5 m" and the brief a face at about 9025.5: the outline or the walk differs from the picture (not changed; said
  in the row).
- Bake audits: rows off their lawn rule's point 0; a row's thing inside an outline 0. checks.mjs: the test on the
  tiles as built (each row's own as stood, 2.5 m) — 0 of 216.

### D — the page no longer carries the rows file
frontage.py write_walks: data/frontage_walks.json (the `walks` rows without `src`/notes, 3.9 KB), written by the bake,
committed; amie.js imports it. Two checks: the projection equals the rows file key for key (25 of 25); the built page
does not hold the rows file's note and no module under engine/ or places/south-bay/*.js imports frontage_seen.json.
Page: dist/places/south-bay.html 1 416 402 → 1 278 074 bytes (−138 KB).

### A — Spencer at Amie's end
- `closes` Spencer n, block wall 2.0 m pinkish tan, capped (B3, B4); ends GUESSED as the basin outline's south edge
  x 4091.6…4254.8 (the seen stretch reaches x ≈ 4269: the 14 m east of the outline not walled). The bake already lays
  Spencer's north walk at the kerb (1.8 m, no strip, back z 8605.8…8605.6): no walks row. The wall stands 0.15 m
  behind it; the outline's edge is behind the wall: no blue between walk and wall (pictures r6-A).
- The eleven round trees at z ≈ 8604 every 17 m were world.py lay_streets' own rule (a seeded street species, one
  every 12–18 m, 1.6 m behind the walk; no tree node or tree row of the map there). `street_trees` rows may say `none`
  for a box (STREET_TREES_NONE): one for x 4165…4269 — six left out. West of x 4165 five of the rule's stay (not seen),
  standing in the basin behind the wall.

### B — Emerald Woods
anza.json alley.wall ends at (3128, 9005.35) on its own line (wallSrc: the three looks; where it gives way to the
fence: GUESS). `closes` Emerald n black steel pickets 1.5 m as a `line` from the wall's end ON the wall's line — the
walk's back at x 3128 is 2.2 m nearer the street (z 9007.56), so a fence along the walk's back could not meet the
wall — to x 3170.5, where the map's drive (its way x 3170.6…3176.7; B3 x ≈ 3173…3180) begins. `piers` — a new option of
any closing row (h, w, colour, every, light), built once (frontage.py piers → `sk` kind 9; tilework.js square pier, cap,
ball light): the north 1.5 m tan brick with lights, the south row (x 3124…3209) 1.2 m without; spacing 3 m, size
0.45 m and the south's colour GUESSED. A pier within a roadway's clearance slides inward along the line (2 did). The
EMERALD WOODS board on the fence's line at x 3160 (z 9006.97). Nothing east of the drive.

### E (both cheap)
1. pollard (tree kind 11, plants.js): short thick trunk, five limbs to knobs, tufts; the three B4 rows at x 3443,
   3450, 3457 (places along a guess). r6a's pictures: trunk too massive — slimmed (cec299f0).
2. make `craftsman porch` (bit 131072): porch floor, stacked-stone bases (accent2, grey guessed), tapered posts in the
   brown trim, a beam, a shed roof in the roof's colour — EN-43 and EN-37 (which footprint is the second: guess).

### Bakes, delivered
- r6a (scratch, A–E): audit flagged 3 piers and the north fence on the drive's roadway (standing things 7 → 11) —
  fixed as above. r6b delivered (58fc0897): five tiles differ from r5c (6_18, 7_17, 7_18, 8_17, 8_18), routes byte for
  byte the same. Audit vs r5c: closes rows 43 → 44, m laid 1201.6 → 1364.6, at given points 9 → 10, pieces of 4 m
  309 → 350, piers 42 (2 slid); rows in the lawn 22, off it 0, inside an outline 0; rule trees left out by a none row 6;
  standing things on a roadway/deck/walk 7 (as run 5).
- Runs on its build: routes part 81/81; whole file 277/277 (273 + 4 new); drive amie-hueoi + anza-amie 60/60;
  wrong faces 0 of 5 220 462 (all 199 tiles this time; run 5's 3 693 377 was a smaller set of tiles).
- Frame (budget 1 100k / 240, 800k / 180): amie-hueoi 231 calls / 1 028k (run 5 1 024k); anza-amie 173 / 775k (771k).
- Pictures of r6b (pics/r6b; sheets pics/r6-A-spencer, r6-B-emerald-woods, r6-C-lawn, r6-E-pollard-porch, and the
  run-5 four as r6-1-along-emerald, r6-2-amie-and-sides, r6-3-part-A, r6-4-tops) LOOKED at.
- Not changed, as told: the home's pine (4226.6, 8929.5) with the pine at z 8915.6 are B2's two tall pines by the
  carports' wall, the strip broadleaf at z 8927 a third — their z uncertain by a few metres. The rust-red trees in
  the car park stay.
- Also delivered: notes/w9-seen.md (SEEN-9 copied, asked 17:35, missed in run 5).

## 10. Run 7 (sides-run7.md; the conductor's 22 looks of 18/12, SEEN-9 part C, copied to notes/w9-seen.md with his C1 correction)

Run 6's rows for Emerald Woods and Spencer were inferences; where part C replaces a guessed row the guessed row goes.

### What was done, by item
- A (C1, Emerald north, alley → Ladeene): anza.json alley.wall ends at x 3132 (seen, z 9005.54 on its line). The
  fence row: pickets 1.25 m on a `line` from the wall's end to x 3170.5 (the map's drive begins 3170.6; C1 has it
  3171.6…3177.0), tan block piers 1.6 m with lanterns (drawn as the ball light) at their SEEN places — `piers.at`, new:
  3132, 3137.5, 3144.4, 3151.1, 3158.1, 3165.5 and 3171 (stood at 3170.5, slid clear by the bake); a lone pier at
  3177.5 east of the drive (a `things` row, kind pier). The EMERALD WOODS board free in the bed at (3166.5, 9006.5),
  1.2 m, brown-tan, facing the street. Red kerb north: x 3116…3125, 3163…3170, 3180…3203 (B4's 3150…3165 dropped).
  Trees: the conifer at 3150 now ≈ 10 m at x 3147 (± 3, lawn rule); the 18 m one at (3164, 9003); a clipped round
  tree (3142.5, 9002.5) 5 m; slim strip trees at 3125 and 3137.5 (height guess). The two big strip trees stay at
  B3's 3151 and 3163 (C1's 3152/3162 within a metre of the measurement from above). Poles E3145 (light arm) and E3179,
  wired E3114 → E3145 → E3179 → E3199 (guess). East of the drive: hedge 2.2 m x 3178…3187.5 (red-tipped: its red
  along the top), white fence 1.5 m x 3187.5…3190 (its block base not drawn).
- A8 (the NOVA sign): STOPPED and asked (NEED-CONDUCTOR 18/12) — it fell on the hand-built park corner. His answer
  (02:24): the same planter and pillar seen at a glance; the 28/11 measurement stands; nothing added. The name on it
  reads NOVA (read, not built).
- B (C2, Emerald south opposite): the picket row's brick piers 1.4 m at 3141.0, 3147.3, 3153.4, 3159.3, and every
  6.2 m beyond them (17 piers over the run-7 rows, guessed); a low brick monument wall x 3130…3134.6, 1.0 m
  (`things` kind monument, new: a solid block, a cap, plain letters — none here: the plaques were not read).
- C (C3, Spencer north, Roslin → Madison): walks row x 4061…4281, the walk at the kerb 3.5 m (with cuts; r7a showed a
  row takes a way by its middle — the box must hold the street's line: fixed). Closings west to east: white board
  fence 1.8 m; the pinkish-tan slump wall 1.9 m with brick pilasters (piers at seen places 4089.5, 4117, 4126.7, 4136,
  4146, 4198.4, the rest at 9.7 m guessed); its cream end x 4228…4239.1 (pilaster 4233.9); the green-screened gate
  2.0 m (drawn as a solid dark green panel); the corner house's hedge 2.3 m. No trees x 4061…4281 (two `none` boxes
  either side of the well at x 4098); the one young tree in that well, 3 m, seen from above only (street 2/2025: bare
  earth). Poles S4121 (light), S4206, S4225, S4257 at the kerb side of the walk (crossarms, wires: guess). The two
  kerb inlets opposite Amie (`things` kind kerb inlet, new: a dark slot in the kerb face, a slab and cover behind).
- D (C4, The Emerald): the south row x 4111…4168 takes C4's measured strip 1.4 / walk 1.4 whole (its 2 m strip was
  B2's one look at x 4135, which C4 measures from above): r7b's split left two pieces of 8 and 16 m of strip between
  drives that the strip check (≥ 20 m a row) refused — the whole row instead, beyond the lot an extension (said so).
  The board at the wall's foot: the lawn rule's new `foot` (0.5 m before the face), x 4140.4, 1.3 × 0.9 m, top 1.6 m.
  The slat screen (IF CHEAP): not built — a building's part on one bay, not a closing; it would want a make placed
  along a face.
- E (C5, IF CHEAP, done): a pole row may `lean` and carry `guys` and a conduit `guard`; AW8997 leans 7° north, two
  guys 5 m south with yellow guards, a white guard (it carries no wires: nothing else moves; the guys' height 6 m and
  spread guessed). "San Bonito's wall script" leaves the not-built list: none was seen.
- F (C6, the car park): the three trees into the kerb-side islands as strip trees (3737.5, 3744.3, 3754.5), round,
  7.5 m, green (rust-orange in October: in the row's note); three more in the planter row inside. The islands: the
  strip's `grasses` over x 3732.1…3744.8, 3754.0…3766.3, 3776.2…3788.5 — square ends, the row's 1.5 m width (not 2.2).

### Bakes
r7a (scratch): Spencer's walk and tree-well rows not taken (their boxes missed the street's line) → fixed. r7b: the
strip check's one failure (D above). r7c delivered.

### Delivered (r7c, 6ebda8ba) and its runs
- Against r6b: tiles 6_18, 7_17, 7_18, 8_17, 8_18; routes anza-amie and amie-anza-sau-nha differ only within 1.4 mm
  (Spencer cut where its walk row begins; feel 0.983 → 0.982 wheel on the straight, 343.569 → 343.573 wheel rate); held
  the same. Audit: closes rows 44 → 50 and m laid 1364.6 → 1432.6 (Spencer's five, the hedge and white fence east of
  the drive; run 6's Spencer wall gone); piers 42 → 35 (seen places now, 17 of them filled by `every`, guessed; 1 slid
  clear of the drive); poles a row places 34 → 40 (E3145, E3179, the four on Spencer; 14 moved clear of a roadway or
  walk, was 11), street lights on poles 8 → 10, wire spans a row hangs 19 → 24; one pole leaned and guyed; small things
  + kerb inlet 2, monument 1, pier 1; red kerbs 448 → 471 m; street trees a row plants 57 → 63 (the 2 slim Emerald ones,
  the 3 in the car park's islands, the well on Spencer), trees a row places 95 → 96 (−3 car park, +3 planter, +1
  clipped round tree); the rule's trees left out by a `none` row 6 → none counted (Spencer's way now takes the well's
  row, so the rule does not run there); standing trees moved off a roadway's edge 83 → 88 (the strip trees at the kerb);
  grasses strips 60 → 96 m (the islands); cars at the kerb 26 489 → 26 479, ways cut 18 → 20.
- Runs on its build: routes part 81/81; whole file 277/277 (SEEN rows: trees and palms 159/159, poles 40/40, small
  things 34/34; none inside a building 0 of 233; Spencer's no-tree boxes 0; projection 26/26); drive amie-hueoi +
  anza-amie 60/60; wrong faces by the STANDING tool (esa/w7/conductor/wrongfaces.mjs) 0 of 3 697 957 (run 6 0 of
  3 697 261; my own tool's 5 220 462 of run 6 counted every group). Cebu (main's merge): places/cebu 13/13,
  places/avida-cebu-t2 19/19, unchanged.
- Frame (budget 1 100k / 240, 800k / 180): amie-hueoi 231 calls / 1 029k; anza-amie 173 / 775k.
- Page dist/places/south-bay.html 1 280 367 bytes.
- Pictures (pics/r7c; from his 18/12 stations, fov 90, eye 2.5 m, and five at the driver's eye): sheets r7-1-emerald-woods,
  r7-2-spencer, r7-3-emerald-pole-carpark; regression r7-r1…r7-r4. LOOKED at.
- Guessed still: piers' size; the 17 filled piers (Spencer at 9.7, Emerald south at 6.2); the pole wires on Spencer and
  E3145/E3179, their crossarms; guys' height/spread; heights of the slim strip trees and clipped tree; the conifer's x
  (± 3); the monument wall's height; the young tree's height; the walk widths beyond The Emerald's lot (extended).
- Still differs / not built: the slat screen at The Emerald's west bay; the white fence's block base; the hedge's
  bougainvillea (drawn red-tipped); the gate's chain link and barbed wire (a dark green panel); the islands' rounded
  ends and 2.2 m depth (the row's square 1.5 m strip); the lanterns as ball lights; the map's drive at Emerald Woods
  0.5…1 m west of C1's; Spencer's kerb in the bake about 1 m north of C3's; the solar panels, the half-round islands
  elsewhere, ES-34's glass wall, ES-01's balcony fronts. Not built because not there: San Bonito's wall script.

## 11. Run 8 (sides-run8.md, the conductor 18/12 19:10; branch ai/w10-sides from main 5248f074)

What was SEEN and not built, built now — no new looks (facts from notes/w9-seen.md B/C and the brief).

### Mechanisms (each once, for any row)
- Roof `mansard` + make `tile skirt`: a tile slope `eave` m deep round the whole outline (inset mitred, rising by the
  pitch), the flat middle in `accent2`.
- Building rows' `chimneys` [{at, w, d, rise, colour}] and `screen` {from, to (on the face, the street on the left),
  h, colour, gate}: frontage.py building_parts → small things kind 12, 13 (not audited as standing: a building's own).
- Makes `siding` (a darker line every 0.3 m round the walls), `glass wall` (the face's middle third, mullions every
  1.5 m, a transom per floor), `three-colour panels` (balcony fronts bay by bay, pale green / yellow / blue — shades
  guessed); row key `solar` (on each roof face sloping to the south a dark array inset to 62 %, 6 cm proud).
- Row key `faces` (the street the front was seen on — a corner lot's): front() picks the edge against that street.
- Drives rows' `surface: brick pavers`: the map's way drawn as tiles `r` kind 3 (a tan-pink tint over the way's
  texture).
- The piers' light a LANTERN (stem, glazed box lamp with corner posts, cap, finial) instead of the ball.
- Closing kind `screened chain link` (posts at each piece ≤ 4 m, a top rail, the fabric a little below it); a
  closing's `base_colour` draws its `base` as a low wall under the raised fence (the tiles carry it in the thousands
  of the height).

### Rows
- A: EN-07 (442655695): tile skirt 2.5 m (the seen slopes 2–3 m), red-brown tile, white flat middle, tan-beige
  stucco, no balconies; chimneys at x 3135.6 and 3147.3 on the south edge (0.9 × 0.6, 1.5 m over the walls' top).
  Not drawn: the wider hipped wing at the west end (the skirt is even all round), the two dormers. Only EN-07: the
  complex's other outlines north of it were not described.
- B: the drive (way 1163407573) in brick pavers; the pool court's east wall x 3131.8, z 9003…8987, block 1.8 m (its
  material a GUESS: a line seen from above).
- C: no. 4435 (442655656, a new row): grey siding, white trim, tan-brown gabled shingle roof, its gable to Emerald
  (`ridge across` with `faces` Emerald), a tall grey chimney at x 3189 (rise 3.5 m guess), no garage door; the small
  tree in its yard (3 m guess). Not drawn: the round gable window, the arbor, the clipped shrubs.
- D: The Emerald: `door: false`; the slat screen x 4126.4…4131.6 to 7.5 m, dark brown, a black gate 1.6 m (width
  guess) under it. The numerals 3624: no row puts plain text on a wall — not drawn.
- E: lanterns (all piers with lights); Spencer's screened fence and gate as three `screened chain link` rows (the
  gate x 4243…4250; posts at the pieces: spacing ≤ 4 m, guessed ≈ 3); the white fence east of the drive 1.1 m on a
  0.4 m tan block base.
- F (done): ES-34 (442832865) `glass wall`, middle third GUESSED, dark mullions; ES-01 (442852535) `three-colour
  panels` and `faces` Emerald (its fronts were seen from Emerald; the bake had taken the short west face).
- G (done): `solar` on 442832568 (Emerald x 3515…3532), 442317350 (no. 20520), 442317061 (south of 20538), 442317089
  (no. 20502), 442317192 (Amie west corner at Spencer) — on the south-facing slopes (seen so for two; elsewhere
  guessed).

### Bakes, delivered
- r8a (scratch): pictures showed ES-01's fronts on its short west face (its front edge) → `faces` Emerald; the F
  viewpoints moved to the buildings' real places (ES-34 is x 3540…3559, not 3578). r8b delivered (eac9259c).
- Against r7c: tiles 6_17, 6_18, 7_17, 7_18, 8_17, 8_18 (Emerald Woods, no. 4435 and the pool-court wall; The
  Emerald; Spencer's gate; the solar roofs on Amie and at Emerald x 3526; ES-34; ES-01); no route, feel or held route
  changed. Audit: building parts — chimneys 3, screens 1; closes rows 50 → 52, at given points 10 → 11, pieces of 4 m
  367 → 368, m laid 1432.6 → 1432.1 (the gate in three rows); a roof drawn flat 7542 → 7541 (EN-07); heights a row and
  the map disagree on 67 → 68 (no. 4435's new row: two storeys); drives paved as a row says 1; trees a row places
  96 → 97 (no. 4435's tree).
- Runs on its build: routes part 81/81; whole file 277/277; drive amie-hueoi + anza-amie 60/60; wrong faces (standing
  tool) 0 of 3 699 015 (run 7: 3 697 957).
- Frame (budget 1 100k / 240, 800k / 180): amie-hueoi 231 calls / 1 030k; anza-amie 173 / 776k.
- Page dist/places/south-bay.html 1 285 725 bytes (run 7 1 280 367).
- Pictures (pics/r8b; his stations fov 90 eye 2.5 m, two tops, F and G views): sheets r8-1-emerald-woods,
  r8-2-emerald-spencer-F-G; regression r8-r1…r8-r4. LOOKED at: the tile skirt and chimneys read; the screen and no
  door at The Emerald; Spencer's screened fence with posts; ES-34's glass bay; ES-01's coloured fronts; the solar
  arrays on the south slopes. The paved drive lies in the big trees' shadow in every view (its tint does not show).
  No. 4435's gable to the street reads weakly at its low pitch (0.36, the map's).
- Guessed: the skirt's depth (2.5 all round), shades of tile, stucco, siding, panels; chimney rises (EN-07 1.5 seen,
  4435's 3.5 guess); the pool-court wall's material; the gate's width under the screen; the screened fence's post
  spacing (≤ 4 m); ES-34's glass in the middle third; the solar on the south slopes of three houses; the small tree's
  height.
- Still differs / not built: EN-07's wider hipped west wing and its two dormers; no. 4435's round gable window, the
  arbor, the shrubs; the numerals 3624; the pavers' tint hidden in shade; the planted islands' rounded ends.

### Run 8b (the conductor 18/12 21:38, after his daylight look at r8b)
- The paved court: a drives row's `box` now paves every service way lying in it (Emerald Woods: the stem and the
  court's two ways, x 3160…3180, z 8975…9010) and its `court` lays an area of the surface (tiles `a` kind 5:
  x 3163.5…3178, z 8978.5…9004.5, as seen from above). Pavers drawn in their own tan-pink (#c9a48c, flat), no longer
  as tinted asphalt.
- No. 4435's roof: a building row's `pitch` (degrees) — 35° as seen; the gable now stands tall to Emerald. The round
  gable window: not drawn (not cheap: the gable's height is the builder's, not the bake's).
- Emerald Woods' wider hipped west wing and its dormers: not done (not cheap — the skirt is one depth all round; a
  per-edge depth or a given flat outline would be a new rule).
- Delivered bake r8c (0a4dad6b): against r8b one tile (6_17); no route, feel or held route; drives paved as a row
  says 1 → 3, courts paved 1.
- Runs on its build: routes part 81/81; whole file 276/277 — the one failure "door · esa-el-segundo-2015: built in the
  dark — black 12 506 ms" ran beside the drive run (two heavy jobs); read again alone (PART=foot): 158/158, that check
  black 6 117 ms, PASS (as in run 4); drive 60/60; wrong faces (standing tool) 0 of 3 699 017.
- Frame: amie-hueoi 231 calls / 1 030k; anza-amie 173 / 776k. Page 1 285 824 bytes.
- Pictures at `sang` (pics/r8c; his three stations, fov 90, eye 2.5 m, and a top over (3174, 8995)): sheet
  r8b-sang.png — the court reads tan-pink from the street and from above; no. 4435's gable stands tall. Regression
  sheets r8b-r1…r8b-r4 (chieu).

## 12. Run 9 (run9.md; branch ai/w11-sides from main f5ba26b4)

### Part 1: the audit of SEEN-9 B1–B4 and C (/home/claude/esa/w11/AUDIT.md), then R → O → walk/above → M
- Every sentence sorted built / built differently / not built, with its cost (R a row, O an option of a rule that
  exists, M a new rule) and where it shows (car, walk, above). Built in that order; what was left is listed at the
  end of AUDIT.md ("Run 9 part 1 — what was built").
- New kinds (each one rule, for any row): things `wall text`, `disc`, `cover`, `bollard`, `name post`,
  `warning sign`, `arbor`, `dormer` (tiles `sk` 14–21); building rows `chimneys`, `wall_text`, `discs`, `dormers`,
  `skirt` per side {w, e, n, s}, `pieces`, `door: false`, `balconies: false`; strips `slabs` and `<kind>/round`
  (rounded ends, kind + 32); trees `shrub`; closes `screened chain link`; drives `surface` brick pavers / red
  pavers / concrete, `court` rows, court-only rows; lot grounds gravel, salmon paving, white rock (areas 7–9).
- Removed in Part 1: the ES-20 tree (no lawn where it was put).

### Part 2: SEEN-9 Part D (D1 as rows, D2 not now)
- D1's lines as rows; a moved row keeps its id, its old place in its src (scratch rowsD.log lists each move).
  Removed: fan palms (4204.2, 8921.9) and (4205.0, 8922.2) (D0: two of B2's four, counted from the north);
  the pine (4227.3, 8915.6) (the same three pines counted twice); the queen palm at x 4065 (D1: no palm there).
- AW8870 and its cabinet SOUTH of the drive AW-22: stand (no check objects).
- The gable-end blocks south of Emerald as `pieces` with no balcony and no door on Emerald's face: 442765211
  (x 3924.5…3935.5), 442765210 (3999…4012), 442765221 (4021…4034), 442765235 (4096…4112).
- EN-51's rear part as a piece (z 8972.5…8994.9, brick red); its stair NOT drawn (the make draws stairs only on the
  front). EN-61: tile skirt and chimneys; the balcony band as the existing option; arches only at 2–3 places not
  possible (the make sets them every 3.6 m). ES-82: the map's height 9.7 m (building:levels 2): left at 3 storeys.
- Concrete drives (`surface: concrete`): 905347938, 13270205, 365608918, 721200571, 945072394, EN-72's and the
  drive at z 8923…8930.4 as courts.
- Not rows: the STOP sign post at the NW corner (4209.5, 9003.4) — the map's own stop post stands there, a row
  has no kind for it; the palms of one look at z 8953/8954 (the from-above row at 8950 stays); the hand-built home's
  pine at (4226.6, 8929.5) kept.

### Faults found and fixed after the bakes
- r9a stopped on KeyError 41: the strips' audit named a rounded-end strip (grasses 9 + 32) — named by `kind & 31`.
- The look at r9a: a chimney twice at two heights (ES-69's 2-storey piece gave its own copy, 7.0 m by 4.1 m) and wall
  texts doubled — a part of a row cut into pieces now goes on one body only, the nearest to its point; EN-72's west
  wall stood on the map's drive (x 4161 → 4159.6).
- The standing wrong-faces tool on r9b: 1 face (EN-61's tile skirt at a 1.4 m notch, the inset turned over) — an
  edge shorter than the skirt is deep now closes to a triangle: 0.
- The whole-file check of r9b (275/277): "the SEEN rows stand where they say" and "where a row says no street tree
  was seen, none stands". Each row and why (src of each row says it too):
  - N3345 z 9009.3 was the kerb's line further east (at x 3345 the kerb is at 9008.8): strip middle 9008.0.
  - S3311 at x 3311: no strip there, the point in the roadway: the strip's west end (3312.6, 9025.6).
  - S3964 stood on the concrete drive ES-60 (x 3964.2…3970.2): x 3963.6 ("about x 3964").
  - S4067 stood in the lane (x 4064.5…4070.5); the EN-50 car-park lamp in its aisle; the parking sign at x 3967 on
    the drive's apron: each beside it (their places GUESSED as before).
  - The pines of Amie's west side at z 9033, 9048 and the hydrant: no strip was laid south of Emerald, the map's
    walk ran to the kerb — a walks row (strip 2.0, walk 1.6 GUESSED as north of Emerald; B2 and D1 saw the strip),
    with its own cut at z 9060.
  - D1's pine (4227.6, 8918.5) lay on the map's way 894502997 drawn 6 m wide: a drives row `way_w` 3.5 (B1 from
    above: z 8919…8922.5) — new key, one rule: a drives row's `way_w` lays that service way as wide as seen.
  - Spencer n: the none box ran to x 4281, past what C3 saw (no trees 4089.5…4252); east of the hedge's start
    C3 saw the corner house's cypresses and a red-flowering shrub — box ends at 4252.4; the shrub put behind the
    hedge (z 8602.75).
  - The hydrant (4210.9, 9031.7) of D1 lay 0.4 m inside Amie's roadway (its quad's kerb face at x 4210.5; r9d
    stood it 1.6 m off). The conductor (19/12 05:22): D1's across-street place is good to ± 0.6 m and says "in
    the strip" — set on the strip's line x 4209.7, same z. With the strip laid (r9d) two of the three SW-corner fan
    palms stood on the walk behind it leaving 1.0 / 0.7 m: on the strip's line too (x 4209.7, z 9028.6, 9030.2).
- Bakes: r9a (KeyError fixed, restarted), r9b (look fixes), r9c (row fixes), r9d (Amie strip's cut), r9e
  delivered (the hydrant and palms).
- Runs on r9e (b7190aa1): whole file 277/277; drive amie-hueoi + anza-amie 60/60; standing wrong-faces tool 0 of
  3 706 523. The routes part (81) was cut off at 49 PASS by the machine's restart at 06:50: the conductor runs it,
  and the Cebu checks (13, 19), himself. (On r9b: routes part 81/81; Cebu 13/13 and 19/19.)
- Frame on r9e (budget 1 150k / 245, 830k / 185): amie-hueoi 231 calls / 1 039k; anza-amie 175 / 791k.
  Page dist/places/south-bay.html 1 295 401 bytes.
- Pictures: the 36 stations and 5 tops at `sang` were taken on r9a (pics/r9); not taken again after r9e (the
  conductor looked at r9e's 36 stations himself against D1).
- Still differs / told: (a) EN-72's drive (the map's way 765031064, tagged concrete in the map) and the drive at
  z 8923…8930.4 (the map's way 765031065) are drawn dark: the court rows pave an area, the way is drawn over it in
  asphalt — a drives row {way, surface: concrete} each (R: the rule exists, r kind 5); (b) EN-51's rear piece keeps
  the building's kind (shop, from the map's retail) and so its storefront glass — the piece needs its own kind (R if
  a piece's `kind` takes, as rows' do); (c) ES-82: the map gives 9.7 m (building:levels 2); the row's 3 storeys
  (two over garages, B2) left as the rule says (≥ 9 m).
- Guessed in run 9 (marked in each src): the strip and walk of Amie's west side south of Emerald (2.0, 1.6), the
  across-street places of D1's things on the strip's line, the shades of the new colours, chimney rises, sizes of
  the new small things where not said.

## 13. Run 10 (run10-walk.md, 19/12 12:50; branch ai/w12-walk from main 88933007) — he could not walk out of the home
### Part 1 — out of the Amie home
- Found (the conductor's probes): the front entry's last piece stopped 0.15 m short of Amie's walk (the round-9 re-lay
  `tb` moved the walk piece, not the entry's); the north drive's piece began 3.3 m short of the walk — always had: the
  drive's gate (map node 8314156110 on the private way 894502997, its lane GUESSED) was a solid fence across it.
- One rule (amie.js, amie.json walk.outs): each way out's piece is carried onto the public walk to the row's walk back
  + 0.5 m (more than 2 × the walker's 0.19 m), a drive's across walk and strip to the kerb; the public walks are laid from
  kerbX and walkBack in 4 m pieces (amie.json walk.public; no hand x). The gate is drawn open, swung in (GUESSED).
- New checks over every site with a walk area: one piece for a walker (joins along ≥ 0.38 m); from arrival to each
  listed street's walk (5 cm grid, floors and solids); out of each listed way out, key held, to the kerb. Found elsewhere:
  anza-2019's passage piece began 0.1 m short of the court strip (z 8830.0 / 8829.9) — fixed in its own commit, told.
### Part 2 — the walk zone
- data/walkzone.py → world/zone.json (since A2: world/zones.json and world/zones/anza.json, a row of data/walkzones.json; run it after a bake: the check compares the tiles' fingerprint). The four streets
  by name from the map, 18 m outward; the block = landuse way 1374528216 "Best Plaza" (holds In-N-Out). 2075 × 1460 m,
  2.66 km². Shut: 1969 tile outlines + the Amie and Anza hand-built outlines, 53 rows' closings that are walls or fences
  (hedges and gates open), water; grown by his radius. Ground: walk/strip/corner 0.12, median 0.15, apron 0.04, else
  -0.02. NOT solid: the map's own walls/fences and the guessed backs-of-homes fences (the brief lists rows' closings).
- engine: nav takes an `inside` test; foot.js puts him in the zone when he stands in it; the sites in it join with
  their own area, floor and solids; a step that leaves him wedged within his radius of a solid is not taken.
- The generic "held inside the area" check of a site counts the zone's free ground as his too for a site in the zone.
### Part 3 — the scooter; Part 4 — the line
- atlas way `scooter` (kmh 40; 2019-03…2022-12 south-bay, GUESSED; none in 2015; not listed as a way of its own in
  "Lúc khác"). One control "Scooter" / "Đi bộ" (not on a site's floor above the street, its steps or inside). Riding:
  throttle/brake on forward/back, steering on a curve ≥ 3.5 m, a press rides there and stops. 180 s along Emerald from
  Amie: 1606 m to the zone's edge.
- The line: "Đi bộ · bấm vào chỗ muốn tới" / "Scooter · bấm vào chỗ muốn tới"; the arrival slip's "chạm xuống đất để đi
  tới" became "bấm vào chỗ muốn tới". The arrival-heading change and the longer banner were dropped (the brief).
