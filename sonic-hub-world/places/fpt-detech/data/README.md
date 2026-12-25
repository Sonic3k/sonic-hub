# How the school's rooms were made

The way of the flat at Vạn Bảo (`places/van-bao-507/data/`), whose tools these scripts use: `make/base.py` puts that folder's `make/` and its
tracer on Python's path (paths at its top: a working folder, `rt/` built there).

| | |
|---|---|
| `make/plan.py` | every room in numbers, what is measured and what is guessed |
| `make/pics.py` | the pictures the rooms wear, drawn: floors, split tiles, blinds, signs, prints, leaves |
| `make/skins.py` | what each thing wears: colour, picture, roughness |
| `make/parts.py`, `seats.py`, `green.py` | walls, glass, doors, lights, blinds; furniture; plants |
| `make/ground.py`, `rooms.py` | the seven sets: the ground floor; the cream room; the green room in 2010 and in 2012; the floor above; the canteen in 2009 and in 2012 |
| `make/lights.py` | sun, sky and tubes at the three hours |
| `make/see.py` | a set from any spot, or from where his camera stood, before it is baked |
| `make/bake.py`, `ship.py`, `solids_js.py` | shapes and light → `world/`; what stops the walker → `solids.js` |
| `make/ngoai.mjs`, `ngoai.py` | what lies outside the windows, taken from the quarter's own model (`view.js`: from where); the plaster, concrete and tin the yard behind wears (`BACK`), from `pics.py` |
| `rt.patch` | the tracer with up to 400 lamps, asked by nearness and facing (`patch glow.c rt.patch` on a copy of `places/van-bao-507/data/rt/glow.c`) |

```
python3 pics.py                                   # once
python3 see.py sanh sang out.jpg 620 24 "0,1.6,9>0,1.2,-4@70"
python3 bake.py all sang,chieu,toi 40 out/w       # rooms: a minute or two for each hour; the ground floor: six minutes each, on two cores
node places/fpt-detech/data/make/ngoai.mjs out/ngoai && python3 ngoai.py out/ngoai ../../world       # after a build of the site
python3 bake.py sanh sang 36 out/w again "-10.4,-8.3,-8.7,-7.36"                              # a lamp was moved: only what stands in the box (x0,z0,x1,z1) is followed anew
python3 ship.py out/w
```

What shuts a set in for the light alone (`hidden` in `skins.py`: the building's body, the plain stand-ins for rooms of another set) must face the room that sees it and be cut into small squares
(`ground.py`: `hull`, `veil`; `rooms.py`: `lid`). The tracer's second look reads such a sheet off its corners: turned outwards, a lid lies in the sun and shines into the rooms.
