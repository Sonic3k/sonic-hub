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
