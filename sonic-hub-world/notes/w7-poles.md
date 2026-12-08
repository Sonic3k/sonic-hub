# w7-poles — "lamp posts stuck into the road" (round 7, worker `poles`, 8/12 19:44 VN)

Branch `ai/w7-poles` from `ai/w7` (9148800). Brief /home/claude/esa/w7/poles-brief.md. Scratch /home/claude/esa/w7/poles
(dump.py: build() only, the placing's inputs pickled; try.py: the placing again on a dump + the audit; look2.py: one
place's poles; standing-before.log: the survey's tool on the bake as it was).

## 1. The audit (standing.py `audit`, index.json `standing`)

The survey's test (tools/w7_standing.py), moved into the bake: every standing thing of the tiles — trees, palms, street
lights, STOP posts, signal poles, piers' columns, parked cars — against every surface a car is driven on at its height
(street strips, the paving where streets meet, service ways and lots' aisles, decks): IN a roadway, EDGE (its face within
0.45 m of a roadway), WALK (on a walk leaving less than 1.2 m). `kinds[kind] = {n, IN, EDGE, WALK}`, each `[whole map,
corridor]` (the corridor: 60 m of the seven routes esa-att, att-anza-1a…2c); `at`: every place found (parked cars apart);
`placing`: what the placing built and could not build, by why.

BEFORE (the bake of ai/w7 9148800, the survey's tool — the same numbers as the survey's):

| kind | on map (corridor) | IN | EDGE | WALK |
|---|---|---|---|---|
| signal pole | 820 (139) | 157 (32) | 22 (6) | 70 (7) |
| street light | 5796 (594) | 158 (16) | 322 (32) | 2070 (137) |
| sign post (STOP) | 1854 (96) | 33 (4) | 20 (6) | 1753 (77) |
| tree | 41875 (1975) | 37 (4) | 16 (0) | 25 (1) |
| palm | 11315 (317) | 20 (13) | 7 (0) | 5 (0) |
| pier column (freeway / rail) | 686 (167) / 440 (66) | 0 | 26 (9) / 13 (8) | – |
| parked car | 72568 (4178) | 336 (24) | – | – |

## 2. The rule (standing.py; world.py `place_standing`, the trees' pass at the end of `build`)

(see the module's head) — numbers: below.

## Numbers

## Left
