# The studio at Avida Towers Cebu, Tower 2 — what the place rests on

First built on 10 December 2026; rebuilt on 16 December from a measurement of his pictures, after the first build had the
room too long, the bed turned the wrong way and most of the furniture in the wrong places; its things remade on 17
December in their real shapes; gone over once more on 22 December, picture by picture: everything set to a second, finer
measurement, the sheets, the towel, the curtains and his washing made of cloth that was let fall, what is seen from the
window put together from his own pictures and films, and the light of the room worked out from its window and its lamps;
and, the same day, the kitchenette's end, the corridor and the lamp once more, from IMG_4523 and IMG_4824 together.
Numbers are **metres in the room's own frame**: x to the right as one faces the window (0 at the left wall), z from the window wall
into the room, y up from the floor (`plan.js`). The window looks out at 22.4° on the compass; `view.json` (`frame`)
carries the room to the Cebu world and back.

## Sources

All in his hub album `2018-2022/2020.11.15-philippines` (iPhone 11, its wide lens; times as the phone wrote them,
Cebu's own).

| What | Pictures |
|---|---|
| His flight in to Cebu, the afternoon of 19/11/2020 (the stay begins here; the pictures of October and of 14–15/11 are of Manila) | IMG_4507–4515, 16:52–17:11 |
| The studio the evening he came, from the corridor's mouth: the counter's end and its hanging black leaf, the wardrobe, the bed (no headboard: the black frame before its corner is a folding chair, folded, by the wardrobe), the black chair, the column and the soffit, the air conditioner, the window with its curtains, the television on its arm, the white desk with the router and a face mask, the oval table with two rolls of tissue, the plastic chair under it, the bin, a backpack, the suitcase against the other folding chair | IMG_4521, IMG_4522, IMG_4526, IMG_4527, 18:58–19:01 |
| From the window end back towards the door: the kitchenette in an L, the fridge, the microwave, the corridor and the door, the wardrobe from its other side | IMG_4523, 18:59 |
| The right wall from the bed: the television (a grey frame) flat to the wall, the white desk on its legs, a clear plastic bag on it, the backpack and a wicker basket under it; the oval table from its long side — the wire shelf just under its top with a silver box on it, its legs bent in under the top, rails near the floor; the white plastic chair (no arms, its back open in the middle), the black folding chair | IMG_4532, 20/11 09:41 |
| The room by day: from the bed's foot to the window (the shelf, the suitcase, the Kolin air conditioner, the window's frame, the bed unmade, the top sheet in a heap, the backpack with its blue straps by the desk); from the table (the base set back under the mattress band — a pull-out bed; on the desk the clear bag, a water bottle, a packet of crisps; on the table the mouse pad, a receipt; the bin); from the right side towards the window (the folded chair at the bed's head, a folded cloth on the bed) | IMG_4537, IMG_4538, IMG_4539, 22/11 11:37 |
| The laptop (a Lenovo IdeaPad L340 Gaming, its keys lit blue), the two tall speakers on their silver feet, the blue Logitech mouse on its Razer pad, a paper bag, its receipt and a plastic spoon | IMG_4547, IMG_4548, 23/11 10:38 |
| Lunch by the sink: a foam box of rice, egg and meat in its bag, a cup of soup, the dish soap, a sponge, a small white bowl | IMG_4549, 23/11 12:49 |
| An iced coffee from Bánh Mì Kitchen in front of the laptop | IMG_4609, 12/12 20:05 |
| The ThinkPad between the speakers, chess online at 2 in the morning | IMG_4816, 18/1/2021 02:01 |
| Straight up from the bed: the lamp of woven shades lit, how its bars run; the round light by the kitchenette, a bent square of glass, its rays over the ceiling; the smoke alarm; the top of the wall over the cupboards and, beyond it, of the wall with the door | IMG_4824, 27/1/2021 00:33 |
| The window at night, at dawn and at dusk, shirts drying on hangers on the curtain rod | IMG_5007 (28/1), IMG_5050 (25/2), IMG_5056 (26/2/2021) |
| The table again: the laptop, a video call on the phone on its stand, a hard disk; behind it the plastic chair (socks drying on its back), the desk piled up, the wicker basket, the backpack | IMG_2815, 3/3/2021 03:33 (iPhone 6s) |
| Out of the window: the night he came, a picture and a film; Avida Riala, its cranes and the town at noon; the evening with the piece of rainbow, a picture and two films, one of them through the wide lens; Christmas; New Year's night | IMG_4524, IMG_4525 (19/11/2020), IMG_4540 (22/11), IMG_4552, IMG_4554, IMG_4564 (24/11), IMG_4705 (25/12), IMG_4725 (1/1/2021 00:04) |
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
3. **The scale.** The kitchen counter's top at 0.86 m sets it; the door comes out 2.09 m high and 0.92 m wide, the little
   fridge 0.82 m and the wall cupboards' bottom 1.49 m from the floor, as such things are.
4. **Checked by eye.** The room was drawn from each of the six cameras and laid beside the photograph: the wardrobe, the
   bed, the black chair, the window, the air conditioner, the column, the table, the door and the kitchenette fall where
   the pictures have them.

5. **Once more, finer (22 December).** Every piece of furniture was drawn over all the photographs it shows in, from their own
   cameras, and moved until its edges lay on theirs; IMG_4537, whose camera had been the least sure (the bed had seemed 40 cm
   nearer the door in it), now agrees with the others. The window's panes were solved from IMG_4537, IMG_4538 and IMG_4539 at
   once: the three agree on every edge to a centimetre.
6. **The kitchenette's end and the corridor (22 December).** They rest on two pictures, taken from the two ends of the room:
   IMG_4523 and, straight up, IMG_4824. Sixty points and edges of the two (the tops of the walls, the beam, every cupboard, the
   counter, the hanging leaf, the fridge, the door, the round light, the sprinkler) were fitted at once, with the wardrobe,
   the counter's end and the bed where the other pictures have them; nearly all fall within 3 px. It put right what one
   picture alone had hidden: nothing juts out over the cupboards — what shows there is the wall itself, a cupboard's depth
   behind their doors; the corridor has no lower ceiling and no lamp; the wall is 8 cm and the door 20 cm nearer than was thought.
7. **The lamp.** Its six shades, the ends of its arms and its rose were found in IMG_4538, IMG_4539, IMG_4526, IMG_4527 and
   IMG_4824 and solved together: each shade to 2 px in all five. The bars, seen from right below in IMG_4824, laid on their
   plane and turned by a third and two thirds, fall on one another: one shape, three times.

What the pictures show well holds to a few centimetres, the rest to some 10.

## The room

- **Size** [measured from the pictures]: 3.2 m wide, 5.22 m from the window wall to the kitchenette's wall, the ceiling
  at 2.5 m; a corridor 1.07 m wide along the right wall goes on 1.5 m to the door out, under the same ceiling.
- **The window wall** [IMG_4527, IMG_4537, IMG_4538, IMG_4539]: in the left corner a column (0.2 × 0.25 m); the soffit
  across the wall from it, 0.43 m deep, its underside at 2.08 m; the window 1.2 m wide from 1.6 m, its sill at 0.27 m and
  its head under the soffit, two tall lights over one low one across the whole width (the transom at 0.87 m), the left tall
  one the light that opens; the Kolin window air conditioner left of it (0.53–1.15 m across, 1.67–2.05 m up) with its cord
  to the socket under it; the curtains on a chrome rod from the air conditioner to the right wall, eight rings each, pushed
  together into 16 and 19 cm at the rod and open to some 40 cm at the floor.
- **The left wall**, from the window: the column, the switch just past it [IMG_4539]; the bed, no headboard, its foot at
  2.02 m, 1.52 m wide (0.45–1.97 m), its head 0.12 m off the wall — a mattress of 1.9 m, 0.2 m thick, its top 0.495 m up
  (its near corner in IMG_4537, IMG_4538 and IMG_4539 at once) [IMG_4521, IMG_4522, IMG_4527, IMG_4538, IMG_4539];
  between it and the wardrobe the second folding chair, folded, on its feet and leaning on the wardrobe's side: a leg, a
  strip of its back and of its seat look out past the wardrobe, before the bed [IMG_4527, IMG_4539]; the wardrobe, 0.56
  m deep, from 2.32 to 3.1 m, 1.78 m high [IMG_4521, IMG_4523, IMG_4527]; the kitchenette's return from there to the
  corner, 0.69 m deep, the wall behind it 9 cm further in than the bedroom part's [IMG_4523], at its end the black table leaf: it hung down the evening he came [IMG_4523, IMG_4527] and stood
  up, a table 0.56 m out from the counter, its outer edge hanging a little, on the morning of 22/11 [IMG_4539] — so it is up by day and towards evening,
  and hangs at night. The beam along the wall's head, 0.35 m deep, its end showing as a box over the column [IMG_4527,
  IMG_4539].
