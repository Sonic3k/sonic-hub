# How flat 507 and the estate at 32 Vạn Bảo were made

The files in `../world/` and in `../../ha-noi/world/` come out of these scripts. They read the two films of 9 June 2013, the
photographs named in `../EVIDENCE.md` and textures cut out of them from a working folder (`/home/claude/vb` in every path here)
that is **not** in the repository, nor are the map and street pictures that were only measured with. They are kept so that a
later change starts from the same numbers, in the same order.

| Folder | What it does |
|---|---|
| `sfm/` | the films: frames, where the camera stood in each (COLMAP through `pycolmap`), each piece laid into the flat's axes by its walls, tiles and doors, fronts and yard taken out of the frames laid straight |
| `geo/` | the street: four street panoramas and the photographs of 2010–2012 tied to the block's own corners (`svfit.py`, `p3833.py`, `p5673.py`, `row10*.py`) |
| `make/` | the shapes, the pictures they wear, the light, the files of the site |
| `rt/` | the light itself: `glow.c` follows paths through the triangles (sun, sky, lamps), `glow.py` calls it from numpy; `even.c` evens out plain walls |

**The shapes** (`make/`, over `kit.py`): the flat is `flatall.py` → `shell`, `living`, `kitchen`, `bedrooms`, `outside` (its
balconies), `house` and `things` (furniture and small things); a set's year is the argument (`2008`, `2009`, `2012`, `2013`).
The block, its galleries and its stair are `block32.py`; the yard and the neighbours `quarter.py`; the front of the block
`eastside.py`, the street `streetside.py`, `shops.py`, `lane34.py`, `vanbao.py`; what goes by on it `xe.py`. Materials:
`mats.py`; pictures: `tex.py`, `qtex.py`, `row10.py`, `wall51.py`, `boards.py` and others that write into `make/tex/`.

**The light**: `light.py` (the three hours), `glowpack.py` (packs a set, bakes it, writes `.glow` and `.webp`; the format is told in
`engine/glow.js`). Rooms are looked at twice: the first look follows whole paths of light and is grainy where little of it
comes round a corner; the second gathers what the first wrote down and aims at its bright spots (sun on a floor, a wall by a
lamp) as if they were lamps. Walls that came out clouded from four times the work in one look are clean after it.

```
gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC glow.c -o libglow.so -L$E -l:libembree4….so.4 -Wl,-rpath,$E -lm   # E: embreex.libs of pip's embreex; Embree 4's headers in rt/include
pip install embreex pyoidn mapbox_earcut opencv-python numpy
python3 bake_second.py 2013 chieu,toi,sang 80 out/w2 --shapes --first=24   # a set of the flat in both looks: about 25 min on two cores
python3 bake_desk.py chieu,toi,sang 128 out/w2             # the machine of 2005, laid over the set of 2008
python3 bake_tubes.py 2013,2012,2009,2008 56 out/w3        # the afternoon's tubes at their real strength, followed by themselves and added (flatall.py has it now: a new bake needs this no more)
python3 after.py 2013,2012,2009,2008 chieu,toi,sang out/w4  # curtains show what comes through them, plain walls lose their last grain, the head of the big window is put right
python3 bake_out.py far chieu,toi,sang 48 out/hn           # the estate: far, fifth, lower, home; an hour for far
python3 bake_second_out.py lower chieu,toi,sang 56 out/hn2 # … the galleries (fifth, lower) a second time, from what bake_out.py left
python3 bake_xe.py chieu,toi,sang 64 out/xe                # what goes by on the street
python3 westside.py                                        # the towers in the west and the white and blue block, onto the quarter's sheet
python3 ship.py; python3 solids_js.py; python3 ship_hn.py  # into the two places' world/ (through refit.py), and what stops the walker
python3 pairs.py [B,K1,GAL4.6,…]                           # the pages from where the film's camera stood, beside its frames
```

One bake at a time: each wants a few gigabytes. `fit_in.py` and `whites.py` read the paints and the light's colour off film and model; `refit.py` holds what was set by them.

**To look before baking**: `seey.py` (the flat in a year), `seefl.py` and
`seest.py` (gallery, stair), `seeout.py` (outside), `phsee.py` and `qsee.py` (from the very spot of a photograph or a frame,
to lay beside it).
