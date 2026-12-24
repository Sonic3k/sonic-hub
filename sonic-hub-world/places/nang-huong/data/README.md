# How the flat at Nàng Hương, the lane and the court were made

The files in `../world/`, `../solids.js`, and `nh-*` with their pictures in `../../ha-noi/world/b/` come out of the scripts in `make/`. They read his photographs, the developer's
plan and street pictures from a working folder (`/home/claude/nh` in every path here) that is **not** in the repository. They are kept so that a later change starts from the same numbers.

The kit they draw with (`kit.py`), what packs a set for the page (`glowpack.py`), the city's sun and sky (`light.py`) and weather on walls (`grime.py`) are those of `van-bao-507/data/make`, and so is the light
itself (`van-bao-507/data/rt`: `glow.c`, called through `glow.py`; build it as its head says and put the folder on the path). Two steps ask what lies behind a picture or in a wall: `pip install embreex`.

| Script | What it does |
|---|---|
| `nhplan.py` | the flat as numbers |
| `nhmats.py`, `tex.py` | what things are made of; the pictures they wear, drawn |
| `nhshell.py`, `nhwood.py`, `nhkitchen.py`, `nhhall.py`, `nhrooms.py`, `nhbalcony.py` | walls, doors and glass; the woodwork; the kitchen and the bar; the hall's furniture and small things; the bedrooms; the two balconies. The time (`trong`, `moi`, `he14`, `n16`, `n19`, `n23`) is an argument everywhere |
| `nhlight.py`, `nhset.py`, `nhbake.py` | the hours and the lamps; one time put together, its zones, how far the eye opens in each; its light |
| `ngclean.py` | the outdoor sets once more after `ngbake.py`: no stains from what lies under a kerb, the colour of the light evened out |
| `evenout.py` | takes the grain out of the light on plain walls and ceilings (`van-bao-507/data/rt/even.c`, built beside `glow.c` as `libeven.so`); the lane's walls use it too |
| `nhflip.py` | faces that look the wrong way |
| `ngplan.py` | the lane, the court and the towers as numbers, and how their axes lie in the region |
| `ngmats.py`, `ngtex.py`, `ngpart.py` | materials, boards and paving; the parts: windows, balconies, a car, a palm, a pot, a stall |
| `ngo.py`, `ngsan.py`, `ngct.py`, `ngtau.py` | the lane; the court with its gate, islands and villas; the two towers and the passage to the lifts; the railway |
| `nglight.py`, `ngbake.py`, `ngwalk.py`, `ngflip.py`, `ngsee.py` | hours and lamps; the light, among one another; where one may walk; faces the wrong way; a look before baking |
| `outlook.py`, `outlook.mjs` | what is seen from the windows, taken from the built Hà Nội world, in four years (`YEAR=…`: no railway over the street; its piers; all of it; the towers white); by night the sky is put out and the town's lamps are set |
| `nhship.py` | copies the sets and the pictures they wear into the site, writes `solids.js` |

```
cd make; python3 tex.py; python3 ngtex.py                               # pictures → make/tex
python3 ngsee.py out.jpg sang 960x720 ngsan,ngct,ngo a,h,o:a,h,o:fov    # out of doors, before baking (l before the numbers: the lane's axes)
python3 ngbake.py ngsan sang,chieu,toi 20 out/b --shapes                # … ngo, ngct, ngtau: two to seven minutes each on two cores
python3 ngclean.py ngo,ngsan,ngct,ngtau sang,chieu,toi out/b            # then once over all of them
python3 ngwalk.py out/js/ground.js                                      # → ha-noi/buildings/nang-huong/ground.js
python3 nhbake.py he14 sang,chieu,toi 16 32 out/w --shapes              # … the other five times: some ten minutes each
python3 nhbake.py he14 sang,chieu,toi out/w --again                     # only the evening out once more, or a thing moved by a hair: seconds (the light as traced stays in out/w/raw)
python3 nhship.py; cd ../../../..; node build.mjs                       # the outdoor sets first, then:
python3 …/make/outlook.py spots; for y in 2013 2014 2015 2019; do YEAR=$y node …/make/outlook.mjs look$y sang,chieu,toi; python3 …/make/outlook.py lay look$y sang,chieu,toi out/w ngoai${y#20}; done; python3 nhship.py
node places/nang-huong/checks.mjs
```
