# w7 · frontage — what stands along the two routes, and the buildings by kind (round 7, stage 2, 8/12/2026)

Brief: /home/claude/esa/w7/frontage-brief.md. His words: "more detail on these two routes: what stands along them and
the buildings done with more care and more like the real ones." Tree /home/claude/wt/frontage, branch ai/w7-frontage.

## Where it lives

- `places/south-bay/data/frontage.py` — the whole of it on the bake's side: `Frontage` (A: one row a building, B: its kind,
  C: boards and pylons, D: power, poles, barriers, bus stops, E: the backs of homes, F: `DETAIL_M`), `Ground` (the streets
  as the tiles draw them: roadway, decks, walks — the test every standing thing passes), `poles_of(W)`.
- `places/south-bay/data/frontage_seen.json` — SEEN.md E/F/D as data: per stretch of street its kinds, colours, roofs,
  what lines its backs (each with its `seen` line; colours' exact shades GUESSED).
- `places/south-bay/data/frontage_table.csv.gz` — written by the bake: one row a building, every value `map` or
  `guess: <rule>`.
- world.py: `add_building` gives each building to `FR.Frontage.add`; after the ways, `settle()` and the tile rows (`b` and,
  one for one beside it, `bx`); `ground_with_cuts` keeps `bx` beside `b`; `main` calls `finish()` once the routes are
  offered and writes `index.json` `frontage` (audits after, and `before`: the same audits by the rule before round 7).
- engine/world/tilework.js — one builder a kind (ROWOF: which façade pair a kind wears; `roofOn`, `roofRect`; the
  detail parts; `letters`: a 5 × 7 font of plain capitals), then `pw`/`pl`/`bl`/`bs`/`py`. tiles.js: the façade sheet's
  rows 16–21 (ribbed shed, big store, plain).
- THE one place utility poles are read from (for worker `poles`, who hangs street lights on them): `frontage.poles_of(W)`
  → `[(node, x, z, 'tower' | 'pole', voltage, [(way, index)])]`; the tiles' `pw` hold them as placed (kind 2/3 wooden).

## Log

### 8/12 19:44–20:30 · A, B, C, D, E in code; tried on the cached map with the bake's own pass (scratch preview.py)

Counts on the corridor of the two routes (60 m; 1290 buildings) and over the map (51 550 built), before (the rule of
ai/w7: world.py bkind by size, roof hipped only over a house's four walls) → after:
- kind from size alone: corridor 113 / map 3752 → 0 / 0 (the survey's narrower count, `building=yes` under 330 m² made a
  house: 63 in the corridor). The four sheds in the ramps' wedge (SEEN F) are now utility sheds, flat pale roofs:
  rule "on the freeway's land (its nearest road a freeway or a ramp, within 45 m)", guessed.
- roof flat where the map says otherwise: 191 / 2621 → 0 / 0 (3 shapes the builders have no figure for — `round` —
  drawn hipped, counted).
- roofs flat: 957 / 38 632 → 338 / 7580 (flat by the map or by kind: offices, sheds, shops without a seen mansard).
- plain (the map does not settle the kind): 17 in the corridor / 1319 on the map — counted, not disguised.
- named places without their board where the building is built: 0 (corridor); boards placed at the named point's
  place along the front.
- Kinds in the corridor after: house 757, apartments 108, garage 92, shop 103, industrial shed 68, office 65, terraced
  31, utility shed 20, plain 17, roof only 11, strip mall 8, glass tower 3, hotel 3, petrol kiosk 2, big store 2.
- D, map (corridor): towers 190 (13), steel poles of ≥ 100 kV lines 135 (5), wooden poles of 66 kV lines 588 (42),
  wooden poles with no line 27 (4), wire spans 936 (62); 247 (9) poles the map puts in a roadway / on a walk's clear
  width moved to the nearest free point within 4 m, 8 left out (no room); bus stops 180 (23), 50 with shelters, 49 left
  out (no walk within 18 m, or no room for the post); mapped walls / fences / hedges 6973 pieces of 4 m, 205 (35) over
  a roadway, deck or walk left out; pylon signs 7 (5) listing 22 names.
- Tiles (tilework.js run in node on every tile, scratch measure.mjs): triangles 4.19 M → 5.06 M over 199 tiles; the 49
  tiles of the corridor 1.145 M → 1.480 M (heaviest 42.3k → 58.9k, 6_11); bytes 12.9 MB → 15.1 MB; slowest build
  83 → 61 ms. The worst 5 × 5 window 763k → 939k triangles. Fences' pickets cost most (12k in 6_11): drawn only near a
  route (bl kind + 16), elsewhere posts and rails.

### 8/12 20:26–21:20 · bake 1 (3e76c0d), the telephone's checks

- index.json `frontage` = the preview's numbers (above), plus lot stalls painted 100 184 (map), palms from the map's
  genus 29, trees of tree rows 27; routes: 44 offered, 8 held (the same 8 as before: gardena-2112's).
- Tiles: 12.9 MB → 18.0 MB (stall lines as single painted lines: 3 MB of it — bake 2 writes a run of stalls as one
  record, `sl`); triangles 4.19 M → 5.29 M (corridor 1.14 M → 1.57 M).
- Browser, `ROUTES=none PART=foot`: 157/157 PASS (on foot frames 364k–828k triangles, doors built in the dark 3139 /
  423 / 1166 ms). `PART=routes ROUTES=att-anza-1a`: 48/48 PASS — a frame 165 calls / 691k triangles at most (before,
  parapet's bake: 164 / 607k), the ground 150 squares, 29.7 ms each (18.3), 137 ms at most (125), 73.8 MB (55.5) of the
  ceiling's 160.
  On foot before (parapet's whole run, 49c5d71) → bake 1, triangles: esa 719k → 754k, garage 470k → 523k, anza 557k →
  628k, amie 717k → 828k, hueoi 620k → 696k, walk-nash 411k → 455k, walk-spencer 590k → 664k, walk-emerald 643k →
  730k, gardena 330k → 364k (ceiling 1.2 M); calls unchanged within 2.

### 8/12 21:00–22:10 · bakes 2 and 3

- A lot's stalls: one record a straight run (`sl`: first line, step, line, count) in place of one painted line each:
  tiles 18.0 MB → 15.0 MB (before round 7: 12.9 MB). 100 184 stalls.
- Kind: a `building=commercial` with a shop the map puts in it, or on a stretch SEEN as shops, of one or two storeys,
  is a shop (corridor: shop 103 → 138, office 65 → 29) — Hawthorne Blvd in Lawndale.
- The stretches seen by every name of their street (S Inglewood Ave is "South Inglewood Avenue" south of about 182nd):
  Inglewood Ave near 182nd now has the ivy wall on the west and the black steel picket fence on the east (the east one
  `continuous`, as seen, along the power corridor where no plot stands). Backs of homes: 1536 pieces in the corridor.
- Placement 8 cm clear of the test (the tiles keep decimetres): standing things of frontage on a roadway, deck or
  walk 1 / 19 → 1 / 2 (corridor / map); the 2 are pieces of wall a hair over the 0.3 m line test: laid with 0.2 m
  (bake 4).
- Pictures (pics/before = ai/w7 code and tiles, pics/after1..3, pics/sheets): see the report.

A command outside the work's rules was run once by me at 21:41: `git -C <tree> reset -q` (meant to look at the
status after an add; it only unstaged what I had added — no file changed, nothing lost; the commit was made after).

### 8/12 22:40 · bake 4 (1b30fbf) — where it stands

- Audits (index.json `frontage`, corridor of the two routes / map): kind from size alone 113 / 3752 → 0 / 0; roof
  flat where the map says otherwise 214 / 2813 → 0 / 0; roofs flat 1077 / 40 062 → 325 / 7559; named place without
  its board 0 / 0; a standing thing of frontage on a roadway, deck or walk 1 / 1 (one piece of block wall, (3080.6,
  4580.8), Inglewood Ave in Lawndale — not found why the 0.2 m laying test let it by; left).
- Kinds, corridor, before (house 875, apartments 80, office 81, industrial 127, retail 109, parking 1, hotel 3, glass 3,
  open roof 11) → after (house 757, garage 92, terraced 31, apartments 108, shop 138, strip mall 9, petrol kiosk 2, big
  store 2, office 29, industrial shed 68, utility shed 20, hotel 3, glass 3, roof only 11, plain 17).
- D, corridor (map): towers 12 (188), steel poles 5 (135), wooden poles of 66 kV lines 42 (588), wooden poles with no
  line 4 (27), wire spans 61 (933), bus stops 22 (172; 49 shelters), pylon signs 5 (8; 23 names), mapped barrier pieces
  433 (6973; 35 / 209 over paving left out), backs of homes 1536 pieces (1636), lot stalls 100 184 (map).
- Load: tiles 12.9 → 15.4 MB; triangles 4.19 M → 5.31 M; corridor's 49 tiles 1.14 M → 1.58 M triangles, 3.5 → 4.1 MB;
  heaviest tile 42k → 65k triangles (6_11), slowest build in node 83 → 101 ms.

What is left: palms in rows before big stores and strip malls (flag 32 is set, nothing planted); a fuel station's
board on its canopy; leisure=pitch; the one wall piece above; car parks' islands beyond what the map draws as green;
the façade colours are words turned into colours (GUESSED shades).

### 8/12 22:59–23:21 · the whole file on bake 4 (ROUTES=att-hueoi): 263/265, 2 FAIL

- `no face of the streets is inside out — 3500621 faces, 228672 wrong`: mine. The two-sided faces (lattice towers'
  legs and braces, fences' pickets and rails, gables' ends) were written with a normal against their winding. Rule
  now: a face seen from either side takes each side's normal from its own winding (tilework.js `tri2`). Counted in
  node as the check counts, all 199 tiles: 0 wrong (72314c7).
- `door · esa-el-segundo-2015: built in the dark — 3594 ms built; black 9271 ms` (limit 9000): the wall clock beside
  other jobs (bake 1's PART=foot alone: 5898 ms). Read again in the next whole run / alone.
- att-hueoi: 165 calls / 645k triangles at most (before 164 / 571k); 92 squares, 24.8 ms each (18), 120 ms at most
  (155); 63.4 MB (49.2).

### 8/12 23:47 · the whole file again (bake 4 + 72314c7): all 265 checks passed

Faces inside out 0 of 3 500 621. Doors built in the dark: esa 1761 ms (black 5653 ms; 9271 ms in the run before, with
other workers' jobs running alongside), anza 1956 / 2981 ms, phở 1312 / 6506 ms.
