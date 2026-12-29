# How the Phan Đình Phùng high school was made

The files in `../world/`, and the school's sets for the streets (`../../ha-noi/world/b/pdp*`), come out of these scripts. They ran in a working folder
(`/home/claude/sch` in every path here) beside copies of `places/van-bao-507/data/make` (`kit.py`, `mats.py`, `light.py`, `grime.py`, `plants.py`, `things_out.py`) and `data/rt`
(the tracer, `glow.c`), which are the same there and are not kept twice. No photograph and no map picture is in the repository; what each measure was read off is in `../EVIDENCE.md`.

The school has axes of its own: x along the main building's front, z into the yard, y up, the yard at 0; one unit a metre. `light.NORTH` = 12.2: how they lie to the north.

| script | what |
|---|---|
| `sk.py` | helpers over the kit: walls with openings of any outline, mouldings, leaves of doors, iron rails |
| `stex.py`, `stex2.py`, `stex3.py`, `texbase.py` | the pictures the surfaces wear, all drawn; each runs after the one before it and takes the place of what has the same name there. `stex3.py` has what one stands nearest to (slabs, cement, tiles, bark, old brick, the earth round the trunks), the mould, the stall's small things and the fronts across Cửa Bắc |
| `leafy.py` | the leaves: one sheet of eight pictures of twigs' ends (`twigs`), each leaflet drawn, and the cards that wear them. A khaya's crown is whorls at its twigs' ends before larger sprays in its own shade |
| `smats.py` | what everything wears |
| `nhaa.py`, `nhab.py`, `room14.py`, `yard.py`, `xedap.py`, `xemay.py`, `around.py`, `facs.py` | the main building; the east building, the old classrooms, the bicycles' yard, the row with its stall and the gate, the new house, the hall and the lodge, the walls and the gate on the streets; room 14; the yard with its stage, its trees and what stood about; a bicycle; a motorbike; the houses beyond its walls |
| `sets.py`, `sets_out.py` | which shapes go into which set, and among which others each is lit; the same without what is thin or indoors, for the streets |
| `glowpack.py`, `bake.py`, `bakeall.sh`, `bakeout.sh` | shapes and light into `.glow` and `.webp`; the light of the three hours (48 paths a texel; indoors 160, then 224 with what the first found; then for every set a longer look at what is already written, `--corners`, for what carries its light on its corners, and `--page` for the arcade, the stairs, the corridor and the room, each part by the openings its light comes in by: thin sides of piers had come out black here and orange there, walls indoors in blotches: each hour of the day takes about an hour and a quarter on two cores). Differs from the flat's `glowpack.py` in two things: a corner's own light is gathered from the face that looks most its way, not from inside a round trunk; and a sheet whose shapes have both its faces (`twin` in `smats.py`) is not drawn two-sided as well: rails, gratings and spokes had come out striped for want of it. `bakeout.sh` leaves out what is indoors, whose shapes and light stand as long as nothing there is changed |
| `sol.py` | the sun on the level ground, a picture of its own (`sol-<cu, dang, moi>-<hour>.webp`, 4 cm a dot, one number a dot: how much of the sun's disc is seen from there). Under trees the sun falls in small round spots, and the light written down for the ground, a dot every 7 cm and cleaned of its grain, smeared them. The ground's own light then has the sky and what comes off the walls only (`LONE` in the tracer), and `engine/glow.js` adds the two (`sol`) |
| `eyegrid.py` | how open the eye is all over the yard: every eight metres, toward each of the four winds, traced. One spot for the whole yard (as `bake.py` has for each room) left the stall too dark and the sunlit court white. Written into the head of the south side's light (`eye.grid` in `cu-*`, `dang-*`, `moi-*`); `../place.js` reads between the four nearest |
| `ship.py`, `solids_js.py`, `ship_out.py` | the sets into `../world`, `../solids.js`, and into `places/ha-noi/world/b` |
| `ground.py` | a plan of what lies on the ground in each of the times: what is left white has none, and shows as a hole where one can look at it |
| `cells.mjs`, `holes.py` | every spot one can walk to in each of the times; and from those spots, whether one can look through a wall: the page draws a face from its front only, so a wall that nobody had given a back was a hole from under the arches. What is left on its list are thin things drawn on both sides by the page |
| `fight.py` | from the same spots, where two faces lie so close one behind the other that the page cannot tell which is in front, and they flicker. A face may be moved a few millimetres for it without the light being worked out again, as long as its chart keeps its size |
| `look.py`, `see.py`, `sheet.py`, `seeplace.mjs` | looks before and after: traced quickly from any spot, no light baked (`python3 look.py <out> xua,chung,cay,cu sang 'name:x,y,z,heading,pitch,fov;…'`), laid side by side; the page itself, from its views |

```
python3 stex.py; python3 stex2.py; python3 stex3.py; python3 leafy.py; ./bakeall.sh ../out/v3
for h in sang chieu; do python3 sol.py ../out/v3 cu,dang,moi $h; done; python3 eyegrid.py ../out/v3
python3 ship.py ../out/v3 <repo>/sonic-hub-world/places/phan-dinh-phung; python3 solids_js.py ../out/v3 <the same>
cd <repo>/sonic-hub-world; python3 .../ship_out.py .../out/v3 places
```

Two things `bake.py` does with the light: the shade is made grey, not blue (`TINT`), since the cameras of those years had made their peace with the sky and he knows the yard
from their pictures (the page goes the last bit of the way, part by part of the grounds: `SHADE` in `../place.js`); and what is too narrow for a chart of its own takes its light on corners set close enough together (`sk.py`, `prism`).
