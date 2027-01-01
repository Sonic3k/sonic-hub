# sonic-hub-world — Nơi chốn

The places of a life — a home, a school, the streets around the house, a homestay — each rebuilt in 3D to walk
through, in the years it was lived in. One site of its own, like Huyền học and Bóng đá: Sonic Hub's Portal page
points here, and each place points back into the hub (the computer and the phone of the moment it is showing).

```
sonic-hub-world/
  engine/                what every place shares
    app.js               runs a place: renderer, walking, the bright dots, the frame loop
    kit.js  tex.js       geometry builder (merged per material) and drawn textures / materials
    walls.js  furn.js    walls with openings, doors, windows, bars · furniture
    light.js             sky, sun, lamps, the hours of a day
    look.js              another way of drawing the same place (for now: as an animated film would)
    nav.js               touch stick, drag to look, tap to walk, keys, collision, the tour's camera path
    ui.js  page.html     the slips over the picture (year, hour, rooms, cards) and the page they sit in
    eras.js  hub.js      the hub's eras (paper and ink by year) · the hub's address and how it names a moment
    sound.js
    rooms.js  glow.js    a place made beforehand room by room, in phases (nha-ba-ngoai, cung-thieu-nhi, kem-trang-tien) · the reader of such shapes and their light
    ground.js            what time and weather did to the ground, the roofs and the old stone of such a place
    room.js  dates.js    a room of his shown by date: the kinds of his things, lamps, blinds, keys (anza-20606, gardena-2112) · which rows a date has
    cell.js  relief.js   a room whose walls stop light, with soft shadows and an air of its own · small relief as slopes: a rolled wall, a sheet's creases, a board's grain (the same two rooms)
  places/
    van-bao-507/         flat 507, the family home at 32 Vạn Bảo, 2005–2013 (the first place; also entered from the world of the estate)
    ha-noi/              the housing estate at 32 Vạn Bảo as a world walked on foot: gallery, stair, yard, lane, and the streets of the city round it, as of June 2013; Hồ Gươm and its streets, Văn Miếu and what is round it from 2000 to 2018, four more streets year by year, 2000–2017
    phan-dinh-phung/     the Phan Đình Phùng high school, 2005–2012: yard, the bicycles' yard, arcade, stairs, corridor, room 14 (entered from the world of Hà Nội, by its gate on Cửa Bắc)
    fpt-detech/          the FPT University at toà nhà Detech from inside, 2008–2012: hall, corridor, classrooms, canteen (also entered from the world of Hà Nội)
    nha-ba-ngoai/        the grandmother's house behind the shops on Cầu Gỗ, 1993–2018 (entered from the street)
    cung-thieu-nhi/      in the Children's Palace: the stair, the corridor, a drawing room, a room for table tennis, 1999–2014 (entered from its terrace)
    kem-trang-tien/      the ice-cream hall at 35 Tràng Tiền, 2008–2018 (entered from the street)
    nang-huong/          the family's next home, a flat in tower CT1 of Nàng Hương, 583 Nguyễn Trãi, at six times from 2013 to 2023 (entered from the Hà Nội world: down the lane, through the court, up by the lift)
    esa-el-segundo-2015/ his studio at Extended Stay America, El Segundo, onsite 8–9/2015, and the streets around it
    anza-20606/          his flat, number 19 at 20606 Anza Ave, Torrance, 2019–2022 (also entered from the South Bay world)
    gardena-2112/        his room at 2112 W 157th St, Gardena, 30/3–29/12/2022: that room only (also entered from the South Bay world)
    seven-leaves-torrance/  the seating room of a tea café in Torrance, July 2020 and May 2021 (only its inside for now: reached by its own page)
    manhattan-village/   the hall of a shopping mall in Manhattan Beach, the afternoon of 18/9/2022 (only its inside for now)
    point-vicente/       the bluff where he watched the lighthouse, Rancho Palos Verdes, 28/12/2019 and 3/7/2021: out of doors, a page of its own
    golden-cove/         the lawn on the cliff where he watched the sun go down, Rancho Palos Verdes, 28/12/2019, 16:29 to 16:50: out of doors, a page of its own
    esplanade/           the beach at Redondo Beach from the bank over it, at sundown on 28/9/2019 and on 29/10/2022: the walk, the stairs, the sand: out of doors, a page of its own
    redondo-pier/        the pier at Redondo Beach at sundown on 31/7/2021 and the sand beside it on 15/7/2022: the decks, the row of houses, the harbour's mouth: out of doors, a page of its own
    hawthorne-344/       Hawthorne Boulevard at Carson Street, Torrance, on 30/8/2015: the stop where he waited for bus 344 at 18:32, and the next crossing at sundown, 19:13: out of doors, a page of its own
    manhattan-beach-15th/ 15th Street, Manhattan Beach, on the afternoon of 6/10/2019: the street closed for the town's fair, six wooden-bodied cars of the nineteen-forties with their backs to the kerb: out of doors, a page of its own
    emerald-park/        Emerald Street by the park, Torrance, on 14/12/2022, 22:38: he sits at the wheel of his parked car, the dials lit: a seat out of doors by night, a page of its own
    chua-phat-to/        the forecourt of the temple on Orange Avenue, Long Beach, on the first day of Tết, 1/2/2022, at 16:35 and at 17:43: the tables of candles, the bodhi tree with its lanterns, the side yard's stalls: out of doors, a page of its own; shapes and light made beforehand
    getty-villa/         the long garden of the Getty Villa on Sunday 23/8/2015, at 10:34 and at 12:19, its pool dry that summer: hedges, arbours, bronzes, the two painted walks, the house's porch, the walk and terrace at its foot: out of doors, a page of its own; shapes and light made beforehand
    griffith-observatory/ the hill of the observatory at Los Angeles on Saturday 19/9/2015, at 11:53 and at 13:36: the look-out, the lawns, the terraces, the stairs round the two small domes, the roof; the letters on the hill, the town in its haze: out of doors, a page of its own; shapes and light made beforehand
    veterans-park/       the park over the beach at Redondo Beach on Sunday 22/8/2021, at 18:13 and at 19:02, the sun going down in smoke: the lawn, two rows of tall palms, the old fig behind the library, the pruned tree, the railing over the sea: out of doors, a page of its own; shapes and light made beforehand
    lax-terminal-6/      Los Angeles airport, the lower level before Terminal 6, on 30/3/2022, 22:31: he sits at the wheel in the queue of cars, under the edge of the upper roadway: a seat out of doors by night, a page of its own
    torrance-july4/      the car park by the Torrance Civic Center on 4/7/2021: blankets at its edge at 20:29, the lamps at 20:41, the fireworks behind the palm at 21:18, a page of its own
    columbia-park/       Columbia Park, Torrance, on two days: the lawn under the pines and the community garden at sundown on 13/2/2022, the barbecue by the car park on 27/3/2022: out of doors (also entered from the South Bay world)
    doris-way/           Avenue H and Doris Way on Halloween, 31/10/2021, 19:56 to 20:15: the houses with their lights, pumpkins and skeletons, by night: out of doors, a page of its own
    long-beach/          the waterfront at Shoreline Aquatic Park, Long Beach, by night: New Year's night 2020 with its fireworks, and the evening of 12/9/2015: out of doors, a page of its own
    phuoc-loc-tho/       the forecourt of Phước Lộc Thọ, Westminster: the car park on 29/8/2015, the flower market of 30/1/2022, a page of its own
    main-street-garden-grove/  a block of Main Street, Garden Grove, by night: the terrace of 9/10/2021, the lit trees of 5/12/2021, the old cars of 23/12/2022: out of doors, a page of its own
    sushi-sumo-gardena/  one seat at a conveyor sushi counter in Gardena, the evening of 16/4/2022: he looks round, the belt runs (only its inside; a seat: `still`)
    triple-t-gardena/    one seat in a tea house and restaurant in Gardena, the afternoon of 14/1/2022, and the spot in the car park its front was taken from (only its inside; a seat: `still`)
    tea-station-gardena/ · tofu-village-gardena/ · kyodong-gardena/ · shin-sen-gumi-yakitori/ · shin-sen-gumi-gardena/ · lees-tofu-gardena/ · black-angus-torrance/ · momo-paradise-torrance/
                         a seat each at the tables he ate at, 2019–2022 (`still`); rb-tea-gardena/ · gong-cha-gardena/  two tea shops he walks in; black-angus-hall/  the hall he waited in: see "insides of the places he ate at"
  site/                  the list of places (index.html), favicon
  tools/                 photographs and checks, through headless Chrome
  build.mjs
  Dockerfile  Caddyfile  how Railway builds dist/ and serves it
```

## Addresses

| address | what |
|---|---|
| `/` | the list: the atlas's regions and, under each, its places (one card a place: its times, what it was, how far it is built, *Tới đó*, *Vào thẳng* — both at a full moment: the place's usual date, its inside's first day or else the first day of its longest time) |
| `/places/<id>` | a place. `?at=2007-06-15T18:05` opens it on that year and hour (the hub's own way of naming a moment, as on `/pc?at=`); `#<room>` opens it in that room; `?look=hoat-hinh` opens it drawn that way (see Looks). Its *Ra vùng* carries a full moment: that year at the place's first day in it |
| `/places/<region>?at=<moment>&to=<place>[&spot=<spot>][&by=foot\|car]` | a region (a world) at that moment, standing at that place of the atlas (beside the car when a car is his on that date and `by` is not `foot`). `?at=` alone is the region's start route at that date (on foot at the first place of that date when the route's place is not of it or no car is his then); nothing is the region's `start` date |
| `/places/<region>?at=<moment>&cho=<x>,<z>[,<heading>]` | … standing at a spot of the ground that is no place's own (metres of the region, the way he looks in degrees): a street looked at for its own sake |
| `/places/<region>?at=<moment>&from=<place>` | from a place outside the region's ground (atlas `far`): at the wheel and on the move where the ground begins, on the way to the home of that date (without a car that date: as `?at=` alone) |
| `/places.json` | the list as data (served with CORS): `sonic-hub-web`'s Portal reads it to show what is inside; `atlas.regions[].years` there is derived |

