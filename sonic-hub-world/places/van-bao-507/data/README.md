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
The yard before the gate, the old wall in it, the shed by the last stair and lane 32 are `san.py`; both sides of phố Vạn Bảo `vb2.py`; the west,
over the wall, `westside.py` and `yardwing.py`; alley 34, lane 260 and the lane before nhà 222C `ngo.py`. All of these are built from the
pieces in `fronts.py` on drawing boards laid along the street: numbers are read off sheets on which street pictures are laid out squarely (metres along, metres up), and
`Strip.at` moves what stands before or behind that line toward the eye that took the picture. Boards: `boards2.py`; the alley's concrete: `lanecon.py`; rooms behind glass: `rooms.py`.
The home at the third staircase of 222C (`places/cau-thang-3`) is `stair3.py` (the rooms and where everything stands) and `stair3things.py` (the things, one function each), its pictures `stair3tex.py`; the letters in those are set in Dancing Script, Lobster,
Alfa Slab One and Barlow Condensed (OFL, from the `@fontsource` packages, into `make/fonts/`). `facing.py` lists whatever is seen from its back, its skin laid inside out; `seestair3.py` draws the home from the very spots his pictures were taken at.

**The stair** was measured once more by itself, with the film's cameras and its sizes solved together, and wears what those
frames see of it:

```
cd sfm; python3 sfin5.py; python3 lowcams.py   # smodel.py: the stair as sizes; sclick.py: what was read off 21 frames; sfit.py solves both → s/fit.json; lowcams.py: the cameras once more with the sizes as drawn
cd make; python3 stpose.py; python3 chain.py   # some 160 more frames hung on the drawn shapes → s/cams.json; does the way down close
python3 stpics.py; python3 stpaint.py          # each wall laid straight from all frames that see it; the light taken out, the holes filled, cements sewn from the film's own pieces → tex/
python3 strefit.py 10 24,25.2,…,107.4 .75      # how light and how warm each paint is, against the film; some rounds of it → pic/stby.json
python3 stsee.py out 12 chieu 24,72.8,… far; python3 near.py out 8 chieu "x,y,z>x,y,z" far     # looks before baking: from the film's places, from anywhere
python3 pairst.py out 24,72.8,105.2            # the page beside the film, afterwards
```

`pick.py` and `onplane.py` tell what a point of a frame shows and where it lies; `what.py 3 168.0 60,60` what of the drawing stands there.

**The halls below** (third and second floor), each from its own stretch of film:

```
cd sfm; python3 hallmap.py three 164.7 176 2; python3 hallmap.py two 186.4 210 2      # each stretch as one model of its own (pycolmap) → h/three, h/two
cd make; python3 halllat.py 3; python3 halllat.py 2      # stood upright and brought to the block's measure by the floor tiles alone
python3 hallcam.py                                       # carried onto the drawing, the cameras with them → sfm/s/hallfix.json, hallcams.json
python3 gtiles.py; python3 hallcem.py                    # the tiles' figure and the worn screed, read off the floor laid straight → tex/
python3 lipfit.py                                        # how high every parapet's lip runs → sfm/s/lips.json (block32.py: ends, lips)
python3 overl.py out 3:166.5,c:139.2                     # the drawn lines laid over the film; gridf.py, gridi.py: a frame with its points numbered
python3 hallsee.py out 24 chieu 3:166.5,2:189.2          # the halls as drawn beside the film, from its own places
python3 twice.py                                         # faces that lie in one another: they would flicker
```

**507's end of the gallery**, where the film turns round (27–34 s), and what is seen of it from the stair (77–84 s):

```
cd make; python3 endfit2.py                    # the rail bar by bar, its post, the gate, the corner, the two windows, the ceiling, with the cameras → sfm/s/end2.json
python3 awnfit.py                              # the sheet over it, the cage, the wall's edge, from seven frames of the stair → sfm/s/awncams.json
python3 slabedge.py                            # the slab's edge laid straight → pic/slabedge.npy
python3 endsee.py out 16 chieu 27.4,33.8,78.6  # what is drawn there, beside the film
```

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

The way to the block behind, and the home there:

```
python3 waynet.py …/buildings/ngo-34/ground.js             # where he may walk there, what stops him, the plot the city gives up → out/plot34.json too: before a bake of far or ngo
python3 giveway.py                                         # which triangles of far go away when the city stands (ring), when the alley stands (beyond) → out/estate.pkl, read by refit.py
python3 bake_out.py ngo chieu,toi,sang 48 out/hn           # lit among the estate's own shapes, without the plain houses that stand for it
python3 ship_one.py ngo out/hn                             # one set alone; then places/ha-noi/data/city/make/seam.py (after far) and seam_ngo.py: the street lamps' light in the evening; then halve.py: the street as a set of its own; last sight.py: what shows from where
python3 bake_stair3.py toi,chieu,sang 48 out/stair3; python3 bake_stair3.py toi,chieu,sang 96 out/stair3 --second; python3 ship_stair3.py …/sonic-hub-world
```

One bake at a time: each wants a few gigabytes. `fit_in.py` and `whites.py` read the paints and the light's colour off film and model; `refit.py` holds what was set by them.

**To look before baking**: `seey.py` (the flat in a year), `seefl.py` and
`seest.py` (gallery, stair), `seeout.py` (outside), `seeyard.py` (the yard, from the places of its pictures), `seengo.py`, `seealley.py` and `seesides.py` (the alleys and Vạn Bảo, from the walker's height or laid out
squarely like the street pictures), `seestair3.py`, `touch.py` (what hangs in the air), `phsee.py` and `qsee.py` (from the very spot of a photograph or a frame,
to lay beside it).
