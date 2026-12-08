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
