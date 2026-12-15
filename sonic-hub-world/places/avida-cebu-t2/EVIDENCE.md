# The studio at Avida Towers Cebu, Tower 2 — what the place rests on

First built on 10 December 2026; rebuilt on 16 December 2026 from a measurement of his pictures, after the first build
had the room too long, the bed turned the wrong way and most of the furniture in the wrong places. Numbers are
**metres in the room's own frame**: x to the right as one faces the window (0 at the left wall), z from the window wall
into the room, y up from the floor (`plan.js`). The window looks out at 22.4° on the compass; `view.json` (`frame`)
carries the room to the Cebu world and back.

## Sources

All in his hub album `2018-2022/2020.11.15-philippines` (iPhone 11, its wide lens; times as the phone wrote them,
Cebu's own).

| What | Pictures |
|---|---|
| His flight in to Cebu, the afternoon of 19/11/2020 (the stay begins here; the pictures of October and of 14–15/11 are of Manila) | IMG_4507–4515, 16:52–17:11 |
| The studio the evening he came, from the corridor's mouth: the counter's end and its hanging black leaf, the wardrobe, the bed and its headboard, the black chair, the column and the soffit, the air conditioner, the window with its curtains, the television on its arm, the white desk, the oval table | IMG_4521, IMG_4522, IMG_4526, IMG_4527, 18:58–19:01 |
| From the window end back towards the door: the kitchenette in an L, the fridge, the microwave, the corridor and the door, the wardrobe from its other side | IMG_4523, 18:59 |
| The right wall from the bed: the television flat to the wall, the white desk, the oval table seen end on (its lower wire shelf), the white plastic chair, the black folding chair | IMG_4532, 20/11 09:41 |
| The room by day: from the bed's foot to the window (the shelf, the suitcase, the Kolin air conditioner, the window's frame); from the table; from the right side towards the window | IMG_4537, IMG_4538, IMG_4539, 22/11 11:37 |
| The laptop (a Lenovo IdeaPad), the two tall speakers, the blue Logitech mouse on its pad | IMG_4547, IMG_4548, 23/11 10:38 |
| Lunch by the sink | IMG_4549, 23/11 12:49 |
| The ThinkPad between the speakers, chess online at 2 in the morning | IMG_4816, 18/1/2021 02:01 |
| The lamp of woven shades lit, the round light by the kitchenette | IMG_4824, 27/1/2021 |
| The window at night, at dawn and at dusk, shirts drying on hangers on the curtain rod | IMG_5007 (28/1), IMG_5050 (25/2), IMG_5056 (26/2/2021) |
| The table again: the laptop, a video call, a hard disk | IMG_2815, 3/3/2021 03:33 (iPhone 6s) |
| The day he left: in the lift with his luggage, the lobby, the taxi, the airport | IMG_5149–5162, 6/3/2021 11:02–13:37 |

The building: OpenStreetMap (© OpenStreetMap contributors, ODbL) — Tower 2 (way 290801490) on the podium of Avida
Towers Cebu (way 952107286); his window on the tower's face that looks north-north-east (`places/cebu/data/site.py`).
What the window looks out on: the same map and the Terrarium heights, as `places/cebu/data/site.py` writes them.

## How the numbers were found

Nothing was measured in the flat. The numbers come from six of his pictures (IMG_4521, 4523, 4527, 4537, 4538, 4539):

1. **Each picture's camera turn.** The room's straight lines (wall edges, the window's frame, the cupboards, the
   wardrobe) were found in each picture and sorted into the room's three directions; with the iPhone 11 wide lens
   (26 mm equivalent: 1202 px across a 1600 px frame, 1538 px for a 1536 px upright frame — the photographs' lines
   agree with it) that gives how each camera was turned and tilted.
2. **One room fitted to all six.** Corners and edges seen in more than one picture — the air conditioner, the window's
   frame, the soffit's lower edge, the column, the lamp's canopy, the shelf, the wardrobe, the counter's end, the
   bed's foot, the cupboards' plinths, the fridge, the window wall's foot — were clicked in every picture they show in,
   and one set of numbers (the room and the cameras together) was fitted to all of them by least squares; most points
   land within 10 px of where they were clicked.
3. **The scale.** The kitchen counter's top at 0.87 m sets it; the door comes out 2.13 m high, the little fridge
   0.82 m and the wall cupboards' bottom 1.52 m from the floor, as such things are.
