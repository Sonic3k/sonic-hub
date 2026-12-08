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