`?at=` is read in full. It is Vietnam's wall-clock, as Sonic Hub writes it; the world reads it on the region's own clock
(`meta.tz`, hours off Vietnam: −14 for South Bay), so `?at=2019-04-10T08:00` is **9/4/2019, 18:00 in El Segundo** — the
session's date (`window.__world.when()` → `"2019-04-09"`) is the region's own day, because the atlas's times are his
days there. When the moment moves (a chip, *Tới lúc đó*, *Sang 3/2019 ở đó*), the address is rewritten with the new date
at the hour he has (the hour asked for while it holds, else the world's hour: sáng 9:00, chiều 18:00, tối 21:00 there).

## Atlas

The 3D world is for rebuilding memories, and a memory is a point on two axes: **a place and a date**. Not every
memory needs a scene: the organisation has to take anything that comes, by adding data, never a page or a piece of code
of its own. `atlas/atlas.json` is that data — one file, read by the build (the list page, `places.json`), by a world's
page (the panel *Đi đâu*), by a place's own page (its way back into its region) and, later, by the baker. A name, a
time, a door or a way of going is written there once and nowhere else (a site's plan that must know a door too is held
equal to it by the checks). The code knows kinds of things, never his particulars.

- **Region** (`vùng`): one stretch of outdoors streamed tile by tile — a world (South Bay). Its page is `/places/<page>`;
  a region without outdoors yet has `page: null`, its places are reached through their insides' own pages.
- **Place** (`nơi`): a named point in a region — a home, an office, a restaurant, a hotel. One entry.
- **Inside** (`sau cửa`): a place's interior, a scene of its own (an ordinary place, README "What a place is"), built
  only when he steps through its door, and given back when he steps out.
- **Moment** (`lúc`): one DATE for the whole session (see Addresses for how `?at=` is read). Everything in the atlas
  says from when to when it is there, and every question is asked of the date — which places are *of now*, which ways
  are his, which doors are there — so 4/2019 (the hotel, the Camry by a guess) and 10/2019 (Anza, the Camry for sure)
  are different moments. The year is derived from the date: it draws the scenes and the page's paper and ink, and the
  region's year chips are the coarse way to move.
- **Ways of going** (`ways`): whatever he went by — on foot, a car, later a motorbike, a bus, a ride in someone's car.
  Each is data with a `kind`; the engine has a **driver per kind** (today: the walker, `engine/world/foot.js`, for
  `foot`; `drive.js` with a model's body, `BODIES` in `app.js`, for `car`). A way whose kind has no driver yet is still
  his in the data: the panel lists it and says *chưa dựng cách đi này*, and nothing breaks. A baked route says which
  kind it is for (`kind`; a file without one is a car's) and is offered only when a way of that kind is his on the
  date; its button's verb comes from the kind (`VERB` in `engine/atlas.js`: `car` → *Lái tới*). Straight there
  (*Tới ngay*: the page fades and he stands at the place) never depends on any way. When the moment moves and the way
  he was using is not his then, he stands on foot where he is.
- **One panel, the same on every screen** (*Đi đâu*, `engine/world/panel.js`): *Quanh đây* (the places of now by
  distance; under *Lúc khác* the others, *Sang m/yyyy ở đó*: their nearest time's first day) · *Lúc khác* (the times of
  the place he is at, a row each — the one that holds marked *đang ở lúc này*, the others *Tới lúc đó*: that time's first
  day — then the years as chips, then one line per way that is his then) · *Vùng khác* · *Ký ức* (see Memories).

Dates: a date is `YYYY`, `YYYY-MM` or `YYYY-MM-DD`. A time `{ from, to }` **holds on a day** that is not before `from`'s
first day and not after `to`'s last day (`"2019-03"` … `"2019-09"` is 1/3/2019 to 30/9/2019). Moving by year
(`setYear(y)`) goes to the first day in that year on which the place he is at has a time; else the first day in it on
which any place of the region has one; else 1 July.

The fields (add one where the work needs it, and say so here):

| field | what |
|---|---|
| `regions[]` | `id`, `name`, `short`, `page` (the world's place id, or `null`), `start` (the date it opens on without `?at=`: `"2019-04"`). Its years are not listed: they are every year one of its places has a time in (`yearsOf`). `stands` `{ from, to, as }`: a city that stands whole whatever the date (Hà Nội, all of it as of `as`), seen from one year to another: one may go to any of its places on any of those dates (`openAt`), and the `times` of its places only say when he was there |
| `ways[]` | how he went: `id`, `kind` (`foot`, `car`; later `motorbike`, `bicycle`, `bus`, `ride`…), `name`, `say` (how a sentence names it), `model` (where it has a body: `camry`), `times` (`[{ from, to, regions: [region ids], guess? }]`; none: always his, as on foot). On a date, the ways whose time holds there (for that region) are his; `foot` always is |
| `places[]` | `id`, `region`, `name`, `short` (the panel's bold line and its header), `address`, `kind` (`nhà`, `chỗ làm`, `quán ăn`…), `level` (0 not built · 1 rough, tiles from the map only · 2 its outside built by hand · 3 with an inside), `site` (the world's site that builds it, or `null`) |
| `places[].times[]` | `from`, `to` (dates), `what` (what it was then, a few words), `guess` (what of it is guessed, in Vietnamese; shown small), `spot` (the spot one is taken to on those days, where it is not the first) |
| `places[].stages[]` | the states a place was built in, where it changes with the date: `from`, `to`, `what` (what stood then, in his language), `say` (its name where months are too coarse: `Tết 2011`), `at` (the day one is taken to, where that is not the first, and the state is called by it), `day` (that day without the name: the state keeps its years), `guess` (as for the times), `spot` (the id of the spot where he is put on such a day when none is asked for; none: the first). The panel lists them under *Lúc khác*, apart from his own times; on foot at such a place the page has them as a strip at its foot (`engine/world/years.js`: a tap, and he stands on the same spot in that year): a street's where he stands on that street, by its name; any other's within 150 m of its spots, 430 for a park, a lake, a square (`reach`: another distance); the region's years take them in |
| `places[].at`, `.street`, `.kerb_at`, `.dot`, `.note` | a place at level 1 with no spot: its point (`[lat, lon]`, as a map gives it) and the map's name of the street it is on, or a list of names, the first that has a kerb within `reach` metres (80 if not said) taken (`kerb_at`: the point the kerb is looked for from, where the place's own lies in the middle of a centre between two streets; `note`: why a place waits, in his language; `dot`: `[x, y, z]`, where the bright dot of its inside hangs, where that is no door: over his parked car); the bake finds its kerb spot (`world/<region>/places.json`, see Worlds: *From place to place*) and its routes |
| `places[].spots[]` | where one arrives: `id`, `name`, `foot: [x, z, heading, y]` (where he stands; `y`, the floor's height, only where it is not the ground's), `car: [x, z, heading, y]` (where the car stands, or `null`: then the place's first spot with a car is used), `address` (only where it is another than the place's: the line under the title says it when he was put there), `from`, `to` (only for one that was there in some years alone: a class-room of the old school; outside them the panel does not offer it, and an address that asks for it leads to the first), `guess`, `src` |
| `places[].afoot[]` | spots of the same shape, `car: null`, for a place whose first spot the bake finds (level 1 and 2: its kerb or its car park): they come after the baked ones, and the panel offers *Sang …* |
| `places[].inside[]` | `scene` (a place's id under `places/`), `name`, `from`, `to` (its door is there on the dates between), `door: [x, y, z]` (its bright dot), `out: [x, z, heading]` (where he stands coming out); `null` for a scene with no outdoors yet |
| `routes{}` | (the eleven routes made first, for the checks that hold their ends to their spots; the baker writes the same and more into `routes.json` for every route) per baked route: `from`, `to` (places), `spot` (which spot it ends at), `via` (the words he reads: `Inglewood Ave`), `kind` (optional; default `car`) — kept here until the baker writes the same into `routes.json` from the atlas |

Coordinates are the region's world metres (x east, z south, y up); a heading is degrees clockwise from north (a
route's `park.a` is `(heading − 90)` in radians). `engine/atlas.js` reads it all — every helper takes a date and,
optionally last, the atlas (so `tools/atlas-test.mjs` runs them on a made-up one, in Node): `holds`, `activeAt`,
`timeAt`, `nearestTime`, `timesOf`, `waysAt`, `wayOfKind`, `insideOpen`, `yearsOf`, `dayForYear`, `startOf`,
`momentFor`, `whenOf`/`atOf` (Sonic Hub's clock ↔ the region's day), and how a time, a date, a way and a level are said.

**To change this, edit that:**

| to change | edit |
|---|---|
| when a way was his (the Camry from another month; the guessed 3–9/2019) | its entry in `ways`: a `times` row (`from`, `to`, `regions`, `guess` while it is not certain) |
| a new way (a motorbike in Hà Nội, a bus, a ride) | a new entry in `ways` with its `kind` and `times`. A kind the engine already drives works at once; a new kind is listed and said *chưa dựng cách đi này* until its driver exists: then add the kind to `DRIVEN` and its verb to `VERB` (`engine/atlas.js`), the driver itself in `engine/world/` (for a body: its model in `BODIES`, `app.js`; for routes of that kind: `ROUTE_DRIVERS`), and routes of that kind from the baker (`kind` in `routes.json`) |
| when he was at a place | its `times` (a row per stay) |
| when a door is there | its inside's `from` / `to` |
| where and when a region opens | its `start` (a date); the start route is the region's `place.js` (`start.route`) |
| a place's years on the list and the chips | nothing: derived from its times |
| a new place at level 1 (rough: the map's own ground) | (2112 W 157th St is such an entry: it came in by changing its `level` from 0 to 1 and nothing else — its blocks are fetched and listed `# for gardena-2112` in blocks.txt, built only while it is at level 1; with it in, the 40 routes before it and every tile but the one at the old edge its street runs on across came out byte for byte the same) one entry in `places`: `id`, `region`, names, `kind`, `times`, `level: 1`, `at: [lat, lon]` and `street` (`guess` where the point is guessed) — no spot, no code. The bake gives it a kerb spot and its routes to and from every other place; if its point lies beyond the map's data, add the 1 km blocks round it and on the way to it (`fetch.py --add I,J`, then `# for <place id>` after each in blocks.txt: a block beyond the world's box is built only for a place at level 1 or more) |
| a place with a car park of its own (a plaza, a market) | a row in `lots` of `places/<region>/data/lots.json`: the aisle and the stall he stands the car in (its middle, one the tiles paint), where a person stands at the door, and the lot's own ways, any of whose mouths he may take. The bake then ends the drive in the aisle by the stall instead of at the kerb of the street (`world.py`: `lot_spot`), he gets out by the car with his face to the door, no parked car in the line from there to it (`clear_view`), and the place needs a walk zone round lot and door (`walkzones.json`, a `ring`). `aisles` there: ways the map gives no kind, seen with stalls along them |
| a named way between two places | an entry in `ways` of `places/<region>/data/driving.json`: `from`, `to` (place ids), `spot` (if the place has more than one), `via` (the words he reads), `stages` (names of `stage`, in order); it replaces the quickest streets for that pair |
| how a hand-built place's car leaves and arrives | its entry in `places` of `driving.json`: `leave` (`a`, `begin`, `head`, `gates`, `signals`, `stages`) and per spot `arrive` (`b`, `tail`, `park` or `kerb`, the words, `stages`); numbers a site's plan computes are pointed at (`@<plan>.json#<path>`, `@<rule>#<part>`), not copied |
| a place outside the ground (the lighthouse, Long Beach, Westminster) | in the atlas `far`: `point` [lat, lon] and `from`, the homes he set out from; in `driving.json` its `edge`: the stage by whose road the drive leaves the ground. The rest is by rule (`world.py`: `edge_point`): where that road crosses the ground's edge nearest the point; the drive there ends 800 m short of it, still moving, and the page changes to the scene; the drive back begins 120 m inside it, on the move, so past any light's crossing it would begin in or could not stop before (`EDGE_STOP`). Only for homes he lived in, with a car, on a day he was there |

- **Adding a place**: one entry in `places` with its times and a spot (the spot's numbers from what is built — a route's
  end, a site's plan — never by eye); or, at level 1, its point (`at`) and `street` and no spot: the bake finds its kerb.
  Level 0 is allowed with no spot: it is listed under *Chưa dựng*. A place built **only inside**, of which it is not yet said where it stands, has neither spot nor
  `at` (level 3, its `inside` with `door: null`, `out: null`; `far`: a place outside the baked ground, see the table): the panel's row and the list lead to the inside's own page (*Tới đó*, *Vào thẳng*). Once it has a point the
  bake gives it a kerb, and it is a place like the others; while its inside still has no `door`, the bake hangs the door's bright dot on the front of the building the point lies in, over against that
  kerb, over the parked cars' roofs where a car park lies between (`world/places.json` `door`: a guess, and the inside's `guess` says so), and the dot and *Vào …* open the inside's own page.
- **Adding a time**: one entry in its `times`. The panel's *Lúc khác* shows it as a row, the list page shows it.
- **Adding an inside**: build the scene as an ordinary place that keeps the contract of a place entered from a world
  (`views.cua`, a dot `ra-ngoai`, the world's three hours), list it in the region's `SCENES` (its `place.js`: which
  module builds which scene) and give it an entry in its place's `inside` with its door, its way out and its dates.
- **Adding a region**: an entry in `regions` (with `page: null` until a world is built for it), then its places.

The standards this follows, by name: **world partition / level streaming** (regions streamed tile by tile, insides
loaded only when entered); **worldspace and interior cells** (a region is a worldspace, an inside an interior cell
reached by a door); **map markers and fast travel** (the panel's places, *Tới ngay*); **data layers (phasing) for time**
(every place, inside and way says when it is there, asked of a date); **spawn points with addresses (deep links)**
(`?at=&to=&spot=`); **traversal modes as data with a controller per kind** (`ways`, `DRIVEN`).

### Memories

`atlas/memories.json`: which event, episode or album of Sonic Hub was at which built place, and when. `tools/memories.mjs` writes it from the hub (`NODE_USE_ENV_PROXY=1` behind a proxy; some
1,700 light reads, six minutes); it is never edited by hand: a correction is a row of `BY_HAND` there, with its reason. Run it again when a place is built, moves or gets pictures.

- **A memory is where its pictures were taken.** `by: 'photograph'`: one of them is a picture the place was built from (its `standpoints.js`, or `PICTURED` in the tool with the minute from its
  `EVIDENCE.md`). `by: 'position'`: at least three, and half of those with a position, lie within 100 m of the place in its own times; only positions the camera wrote count (`locationSource` null): one the hub worked out from the picture is a guess
  and is left out before anything is counted. `by: 'name'`: its own place name names the place itself (none
  does yet; a town is not a place). That a day falls in a place's times ties nothing: a home's times hold every day he lived there.
- **The clock.** `at` is Vietnam's, as everywhere; `tz` is what brings it to the place's own. A picture's date in the hub is the clock its camera showed: the telephone's is the place's own, the Canon
  of 2015 stood on Vietnam's (`hub: 14` in `PICTURED`).
- `of`: the same place and day are already told by that other row (an event before an episode, an episode before an album); the page shows each occasion once. `outside`: its day is not in the place's times.
- **Ids and dates only.** What a memory is called stays in the hub: the page asks for the events' titles when the tab *Ký ức* is opened; an episode or an album stands there under the place's name.

On the panel's tab *Ký ức* a tied memory has *Tới đó*: he stands at that place on that day, in that part of the day (`goAt`; in another region, or at a place whose inside is a page of its own, that page opens at the
moment). *Ngẫu nhiên* takes one of the region's tied memories; a region without any, one of its places and times.

## What a place is

A folder under `places/` with two files the build looks for, and whatever else it needs.

**`meta.js`** — data only (the build reads it in Node): `id` (the folder's name), `title`, `sub`, `kind`, `where`,
`years { from, to, start }` (leave out for a place of one moment), `hours [{ id, from, label, name, say }]`, `intro`,
`blurb`, `aria`, `plan` (its rooms as rectangles, drawn on its card), `tz` for a place abroad: the hours its clocks
stood from Vietnam's (Sonic Hub names moments on Vietnam's clock; `?at=` is then read on the place's own), and `phases` for a place that
looked otherwise from one stretch of days to the next: `[{ id, from, to, tick, label, name, say, hours?, why? }]`, days, oldest first, none left out
between them (`tick`: the few letters on its button; `hours`: the only hours it knows, with `why` said when another is asked for). A place opens on its first hour, or on the one `meta.opens` names (torrance-july4: the fireworks).

**`place.js`** — the default export:

```js
export default {
  meta,
  views: { 'bep': { name: 'Bếp', pose: [x, y, z, heading, pitch] }, … },   // the list of rooms; a key is also its #address
  start: 'phong-khach',
  bounds: { x0, x1, z0, z1 },                // how far the walker may go
  floor(x, z, y) → height,                   // optional: the floor under a walker standing about y (stairs, an upper storey)
  far, speed, tapRange,                      // optional: camera depth (m), walking pace (m/s), how far a tap may send him
  light: { sun, shadow, lamps, hours, outdoor? },  // see engine/light.js (an hour may bring its own sun: dir)
  tour: [{ p: [x, y, z], h, pitch, t, cut?, label? }, …],                   // optional
  lightOf(phase) → light,                    // optional: the lights of one of its phases, where they are not `light`
  card(id, { year, hour, phase, extra }) → { title, body } | null,         // what a bright dot opens
  notes: { title, body },                    // what is real and what is guessed — every place says so
  sayYear(year) → 'a few words',
  build({ scene, shared, ctx, renderer, phase }) → { setYear(y), setHour(id), touch(id), animate(dt, clock) },
};
```

`build` puts the place into the scene with a `Builder` (engine/kit.js) and registers what is solid. While it builds
it hands things back through `ctx`: `ctx.hot.push({ id, pos, r })` for a bright dot, `ctx.lampMat(colour, strength)`
for a shade that glows when the hour is lit, `ctx.spots` for places where something changes with the year. A dot handed
in may be moved or put away later: write `pos` (a new list) or `off` on it. Solids that come and go with the year stand in a
list of their own, `extra` on what `build` gives back: the place refills it, the walker reads it as it is.

Coordinates: metres; x east, z south, y up. A heading is in degrees clockwise from north.

**A place in phases** (`meta.phases`) is built for one of them at a time, and built anew, in a fade, when another is wanted: `build` is told which, everything else of it is the
same code (`avida-cebu-t2`: `phases.js` has where each thing stood in each). On its own page a button for each stands where other places have their years; the one he left it
in is remembered; `?at=<day>` opens the one that day is in. Entered from a world, the world's day says which (`engine/world/foot.js`), and the world's clock goes to an hour the phase knows. Give the atlas the same
stretches as the place's `times`, so that a day of each can be picked there.

**His two rooms by date** (`anza-20606`, `gardena-2112`) keep every thing's own days (`things.js`: `from`, `to`), and use the phases only as buttons: a stretch begins on the day twenty things or more came or
went (7 at Anza, 5 at Gardena), and is called by its days. `build` is told the stretch, and the room shows the moment in the address when it falls in it (`dayIn` in `place.js`), so the smaller changes inside a
stretch are there on their own days: 15 and 12 states in all. Behind a door of the world the same goes by the world's day. A new row that moves a big change moves the stretch: the rooms' checks say so.

**A place measured after it was drawn.** `new Builder(shared, survey)` takes a survey — `{ y(y), z(z), rigid }`, two
rising functions from the drawing's grid to the measured place — and puts everything laid down through it: furniture
built inside a frame (`push`) moves whole with the frame's origin, walls are mapped point by point (`b.shell = true`),
heights are squeezed. `b.real = true` switches it off for code already written in measured metres; `b.at(x, y, z)` and
`b.spot(x, y, z)` give real positions to hand back through `ctx`. Phở Huế Ơi is built this way (`places/pho-hue-oi/plan.js`);
a place drawn to measure needs none of it.

### Adding a place

1. `places/<id>/meta.js` and `place.js` (start from `van-bao-507`; `plan.js` first — every room, door and window as numbers).
2. `npm run build`, then look: `PLACE=<id> node tools/shot.mjs look 1280 720 "<view>;<view>"`.
3. Its own checks, if it has things to check, in `places/<id>/checks.mjs` (`npm test` runs them, and walks its tour for walls).

Nothing else changes: the list, `places.json` and the door on the hub's Portal pick it up from the build.

### The way out

A place's own page has the button *Đi đâu* too: its years, *Ra vùng* (its region's page at this place and this moment — from a place outside the region's ground
on his way in, at the wheel —, when the atlas puts it in a region with outdoors) and *Nơi chốn* (the list). A place may also have a door that leads on:
`gate: [x0, z0, x1, z1, heading, height]`, the strip of floor before it, and `onward({ year, hour })`, the address of the page
behind it. Walked at for a moment, faced, it opens (`engine/app.js`; van-bao-507 → the gallery in `ha-noi`).

## Worlds

A world is a stretch of country too wide to build at load (the first: `south-bay`, El Segundo for a kilometre round
one drive). Its `meta.js` says `engine: 'world'`; `engine/world/app.js` runs it and `engine/world/page.html` is its
page. The rules it keeps (the Project's `claude/chuan-dung-the-gioi-3d.md`): nothing wider than a house is built at
load, and what a frame may cost is checked.

- **Tiles.** The ground comes 500 m at a time: `places/<id>/data/world.py` turns OpenStreetMap extracts into
  `places/<id>/world/` (`index.json`, `routes.json`, `tiles/<i>_<j>.json`; the build copies it to `dist/world/<id>/`).
  Everything that needs the whole network is worked out there — the streets (below), signal poles, street trees,
  the cars in the lots, the piers of a viaduct (on free ground only: see Bridges). `engine/world/tiles.js` holds the 5 × 5 squares
  round the eye; each is built in a Worker (`tilework.js`, a function with no outer names) into five meshes and a
  few instanced ones, and dropped 1.5 km on. A tile's base ground is one square, or, where an open cut passes, `h`:
  that square with the cuts taken out, as triangles (x, z in decimetres from the tile's corner); a structure's point
  (`f`) may lie below 0, its flag bit 24 saying it is covered (a tunnel) and bit 25 that a portal stands there.
- **Baking the South Bay world.** From `places/south-bay/data`; about 33 min on one core, 1.6 GB, and Node must be there
  (the routes are driven by `tools/route-feel.mjs`). The versions matter and are in `requirements.txt`: with another
  shapely the bake runs but is not the same bytes. Use an environment of its own:

      python3 -m venv <venv> && <venv>/bin/python -m pip install -r requirements.txt
      python3 fetch.py                                      # the map: each box of blocks.txt not yet in osm/ (or put a kept copy of the 52 files there)
      <venv>/bin/python -u world.py ../world osm/*.osm      # tiles, routes, index, places
      python3 wires.py ../world                             # then the power lines over the decks, as high as they must hang
      python3 signs.py ../world                             # the signs over the freeways that somebody saw, in place of the map's
      <venv>/bin/python heads.py ../world                   # a signal head where one of his drives waits for a light and saw none
      <venv>/bin/python stations.py ../world                # the light railway in the air: its girders and piers as he photographed them, its platforms
      <venv>/bin/python roadside.py ../world                # what stands beside the freeways: banks, sound walls, the trees that were read
      <venv>/bin/python carlots.py ../world                 # the rows of cars in the dealers' lots (Hawthorne Blvd by W 164th St)
      <venv>/bin/python lamps.py ../world                   # the street lights of a street that has its own (Hawthorne Blvd), the lamps under the light railway on Nash St, which lamps burn white or orange
      python3 planted.py ../world                           # the trees and palms seen one by one in his own pictures (Nash St), in place of the rule's
      <venv>/bin/python canopy.py ../world                  # the trees and shrubs along his streets, crown by crown
      <venv>/bin/python cover.py ../world                   # what the ground beside his streets is covered with: asphalt, concrete, earth, lawn
      <venv>/bin/python bedcover.py ../world                # what the beds between two roadways are covered with
      python3 lines.py ../world                             # the painted lines beside his drives run on from way to way, and swing no more
      python3 strokes.py ../world                           # which of the white ones are solid, which broken, where there is none, as the aerial picture has them
      <venv>/bin/python rails.py ../world                   # the freight railways: tracks, banks, bridges over streets, level crossings
      python3 onface.py ../world                            # signs, windows and awnings set on the faces they stand on
      python3 airfield.py ../world                          # the airport's long sheds as sheds; the hall of 1929 left to airfield.js
      python3 tones.py ../world                             # how light each piece of paving is (after all that lays or takes away paving: it goes by the lists' order)
      <venv>/bin/python levels.py ../world                  # which of two pieces of paving lies on top
      <venv>/bin/python walkzone.py osm/*.osm               # last the walk zone, read off those tiles (their fingerprint is in it)
      python3 far.py ../world                               # what stands beyond the squares held: world/far/, out of the tiles themselves and what was fetched for the rest (below)

  Whatever folder it writes to, `world.py` also rewrites `frontage_table.csv.gz`, `frontage_walks.json` and
  `../../esa-el-segundo-2015/streets.js` beside it. The map changes daily: a world is the same bytes only from the same files.
  A road the map calls a freeway's ramp, and is a street, is held to its class by a row in `road_class.json`.
- **Beyond the squares held** (`engine/world/far.js`; a world asks for it by `beyond`). The city goes on to six kilometres, and behind it stand the Palos Verdes hills, the mountains north of the basin, the skylines of downtown and
  Century Boulevard. `data/far.py` writes it: of every square of the tiles its houses as boxes, its crowns, palms and lamps (a square not held in full is drawn from these); of the squares no map was fetched for, the houses within sight of a
  road he can drive (OpenStreetMap, `far_ring.json.gz`), beyond those homes strewn by a rule; the hills from the elevations of the U.S. Geological Survey (`far_hills.json.gz`), lines of a ridge one behind the other. Nothing of it is built for good: what lies before
  the eye is copied into one list of boxes, one of trees, one of palms, a draw call each. The air between is the hour's own haze (`fog: [colour, −share a metre, 1]`): it thickens evenly from the eye on. Colours seen in his
  pictures: `far_seen.json`. `node places/south-bay/far-checks.mjs` checks it.
- **A floor high over the ground** (`places/south-bay/att-office.js`: the one he worked on at AT&T, fourth of the tower at 2230 E Imperial Highway, 29/4/2021). A site of the world itself, not a page of its own: through its glass lie the
  freeway with its cars, the airport, the hills. Its `walk` says how high it lies (`apart`): the ground under it stays the street's, no walk zone runs into it, its dots show only to who is on it. The way up is a row of
  `interiors` in the atlas with a place to stand (`stand`) in place of a page: a touch on the tower's door carries him there, a dot with `to` (the lift) carries him down (`foot.js` `carry`). Its shapes and light are made beforehand
  (`data/att/`, `engine/glow.js`) and fetched when he comes to the door. `node places/south-bay/office-checks.mjs`.
- **The walk to it, and the yard beside it** (`att-walk.js` over `att-walk.json` and `att-yard.json`): paving in bands, date palms (`engine/plants.js` `datePalmAt`), long grass (`tuftAt`), lights, the tables under the palms he photographed the same
  day; the parking structure's white front. **The airport's south side** (`airfield.js`): three plain white aircraft on their stands, containers, the white hall of 1929.
- **After dark, and after rain.** `engine/world/tiles.js` draws what burns as the eye has it: a street lamp a bright point with a little glare and a pool of light under it; where the world says `sparks: true` also the signals' lamps and the
  other cars', from however far (one draw call for all of them, `lamps’ glare`). A lamp is warm where nothing says otherwise, white or orange where it was seen so (`data/lamps.json` `lit`, `hung`; `tints` out of `tilework.js`).
  There, too, what stands beside a street takes its lamps' light, in their colours (`engine/world/lamplight.js`: walls, piers, posts, hedges, trees): the pools of light are drawn once from straight above each time the lamps near the eye are
  gathered, and a surface reads there how much light there is where it stands; a lamp's light goes up some ten metres and leaves the lowest part of a wall to the ground's own.
  A day may have a weather of its own: a world's `weather(date, hour)` gives `{ wet, by, sheen, sky }` or null (`places/south-bay/weather.json`, a row a day with what was seen of it; `by`: how much of the wet from west to east). `engine/world/wet.js` then makes the roads darker and a rough
  mirror of the low sky, and stands every light within 190 m in the road a second time: one strip a light, laid on the card from the light's place and the eye's, drawn on what is paved only (a picture of the paving round the eye, taken from
  above every 30 m); and puts drops on the car's windscreen that catch those lights, fewer where the wipers go. The first such day is 29/12/2022, the evening he left; `wet-checks.mjs` looks for it in the picture the page makes. The other is 29/4/2021, dry (`wet: 0`) and clear, as he photographed it
  from his floor: thin streaks of cloud (`clouds` with how thick, drawn out how far and which way), its own sky in what shines (`mirrors`), the mountains sharp (`air`: what far.js puts between the eye and the hills that day).
- **A moment's hour is the sun's** where `meta.js` says `sun: { at, zone, low, dark }`: twenty past five is broad day in July and night in December. Else it is the clock's, by each hour's `from`.
- **The signs over the freeways.** What the map alone gives (`fs` kinds 0–2: a FREEWAY ENTRANCE post, a panel put together from the ways' names) stands where nobody has looked. On his two ways between AT&T and Anza the signs
  are those that stand there: `data/signs_seen.json`, a row each with its words where they stand on the panel, its place (solved on the aerial picture and in Street View), what it hangs from (a bent arm, an arch, a beam of thin steel over
  all the lanes or held out by one pole, a pole in the median, a board on posts) and what in it is a guess. `data/signs.py` lays them into the tiles (kinds 3 and 4) and takes away the map's own (`instead`); a pole that would stand on the paving of the world's deck by a slip of the measure is put in the line of the barrier beside it, its panels left where they hang (`beside`); `engine/world/gantry.js` draws
  them, plain letters, a route's number in a ring, no shields. By day they are lit by the sky, after dark by their lamps and the cars. `sign-checks.mjs` holds the rows to the tiles, the words to their panels, the poles off every route.
  A ramp's meter is a board with lamps (`m`, never lit: they work in the rush hours only), the line before it a row of `bars` (`fb` in the tiles).
  The lights beside a freeway are rows of the same file (`lights` → `fl`: x, z, the road's height, the arm's way, the foot's height), where they were seen; where a freeway has none nobody saw one there. The yellow diamond at a merge is a sign
  like the others (`dia`).
- **The light railway's platforms** (`data/stations.json`, `data/stations.py` → `pf`): the five that stand over or beside his streets, a slab a metre over the rails, its roof as it was seen (a vault, a wing), posts under it. Plain names, no colours of a line.
- **The power lines over a deck** (`data/wires.py`): a pole is as tall as its kind (`tilework.js` ARMS) and the ground is flat, so a line hung through a freeway on its viaduct, across his windscreen. Where a span crosses a road up on
  its deck its two poles are taller by what is missing for 8.5 m over the road (`pw` fifth number, `pl` eighth and ninth), and of steel when that is much.
- **How high the freeways and their ramps lie** (`data/ground.py` → `data/deck_heights.json`): over the streets round them, measured — the U.S. Geological Survey's height model where a road lies on fill, in a cut or on the ground, Street View's
  own height of its camera on the viaducts of his ways. `heights_sys.py` holds the heights to it under every rule it has (a clearance, a grade, a curve): in reality a street dips under its freeway, here the ground is flat, so the freeway rises to
  clear it. A cut that a street goes over at the streets' own level (I-105 under Hawthorne Boulevard) is not built yet: there the freeway stays on the ground. Where the camera stands well over a road that the map calls no bridge, the
  model has lost that road (a ramp between two walls): it is taken as a bridge, by the camera's height.
- **What the freeways are paved with** (`data/paving.py` → `data/paving_read.json`): concrete or asphalt, way by way, as pale or as dark as the aerial picture shows it (the map says it of four in ten); what was seen from the road comes before
  it (`data/freeway.json` `surface`), the map's word after it. On a bridge, on a ramp and along I-105 the shoulders are the lanes' own concrete, on the fill of the others asphalt.
  Asphalt is the streets' own ground (`tilework.js` FWYASPH: paler, for it is old), with no joints; the ways in `surface.dirt` have earth and dry leaves over their shoulders, thickest by the barrier, where a barrier stands.
- **Where the ramps lie and their lanes end.** An entrance comes to the freeway where the map has its point, not beside it for a hundred metres before: its lane goes on past the point and closes over the entrance's taper, 50 : 1 (HDM 504.2),
  however soon the map drops it (`world.py` accel_lanes, a way's tag `accel`: `yes` with its lane at full width first, `end` the taper alone) — so the aerial picture has them. Where a ramp parts in two the narrower lies over the lanes it goes
  on from (`xsec.py` PART_EASE); two ramps the other way side by side at a street are one roadway, no barrier between them (`opposite_sides`); and a ramp's deck has the height of the road it lies against (`one_level`). A ramp the aerial
  picture has metres off the map's line is laid where it was seen: `data/freeway.json` `lines` (the middle of its lanes, world metres) and `widths` (between its barriers). A deck up in the air stands some metres off its place in such a picture
  (0.24 m a metre up, to the west, here): its rows have that taken off. A deck's points are written to the centimetre (decimetres with a digit after the point), and closer together where it bends (`geom.py` resample_bend: none turns by more
  than 5°). Two lanes that come together into a ramp of two lie side by side there, each in its own (`lines` rows for both), not both in the ramp's middle; a ramp's end on its freeway's node is drawn in to the line they share like the rest of it.
- **A freeway's lanes as they were measured** (`data/freeway.json` `mainlines`: a row a freeway, I-405 so far). How wide they are (3.42 m, not 12 ft: a deck's flags hold it above bit 8, in cm), and where they lie: the middle of the barrier between
  its two directions, followed every 2 m along the aerial picture, is a line of data; `world.py` freeway_lines draws the map's points of both directions onto the middle of the third lane from it, and `xsec.py` lays the lanes about that. Its first
  lane is asphalt on the old median, the rest concrete, with a gutter past the last line (flag 16). Where one goes in and out of the carpool lane its double line is a broken one (`openings` → a tile's `fo`: deck, first segment, the one past the
  last). On fill nothing leans in that picture (the elevation model has the road's lowest line under the barrier); on a bridge things do, so the barrier runs straight on over them. How many lanes from the barrier are of concrete goes by
  `concrete`; a lane beyond them, laid later, is of asphalt (flag 32). A carpool lane the map draws as a road of its own is the first lane here (`carpool`); an entrance's lane that was seen to run on past the map's point has its length in `accel`.
- **Where a ramp leaves or joins I-405, lane by lane** (`lines` rows with `terminal`: 23 of them, each read off the aerial picture straightened along the barrier). Such a ramp (`laid`) has its lane where it was seen from the first metre: at an exit the
  lane opens beside the freeway's last one over `opens` metres before the painted nose (`world.py` accel_lanes, a piece `<way>~x`), at an entrance it goes on past it as the last lane. `slide`: how many metres along the freeway the point where the two part or
  meet lies from the map's; `nose`: from that point to the painted nose; `chevrons`: how far the chevrons run (0: none), one each 4.85 m (`paint.py` CHEV_EVERY). Ramp and freeway keep one surface and one paving between their lanes to where these are 12.5 m
  apart (`gore_aprons`, a tile's `ga`), or stand 1.6 m above one another, or are bridges each with its own edge; no rail and no barrels stand there. `fd`: the line at the edge of a lane that opens or joins, dotted 3 ft in 15 or none.
- **The other cars keep to the lanes the decks draw**: `traffic.py` moves a freeway's and a ramp's lanes by the same shift as their deck (`xsec.shift_at`). Laid about the map's line, they drove astride the lines wherever the map has its line in
  another lane than the middle one.
- **What stands beside the freeways** (`data/roadside.py` → `data/roadside_seen.json`). The bake holds every fill between walls. Where there is room for it the fill comes down in a planted bank instead, 1 : 2, behind the same barrier of concrete
  or, where one was seen (`STEEL`, `gr` in the tiles), a guardrail (a deck point's bits 48/49 above the ground; below it they say the same of a cut's side) — never in a walk zone nor within 30 m of one. The trees and shrubs on that land are read off the aerial picture, crown by crown, in
  place of those a rule had stood there (`pn`: how many at the end of a tile's `p`); which of them is a eucalypt, a pine or a shrub goes by the crown's width and by what Street View showed along his way: a guess each, as is where in a
  grove a stem stands. A wall against the noise stands only where somebody saw one (`WALLS`, a row each with its source; `sw` in the tiles). So with the rest of its lists: `DIKES` where the paving ends at a low dike of asphalt and nothing else
  (I-405 southbound as it was in 2021: the pictures nearest his years come first, the freeway was widened from 2023 on), `FENCES` of chain link on a barrier, `UPRIGHT` where the fill was seen to stand in walls whatever the room, `BARE` where a
  rule's tree does not stand.
- **The streets' kerbs and lines** (`data/kerbs.py` → `data/kerbs_read.json`): where the kerbs of the two-way streets lie, the lines painted on the main ones and how many cars stand along their kerbs, read off the Geological Survey's aerial picture
  (0.6 m a point; its head says how). The bake draws a street's line onto the middle between its kerbs, as wide as it was read, and lays its strips on the lines (`streets.py` `fit_lanes`: a middle lane, a row of parked cars or none, each strip's
  width; `one_way_along`: the same along a street). What somebody measured by eye comes first (`world.py` WIDTHS, `kerb_widths.json`). Good to a metre or so; `KERBS_READ=0` in the environment bakes without it.
- **The trees along his streets** (`data/canopy.py` → `data/canopy_seen.json.gz`): every crown within 90 m of the ways he drove, read off the Geological Survey's near-infrared aerial picture (what is green there and dark in red is a tree; a lawn is
  green and pale), its middle and its width; off the lean of the tall ones and the shade to the north-west nothing is known, so a stem is good to a metre or two. They stand in place of the trees a rule had put there (`pc`: how many of a tile's `p`, just
  before the last `pn`), but where a row names a tree itself, on a lane, in a house or in a place built by hand. What kind each is: what was seen from the street next to it (`canopy_kinds.json`), else a guess by the crown's width.
- **What the ground beside his streets is covered with** (`data/cover.py` → `data/cover_seen.json.gz`): the asphalt of the yards and car parks the map does not draw, pale concrete, bare earth, read off the same picture (`ac`: how many at the end of a
  tile's `a`). What a tree, a roof or a car covers is taken for what lies nearest beside it.
- **A divided street's roadways** (`data/kerbs.py` `roadways` → `kerbs_read.json`): each read by itself off the Geological Survey's aerial picture — the edge of its asphalt asked for 40 m by 40 m from many first guesses, the likeliest run of answers from
  one end of the street to the other taken for its kerb —, its line drawn onto the middle between its kerbs where nothing turns, so that a pocket is cut into the median and the outer kerb and the through lanes run on past it. The lines between the lanes
  run on from way to way (`streets.py` `lines_along`). A roadway somebody looked at one by one (`kerb_widths.json`) stays as he saw it.
- **The bed between a divided street's roadways** (`data/kerbs.py` `beds`, a step of its own after `divided`): where trees stand in it their crowns and their shade are as dark as asphalt, and the reading of a roadway's edge went on under them by three
  metres and more. So the bed is looked for as a thing of its own, 20 m by 20 m: what lies between the two roadways and is not of the road's tones — leaves by the near infrared, earth and brick warmer, concrete lighter. An edge that lay in it goes back to
  its side; two roadways read over one another keep a kerb's breadth between them; where asphalt alone lies between, they come together. Nothing is read under a bridge: there the picture shows its deck.
- **An outer kerb asked twice, and those measured by eye** (`data/kerbs.py` `again`, `data/kerbs_seen.json`): the first reading let a lane to turn right step out of the kerb's line by three metres where it saw no step, and at some places read the walk with
  the road. A second one asks how much of a roadway's length is asphalt of its own tone at each distance from its line; where it is sure and the two differ by 1.6 m and more, it is taken. The roadways he drives most were then looked at one by one on
  their own straightened strips: 158 rows, each with the sides that were wrong, metres right of the way's line. A kerb's place: where the asphalt ends, and the gutter's 0.45 m.
- **A pocket opens before the joint** (`data/streets.py`): where a street's next piece is wider on a side, the narrower one takes up the change in its own last metres at 1 : 7, so that a lane to turn stands at its full breadth where its line begins.
- **Two-way streets measured strip by strip** (`data/kerbs_seen.json` `ways`; `data/world.py` WAYS_SEEN): where the lanes had come out crooked, short of a cycle lane or a middle lane, the street was straightened out of the aerial picture way by way and
  every strip from the left kerb to the right one read on it — W 190th Street, Anza Avenue from there to Emerald Street, Inglewood Avenue round the I-405, S Inglewood's end, Del Amo Boulevard and Spencer Street at Hawthorne, 182nd Street's west arm, the
  streets that run beside Anza and Hawthorne. Good to some 0.3 m. Two roadways with paint between them and no kerb say so (`painted`): their yellow lines run on into the street's own.
- **A bed goes on over a joint** (`data/streets.py` `round_ends`, `out`): where the map cuts a street in two its bed is one all the same: no end is rounded there, a taper that has no room before a side street begins in the way before it, two pockets back to
  back give the bed its breadth in turn, and what a rounded end leaves over is road, not bare ground.
- **The strips beside Anza Avenue** (`kerbs_seen.json` `islands`, `frontage_seen.json` `closes` with `lines`, `lamps.json`): between the avenue and the streets beside it a strip of tan bricks with a clipped hedge on it, open where each light stands. The 74
  lengths of hedge and the 30 lights were read off the aerial picture (a light by its thin shadow on the asphalt), their looks in Street View of 1/2021 and 7/2022; the hedge's height, the pole's height and the length of its arms are by eye.
- **What lies behind a kerb** (`data/verges.py` → `data/verges_read.json`): a walk at the kerb, or a strip of grass or earth and the walk behind it, read off the aerial picture way by way — at every fifth of a metre out from the kerb how much of the way's
  length is pale concrete, grass, bare earth. The bake lays the strips where no row says anything; not where he walks (there each kerb was looked at), and not where the map has a house on the walk's place.
- **What a bed is covered with** (`data/bedcover.py` → `data/bedcover_seen.json.gz`, a tile's `bd`): read off the aerial picture four points a metre — pale concrete, terracotta paving, bare earth and dry grass, low planting by its colour. On Hawthorne
  Boulevard in Torrance the panels of paving lie at the one kerb and the other in turn with planting between them, and bare concrete where a lane to turn left narrows the bed; north of 182nd Street dry grass under trees. How high the planting stands and
  what it is: guessed off its colour. It is read after the trees are laid (a crown and its shade hide what is under them).
- **A signal that only warns** (`data/streets.py`): a flashing beacon, a ramp's meter and a fire station's light are signals on the map and hold nobody: no limit line, no crosswalk, no wait.
- **Cars along narrow quiet streets** (`data/world.py`): a two-way street of 9.4 m and more between its kerbs has them on both sides, one from 7.75 m on one side alone (which one: a guess), its lanes never under 2.45 m.
- **A light he could not see** (`data/heads.py`): a crossing's signals are stood for the streets that meet there, and a shopping centre's way out that a signal holds too had none. Where a drive waits and no head faces the driver, one is stood on the far corner
  to his right, its arm over his lane (a tile's `s`, its last number −2). That there is a signal is the map's word; where its pole stands is a guess.
- **The ground close to** (`engine/world/tiles.js` `grained`; a place asks for it with `grain` in its `paving`): blades, soil and drier patches drawn into a lawn's, a bank's and bare earth's plain colour from one small picture laid at three sizes; what counts
  as ground is told by the colour itself, and from far off the colour stays what it was.
- **A cut's banks are grown over** (`tilework.js` `shrub`, in the mesh `green`): one shrub to some 6 m², clear of the guardrail, as the aerial picture has every bank of the I-105's and the I-405's ramps; which shrub stands where is a guess. The bank of a fill is
  bare and dry, as it was seen.
- **The cars in a dealer's lot** (`data/carlots.json`, `data/carlots.py`): row by row where the aerial picture of 2022 shows them; which car stands in a row changes from week to week, so only the rows are read. Laid as parked cars (`p`, type 5).
- **The rail of a bridge of about 1960** (`roadside.py` `TUBES` → a tile's `sw` of kind 3): the outer barrier is 0.69 m of concrete with a tube of steel on it, its top 0.91 m over the road — I-405 over Rosecrans, Marine, Inglewood, Manhattan Beach Blvd and
  Hawthorne; seen on the southbound side of three and on both sides of the last, taken over for the other side of the same bridge.
- **A lane line runs on from way to way** (`streets.py` `twin1`): a one-way roadway's line goes on as the next way's nearest one, half of the difference on either side of the joint over 30 m; nearest, not counted: an outer lane may go on as a strip for parked cars.
- **A painted line neither steps nor swings** (`data/lines.py`, after the bake; `data/lines_seen.json`): each way of a street was measured by itself, and where one ends and the next begins its lines stood up to half a metre beside each other, or swung out and
  back within ten metres. Beside his drives two ends of one colour that nearly meet are brought together halfway, over 14 m of each, and a run of lines is smoothed over 28 m by a parabola: a bend of the street stays, a swing does not. By 0.45 m at most, by
  0.12 m beside a raised bed; the two stripes of a double line go together. A line seen elsewhere than the bake lays it has a row of its own. On the freeways the broken lines began anew with every way of the map, two strokes nose to tail or none for
  20 m: each deck counts its metres on from the one before it. And no line runs beside a lane that opens or comes in while that is narrower than two metres.
- **A lane line is painted as the road has it** (`data/strokes.py` → `data/strokes_seen.json.gz`, after lines.py): by one rule for every street the line beside his lane was broken, solid for the last metres before a limit line, and gone for 20–40 m at a
  crossing. Each line beside his drives is followed on the aerial picture (NAIP 2022), 0.75 m to either side, and is what is seen there: solid, broken (7 ft of paint in every 24: the strokes where they lie), or none. Where a tree, a shade or a car hides it,
  and where the picture says neither, it stays as the bake had it. Two lines nearer to one another than 1.5 m, where two ways of the map overlap askew, are one.
- **What stands on a building's face stands on it** (`data/onface.py`, after the bake): a tile keeps a sign's or a window's place to 10 cm and the way it faces to a degree, so one in ten lay inside its wall (the windows of the tower at 2250 E Imperial Hwy
  were 0.4 m in: never seen) and two on one face flickered. Each is put against the outline the tile has, and 14 mm before what it covers of those named before it (`sk`[8], mm).
- **The freight railways** (`data/rails.json`, `data/rails.py`, a tile's `rl`): the map's tracks joined end to end, and how high each lies over the ground beside it off the public elevation model — a bank where that is a metre and more, for
  the world's ground is flat. Over a street the map bridges, a span from kerb to kerb with 4.75 m under it, on white abutments, a pier only where the lanes leave room for one; at grade the track is let into the paving, and on either side
  stands the signal seen at Inglewood Ave (a crossbuck, red lamps, a gate up, an arm over the lanes where there are two and more). What grew or was parked on a track is taken away: so it runs after canopy.py and cover.py. The slopes, the signals
  elsewhere and the clear height are guesses. `python rails.py read osm/*.osm` reads the tracks again (it wants the model's rasters).
- **A building the map gives no height** (`world.py` `H_BY_AREA`): the middle height of the buildings of its size that have one (84,000 here), not 7 m: the sheds in the yards stood up like towers. A roof over a block wider than 16 m has a lower slope, not a
  taller ridge (`tilework.js` `roofRect`): the bake sets its eaves for that.
- **Walls reach their roof** (`tilework.js`): a building of one storey whose wall is higher than that storey has the rest of it plain up to the eaves; it ended at the storey, and 1,454 roofs hung over a gap of up to 1.6 m.
- **What stands in a cut stands on its ground** (`roadside.py` `by_decks`): no tree is planted on a sunk roadway or on the slope beside it, where one planted at the world's height hung in the air. A ramp the measured heights put a hand under the
  ground, and up again within the same way, lies on it (`world.py`): else the ground was opened over it, with walls in the street.
- **How light the paving is** (`data/tones.py` → `data/tones_seen.json.gz`, a tile's `tn`): every strip of a street, crossing, car park and service way is as light as the aerial picture has it, over the asphalt's own tone (`engine/world/asphalt.js`
  `TONE`). The tone is set so that a street stands to the concrete beside it on the screen as it does in his pictures and from the air, about a half (it had been a sixteenth). The same file draws the stones, the cracks and the patches by the world's
  metres, and what the traffic leaves on a lane (`worn`, along the lanes the other cars drive). After dark a street lamp is a bright point as far as the squares go and throws its light on the ground under it (`tiles.js` `refreshLit`: two draw
  calls for all the squares together).
- **What lies on what.** Two pieces of paving at one height and in two tones fight for every point of the picture: it flickers. So a street's strips lie a little under the crossings' own paving and service ways under both
  (`tilework.js` `Y`), crossings that lie over one another have one tone, and of two strips, two service ways or two car parks that lie open over one another one goes a level (3.5 mm) lower (`data/levels.py`, the last thing done to the
  tiles: `tn.lk`, `lr`, `la`). The decks of the freeways and their ramps lie over one another too, for a hundred metres where they part or run together, and each is as light as it is: `tn.lf`, a level of 6.5 mm in the air, chosen so that the least of
  them fight (their heights are kept to the centimetre). `tools/flicker.mjs` finds such places on the triangles the page draws, a point a square metre; `checks.mjs` holds the ground's paving to none and the decks to scraps.
- **Between two roadways** (`cover.py`) a strip under 6.5 m wide, away from any house, is planted earth: what the aerial picture shows dark there is the shade of its shrubs, not asphalt.
- **Hedges and ivy walls are leaves** (`tilework.js` `leafy`, the mesh `green`, in the plants' own material): one body a run long under sprays. A shrub (`plants.js` `shrub`) is a mound with a body inside; `canopy.py` moves it, or makes it smaller, until it stands
  clear of the walks and the garden walls.
- **The lights of Hawthorne Boulevard** (`data/lamps.json`, `data/lamps.py`): where they were seen from the street, and between them by the step they keep; in the median, with two arms where cars park between the roadways, with one at either edge where it is
  planted; posts with two globes on the walks (a tile's `p`, type 2, its last number which lamp and which banner).
- **A shop's sign says what somebody read on it.** The words come from Street View close up (15 to 40 degrees), never from the map's name nor from what the colours suggest: read from afar, a chocolate shop had been made an OPEN sign, a petrol
  station the wrong company's. A board nobody could read stands without words; a day's advertisement, a price, a telephone number is not taken. Plain capitals in one plain colour, no logo (`tilework.js` STROKE, which has + # ! % / too).
- **The row of towers on Imperial Highway** (`places/south-bay/imperial.js`, `imperial.json`): the floors' pale lines and the names of the towers by AT&T, the white building of the Los Angeles Times built by hand (the tiles' own block makes
  way for it: `layers.js` `times-by-hand`), and after dark the windows with a light on, row by row as many as his pictures of 29/12/2022 have. The names stand from 2019 on, the white building in every year.
- **A route's line where the map's line is no lane** (`world.py` route, B1). At a split — a street parting into a pair of
  roadways, or a pair joining — the map draws both roadways to one point: `split_runs`/`unslant` take each as it lies further
  on and count its lanes from the street's middle (`index.json` `route_lines.splits`). A slip road is left for from the lane on
  its side, where its line has come across to it. A line that easing brought nearer the kerb on its right than KERB_ROOM goes
  back by what is missing; a raised median on its left nearer than MEDIAN_ROOM likewise (`route_lines.off_the_median`: the
  drift into a turn bay begins before the median gives way to it). On a ramp, a lane still opening is driven where it is drawn (`xsec.usable`).
  No drive turns round on a divided road, out of one roadway and back along the other: it goes round by the next streets
  (`route_lines.no_turning_round`). (B3) A drive from or to a kerb of a divided road begins and ends on that kerb's own roadway
  (`kerb.way`). A piece of a street shorter than SHORT_LEG has no lane plan of its own; the easing of small kinks takes a line
  no more than EASE_MOST off its lane (a ramp that turns through 105° in 20 m was cut off its deck); a ramp whose first segment
  alone lies across the street's lanes, and which then runs beside the street, is gone over onto, not turned into.
  A drive the audits would hold for a wheel on a kerb, or off a deck, or for a sawn wheel has its line mended there — moved over by what is
  missing, or rounded — and is driven and audited again (`mends_for`, `mended`; `route_lines.mended`: where, by how much);
  what is still over a limit looks for another way first (B4): the ways it goes by where it fails are left out and the search is made
  again (`another_way`; `route_lines.another_way`), up to BAR_MOST times, then it is held as before. A turn that is left out is that turn
  alone (`plan`: from, at, to), so the way straight on across a divided road stays open. Where a street still bends as it leaves a
  crossing, a turn's arc is laid between the two lines where they really cross (`cornered`).
- **Where a street opens into two roadways** (`streets.py`, B3). The outer kerb runs straight from the single street's to where the map's V
  has opened (`VEE_FAR`, `DENTS`), with no dent between; where it does on both sides every painted line keeps its place from the middle between the two and goes over
  to the street's own line at the point (`VL`) — or, where the V lies at a crossing and the street has no room for lines of its own, runs straight up to
  where that crossing lets lines come: the lanes' lines ran across the lanes there, each roadway's yellow edge across the other.
  A street or a freeway the map cuts into several ways is one leg as long as each way goes on where the last one HEADS at its end (`route()`): asked how it began, a freeway that bends by 25° along its way was two, and the car crossed five
  lanes to the next one's first and came back.
  A drive goes over from the street into the roadway in one leg however steep the map's V is (`past_slant`), and never over more than one lane at a
  joint where it can change lanes further on (`JOINT_MOST`). A corner of a crossing that lies on another street's roadway is not laid.
  A turn bay the map cuts into several ways is one bay: the car takes it from where it begins. A middle
  lane both directions turn from is no bay, and a bay ends at its own crossing. No two routes run against each other in one lane
  (`checks.mjs`: 2 m between the cars' middles or more).
- **A roadside as it was SEEN** (`frontage_seen.json`, B2). Each building, lot, tree, pole, fence and small thing is a row with its
  source; what nobody saw stays what the map says. A building in the hotel place's box that has a row is built by the tiles, and
  that place leaves it out (`streets.js` HELD, read by its town.js), in the world and on the 2015 page alike. A building with a row
  has its detail however far its middle lies from a route. Where a `closes` row says what closes a front, the stretch's guessed
  wall gives way. Makes added: `parapet band`, `flat wall` (brick, block, tilt-up: no ribs), `window row`. `layers`: what stood
  there at one time and not at another, written down and not built.
  Rows marked `yr`: Spencer St and Anza Ave round his home and the corner of his work as they were in his years there
  (12/2020–2/2021). `on_face` of a building's row is what stands on one of its faces, where it was seen: a `panel` (boards,
  glass, standing seams or a plain colour, `from`–`to`, `y0`–`y1`), a screen of tall `arches`, a corner `turret`, a `long
  balcony` (the tiles' `sk` 25–28). `top`: the walls' top of a building of any kind. A `paint` row with `crosswalk` says how a
  crossing was painted: its `style` (lines, ladder, bars) and `yellow` where it is by a school.
  Rows marked `i6`: the places he ate and shopped at, their fronts as Street View has them nearest his days there. The parts of a
  shop's front are `on_face` rows too (`sk` 31–35): a `sign` (its name in plain letters, on a board or on nothing; no mark, no
  trade dress, no telephone number), a `pent` (the roof of tiles over a walk, on its posts, its ends mitred where two meet), an
  `awning`, a `gable`, a `pillar`; panels may be a `lattice`, `planks` or `stone`. A shop with such a front is an `industrial
  shed` with `flat wall`: plain walls, everything on them a row. After dark a front is lit (`tilework.js`, the tile's `shops`: the
  panes between its mullions, its name, the underside of its roof, what falls on the ground before it; drawn at night alone,
  over what is there where it is the brighter); which panes are dark and whether the light is warm or white is chance. `built`: a building the map does not have; `outline`: one whose
  walls stand elsewhere than the map's line, which often is its roof's; `gone`: one of the map's that is not there. All three are
  put right in the map's own ways before anything is made of them (`world.py`, `as_built`). A lawn the map lacks is a `built` row too
  (`landuse=grass`).
  Rows of 27/12/2026 (the shops and the flats along Inglewood, W 190th, Anza, Manhattan Beach, Del Amo and Hawthorne, read off Street View picture by picture): what stands on a front is given in metres along it and up it, as measured in the
  picture. `house sides` is for a house or a block of flats: its front is what the rows say, its other walls get plain windows, a floor's row each. A `long balcony` with `bars` has a rail of bars about its floor, else a parapet. A pole sign's
  `foot` is where its pole begins, for one board that hangs over another on the same pole. A `closes` row with `line` and `behind` says what closes a front and what stands behind it, on a line given in the ground's own metres. `node
  places/south-bay/front-checks.mjs` holds the rows, the tiles and the way from his car to each door.
- **The census: nothing is lost without a word.** The bake counts what it laid (metres of line and kerb, m² of walk and
  planted ground, trees, lamps, lot fronts…) per tile, per named street in it, and per 50 m in the walk zone:
  `data/census.json`. `node tools/census.mjs falls` sets it against the last accepted world's (`census-base.json`) and names
  every kind that fell; each fall must have its cause and source in `census-falls.json`, or `places/south-bay/checks.mjs`
  fails. Once a world is accepted and before the next work, `node tools/census.mjs accept` makes it the base. If the walk
  zone's cells change, count again after `walkzone.py`: `node tools/census.mjs write places/south-bay/world
  places/south-bay/data/census.json`. `python3 tools/probe-rebase.py --from <commit>` compares two worlds' routes, seen
  rows and zone.
- **The other cars.** `world.traffic: true` in a world's `place.js` and lanes in its tiles (`tr`), and the page has traffic.
  The lanes come from the same plan the streets are painted by (`places/south-bay/data/traffic.py`, called by `world.py`; over a
  built world without a bake: `python3 traffic.py <roads.pkl> ../world`), and what lies on a walk, a median, a building, a parked
  car or against one of his own drives is struck out (`tools/traffic-clear.mjs`). A lane ends at the line that is painted, also where
  that lies on the way before the map's last piece, and turns there by the arrows at that line (`handed`); a frontage road drawn
  within an arterial's own paving has no lanes (`under`); and a ramp's lanes begin and end where the street's paving does
  (`off_street`). `engine/world/traffic.js` drives them, and knows
  no three.js, so the checks run it off the page; `engine/world/fleet.js` draws them; `engine/world/cars.js` is the one set of
  shapes for moving and parked cars. Where his own car stands parked at a kerb and juts into a lane they lean past it within the lane
  (`lean`); where it fills the lane, the lane is shut for as long as it is there and the lanes before the crossing lead into the one
  beside it, or, where the street has but that one, another way (`shutLanes`); and when he gets out of his car the streets are filled
  anew behind the black (`T_.eye` in app.js), so that nobody is left standing behind it. Who goes first: at a line, by who has the way and who came first (`mayGo`); where two of a freeway's
  lanes become one, by the order they come to it, settled while both are far, the hinder one making its room on the way there
  (`fall`, OPENS); where a car comes from behind in the lane another goes over into, it lets that one in if it can slow at its ease,
  else goes by (`letsIn`) — he and they ask the same question, so that they never wait for one another. His own car minds everyone
  in its way as far as it needs to stop (`sightOf`, `aheadOf`: the one that holds him down most first, the others in `more`). On a
  freeway cars come in at the rim of what is held (`comesIn`), and a lane that ends, or ends at a light, is filled by what can get out
  of it (`parts`). How many there are (`PER_KM`, `HOUR`) is a guess. When the tiles change, `walkzone.py` after
  them: the zones carry the tiles' fingerprint.
  `node places/south-bay/traffic-checks.mjs [off|page]` measures them by themselves (a big job: through the shop's queue);
  `tools/traffic-bench.mjs route <id> | stand <x,z> | lines` is one measure at a time.
- **Streets.** One set of rules lays out every street of a world, the way California lays its streets out
  (`places/<id>/data/streets.py`; the rules are at its head): the lanes of each road from the map's `lanes` and
  `turn:lanes` — and one width per stretch: the ways of a two-way street that go on one into the next (also across a
  crossing where its through lanes are the same either side, by two lanes at most) are laid as wide as the widest of
  them, or as a measured width the stretch has (`WIDTHS`, the hotel place's), and each narrower way has the lanes it
  lacks painted inside its kerbs — a missing right-turn lane as a shoulder behind a solid white edge line, the rest as
  a flush median between two double yellow lines (CA MUTCD 2014 3B.03, 3B.06) — so the kerbs run straight past a turn
  pocket and the through lanes keep their places (one-way roadways not yet: a divided road's pocket is cut into its
  median and its outer kerb runs straight, which a roadway laid about the map's line cannot do; index.json
  `street_audit` counts what is left); a double yellow line between opposite ways, the two-way left-turn lane's solid-and-broken pair,
  broken white lines between lanes going the same way (solid before a signal); where roads meet — several points on
  a divided road are one crossing — round corners, the crosswalks the map has (and one on each arm of a signal it
  has none for), a limit line before each, arrows in the lanes to turn from, the word STOP at a stop sign (a signal
  or a sign the map says faces one way is the crossing's ahead of it, on into the next way if its own ends first —
  never the nearest one's: a signal's point stands at its limit line, and the side street or frontage road just
  behind it is not a signal); kerb,
  gutter and a walk AT the kerb (no planted strip between: so it is at every spot looked at here, in his photographs
  of 2015 and in Street View), 6 ft wide from the kerb's face as El Segundo builds a walk that adjoins the curb
  (ESMC 15-31-4 B 1), wider on the big roads (3 m on a primary, 2.4 m on a secondary), scored across its own line in
  flags of 5 ft (not square to the map), dropped to an apron at every driveway (and no kerb where a ramp runs into a road at a slant, where its edge lies on
  that road's pavement); a strip for parked cars along each kerb of
  a two-lane street where there is room (a quiet street is then 36 ft from kerb to kerb, with no line on it), and
  cars standing in it; between the two roadways of a divided road a raised median — one thing, laid from one of
  the two, open only where something crosses both, its ends round; between crossings, where a street goes on as a
  way with a lane more on one side, its yellow lines are led across to the next way's over some 24 m either side
  (a turn lane beginning), never broken off and begun again a lane's width away. A divided road's yellow left edge
  line runs along its median and ends at its nose: it is open wherever the median is (either roadway's openings,
  another roadway or a crosswalk across it) and at a crossing the median does not run through; where the two roadways
  come together or run on touching with nothing between them, their edges meet as one double yellow line down the
  middle and end past the meeting, and an edge that meets the centre line of the way it joins ends there; a crossover
  (a way through the median from the one roadway to the other) has no centre line. Two yellow lines never cross: the
  bake counts every place where two touch other than one going on from the other, by kind (`yellow lines that cross:
  …` in index.json `streets`; the one kind that is right is a street turning a corner where nothing crosses it, its
  centre line turning with it), and the checks hold the faults and the tiles' X's to 0. A railway across a street at
  grade (the map's `railway=level_crossing` on it): on each approach a stop line 15 ft from the track and the RXR legend
  in each lane between two 24-in transverse lines 50 ft apart (CA MUTCD 2014 Part 8, Figures 8B-6, 8B-7). What a place knows that the map
  does not goes in
  as a short list in `world.py`: `STRIPES` (a street's lanes, by stretch), `WIDTHS` (kerb to kerb, with its parking
  strips — the whole street or stretch by stretch, a way of it cut where a stretch begins: `CUTS`, done after the heights
  so that nothing else moves), `SERVICE_HW` (a service way's width), `ISLANDS` (planted islands in a middle lane: the lane between an island's end and a crossing is then a
  pocket to turn left from; an island is not roadway — its own street's paving does not cut it, and its palms stand on it), `CROSSWALKS` (one in mid-block), `DRIVES`, `TREES`, `TREE_KIND` and `TREE_BACK`,
  `MEDIAN_W` (by stretch), `MEDIANS` (a median's bed and what stands in it: Continental's bark mulch and figs),
  `WALKS` (a walk's width where a photograph shows it, by stretch and side). The script counts what must never be — a limit line inside a crosswalk, a corner whose outline crosses
  itself, a centre line that steps between two ways — and the checks hold the tiles to it.
  **The roadway comes first** (`roadway_first` at the end of streets.py; the bake needs shapely: Baking, above):
  nothing that is not roadway lies on a roadway of its own layer — no walk, kerb, apron, median or island, no corner of a
  walk, no yellow pad, no painted figure of another street, no parked car (a lot's or a kerb's) on a crossing or on
  another street's roadway. The roadway is every street's paving (less the strip a median stands in from a roadway's
  left edge), the paving where streets meet and where a median is open — and a ramp's foot: a ramp (a link) that meets a
  street at ground level meets it with a corner like any other street (only a freeway's own carriageway and a deck have
  none), and the bake counts, over the whole map, every turn onto or off such a ramp that runs over a walk, kerb or
  island (the turn: from the kerb lane of the one, its middle 1.5 m in from the kerb, to the kerb lane of the other,
  rounded at 7.3 m, AASHTO's passenger car; a car's width) — `ramp_foot`, audit `turns onto or off a ramp at ground
  level…`, held at 0 by the check "the roadway comes first". A strip that lay on it is cut there, a metre at
  a time: what is left of that stretch goes to the tiles as an outline (`w`: its edges on the roadway are kerbs, with
  their gutters) and the rest stays a strip; a median is cut whole, both halves as one outline, its corners rounded. A
  median opens, too, wherever another roadway or a crossing's paving lies across both its kerbs, and ends in its nose
  before it — across the middle of a divided road a crossing is paved only out to the crosswalk's far line and half a
  metre, where the median's nose stands (blunt, at most 1.5 m from its tip to its full width, its corners round); a
  slip road's own point on a roadway does not open it (its roadway cuts the median into islands). At a crossing the
  middle is opened only where a way runs across it — a street's way from the one roadway to the other, through a lot's
  aisle or other ways' points in the room between: two streets that end on the two roadways opposite each other are one
  crossing (its signal, its corners), but the median runs on between them and each street's piece is paved on its own
  (Hawthorne Blvd at 167th St). A marked crosswalk that crosses a median opens it for its own width, as one in mid-block
  does, and a stub of median shorter than 8 m between that gap and the next opening goes too. Where the map has a
  surface lot between the two roadways, the middle there is that lot — paved, its aisles and stalls as any lot's, no
  median tree in it — and the median stands only round it, kerbed where it meets the lot (Hawthorne Blvd through
  Lawndale). **A car park is paved whatever lies round it**: where a run of stalls stands on the ground of homes (a tile's `g`,
  the map's residential land) or on a green of the map's, its stalls and what lies between its rows are laid as a lot's
  ground over it (`world.py lot_ground`, tiles `a` kind 0 + 32), the small lawns beside it left out (a quarter of the
  region's stalls had stood on grass). A stall comes up to the back of a street's walk as it is laid, and no further (`by_street`). Where the median opens the middle is paved only as far
  under its noses as they run; a way in from a lot in the middle opens it for the way's own width and is not paved across;
  the point where nothing but a slip road (a lane to turn left from, down a wide middle) leaves a roadway is no part of a
  crossing. A corner may begin behind an arm's own point, is fitted again to a kerb that bends a
  little, and where its arc still misses the kerbs' real ends it is the smooth curve from the one to the other; where an
  arm bends within the corner's reach, the corner is the circle of the corner's own radius touching both kerbs as they
  really run (`kerb_fillet`), however far out that is — left pointed only at a gore, a fork (the two kerbs within 30° of
  each other where the circle would touch them: two streets running side by side) or where no such circle touches both
  kerbs within 60 m (the bake counts each); crossings a
  street's width apart (6 m) are one; a crossing reaches on into the next way of the same name whatever the map's class
  for it; two roadways up to 6 m apart with nothing but kerbs between them for 15 m and more have one separator. A median is not cut by
  its own two roadways (the lanes are laid beside it). Planted or paved by its width along the whole way (2.4 m on the
  mean); a median drawn as an outline keeps its kerb and, wherever it is 1.2 m or more between its kerbs' faces, its bed
  (grass or mulch) — concrete only where it is narrower. Two roadways less than 3 m apart have one raised island between
  them, kerbed on both sides, planted where it is 2.4 m wide or more. Where streets
  meet: the two roadways of a divided road are one arm also where a slip road comes in between them, and one crossing
  however wide the room between them (to 80 m) — also where the map has nothing across that room, a street ending on
  the one roadway and another going on from the other; the V the map draws where a divided road's roadways meet is
  assumed only where they do meet (where they run apart into a crossing, the kerbs and the paving end at the corners);
  where a divided road merely becomes one road, its outer kerb runs straight on into the other's. A crossing reaches
  past the end of an arm's own way into the way the street goes on as (its edges, the cut of its kerbs and lines, the
  walk's width at the corner); a street keeps its own width up to a crossing, and a short way that carries a crossing
  keeps its width while its neighbours take up the change, so that no taper bends a kerb where a corner meets it. A
  corner's walk, where both walks are one width, is the kerb's own offset: it follows the kerb round with no ears. A
  crossing whose outline crosses itself is paved as the union of what is road there (its arms' roadways, what lies
  behind each round corner, the room between a divided road's roadways), not as the hull of its points. index.json
  `streets` counts it all; the checks hold the square metres on a roadway, the cars on one and the hulls to 0.
- **What stands along the streets** (`places/<id>/data/standing.py`, round 7). A street light, a STOP sign's post and a
  signal pole are placed from the kerb that is DRAWN — the walk strip's own kerb, or a corner's — never from a way's
  line plus a number: the thing's face 0.45 m behind the kerb's face (AASHTO's lateral offset, 1.5 ft — from memory, not
  read), a sign's plate and a signal's own head 2 ft from it (CA MUTCD 2A.19, 4D.16); on a walk it leaves 1.2 m clear beside it (PROWAG
  R302.3), else it stands at the walk's back, else behind the walk; then it is tested against every surface a car is
  driven on at its height (street, the paving where streets meet, a service way or lot aisle, a deck) and against the
  buildings, and a thing with no legal place within its reach is not built (index.json `standing.placing`, `not_built`).
  Lights stand where the map has `highway=street_lamp` (then only there on that street), else every 44 m (GUESSED) on
  the walks of the bigger streets, their arm over the road; where a wooden utility pole stands by the kerb (frontage.py
  `poles_of`, the one place they are read) the light's arm hangs on it. A signal's pole stands on its approach's far
  right, its heads facing that approach only, 40–180 ft past its limit line (CA MUTCD 4D.11, 4D.13, 4D.14), its arm out
  over that approach's lanes; an approach with no such place gets none. Trees and palms (every rule's) are moved off a
  roadway's edge up to 2 m, or not planted. The bake then audits EVERY standing thing of the tiles the same way —
  `standing.kinds[kind]`: IN a roadway, EDGE within 0.45 m of one, WALK leaving less than 1.2 m, `[whole map, corridor]`.
  Each signal's yellow is its approaches' posted speed's in CA MUTCD Table 4D-101.b(CA) (index.json `yellow`,
  `engine/world/signals.js`): the green gives what the yellow takes, the round stays 64 s.
- **Bridges.** The freeways, their ramps and the streets that bridge them are drawn from their lines and heights
  (`data/heights.py`: every height a guess by rule, its numbers from Caltrans' Highway Design Manual). The heights are
  ONE linear programme (`data/heights_sys.py`) — one height per node of the map, every crossing's clearance, every
  way's grade, every vertical curve (1 m/s² at the way's speed), a ramp's foot on the street it meets, ramps over
  their freeway's deck at its height, all at once and solved to its optimum (scipy's HiGHS), so a height depends on no
  order, a wider map leaves the old ground as it was, and the places with no room are listed (NOTES.md "## heights",
  "## heights2"). A freeway's bridge over nothing the map knows stands 5.2 m up, or as high as the ways beside it let it; one over a watercourse, so near a
  way on the ground that it could not rise half of that, lies level (the Gardena Freeway over a drain, 20 m from the light it begins at). The world has ground below 0: a way the map tags a tunnel is a depressed roadway — a cut-and-cover
  tunnel with open-cut approaches (NOTES.md "## tunnel"). It lies under everything that crosses it by the clearance
  of a road under a road and is covered along its length (its road 6.6 m under the ground, its ceiling a deck's depth
  under the surface); the cover yields first where there is no room (open to the sky, listed). What passes over a
  tunnel is laid first as if the tunnel were not there (two passes): nothing is lifted for one. The ramps that lead
  into it come down below 0 within their steepest grade (the open cuts). Over an open cut the ground is opened (the
  tile's base ground is its square with the cuts taken out, `h`) and nothing of the surface is left; a covered
  stretch leaves the surface as it is. The page draws a cut's roadway as a deck, a retaining wall each side up to the
  ground with a barrier on it, and under cover the two walls, a ceiling 5 m over the road (darker inside: no lamps)
  and a portal face at each mouth; the bake audits it over the whole map (`index.json` `cuts`, each 0). The light
  rail's tracks are ways of the same system (their own grade and curve, ordered by `layer`), drawn at their heights;
  the bake counts every crossing of two layers whose order is wrong (`heights: audit: order wrong …`, 0). A ramp that meets a street at grade lies on it across its pavement — and as far as a crosswalk the map draws over its mouth (`heights_sys.py` `_foot`) — and is held there, not cut; its
  walk drops to an apron across its mouth, and a walk stops half a metre short of a deck on fill as the tiles draw
  it, its ends squared to the joints it shares. How a bridge meets what is under it, by rule in `world.py`
  (`PIER_*`, `bent_at`, `place_piers`): a pier's columns stand only on ground nothing else uses — never on a street's
  pavement, a gutter, a walk, an apron, the paving where streets meet (the streets' own outlines, as the tiles draw
  them), a service way, a site built by hand, nor through a deck lying lower. Where the deck is over 4 m up the bents
  stand about every 34 m, moved along the deck to free ground, no span longer than 60 m where there is free ground
  within it (about what a Caltrans cast-in-place box girder spans; I-405 over Inglewood Ave needs 47 m at its skew); a
  bent whose usual columns would stand on paving has them moved across within the deck (two, or one under a
  hammerhead, as I-105's over Imperial Highway's median), or straddles what is below — a column each side within
  14 m of the deck's edges, its cap 5.1 m clear — and a span with no free ground at all is left longer, listed in
  `index.json` (`long_spans`). No car is parked round a column. The bake uses `shapely` for the paving
  (Baking, above); the page gets nothing new.
  How a deck meets the ground, by rule: a deck is drawn as a bridge (fascia, soffit 1.6 m under it, piers) only
  where it is over 4 m up and is a bridge, or lies over paving, where no fill can stand; lower it stands on fill held
  by walls, and where the two meet, or a bridge ends, an abutment closes the space under the soffit (left out where
  its foot would stand on paving: `abutments_out`). A wall of fill never stands on paving: there the deck's edge is a
  fascia and its underside is closed. The parapet is 0.86 m where the deck is a metre up and comes down with it to
  nothing at 0.25 m; where it begins or ends at height its end is closed. Every ramp that meets a street at grade
  lies on the street's level across its pavement (its foot, in the heights' own system; such a ramp is not cut, so
  the routes keep their lines), its deck stops at the kerb and the street's walk drops to an apron across its mouth;
  a link from a street to a street that passes over nothing lies on the ground, a way of the streets (one across a
  divided road's middle joins the crossings at its two ends into one); and a deck that ends at a way on the ground
  comes down to it over 15 m, with no step (where a way leaves the ground it was cut 0.15 m up).
  How decks meet each other, by rule: the page squares a piece's end to its own last segment, so where a deck goes on
  into another — a way cut at a tile's edge, or the way the map joins on end to end (the same class, then the same
  `ref`, then the least turn) — both ends are written squared to the joint they share (one more point each, along the
  same vector), and two ways of one deck in one tile are written as one piece; a ramp's deck where it overlaps its
  freeway's, and two ramps that share a node where their decks overlap, are one surface (equal heights in the
  heights' system) — but not where the ramp, climbing from its street at its class's steepest, cannot be up there yet: there each keeps
  its own height (`heights_sys.NOTYET`); a ramp that joins a freeway the map gives no lane more runs on beyond the point as a lane to join
  on, 130 m (GUESSED) and its 50:1 taper (`accel_lanes`); and no parapet stands
  inside another deck that stands over it by less than a deck's depth. `data/decks.py` rebuilds the decks as the page
  draws them, and the bake audits every deck of the map with it (`index.json` `decks`, each with where it is): decks
  that meet with a gap, decks that fold over themselves, decks of ways that join lying over one another more than 3 cm
  apart, ramp ends off the height of what they join, and clearances (after every rule that moves a height) short over
  another deck or over a way on the ground.
- **Buildings and what stands along the streets** (round 7, `data/frontage.py`). The map's facts about every building
  are read once into one row each — what it is (`building`, `shop`, `amenity`, `office`, `craft`, `tourism`), the land
  use it stands in and what adjoins it (a car park before it, a fuel station's ground, the freeway's land), storeys,
  height, `roof:shape`, `roof:colour`, `building:colour`, name, number — each value marked `map` or `guess: <the rule>`
  (the bake writes the table: `data/frontage_table.csv.gz`). Where the map is silent, what the conductor saw on that
  stretch (`data/frontage_seen.json`, from Street View and the satellite picture, words only) gives the kinds, colours,
  roofs and what lines the backs of homes there. A building's KIND comes from what it is, never from its size alone:
  ranch house, terraced home, flats, shop at the back of the walk, strip mall, petrol kiosk (and the canopy on
  columns over its pumps), industrial shed, office block, big store, utility shed, garage, a roof only — what the map
  does not settle stays a plain building of its land use, counted. One builder a kind in `tilework.js` (the tile's
  `bx`, one row beside each `b`: roof shape and pitch, colours, storeys, the front edge, a seed from the map id, flags,
  the boards): a pitched roof is cut into rectangles over an outline square in itself (an L is two roofs), one point
  over any other; within `DETAIL_M` (60 m) of a route offered or a place of the atlas the fine parts too — doors,
  garage doors and drives, balconies, sign bands and parapets, a strip mall's covered walk, a big store's entrance —
  and beyond only walls and roof. Names in plain letters (plain capitals drawn in strokes, `tilework.js` STROKE, one plain colour a board, no
  logo): on the sign band where the map names a shop (each at its point along the front), and listed on a pylon sign
  at the way into a named centre's car park (or a car park seen with one). Beside the streets: `power=tower` and
  `power=pole` (one reading, `poles_of`, which `poles` hangs lights on), the lines' wires hung as curves (a pole with no
  mapped line wired to its nearest within a span — guessed), walls, fences and hedges by kind and `height` (a
  fence's pickets only near a route), bus stops (post at the kerb, bench and shelter where the map says, the walk's
  1.2 m kept), and along a main street the backs of homes walled or fenced as seen on that stretch (guessed). Each
  standing thing is tested against the streets as the tiles draw them (roadway, deck, a walk's clear width) and moved
  or left out; `index.json` `frontage` holds the audits (map and the two routes' corridor) and the same counts by the
  rule before round 7 (`before`).
- **Freeways' cross-sections and terminals** (round 7, `data/xsec.py`, facts in `data/freeway.json` marked seen /
  guess; notes/w7-freeway.md). AS BAKED NOW (`xsec.SHIFTS`, `xsec.TABLE` False; `world.DESCRIBE_ONLY` True) no
  carriageway is moved and the shoulders are the old ones — the rule below is in the code, measured by the audits,
  and was baked (bakes 3–6) but held 37 routes; the terminals are described. The rule: every one-way freeway and ramp is laid from the map: its lanes (3.66 m, HDM 301.1) where
  its `placement` puts them — or, where the map does not say, so that the edge away from a third way at a join (else
  the left) runs on unbroken —; its shoulders by HDM Table 302.1; the two directions of one road kept the median's width
  apart (I-405: 5 m, seen), the median paved with a concrete barrier down its middle where it is no wider than 12 m; a
  lane added or dropped tapers as one lane on its own side at 50:1 (HDM 504.2(3)); lanes concrete, shoulders dark
  asphalt. A ramp's lanes where it meets its freeway are the freeway's outer lanes, eased to their own place; where two
  decks that meet at a node lie side by side each is drawn only on its own side of the line between them (a ramp to
  its freeway's deck edge, two ramps to the middle between their lanes). The tiles' deck points lie on the lanes'
  middle; a point's bits 32–39 / 40–47 say how far its lanes' left / right edge is drawn in, bit 31 a median barrier
  on its left edge. `index.json` `xsec` audits it (steps at joins and terminals, the directions' paving overlapping,
  lanes out of 3.3–4.0 m) and `xsec_steps` lists each step.
  **Terminals** (`index.json` `terminals`, for the paint of entrances and exits): one entry for every place a ramp
  meets its freeway or another ramp at a node and the two lie side by side —
  `kind` (`entrance`, `exit`, `ramps join`, `ramps part`), `node` [x, z] (where the map's lines meet), `side` (the side
  of the main road the ramp is on: `right` / `left`), `main` {way, name, ref, lanes} (the freeway, or the other ramp),
  `ramp` {way, name, lanes}, `side_by_side` [x, z] (on the ramp's near lane edge, where its lanes stop overlapping the
  main road's and begin to run beside them — null if they never overlap), `nose` [x, z] and `nose_main` [x, z] (the
  physical nose: where the two travelled ways' edges are 7.0 m apart — HDM 504.2's 23-ft point; on the ramp's near lane
  edge and on the main road's lane edge), and polylines ordered from the node outwards, every point world [x, z]:
  `line` (the line the two surfaces share: the main freeway's deck edge, or the middle between two ramps' lanes),
  `main_lane_edge` (the main road's lanes' edge facing the ramp — where its edge line or the dotted lane line goes),
  `ramp_lane_edge` (the ramp's lanes' edge facing the main road), `ramp_outer_edge` and `main_outer_edge` (the two
  outer edges: the ramp's lanes' far edge, and the main road's lanes' far edge). Points are taken every ~6 m along
  the ramp, out to 250 m from the node, where the two run within 12 m of each other or the ramp is drawn in.
- **The paint of entrances and exits, and the freeway's signs** (round 7, `data/paint.py`; notes/w7-paint.md). Laid
  by the bake ONLY from the terminals' descriptions and the decks as the tiles draw them, so it follows the decks
  wherever they are laid (CA MUTCD Part 3 = MUTCD 2009 3A.05, 3A.06, 3B.04, 3B.05, 3B.24, Figures 3B-8 B and 3B-9 C, read;
  the sizes of signs GUESSED). No deck line is painted where it lies on another road's lanes (a deck point's bits 51 /
  52: no left / right edge line on a segment with either end flagged; a tile's `fn` [piece, segment, …]: a ramp's lane
  lines left out); at each terminal from the taper's end to the theoretical gore a dotted line (an exit's edge-line
  extension 2 ft in 8, an entrance's lane line 3 ft in 12), from there to the physical nose two wide solid white
  channelizing lines with white chevrons between them, their points towards the traffic that comes. A tile's `fp`:
  [colour 0 white / 1 yellow, then triangles x, z (cm in the tile), the deck's height (cm)] — the page lays them 0.4 cm
  over the deck's lines. `fh`: deck pieces whose line between lanes 1 and 2 is the carpool lane's double wide white
  line (the map's `hov:lanes` beginning `designated`). `fs`: the freeway's signs — [kind, x, z (cm), the road's height
  (cm), its heading (0.1°), the post's distance from the lanes' edge (cm), words…], 0 the entrance package at an
  on-ramp's foot, 1 an exit's overhead panel on one post with the next exit's advance panel, 2 the gore's EXIT panel;
  tiles.js draws them, its letters in one function (`signFace`), plain letters, no shield. `index.json` `paint`: the
  audits (lines on another road's lanes, edge lines across a ramp's mouth, terminals painted or not and why, loose ends,
  paint off the decks, the signs' counts and the places no post could stand).
- **Plants.** `engine/plants.js` builds every tree, palm, shrub and hedge of every place the way real-time worlds
  do: a crown is cards all the way in — sprays of leaves cut out by alpha (alpha test; alpha to coverage where the
  screen is multisampled) on its skin, fewer, bigger and darker ones in its shade, and nothing solid inside (the
  first build had a dark lump there, which showed through as a green ball); the cards are lit as one rounded mass
  (the crown's dome's normals), darker inside and underneath (painted on the vertices), with a share of light coming
  through, the leaves on a crown's far side dimmed, and no mirror of the sky in any of them; a shrub is a mound of
  sprays, a clipped hedge a rounded, slightly uneven run with sprays all over it (no box, no ball); one
  atlas drawn on a canvas (no photograph), whose mip levels are made cell by cell so that a spray keeps its cover
  from far; wind in the vertex shader; one material for all of it. Kinds: an Indian laurel fig, a round-headed
  street tree, a gum, a Mexican fan palm; shrubs and clipped hedges. In a world a street is planted with one kind
  (`TREE_KIND` where a place knows it); a far tree is a dome of a few big sprays of the same leaves (26 cards, 14
  beyond 140 m), and within 105 m of the eye each is taken into a pool of its kind and drawn in full (a palm gets
  its head of leaves) — some 40 k triangles and four draw calls at most.
- **The streets' trees are grown** (`woods: true` in a world's `place.js`). `places/south-bay/data/woods.py` grows each of the
  thirteen kinds and both palms once: limbs that reach for the air they can have (`places/getty-villa/data/trees.py`), leaves on
  boughs painted leaf by leaf, each corner as light as the sky over it lets it be; its size is one crown's reach and the kind's own
  height, so a square's list of trees means what it meant. `python3 woods.py <folder>` writes `woods.webp` (the boughs), `woods.bin`
  (the shapes), `fars.webp` and `farn.webp` (each kind from far as one picture, and which way every dot of it looks); the four lie
  beside the tiles. The two sheets carry their smaller copies with them, each with its spray's cover kept (`chained`). `engine/world/woods.js`
  reads them; `tiles.js` draws a tree whole within 46 m, plain to 105 m, and from there on as its picture turned to the eye: every
  tree and palm's head of a square in one draw call. A tree set by hand (`treeAt`, `palmAt`) is one of these too where a world has
  them (`GROWN`, `dressed` in `engine/plants.js`). How dark and how grey leaves are beside a road by day is held to two of his own
  pictures (IMG_0918 in the sun, IMG_7080 under cloud); in the drawn look they are as green as one draws them.
- **The cars' bodies** (`engine/world/carloft.js`): a skin over stations along the car (width, underside with an arch over each wheel,
  shoulder, roof), the windows, lamps and grille laid on it; four kinds, no make's. Within 42 m some 3,200 triangles, beyond some 430.
  What a point is (`paint`: 1 paint, −1 glass and lamps, 0 tyres and trim) says how it mirrors the sky. Under each lies the dark that no
  light reaches (`fleet.js` `shade`).
- **Sites.** A place built by hand stands in a world whole, in a group of its own (`sites` in the world's
  `place.js`): the hotel of El Segundo with its lots, its buildings and the shops next door; and the parking
  structure at 940 N Nash St where the drive to work ends (`places/south-bay/garage.js` from the plan in
  `garage.json`, which says what each number rests on and what is guessed: how its floors climb); round home in
  Torrance (`places/south-bay/anza.js` from `anza.json`: the walled alley behind the building with the buildings'
  backs on it, the church's grounds on Emerald, the kerb on Spencer; and his own building whole, `anza-home.js` from
  the plan's `house` — walls laid stretch by stretch along the map's outline, each as Street View shows it, the
  carports under two of its wings, the front on Anza with its canopy, steps and planters, the court and its pool
  — where the drive home ends at the way in with the bins and the car stands in a stall behind it). The map's own block for a site built by hand is
  left out of the tiles (`SITE_WAYS`); a building whose strip on an alley a site builds (a carport under the floor
  above) is built by the tiles without that strip (`CARPORTS`). Its fine parts show only from near
  (`near`). The streets round a site are the world's own, there as everywhere:
  `esa-el-segundo-2015/town.js` draws no road, walk, line, crosswalk, median, street tree, light or signal. That
  holds on the place's own page too, where he walks: `world.py` lays the street layer a second time, cut to that
  place's ground and with nothing but streets in it, into `places/esa-el-segundo-2015/streets.js` (six squares, some
  45 kB, inlined in the page), and `tiles.js` builds those squares at once with the same builder — so the street
  walked along there is the street driven along in the world. The few cars of that page keep lanes written the same
  way (routes along Sepulveda and Mariposa: `LANES`), stop at a red light, decide once at a yellow one, and wait
  behind the car in front.
- **20710 Amie Ave.** The apartment house at the corner of Amie Ave and Emerald St where he stayed for a time in 2019
  (the map's "Emerald Victoria": 84 flats on three floors round a court, 1970) is a site built whole
  (`places/south-bay/amie.js` from the plan in `amie.json`, which says for every number where it comes from — the map's
  outlines, the satellite picture, Street View — and what is guessed): its walls along the map's two outlines, a flat
  roof with deep eaves on dark brown outriggers; on Amie Ave the front as Street View has it (balconies of solid cream
  panels edged in dark brown on the two upper floors, panels of dark brown upright boards between them, banks of ivy,
  a tan board fence before the ground floor's patios, the north wing's blank end); its floor a metre over the street,
  with six steps up from Amie to an iron gate under a timber pergola and a dark canopy over the slot to the court; on
  Emerald a deep planted bank, a dark brown board fence and two big trees; the
  court with its free-form pool and round spa on a deck of red brick paving, loungers, big trees, the small house with
  its hip roof of brown-red shingles and the garden beyond it; the lot east of the house with cars nose in along the
  east wing and carports along its far side, one row of carports open onto the drive from Amie Ave, the drive from
  Emerald St open at its mouth. Amie Ave (12.3 m) and Emerald St (12.9 m) are as wide as the satellite picture has them
  (`WIDTHS`), and the site's edges follow the tiles' walks. The
  map's own blocks for all of it are left out of the tiles (`SITE_WAYS`; a building the map has as a relation goes by
  `r<relation id>`). He can walk there (`walk` in the plan, and `amieFloor()` for how high he stands: the house's floor,
  the steps, the public walks at the tiles' height, the lot at the street's; what is solid goes into `shared.solids`).
  The route `att-amie` ends at the gate on the drive from Emerald St and stands the car in a stall of the east carport
  (`park` as the very pose). The mesh helper the hand-built sites share is `engine/world/sitekit.js` (`Acc`).
  The centre of shops on Inglewood Ave south of Marine Ave in Redondo Beach, where he bought groceries at Vons and
  ate at Phở Huế Ơi, is `places/south-bay/hueoi.js`, built from `hueoi.json`. That plan is written by `places/south-bay/data/hueoi_plan.py` (run it from that folder)
  from the map, the centre's leasing flyer and the survey on the conductor's board, with every item's source. It has its lot with its
  stalls painted and cars in them, beds, islands with clipped hedges, lamps, and each building with its covered walk,
  glass, doors and names on plain boards. The row at 4051 is built as the satellite picture and Street View show it:
  an arcade, block piers, a band of teal glass tile, a pink band and a clay mansard. The restaurant's front is built
  light by light, with its one glass leaf (the door into `places/pho-hue-oi`), the OPEN in its transom, its name in
  letters on the wall, the tables and folded umbrellas under the arcade, and the red awning on its west side. The
  map's aisles get no cars from the tiles (`SITE_AISLES`). The restaurant's front is drawn from the same numbers as the
  room behind it: the plan's script reads them from `places/pho-hue-oi/plan.js`. The way in is a concrete apron at the
  signal it shares with W 152nd St, its mouth just south of that street's. It is not in the map: the two routes that
  end there (`att-hueoi`, `anza-hueoi`) wait at the limit line in the left-turn pocket, then draw their last metres by
  hand (`tail`). The walk drops for it (`DRIVES`), and I-405's three ramps that meet Inglewood Ave at grade south of it lie level
  across the street's pavement, as every ramp that meets a street at grade does.
- **Routes and the car.** A route in `routes.json` is a path a car can drive, not a line on a map: the data script
  eases the map's roads into curves, plans the lane (least moving sideways), then drives a car along the lane's
  line (a wheelbase, a look ahead, hands that turn the wheel no faster than a turn a second) and stores what its
  back axle traces — a point every half metre to the millimetre, with its heading and curvature — beside the speed
  each stretch allows, the signals and stop signs, the turns, how far a hand on the wheel may stray, and where the
  street is straight. A route may climb: a part drawn by hand (`head`, `tail` with heights) takes the car through a
  gate (a control of its own: a full stop, the arm goes up) and up the floors of a parking structure; the path
  then carries a height for every point, and the car its height and the slope it stands on.
  `engine/world/drive.js` drives it (by itself by default) and takes heading, wheel and lean from
  that path; never from differences between points (that made the car twitch on a straight street). While a route is
  driven he may skip ahead as in a video: *Tua 500 m* (the page fades for a moment and the car is 500 m further along its
  lane, never closer than 30 m to the end) or *Mốc* (the route's checkpoints: where the street's name changes, its
  `names`, and the end). The car lands at the speed the drive's own profile has there — what the street and the bend
  allow, and no more than lets it stop gently before whatever lies ahead that may stop it (`speedAt`) — with the wheel,
  the lean and the pitch the road there asks, and drives on by itself; the checks hold the five seconds after each jump
  to the numbers stated there (3 m/s², 3 m/s³, in the lane, no red light or stop sign run). A route with no stall of its
  own (`park`) ends at the stall of the spot the atlas gives it, so that every drive ends the same way: the page fades and
  he stands beside the parked car. `camry.js` is
  the cabin of his black 2014 Camry, drawn in a pass of its own over the world; `headunit.js` the screen in the
  middle, which plays his own lists from Sonic Hub's music library.
  **From place to place.** The routes are made BY RULE from data: the places and their spots are the atlas's
  (`atlas/atlas.json`, the one source), and what only driving needs is `places/south-bay/data/driving.json` — per place
  how the car leaves (`leave`: the hand-built way from the stall to the street, its gates and the signal it waits at)
  and per spot how it arrives (`arrive`: the hand-built way in, or `kerb` — the one generic manoeuvre: the route ends
  on the street, the car stands by that side's kerb nose the way that side's traffic goes, he on the walk beside it),
  the arrival's words, and the ways he NAMED between two places (`ways`: the words he reads and the stages of streets,
  named once in `stage`). Numbers a site's plan computes stay computed there: the file points at them (`@garage.json#gateX`,
  `@garage_ways#down`). For every place of the region with a car spot (its way out) to every car spot of every other
  place (`world.py make_routes`): each named way between the two, else the quickest streets (its way out's stages,
  any road, its way in's stages); a route the map gives no way for is held with why. A place the atlas gives only a
  point (level 1: `at`, no spot) is given its spot by the bake: at the kerb of its street (`street`, else the nearest),
  on its side, where the streets' own kerbside parking may stand (a stretch of kerb with walk behind it, its ends 6 m
  and more from a crossing's kerb), he on the walk beside the car, looking at the place — written to
  `world/places.json` in the atlas's shape of a spot, with `walk` (the piece of walk he may walk on there); the page
  and the list read it where the atlas gives no spot (two places in one block, their pieces of walk over one another:
  he is at the one whose own point he is nearer to — `foot.js` `walkAt`). A route's id is
  `<from>-<to>[-<via>][-<spot>]` (the place's `key` in driving.json, else its id; the via's first word only where more
  than one named way joins the two, the spot only where the place has more than one; the eleven made first keep theirs), and it says what it joins: `fromPlace`, `fromSpot`, `toPlace`, `toSpot`, `via` (the
  words he reads), `park` (the stall at its end, for every destination) and `start` (the car's pose at the spot it
  leaves). Where the map draws a ramp across a street's or a freeway's lanes — an exit begun at the freeway's middle
  line, a ramp joining it there, a ramp's mouth drawn from a street's middle line — that stretch is no lane: the
  car's line takes the ramp from where it has left the lanes and turned onto its own course. The S that joins a ramp
  to its freeway lies where their pavements are one: laid further on along the merge until it keeps within 0.5 m of
  them (of those, the gentlest). Where a ramp runs on into a wider one that another ramp joins side by side, the car
  keeps to its own ramp's side. The bake audits every route as the checks measure it — off the pavement by more than
  1 m, the path through a parapet (rebuilt from the tiles' decks), a wheel with no deck under it or with a kerb or a
  parapet under it (the checks' rays down at the six wheel points, every 0.5 m, from the decks as the page draws them:
  `data/decks.py`) — and how it drives: `tools/route-feel.mjs` drives every route by itself with the page's own driving
  (`engine/world/drive.js`, the signals of `engine/world/signals.js`, the clock from 0, 0.05 s a step as the checks
  step it) and measures what the routes' checks measure of a driven route (the speed, the lean, the straights, the
  wheel's swings and rate, how fast the sideways push grows, the pedals, the stops, the red lights, the lane, the slope
  in the parking structure and over the freeways), against the limits in `tools/route-feel.json` — the one place the
  checks read them from too. A route that fails is held: built, not offered (`index.json` `held`, with why — for the
  feel, the measure, its limit and where); `index.json` `feel` keeps each built route's measures. A route
  with no more than 400 m of straight in all is measured on its longest straight, the bounds the same, if that has 120 m;
  with less it is named as not measured there (`straightOf`: the conductor's ruling of 23/12/2026, the 120 GUESSED). Without node the
  bake fails; it never skips the measure. The red lights are measured over every start clock, not from 0 alone
  (`reds()`, round 7): a drive is a function of its start clock, and where the car stands (the route's start, a stop
  sign, a gate) it forgets how it came, so the route is driven in runs from each such place to the next, each from
  start clocks every `red.step` (0.5 s) over the signals' whole 64 s round; a nose `red.line` (0.6 m) past a line on
  red from any of them holds the route (the line, the signal, the run, the first clock, the speed, how many clocks;
  `index.json` `feel.<id>.reds`, `route_audit`). The driving's own rule at a signal (`drive.js`): red, it stays
  behind the line (CVC 21453); a yellow is decided once, when first seen — it stops if it can stand behind the line
  braking at an ordinary 3.0 m/s² (the foot's push growing as it does), else goes on if at its speed the nose is over
  before the red, else stops at its hardest 3.6 m/s² if that stands it behind the line, else goes on; gone on, it
  keeps the speed that clears and is not stopped by the red (CVC 21452).
- **On foot, and through doors.** Where a drive ends at a stall the page fades and he stands by the car — and *Tới
  ngay* (the panel) puts him at any spot of any built place, on foot, the car parked at the spot's stall when the moment
  has a car (none in 2015: he walked); *Xuống xe* gets him out where the car stands; from there
  `engine/world/foot.js` lets him walk and go in. There is ONE walker for the page — `engine/nav.js`, the hands of a
  place (the left thumb's stick, a drag to look, a tap on the ground, the keys), told what it walks in. A site says
  where he may go round it: `walk: { area: [[x0, z0, x1, z1], …], floor?, speed?, tapRange? }` on its entry in `sites`
  (world metres; the union of the rectangles holds the walker's middle — or, where the ground does not run with the
  map's axes, of outlines with holes, `{ rings: [[x, z, …], …], box: [x0, z0, x1, z1] }`, a point being in one when a
  ray from it crosses its rings an odd number of times: Cebu's, `engine/nav.js` inPiece), and puts what stands in his way into
  `shared.solids` while it builds (boxes `{ x0, x1, y0, y1, z0, z1 }`); his own car is in his way too. The hotel's area
  is computed from its plan (its lot and the ground walkways round the three wings, the stair towers cut out — the floor
  above is reached by the door of 2015's room at the foot of the stair nearest it); the parking structure's is its third
  floor round his stall, flat at its own height, its parked cars and columns solid; a piece of a street's walk where a
  spot of the atlas stands (Nash St, Spencer St, Emerald St) is an entry with no building of its own (`walkOnly`), its
  band as the tiles lay it. Where no site has an area he stands and looks. A door is an entry of the world's
  `interiors: [{ id, place, door: [x, y, z], out: [x, z, heading°], name?, from?, to? }]` (South Bay builds it from the
  atlas: a door is there only in its own years) — `place` an ordinary place, as under
  "What a place is", which also keeps its own page. The door's bright dot shows from across a lot; a tap on it (with
  nothing solid of the site between) and the page fades, the place is built in the dark — its own scene, light,
  walker, dots and cards (a slip of this page) — and he stands at its `views.cua`; its hours are the world's three
  (`sang`, `chieu`, `toi`; a place that lacks one shows its nearest earlier). A touch on its dot `ra-ngoai`, or the
  button under the name, and he is out again at `out`: the place is given back to the card (geometries, materials,
  pictures, its lights' shadow map and surroundings — all but what the world still wears itself), the renderer is
  the world's again, the hour is the one it became inside, the car and the drive are as they were. While he is
  inside, the world is neither stepped nor drawn: a frame costs the place alone (the world's squares stay in memory,
  so that the door opens back at once; only the plants' clock, `plantTime`, is the place's to run if it has trees of
  its own outside its glass — the world sets it again on the way out). A site's own bright dots (`ctx.hot`) open what its live object's
  `card(id)` gives. `window.__world` has what the tools need for all this (`foot`, `footTo`, `walks`, `doors`,
  `enter`, `leave`, `inside`, `walker`).
- **A world walked on foot only** (Cebu). A region whose ways hold no car has no route: its `routes.json` is `[]`, its
  `place.js` says `start: { route: null, hour }`, and the page opens on foot at the first place of the moment (the
  atlas's order) — no car is drawn, the screen with the music is never shown (`music: null`). Everything else is a
  world's as above: the tiles round the eye, the sites, the doors, the panel. A place that sees far from its own scene
  (a city from a high window) may move its camera's near plane out a little (`near` beside `far` on the place: the
  depth of what is far).
- **Checks.** `places/<id>/checks.mjs`: each route driven end to end with the rules kept, and driven like a car — on
  a straight street the wheel, the nose and the body hold still; the wheel changes direction fewer than 12 times a
  minute (2° and more: the steering reversal rate); the foot does not hunt between the pedals — the wheels off the
  kerbs, the frame under the ceiling measured on his telephone (460 draw calls, 1.2 M triangles in view), both
  telephone layouts; and the streets themselves: their own rules kept, no face inside out, every round corner
  beginning where a walk's kerb ends, no centre line stepping between two ways, the car on the right of the line
  at the hotel's way in; the parking structure (a full stop at the gate and the arm's answer, the slope coming and
  going gently, a deck within 9 cm under every wheel, clear of the cars in the stalls); the plants (drawn leaf by
  leaf near the car, each once; the leaf pictures keeping their cover level by level); on foot (whatever sites say
  where he may walk and whatever doors are listed: a place's pace, the eye still at 1.52 m, never out of the area
  nor nearer a solid than his radius, a tap on the ground walked to, a frame under the ceiling; in by a door and
  out again with the hour, the car and the drive as they were, the card holding what it held, nothing of the world
  drawn or stepped meanwhile; on a telephone the thumb's ring, a card and the buttons clear of one another). A
  picture cannot show a twitch: what moves is checked as a series in time.
  `tools/worldfeel.mjs` prints those figures for one drive; `tools/worldshot.mjs` photographs a world along a route;
  `tools/worldtop.mjs` photographs it from straight above (a plan of any spot, cut at any height: the way to see
  what the streets are); `tools/worldfree.mjs` from any point towards any other;
  `tools/stations.mjs <list.json> <outdir> [hour]` photographs a list of stations, 512 × 384 each — from an eye towards a
  point, or from above — in the plain picture or (`LOOK=hoat-hinh`) the cartoon look; `tools/walksweep.mjs` walks a walk
  zone by machine, on foot or on the scooter, and says of every stop and pass what drawn thing it was; `places/<id>/data/plot.py` draws
  the data as a map.

**The walk zones** (`zones: true` on the world; a list — `data/walkzones.json`, one row each: the streets that bound it, by the
map's names, or a `ring` of points: ten small ones lie round the places he ate and shopped at, from the kerb to the door. The place's `data/walkzone.py` writes `world/zones.json`, the index, and `world/zones/<id>.json`, each zone's
ground; run again after a bake — with no map file it keeps the zones' edges. The page fetches a zone's ground when he is on
foot within 300 m of it, and never at the wheel): out of doors he walks and rides the scooter anywhere in one.
Closed in the data are buildings and water only. Everything else that is drawn solid stops him by what the tile's builder
notes as it draws it (`engine/world/solids.js`; only the tiles a zone touches note any): a wall or fence by its piece, as
thick as it is drawn — lying over a drive for half its length or more it is a gate, drawn shut and shut; a mere end over a
way, and anything over a street or a walk, is cut at the way's edge; every box between shin and shoulder (posts, poles, cabinets, a building's posts and stairs); a
trunk at its waist's thickness; a parked car by its shape; and what a site draws outside its own walk area. A site whose floors lie one over another (the parking structure) gives its
walk area a `floor(x, z, y)` that picks by his height, and `wheels: true` where the scooter may go up. The line
above the picture names the site whose own area his feet are in (its `name`, or the atlas's for the place it belongs to);
between sites the last one he was in, and before any the place he chose. A new kind of
thing drawn with the builder's `box` while `KIND` is set is solid with no more work. The walker goes round what he meets
where a way lies open within 1.1 m (`engine/nav.js`: goRound). `tools/walksweep.mjs` measures all of it against the
drawn triangles; `tools/walkflood.mjs` floods the zone from a street and says what of it he cannot get to;
`tools/walkroute.mjs <zone> <x,z> <x,z> [foot|ride]` finds a way along the drawn sidewalks and crossings and walks it.

**The years' layers** (`engine/world/layers.js`, a world's rows in `places/<world>/layers.js`): the tiles are today's map, one for
all dates; what stood somewhere on some dates only — a field before the offices on it, a building site before its building, a
tower's old name — is a row of data beside them: from when to when, what of the tiles is not there then (`off`), what is
(`add`, in the tiles' own words), what looked otherwise (`set`: a building's colours, a colour on its faces; `off` … `'bars'`: a
crosswalk's bars alone), what was seen and when (`src`) and what in it is a guess (`guess`). A tile a row touches is
altered as it is read, before it is built, so what is drawn, what stops a walker and what a frame costs all follow; a building
taken away takes with it what hangs on its faces; when the
moment moves over a row's edge the tiles it touches are built anew, and on a date no row holds nothing is read or changed.
South Bay has nineteen rows: seven on or beside his walk of 8–9/2015, two round the court on N Douglas St, the rest what changed between 2019 and 2022 round
his homes and on his way to work. What changes too much for a row changes in a site built by hand: `att.js`, the two towers on
Imperial Highway, clothes the tiles' two blocks in their glass and shows the ground before them as it was on the date (`setWhen`):
a building site to the spring of 2020, finished after, its trees grown by 2022; `garage.js` changes the words over its mouths.
A site with no walk of its own that stands in a walk zone says so (`stands` in `place.js`): what it draws there on the day stops him, read again when the day moves
(`solids.js`: `addSite(group, inside, id)`).
`gardena-streets.js` stands the jacarandas of W 157th St and S Cimarron Ave tree by tree, in flower in their weeks of spring and in leaf
the rest of the year; what has fallen lies on the road, the walks and the grass.
`edge.js` is the row of places to eat at 831 N Douglas St with the court he ate in, by his three pictures of 29/4/2021 (`edge.json`: every number
with the picture, the map's way or the street's view it comes from): both rows' fronts, the olives (`engine/plants.js`: `oliveAt`), the lamps, the
tables, his bowl on its day; the tiles' blocks, hedge, board and first row of stalls there are taken out by a row of the layers (`hand`: the site that has built in their stead,
so on foot the ground under them stays closed). `node
places/south-bay/edge-checks.mjs` sends a ray through each thing read in his pictures and asks what of the place it meets, and walks the court.
`node places/south-bay/layer-checks.mjs` checks them all.

Not there yet: more routes and sites, more of the years' layers. Of the streets: corners are left pointed at forks and gores (the script counts them), a one-way roadway widened for turn pockets is laid symmetric about the map's line and can reach into the other roadway (63 such stretches), and an acute
corner between walks of two widths keeps a straight back edge. Of the parking structure: how its floors climb is guessed, its fourth to eleventh
floors are a shell. Of the plants: one street, one kind by lot where no picture says which; date palms and jacarandas only where
they were seen, no pines yet; the lawns are flat colour.

## Looks

A place is built once, as it was: its surfaces, its lamps, its hours. A look (`engine/look.js`) is another way of
getting a frame of that same place to the screen; the two buttons under the hours switch between the plain way
(*Chân thực*) and the looks there are, and the address keeps the choice (`?look=<id>`). One look so far:

- `hoat-hinh` (*Hoạt hình*): as an animated film would draw it. Light from the sun and the lamps falls in three flat
  steps, softly joined; nothing shines or mirrors; carpet, wood and plaster lose most of their grain; every thing gets a soft outline
  in a darker shade of its own colour, full round its silhouette and lighter along its folds; what no lamp and no
  sun reaches leans toward plum; what is bright glows a little.

A place does nothing for a look, and a look changes nothing in a place. While a frame is drawn, each lit material
(`MeshStandardMaterial`) is stood in for by a toon material sharing its colour and pictures (not its relief), and is
back on its mesh when the frame is done, so whatever a place does to its materials through the hours keeps working.
What is drawn unlit (a lit screen, a lamp's glow, the sky, the bright dots) keeps its own material; the whole
picture then takes the hour's exposure and the renderer's tone curve together, so the few things the plain way
keeps out of that curve (`toneMapped: false`) come out a shade softer. The outlines are read from the picture's
depth: no second drawing of the place, a few passes over the screen. The surroundings an hour paints for
reflections (`light.js`) light a stand-in the way they light a matt surface, which keeps a look about as bright as
the plain picture without a setting per place; `tools/lookcheck.mjs` holds every place to that at every hour, and
to getting its own materials and its plain picture back; it holds the place's clock meanwhile (`__world.hold`), so that what moves by itself is not taken for the look's doing, and looks for the
look's outlines in the place's other rooms too when the one it opens on has few to add. A tap on a look's button has the card build that look's
programs on the side while the page goes on, and turns when they are there.

Stand-ins keep what a material does in a program of its own (`onBeforeCompile`: a plant's wind and its leaves lit through,
the garage's daylight): its changes are made first, then the look's. What a surface's sheen gave back of the light on it
(about 2.5 %; a coat — car paint, glass — 4 % more) is kept as a share of every light added to its colour, so a black
dashboard or a black car reads as a dark grey, not a hole; a surface turned from the sun reads its shadow a quarter of a
metre out along its normal, so it lies in its own shadow for certain instead of in stripes of it.

A world's page has the same two buttons under the hours and the same `?look=` (engine/world/app.js). Everything it draws
goes through the look: the tiles' ground, roads, paint, buildings, trees, palms and cars, the sites, his car, and the
cabin, drawn over the street into the look's buffer with its depth cleared, so it gets its lines too; on foot, from a
tool's eye (`from`), and inside a place behind a door (the place's own scene) alike. Only the plan from above (`over`, a
tool's, orthographic) is drawn plainly. The look reads the lights of whatever it draws each frame. The choice holds
through a jump, a door and back out, and the panel's links to other pages carry it. Off, the world page draws exactly as
before. `places/south-bay/look-checks.mjs` holds the world to it: it opens, drives and walks in the look; every lit
material drawn is drawn by its stand-in, the plants with their wind; nothing turns black; the buttons, a jump, a door, the
links; and a frame in the look costs at most 1.5 × the plain one's calls (the look adds its passes over the screen,
about 7 calls, to the scene's own; the triangles are the same).

A new look is an entry in `LOOKS` and its settings in `SET` (and, if it draws lines or light another way, its own
pass). A page can be made to open in a look when its address names none: `<html data-look="hoat-hinh">`.

## Build, run, test

```
npm install
npm run build              # → dist/  (--min to minify: node build.mjs --min)
npm start                  # serves dist on $PORT (3000), on this machine (Railway serves it with Caddy)
npm test                   # build, then every check for every place
node tools/site.mjs http://127.0.0.1:3000     # the site as served: the list, a place opened from it
```

The tools need Playwright and Chrome (`PLAYWRIGHT`, `CHROME`, see tools/lib.mjs) and serve three.js from
`node_modules` in place of the CDN (a world's page is served from `dist/` under a made-up address, since it fetches
its data as it goes). They also answer the pages' own two Google addresses with the same type from npm (`@fontsource/*`), and stop
if it is not in: the face a browser falls back to is narrower, and what is measured in it is not what a telephone shows.
`node places/south-bay/cut-checks.mjs` follows the changes of scene from page to page as a telephone does: a drive out of the ground and back in, the doors that lead to a page of their own.

`node tools/phone-checks.mjs [place …]` lays every state of every page out on telephones, 320 to 430 px wide and on their side:
no button outside the page, nothing over anything by half, no words cut, every button 40 px high. An opened sheet or card
stands under the top of the page (`--top`, `--head`, `--bar`: measured by the page) and scrolls inside. `tools/shot.mjs` photographs a place from its views or from given poses;
`LOOK=hoat-hinh` draws it in a look, `DPR=2` as a dense phone screen shows it. A place's page is one self-contained
file (script inline, three.js 0.170.0 from cdnjs), so `dist/places/<id>.html` also works on its own, opened from
disk or published as a single page.

## Deploy

Its own Railway service, like the other folders: root directory `sonic-hub-world`, health check `/`. The
`Dockerfile` builds with Node 24 (`npm ci`, `npm run build`) and hands `dist/` to Caddy, which serves it as `npm start`
does here (`Caddyfile`: an address without `.html` is the page of that name, `places.json` with CORS, every file
checked again on each visit). `sonic-hub-web` finds it at `VITE_WORLD_URL`, or by default at
`https://sonic-hub-world-production.up.railway.app`.

## esa-el-segundo-2015: what it rests on

- The four photographs of the studio of 21/9/2015 at 19:15 California time, the walkway and lot at 09:47 the next
  morning, the walk east along Mariposa to the Green Line (09:52–09:59), and the iPhone pictures of August and September
  (Fsoft → [2015.08] Onsite 2015). The DirecTV badge from the trip's scanned documents. The desk of Sonic Hub for
  that moment: Asus N56 on Windows 8.1, iPhone 6s.
- Streets, footprints and heights from OpenStreetMap (© OpenStreetMap contributors, ODbL; `data/osm2js.py` →
  `osm.js`), the lots and roofs from satellite pictures looked at but not copied. No logos: shop names are plain words.
- The studio's inside is measured, not eyeballed: a camera was fitted to each photograph and every edge carried back
  onto the plane it lies in (`plan.js`: `IN`; the story is in `EVIDENCE.md`). To stand a render beside the photograph
  it should match, give the screenshot tool the lens: `FOV=54.43 PLACE=esa-el-segundo-2015 node tools/shot.mjs cmp 1200
  900 phong toi` (54.43° is the Canon's 4:3 frame at its widest; the views `phong`, `tu-guong`, `giuong`, `hanh-lang`
  and `bai-xe` stand where photographs were taken).
- `places/esa-el-segundo-2015/EVIDENCE.md` says which photograph each part rests on and what is a guess (the bathroom's
  inside; the closet; small things on the counter; the fence's north end; the corner pad; the second girder north of
  the station). Cars are instanced (`cars.js`), street trees merged in bands of x so that what is behind the walker is
  not drawn; inside the studio the far plane comes in whenever neither the door nor the window is in view (`place.js`:
  `sight`); `node tools/stats.mjs` (with `PLACE=`) prints the triangles per part.

## van-bao-507: what it rests on

- Two walk-through films of 9 June 2013 in the hub's archive (Hydrocity → [2013.06] Van Bao Home): the flat, and the gallery
  with the stairs; photographs of the flat from 2008 to 2014. Every room was measured out of them (December 2026): the
  camera's place in each frame first, then the walls, then the model photographed from the same places and held
  against the frames. `places/van-bao-507/EVIDENCE.md` has the table of rooms, the north, what each part rests on and what is
  still a guess. Read it before moving a wall.
- **Its shapes and its light are files** (`places/van-bao-507/world/`, read by `engine/glow.js`), not code in the page: a set
  is `flat-<set>.glow` with, for each hour, `flat-<set>-<hour>.glow` and `.webp`. To move a thing: change the maker
  (`data/make/`), bake, ship. `solids.js` comes with the shapes. The numbers in these files are packed (`steps` in the head:
  each written as its step from the one before, the bytes of a kind together, then gzip), which halves them.
  The light's picture keeps 255 steps in squares of sixteen: on plain walls (no `map`) the page reads it round about as well (`glowHere`), so the squares do not show.
- **The eye** opens and balances its white room by room, hour by hour: `eye` and `white` in the head of `flat-<set>-<hour>.glow`;
  `place.js` eases toward them (`WHITE` in `engine/glow.js`: what all light read there is multiplied by; the estate sets its own).
- What was set after the light was made, by laying the page beside the film (paints, the blind, the towers in the west) is in
  `data/make/refit.py`: `ship.py` and `ship_hn.py` pass every file through it. Seen from the rooms, the estate's evening is held at the
  share the rooms' own light was made for (`OUTLOOK` in `place.js`, `dim()` in `ha-noi/round.js`).
- **It changes with the year**: four sets of what stands about in it (2008, 2009, 2012, 2013: each drawn after the pictures of
  its time); `era.js` says which one a year is shown in (`SET`) and what is laid over it (`OVER`: the machine of 2005). Dots and
  solids follow the set (`plan.js`: `DOTS_OF`, `solids.js`). Only the set in view is fetched, once the slider rests.
- What is seen from its windows, its balconies and its gate is the estate (`places/ha-noi/round.js`, sets `fifth`, `far` and `pho`).
- The desk of Sonic Hub (`/api/desk/at`, read for 15 June of each year): PC Win XP until 9/2008, Fujitsu FMV
  10/2005–9/2008, HP Pavilion from 9/2008 (Vista in 2009, Windows 7 from 2010), Nokia Series 40 from 2006, and the
  wallpapers. One picture on the screens is real: his own bus-27 photograph, the wallpaper of 2011–2012 (`photos.js`).

## ha-noi: what it rests on

The housing estate at 32 Vạn Bảo as it stood in June 2013: a world on foot (`engine: 'world'`, no routes, an empty list of
tiles), in **flat 507's own axes** but for one step: measured from the stair, 507's gate stands 34 cm further east and 32 cm
further south than in the flat's plan (`FLAT` in `walk.js`), and the flat hangs the estate back by as much. EVIDENCE.md of
`van-bao-507` covers it too.

- **Six sets** (`round.js`), fetched only where they are seen: `fifth` (the fifth floor's gallery, hall and upper flight) and
  `far` (the block's outside, the yard, the neighbours, the skyline) first; then `pho` (Vạn Bảo before the estate, both its sides,
  which nobody sees from the gallery; its light lies on `far`'s page: `head.page`, `data/city/make/halve.py`), `home` (507's
  balconies from outside), `lower` (floors 4 to 1) and last `xe`. The flat's page does without `home` and `lower`. In the world the
  flat borrows what is there (`around()`). A seventh, `ngo`, is the way to the block behind (below); it is fetched only from the street.
- **Only what shows from where he stands is drawn.** Down on the ground a corner hides most of what lies round it. Rays sent out beforehand from every three metres of the ground he can walk on say what is seen
  from there (`data/city/make/sight.py` → `sight-table.js`, read by `sight.js`); `far`, `pho`, `ngo` and `home` are cut into a few rooms by it, and of those only the ones that show are drawn; how
  they are cut is weighed by what a frame costs, so that the heaviest views (the mouth of the lane, the street before the house) gain most. What the table does
  not know is drawn. The same table says from where the pieces of the city made anew for other years show (Liễu Giai lies 200 m off, behind the houses: *A street in other years*, below), so that they are not drawn
  for nothing either. No picture changes by it. **Whenever one of those sets is made anew, or such a piece near here, the table is too**: it is the last step (`sight.py`, three minutes).
- **What goes by**: `xe` holds motorbikes with their riders and a bicycle, each a part of kind `ride` with its pace and its lane;
  `drive()` sends them along the street, round whoever stands in it; by night their lamps are lit.
- **Walking** (`walk.js`): rectangles and outlines for the ground, `floor(x, z, y)` over the storeys and the flights; what the
  walker cannot pass is `solids.js` (written with the shapes) and the yard's own list.
- **The door**: `inside[].gate` in the atlas is the strip before 507's gate; walked at, or its dot touched, the page fades and
  he stands inside; the flat's files are fetched ahead once he is on that stretch of gallery. While a site or an inside says
  `live.waiting`, the engine keeps the black down.
- **The eye**: how open a camera is, for each part of the way and each wind, comes with the light (`eye`, `box` in
  `fifth-<hour>.glow`; the rule and what the film says to it: `eyes`, `FILMED` in `bake_out.py`); `place.js` eases toward it, and
  balances its white as the film did (`BALANCE`). The sky is drawn in the same scale (`sky.gain`, `sky.js`); where the eye is
  wide open, `scene.userData.openSky(k)` (`engine/light.js`) lets only that much of the sky's own light through, so that it
  does not burn out behind a dark gallery.
- Its years run from 1993 (the grandmother's house) to 2023 (the flat at Nàng Hương). The flat has those from 2005 to 2013. Out of doors the city stays as of June 2013, but for what was made as it was from year to year: the Lotte tower, the
  Nguyễn Bá Ngọc school with Đội Cấn before it and Liễu Giai (*A street in other years*, below), the THCS Thống Nhất with the lanes behind it, the sports school 10-10 with Núi Trúc, Nam Cao and Trần Huy Liệu, the Phan Đình Phùng school, Đại học FPT and its street, Văn Miếu and the streets round it, Hồ Gươm and its streets from 2000 to 2018 (*Hồ Gươm through its years*), four streets with their landmarks
  (*Four streets, year by year*), Thống Nhất park, Thiền Quang lake, Kim Liên and the station (*A quarter of its own*), from which one sees the houses of the rest of the city lower in earlier years; and the traffic (`traffic.js`: `YEARS`).

### The way to nhà 222C

`places/ha-noi/buildings/ngo-34/`: from Vạn Bảo into **alley 34** (a hundred metres to the west), up **lane 260** (sixty to the north), into the **lane before nhà 222C**, the block that fills the view from the
fifth floor's gallery, to its **third staircase**, the innermost. Walked into, the foot of that staircase leads into `places/cau-thang-3`.

- **One set**, `ngo` (some 500,000 triangles, 4 MB with an hour's light), made and lit like the estate's (`places/van-bao-507/data/make`: `ngo.py`, `bake_out.py`). It is fetched when he is down in the street near the alley's
  mouth or in the alleys, and drawn only from there (`near`). From the galleries one sees the same houses plainly, with the lane's garden walls and trees: the node `beyond` of `far`, put away while `ngo` is drawn.
- **Its ground** is `ground.js`, written with the shapes (`waynet.py`): outlines he may walk in, what stops him, and `PLOT`, the ground the city gives up for it from the beginning (`streets.js`). At the west corner and at
  the north end of lane 260 his way runs on into the city's own.
- **What it rests on.** Street View, laid out squarely. Alley 34: its two ends (the first twenty-five metres, and from some sixty metres in to the corner) from six spots of September 2018, the stretch between from April 2022.
  In those three and a half years several fronts at the ends were built anew (shops in place of the corner court of number 2, new houses at 22 and 30, a café behind the ochre wall): the older ones are drawn. Lane 260 from eight spots of
  September 2018, the lane's mouth (the crèche with its bright fence, the banyan, the keeper's hut, the iron gate with the block's number, the eating stall under its orange sheet, the music school at the corner) from three of 2018 and 2022. There
  are no earlier pictures. What looks older than 2013 stands as it is there; what opened since keeps its walls and loses its name. The model's sheets laid over the real ones agree to 0.3–0.6 m, at the alley's two ends to about a metre along it.
  The end wall toward the estate is the film's of June 2013.
- **Guessed**: that it all looked so in 2013; the front of number 22, a building site in September 2018; most of the block's face to the lane (one picture shows its west end only, slantwise) and what stands across from it; where exactly the three staircases are along it; the
  small alley off alley 34 beyond its first sixteen metres; the backs of the houses.
- **By night** three lamps burn in alley 34, one in lane 260, one in the block's lane, where the pictures show them; the lamps of the streets outside the plot shine in (`data/city/make/seam_ngo.py`). Who is at home is a guess, window by window by the
  dice (`refit.py`: `evening`); the rooms one looks into, and the empty glazed ground floor of the office at the corner, are drawn (`rooms.py`), no photograph is in them.

### The streets of Hà Nội

Round the estate lies the city, as of June 2013: every street of the map between 20.95 and 21.10 N, 105.74 and 105.89 E (some 15 by 15 km), seen
from outside; of the alleys those of the estate's own quarter (Vạn Bảo, Đội Cấn, Kim Mã, Giảng Võ, Liễu Giai) and a choice of others.
`places/ha-noi/data/city/README.md` says what it is made from and how.

| file | what |
|---|---|
| `engine/city/city.js` | the city: squares of 200 m round whoever walks there (`reach` 620 m), one material for all houses from afar, the parts of the kit as they are built within `nearReach` (34 m) of the eye, in cells of 20 m that come and go through a sieve of dots, the ground and the water, the eye's rule (`eyeAt`). It knows no town: the region hands in its rules and hours |
| `engine/city/work.js` | in a Worker: a square's numbers → houses, ground, light, where one may walk |
| `engine/city/relief.js`, `heights.js` | the heights of the ground: a wide net of 8 m, pages of a finer one where the ground needs it, two levels where a wall holds one over the other. `heights.js` reads the file and says how high a spot lies (for the page and, without a browser, for the checks); `relief.js` gives the same to the shaders. The squares' own shapes are lifted as they are made (a house stands level, on the higher end of its front, its walls going on down where the ground falls), whatever is set out by the thousand in the vertex shader (`onGround`), a building with a plot of its own by `land.rise` (`building.js`: all it knows of itself stays in its own metres), a street baked beforehand corner by corner as it is loaded (`plot.js`, `glow.js`: `lift`). A floor's height (a spot's fourth number, `footTo`) is told in the building's own metres, and `foot().level` gives it back in them; `foot().feet` is where he really stands |
| `engine/city/trees.js`, `shade.js`, `things.js`, `belt.js` | the trees: near by each in its own shape and with the bark of its kind, from 46 m on a picture of it from the side, both with the light its crown lets through to each of its points; the shade they throw on streets and walls; poles, lamps (one lot of a sort for all the squares, in full only near by) and wires; the city beyond the squares (blocks of 50 m, towers) and the tower cranes over what was going up |
| `engine/city/street.js` | what stands and is painted on the streets: names on their plates, house numbers, crossings, traffic lights, bus stops, hedges and railings, tea stalls, pots, bins, people who sit, stand and walk. Five draw calls in all. `ahead(x, z, heading)`: the light before whoever drives there |
| `engine/city/traffic.js` | what goes by: motorbikes above all, bicycles, cars, buses, each choosing its way at every junction, keeping clear of the others and of him, stopping at the lights; and the motorbikes parked before the shops. Up to 420, two draw calls |
| `engine/city/building.js`, `walknet.js`, `water.js`, `pool.js`, `shapes.js` | a building of its own on its plot, the net he walks on in it, its still water, a swimming pool's clear water (below); shapes written beforehand and lit by the city |
| `engine/city/quarter.js`, `stuff.js` | a piece of the city laid out by hand, ground and all, that knows its years (below); what is built there: heaps of faces that wear painted pictures and take the city's light |
| `places/ha-noi/rules.js`, `rows.js`, `fronts.js`, `fill.js`, `hours.js` | what a kind of house is put together from (and what is otherwise about that kind in one part of the town: its `here`, a box and what differs in it); streets with habits of their own; houses known one by one, by date; houses the map has not; what the sky, the sun and the lamps give at the three hours |
| `places/ha-noi/streets.js` | the city as a site of this region and as the zone he walks in (`own`: `engine/world/foot.js`) |
| `places/ha-noi/world/city/` | the squares, the kit, the pictures |

- **It comes up as one picture.** A cover with the place's name (*Đang dựng…*, `page.html`: `#soon`) stays over the page until what is round him stands: the city's squares, the shapes near by and whatever is laid over them, twelve
  seconds at the most (`engine/world/app.js`: `DUE`). A site says so itself: `live.due` (what I give is seen from where he stands and is not there yet), `live.share` ([done, of so many], for the bar under the name). Lifted earlier, the
  same street stood there first with the city's guessed houses, then with its own.
- **Nothing is built to be taken down again.** A building, a plot or a quarter whose files are on their way gives the city its ground at once (`city.js`: `give`; `expect`, `hold` and `unmade` say what is still to come and which squares nobody
  has asked for yet), so that a square is made once, with the ground already given up; only one that was made before that is made anew, once, and changes in the same frame as what is set into it. Whoever writes a new building gets this from
  `building.js`, `plot.js` and `quarter.js` by itself; a new kind of site has to say the same three things.
- **What is wanted is asked for early, what is not seen not at all.** `engine/ahead.js`: `ahead(…urls)` asks for a file before whoever reads it is ready, `take(url)` hands over the answer, once; a place's `first(to)` names the files for
  the spot the address asks for. The estate's sets are fetched only where they are seen, and when he is within 380 m of them (`place.js`: `NEAR`) only once the street he stands in is whole.
- **Vehicles of a building's own** that stand along it are the city's vehicles: rows from `parked(date)`, drawn with the rest (`city.js`: `park`), not shapes of its own.
- **Light.** Every corner carries four numbers made by the Worker from the heights round it: how much of the sky it sees, how squarely the
  morning's sun and the evening's reach it, the street lamps. The hour's colours are uniforms, in the scale of the estate's traced light, and the few
  numbers in `lightOf` were fitted to it (`data/city/make/lightfit.py`), so that the one runs on into the other. In the evening the open shops throw
  their light on the pavement (`spillOf`).
- **The eye down in the street.** The page's camera balances its white and opens itself as a camera would: under a blue sky alone, in the shade, a part of the blue is taken out again (`place.js`: `SHADE`), and before the estate,
  whose light is traced and falls off steeply under the trees and the roofs of its yard, the eye sees further into the shade (`engine/glow.js`: `LIFT`, `place.js`: `DIM`). Upstairs both are as the films of 2013 have them.
- **The ground climbs and falls.** Until the end of 2026 all of it lay flat but for Kim Mã's lower road. Now every street of Ba Đình and of Hoàn Kiếm lies as high as was measured (`data/city/make/heights.py`; the method, what is sure and what is guessed: `data/city/README.md`, *How high the ground lies*): La Thành and Hoàng Hoa Thám run on their old dykes, Giảng Võ's two roadways lie at two heights with a sloping lawn between them, Yên Phụ stands five metres over the lake's road, the old quarter is a hill to whoever comes from the lake, and the dyke road by the Red River is two roadways at two heights with a wall between them. Plots with a ground of their own (a school, a temple) are level ones. After any change: `checks-heights.mjs` (no browser) and `checks-dykes.mjs` (he walks over them). `heights.py` wants three gigabytes: nothing else beside it.
- **What hangs over the streets.** The ring and the bridge of Chương Dương, Long Biên bridge, the railway's viaduct along Gầm Cầu and Phùng Hưng, the flood wall with its mosaic and the footbridges over Giảng Võ are built in the page from traced lines (`places/ha-noi/song-hong/README.md`, `buildings/cau-bo-hanh.js`), each a building without a plot (`level: 0`). One can go under all of them and over the footbridges and Long Biên (`walk.over`: whoever is under it is in the street). After any change: `checks-song-hong.mjs`.
- **Two roads side by side.** Kim Mã between Núi Trúc and Liễu Giai is two roads on two levels, each with traffic both ways, a wall between them (`data/city/make/relief.py`; `work.js`: `stepped`, `settled`; the traffic's own lanes there: `go` in
  `data/city/drawn/README.md`). Its ground is cut only where it bends: a piece is halved until none of its edges leaves the measured heights by more than a centimetre; what lies on it a hair's breadth higher
  (kerbstones, lines) is drawn a little nearer to the eye than it is (`city.js`: `over`). One goes from the one to the other by the stairs in the wall (`city.js`: `onSteps`).
- **The estate's ground** is left out of the squares (`HOLD`; the alleys to nhà 222C and a stretch of Vạn Bảo to the south are given up as the page starts: `PLOT`, `SOUTH`); what the estate had drawn beyond it only to fill the view (the node `ring` of the set
  `far`) goes once the streets round it stand. Flat 507, inside, keeps it: it fetches no street.
- **Walking**: wherever the map has a street, an alley or a square; the net of half metres comes with each square (`walk`); stalls, pots and parked motorbikes close
  their own cells in it. A street's name stands under the page's title; *Đi nhanh* goes at a motorbike's pace. The panel *Đi đâu* finds any street by its name
  (`zones.find`, `names.json`: no tones needed) and lists the region's places at every date (`stands` in the atlas): when he was there is said beside each.
- **What the street has done to its ground**: a pace of dust along every kerb, thick at its foot and damp in places, a film of it on the walks where nobody treads, kerbstones gone grey (`city.js`: the ground's shader, pictures 17 and 18, and the pavements). New asphalt against white kerbs is what a drawing has, not
  a street here in 2013.
- **The lakes** (`city.js`: the ground's shader, picture 4) are green where one looks down into them, farther off they mirror the pale sky low over the houses, and at the other bank its trees; where one sees more than some three hundred metres of water the bank is a mere line and nothing but the sky is left. The small ripples melt together
  with the distance (left as they were they came back in rows). A lake lies over several squares: corners of its outline that were thinned off the squares' edge go back to it as the square is unpacked (`work.js`: `seams`), or a sliver of land runs straight across the water; all other ground goes back to it too, where rounding left it five centimetres short (a thread of bare earth across the walks). Most squares of open water are not in `world/city/index.json`: from the shore nobody sees that they are missing. The canals have a water of their own.
- **By night** the shops of trades that shut early are shut (`rules.js: shutters`, a part's `late`): the squares are laid again when the evening comes or goes. The lamps of the streets
  shine into the estate's ground too, and the estate's three lamps onto the houses beside it (`data/city/make/seam.py`, `LAMPS` in `streets.js`).
- **Trees** (`data/city/make/trees/`): twenty kinds, two or three of each: a trunk that parts into boughs, in the bark of its kind (`trees-bark.webp`, drawn by `make/barks.py`; `barks` in `trees.json` says which, and its mean colour), some fifteen lumps of leaves, each a dark mass under sprays drawn leaf by leaf at their true size. Every point carries how much of the sky it sees and, in four
  numbers, how much gets through to it from any side (`vis`); so the crown is bright toward the sun of the hour and dark within, whatever way that tree was turned. Leaves cover as much of a dot as there is of them in it (alpha to coverage), and near by and far off run into one another.
  Of those round him as many are shapes, the nearest first, as a frame can bear (`SUM`), on a telephone fewer; the rest are pictures. Some streets lime their trunks to a metre up, every third with a red line over it, or all without one (a street's own trees, written down so): that is in the bark, near and far, cream where the last coat holds and grey where it has gone (`limed`). Their shade is `shade.js`'s (next).
- **The trees' shade** is their own shadow, not a pattern of spots: `shade.js` draws every leaf, bough and trunk round him once more as the sun sees it, laid down along the sunbeams onto level ground, into a picture that all that takes the city's light reads (`underLeaves`; on ground a building brings, `dappled` in `engine/ground.js`).
  A point higher up, on a wall or a rider, looks along its own beam to the same picture, and only what hangs higher than it counts (the picture's green says how high). The sun is half a degree wide, so the trees are drawn as twelve points of its round see them (eight on a telephone) and the twelve laid over each other:
  a trunk's edge is sharp at its foot, a leaf's ten metres up a hand's breadth soft, and a small gap throws a round spot. Two pictures: `NEAR` (52 m, a dot every 3.4 cm) and `FAR` (240 m, 16 cm); both stay as they are until he has gone some way, other trees have come near or the hour is another, and are then made anew a part in a frame, the
  old one showing meanwhile (the very first of a place at once, from four points). By the evening's sun, which stands so low that a tree's shadow is ten times its height, there is only the near one, and past it the crowns' outlines (`leafShare`), which also give the sky's part everywhere. Trees ask nothing of this: `trees.js` says what their
  shapes are (`casters`) and where they stand (`cast`). Until 27/12/2026 the shade was a cloud pattern cut hard at a threshold, the same under every tree, on walls too: it came out blotchy.
- **Air**: an hour's `fog` that begins below nought (`places/ha-noi/sky.js`) is a haze that thickens evenly from the eye on, with the light of the sky's rim (`engine/light.js`).
- **What a frame may cost**: some 600,000 triangles and 130 draw calls on a street, up to 1.1 million and some 330 where the estate stands before him, at the mouth
  of alley 34, or among the streets made anew for other years (`checks-streets.mjs`, `checks.mjs`, `checks-years.mjs`, `buildings/ngo-34/checks.mjs`). What
  stands on the roofs, thin poles and wires are left out from where they cannot be made out; a telephone gets a shorter `reach` and `nearReach` (`SPARE`).
- **Single houses, and years.** Everything of the city is of June 2013 but for what is known otherwise: `fronts.js` has houses one by one, by the middle of their plots, each with what it was from which day on (storeys, paint, parts,
  what its boards sell; `src` in its head). The Worker takes them in the place of the dice (`work.js`: `known`), the neighbours' walls follow, and when the moment moves only the squares where a house changed are laid again
  (`city.setWhen`). What drives by and whether heads wear helmets follow the year too (`traffic.js`: `YEARS`). So far: the houses round Văn Miếu, 2000 to 2018. A long street, front by front, is written down otherwise: the next chapter.
  Of the rest of the city an earlier year is only guessed at (`eras.js`): before 2003 lower houses near and far, and a few beside Liễu Giai that were not built yet.
- **Holes in the map.** Here and there the map has no house where a whole quarter stands. `fill.js` puts small houses there by dice, along lanes (`work.js`: `grown`), all of them guessed. So far: the block east of Hồ Văn.
- **`node places/ha-noi/checks-ground.mjs`** (no build, no browser: `tools/city-ground.mjs` runs the city's own Worker) goes over the whole city from above (on 9/6/2011, or with `DAY=2004-06-09` on another day) and over the streets that are written down in every year from 2000 to 2018: nothing stands in a roadway, no house stands out on one, nobody is led over a walk or a divider, beside a roadway there is a walk with its kerb, no trunk or post stands in another or in the way of an alley, and the lamps' arms reach out over the roadway. It also asks the page's own code for what is in no list: what `street.js` sets out by its rules (`tools/city-set-out.mjs` runs it in Node), the houses' near shapes, a trunk as thick as it is drawn, and what is painted: a crossing goes from kerb to kerb, a stop line lies before it, the arrows before that, and no stroke across another. No piece of roadway lies by itself among the houses, and what reaches over the edge of a square is asked of the ground where it lies.
- **`node places/ha-noi/checks-above.mjs`** (needs the build and a browser, some twenty minutes, and the machine to itself: it takes 5 GB): the page itself from straight above in four years, at 295 places: everything between a hand's breadth and a man's breast over the ground against the roadways, ground at a height it should not have, and places with no ground at all (`tools/city-from-above.mjs`). `ANY=200` looks at as many places picked by chance over the whole city instead: there nobody has looked before. `EVERY=80 IN=x0,z0,x1,z1` leaves nothing of a quarter out; over Hoàn Kiếm (31/12/2026, 530 places) it found two columns of the ring in the roadway, the flood wall begun three metres before its island, a lamp off its corner and the steps of Tháp Hoà Phong on Đinh Tiên Hoàng. The numbers can be right and the picture wrong: whatever draws on the street, a set of its own too, is seen here. It found a hole in the ground at the mouth of alley 34 and a plate of the estate's far view over Vạn Bảo, which no list could tell of. What rightly stands in a roadway is named, thing by thing, in `places/ha-noi/right-in-the-road.mjs`.
  To be run after any change to the squares, to `drawn/`, to a quarter's ground or to what sets things out (`street.js`, `foot.js`).
- `node places/ha-noi/checks-streets.mjs` walks through all of it: the files, the way out of the estate, the traffic, every place of the atlas, a telephone;
  `checks-years.mjs` goes to the streets of 1998, 2010, 2013 and 2014, and on foot from Đội Cấn up to the school's gallery.

### Four streets, year by year

Phan Đình Phùng, Quán Thánh, Cửa Bắc and Hoàng Diệu were read off photographs, front by front, and stand as they did in the year that is shown.

- **The fronts** are written down in `places/ha-noi/data/city/drawn/*.txt`, one line a house or a wall, with its years; `README.md` there says from what, how sure, and how such a line reads.
  `data/city/make/drawn.py` lays them into the squares: `world/ha-noi/city/drawn.json` holds, by square, the houses, walls, trees and paving of all years, the ground between the map's walks and the fronts, and the numbers of what the city had guessed there. The
  Worker leaves those out and builds the others bay by bay (`work.js`: `redrawn`, `asWritten`; a house that stands free gets a roof with four slopes, `hipped`).
- **The year** is the moment's own (`city.setWhen`; `work.js`: `aged`): the Worker names the squares in which something differs, and they are laid again; what stood there shows until the new ones do. Before 2000 it is 2000, after 2017 it is 2017.
  The atlas has the four streets at level 2 with a row in `stages` for each of their states: the panel's *Lúc khác* leads from one to the next.
- **The landmarks** are buildings of their own (`places/ha-noi/buildings/moc-ba-dinh/index.js`): the citadel's north gate, the church, the water tower, the front of the Quán Thánh temple, the monument in Bắc Sơn, the hall of
  Ba Đình and the National Assembly after it, and Nhà thờ Lớn with the garden before it (Phố Nhà Thờ, which leads to it, was read off photographs like the four). `data/city/moc/` holds what makes them: the shapes (`moc.py`), their pictures, the baking of their light.
- **Another street like them**: a file beside the four, its line in `STREETS` (`drawn.py`: its name on the map, where it begins, which side is which), a row in the atlas. What no picture shows is left to the city: `keep`.

### A building at its door

A building that is to look like itself, or to be entered, is made apart from the streets, in a module of its own, and stands on its **plot**:

1. **The outside** is an object (its fields: the head of `engine/city/building.js`) in `places/ha-noi/buildings/<id>/index.js`, listed in
   `places/ha-noi/buildings/index.js`. `ring` is its plot in the region's metres; `node tools/plot.mjs <lat> <lon>` prints the plots the map has at a
   point, with the street they look on. `make()` builds it of ordinary shapes and materials; `dress()` gives them the city's light, for no lamp of the engine
   shines here. Or it names sets that were baked (`glow`), made in axes of their own and laid down by `stand`, with their pictures in another place's folder (`pictures`) when that place has them already;
   `{ set, from, to }` is there on the days between. It is fetched within `reach`; until it stands, and after he has gone, the city's own house fills the plot. Dots of its own with their cards: `dots`.
2. **The inside** is an ordinary place under `places/<id>/` (README: "What a place is"), in the region's `SCENES`.
3. **The step between them** is the atlas's: the building's entry in `places` with `inside: [{ scene, door, gate, out, from, to }]`, all in the region's
   metres, the street's ground at y = -13.4. Walked at, the gate fades the page; the street is neither stepped nor drawn while he is inside, and
   the inside is given back when he leaves. Neither side needs to know the other: two sessions can make them apart.

**A building, or a whole piece of a street, that was another thing at another time** (`places/ha-noi/buildings/detech/`): `stage(day)` names the stage a day falls
in, `make({ stage })` builds that one, `plot(stage)` tells the city what to leave to it. What stood there stays until the next one stands. Beyond the ring that is
kept clear, a plot may say (`engine/city/city.js`, `give`): `solid`, outlines with their heights, for the light on what stands round them; `lamps` of its own; `street`,
an outline in which the city draws no grass between the roadways and nothing of its own on the walks; `shut`, what stands in a walker's way there (on the city's walks; within the
building's own `walk.area` it is `walk.shut(x, z)` that says so); `ways(way)`, the roads run otherwise than the map's; `few`, the share of the traffic; `bikes` and `people` that stand there. Its trees are the city's own kinds: `city.plant(id, trees)`. The atlas's `stages` say the same in words (panel, *Lúc khác*).

The pattern to follow is `places/ha-noi/buildings/lotte/index.js`: the Lotte tower as it stood in June 2013, unfinished, with what it rests on in its head, how it
stood in other years (`setYear`) and a reach of its own, for it shows from everywhere. With a baked outside and an inside: `truong-phan-dinh-phung`.

## phan-dinh-phung: what it rests on

The Phan Đình Phùng high school from 2005 to 2012, behind its gate on Cửa Bắc: the yard, the main building's arcade, stairs and corridor, room 14, and the south side in the four states it went through. `EVIDENCE.md` there
says which photograph gave what, how sure each measure is and what is guessed; no picture of the school is in the repository, and nobody is drawn in it.

- **Four times** (`meta.js: phases`, `times.js`): two boards shaped as books by the stage; sunflowers in their place; the tiled classrooms behind the yard pulled down and a hoarding before the works; the new house, the sports hall and the lodge done.
  In the first three the bicycles stand in a yard of their own behind those classrooms, toward Phan Đình Phùng, where the ground was still another school's; the school has a gate on that street in the last one only.
  The region's date picks the one he walks into.
- **The sets**: `chung` (what always stood), `cay` (the trees), `trong` (upstairs), `xua` + `cu`, `dang`, `moi` (what stood in one time or another), `xe` (the bicycles, drawn only for who can see into their yard: `plan.js: seesBikes`), each with the light of the three hours. `plan.js` has the floors, the ways and the spots; `solids.js` is written with the shapes.
- **In the streets** the same shapes stand without what is thin or indoors (`places/ha-noi/buildings/truong-phan-dinh-phung`, sets `pdp*` in `places/ha-noi/world/b`), by the same day.
- `data/make/` makes all of it, on the kit of `van-bao-507` (`data/make`, `data/rt` there); its `README.md` says in what order.

A building may also be **a whole ground that he walks into without a door**, made beforehand like the estate: `places/ha-noi/buildings/van-mieu/` (the temple with its garden and its lake) is that pattern. Its fields: the head of `building.js`.

- `glow`: its sets under `world/ha-noi/b/` (`dir`: another folder) (`engine/glow.js`), shapes and traced light; `{ set, from, to }` for what was there only some of the years. The atlas's `stages` say the same to him in words (panel, *Lúc khác*).
  In such an entry `near: [x, z, metres]`: what one sees from close by only (the altars and statues in a hall, the steles) is fetched when he is that near and given back when he has gone; `cells`: a set cut into squares of its own; `upto`: metres, beyond which none of those squares is drawn (small plants).
- `soil` (`engine/ground.js`): what time and weather did to its ground, its roofs and its old stone, reckoned from where a point lies, without new light: grass lush here and dry there, worn to the earth round the trunks, fallen leaves, moss between the bricks,
  lichen and rain on the tiles. A small map of the place says where (`vm_nen`: red worn, or how old a roof looks; green leaves; blue damp).
  The sun under its trees, which the traced light keeps as a dim even patch, falls there in flecks, as on the city's streets: how much of the light read is the sun shows in its colour (`dappled`).
- `open`: which of the rooms its light knows lie under trees, half in the sun: the eye opens less toward the sun there, more in the shade (`openness` in `places/ha-noi/round.js`), a house's as well as a tree's. In the shade of a morning the picture's white is balanced too (`SHADE` in `place.js`).
- `near`: whether it shows from where he stands at all: `buildings/ngo-34/` is fetched and drawn only from the street.
- `gleam: true`: the rooms its sets speak of (`zones` in a head: `PHONG` in the temple's `bake.py`) are drawn once from their middle when he comes near, for the lacquer, gold and bronze in them to return (`mirror(…, id)` and `wear` in `engine/glow.js`). What shines there alone need be of the zone: a hall's varnished boards, a deck that is wet (`GLEAM` in the school 10-10's `tt_bake.py`). A house that stands askew gives its zones a `turn` in degrees, and measures their boxes along its own walls, from the eye.
- `ground: true`: the city cuts its own ground away inside `ring`, closes its walk net there and leaves out the walls the map has along it.
- `net`: where he may walk, storey over storey, read off the shapes (`walknet.js`; its layers bear the sets' names, so a year's ground comes and goes with its set). `box` holds it.
- `plants`, `guests`: trees and people on its ground, drawn as the city's own are (`plants` a file with their light, or a rule by the day, whose light the city works out itself: another list, another time); `solid`: how high what stands on it is, by the day, for the light on the streets beside it; whoever stands within doors has at the end of his row how much of the sky's light reaches him there (`city.js`: `invite`). `mirror`: the sets whose water returns what stands round it (`water.js`; of several ponds the nearest in sight): sky, trees (their pictures) and the set itself, with `houses: true` the city's houses as well. `tints`: a roof laid anew. `dots`, `card`: what its bright dots say on that date.
- The light's head says how far an eye opens in each part (`eye`, `box` in `vm-<hour>.glow`; `eyesAt`); outside all of them the city's own rule holds.
- To change a shape: `places/ha-noi/buildings/van-mieu/data/make/README.md`. What rests on what: `EVIDENCE.md` beside it.

`places/ha-noi/buildings/truong-thong-nhat/index.js` (his second school, behind Đội Cấn) is the same with two times, 2001 to June 2006 and after: another set, other trees and other heights for each, a curtain on the stage for three closing days, class-rooms drawn from close by only. The lanes that lead to it from Đội Cấn and on over the canal to the Swedish embassy
and Kim Mã are written streets (`data/city/drawn/README.md`: *The way through behind his school*); how it is made and what is guessed: `data/thong-nhat/README.md`. In those years every street of the city has hand-painted boards and older windows (`data/city/README.md`: *The years before 2008*).

`places/ha-noi/buildings/truong-10-10/index.js` (the sports school in the khu Giảng Võ, where he learned chess in 2004) is one more of that sort: a hall of two great rooms with four storeys of small ones beside it, a pool on columns, a round tower with two winding stairs, all of which he walks through on one net (the reckoning keeps
fourteen surfaces a cell, so much lies over each other there; he can step down into the pool beside a ladder); three days of tournaments, when the lower hall is laid out for them (sets with `from` and `to` that are drawn from close by only), a swimming class on summer mornings and afternoons (a set with `when(date, hour)`, a rule in place of two dates), and what its roofs, field
and yard became later. The class-room's tubes and the hall's lamps burn by day too: lamps of names of their own (`lop`, `hal`), whose brightness each hour's light says in its head (`lamps`). Who sits, stands or swims there is a plain figure, nobody in particular.

**The pool's water** (`engine/city/pool.js`; `pool` in the building's object says where the basin lies, how deep it is, where its lanes run). Nothing of the basin is built, and no second drawing of the scene is made in any frame: every point of the water's one flat face follows two rays. One goes down, bent as water bends it, to the floor or a side of a box whose floor slopes, and reads the tile there
(the material's own picture, the lanes painted on it) in the light the set has written down for the water; the other goes back up into a picture of what stands round, drawn once an hour from over the middle of the water, one side of it a frame, and laid on the pillars at the rim so that each stands over its own reflection. Both lean with the waves (a square of water made once a page), so the lanes break
and the pillars wobble; it stirs more while the class is in it (`stir`, `stirred`, `by`). What of the swimmers is under water, and where their feet beat it white, is one flat picture seen from above (`under`), looked at through the same bent ray.
Made: `data/truong-10-10/README.md`; the streets round it: `data/city/drawn/README.md`, *Round the school 10-10*.

`places/ha-noi/buildings/nang-huong/index.js` (a lane with its houses, the compound behind it and its two towers) does it with less: `walk` says in outlines where he may go, `bare: true` cuts away only the city's raised pavement inside `ring`,
`cells` how small its widest shapes are cut, and `eye` is a rule of its own for how far the eye opens on that ground, from what its sets have written down at spots all over it. `ways` moves
a street's traffic where the map draws the roadway too wide or one road for two; `setWhen(day, object, city)` plants a row of old trees with the strip they stood on until the day they were felled (`row.js`).

### A quarter of its own

A park, a square, a station with its yard: where the ground itself is to be made, and is to be seen as it was in other years, the city gives a whole piece of itself away. Two stand so far: Thống Nhất park with Thiền Quang lake, Kim Liên, the railway
along Lê Duẩn and what stands east of the park, and Hà Nội station, both from 1998 to 2018 (`places/ha-noi/khu/`; how their ground is made: `places/ha-noi/data/khu/README.md`; what they rest on: `EVIDENCE.md` there).

1. **The quarter** is an object (its fields: the head of `engine/city/quarter.js`) in `places/ha-noi/khu/<id>/index.js`, listed in `places/ha-noi/khu/index.js`. `file` is its ground, square by square, each state with the years it held; the Worker lays it in the city's own squares, so that it has the city's light, shade, trees and walkers. `lay(D, when)` adds what only code knows: where nobody walks, lamps, what stands in the light's way, the plots the city clears, and `noWay`: a ring where the map has a street that was not there yet (nobody drives there, it has no name).
2. **What stands on it** is `parts`, each with where it is, from how far it is wanted and the years it stood (`from`, `to`: decimal years, 2009.46 is the middle of June). A part comes when he is near, goes when he is far or when the year is another. They are built with `stuff.js`: `S.pile()` (walls with openings, roofs, pipes, turned posts, boards with words) and `S.strew()` for what stands in many places. `khu/nha.js` has whole houses: `house()` by a row of measures, `frame()` for one going up, `hoard()` for the sheets round a site.
   **The houses across the street** stay the city's: `khu/pho.js` says house by house what its front was from which day on, in the words of `fronts.js`; a back that looks out on a quarter has its windows (`work.js: overlooks`).
   **A street that runs along a quarter** may be shared: phố Trần Nhân Tông has its fronts, trees at the kerb, poles, lines and parked cars in `data/city/drawn/tran-nhan-tong.txt` like the other streets written down there, and its ground by years from the park's quarter (`data/khu/tran_nhan_tong.py`, which reads the kerbs out of that file; `bare` there keeps the map's own crossings away).
   What comes for a few days (flags at the gate, banners at Tết) is a part that is always there and is shown or hidden by `setWhen(when, object)`.
3. **Where he may stand**: `walk.floor(x, z, y)` over halls, platforms, bridges and stairs; `walk.shut` says where he is stopped although it lies in the quarter. Without a floor of its own the ground is the city's.
4. **The years** are the atlas's `stages`, each with the day one is taken to (`at`).

While a quarter is near, the city round it is of that year too (`C.year`): houses not yet built up to their height, towers that have not come (`work.js: grew`, the same rule in `belt.js`), each by a throw of its own; the plainer rule for the years before 2003 (`eras.js`, `work.js: high`) rests meanwhile. Nobody measured those; it is how the city grew, not which house did. Who drives by follows the date everywhere (`traffic.js`: `YEARS`).

The railway runs through both quarters: one train on one track (`khu/tau.js: LINE`), its timetable kept with the city, each quarter drawing what of it is on its own stretch; the gates at the crossings shut before it and the traffic waits (`C.bars`).

`places/ha-noi/checks-khu.mjs` holds it to that: a state for every year, no gap in the atlas, the walk through gate and hall, what was not there yet, what a frame costs.

### Hồ Gươm through its years

Round the lake what one sees is of the day: `places/ha-noi/data/bo-ho/EVIDENCE.md` says what changed when, what each part rests on and what is guessed.

- **Made by hand** (`places/ha-noi/bo-ho/`): the ground of the walks, the tower, the bridge, the temple, the round house and its square, Thuỷ Tạ, the post office, the statue's garden, Tràng
  Tiền Plaza, the opera, the palace, the front of the ice-cream hall, the theatre and the bookshop across from it, the front of the grandmother's house, the seats and lamps along the bank; along
  Phố Lê Thái Tổ from north to south number 2, the mouth of Lương Văn Can, number 8, the newspaper's garden, the memorial of King Lê, the white villa and its café, the long rows of 18 to 32 (shops, tin,
  a printed screen, a bare lot), 34 to 42, the other newspaper's house, the police house at the corner of Tràng Thi. `things.js` lists them (where, from how far they are
  fetched, their plot, their days, `trees` that are planted with them); each is a set in `world/b/`, whose dated parts `showAt(object, day)` shows or hides; `shapes.js` joins what wears the same picture into one mesh, whatever day its parts stood on (a day draws only the triangles of what was there), and cuts one that is wide and crowded in pieces, so that what lies behind him is not drawn. `walk.js` is where one may go above the street: over the bridge, up to the
  statue, up the palace's stairs. What stops him is `solids.js`, of the day too; all of it belongs to the one site that carries the walk (`bh-dat`).
- **Fronts by the day**: `world/city/fronts.json` gives some 1,600 houses the face they had in each of five stretches of years, written from the lines of `data/bo-ho/fronts.txt` by
  `make/fronts_by_day.py`. A look is one string: upper floors from below, a letter each, what it ends in, roof, paint, ground floor, boards. `engine/city/work.js` builds a square with it and says
  which squares have to be laid again when the day passes into another stretch. The squares' own files are shared with the rest of the city. On the days in its `shut` (both New Years) most shops
  have their shutters down. The bare side of such a house, where it shows over a lower neighbour, is dressed by dice of its own (`blind`): raw cement with a caged window here and there, lime with small barred ones, or tin.
- **The sky of a day**: `bo-ho/days.js` → `weather(day)`: null, `grey` or `wet`, for the days his own pictures show so. An hour of `hours.js` may carry another set of numbers under such a name
  (`city.sky(name)` lays them over the hour), `sky.js` the sky that goes with it (a place's `light.at`; `scene.userData.anew()` puts it up); wet ground is darker and has the sky in it. Farther than
  1.3 km from the lake every day is clear (the light of the estate and of Văn Miếu was followed on clear days).
- **The road of the time**: who drives by and whether heads are bare is the whole city's (`traffic.js`: `YEARS`). `streets.js` → `heads()`: flame trees and crape myrtles in flower from May to July only, long sleeves from
  December to the beginning of March (`data/city/make/sleeves.py` marks the bare arms of who walks, sits and rides; to be run after `st_kit.py` or `bikes.py`).
- **Days on foot** (`bo-ho/days.js`): the street of flowers at the New Year of 2010, the ten days of October 2010, and Friday evening to Sunday since September 2016. `traffic.close(ring)` lets nobody drive or park there,
  `street.strolls(lines, many, { ware, together })` sends more people along lines of their own (`world/city/strolls.json`), two by two or with a child between them as often as `together` says; they go round him and
  one another. How many walk about him at the most is `rules.most` (a phone has half as many). On any other day they stroll along the bank. A thing that stands on such days only has
  `on(day, hour)` in place of `from` and `to`: the games and rings of friends on the road (`make/events.py`), and from the end of May 2017 what was played at seven places on those evenings (`make/evenings.py`). Who is on the square before the statue of Lý Thái Tổ goes by the hour (`garden(day, hour)`, `make/garden.py`), and so do the lines people walk along there. The street of flowers is `data/bo-ho/make/flower_street.py`, built after his sixty-three pictures of that morning; both New Years (`tet`) are `tet.py`.
- **Lamplight**: the globes along the bank and round the square (`bo-ho/lamps.js`, written by `make/furniture.py`) are lamps of the city's like those over its streets (`streets.js`: `LAMPS`).
- **Where he is set down** when he comes to a place (the atlas's `spots`) and the three metres before it stay free: nobody sits or stands there, nothing is put up, no motorbike is left (`rules.keep`).
- **Its three doors** lead into places of their own, each made room by room with its light (`engine/rooms.js`), with an `EVIDENCE.md` and checks: `nha-ba-ngoai`, `cung-thieu-nhi`, `kem-trang-tien`.
  The head of each hour's light says room by room how far the eye opens there (`eye`) and, if it is written down, what it takes for white (`white`: `nha-ba-ngoai`); without it white stays as it is.
  A house of several floors may say in its `plan.js` which of its parts can be seen from each room (`part`, `seen`, `sight`: `nha-ba-ngoai`, three floors); the rest is not drawn, and `sights` in its checks holds that none of it is missed.
  `tools/inside.mjs` holds what every such place has to pass.
- `node places/ha-noi/checks-lake.mjs` walks through all of it.

### A street in other years

The old Nguyễn Bá Ngọc primary school with its lane, Đội Cấn from there to Văn Cao, and Liễu Giai from Đội Cấn to Đào Tấn are plots that bring **their own ground, their own light and a
state for each time** (`engine/city/plot.js`; `buildings/nguyen-ba-ngoc`, `buildings/lieu-giai`; what each rests on, year by year, and what is guessed, is in the head of its `index.js` and in its cards):

| years | the school and ngõ 294 | Đội Cấn | the crossing | Liễu Giai |
|---|---|---|---|---|
| 1996–2001 | `nbn98` | `dc98` | `x98`: a T, Văn Cao not cut through | `f198 m198 f298 m298 f398 m398` |
| 2002 | `nbn11` | `dc98` | `x98` | the same |
| 2003–2011 | `nbn11` | the city's own, read off pictures (`data/city/drawn/doi-can-tay.txt`) | the same (`nga-tu-lieu-giai.txt`) | the same (`lieu-giai.txt`), its middle south of Phan Kế Bính `m310` |
| 2012 | `nbn14` | the same | the same | the same |
| 2013 to 9 October | `nbn14` | the same | the same | the same, and the city's own hoarded middle south of Phan Kế Bính |
| from 10 October 2013 (`asIn`, `eras.js`) | `nbn14` | the same | the same | the same, and `m314 fly14`: the flyover open |

- **A set** (`world/ha-noi/b/<name>.glow`, `-<hour>.webp`, `-<hour>.glow`) is shapes and traced light as `engine/glow.js` reads them. The pictures it wears lie with the others in `world/ha-noi/`.
  Pieces are cut into squares of 60 m, and what is made of small things is not drawn from afar (`farOf`, `plot.js`).
- **A net** (`<name>.net`) says where one walks and how high (two layers: the school's upper gallery lies over its class-rooms), and how high what stands there is, cell by cell of 2 m: the
  Worker casts the city's own light round it by that, so that the traffic and the houses behind stand in the right shade.
- **`own`**: the city draws no ground there and none of its things on the pavement; its traffic goes on over the plot by the net it had before (`T.road`), its traffic lights stay (`dark`: they do not).
  Where the city's ground meets a plot's own floor the ring ends a little inside that floor (`NBN03`) and the state is laid a centimetre higher (`lift`): the city's ground runs in under it, and no gap shows.
  `shut`: rings where nobody goes, for a street not cut through yet. `cut`: what is left of the city's houses that a plot's edge runs through.
- **The school's ground is the village's**: đình làng Kim Mã Thượng (the hall with its two high posts, turned nine degrees out of the school's square), the shrine of the Mothers by the gate and the
  keeper's house with the drum stand in the same yard. Hall, gallery, terrace and class-rooms are open; the yard lies 13 cm lower than the lane.
- **The eye in a plot's rooms**: where the head of a set's hour names rooms (`eye`, `box`; a box may be turned about its middle), the eye opens in them as it says, elsewhere as in the city (`plot.js`: `seer`;
  `data/nbn/make/eyes.py`). The communal house, the class-rooms and every stretch of ngõ 294 have theirs: without it a hall under a deep eave is black.
- **`buildings/plots.js`** (the rings and the cut houses) is written by the makers, not by hand.
- **The Lotte's ground** at the street's end changes with the years too, in stages, by hand: a field, a building site, the glass front (`buildings/lotte/lot.js`).
- **Made by** `data/nbn/`: how, and in which order, is in its own README.

## cau-thang-3: what it rests on

The home at the third staircase of nhà 222C on the evening of 12 September 2010: hall, living room, back room, loggia. His own pictures of 2008–2010, each camera's place solved with the room; the floor's 30 cm tiles were the ruler.
`places/cau-thang-3/EVIDENCE.md` says which picture each side rests on and what is a guess (above all: which floor it is on). One set, `nha`, made by `stair3.py` and `bake_stair3.py` in `places/van-bao-507/data/make`; the eye opens room by room (`eye` in
its hours' heads). Its door is the foot of the staircase (README: "The way to nhà 222C"); no one who lived there is named anywhere.

## nang-huong: what it rests on

- **The flat** is measured from the developer's plan of a typical storey, from his photographs of 2013–2023 and from two films of 12/2/2023 that go through every room, all placed in it to within a few centimetres; **the lane and the court**
  from street pictures of 2014, 2017 and 2019, looked at and measured with, none kept. `places/nang-huong/EVIDENCE.md` says what each part rests on and what is guessed.
- **Six times** (`meta.js: phases`), the same six as in the atlas: the day of the keys, just moved in, summer 2014, 2015–2016, after the works of January 2017, swept out in February 2023. Each has a set of its own under `world/`
  (`nha-<time>`): shapes, and the light of the three hours of the Hà Nội world. `plan.js` holds the rooms, the viewpoints and which dots a time has; `cards.js` what they say.
- **What is seen from the windows** (`ngoai13`, `14`, `15`, `19`) is the Hà Nội world itself in that year, taken from three spots just outside the glass (`data/make/outlook.mjs`) and hung at the distance each thing
  has, so it shifts as he walks along the balcony. When the streets change much, take it again.
- `places/nang-huong/data/README.md` says in what order it is all made; `node places/nang-huong/checks.mjs` goes through the flat at every time and hour, walks from the street to the lift and up, and back out.

## anza-20606: what it rests on

- His photographs taken inside the flat: above all the series taken from low down all over it on
  5/2/2022 (`usa/2022.02.05-anh-ben-chup`, IMG_0305–0328, and its continuation IMG_0332–0370, which the library once filed
  under `2019.08.31-san-francisco-2019`); the Tết
  and birthday pictures of 1–2/2022 (the dining room, the kitchen, the fish tank); his room in 4–7/2021 and the piano's
  arrival on 23/5/2021; the rooms emptied on the night of 30–31/3/2022 and the door from outside the next day. Sizes are
  carried from things of known size (a 36 × 80 in door, risers of 7⅝ in, an 8 ft ceiling, the 1.33 m piano) and from
  the building's outline on OpenStreetMap (way 442655781): four units in the south-west block, 5.95 m each.
- Its frame is the world's own (x east, z south); `plan.js` gives its origin in the South Bay world (`WORLD`). The
  door looks north across the pool court and the sliding door south — from the light in the pictures, sure; which of
  the block's four units is his is a guess (the second from the west). It keeps the contract of a place entered from
  the world: the world's three hours with its sun, `views.cua` just inside the door, the dot `ra-ngoai` on the door,
  nothing made when the module is read, and a second `build` after the scene was disposed draws the same picture
  (`checks.mjs` disposes it the way `engine/world/foot.js` does and compares).
- `places/anza-20606/EVIDENCE.md` gives the picture behind each wall, window, door and piece of furniture and lists
  what is guessed: the shut little room under the landing, the kitchen's south run and sink, the front bedroom (not
  his: shut, not built), the toilet's place, his room before 2021, what shows through the front glass.
- **His room is data**: `things.js` has a row for every thing (where, from which date to which, its photographs, how its place was found, what is
  a guess), `room.js` one function per kind of thing. It was solved from twelve of his photographs at once, to the scale of what he
  measured himself on 26/3/2022; `standpoints.js` keeps where each picture was taken from, and
  `node places/anza-20606/standpoints.mjs <out dir> [ids] [look]` renders the built room from there, to be held against the
  photograph. To move or add a thing: its row; a new kind: a function in `KINDS`. It is shown at a date (`setDate`): the address's `?at=`
  first, else the last state of the year picked; 29 states. Its light is its own (`engine/room.js`: `LAMP`, the same law on every evening; `NIGHTS`: which bulb burned and how far the telephone's eye stood open), set on the
  tones of its photographs (`tools/room-light.mjs`); each bulb, and by day the window, throws its own shadows, and its walls stop the light of the flat's other lamps (`engine/cell.js`). What moves: the picture on a screen (3/2020, 6/2021), the piano's keys when touched, the slats
  of the blinds (only while he is upstairs at the back).

## gardena-2112: what it rests on

His room of 30/3–29/12/2022, solved from six of his photographs at once to the scale of the furniture he had measured himself; built the way his room at
Anza is and with the same functions (`engine/room.js`: a kind of thing is one function, used by both; a kind only one of them has is in that place's `room.js`).
Nothing else of the house is built, nor its outside: the bright dot in the world stands at the walk's edge by the kerb where the car is. Its axes are the
room's own. `things.js` has the rows, their dates (11) and `NIGHTS` (bulbs, blind, fan by date); `EVIDENCE.md` lists pictures and guesses;
`PLACE=gardena-2112 node tools/standpoints.mjs <out dir> [ids] [look]` renders it from where he took each. A change to `engine/room.js` asks for the checks of BOTH places.

## fpt-detech: what it rests on

The inside of the school whose outside is `places/ha-noi/buildings/detech/`, over two floors. Solved from his photographs to the scale of the floor's tiles and the ceiling's: the hall (nine of 28/4/2009), the stair
hall and the stair in the block behind the house (two of 22/4/2009, held against pictures from the air), the canteen over the hall, 31 m from the street to the glass door by the stair (two of 28/2/2012, one of
13/2/2009). Each other room is as its own pictures have it; the way from the hall to the stair is guessed. Shapes and light are files, made the way of flat 507 (`data/README.md`): seven sets, of which a stretch of
days (`phases`: 2008–2011 and 2011–2012) has five — the green room as a classroom or with the defence in it, the canteen with its older or its newer tables — fetched one by one, those first that show from where he
stands. Outside the windows stand pictures taken from the quarter's own model at that day and hour (`view.js`; each shows only while he stands where he can see the window it belongs to), and before them,
round the yard behind the stair, the house's own back walls as plain sheets with their windows left free (`BACK`, `behind()` in `place.js`): what is so near must move by as he walks, and through those windows he sees the
rooms across. When the model outside changes, the pictures are taken again (`data/make/ngoai.mjs`, `ngoai.py`). `floor` has the stair in three flights
round its core; the flight on from there is shut by a chain. `data/EVIDENCE.md` lists pictures, measures and guesses.

## seven-leaves-torrance: what it rests on

Six of his photographs of three days (12/7/2020, 25/7/2020, 9/5/2021), five of them solved together; the scale is the ceiling's grid, taken as 2 by 4 feet. The
room ends where his pictures end: beyond `SEEN` (plan.js) there is a plain wall and nothing else, and nobody walks there. Rows with dates in `things.js`, its own kinds in
`room.js`, the light of each picture in `LIGHT`. It has the hours his pictures have, afternoon and evening. In the atlas it is a
place that is **only its inside** for now (`insideOnly`: no spot, no point `at`): the list and the panel lead to its own page. No picture shows the way in, so its own page opens on the whole
room (`start: 'phong'`); come at a moment (`?at=`, as "Tới đó" does) he stands at `cua` (`arrive`), where he stood for his own first picture (half a metre back: chairs stand there in May 2021); `ra-ngoai` a guess on the plain wall. `EVIDENCE.md` lists pictures and guesses; the café's name is one of them.

## manhattan-village: what it rests on

Seven of his photographs of 18/9/2022, 15:36 to 15:38, all looking one way down one hall; five of them solved together (`plan.js`: beams, skylights, sides), the other two set in the result. The scale is
the height of his eye, taken as 1.52 m. `hall.js` builds the shell, the shops' fronts and one function per kind of thing; `things.js` has the rows. No shop's name, sign, picture or article is drawn: a blank
panel stands in its place, and `checks.mjs` holds it to that. The sun is that minute's, through the skylights; the shadow box walks along (`follow`). In the atlas it is only its inside, as the café is.
`EVIDENCE.md` has the measures and the guesses (what is behind his first standpoint, the stretch seen only from afar, all that is behind glass).

## point-vicente: what it rests on

An ordinary place out of doors, not a world: its ground is measured (`relief.js`, the height model of the U.S. Geological Survey, written by `data/relief.py`), its paths, terrace, steps and palms are the
map's (`plan.js`, in metres east and north of the lighthouse), and where he stood is solved from his pictures on that ground. `land.js` makes the land, the sea (one sheet with its own shader, ending at
13 km so that its edge stands as low as the round earth's) and what is far at its own distance; `build.js` what stands on it. `floor` says where he may walk: the trail, the garden's paths, the terrace,
the steps. The two days are `phases` with a sky each (`lightOf`); the page and "Tới đó" put him where he stood that day (`start`, `arrive`). In the atlas it is only its inside, like the mall, with its
point under `far`: a drive there will end in a cut, not in a road. `EVIDENCE.md` has the measures and the guesses.

The land, the sea and what is far are made by `engine/coast.js`, which golden-cove uses too: a place hands it its grids, the colour of its ground (`colour`), what is levelled in it (`level`), where the sea's sheet stands,
and, if it has one, a picture of what lies on the ground close to (`skin`).

## golden-cove: what it rests on

An ordinary place out of doors, on measured ground like Point Vicente (`relief.js`, `plan.js`, `land.js`, `build.js`), of one afternoon with three hours: the minutes of his own pictures, 16:29, 16:37 and 16:50. Where he
stood is solved from the line where the lawn ends against the sea; the readings are in `standpoints.js` (`EDGES`), and `checks.mjs` holds the ground to them.

- **The sky is his pictures' own** (`engine/measuredsky.js`): the colours they have at each height over the horizon, beside the sun, to its side and away from it, laid down as they are; the sun's disc and its glow over
  them. The colours are carried back through the page's curve (`beforeCurve`), so that the screen shows what was read. The ruled sky of `engine/light.js` stays under it and gives the light.
- **The sea** takes its colours the same way, with a ripple (`uRip`) and the warm side of a low sun (`uWarm`) that Point Vicente leaves at nothing.
- He may walk from his car to the walk, over the lawns and along the trail at the edge (`walk` in `plan.js`): not over the rail, into the shrubs, out on the road or over the cliff.
- In the atlas it is only its inside, with its point under `far`, as Point Vicente is; both drives leave the ground by Hawthorne Boulevard.

## esplanade: what it rests on

An ordinary place out of doors, on measured ground like Golden Cove, of two evenings (`phases`), each with its own two hours, its own sky, its own sea (`DAYS` in `plan.js`: how high the water stood) and its own sand
(`SANDS` in `land.js`). A phase may name the spot its page opens at (`start` in `meta.phases`: he stood at one place in 2019, sat at another in 2022).

- **Laying things on the ground**: `engine/laid.js` (strips, painted lines, low walls that follow measured ground) and `engine/wild.js` (what grows wild on a coast, moved out of golden-cove). A place out of doors starts
  from these two and `engine/coast.js`.
- **The coast** (`engine/coast.js`) learned three things, each asked for by a place's own word: `crests: 'ns'` (a shore that runs from north to south: the sea's ripples run so too), `skin.cover` (a second picture on the
  ground, for what grows close over it, with a `tone` the hour may set) and `skin.grain` (grit in the skin from close by). The rim of a finer sheet no longer bends its own light.
- **The clouds**: `deck()` and `wisps()` in `sky.js`, over the measured sky: the first a sheet of cloud at a height, by a shader, light and dark as his pictures have it at four heights; the second painted once, hair by
  hair, along the lines read off his picture.
- **The water's edge** (`water.js`): wet sand that shows the sky, a sheet that runs up it, waves that break. One sheet of its own; what it mirrors is the measured sky's own picture.
- **`marks`** in `standpoints.js`: what stands in a picture, where it stands on the ground and where in the picture; `checks.mjs` holds the place to them.

## redondo-pier: what it rests on

An ordinary place out of doors, on measured ground like the Esplanade a mile to the south, of two evenings (`phases`), each with its own hours, sky, sea and sand. `plan.js` holds every number: the decks and how high they lie, what stands on them,
where he stood; `EVIDENCE.md` says what each rests on.

- **The sea from close over it** (`engine/chop.js`): short seas with real shape round the eye, each facet mirroring the measured sky or letting the water's own dark through, the sun broken up on them; far out the same slopes only make the mirror
  rough. `surf`: along a beach the swell comes in as lines that stand up, break and leave their foam behind them as a net. It takes the place of the engine's still sea (`land.sea.mesh`), whose ripples are made for an eye far above the water.
- **The water's edge** (`engine/shorewater.js`) is the Esplanade's sheet made general; `places/esplanade/water.js` hands it that beach's own numbers. With `waves: false` it is only the wet sand and what runs up it.
- **Clouds**: `deck()` and `wisps()` of `places/esplanade/sky.js` take another place's data; `paint` lets it lay clouds of its own on the sheet (`scraps` in `sky.js`: a body worn away at its rim into threads).
- **Two shapes of one beach** (`out` in `plan.js`): the ground is the model's, moved where that evening's pictures have the sand farther out. `ground`, `still`, the sheets and the walker all ask the same function.
- **`marks`** in `standpoints.js`, as at the Esplanade.
- **The drive there** runs on the baked streets to the edge of the ground on Torrance Boulevard, as the Esplanade's does, and is that drive under its own name: `python3 places/south-bay/data/far_twin.py redondo-pier esplanade` wrote it from
  the twin's files, touching no tile; the next bake makes it from the atlas and writes the same.

## hawthorne-344: what it rests on

Fourteen pictures he took on 30/8/2015 between 18:31 and 19:16 (the camera was left on Vietnam's clock: 31/8, 08:31 to 09:16), looked at from a scratch folder and never copied here. `places/hawthorne-344/EVIDENCE.md` says what
each part rests on, where he stood and what is guessed.

- **The ground** is the height model's, the kerbs, lanes and roofs the public aerial picture's of 2022, set back to 2015 by his pictures: the crossings were two plain lines, the northern one at Carson ran aslant, a strip of bare
  earth lay beside the walk, the mall across from the round houses was a building site.
- **Where he stood** is solved: by the post of line 344 at Carson, an arm's length from the kerb (four pictures, within two hand's breadths of one line along the kerb), and at the south-east corner of Del Amo Circle.
- **The sky** of each minute: colours at each height as his pictures have them (`engine/measuredsky.js`), the clouds from the west round to the north as a coarse table of brightness, the threads that stand out in them drawn stroke
  by stroke at the bearing and height his pictures have them.
- **The traffic moves** (`traffic.js`): cars in the lanes, held by the lights and by each other; the bus of line 344 comes up from the south, stands at its post, goes on. When and how many is guessed.
- **What is far** (`far.js`): the hills' own colour goes over into the air's by the distance, in the colour each evening gave it.
- `node places/hawthorne-344/checks.mjs` holds all this (the marks of his pictures within two hundredths of the picture).

## emerald-park: what it rests on

Four pictures he took on 14/12/2022 between 22:38:17 and 22:39:06 from the driver's seat of his parked car, looked at from a scratch folder and never copied here. `places/emerald-park/EVIDENCE.md` says what each part rests on and what
is guessed; `things.js` has a row for each thing that stands there.

- **A seat** (`still: true` in `meta.js`): he looks round and does not walk. The way out is the one dot, on his door.
- **Where the car stood** is solved from the four pictures together, against the kerbs of the public aerial picture and sizes that are known (a no-parking plate, the wheelbases of three parked cars); `ofCar` in `plan.js` takes a point of the
  cabin to the street. A tall thing leans 0.27 m to the east in that aerial picture for each metre of its height: taken away before a tree or a wall is set by it.
- **The light**: every lamp is reckoned once onto what stands round it (`engine/nightlight.js`); the tones are his telephone's, which draws a night far lighter than the eye has it.
- **The cabin** is that of the South Bay's drives (`engine/world/camry.js`) with what these pictures show changed (`cabin.js`). The glass of the door's mirror is a picture of the street behind, drawn once from where his eye is on the other
  side of the glass (`mirror.see`), laid on by the place it is seen from, so that it holds when he leans.
- **The car that goes by** (`passer.js`) is the one thing that moves: two runs in 104 seconds, guessed.
- **Left out**: the song on the screen, the miles on the dial, the number under the storage's name, makers' names, number plates.
- `node places/emerald-park/checks.mjs` holds all this (the marks of his pictures within 2.5 % of the picture, the tones of ten patches).

## lax-terminal-6: what it rests on

One sharp picture he took on 30/3/2022 at 22:31 from the driver's seat, in the queue on the lower level of World Way, looked at from a scratch folder and never copied here. `places/lax-terminal-6/EVIDENCE.md` says what each part rests on and what is guessed.

- The place's axes: x = −(metres ahead of the car's middle), z = −(metres to its right); the car looks along −x as the one on Emerald Street does, whose cabin this is (`buildCabin` of `places/emerald-park/cabin.js`, told where he looks from, what lies on the glass, what the clock shows, which lamps burn). Everything that stands there is a
  row in `plan.js`, written [ahead, right]; `WHERE` holds its place in the South Bay world and the lamps' feet the aerial picture has.
- The telephone's place and the things' places were solved together (40 of them, 1 to 5 points left over in a picture 1536 wide). `EDGE` is the section of the upper roadway's edge; `panels()` in `place.js` throws the brake lamps back in it: long along the road, soft across the bend, a little different in every panel.
- `near.js` builds the four nearest cars with the sections of `places/torrance-july4/white.js`; `passer.js` lets a car go by in the free lane now and then.
- `dash.js` lays the dashboard's top as his telephone saw it from close over it, with the lamps ahead lying in it.
- `node places/lax-terminal-6/checks.mjs` holds all this (the marks of his picture within 2 % of the picture, the tones of thirteen patches, the lamps against the aerial picture).
## manhattan-beach-15th: what it rests on

Twenty-one pictures he took on 6/10/2019 between 14:20 and 14:22, walking along the row, looked at from a scratch folder and never copied here. `places/manhattan-beach-15th/EVIDENCE.md` says what is seen and what is guessed.

- **The street** is OpenStreetMap's: its line, the walks, the crossing with the two avenues, the outlines and heights of the houses. The pictures carry no position; the post office's stone wall and the street's own plate at the lights
  say which street it is.
- **The cars** (`row.js` the six of them in numbers, `car.js` one car out of its numbers, `woodies.js` the workshop: smooth surfaces, strips that lie proud of them, bars, turned shapes, cushions): their kinds, order, colours, open
  windows, seats and wheels are those in the pictures; their shapes are of the type and no maker's: no name, no badge, blank plates. One world of its own is mirrored in their paint (`skins.js`).
- **Where he stood** is solved from four of the pictures against the cars' wheels, lamps and doors; the views into the cars are set by eye.
- **The sun** is the almanac's for 14:21.
- `node places/manhattan-beach-15th/checks.mjs` holds this.

## chua-phat-to: what it rests on

Sixty pictures he took on 1/2/2022 between 16:34 and 17:49, looked at from a scratch folder and never copied here. `places/chua-phat-to/EVIDENCE.md` says what each part rests on and what is guessed.

- **Shapes and light are made beforehand** (`places/chua-phat-to/data/`): `temple.py` (the front house and what lies behind it), `altar.py`, `court.py`, `round_.py` (car park, side yard, avenue), `figures.py` + `sdf.py` (seated figures, the
  lion: soft bodies skinned), `sedan.py` (the two cars close by), `tex.py` (every picture it wears, drawn there), `light.py` (sky and lamps of the two hours), `bake.py` (all of it → `world/san.glow`, `san-<hour>.glow/.webp`, `lua.json`: the
  wicks, `solids.json`). The kit and the packer are the office's (`places/south-bay/data/att/`), the tracer `places/van-bao-507/data/rt`. To make it again: `python3 tex.py ../world`, then
  `python3 bake.py toi,chieu 28 56 ../world --scale=2`, then `solids.json` into `solids.js`.
- **The page adds** the sky, the flames (`flames.js`: one card a wick, in one draw) and where he may walk (`plan.js`, `solids.js`).
- **Which way a face looks** matters: a one-sided face seen from behind is not drawn. `temple.py`'s `faced()` turns a net to the side it is seen from; `checks.mjs` counts the backs in the picture from every spot.
- `node places/chua-phat-to/checks.mjs` holds this: the candles on their three heights, the sun, every standpoint on free ground, the walk, the backs, both looks at both hours, the flames that stir.

## getty-villa: what it rests on

Some eighty of the 176 pictures he took on 23/8/2015 between 10:30 and 12:38, looked at from a scratch folder and never copied here. `places/getty-villa/EVIDENCE.md` says what each part rests on and what is guessed.

- **Measured, then drawn**: `data/plan.py` has where things stand (the map, the aerial picture, twenty-eight of the pictures solved against them, the laser survey of 2016); `plan.js` has the same numbers for who walks there. The walls' painting is drawn anew in the Roman manner,
  the bronzes are plain shapes after their pose: neither is a copy of what stands there.
- **Shapes and light are made beforehand** (`places/getty-villa/data/`): `villa.py` (walks, house, south walk), `garden.py`, `plants.py`, `bronze.py` + `sdf.py` (soft bodies skinned), `round_.py` (the hills after the public elevation model, the trees),
  `tex.py` (every picture it wears), `light.py` (sky and sun of the two hours), `bake.py` (all of it → `world/vuon.glow`, `vuon-<hour>.glow/.webp`, `solids.json`). To make it again: `python3 tex.py ../world`, then
  `python3 bake.py sang,trua 28 56 ../world --scale=2 --least=24`, then `solids.json` into `solids.js`.
- **The page adds** the sky and where he may walk; under a roof the eye opens a little (`place.js`).
- `node places/getty-villa/checks.mjs` holds this: the columns' rows, the south walk, the pool nobody walks into, the sun, every standpoint on free ground, the way on foot to all of them, the backs, both looks at both hours.

## griffith-observatory: what it rests on

Some eighty of the 117 pictures he took there on 19/9/2015 between 11:51 and 14:28, looked at from a scratch folder and never copied here. `places/griffith-observatory/EVIDENCE.md` says what each part rests on and what is guessed. The inside is not built: its doors are shut.

- **Measured, then drawn**: the county's laser survey of 2016 has the building, the ground, the trees and the hills; fourteen of the pictures are solved against it. `data/plan.py` holds the numbers; `plan.js` has the same for who walks there: `walk(x, z)` is the floor under a point,
  or null where nobody may stand.
- **Shapes and light are made beforehand** (`places/griffith-observatory/data/`), in two files. `dai`: the building (`obs.py`), lawns, paths and terraces (`ground.py`), what stands about (`things.py`, `east.py`), what grows by the walks (`green.py`), its light followed ray by ray. `doi`: the slopes, the hills to a kilometre and a
  half, every bush the survey saw, the letters and the mast, and two rings of picture for the town and the ridges beyond (`hills.py`); its light is reckoned (`light.py around`). To make it again: `python3 tex.py ../world`, then
  `python3 bake.py trua,chieu 32 64 ../world --least=24`. The hills' own picture and the rings (`doi`, `gan-*`, `xa-*`) are drawn from the survey and the elevation model by tools that are not in the repo.
- **The page adds** the sky (`sky.js`: its colours are his pictures', height by height; `engine/measuredsky.js` paints them without a curve, for the place's light has its own), the sun in the mirrors of copper and glass, the rings of the hour, the blue canopy that stood there in the later hour only.
- `node places/griffith-observatory/checks.mjs` holds this: the way on foot to every terrace, stair and roof, nobody through a wall, the sun, every standpoint on ground he can stand on, the backs, both looks at both hours.

## veterans-park: what it rests on

Eleven pictures of the evening of 22/8/2021, looked at from a scratch folder and never copied here. `places/veterans-park/EVIDENCE.md` says what each part rests on and what is guessed. The houses are not built inside.

- **Measured, then drawn**: seven of the pictures are solved together against the county's laser survey of 2016 (`standpoints.js`). `data/plan.py` holds the numbers; `land.js` (written by `data/page.py`) has what the walker needs of them: the ground, where he may walk, what stands in the way.
- **Shapes and light are made beforehand** (`places/veterans-park/data/`), in two files. `vuon`: the ground (`ground.py`), the houses in the park (`house.py`), what stands about (`things.py`, cars from `cars.mjs`), what grows (`green.py`), its light followed ray by ray. `quanh`: the beach, the pier,
  the streets and houses to three kilometres (`around.py`), its light reckoned. To make it again: `node places/veterans-park/data/cars.mjs`, `python3 tex.py ../world`, `python3 page.py`, then `python3 bake.py chieu,lan 32 64 ../world --scale=1.7`.
- **The page adds** the sky (`sky.js`, written by `data/page.py`: the shapes' light and the sky he sees come from one table, his pictures' colours height by height), the sea (`engine/chop.js`) and the smoke in the air (`engine/veil.js`: what is far takes the colour of the sky low behind it).
- `node places/veterans-park/checks.mjs` holds this: the way on foot, nobody through a wall or over the railing, the sun, every standpoint, the backs, the sea's edge in the smoke, both looks at both hours.

## torrance-july4: what it rests on

Seven pictures and two clips of the evening of 4/7/2021, looked at from a scratch folder and never copied here. `places/torrance-july4/EVIDENCE.md` says what each part rests on and what is guessed; `things.js` has a row for each thing that stands there.
No one who was there is drawn.

- **Where he sat** is solved from three of the pictures together, against the stalls of the public aerial picture; `standpoints.js` keeps what stands in each picture and where (`film: true`: a frame of the clip, 9 : 16; `tall: true`: a picture held upright).
- **Three hours**, each by its own picture: 20:29, 20:41 and 21:18. The lamps of the lots, of the street and the orange one over the hall's door are reckoned once onto what stands round them, as three kinds of light; the hour says what colour each kind has and
  how much of it is seen (`engine/nightlight.js`: `lit(material, { value: Matrix3 })`). The lamp nearest him and the orange one are true lights as well: they throw the shadows.
- **The show** (`show.js`, read off the clip; `fire.js`, drawn on the card from one clock; `glowAt(t)`, the measured light of the smoke, which the pavement and the palms take) runs 54 seconds and begins again. `live().at(t)` stands at a second of it, for tools and
  checks. The lights are kept in pieces of three seconds and only those that burn are drawn.
- **The ground he sat on**: the cracks are those of his pictures (`cracks.js`), the grass before the walk is eight sheets of blades one over the other (`lawn.js`).
- **The city's three cars** (`white.js`) are drawn over rows of sections, near enough to be looked at; those behind the fence are the streets' plain ones.
- **Left out**: the telephone number on the pool's wall, the crest on the saloon, makers' names, number plates.
- `node places/torrance-july4/checks.mjs` holds all this (the marks within 2.5 % of the picture, the tones of seventeen patches, sparks in the sky all through the clip and none after it).

## columbia-park: what it rests on

An ordinary place out of doors, of two days (`phases`), each with two minutes of its own (`hours`), its own sky and sun, its own grass. Within the baked South Bay the park is a park like any other; this is the place inside it, on the
ground as it was measured. `plan.js` holds every number: where the walks, the trees, the tables and the garden's plots lie, where he stood; `EVIDENCE.md` says what each rests on.

- **The ground** (`relief.js`, written by `data/relief.py`): the U.S. Geological Survey's heights, 2.5 m a step in the park, 10 m round it, and how green the lawn was, read off the aerial picture's near infrared. `land.js` cuts it finer where he
  comes near or something lies on it, and leaves the rest in the model's own cells.
- **The trees he sat under** (`boughs.js`) are grown limb by limb: a crown is a shape, its twigs' ends are strewn through it, each is joined to the nearest wood already there, a limb is as thick as what hangs on it; leaves sit at the twigs' ends alone,
  so the sky is seen between them. Four sprays and their four masses on one drawn sheet; the masses fill a crown's inside and stand for the whole crown of a tree far off. (`engine/plants.js` lends its cards, its mip levels and its wind.)
- **The garden** (`garden.js`, `leaves.js`): his plot as the pictures have it, bed by bed; the 124 others where they lie, planted by the machine.
- **The lines** (`lines.js`): towers, frames and wires between them, a wire never thinner than the screen shows.
- **`sun` and `marks`** in `standpoints.js`: where the sun is in a picture, and what stands in it; `checks.mjs` holds the place to them.

## doris-way: what it rests on

A street by night, on measured ground, lit by some three hundred small lamps. `plan.js` holds where the streets, lanes and houses lie and where he stood; `town.js` (written by `data/town.py`) the ground, the houses' outlines and the crowns; `scenes.js` the
six places he stopped at, `decor.js` the pieces people had put out; `EVIDENCE.md` says what each rests on. People live there: no house's number in a file, a name or on a wall.

- **The light** (`engine/nightlight.js`): the engine's own lamps are few and dear, so every lamp of the place is reckoned once, when it is built, onto the corners of what stands round it (`glow`), and a material that asks for it (`lit`) adds that to its
  light from all sides. `Soup` gathers faces by material and cuts them to a size the pools of light need. `lampsOf(list, most)`: however many lamps meet, no more than `most`, its colour kept — a blue flood stays blue. A street lamp throws the more
  the further from straight down (`bat`) and little on what stands upright (`down`).
- **The trees** (`engine/boughs.js`) learned three things from his pictures: `way` (the path a bent trunk takes to its fork), `arms` (limbs of a known path) and `skirt` (strands that hang from the crown's rim).
- **The cars** near where he stood are lit corner by corner, the others each as its place is (`street.js`, `park`).
- **`marks`** in `standpoints.js`, as at columbia-park: `checks.mjs` holds what stands in a picture to where the picture has it, and the colour of each light to what it is there.

## long-beach: what it rests on

An ordinary place out of doors, of two nights (`phases`), with one hour. `measured.js` is the U.S. Geological Survey's ground and OpenStreetMap's outlines round the lighthouse, written by `data/measured.py`; `plan.js`
the ground, the lamps, where he stood and how far things are; `land.js` paints the lamps' light on the ground once (nothing near him is lit by the engine but the benches and the leaves); `build.js` the lighthouse, the
benches, the liner and the bridge; `fire.js` everything that is a point of light, and the smoke.

- **The fireworks** are the rows of `fireworks.js`: each shell of his three clips by its second, bearing, height, size, colours and kind. One clock (`uT`, a loop of 150.81 s, as long as the clips together) is all that
  moves: every spark's place is worked out on the card. `live().at(second)` stands at a moment of it.
- **The water** (`sea.js`) shows a picture of what is over it, drawn each frame by a camera under the water that sees layer 1 only (the liner, the lights, the shells, the smoke, the far land, the sky): 8 calls and
  28,000 triangles more, and two small passes that draw it out upright. What is new and far must be put on layer 1 (`layers.enable(1)`), or the water will not have it.
- In the atlas it is only its inside, with its point under `far`, as Point Vicente is. `EVIDENCE.md` says what is measured and what is guessed.

## phuoc-loc-tho: what it rests on

An ordinary place out of doors, flat, of two days (`phases`): `shell.js` makes what they share (the ground with its stalls, the front and the gate, the street and what is beyond it), `market.js` what is the day's
from the rows of `things.js`: one function per kind, and instances for what comes by the dozen (branches in buckets, orchids, chrysanthemums, lanterns, cars). `plan.js` has the measures: the map's outlines, the
stalls read off a public-domain aerial picture, heights and his own places solved from his pictures. The one thing written on it is the place's own name (`checks.mjs` holds it to that). In the atlas it is only its
inside, with its point under `far`, as Point Vicente is. `EVIDENCE.md` says which tents are placed and which are guessed. The Canon of 2015 stood on Vietnam's clock: its standpoints carry `hub: 14`, which
`tools/memories.mjs` reads.

## main-street-garden-grove: what it rests on

An ordinary place out of doors, flat, of three evenings (`phases`) with one hour. `plan.js` has the measures: the houses' outlines of the map, and what stands on the pavement as nine of his pictures, solved at once,
have it. `shell.js` makes the ground and the houses, `build.js` what stands before them from the rows of `things.js`, one function per kind; a row says which evenings it belongs to, which picture has it and how
its place was found.

- **Lights that are points** (the bulbs round the trees, the strings, the lamps from afar) are rows given to `engine/points.js`: one draw call for all of them, each as large as it is and no smaller than a few pixels.
  long-beach draws its far shore with the same. Six lamps are lights to the renderer (`LAMPS` in `place.js`, the same ids as `REAL` in `build.js`); what all the others throw on the ground and on the fronts is
  laid over them as light once, when the place is built (`poolMesh`, `frontMesh`, `washMesh`).
- **The planes' crowns** are flat sprays drawn on a canvas for the season and set outward from the crown's middle.
- Nothing is written anywhere on it: every sign and cloth is blank (`checks.mjs` holds it to that). In the atlas it is only its inside, with its point under `far`, as Phước Lộc Thọ is.

A place's spots are called rooms unless its `meta.js` says otherwise (`spots: 'Chỗ đứng'`): the button and the list's label take that word (`build.mjs`).

## sushi-sumo-gardena: what it rests on

Three of his photographs and a clip of nine seconds, all taken from one seat on the evening of 16/4/2022, solved together (three pictures, four frames). The belt runs as the clip has it:
8.2 cm a second, 23 things in their order, 14 cm from one to the next on the mean (`RUN` in `plan.js`, `BELT_ROW` in `things.js`); after the 23 the row begins again, a guess. `?at=`, to the
second, sets the belt where it stood then. What none of the pictures shows is dark: a shell round the seat, clear only inside their frames (`outside` in `room.js`, from `standpoints.js`).
In the atlas it is only its inside, as the café is. The restaurant's name and address are guesses. `EVIDENCE.md` has the measures and the rest of the guesses.

### A place that is a seat

`still: true` in a place's `meta.js`: he sits and does not walk. The keys and a drag turn his head; W and S, the wheel, the left thumb's ring and a tap on the floor do nothing; the bright dots
work as everywhere. The slip on opening then says how to look round and offers "Đóng" in place of "Tự đi" (`build.mjs`); the same holds when the place is entered from a world (`engine/world/foot.js`).
Its `bounds` are the one point of the seat, and every view in `views` stands there. `places/sushi-sumo-gardena/checks.mjs` holds the engine to it, and to walking where a place does not say so.

## triple-t-gardena: what it rests on

Three of his photographs of the afternoon of 14/1/2022: the front from the car park, and two from one seat inside, 4.6 seconds apart, one to the back of the shop and one over his left
shoulder to the window. Each is solved; the two inside give the same room each by itself (3.36 and 3.37 m to the ceiling), so they are one stand point with two directions (`SEAT` in
`plan.js`). What none of the pictures shows is dark: a shell round him, cut to the two frames at the seat and to the one before the shop (`darkness` in `room.js`, from `standpoints.js`).
Inside is hidden while he stands outside, and the other way about (`see`).

It is a seat (`still`) with a second stand point: the list of stand points ("Chỗ đứng") takes him before the shop and back; he walks at neither. So its `bounds` hold both points, and
its three views stand at one or the other.

The shop's name is drawn in plain letters where his pictures show it (over the door, on the dark wall, on the round sign in the window), with the plate's own words and the number at the
building's corner; its mark is not drawn, the neighbour's sign is blank. The parked car is the sedan of `places/esa-el-segundo-2015/cars.js`, of no make. In the atlas it is only its
inside, as the café and the sushi seat are. `EVIDENCE.md` has the solve, the scales (two guesses) and the rest of the guesses.

## insides of the places he ate at

Ten places of the South Bay where he ate or drank tea between 2019 and 2022, each built from what he photographed there and nothing more: R&B Tea and Gong Cha (two tea shops, walked in), Tea Station, Tofu
Village, KyoDong Noodles, the two houses of Shin-Sen-Gumi, Lee's Tofu, Black Angus, Mo-Mo-Paradise (a seat each: `still`; the last with a second spot at its drinks). Black Angus has a second page, the hall he
waited in (`black-angus-hall`, walked in). They are made alike:

- **A folder each**: `plan.js` has the measures and, in its head, the one length the scale rests on (a floor's tiles, a tray, a table: a guess of a common kind, said so) and what was NOT SEEN; `standpoints.js`
  the pictures that were solved, to the second; `room.js` the building of it; `EVIDENCE.md` how each was solved, what speaks for its scale, what is guessed.
- **`engine/eatery.js`** is the kit they share: ceilings in a grid, floors of tiles, boards and clay, tables with the lamps lying on them (`sheen`), chairs, benches, stools, dishes, glasses, orchids, a wall of leaves or
  of roses, plain letters (`words`), and the dark. **`engine/dishes.js`** is the food: grains of rice, noodles, soups, stews in their pots, side dishes, leaves. A dish is made of what was in it.
- **NOT SEEN is dark** (`darkness`): a shell round a seat, clear exactly where one of the solved pictures looked and closing over a hand's breadth beyond their frames. It goes with the eye. `darks` keeps one for
  each of several spots built far apart in one scene (Mo-Mo-Paradise: no picture says which way its two lie from one another). In the two shops he walks in the unseen side is a plain wall.
- **A table that changed**: Black Angus shows by its hours what was on the table at 17:59, 18:02, 18:06, 18:27 and 19:00 (`hours` with a `from` to the minute: 18.3 is 18:18; `?at=` is read to the minute);
  KyoDong's two trays and Tea Station's two tables are of two days (`phases`). A view that only one of the days has says so (`phase` in `place.views`): the list of views leaves it out on the others.
- **A pane at night** (Tea Station, 9/2/2020: `pane.js`): the lot outside, the frosted film with letters cut out, and the shop given back by the glass, one over the other. What the mirror shows is built where the mirror puts
  it and drawn in towards his eye each frame, so that it lies just before the pane and behind the cup; the halos of the lamps outside go over the film with his eye; what the table's polish gives back is worked out ray by ray.
- **The sun in Gong Cha** is that minute's: the bars of shadow on its floor are thrown by the front, whose uprights are where the bars in his pictures ask for them.
- **A hall before the table** (`black-angus-hall`): measured in two clips. A clip he turned round in is laid on a sphere, frame by frame; what both spheres show gives where he stood and sat and where each thing is
  (the telephone goes round him on his arm: 24 cm). Its checks hold the plan to 70 readings: 3 cm on the average, 10 cm at most. In the atlas the table's row says `through: "black-angus-hall", since: "17:50"`: the
  door in the street leads to the hall, the hall leads on to the table (`gate`, `onward`), and a memory leads to the room he was in at its hour (`engine/atlas.js`: `pageInside(place, hour)`).
- **The way in**: in the atlas a place's `inside` has `door: null`; the bake puts the bright dot where its door was seen in Street View (`lots.json`: `door`), or by its rule on the front.
- **`tools/eatery-checks.mjs`** holds what is true of all of them; a place's own `checks.mjs` hands it what only it knows (its words, its dots, the sizes its pictures gave). No other word is drawn than the shops'
  own, in plain letters; people, prices, papers and marks are left out.

## pho-hue-oi: what it rests on

The dining room of Phở Huế Ơi, 4051 Inglewood Ave #101, Redondo Beach, as he sat in it on 14/8/2021: a place entered
from the South Bay world by the shop's one glass door (world x 3057.35 on the glass line z 3200.9; `plan.js` exports
it as `DOOR_WORLD`), built in the world's own axes so that the glass looks south over the lot. It rests on his 27
pictures from one table (14:36–14:40: the wall of old planks with the name, the red bench, the tables and what stands
on them, the glass and what is seen through it), on Street View of March 2022 for the front (an arcade whose glass is
set back 2.4 m, the lights and the door), on satellite pictures for the lot, on OpenStreetMap for the unit and on the
centre's leasing flyer for its size. `places/pho-hue-oi/EVIDENCE.md` goes through it part by part; the guesses — the
room's depth (8.3 m) and ceiling, the whole north end (counter, boards, pass, kitchen door, toilets), the lamps, the
floor's other tables, a west wall without a door — are listed on the page under "Chỗ nào là thật, chỗ nào là đoán".
Its checks hold it to the contract of a place entered from a world: the world's three hours, `cua` just inside the
door, `ra-ngoai` on it, nothing made at import, and the same picture when it is built again after its scene was
disposed of (`checks.mjs` builds, disposes and builds it again in a page of its own, as `engine/world/foot.js` does).

## cebu: what it rests on

Cebu IT Park as he walked it from 19 November 2020 (his pictures from the plane in, and of the room that evening) to
6 March 2021 (the day he left: his pictures in the lift with his luggage, then at the airport), a world walked on foot only. It opens on 5/3/2021 at half past five, before the door of Tower 2 of Avida Towers Cebu.

- **The ground.** `data/fetch.py` fetches OpenStreetMap (© OpenStreetMap contributors, ODbL) in 1 km blocks round the
  park (`blocks.txt`; the cache, `data/osm/`, is not kept in git); `data/bake.py` writes the 5 × 5 km of tiles round it
  by its own simple rule, not South Bay's: every road its carriageway (its lanes' width, or its class's), the concave
  corners where carriageways meet rounded by a closing of 5 m, what such a closing fills between two one-way roadways
  a planted median (palms on IT Park's, as his pictures of 5/3/2021 show them), a walk each side as wide as the
  street's kind has it (IT Park's own streets 3 m), and inside the park all the paved ground that is not a road, a lot or
  a green raised to the walks' height; lines (broken white between the lanes of a one-way roadway, a centre line on
  the two-way streets, double yellow on the big roads), zebras where the map has a crossing, lamps along the park's
  streets, cars in a third of the lots' stalls, the map's trees and groves in its woods and parks. Satellite pictures
  were looked at, not copied. The map is of 2025–2026: what stood otherwise in 2021 is in `Y2021` (Avida Riala's Tower
  4 topping out with two cranes and Tower 5 at its podium, as his window shows them; Filinvest's Towers 3 & 4 going
  up); the buildings' looks by name are in `LOOK`. `data/terrain.py` reads the Terrarium heights (zoom 11) into
  `hills.json`: the ground on rings round the park out to 25 km, drawn as the hills behind the city, far off and
  scaled about the eye so that they lie inside the camera's reach at the angles they are seen at.
- **The park built by hand** (`park/`; `itpark.js` puts the parts together and shows each only from as near as it can be made out, and not where something always stands before it; from far off only a part's largest sheets are drawn, and of what stands in crowds — trees, clumps — only what he looks at: `crowd.js`). Its ground — V. Padriga
  Street, Garden Bloc, I. Villa Street, eBloc 3's and Avida's plots — is its own: `park/plan.json` holds its outline, kerbs, lawns and trees (from the map, `data/park/plan.py`), and the tiles leave a hole for it.
  How a thing was placed: the camera of each of his pictures was solved against what the map and the satellite have (a building's corners, rows of windows, a kerb), then every pane, post and board was read off the
  planes it stands in; pictures that share things were solved together. EXIF gives their order (5/3/2021, 17:27 to 17:36, is one walk).
  · *eBloc 3* (`ebloc3.js`), where he worked: the tower, the drop-off with its canopy and hedge island, the arcade with FPT's front, the 7-Eleven, the milk-tea shop, the
  lobby. Measured off his two pictures of FPT's front and of the shop (IMG_5143, 5144) and the two pictures (2019) in the office's own direction sheet. V. Padriga Street lies 2.4 m under the garden.
  · *The Pyramid* (`pyramid.js`): the white shell with its vines of holes (traced from his pictures: `vines.json`, `data/park/vines.py`), the bay, the shop under it, the
  letters, the glass faces, the terrace, the flaking wall with the dog on it, the seats as they stood on 5/3/2021 (IMG_5138–5141).
  · *The garden* (`garden.js`, `lay.js`, `planting.js`, `trees.js`, `hedges.js`): the paths of slabs, the round bed, poles and wires, the cars on the parking ground (from an aerial picture of January 2021), the
  boughs that hang into his picture of the letters (`boughs.json`: where its leaves are, set a few metres before the camera). The leaves that hang before the market's arch are IMG_5136's, one by one. The trees are kept under the skyline his pictures show; their crowns
  stay see-through from far (`trees.js` `airy`: a spray of leaves a few dots wide lets through as much as there is sky between its leaves), as in all his pictures of them.
  · *Sugbo Mercado* (`market.js`, `gates.js`): its rows of tents, grey blocks and stalls lie as two aerial pictures of January 2021 show them, solved together on the map's tents, the pyramid and the tents' posts;
  his own IMG_4636, 5135, 5136 and 5137 agree with that to half a metre. The arch, the notices, the table and the rope at the way in are IMG_5136's and 5137's, the side way in by the blue kiosk IMG_5135's.
  · *Avida Towers Cebu* (`avida.js`, `yard.js`): the pool, the brick path, the steps, the lobby, the drop-off, the shops under the podium, his luggage by the chair (mornings only), from IMG_4635–4637, 4820, 5131, 5132,
  5134, 5151 and 5152; Tower 1 stands 3 m further east than the map draws it. *The bar across the street* (`bar.js`): four pictures, two by night. *I. Villa Street* (`street.js`): its median, lamps, palms and hedges.
  · *The towers round it* (`towers.js`; `eb2shops.js`: the shops at eBloc 2's foot): La Guardia Flats with its galleries, eBloc 2, the Seda hotel, Central Bloc's two office towers, Skyrise 4, HM Tower — outlines from the map,
  their looks from his pictures and from the street pictures named below.
  · *Ayala Malls Central Bloc* (`mall.js`, `metro.js`, `padriga.js`): the shell, the court between its two halves, the hall behind the front on V. Padriga Street, Metro Supermarket on the first basement, and the street before
  it. He has no picture of it. The fronts, court, hall and escalators are after street pictures of 2023–2025, the porch, the crossings, the trees and the median after a satellite picture turned into the front's own frame;
  that the supermarket is on basement 1 and which shops the mall had in his months is from the papers (Cebu Daily News, The Freeman, SunStar, 2019–2020), and so are the board that asks for a face shield, the bottle to clean
  one's hands and the marks a meter apart.
  · *The cranes on Avida Riala* (`itpark.js`, numbers from `itpark.json`, which `data/site.py` measures from the map).
  Names stand in plain letters: no one's logo, no packaging, no faces, no number plates, no telephone numbers. Nothing of his pictures is in the page: all of it is drawn.
- **The park's light** (`park/light.js`; `data/light/`). How much of the sky each spot sees, and what the lamps give there, is followed ray by ray off the
  built park (`export.mjs` takes its triangles off the page, `park.c` follows them, `bake.py` packs them; `boxes.json`: the stretches of ground, a grid of points each) into
  `world/light.bin`, fetched once the page is up. Each point keeps which share of its lamplight comes from lamps that burn by day too (a shop's, a stall's), so that the afternoon has those and the evening all. At half past
  five the low sun stood behind the towers along I. Villa Street: it reaches no ground there, only what stands above it, and the sky's colours are his pictures' taken back through the camera's own way with light. The light of that half-hour in
  the shade (bluer than one would draw it) and the greys and greens it falls on — road, pavers, slabs, crushed stone, tents, ceilings, leaves — are set so that the same spot comes out as his pictures have it (IMG_5131, 5135, 5136, 5140,
  5143, 5144); the office's arcade, open to one side only, is lifted by a rule of its own (`bake.py` `ROOMS`). Small dark
  patches under tables, pots and posts are drawn on the ground (`kit.js` `shades`). After the park changes: `node build.mjs`, `node places/cebu/data/light/export.mjs`, `python3 places/cebu/data/light/bake.py`.
- **Looked at, not copied**: pictures on Wikimedia Commons of Garden Bloc, Sugbo Mercado (from the air, January 2021), V. Padriga Street and the mall (2020–2025), satellite pictures of 2019–2026.
- **Guessed** (each says so where it is set): where in the arcade the milk-tea shop stands; what lies deeper than the glass in FPT's office, the store, the pyramid and the shops under Avida; which stall of the market sells
  what, but for Kuzina Guadalupe, the fruit, the grills and the salads, which are read off pictures; the bar's back; the open restaurants under the garden's trees; which shop stood in which bay of the mall (a bay of which
  nothing is known has a film over its glass) and which of eBloc 2's, named after the map of today, were open in his months, the coffee house's and the supermarket's plan, where the jigsaw boxes he told of were sold; the sides of eBloc 2, the hotel and the towers his pictures do not show; the podium's
  and the storeys' heights where no picture has them; which flat on Tower 2's north face is his; where the cranes stand on the towers; the colours of buildings the map gives none; the hills' colours; the level of the ground
  east of the garden, which really falls a few metres towards the mall.
- **Its checks** (`checks.mjs`): every square of the box and none too heavy, no routes, every spot of the atlas on
  ground he may walk, Tower 2's door the same in the atlas and the plan, the start on foot at the door in 2021 with no
  car, walking held to the walk area, stopped by FPT's glass and the dog's wall, let in by the shops' doors, up the
  steps from the street, into the market under its arch and by the side way, up to the bar's deck, through the mall's doors and down its escalator to the supermarket, a frame's cost at every spot and hour, in
  through the door at the world's hour and out where it lets out, the panel, a telephone. `node places/cebu/shots.mjs
  <dir> 1280x720 sang chieu toi` takes the pictures: on foot at each spot, then the studio's views.

## avida-cebu-t2: what it rests on

His studio on the 23rd storey of Tower 2, from 19 November 2020 to 6 March 2021: a place entered from the Cebu world by
Tower 2's lobby door, and a page of its own. It rests on his pictures inside it — the evening he came (19/11: from the
corridor's mouth, and from the window end back towards the kitchenette and the door), 20 and 22/11 (the right wall, the
window, the room by day from the bed's foot, the table and the right side), and the later ones of the table, the bed, the lamp
and the window — and on his pictures and films out of the window. It stands in four phases, each with what the pictures of
those days show: the evening he came, the first days, about New Year, the last weeks (`phases.js`: where what was moved about stood in each). Nothing was measured in the flat: the
room's 3.07 m by 5.38 m, its 2.52 m ceiling, the corridor to the door and where every piece stands were measured from
the pictures — nine cameras, their one lens and the room's planes solved together from the room's straight edges and three
thousand points the pictures share, the kitchen counter's 0.86 m for the scale, then each thing in the pictures that have
it — and checked by drawing the room from each of those cameras over the picture.
`places/avida-cebu-t2/EVIDENCE.md` goes through it part by part. Built in `room.js` (the shell, the window, the lights)
and `things.js` — the kitchenette (`kitchen.js`), the bed (`bed.js`), the furniture (`furniture.js`), what he worked with
(`tech.js`, `tables.js`) and what he left about (`life.js`, `moments.js`: what only one phase has) — all from `plan.js`, and all made of `shapes.js`: boxes with rounded edges,
soft things that swell and pinch, tubes bent along a path, turned and bevelled shapes, the soft dark where things meet the
floor, normal maps for the weave and the quilting (`cloths.js`). Every thing in the room is
in at least one of his pictures (EVIDENCE.md says which picture holds which); what no picture of a phase shows stands as in the first days.

Five things come after the page is up, from `world/` (some 4 MB for a phase; the build copies it to `dist/world/avida-cebu-t2/`). Until
they are there — or if they never come — the room stands with plain stand-ins, the drawn city and the engine's own lamps:

- **The cloth** (`cloth.bin`, `heap.webp`, `crease.webp`, `rumple.webp`, `seat.webp`; `linen.js`). The top sheet as he had thrown it back and the pillow behind it are rebuilt from three photographs of one
  minute, shape and colour, the left pillow, a folded corner of the sheet and his towel from one of them: `python3 data/cloth/corner.py <folder with the photographs> <cams.json>`, then `heap.py` with the same (`heap.c`, compiled by it; under a minute), whose picture the light's packing finishes (`data/light/pack.py`: `cotton` takes the morning's
  light off it: the fine creases stay in the picture, what is broad goes back into that morning's light; `userData.fade` in `lit.js`: at other hours the folds are drawn less, in the cotton's own colour). The pillow at the back, the curtains on their rings and his washing on the rod are cloth that was let fall and pulled about in the measured room; the fitted
  sheet is drawn tight over the mattress.
  `data/cloth`: `python3 scenes.py [pillows sheet curtains washing]` (`cloth.c`, compiled by it: threads as distance
  constraints in many small steps, contact with the room and with itself), then
  `python3 pack.py`. The bed made up, as he found it the evening he came, and the two pillows of the last weeks are let fall by `made.py` (`python3 made.py stacks pair over`, `creases <photographs> <cams.json>`, `pack` →
  `made.bin`, `made.webp`; fetched in those phases only). The creases on the fitted sheet and in the folding chair's seat are read off his photographs (`wrinkle.py`,
  `seat.py`, which need them), the smallest folds of the pillows and the washing made up after their kind (`rumple.py`). The washing hangs there in the last weeks only (IMG_5007, IMG_5050, IMG_5056).
- **The carrier bag's film** (`bag.webp`): its outline and its creases out of IMG_4538, laid by the same lines of sight on two sheets (`life.js`): `python3 data/bag/bag.py <folder with the photographs> <cams.json>`.
- **The wardrobe's wood** (`wardrobe.webp`): its front and its side out of the first evening's pictures, each put straight by its camera, the handles and what
  stands before it left out, the light taken off, all laid on one another by the lines of the wood: `python3 data/wood/wardrobe.py <folder with the photographs>
  <cams.json>`. `data/wood/boards.py` reads off the same pictures how light each board of the floor is (the table in `room.js`: `BOARDS`).
- **What the window looks out on** (`view-sang|chieu|toi.webp`; `outlook.js`), in the plain look: his own pictures and films from
  that window, laid where their cameras pointed and brought to the three hours' colours: `HUB=<folder with them>
  python3 data/view/view.py` (`cams.json`: the cameras). **These are his photographs, public with the repository and the page**, as is the one in
  `places/van-bao-507/photos.js`; they carry no camera data. In the animated look the city drawn from the map stands there
  instead (`view.js`), built only when it is asked for.
- **The room's own light** (`<phase>/light.json`, `light-<lamp>.webp`, `light-colour.webp`, `open.bin`: a set for each phase; `lit.js`), in the plain look: what each lamp, and the
  window at each hour, gives to the flat parts of the room (its charts), to every point of the cloth and to a grid in the
  air for all the rest (`open.bin`: how much of what the grid says comes to each point of a chair or a cup), worked out beforehand by following rays from surface to surface. The page adds up the lamps that burn at the hour (`BURN`) and
  lays the sum on the materials; what is shiny mirrors the room, drawn once an hour from beside the table, and dark glass
  (`userData.glass`: the television, the laptop asleep) the window itself with his picture of the city in it, the laptop also its own keys. By day the camera takes the room
  darker where the window is large in its picture, and lighter where it is not in it at all, as his telephone did (`place.js`: `expose`). In `data/light`, after any change to what
  stands in the room: `node build.mjs`, then for each phase it changes from here `node places/avida-cebu-t2/data/light/export.mjs <phase>`, then there `python3 bake.py <phase>`
  (`light.c`, compiled by it; some fifteen minutes a phase on two cores; `bake.py quick` for a coarse look, `bake.py bed` when only the creases of the fitted sheet have changed, `bake.py straight` when only a lamp's or the window's own light has: two minutes) and `python3 pack.py <phase>` (of `ngay-dau` it also writes `heap.webp`; `flat.json`: how the morning's light on the fitted sheet differs in the photographs from what was worked out, measured by `flat.py`), then `node build.mjs` again. A material says with
  `userData.shine` how much it mirrors beside smooth plastic (`night`: at night, else no more than plastic does), with `dull` how rough it is to one who stands before it (paint: along a wall one sees the
  window lie in it), with `low` that what it mirrors is drawn out towards one (a floor), with `thin` that light comes through it from behind as from before (the bag's film, the bottle); `userData.noBake` keeps it out of the light's way. A mesh with
  `userData.near` is a skin over a flat part and has that part's light (the wardrobe's warped door). The animated look keeps
  the engine's lamps and the painted shadows at the furniture's feet.

- **Its frame.** x to the right as one faces the window, z from the window wall into the room; the window looks out at
  22.4° (Tower 2's face on the map, and the light in his pictures: no sun comes in, morning or evening). `view.json`
  (written by `places/cebu/data/site.py`) carries the room to the world: the drawn city outside is the world's
  own map, turned into the room's frame — every building in front of it as it stood in 2021, the streets, greens and
  lots painted on a ground of the Terrarium heights, the map's trees, Avida Riala's cranes, the hills beyond. The roofs
  packed on the land the map calls residential and the trees over the yards are painted, not mapped (GUESSED, every
  one: his pictures show the houses, the map draws few).
- **The contract of a place entered from a world** (`checks.mjs`): the world's three hours (sang 7:45, chiều 17:30, tối
  19:30) and its sun turned by the window's bearing, `views.cua` just inside the door, the dot `ra-ngoai` on it,
  nothing made when the module is read, and the same picture when it is built again after its scene was disposed of. What
  `build` returns has `settled()`: when everything the hour shown needs has come (the checks wait for it). About New Year, at night, a touch on
  the table (`touch`) tells of one evening's coffee, the next turns it into another night's chess.
- **Guessed**: which flat of the face is his; the bathroom (in no picture: its door is drawn shut on the corridor's left
  wall, nothing behind it); the small things where the pictures are not sharp; the colours of the city outside, its
  roofs and its yards' trees.

