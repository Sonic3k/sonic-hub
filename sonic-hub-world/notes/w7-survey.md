# w7-survey — round 7's survey of the two routes (esa-att; att-anza-1a…2c). Changes no rule, data or tile.

The report with every number, picture and cause: /home/claude/esa/w7/survey/REPORT.md (outside the repo, with
spots.json, standing.json, terminals.json, xsec.md, fwyxs.json, lines.json, along.json, places.csv, the pictures).

Tools (tools/, all read-only on the bake's output and the OSM cache):
- w7_osm.py — the cache → a pickle (nodes, node tags, ways, relations; world frame).
- w7_spots.py — the routes matched to map ways; spots: onto/off ramps and freeways, ramps part/join, the freeway
  passing other ramps' gores, signalled turns (26).
- w7_sheet.mjs — esa's sheet.mjs with a sized view (W7_W, W7_SIZE); w7_mosaic.py — contact sheets of any size;
  w7_picklist.py — a picture list for points (nearest route and s).
- w7_standing.py — A: things that stand against every drivable surface, from the tiles as tilework.js draws them.
- w7_terminals.py — B: every freeway terminal of the map, map vs our symmetric decks.
- w7_xsec.py, w7_fwyxs.py, w7_lines.py — C: streets' tags vs measured widths/lines; the freeway's cross-section;
  painted-line faults. w7_standing_corr.py — the corridor (60 m round the routes).
- w7_along.py — E: the map's buildings, land use, things not built, named places in the corridor.

Numbers (main 81d9db8): signal poles in a roadway 157 (corridor 32), street lights 158 (16), Maple's palms in the
lane 13 (islands erased by roadway_first); terminals with an edge step 33 of 54 (10 of 10 on the routes without gore
paint); I-405's directions overlap 2.9–9.3 m; kerb jumps with the lane count 63 on the routes' streets; lines: loose
ends 334, jumps 291, off paving 442, on raised 378, crossings 35 (only crossings and Maple confirmed by eye).
