# The school, Đội Cấn and Liễu Giai in other years: how they are made

Trường Tiểu học Nguyễn Bá Ngọc with ngõ 294, Đội Cấn from there to Văn Cao, and Liễu Giai from Đội Cấn to Đào Tấn stand in the city as plots of their own (`places/ha-noi/buildings/nguyen-ba-ngoc`,
`lieu-giai`), a state for each time. The scripts in `make/` build their shapes, trace their light and write the nets one walks on. They ran in `/home/claude/nbn/make` beside the flat's own
(`places/van-bao-507/data/make`: `kit.py`, `mats.py`, `light.py`, `grime.py`, `plants.py`, `things_out.py`, `xe.py`, `glowpack.py`, and the path tracer in `data/rt`); the paths in them say so.

**Since December 2026 most of this is measured anew and drawn by the city** (`data/city/drawn/`: `doi-can-tay.txt`, `lieu-giai.txt`, `nga-tu-lieu-giai.txt`, `nga-tu-kim-ma.txt`). What still stands from here: the school and its lane in every year; all of the two streets
before 2003 (`dc98`, `x98`, `f198` … `l398`); the flyover's ramp on Liễu Giai from 2014 (`m314`: of its set only the ramp is drawn, `buildings/lieu-giai`: `rampOnly`; the roadway beside it is the city's); the flyover (`fly14`, `make/narrow.py`: without the ground under it and without piers it never had). The other
sets the scripts below can make (`dc14`, `x10`, `x14`, `f110` … `l314`; and since 30/12/2026 `m310`, the green of 2003-2012 with the whole breadth of the roadway round it, which ran over the measured kerbs) are not in the repo any more.

## What it rests on

| what | from |
|---|---|
| where everything in the school's yard stands | one ground plan for all of it: some forty pictures from the air of 2000 to 2021 laid into it, the push, turn and lean of the sharpest solved (what stands high is shifted in them, by up to 0.3 m for each metre of height), his four pictures of the gate, two class pictures and four press pictures, each camera solved in the same plan. What several of them show lies within 0.3 to 0.5 m |
| the lane before the gate in 2014 (`row14.py`) | the six of his pictures of 1/3/2014 that show it: some forty corners seen in two to five of them and the six cameras solved in one go; near the gate what each picture says of a corner differs by 0.2 to 4 cm. Every front, canopy, bay and balcony, the shops' openings, the board over the gate (it stands square with the lane, to a degree) and what stood about that day are laid out from there. Three of the pictures laid flat on the ground gave the plan of the floor: the drain under its slabs, their joints and holes, the damp along the south side. The house at the bend and the two red flags stand by the picture that looks that way |
| the lane from the street to the bend in 2014 (`lane.py`) | his first four pictures of that day, each camera solved; the plan laid on two satellite pictures that lean opposite ways and on two street panoramas of 2017. The posts, the monument, the shop at the corner with its boards, the banner, the striped sheet, the awnings, the side way with its houses are laid out along the lines of sight of the pictures that show them (0.1 to 0.3 m); the houses set back from the street and what lies behind the fronts: about a metre |
| the school in 2014 | his pictures of 1/3/2014 through the gate: each camera solved against the others, heights and widths taken from them |
| the school in 1996-2001 | his class pictures of 1997 to 2001 and those of 20/11/2001; pictures from the air of 30/3/2000 and 5/11/2002 |
| the school in 2002-2011 | pictures from the air of 2002, 2008, 2009 and 2010; the gate and the shrine in press pictures of 3/2011 (afamily.vn) |
| đình Kim Mã Thượng, the shrine of the Mothers, the keeper's house | the roofs, the posts and the walls in his pictures of 1/3/2014 and from the air; doors, windows, steps, verses and ornaments measured in press pictures of 3/2011, 10/2016 (VOV, in dantri.com.vn) and 1/2020 (baoxaydung.com.vn); what is told of them: the same, vtcnews.vn of 5/9/2014, badinh.hanoi.gov.vn of 16/3/2011 |
| the fronts of Đội Cấn and Liễu Giai, 2003-2014 | the pictures taken along the streets in October 2014 and April 2017, each side laid flat and read house by house |
| Liễu Giai's middle, the flyover, the trees | his pictures of 18/8/2010 and 30/11/2013; pictures from the air of 2000, 2002, 2008 to 2014 |
| the lines of the kerbs, the city's houses round the plots | the city's own numbers (`data/city`) |

