# The streets of Hà Nội: how they are made

The page draws the city out of numbers: footprints, heights, streets, walls, trees, in squares of 200 m (`world/ha-noi/city/sq/`, 4 x 4 of
them a file). `engine/city/work.js` makes houses of them in a Worker, by the rules in `places/ha-noi/rules.js` and the habits of single
streets in `rows.js`, from the parts of a kit (`kit.*`); `street.js` sets out what stands on the pavements, `traffic.js` what goes by. The
scripts in `make/` write the numbers and the kit. They ran in `/home/claude/hn/make` beside the estate's own
(`places/van-bao-507/data/make`: `kit.py`, `mats.py`, `glowpack.py`, the path tracer in `data/rt`); the paths in them say so.

## What it rests on

| what | from | leave to use |
|---|---|---|
| streets, alleys, names, water, parks, crossings, lights, bus stops, single trees | OpenStreetMap, 20.950-21.100 N, 105.740-105.890 E, December 2026 (`base.py`) | © OpenStreetMap contributors, ODbL |
| footprints of 424,351 houses | Overture Maps 2026-12: Google Open Buildings, Microsoft ML Buildings, OpenStreetMap | CC BY 4.0, ODbL, ODbL |
| how high everything stood in the middle of 2016, every 2 m (up to 99 m) | Google Open Buildings 2.5D Temporal | CC BY 4.0 |
| what of it stood in **June 2013** | read by eye and rule off a picture from the air of 13/6/2013 (Pléiades, 0.5 m, Esri Wayback release 15084), where it does not reach off those of 3/11/2013 and 21/1/2014; kept here as numbers and words, no picture is in the repo | - |

The city stands as of June 2013. The map and the heights are later; these files, each row with its `src` and whether it is `sure`, lay that month over them:

| file | what | how sure |
|---|---|---|
| `then/years.json` | 610 houses of 2016: 424 not there yet, 179 being built (as high as they had come), 7 lower; all 1,104 buildings of 48 m and more were looked at one by one | 564 sure, most of the rest reckoned back from a picture 5 to 7 months later |
| `then/towers.json` | 247 towers with heights of their own (77 rise over the 99 m the heights end at) | 146 sure; a measured one is good to 5 m |
| `then/gone.json` | 18 that have been pulled down since: the exhibition grounds at 148 Giảng Võ, the distillery in Lò Đúc | outlines measured, some heights guessed |
| `then/roads13.json` | 59 streets, bridges and flyovers: 43 not there yet, 5 building sites, 9 narrower, the two old lines of Phố Kim Mã with the belt of trees between them | 40 sure; 4 rest on the map's date of opening alone |
| `then/species.json`, `then/canopy.json` | which tree a street has (79 streets); how much of each street lay under crowns that June (927 streets) | the kinds are mostly general knowledge, the shade is measured |

Not looked at: small houses under 48 m that were rebuilt between 2013 and 2016 (they stand as in 2016).

Ten streets are not guessed but read off photographs, front by front, and change with the year (`drawn/README.md`); the five round his home and Phan Đình Phùng with their ground, kerbs, trees, poles and signs too: the pattern for the next. `make/panos.py` puts all-round pictures whose places are noted badly where they really stood, and lays a street out from them. Landmarks are buildings of their own (`moc/README.md`).

## In what order