- **Between the bed and the window**: the narrow shelf of honey wood, 0.9 m high, two compartments, turned towards the
  room, and his navy suitcase [IMG_4537, IMG_4538, IMG_4539].
- **The right wall**, from the window: the black stand in the corner [IMG_4537, IMG_4538]; the low white desk (0.6 m high,
  from 0.82 to 2.03 m) under the television, which its arm holds flat to the wall [IMG_4527, IMG_4532, IMG_4538]; the white
  plastic chair pushed under the table's end; the oval table (2.74–3.62 m: a top of dark wood round at both ends, its long
  side to the wall, the wire shelf just under it), the bin under it [IMG_4522, IMG_4527, IMG_4532, IMG_4538, IMG_4539,
  IMG_2815]. The black folding chair at the table and the black chair by the wardrobe stand as on 22/11/2020.
- **The kitchenette** [IMG_4523]: back along the left wall a cupboard and the one behind the leaf; the corner cupboard
  with its two doors on the slant and the sink over it; along the end wall a cupboard of a drawer over a door to 1.61 m;
  then the fridge (1.65–2.11 m, a round magnet on its door) and the corridor. Wall cupboards over both runs from 1.49 to 2.15 m, the
  microwave on an open shelf over the fridge, over them the wall itself with a sprinkler on it, the slim hood on the return, the
  cupboard over it a little higher and prouder; under it a flat black cooker with the rice cooker standing on it.
