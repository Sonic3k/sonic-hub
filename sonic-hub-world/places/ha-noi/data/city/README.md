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
relief.py      # how deep the lower road of Kim Mã lies and how Vạn Bảo climbs from it → world/ha-noi/city/relief.bin; everywhere else the ground is flat   (needs nothing but drawn/middles.json)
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
