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

## 2. The causes (read in the code before changing it — the survey's, confirmed)

- Street lights: world.py put one every 44 m at `hw + 0.6` from the WAY's line; the drawn kerb is not at hw wherever a
  stretch is laid wider or narrower (WIDTHS, pockets, tapers, a crossing's mouth) — 119 of the 158 IN were < 1 m in. The
  same constant left 1.07–1.17 m of a 6-ft walk (2070 WALK). No test against the paving.
- STOP posts: streets.py at `hw + 1.0` from the way's line — the same kind (33 IN, 1753 WALK).
- Signal poles: streets.py at the arriving way's `hw + 1.4` right, `far + 1.3` past the crossing outline's farthest point:
  on a wider departing street, a divided road's other roadway, a skewed crossing or a ramp's foot that is in the paving;
  and where the crossing's outline runs far on (a divided road, a ramp's foot), the heads hung up to 68 m past their
  limit line — the on-ramp's: Parkview Dr N's northbound approach (signal 67528 group 0), its limit line at z −605, its
  pole put at (917.9, −673.1), 30 m up the ramp, facing the cars that turned onto it from Atwood Way.
- Trees: `not paved(x, z, 0.8)` against the way's line and its hw only (not the drawn paving, not lots' aisles).

## 3. The rule (standing.py; world.py `place_standing`, and the trees' pass at the end of `build`)

