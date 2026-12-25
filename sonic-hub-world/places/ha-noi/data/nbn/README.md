# The school, Đội Cấn and Liễu Giai in other years: how they are made

Trường Tiểu học Nguyễn Bá Ngọc with ngõ 294, Đội Cấn from there to Văn Cao, and Liễu Giai from Đội Cấn to Đào Tấn stand in the city as plots of their own (`places/ha-noi/buildings/nguyen-ba-ngoc`,
`lieu-giai`), a state for each time. The scripts in `make/` build their shapes, trace their light and write the nets one walks on. They ran in `/home/claude/nbn/make` beside the flat's own
(`places/van-bao-507/data/make`: `kit.py`, `mats.py`, `light.py`, `grime.py`, `plants.py`, `things_out.py`, `xe.py`, `glowpack.py`, and the path tracer in `data/rt`); the paths in them say so.

**Since December 2026 most of this is measured anew and drawn by the city** (`data/city/drawn/`: `doi-can-tay.txt`, `lieu-giai.txt`, `nga-tu-lieu-giai.txt`, `nga-tu-kim-ma.txt`). What still stands from here: the school and its lane in every year; all of the two streets
before 2003 (`dc98`, `x98`, `f198` … `l398`); Liễu Giai's middle south of Phan Kế Bính in 2003-2012 (`m310`) and from 2014 (`m314`); the flyover (`fly14`, `make/narrow.py`: without the ground under it and without piers it never had). The other
sets the scripts below can make (`dc14`, `x10`, `x14`, `f110` … `l314`) are not in the repo any more.

## What it rests on

| what | from |
|---|---|
| the school, its yard, its gate, the lane in 2014 | his eleven pictures of 1/3/2014: each camera solved against the others, heights and widths taken from them; pictures from the air of 2012 and 2014 for the plan |
| the school in 1996-2002 | his class pictures of 1997 to 2001 and those of 20/11/2001; pictures from the air of 30/3/2000 and 5/11/2002 |
| the fronts of Đội Cấn and Liễu Giai, 2003-2014 | the pictures taken along the streets in October 2014 and April 2017, each side laid flat and read house by house |
| Liễu Giai's middle, the flyover, the trees | his pictures of 18/8/2010 and 30/11/2013; pictures from the air of 2000, 2002, 2008 to 2014 |
| the lines of the kerbs, the city's houses round the plots | the city's own numbers (`data/city`) |

The pictures themselves, his and others', were only looked at and measured; none is here. No pupil is named or drawn. Boards are lettered anew, without telephone numbers or trade marks.

**Guessed**: the lane before 2003 and every street front before 2003 (roofs and plots are known from the air, the fronts are not); how the class-rooms are furnished; the yard between 2003 and 2007; what
stands behind the fronts; the kinds of the young trees in Liễu Giai's middle before 2003.

## In what order

```
goodspics.py, facpics.py, palmpics.py, startile.py   # the pictures they wear: goods, great fronts by day and by night, palms, the path of star tiles (→ tex/)
rings.py, stsets.py                     # the ground of each plot; every set, what it draws, whose shade falls on it
cuts.py                                 # what is left of the city's houses that a plot's edge runs through (→ out/cuts.json, buildings/plots.js)
bake.py <set> sang,chieu,toi 12         # shapes and light (12 rays a texel, cleaned), some 1 to 8 minutes a set on two cores;   runq.py  one after the other
nets.py, allnets.py                     # where one walks, and how high what stands there is
ship.py                                 # into places/ha-noi/world and world/b; the asphalt's grey is set there
```

`school.py`, `lane.py`: the school and ngõ 294 in the school's own metres. `doican.py`, `crossing.py`, `lieugiai.py` with `lgkit.py`, `houses.py`: the streets, Liễu Giai in a frame of its own (u across,
v along it from Đội Cấn). `lane.boards`, `school.boards`, `sboards.py`: the boards. `town.py`: the city's houses as blocks round a plot, for the shade and the colour they give. `see_*.py`: quick
pictures of a stretch before it is baked. `net.c`: triangles → the net (`gcc -O3 -march=native -shared -fPIC -o net.so net.c -lm`).