```
years.py       # June 2013 laid over the heights of 2016
houses.py      # footprints + heights
roads.py       # the map's ways → smooth middle lines with widths and kinds, June 2013's streets, the alleys one may walk into
fill.py        # houses the heights show and no footprint has;   gone.py  those pulled down since
clear.py       # an alley one may walk into runs free (the map's line of it often lies over a house's outline)
fronts.py      # what stands along every way, on both sides, every metre
lots.py        # rows cut into the narrow lots they are, each with its height; which side looks on a street, an alley, a neighbour; what kind of house
seen.py        # which houses show from any street at all (c/seen.c)
tiles.py ../cityall -7600,-7600,7600,7600     # the squares: ground, houses, walls (walls.py), ways, trees and poles (stands.py)
pack.py ../cityall ../cityfull                # the same, written small (10 cm; steps from corner to corner)
far.py         # the city beyond the squares: a roofscape of 50 m, towers, tower cranes → kit/far.bin
names.py       # every street and alley by its name and where one is put down in it → kit/names.json
st_all.py      # what stands on the pavements for these very squares: signs.py, st_*.py → street.*   (again whenever the squares change)
heights.py     # how high the ground lies → world/ha-noi/city/relief.bin: streets as they were levelled (heights/streets.json), dykes, lakes, plots (plots.mjs), lanes, and between them as smooth a ground as goes through; a minute and a half   (needs the squares, world/city/drawn.json, drawn/middles.json, the ground of drawn/giang-vo.txt; again when a building's ring changes or the written streets are laid anew)
asphalt.mjs    # what lies where on the finished page: roadway, lane, walk, water   (heights.py runs it)
relief.py      # part of it: how deep the lower road of Kim Mã lies under the upper one, the wall between them, the court before the old flats   (heights.py runs it)
kerbside.py    # in the squares themselves (sq/*.bin): beside every roadway a walk of 1.2 m at least, and no house, pole, tree or fence on it   (again whenever the squares change, some six minutes; `--near`, one minute: after a roadway in drawn/ changed; `--single`, one minute and a half: what taper.py and apart.py do only: kerbs without teeth, trunks and posts clear of each other and of the alleys, a big trunk as far in from its kerb as its foot is wide, fences that end at a roadway and before the railway). After it `../khu/refresh.py`: the quarters carry a copy of the ground of every square they touch
taper.py       # part of it: the roadway gives way to a house that is known by itself; slivers of kerb left lying in a roadway go, thin cuts of asphalt in a walk are filled; where the map goes from a broad piece of street to a narrow one, the kerb runs over in a slant instead of a step
apart.py       # part of it: no trunk or pole in another (one tree told twice: the lower one goes), none in the way of an alley where it crosses the walk, each steel lamp's arm out over the roadway
drawn.py       # the fronts of drawn/*.txt into the squares, and what they stand in place of → world/ha-noi/city/drawn.json (squares.mjs reads the squares for it)   (again whenever the squares change)
setdown.mjs    # drawn.py runs it at its end: parked motorbikes and cars, trees, poles and small things of the written streets, each looked at on the ground as the page has it in every year it is there, and set where it stands well: not out on the roadway, not astride a kerb, not in a house, not in another, not in the way of an alley, a trunk not with its foot over the kerb; a steel lamp whose arm hung over the walk goes up to its kerb (`--as-written`: drawn.py without it)
atlas_feet.mjs # the spots of the atlas's places tried on the squares and moved to where one may stand; atlas_in.py: into atlas/atlas.json
seam.py ../cityall <the estate's files as traced> <place>/world    # the light the streets' lamps throw into the estate's own ground by night
seam_ngo.py ../cityall <alley 34's files as traced> <place>/world     # the same for the alleys to nhà 222C
halve.py <place>/world                         # then Vạn Bảo's stretch out of the estate's set `far`, as a set of its own, `pho`
sight.py <place>/world                         # last of all: what of the estate's sets, and which of the pieces made anew for other years, show from every three metres of ground, by rays → sight-table.js (it asks the site where one may walk and what was made by itself: sight_ground.mjs)
```

After a change to the streets in `drawn/`: `drawn.py`, and if a roadway was moved `kerbside.py --near` and `drawn.py` once more (each reads what the other wrote). Then **`node places/ha-noi/checks-ground.mjs`** (from the module's folder, no build needed, some five minutes; `first` for the written streets
alone, `MOST=60` to be told more places): it looks at the whole city from straight above, every year from 2000 to 2018 where streets are written down, and names whatever stands in a roadway, every house out on one, every way that runs over a walk, every roadway that ends against bare earth, every motorbike and car left standing out in a roadway, astride a kerb or in a house, every trunk and post in a house that has room beside it. Nothing is to
be merged that it names: until 30/12/2026 only what somebody had happened to see was mended, and 163 posts, trees, signs and walls stood in the roadways of the written streets, 65 km of house fronts out on the asphalt of the others, 120 km of roadway ended against bare earth. `node tools/city-ground.mjs 2011-06-09 x,z …` says what lies at a spot.
And then, with the build, **`node places/ha-noi/checks-above.mjs`**, for the numbers do not know everything: it looks at the page itself. Whoever sets something out on a square gets the same answer in the page and in the check (`engine/city/handed.js`: the list of what is handed on), and what reaches over a
square's edge is asked of the neighbour's ground (`engine/city/work.js`: roadsOf): on both the checks once said that all was well when it was not. `kerbside.py` also turns pieces of roadway that hang together with no street into walk (`taper.py`: stray), and lays by hand what no step can know (`BYHAND`, `WALKED`).