4. **Checked by eye.** The room was drawn from each of the six cameras and laid beside the photograph: the wardrobe, the
   bed, the black chair, the window, the air conditioner, the column, the table, the door and the kitchenette fall where
   the pictures have them.

They hold to some 10 cm. One picture disagrees: from IMG_4537 (taken over the bed's foot) the bed seems to come some
40 cm nearer the door than the other five pictures put it; it sees only the window wall and the bed, so its camera is
the least sure, and the bed stands where the other five agree.

## The room

- **Size** [measured from the pictures]: 3.2 m wide, 5.3 m from the window wall to the kitchenette's wall, the ceiling
  at 2.5 m; a corridor 1.1 m wide along the right wall goes on 1.55 m to the door out, its ceiling at 2.35 m.
- **The window wall** [IMG_4527, IMG_4537, IMG_4538, IMG_4539]: in the left corner a column (0.2 × 0.25 m); the soffit
  across the wall from it, 0.43 m deep, its underside at 2.08 m; the window 1.13 m wide from 1.65 m, its sill at
  0.31 m and its head under the soffit, two tall lights over two low ones (the transom at 0.89 m), the left tall one the
  light that opens; the Kolin window air conditioner left of it (0.53–1.15 m across, 1.67–2.05 m up) with its cord to the
  socket under it; the curtains on a rod from the air conditioner to the right wall.
- **The left wall**, from the window: the column, the switch just past it [IMG_4539]; the bed, its black metal
  headboard on the wall, its foot at 2.02 m, 1.52 m wide (0.45–1.97 m) [IMG_4521, IMG_4527, IMG_4538, IMG_4539]; the
  wardrobe, 0.57 m deep, from 2.3 to 3.1 m, 1.8 m high [IMG_4521, IMG_4523, IMG_4527]; the kitchenette's return from 3.1 m
  to the corner, 0.62 m deep, the black table leaf hanging from its end [IMG_4523, IMG_4527]. The beam along the wall's
  head, 0.3 m deep, its end showing as a box over the column [IMG_4527, IMG_4539].
- **Between the bed and the window**: the narrow shelf of honey wood, 0.92 m high, two compartments, and his navy
  suitcase [IMG_4537, IMG_4538, IMG_4539].
- **The right wall**, from the window: the black stand in the corner [IMG_4537, IMG_4538]; the white desk (0.55–1.55 m)
  under the television on its swing arm, turned towards the bed [IMG_4527, IMG_4532, IMG_4538]; the white plastic
  chair; the oval black table on its metal frame (2.45–3.45 m), the bin under its near end [IMG_4527, IMG_4532,
  IMG_4538, IMG_4539]. The black folding chair at the table and the black chair by the bed stand where his pictures
  most often show them.
- **The kitchenette** [IMG_4523]: back along the left wall a cupboard and the one behind the leaf; the corner cupboard
  with its two doors on the slant and the sink over it; along the end wall a cupboard of a drawer over a door to 1.55 m;
  then the fridge (1.57–2.07 m) and the corridor. Wall cupboards over both runs from 1.53 to 2.2 m, the microwave on an
  open shelf over the fridge, a soffit box over them with the smoke alarm, the slim hood over the cooker on the return.
- **The lights** [IMG_4521, IMG_4824]: the lamp of five woven shades at (1.63, 1.4); a round light at (1.63, 4.1) by
  the kitchenette.
- **What lay about**: on the counters the dish rack, the knife block, a green board, the kettle, the rice cooker
  [IMG_4523]; on the desk a shopping bag, a bottle of water, the router [IMG_4527, IMG_4538]; on the table the laptop,
  the speakers, the mouse on its pad [IMG_4538, IMG_4547]. The room is drawn as he lived in it (the laptop out, the
  suitcase by the window), not as it was the evening he came.

## Guessed

- The bathroom: in no picture. It must lie behind the kitchenette's wall, and its door on the corridor's left wall —
  drawn shut there, nothing behind it.
- Which flat of Tower 2's north-north-east face is his (near its east end); the storeys' height (2.9 m) and so the
  window's 67 m over the ground.
- The view's frame is anchored 0.2 m left of the window's middle (`site.py`: `WX`, from the first build); it does not
  show in what lies 50 m and more away.
- The small things where his pictures are not sharp (what is in the bag, on the stand, on the lower shelf of the
  table); the colours of the floor's boards and the walls by eye.
- Outside: the roofs on the land the map calls residential and the trees over the yards are painted where the map has
  none (his pictures show them packed there); the walls' colours where the map gives none; where the cranes stand on
  Avida Riala's towers.