One rule for every kind (the module's head says it whole): from the DRAWN kerb — the walk strip's own kerb (tiles `k` 3,
its left edge) or a corner's (`c`) — the face 0.45 m behind the kerb's face (AASHTO lateral offset 1.5 ft, from memory,
not read); where it carries something over the walk at its side, that 2 ft from the kerb's face (a STOP plate: CA
MUTCD 2014 2A.19, read in part; a signal's head on its pole: 4D.16 ¶ "not less than 2 feet from the face of a vertical
curb", read); 1.2 m of walk left beside it (PROWAG R302.3, read), else at the walk's back edge, else just behind the
walk; then the test: no roadway (street strips, the paving where streets meet, service ways and aisles) within 0.45 m
of its face, no deck lower than its top within 0.45 m, no building (the map's). No legal place within its reach: not
built, counted, listed with why (index.json `standing.placing`, `standing.not_built`).
- Lights: where the map has `highway=street_lamp` nodes along a street (82 given to a street; 88 stand by no street), that
  street's lights are those, each on its side; else every 44 m along the walks of trunk/primary/secondary/tertiary
  streets, both sides (GUESSED, the old spacing), not where the way says `lit=no`; sliding up to ±8 m along the run.
  Where a wooden utility pole (frontage.py `poles_of(W)`, kind `pole`, lines under 100 kV — THE ONE PLACE both workers
  read the poles from) stands on that side within 22 m along and 5 m behind the kerb, and its map point is legal, the
  light's arm hangs on it (tiles `p` type 3: arm and lamp only, 7.9 m up; SEEN E Inglewood Ave). On this branch there is
  no frontage.py: none hang (on the dump with the map's poles, scratch upoles.json: 4 round Inglewood Ave at 182nd St).
  If frontage moves a pole that is illegal where the map has it, my light does not hang on it (I only take a pole whose
  map point passes my test), so the two cannot part.
- STOP posts: the kerb on the approach's right at its limit line, sliding up to 6 m back / 2 m on.
- Signal poles (CA MUTCD 2014, Part 4, read: 4D.11 ¶07D all primary faces on the far side; 4D.13 ¶02 post-mounted
  primary faces on the far side; 4D.14 ¶01A no less than 40 ft and no more than 180 ft beyond the stop line): on the far
  side of its approach, right of its lanes, 40–180 ft past its limit line, the nearest legal kerb place to the old
  rule's point brought within that reach (searched 20 m round); its arm out over the approach to the middle of its
  leftmost lane (2–15 m); its heads face that approach only (as before). The on-ramp's pole now stands at (915.1, −647.4),
  the foot's right corner, as SEEN A has it. Caltrans Standard Plans ES-series (pole and arm shapes): not read — the
  shapes are as they were.
- Trees and palms (every rule's): tested the same way; moved straight away from the nearest roadway up to 2 m, else not
  planted.

## 4. The yellow (the conductor's decision on `lights`' question)

CA MUTCD 2014 4D.26 ¶14–14c (read): the yellow by the 85th-percentile speed, or the posted speed + 7 mph (30 mph and up)
/ + 10 mph (25 and below). The 2014 Table 4D-102(CA) is an image: not read there. Read instead: the CA MUTCD 2026
edition's Table 4D-101(CA) (Caltrans, text): 4D-101.b(CA), by posted or prima facie speed, "inclusive of the 7 mph added
for speeds equal to 30 mph or higher and 10 mph for speeds equal to or lower than 25 mph": 15 → 3.0, 20 → 3.2,
25 → 3.6, 30 → 3.7, 35 → 4.1, 40 → 4.4, 45 → 4.8, 50 → 5.2, 55 → 5.5, 60+ → 5.9 s (T = 1 s + V / (2 · 10 ft/s²)).
Each junction's group gets the longest its approaches' posted speeds ask (the map's `maxspeed`, else the class's speed in
world.py ROAD — GUESSED where the map has none). The green gives what the yellow takes (green + yellow = 29.5 s), the
all-red 2.5 s and the 64 s round are unchanged. Data: index.json `yellow` {junction: [group 0, group 1]};
engine/world/signals.js `setYellows` (app.js from index.json; route-feel.mjs from the bake's table or a world's index;
the hotel page from its streets.js `YELLOW`).

## Numbers

Bake 1 (4039805): index.json `standing`, whole map / corridor, before → after:

| kind | IN | EDGE | WALK |
|---|---|---|---|
| street light | 158/16 → 0/0 | 322/32 → 0/0 | 2070/137 → 0/0 |
| STOP post | 33/4 → 0/0 | 20/6 → 0/0 | 1753/77 → 0/0 |
| signal pole | 157/32 → 0/0 | 22/6 → 0/0 | 70/7 → 0/0 |
| tree | 37/4 → 0/0 | 16/0 → 1/0 | 25/1 → 0/0 |
| palm | 20/13 → 0/0 | 7/0 → 1/0 | 5/0 → 0/0 |
| pier column / rail | 0 | 26/9, 13/8 (freeway's; unchanged) | – |
| parked car | 336/24 (lots: streets'; unchanged) | – | – |

(the tree and palm EDGE left: a move tested without the tiles' decimetre — mended, bake 2.)
Not built: lights 402 (of 7147 asked), STOP posts 44 (of 2274), signal approaches 35 (of 884), trees/palms 46 (69
moved). Signal heads more than 180 ft (or less than 40 ft) past their limit line by the old rule: 104 → 0.
Yellows: 247 junctions, 3.6–5.2 s.
Routes: the same 44 offered, the same 8 held (one reason's number in its third digit: att-gardena-2112's side jerk 3.65
→ 3.64); 0 lines crossed on red from 128 start clocks; route files and routes.json byte-identical. feel from clock 0,
before → after (the yellows only): pedal changes amie-att-hawthorne 47 → 55, amie-esa-hawthorne 47 → 55, anza-att-
hawthorne 51 → 55, anza-esa-hawthorne 53 → 57, gardena-2112-anza-emerald 39 → 43, gardena-2112-anza-sau-nha 37 → 41 (and
one more); perMin −0.08…−0.24 on 8; over/lean/wheelRate in the third decimal on 3–4; arrived and stops unchanged.

Bake 2 (818bdbe): street light, STOP post, signal pole, tree: IN / EDGE / WALK 0 / 0 / 0 whole map and corridor; palm
EDGE 1 (−115.8, −480.0: laid after build's own pass — the tiles get one more pass before the audit, bake 3). Not built:
lights 144 (no drawn kerb within 3.5 m 56, a deck 32, a roadway 24, no kerb facing the way 14, a building 6, …), STOP
posts 16, signal approaches 13 (12: no far place; 1: no near side). Things asked beyond the built squares are no longer
counted (287 of bake 1's 402 lights: point() had always dropped them). 22 approaches across a crossing wider than
180 ft (Hawthorne Blvd with its middle car park, mostly) have their far pole where the far kerb is (up to 100 m) and a
supplemental near-side face by the limit line (4D.14 ¶01A.2 and ¶03, read). Signal poles 893.
Street-name blades: on each far-side mast arm, the cross street's map name (the leg of the crossing within 45° of
square to the approach), plain capitals, the kind shortened (ST, AVE, BLVD…: USPS Publication 28, from memory), white
on green (CA MUTCD D3-1, from memory); tiles `s` gain the blade's number in the tile's `sn`. Backplates were already
drawn (tilework.js: a dark plate behind each head).

## Pictures (/home/claude/esa/w7/poles/pics/before, after — list1.json; 25 m across from above, h 26.8 m; the driver's eye
1.2 m up 25 m before; tools/w7_sheet.mjs, `chieu`) — looked at, each
- pole-inglewood-top (3108.1, 6336.7): before the pole stood in Inglewood Ave's lane below the kerb; after on the walk,
  its arm across the lanes. -eye: the far-side heads over the lanes, the pole on the right behind the kerb.
- pole-atwood-top (874.2, −631.1): before a stub of pole in the westbound roadway; after the pole on the walk north of it
  (under the rail viaduct), its arm across that roadway.
- light-4510-top (3096.3, 4510.0): before the light's foot 1 m out in the kerb lane; after at the walk's back, its arm
  over the kerb. light-4870-eye: the lights stand at the back of the walk, arms over the road.
- onramp-eye-990 (att-anza-1a s 990): before, a pole's three heads hung over the ramp 30 m up, showing red; after the
  ramp is clear. onramp-eye-962: the pole at the foot's right corner, its arm across the foot (SEEN A: "the signal's
  pole ... stands at the foot's right corner"). onramp-top: under the viaduct, nothing to judge from above.
- anza-delamo-eye / -top, nash-maple-eye / -top: the heads on far-side arms over their approaches; nothing in a lane.

Bake 3 (68927b5): the trees and palms are tested once more against the tiles as written (whatever was laid after
build's own pass): EVERY standing kind I own is 0 IN / 0 EDGE / 0 WALK, whole map and corridor — street lights 5695
(591), STOP posts 1840 (95), signal poles 827 (146), trees 41848 (1973), palms 11295 (304); 90 trees/palms moved, 48 not
planted. Pier columns EDGE 26/9 and 13/8 (freeway's) and parked cars IN 336/24 (lots, streets') as before.

## The browser (logs /home/claude/esa/w7/poles/chk-*.log; `node build.mjs` first)
- Bake 1, `PART=routes ROUTES=esa-att,att-anza-1a`: all 64 checks passed.
- Bake 3, the whole file, `ROUTES=att-hueoi`: all 266 checks passed — among them my block "streets: no light, STOP post,
  signal pole, tree or palm stands in a roadway, at its edge or on a walk's clear width" (all 0). The doors' "built in
  the dark", beside other heavy jobs: esa-el-segundo-2015 3123 ms, anza-20606 520 ms, pho-hue-oi 1170 ms (< 9000).

## Left

1. Not built, each listed in index.json `standing.not_built` with why: 144 lights (56 with no drawn kerb strip within
   3.5 m — the walk there was cut to an outline at a crossing's mouth or a ramp's foot; reading those outlines' kerb runs
   would place most), 16 STOP posts, 13 signal approaches (12 no far place within 20 m and 100 m, 1 no near side).
2. Lights on utility poles: the rule reads frontage.py `poles_of(W)`; this branch has no frontage.py, so none hang here —
   tried on the dump with the map's poles only. After the merge the light and the pole are at the same map point (I take
   only a pole whose map point passes my test). Not seen together in a picture.
3. Not read: AASHTO's 1.5 ft lateral offset, Caltrans Standard Plans ES (pole and arm shapes), CA MUTCD D3-1 (the blade)
   and USPS Publication 28 (the words shortened) — from memory. The 2014 Table 4D-102(CA) is an image: the numbers are
   the 2026 edition's Table 4D-101.b(CA), read as text.
4. The yellow's speed is the class's (world.py ROAD) where the map has no maxspeed: GUESSED.
5. SEEN A's left-arrow head (a protected left from Atwood Way) is not drawn: every head is a three-lamp circular head.
6. Pier columns within 0.45 m of a roadway (26 / 13) are the freeway's; parked cars in lots' aisles (336) the streets'.