The pictures themselves, his and others', were only looked at and measured; none is here. No pupil is named or drawn. Boards are lettered anew, without telephone numbers or trade marks.

**Guessed**: the lane before 2003 and every street front before 2003 (roofs and plots are known from the air, the fronts are not), the lane from 2002 to 2011 (taken as in 2014), and the upper floors of its houses where no picture reaches; the inside of the communal
house (its altar, its inscriptions, its lamps) and the middle of its front, at all times, and its front before 2002; what is lit at night: the bulbs on their cords over the yard, the lanterns, the stall's bulb; the ground of the shrine before it was built (between 3/2000 and 11/2002); the front of the eastern row; how the class-rooms are
furnished; the pots in the yard; where the bicycles stand (in the picture of 10/2016 they fill the way round the fence before the communal house; here they stand before the fence, so that one gets by); what stands behind the fronts; the kinds of the young trees in Liễu Giai's middle before 2003. Google's own pictures of the communal house (Maps) stood behind a check for
robots and were not seen.

## In what order

```
goodspics.py, facpics.py, palmpics.py, startile.py   # the pictures they wear: goods, great fronts by day and by night, palms, the path of star tiles (→ tex/)
rowpics.py                              # the lane's floor, the leaf of the green steel door, rose marble, the striped sheets, the limewashed posts, the old house's wall: drawn too
dinhpics.py                             # tiles laid like scales, corrugated cement, the yard's floor, dragons, sun, phoenix, the beasts of the posts, the bàng's leaves: drawn, none cut out of a photograph
rings.py, stsets.py                     # the ground of each plot; every set, what it draws, whose shade falls on it
cuts.py, plots.py                       # what is left of the city's houses that a plot's edge runs through; the rings (→ out/cuts.json, out/plots.js: what is new in it goes into buildings/plots.js)
bake.py <set> sang,chieu,toi 12         # shapes and light (12 rays a texel, cleaned; the school's three sets: 24, and in two looks), some 1 to 25 minutes a set on two cores;   runq.py  one after the other
eyes.py <nbn set>                       # after it, for the school's sets: how far an eye opens in the communal house, the class-rooms and along the lane, written into the light's own head
nets.py, allnets.py                     # where one walks, and how high what stands there is (a body's width from every wall, but for the narrow doors and the stair: TIGHT)
ship.py                                 # into places/ha-noi/world and world/b; the asphalt's grey is set there
```

`school.py`, `dinh.py`, `lane.py` with `row14.py`: the school, the communal house with the shrine and the keeper's house, and ngõ 294 with its last stretch house by house, in the school's own metres (x east along the lane, z south, 0 the north-eastern corner
of the two-storey block, y 0 the yard; `GATE`: the yard lies 0.13 m lower than the lane), for three times: `'98'` to 2001, `'11'` 2002 to 2011, `'14'` from 2012 on. `doican.py`, `crossing.py`, `lieugiai.py` with `lgkit.py`, `houses.py`: the streets, Liễu Giai in a frame of its own (u across,
v along it from Đội Cấn). `lane.boards`, `school.boards`, `sboards.py`: the boards. `town.py`: the city's houses as blocks round a plot, for the shade and the colour they give. `see_*.py`: quick
pictures of a stretch before it is baked. `net.c`: triangles → the net (`gcc -O3 -march=native -shared -fPIC -o net.so net.c -lm`).