`run.sh` is the whole of it but the last seven, `after.sh` those and the way into the repo's tree. A run takes some 40 minutes on two cores. `mend.sh <box of squares> <a wider box>` makes a few squares
again after a change to the streets there (`pack.py --mend` puts them in the place of the old ones); `after.sh` has to follow it too. The kit is made apart and seldom:
`kitbake.py` (every part's picture from straight before it, and its shapes with their light; the parts are in `mods.py`), `kitadd.py` (the same for named parts only, laid behind what the kit has or in place of parts of the same name: half a minute instead of the whole; `--see`: pictures of them alone), `boards.py`, `skins.py`, `groundtex.py` (and `groundmore.py`: one more row of grounds under its sheet), `groundstreet.py` (the grounds of streets read off pictures: their pavings, kerbs, gutters, lawns, a wall of rubble), `bikes.py`;
the trees in `trees/`: `foliage.py` (leaves, flowers, a frond, drawn on one sheet), then `trees.py` (the kinds, their shapes by `shape.py`, their pictures from the side), a quarter of a minute for both; what they write goes to `world/city/`. Their barks, a picture a kind, are drawn by `barks.py`.
The numbers of the kinds stand in the squares and in the plants' files of buildings: a new kind goes to the end;
what stands and is planted on the streets is in `st_kit.py` (lamps, railings, the pits trees stand in, the clipped rounds of Liễu Giai, the pigeons of Kim Mã), which `st_all.py` runs. `sleeves.py` marks in the finished shapes of people which arms and shins are bare, for the winter (`after.sh` runs it).
`frame.py` turns latitude and longitude into the region's metres and back (`ll2f`, `f2ll`). `topview.py`, `see_fronts.py`, `see_squares.py` draw what the scripts hold from straight above:
the map, what fronts.py met, the squares as tiles.py left them.

What the scripts read and the repo does not have: the map, footprints and heights as fetched (open data, 300 MB), and `points.json`, a list of places that `roads.py` leads alleys to outside the
estate's own quarter; nothing of it is written into the squares but which alleys are open.

## What the scripts guess

- **Which face a house has.** The map gives an outline and a height, no picture. A kind (`lots.py`: tube house, block of flats, office, school or office
  of state, shed, tower, old quarter, temple, one going up, a hall) comes from size, height, the ground it stands on and the map's own words; its face, paint and shop
  are thrown like dice by `rules.js`, the same every time. A street of its own habits has a row in `rows.js`, with what says so: a few rest on a picture, most on what the city knows the street for.
- **Lights.** An arm holds them out over the lanes only where the roadway is wider than eight metres or one half of a street with a belt in its middle; on a narrower one they hang on their post (`engine/city/street.js`), as on Quán Thánh in 9/2014.
- **Lots.** A footprint that spans several houses is cut into lots of 3.7 to 4.7 m along its street, each as high as the net of heights has it there.
- **Trees.** How many stand along a street follows the shade it had; which kind, `stands.py: KIND` and `species.json`; where each one stands is a throw of the dice. How wide one grows is told by the walls about it, for these and for those written down by hand: toward a house that is higher than where
  its leaves begin it is up to five twelfths narrower than one that stands free. Sấu, hoa sữa, sao đen, bàng, bằng lăng stay slender all round then; phượng, muồng, xà cừ, đa throw their boughs out over the roadway instead (`engine/city/work.js`: roomFor, `trees.js`: roomy), as they do in every picture of the narrow streets.
- **Walls** (`walls.py`) close a pavement where the map has a school, an office of state, a yard or nothing at all: there is hardly an open plot in this city. Which kind of wall is a guess.
- **On the pavements** crossings, lights and stops are the map's of 2026 (the stops of the later rapid bus are left out); which of them were there in June 2013 was not looked into. House numbers are the map's where it has any, counted on between them. Stalls,
  pots, parked motorbikes and people are dice.
- **Boards** say what is sold and nothing else: no shop's name, no telephone.
- **The years before 2008.** The numbers are those of 2013. When an earlier day is asked for, a share of the boards in every street is of the hand-painted kind (`boards.py`: `OLD`, `PUPIL`: photocopies, books to rent, games by the hour, internet, a tailor's, bread), and in the same share of bays what is a printed sheet over a floor, or has the grey box of
  an air conditioner beside its window, is an older window with shutters or a small barred one: 85 % to 2003, 60 % to 2005, 30 % to 2007, then none. Which ones is each bay's own throw, the same every time; the shares are guessed. A house known by its day (`fronts.json`) keeps the board that is written for it; the streets of `drawn/` are aged like the rest, for what was read off them is of 2014 to 2018 (`engine/city/work.js`: `byHand`, `before`).

## How high the ground lies

On 30/12/2026 he asked how the slopes had been looked at, and said that all but Kim Mã were wrong. They had not been looked at: only Kim Mã between Núi Trúc and Liễu Giai had been measured, all the rest lay flat. Ba Đình and what borders on it was measured first, Hoàn Kiếm on 31/12/2026; the box reaches from the Tô Lịch to the Red River and from Yên Phụ to La Thành and Đại Cồ Việt (x -1800 to 5432, z -3200 to 2200), and at its rim the ground comes down to the flat again; the Red River alone runs on level 1.3 km farther north, for whoever stands on Long Biên bridge.

**What it was read from.** Every all-round picture that a car took says, beside its place, how high the camera stood, which way it looked and how it leaned. For some 58,900 of them, from thirteen drives between 2017 and 2026, only these numbers were looked at (none of the pictures, none of the lists is kept here). Each drive's heights differ from the others' by one constant, which their many crossings give; then two drives over one spot agree to 5 or 10 cm. How a car leaned tells the slope once more, by itself: over 790 stretches of 45 m the two say the same (ratio 1.03, 0.2° apart).
From them a height for every eight metres of street was solved for: as noted; as leaned; streets that cross lie as high as each other; a street does not bend sharply unless the pictures say so; the two roadways of one street are level with each other but where they are known not to be (Kim Mã between Núi Trúc and Liễu Giai, Giảng Võ, La Thành, Yên Phụ, Trần Nhật Duật, Trần Quang Khải, Trần Khánh Dư); the roads round one lake lie alike; in narrow streets between houses the noted heights may be off by a metre and more, slowly changing along the street (round Trúc Bạch and west of Ngọc Khánh lake they are, by three to four: the lakes beside them show it, and a public model of the ground says as the lakes do, so there neither heights nor leans were asked). `heights/streets.json` is what came out, metres over Kim Mã's upper road at Vạn Bảo; his home's street is 1.2 over that and is the page's zero.
Old papers say the same of what is high: the US Army's map of 1968 (L909, 1:12,500) draws Kim Mã west of Núi Trúc, La Thành, Hoàng Hoa Thám, Bưởi and Yên Phụ on embankments; Nhân Dân (special.nhandan.vn, on the city's gates) calls La Thành, Giảng Võ, Ngọc Hà and Hoàng Hoa Thám dykes that stood over the streets round them and were levelled much since.

| what | metres over his home's street |
|---|---|
| La Thành | +1.8 at Voi Phục, +5.2 before Ngọc Khánh lake, 0 to +0.2 at Nguyễn Chí Thanh, +3.2, +1.3 at Giảng Võ, +4.5, down to 0 at Ô Chợ Dừa; the ground fifty metres off 1 to 5 lower |
| Giảng Võ | -0.9 at Cát Linh, up to +2.7 in the middle; the eastern roadway 0.5 to 1.2 over the western one (0.5 to 1.1 where both were noted) |
| Hoàng Hoa Thám | +1.5 to +4.2 on its dyke; Thụy Khuê beside it -0.3 to -3.5 |
| Yên Phụ, Nghi Tàm | +2.4 to +4.5; Thanh Niên -3.1, climbing to +3.3 at its northern end |
| Ngọc Hà, the lane under Bưởi's dyke, Liễu Giai | down to -5.0, -3.6, -2.6 |
| Trần Nhật Duật, Trần Quang Khải, Trần Khánh Dư | two roadways at two heights: the one by the river +3.0, +2.8 to +1.9, +1.4 to +2.1; the one by the houses 1.2 to 2.1 lower (+1.9, +1.4 to 0, -0.4) |
| the ring and the bridge of Chương Dương | +7.0 and up to +9: over the streets, which run through under it at +1.5 |
| the old quarter | a hill to whoever comes from the lake: +5.8 to +6.1 at Hàng Vải, Thuốc Bắc and Hàng Gà, +5.7 where Hàng Gai, Hàng Bông and Hàng Trống meet, +4 at Hàng Đào and Hàng Ngang, +3 at Bát Đàn and Đường Thành, +2 at Hàng Chiếu; Phùng Hưng +3 to +4.8 |
| round Hồ Gươm | Lê Thái Tổ +2.6 at its head, -0.4 at the foot of Hàng Trống; Đinh Tiên Hoàng +1.4 at Hàng Gai, -0.6 before the city's committee; Tràng Tiền +0.1 to +1.1 |
| the French streets | Lý Thường Kiệt and Trần Hưng Đạo -1.7 to -2 by the station, Hàm Long and Lò Đúc up to +4.3 |

**How sure.** Beside a noted spot 10 to 20 cm; from one end of the district to the other up to a metre. Of the 89 km of streets in and round Ba Đình (lanes not counted) three quarters lie within twelve metres of a noted spot, in Hoàn Kiếm of the wider ones 70 to 87 in a hundred; the rest is drawn through between them. **The old quarter's height as a whole is less sure than its shape**: every drive notes the same, but between tall houses all may be off alike; a public model of the ground (30 m wide, houses taken off by reckoning) has it within half a metre of the notes on the average, the lake's streets too, single streets up to two metres from them. `checks-heights.mjs` holds the page to 173 spots where three drives and more agree (`heights/noted.json`): half of them lie within 5 cm. It also looks at every square metre of roadway that the page lays, not along the streets' lines alone: following only those, a step of a metre on Kim Mã by Núi Trúc had been missed (31/12/2026), and Kim Mã's whole northern half beside Thủ Lệ, which the map has no line for and which ran down to the lake.

**How it is laid.** A roadway is as high all across as its line was noted, however wide the page lays it; its walks and dividers lie level with it, and what falls to a lake, a lane or a lower street falls behind them. A lake begins at its shore. Open asphalt where two streets meet is no steeper than one in eight.

**Guessed.** The ground away from the streets: as smooth as goes through what is known; lanes, and small streets that nobody levelled, one in eight at the most (in lanes between tall houses the noted heights are off by metres, up to seven round Đào Tấn, so of them only three wide ones were taken: ngõ 279 and 260 Đội Cấn, ngõ Hàng Cháo). The flanks of the dykes: one in five, down to the ground beside them (houses hide them). La Thành between s 190 and 520, where no car drove. Lakes: the level of the lowest street round them, West Lake and Trúc Bạch half a metre to a metre under their walks, Hồ Gươm 0.2 under the lowest of Đinh Tiên Hoàng. The Red River 5.5 below his home's street, as it lies for most of the year: between the dry months and the high water of August it moves by five metres and more.

**Earlier years.** The heights are those of 2017 to 2026. Two places are put back to what they were: at Văn Cao the dyke of Hoàng Hoa Thám runs whole and the street climbs up to it (the bridge and the cutting came in 2012 and 2013; the page shows the dyke in every year); La Thành and its crossing with Nguyễn Chí Thanh are as before the works of 2024 and after. That the dykes were higher still before the nineties is said, by how much is not.

**Bưởi as it was.** What the cars drove there from 2016 on is the ring road: two roads with a wall between them, and ramps. The page's city stands as it did in June 2013, when there was the old street on the dyke of the Tô Lịch, a wooded bank and a lane by the river (`drawn/README.md`): the old street has the heights of the roadway that was laid beside it later, but between its crossing with Hoàng Hoa Thám and s 640, where only a ramp was driven: there they are guessed.

**What it costs.** A piece of ground is halved until no edge of it leaves its true height by more than two centimetres (`engine/city/work.js`, NICE). Within 620 m of Cầu Gỗ the ground takes 463,000 triangles so, on the flat 145,000; at 1.2 cm it had been 694,000. What lies on something else (kerbstones, lines, dust) is drawn as much nearer to the eye (`engine/city/city.js`, `over`), or the ground would show through it.

**A house keeps its face.** What shows of it only because the ground falls away beside it draws lots of its own (`engine/city/work.js`, plan and asWritten): before that, roofs, lit windows and boards were others after each time the ground was measured anew. `checks-heights.mjs` compares 58,000 bays and 27,000 roofs on the hill with the same on the flat.

**What was made for the flat.** The quarters that were laid out by hand (the station, Thống Nhất park: `places/ha-noi/khu`) lie on one level, both at -1.97 (Lê Duẩn lies at -1.85 before the station and at -2.10 by the park; one track runs through both), and are lifted as one piece (`engine/city/quarter.js`); streets come up or down to that in fifty metres. So do the temple of Ngọc Sơn with its bridge and gate (+0.2) and the square before Lý Thái Tổ's statue (-0.3). What lines Hồ Gươm for a mile, its walks, lawns, benches, lamps and those who stroll there, is one file each: they carry `drape: true`, and every corner of them goes up and down with the ground (`engine/city/drape.js`).

**Where a wall stands between two heights** the ground breaks off: Kim Mã over its lower road, the dyke road's two roadways, Yên Phụ over the lane at its foot. The wall's line is the text's (`step …` in `drawn/`), and the ground is told twice there, for its upper and for its lower side (`make/heights.py`, `engine/city/heights.js`); where a way leads through, it is a slope. What hangs over the streets (the ring, the two bridges, the railway's viaduct, the flood wall, the footbridges) is built apart: `places/ha-noi/song-hong`, `buildings/cau-bo-hanh.js`.

**Not done.** South of La Thành and Đại Cồ Việt the city is flat as before.