- **The corridor** [IMG_4523]: at its end the door out, cream, four panels, four hinges on its right, a lever and a deadbolt; the evening
  he came it stood some 20° ajar, the orange light of the house's corridor in the gap — so it stands at night here, and is shut
  by day; on the right wall before it the door phone; on the floor by the left wall a braided mat; a sprinkler under the ceiling.
- **The lights** [IMG_4521, IMG_4824]: the lamp of six woven shades at (1.62, 1.4): three flat bars bent in an S, each butted against
  the side of the next so that they make a triangle under the rose, three rods down to its corners; each bar carries one shade
  and sends out a shorter arm, hooked round, with another; one shade has lost its glass. It hangs a little crooked, the side by the bed higher.
  A round light at (1.62, 3.99) by the kitchenette: a square of bent glass under a white pan, held by clips, its bulb to one side; the smoke
  alarm at (1.62, 3.17) between the two.
- **The floor** [IMG_4537 to IMG_4539]: pale boards with a fine grain, laid across the room; a brown scrape on
  them, 17 cm long, at (1.43, 3.73) [IMG_4523, IMG_4526, IMG_4539].
- **What lay about** — each from the picture that shows it, so the room holds at once things of different days (from
  the evening he came to the week he left): on the counters the dish rack, the knife block, a green board, the kettle,
  the rice cooker [IMG_4523] and the lunch of 23/11 by the sink [IMG_4549]; on the bed the top sheet thrown back in a
  heap and a folded towel, as on the morning of 22/11 [IMG_4537, IMG_4539]; on the desk the thin clear bag, a bottle of
  water, a yellow packet, the router, the controllers and the leads [IMG_4538]; under it the wicker basket and by it the
  backpack, its straps on the floor [IMG_4532, IMG_4537, IMG_2815]; on the table the laptop, the speakers, the mouse on its
  pad, the paper bag and receipt [IMG_4547], the iced coffee [IMG_4609], a roll of tissue [IMG_4522], the phone on its stand
  [IMG_2815], the silver box on the shelf [IMG_4532]; on the curtain rod, towards evening and at night, black shorts drying
  in front of a teal T-shirt and two small things farther along, on wire hangers, and an empty hanger [IMG_5007, IMG_5050,
  IMG_5056]; by day nothing hangs there [IMG_4537].

