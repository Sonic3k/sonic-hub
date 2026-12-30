# The quarters of Hà Nội that know their years: how their ground is made

Two pieces of the city are laid out by hand, ground and all, and look as they did in any year from 1998 to 2018: **Thống Nhất park** with Thiền Quang lake, the crossing and tunnel of
Kim Liên and the railway along Lê Duẩn (`thong-nhat`), and **Hà Nội station** with its front (`ga`). What stands on that ground is code: `places/ha-noi/khu/`. What each thing rests on, and
what is guessed: `EVIDENCE.md` here. How a quarter works: the module's README, "A quarter of its own".

| script | what it writes |
|---|---|
| `source.py`, `squares.mjs` | `osm/` (git does not keep it): the open map as `osm.pkl`, the city's own squares as `squares.json`, the blocks between its roadways as `blocks.pkl` |
| `thong_nhat.py`, `ga.py` | `../../world/khu/thong-nhat.json`, `ga.json`: the ground square by square with the years each state of it held, trees, what stands in rows, people, parked cars, the lines things are built along |
| `tran_nhan_tong.py` | for `thong_nhat.py`: phố Trần Nhân Tông before the park from front to front: the walk by the lake, the forecourt of the main gate, the garden strip, by years; its kerbs, houses, trees and parked cars are written down in `../city/drawn/tran-nhan-tong.txt` |
| `trong_vuon.py` | for `thong_nhat.py`: inside the park, what his own pictures show: the terrace under the green frames, the tiled square by the little railway, the garden in the north-east, the island, the walk round the lake |
| `lay.py` | what both are laid out with: shapes over one another, each with its years; the stones along every step in the ground |
| `groundtex.py` | `ground.webp`: twenty-four pictures of ground more (lawn, a grove's floor, paving, sand, a platform's tiles …), painted |
| `stuff.py` | `stuff.webp`, `stuff-cut.webp`, `stuff.json`: 51 pictures that things wear, painted |
| `signs.py` | `signs.webp`, `signs.json`: every word and board, set in open fonts |
| `pho.py` | `../../khu/pho.js`: the houses across the streets, one by one, in the words of `places/ha-noi/fronts.js` |
| `crowns.json`, `pale.json` | measured by threshold and by eye off the aerial picture of 19/6/2012: 4,132 crowns of trees `[x, z, radius]`, 171 outlines of pale paving, in the region's metres |

```
python3 source.py && node squares.mjs && python3 source.py blocks      # once
python3 thong_nhat.py                                                    # 55 s; after any change to tran_nhan_tong.py or trong_vuon.py too
python3 ga.py
python3 refresh.py                                                       # 20 s, needs no osm/: after the city's own squares changed (../city/make/kerbside.py): their ground is taken over anew into both files, and what stands by the roadways goes with them: the gates, huts and lamps where the railway is crossed (lines.ngang), the low wall along Lê Duẩn, the walls toward the houses, the hoarding of 2006 to 2009 at Kim Liên, the park's own trees as thick as they are drawn
node over.mjs                                                            # last of all, a minute, when the streets are written too (../city/make/drawn.py): where the railway runs over a roadway, by the page's own ground (lines.over). There the asphalt goes up to the rails and their heads lie level with it; everywhere else they lie on their bed of stones
python3 pho.py                                                           # after a house is read anew
python3 groundtex.py; python3 stuff.py; python3 signs.py                 # only when a picture changes
```

All in the region's metres (`lay.py: ll2f`): x east and z south turned by 27.3°, y up from the street. The station has a measure of its own, u along the tracks and v toward the street (`ga.py: at`, `khu/ga/nen.js: P`).

## What the files hold

- `rings`: the quarter's own ground, outlines `[x, z, …]`. Nothing of the city stands there.
- `squares`: `{ i_j: [[from, to, [piece, …]], …] }`: a square of 200 m, whole, for every stretch of years in which it did not change (`MOMENTS` lists the days it is reckoned for). A piece is
  `[sort, picture, height in cm, edge, net, ring, …]`, its rings in cm from the square's corner, each corner as the step from the one before; sort 9 with seven fields is a stone along a step. `net`: 0 nobody walks there, 1 roadway, 2 walk, 3 grass. A piece lower than one metre is a hole in the sheet of earth under all of it.
- `trees`: seven numbers each: x, z, sort (`data/city/make/stands.py`: `KIND`), height, throw, from, to.
- `rows`: `[thing, x, height, z, angle, size, tone, from, to]`: lamps, benches, bins, luggage, cyclos (`khu/vat.js`, `khu/ga/vat.js` build them).
- `folk`: `[who or what, x, z, the way it looks, height, when (1 morning, 2 late afternoon, 4 evening), from, to]`; `walks`: lines people stroll along; `stalls`: `[car or not, x, z, angle, when, from, to]`.
- `nha`, `lot`: outlines of the buildings one knows the place by, and the plots the city clears for them; `lines`: fences, tracks, parapets, gates, the street that came in 2018 (`truc` its middle, `dat` its ground: `noWay` until then), the slope round the lake (`ke`: pairs of corners, on the walk's edge and in the water), the joints of the concrete roads (`khe`), the green frames (`khung`), the low hedge (`hangrao`), the stage (`sankhau`), where a line of rails lies level in a roadway (`over`: `[[from which day, [[which line, [[from …, to …], …]], …]], …]`, metres along it at the four edges of its bed and its rails; `von`: where the station's track ends, on the far side of Khâm Thiên); `coaches`, `at`: what stands on the station's tracks.

A year is a decimal number: 2009.45 is the middle of June 2009.
