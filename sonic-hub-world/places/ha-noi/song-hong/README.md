# By the Red River

What stands over the dyke road, the river and the old quarter's western edge, built in the page from lines that were traced (31/12/2026). `index.js` is the list; it goes into `buildings/index.js`. Each is a building without a plot of its own (`level: 0`: its heights are told over his home's ground, not over what lies under it; `engine/city/building.js`).

| file | what |
|---|---|
| `lines.js` | every line, in the region's metres; written by scripts from what was traced off the picture from the air of 13/6/2013, laid straight along the dyke road, Yên Phụ and the railway |
| `kit.js` | what bridges are put together from, on the heap of `engine/city/stuff.js`: strips of roadway in the air, parapets, railings, columns, bars of steel; and `shade()`, the shadow of what hangs over a street (the city's light knows only houses and trees) |
| `chuong-duong.js` | the ring over the dyke road (+7.0), its four ramps, the bridge: 130 m of concrete, eleven spans of steel |
| `long-bien.js` | Long Biên bridge: the trusses of 1902 that still stand, the low girders between them, a lane and a footway outside either; two ramps. One can walk over it |
| `cau-can.js` | the viaduct that carries its railway on: arches of stone along Gầm Cầu and Phùng Hưng, bridges of steel over five streets, down to Trần Phú |
| `tuong.js` | the flood wall from Thanh Niên to Trần Khánh Dư: grey concrete, since 2009 and 2010 under a mosaic; in two steps with a hedge between them along Yên Phụ and Trần Khánh Dư |

The two footbridges over Giảng Võ (`buildings/cau-bo-hanh.js`) are made from the same kit.

**Seen**: where all of it runs, how wide it is, where piers, columns, gates and crossings are (the air, 13/6/2013); how it looks (all-round pictures that others took and put on the map, 2014 to 2024; looked at, not kept). **Noted**: how high the ring and Chương Dương bridge lie (by the cars that drove them). **Guessed**: how high Long Biên and the railway lie (so that what goes under them has the room the pictures show: 4.8 m over the dyke road, 3 to 3.9 m over the old quarter's streets), the height of the trusses, how the middle of Long Biên looks, the wall's height from place to place, in which year which length of it was tiled. **Made up**: the mosaic's pattern. It is of the kinds of thing that are on the wall (ribbons, flowers, waves, scales, brocade), none of its pictures.

**The ground under it** is written down with the streets (`data/city/drawn`: `tran-nhat-duat`, `tran-quang-khai`, `tran-khanh-du`, `tuong-yen-phu`, `yen-phu`, `cau-can`, `duoi-cau-long-bien`, `duoi-cau-chuong-duong`), the wall between the dyke road's two roadways too (`step … cement`).

**The river itself.** The map was fetched along the streets, so the middle of the river was missing, and what was there wore a lake's green. Now (`places/ha-noi/rules.js`) `river` says between which dykes the water is the Red River's (red-brown with silt, greyer in the dry months: `engine/city/city.js`), `open` names the squares of 200 m out there that the map has not, water or fields, sorted by eye over the picture from the air of 13/6/2013 (the West Lake's middle too), and `fields` is the island between the two arms, under grass. Two sheets of the same water have no bank between them (`engine/city/work.js`). It lies 5.5 m under his home's street, level as far as one sees from Long Biên bridge (`data/city/make/heights.py`, NORTH). **Guessed**: its level; its colour in winter; that the island is all grass (it has plots of maize, bananas and trees along its shores); the bar that lay upstream of the bridge in June 2013 is left out, for it moves from year to year.

**How it is asked.** `solids` (what stops him), `walk` (where he may stand), `feet` (what stands on a street, every column of it: what is not named there nobody looks at) and `hangs` (what hangs over one) are asked before the ground's heights have come: what they reckon from it goes through `kept` or `once` (`kit.js`), which keep an answer only once the heights are there. The flood wall let him walk through for want of that. `walk.over` with a `floor` that says null to whoever is under it: he is in the street, not on the bridge.

After any change here, or of the ground's heights: `node places/ha-noi/checks-song-hong.mjs` (its first half, `ground`, needs no build): nothing of it stands in a roadway, there is room under it, no bank runs through the river beside the bridges, he climbs the footbridges and Long Biên, goes along under them, and the walls hold him. From above (`checks-above.mjs`) what `hangs` tells is taken as right where it is.

**Not done**: the railway from Trần Phú to the station, trains on any of it, the bus interchange before Long Biên bridge, what lies on the island in the river.