## The cloth

The fitted sheet, the three pillows in their cases, the top sheet, the towel, the two curtains and the washing are not
drawn: they are sheets of thread that were let fall in the measured room (`data/cloth`: a cloth program in C, its scenes
in Python) and pulled the way the pictures have them. Where things lie on the bed comes from IMG_4537 and IMG_4539
together, taken from two sides of it a moment apart: what is seen in both — the ends and the folds of the top sheet, the
hem with its tucks, the pillows' ends — was found in the room from the two lines of sight, which pass each other within
a centimetre or two; the pillows' outlines and the towel's corners were then brought to lie on theirs. So: one pillow at
the head with its open end towards the room, two by the window side; the top sheet thrown back against them, puffed up
at the pillows and gathered into a tail that reaches the bed's foot; the towel folded in half and in half again. Each
curtain hangs on its rings, opening downwards as far as its two edges do in IMG_4537 and IMG_4538; the shorts and the
T-shirt as in IMG_5050 and IMG_5056. The creases on top of the fitted sheet are his own: read off the light they catch
in IMG_4537 and IMG_4539 (`wrinkle.py`), which, laid on the bed, put each of them in the same place.

## The light

What each lamp, and the window at each hour, gives to every surface of the room was worked out beforehand by following rays
from surface to surface (`data/light`); the page adds up what burns at the hour. The daylight was weighed against his
photographs: how much light each part of the view gives was solved from what the walls, the ceiling and the bed get of it in
IMG_4537, IMG_4538 and IMG_4539. The round light is cold white, the lamp of woven shades warm [IMG_2815, IMG_4824]; how light
or dark the walls, the sheets and the floor are was compared under the round light alone, as in IMG_4521, IMG_4523 and
IMG_4527, the evening he came.

## What is seen from the window

His own pictures and films, laid where their cameras pointed (`data/view`): noon of 22/11/2020 [IMG_4540] for the morning,
the evening with the piece of rainbow of 24/11 [IMG_4552], the night he came, 19/11 [IMG_4524, IMG_4525]; what those do not
reach comes from the evening's wide film [IMG_4564], New Year's night [IMG_4725] and Christmas [IMG_4705], brought to the
hour's colours. In the animated look the city drawn from the map stands there instead.

## Guessed

- The bathroom: in no picture. It must lie behind the kitchenette's wall, and its door on the corridor's left wall, by the mat —
  drawn shut there, nothing behind it. What shows of the house's corridor through the gap of the door: a strip a few centimetres
  wide in IMG_4523.
- Which flat of Tower 2's north-north-east face is his (near its east end); the storeys' height (2.9 m) and so the
  window's 67 m over the ground.
- Of the view: the leaves of the woods left of 16° to the left (the evening film has them black), the noon sky left of 14° to
  the right (its clouds are IMG_4540's own, again), everything beyond 56° to the left.
- The drawn city's frame is anchored 0.2 m left of where the window's middle was first thought to be (`site.py`: `WX`); it
  does not show in what lies 50 m and more away.
- The small things where his pictures are not sharp (what is in the bag, on the stand, what the silver box is); the
  creases of the fitted sheet where the heap and the pillows hide it; that the things of different days stood there
  together.
- The drawn city: the roofs on the land the map calls residential and the trees over the yards are painted where the map has
  none (his pictures show them packed there); the walls' colours where the map gives none; where the cranes stand on
  Avida Riala's towers.
