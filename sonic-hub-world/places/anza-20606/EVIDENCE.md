# anza-20606 — what each part rests on

His flat, number 19 of "Anza Townhomes" at 20606 Anza Ave, Torrance, 28 April 2019 to 30 March 2022. The
building was never measured: its sizes are worked out from his photographs (Sonic Hub's library, albums under `usa/`) and from
its outline on OpenStreetMap (way 442655781). Three pieces of furniture he did measure, with his phone (see "His room,
solved"). Numbers live in `plan.js`, each with its source; this file
tells the story picture by picture and lists what is guessed. People in the pictures are not described here.

## The photographs

| set | date (library) | what it gives |
|---|---|---|
| `usa/2022.02.05-anh-ben-chup`, IMG_0305–0328 | 5/2/2022 14:14–14:24 | taken from low down all over the flat: the other bedroom (IMG_0305–0314, see the corrections below), the stair from its head (IMG_0315–0317, the treads counted), the landing, the front room's shut door, the sun on the slider's blinds (IMG_0323–0328) |
| `2019.08.31-san-francisco-2019/by-a-dinh`, IMG_0332–0370 | the library says 1/9/2019 08:00–10:54 | **the same series**: numbered straight on from IMG_0328, the same low camera, and the Tết branches of 2022 stand in the dining room (IMG_0332) — so 5/2/2022, filed in another album under a wrong date. The stair from the side (IMG_0333), the TV table (IMG_0334), under the flight (IMG_0335), the planks (IMG_0336), the sofa under the window (IMG_0338–0339), the stair from its foot (IMG_0361), the front door open on the pool court (IMG_0363, IMG_0365, IMG_0369) |
| `usa/2022.01.30-tet-holiday` | 30/1–6/2/2022 | the dining room from the living room (IMG_8986, 8987, 8989), the clock (IMG_9003), the kitchen from the table (IMG_9210, 9215, 9224, 9228) |
| `usa/2022.02.08-sinh-nhat` | 8/2/2022 | the kitchen's corner, the refrigerator, the fish tank (IMG_9276, 9279) |
| `usa/iphone-2021`, `usa/piano` | 4–7/2021 | his room: the mattress (IMG_6681–6683, 25/4), the piano's arrival (IMG_6958–6961, 23/5), the desk (IMG_7036, 11/6), the closet and the door (IMG_7353, 7355, 12/7), the bathroom (IMG_7412, 16/7), the television (IMG_7488, 19/7) |
| `usa/iphone-2019`, `usa/iphone-2020` | 2019–2020 | the red lacquered table (IMG_3462, 25/12/2019); the pool court from its south-east corner (IMG_3822–3823, 24/3/2020) |
| `usa/2022.03.30-chuyen-nha-san-bay` | 30/3–1/4/2022 | the rooms emptied: his room (IMG_9882–9886, the night of 30–31/3: its width and its window measured on these), the dining room (IMG_9859–9860), the stools (IMG_9887); the door from outside with the number 19 (IMG_9894–9895, 31/3); the storage cupboards at the stall (IMG_9907, 1/4) |

Not his flat (dark wood floor, a cream kitchen): IMG_7145 (27/6/2021) and IMG_8976–8978 (30/1/2022) — not used.

**How they are reached.** The library is open to read at the address in `engine/hub.js` (`API`): `/media-files/search?from=…&to=…`
gives a page of records, each with its file's address. Asked without the flag for people, and only the file's name, date,
size and address are kept. Pictures are looked at from a scratch folder outside the repo and are never copied into it.

**Corrections of 22/12/2026.** (1) IMG_0305–0314 of 5/2/2022 are NOT his room: that window has over a metre of wall to
its west and about half a metre to its east, his has 0.39 m and 0.82 m — it is the other bedroom, which was not his (shut, not built).
(2) The library now has IMG_0332–0370 in the album of 5/2/2022 under their right date.

## His room, solved (22/12/2026)

Twelve pictures were solved together: the same corners, window, outlets, heater, switch, door, desk, table and piano seen in
each, the lens each file states (13 or 26 mm), one room and twelve cameras as the unknowns. Most points come within 5 px
of 1100, the worst within 9. The scale rests on **his own measures of 26/3/2022** (IMG_9802–9806, pictures of the furniture
with the measure drawn over them): desk 1.06 × 0.76 m, low table 1.19 × 0.80 m, drawer unit 0.30 m wide — and on the
piano's 52 white keys (1.222 m); an 8 ft ceiling was allowed ±4 cm and came out at 2.443 m.

| what | solved | before |
|---|---|---|
| width · depth (window wall to closet wall) · height | 2.96 · 3.43 · 2.44 m | 2.97 · 3.60 · 2.44 |
| window: from the east wall, width, sill, head | 0.82, 1.76, 1.18, 2.05 | 0.81, 1.77, 1.13, 2.03 |
| closet opening in the north wall | 0.43 … 2.22 m from the west wall | 0.45 … 1.95 |
| door: its knob side from the window wall | 2.63 m | 2.79 |
| heater: from the window wall; up | 1.58 … 1.86; 0.26 … 0.74 | 1.40 … 1.69; 0.17 … 0.74 |
| switch: from the window wall, up · outlets | 2.36, 1.27 · south 1.12 m from the west wall, east 1.18, west 1.60 and 2.02 from the window wall, all 0.30–0.35 up | by eye |
| building across the yard | wall about 7.8 m from his window (±1 m), two windows 2.46 m over his floor | a plain box at 6 m |

Every thing in the room is a row of `things.js` with its photographs, how its place was found, and what of it is a guess.

### The standpoints (standpoints.js; `node places/anza-20606/standpoints.mjs <out dir>` renders the built room from each)

| picture | taken | what it shows of the room | pose |
|---|---|---|---|
| IMG_2088 | 28/4/2019 19:17 | from the doorway, blurred: the room empty, a foam mattress half unrolled in its wrapping | fitted (within 10 px of 2000) |
| IMG_2093, 2095, 2096 | 2/5/2019 00:38–00:41 | bed, lamp in the south-east corner, low white shelf | the second solve |
| IMG_2108, 2109 (2110 the same) | 12/5/2019 22:20 | the desk and what is on it, chair, shelf under the window, lamp | the second solve |
| IMG_2111, 2112 | 12/5/2019 22:22 | west wall, drawers, the closet's open west part, the foot of the bed | the second solve |
| IMG_2113 | 12/5/2019 22:32 | the desk from its chair | the second solve |
| IMG_3462 (3463 the same) | 25/12/2019 16:53 | the low table bare, drawer unit, grey sheet | fitted |
| IMG_3964 (3965, 3966 the same) | 19/7/2020 17:39 | the closet half open, a dark red case and the blue pack before it | fitted (within 16 px of 2000; the telephone's front lens, came out at 23 mm) |
| IMG_6681, 6682, 6683 | 25/4/2021 22:48 | north-west corner; window wall; table from above | solved, solved, fitted |
| IMG_6958 | 23/5/2021 17:21 | the table from above with the day's things (the piano laid across it) | fitted |
| IMG_6960, 6961 (6962 the same) | 23/5/2021 19:44 | piano, lamp, desk, both chairs; piano from in front | solved; 6960 once more, below |
| IMG_7038 (7016–7021, 7036, 7037 closer) | 11/6/2021 11:47 | the desk and its screens | the third solve |
| IMG_7353, 7354, 7355 (7356 the same) | 12/7/2021 13:29 | table and open closet; chair, shut door, piano | solved |
| IMG_8655 | 15/12/2021 22:02 | the monitor and the black laptop | the third solve |
| IMG_8697, 8698 | 23/12/2021 15:32 | the whole window side | solved |
| IMG_9528 | 13/3/2022 00:04 | the low table as a second desk | by eye |
| IMG_9770 | 26/3/2022 03:03 | from the bed: ceiling, shut door, closet, chairs, lamp | solved |
| IMG_9884, 9885 (9882, 9883, 9886 the same) | 31/3/2022 00:51 | the room emptied | solved |

Looked at for things only, no standpoint worked out (too close, too dark or blurred): IMG_2636–2678 (9/2019, laptops), 2808, 3749, 3754, 3815, 3954–3963, 3967–3977,
4017–4023, 4192–4195, 4213 (2020), 6684, 6926, 6991–6994, 7352, 7360–7362, 7548, 7918, 7919, 8220, 8380, 8408–8414, 8429, 8652, 8653, 9544,
9802–9806, 9817. The rest of the flat (IMG_0315–0370, 7412, 7488, 7644–7648, 7800, 8986–9279, 9529–9534, 9859, 9860) keeps the places
of November; of it only IMG_9532 was fitted anew (its window and corner within 20 px), for the living room's west side.

### The second solve: his first weeks here (24/12/2026)

IMG_2088 (28/4/2019), IMG_2093–2096 (2/5) and IMG_2106–2113 (12/5) are of this room: the same window with the socket under its middle, the same stub of wall beside the closet,
the same sockets and floor. So he had it from 28/4/2019 at the latest, not from September as was guessed from an account book.

Nine of them were solved together (their lens the same telephone's: it came out at 1682 px of 2000, the maker's 29 mm gives 1687), the room's own numbers held to what the first solve gave (±1 cm)
and nine points of the desk's things (speakers, laptop lid, mug, mouse) as unknowns seen in up to four pictures each. Most points come within 3 px of 2000, the worst within 7. What came out:

| what | where |
|---|---|
| the desk on 12/5/2019 | x 2.22 … 2.97, z 8.64 … 9.70: against the east wall, 7 cm nearer to it than in 2021 (±2 cm; its size is his own measure) |
| the lamp | 2/5: (2.83, 9.57), the south-east corner · 12/5: (2.83, 8.51), between the desk and the heater. Its small shade was held upright, as in the pictures of 7 and 8/2020; in 2021 it looks down and out |
| the white shelf, 0.60 × 0.30 × 0.30 m | 2/5: against the east wall, z 8.68 … 9.27, empty · 12/5: under the window, x 1.45 … 2.05, a shut laptop on it, books and four green cartons in it |
| the chair | (2.06, 9.17), its seat half under the desk |
| the closet's west door | drawn back 0.77 m; in it new quilts in their plastic, a dark red case with clothes thrown on it, a black case on end, jackets, a yellow bag |
| along the west wall from the closet to the bed | drawers · a bag of instant coffee · a blue and grey pack · two brown shop bags |

### The third solve: the desk, the lamp and what lay on the desk (24/12/2026)

Held beside their photographs, the lamp, the desk's base and the machines on the desk stood out as wrong by a hand here and there. They were measured anew, each thing with its own known size.

- **The desk is 0.833 m high** (0.85 before). Three pictures say so apart: its corners stand 1.06 m apart in IMG_6682 at 0.829 m and 0.76 m apart in IMG_8698 at 0.835 m, and with the height left free the
  solve of 5/2019 gives 0.832. Everything whose place was found by laying a picture's pixel on the desk was laid down again at that height.
- **Where it stood:** 12/5/2019 its middle at (2.587, 9.155) · 25/4/2021 (2.586, 9.268), against both walls · 23/5 and 11/6/2021 (2.566, 9.12), turned 2° · 23/12/2021 (2.559, 9.137), turned 2.6°.
- **Its base**, plain in IMG_6682, 8698, 2108 and in IMG_0438 of the Gardena room, where the same desk stands: along the wall one long U of steel tube with its foot on the floor; on his side two legs that lean out,
  with a sleeve and a knob on each; a hinge on each upright with a rail across to its leg; a rail from upright to upright. It was drawn as two trestles before.
- **The floor lamp's own measures** (IMG_6682, 6960, 8697, 8698 together, most ends within 4 px of 2000): the bowl's rim 1.83 m up and 0.25 m across, the dark horn under it from 1.65 m, the neck's joint 1.15 m up, the neck about 0.24 m
  long, the small cup 0.145 m across. On 23/5/2021 it reads 3.5 cm lower. Its pole never stood straight: it leans 3 to 6 cm in every metre. How it stood, the neck and the cup, day by day (`lean`, `neck`, `cup`, `look`):
  2/5/2019 in the south-east corner, the cup towards the door and down · 12/5/2019 the cup upright · 25/4/2021 its foot half under the desk's north edge (its middle at 2.605, 8.75), the cup to the west · 23/5/2021 · 11/6/2021 (only the cup
  is in the picture, from below: the pole and the foot are guessed) · 23/12/2021 the cup down over the desk.
- **IMG_6960's camera** once more, from the corner, the window's lower corner, edge and sill and the socket under the piano: all within 1 px. **IMG_7038** and **IMG_8655** with the things they show (two laptops, the monitor, the corner): 26.9 and
  25.8 mm (a lens focused near takes in a little less than its number says).
- **The piano on 23/5/2021** stood 5 cm nearer the wall and 0.10 m nearer the desk than drawn; its case ends in cheeks that slope to the front, with the chassis set in under them; its stand has a foot 0.57 m long at each side, a post that leans to
  the player, two rails and a strut between (IMG_6960, 6961, 0438).
- **The low white shelf of 2019 is there again on 23/12/2021**, in its old place under the window, with the glass that has a flag on it (IMG_8697, 8698): a smaller white step had been drawn there.
- **The piano's chair on 23/12/2021** stood 0.2 m back from the keys (2.14, 8.04), the desk's chair on 25/4/2021 pushed up to the desk (2.02, 9.29).

A thing that only stood a little otherwise from one picture to the next is one thing in several rows (`same`): in the count that makes the stretches (meta.js) it neither came nor went.

### 2019–2020 by date

28/4/2019 the empty room · 2/5 the bed made · 12/5 the desk · 23/9 (18:16) a silver laptop on it, a glass and a tin with a flag, two packs by the door · 23/9 (23:43) the grey laptop of his work · 24/9 (0:25) the box
of a new one, from 1:14 the new one itself · 25/12 the low red table, a wrapped present on the drawers · 22–23/3/2020 two laptops side by side · 19/7 the closet half open, the dark red case and the blue pack
before it, a cup of iced coffee, a plate · 9/8 a navy jacket over the chair, the low table and the floor by it full of bags (IMG_4020 dark; IMG_4213 of 25/9 shows them from above) · 3/9 the box of a game machine · 6/9 the machine
itself on the shut laptop. A thing of those two years stands until a photograph shows its place without it, or it elsewhere: that is an assumption, and the rows it matters for say so. No monitor stood on the desk in any picture
before 25/4/2021 (IMG_2113, 3815, 3977 show its corner without one): the row that guessed one there is gone.

### What no photograph settles

The days of 2019–2020 between those of the pictures (above); whose the smaller things on the shelf and in the bags were and what is in them; the closet's east half; what stood behind the shut door's side of the north
wall; the east wall behind the piano above 1.3 m; whether the window stood open; the
morning's light at 9:45 (no picture between 6 and 10 o'clock that shows the window); where the inlaid panel he measured
on 26–27/3/2022 (IMG_9807, 1.19 × 0.74 m) usually was — it is not built.

## Where it stands, which way it faces

- **The block**: through the open front door (IMG_0365) a sunlit cream two-storey wing with teal trim and a red door
  stands 9–10 m off with shrubs between — across the pool court. No sun comes in at the door or the front window while
  the wing opposite is in sun, and the sun lies on the slider's blinds at 14:24 (IMG_0323–0328) → the door and the front
  window face **north**, the slider **south**. The only block of the ring with a court to its north and nothing over
  it is the south-west block (map: x 3044.8…3068.6, z 8835.7…8845.8). SURE.
- **Which unit**: the block is 23.8 m long; his pictures of the row (24/3/2020, 31/3/2022) show four doors → 5.95 m a
  unit. Outside his door looking west only one more red door follows before the west wing, and the pool's east end is
  at his door → the second unit from the west. GUESSED (it could be the third: then every world x is 5.95 m more).
- **The box**: 5.95 m party wall to party wall (walls of 0.20 → 5.75 m clear); 10.1 m deep (walls of 0.14 → 9.80 clear).
  Floor to floor 2.70 m (14 risers of 7⅝ in), ceilings 8 ft (2.44 m: what such a house of 1963 has; IMG_9884 holds it to
  ±10 cm).

## Ground floor

- **Front wall** (IMG_0363, IMG_0365, IMG_0369; outside IMG_9894–9895): a wide slider of three lights behind vertical
  blinds, x 1.05…3.45, sill 0.90, head 2.05; the door x 4.75…5.66 (36 in), hinged east (the brass knob and deadbolt
  on its west side, IMG_0317), swinging in against the east wall; between them 1.3 m of wall with the chime's box over
  two switches inside (IMG_0365) and, outside, the lantern, the bell and a bush. Scale from the door: 165 px a metre
  in IMG_0365 gives the 1.33 m between window and door.
- **The stair** (IMG_0333 from the side, IMG_0315–0317 from the top, IMG_0361 from the foot): one straight flight
  along the east wall, rising south from 1.25 m inside the door; 13 treads counted from the top, so 14 risers;
  carpeted grey treads on white steel stringers, no risers; a white rail with thin balusters. The level rail along
  the upper floor's edge beside the flight is GUESSED (the pictures show the sloping rail only).
- **The block south of the stair's head** (x 3.45…5.75, z 4.05…7.30): its west face is the television's wall
  (IMG_0334, IMG_7488); a door with a white casing south of that (IMG_8986, IMG_9210, IMG_9279 — the small room behind
  it lit yellow). What it is (a lavatory under the landing) is GUESSED; it is drawn shut and not built.
- **Floors**: grey-brown wood-look planks in the living room (IMG_0336, IMG_9884), white tiles of a foot from the
  block's door southward (IMG_8986, IMG_9860).
- **Back wall**: the sliding glass door x 1.10…2.90 (IMG_8986: on a south wall about 175 px for 3.45 m, the glass
  from 0.9 to 2.9 m from the west wall), the east leaf with a white grid, vertical blinds drawn back from it.
- **Kitchen** (x 3.45…5.75, z 7.30…9.80), open to the dining area: grey flat-panelled doors with bar pulls under a
  soffit, a black range with a steel microwave over it on the north run, the white refrigerator, freezer on top, at
  its east end (IMG_9210, 9224, 9228, 9279, 8986). The south run and the sink are GUESSED; so is the ceiling light.

## Upper floor

- **Landing and strip** (IMG_0315–0317, IMG_0361): the landing at the stair's head, a strip of floor beside the
  flight's upper half; the front bedroom's door at the strip's north end. That room was not his: shut, not built,
  its depth (2.8 m) GUESSED.
- **His room** (back, x 0…2.97, z 6.37…9.80): see "His room, solved". The closet with white sliding doors in the north wall (IMG_7353, IMG_7355, IMG_6681);
  the door in the east wall at its north end, knob south (IMG_7355).
- **Bathroom** (IMG_7412, from its door): the tub with sliding glass doors on the left, the vanity with a white tiled top,
  an oval basin and oak doors on the right, a frosted sliding window over a towel rail between them, cream tiles;
  2.07 m across (tub 0.76 + 0.75 + vanity 0.56). The toilet's place, the strip light, and the cupboard between the
  bathroom and his room are GUESSED.

## Furniture (rooms.js) — and the year it stands in

| piece | picture | years |
|---|---|---|
| beige three-seat sofa under the front window | IMG_0338–0340 | all |
| shoe rack between window and door; white chest of drawers at the stair's foot | IMG_0317, IMG_0365, IMG_9279 | all |
| two white bar stools with dark pads | IMG_0365, IMG_9887 | all |
| oak chest and a clothes rail under the flight | IMG_0335 | all |
| television on a long grey table edged in pale wood, a slip with the word over it | IMG_0334, IMG_7488 | all |
| pine table, four ladder-backed chairs, a spindle-backed chair with a cushion | IMG_8986, IMG_9860 | all |
| low dark bench along the west wall, the clock over it | IMG_8986, IMG_8989, IMG_9003 | all |
| ceiling fan with its light | IMG_8986, IMG_8989 | all |
| fish tank on a pale cupboard at the kitchen's corner | IMG_8986, IMG_9210, IMG_9279 | all |
| Tết branches in a tall glass vase on the bench, red envelopes | IMG_8989, IMG_9003, IMG_0332 | 2022 |
| his room: 308 rows in `things.js`, their kinds in `engine/room.js` and, of 2019–2020, in `first.js` | each row names its own | by date, below |
| the living room's west side: a desk with shelves, a second floor lamp, a calendar and loose sheets on the wall, black drawers, a striped mat | IMG_7645, 7800, 9532 (`LIVING` in `things.js`) | 2021–2022 |

### His room by date (22/12/2026, second round)

Every row of `things.js` has the dates it stood there (`from`, `to`; a day, or a day and an hour), so that each photograph finds
the room of its own moment. It comes to 29 states: 14 of 2019–2020 (above) · 25/4/2021 (the night he came back; from 23 h the bed made: IMG_6684) · 23/5/2021 by day (the
piano laid on the low table) · the same evening (on its legs) · 7/6 · 12/7 · 15/8 · 7/11 (a lit tablet on the music rest in the evenings: the clips IMG_8386, 8503, 8511) · 15/12/2021 (that evening the mug and the mouse by the monitor) · from the next day as on 23/12 · 23/12/2021 from 15:34 (a jacket changed chairs between
IMG_8697 and IMG_8698) · 23/1/2022 · 13/3 · 26/3 · 31/3/2022 (empty but for the lamp). `?at=` opens it on its moment; a year picked
on the page shows that year's last state (2022: 30/3, not the emptied room). Between two dated pictures a thing is kept as last seen: that is an assumption.
Which bulbs burned and how the blinds hung that night: `NIGHTS`, same file — with how
strong each light is in that state, set on the tones of its photograph, and for the evening of 23/5/2021 the blue window of dusk (IMG_6960, 6961: 19:44).

**His clips taken in the room** (looked at for the room only): IMG_3814, 3817, 3819, 3820, 3821 (22–23/3/2020, iphone-2020: a concert on the black laptop, the pale
laptop, the speaker, its red light) · IMG_6844, 6845 (5/5/2021, iphone-2021: laptop and speaker) · IMG_6959 (23/5/2021 17:24, piano: the whole room by day) · IMG_6983 (25/5/2021), 8362, 8370,
8374, 8386, 8395 (11/2021), 8503, 8511 (29/11/2021), 8721 (24/12/2021), 9362 (18/2/2022) (piano: its keys played) · IMG_7654 (9/8/2021), 7806, 7807 (15/8/2021), 7921 (30/8/2021 0:15: the whole room by the small
shade's light), 8879 (23/1/2022) (iphone-2021, iphone-2022). What moves in them besides people and the camera: the picture on a screen, and the piano's keys. The blinds do not
visibly move in any: their slight stir is a GUESS.

**The floor**, from IMG_9884 and 9885 seen from straight above: laminate boards 0.183 m wide (joints at z 7.603, 7.785, 7.97, 8.334), laid east–west, 18.7 of them over the 3.43 m from the closet
to the window; one end joint at x 1.97; their length (1.22 m) is GUESSED.

The living and dining rooms are as lived in through 2021 and early 2022, without
the boxes of the last weeks. Pieces other places will want (the floor lamp, the ceiling fan, the dome light, the bar
stool, vertical blinds) are in `engine/furn.js`, in a block of their own at its end.

## Outside the glass

The pool court to the north (the pool 9.7 × 4.2 m, the north wing across it in peach stucco with teal fascia and red
doors): plain boxes, GUESSED beyond what IMG_0365 and IMG_3822 show. The yard to the south is GUESSED; the building across it
is as his window shows it (IMG_8697, 8698: pale plaster, two windows with blinds, a vent), its height GUESSED. The
fence behind the slider is GUESSED.

## Light

The South Bay world's sun (places/south-bay takes the hotel's): 9:47 at 119°, 36° up; 18:20 at 263°, 8° up. Lamps where
the pictures show fittings: the dome inside the front door (IMG_0363), the fan's bowl, the dome over the stair's head
(IMG_0361), his floor lamp; each bulb lit as the photograph of that date has it (`NIGHTS`). The kitchen's and the bathroom's lamps are GUESSED.

**His room's own light (25/12/2026).** One law for every evening, found together on eleven night pictures of four nights (`tools/room-light.mjs`: the built view against the mean
colour of 8 by 6 cells of the picture, a gain of its own for each, for the telephone opened its eye anew every time): the bowl 2.1 candela, 2.4 times as much of it down through
its glass and off the lit ceiling as up; the small bulb 2.0, six tenths of it through its cup; what the lit walls give back, a fifth of the lamps' candela as an even light. A night's own
`all` says only how far the eye stood open. Each bulb throws its own shadows, as soft as its glass is wide (IMG_6682, 8697). By day the light comes in at the window: as wide
as it is, and the walls' even light is half to all of it (set on IMG_7038, 7353–7355, 3964).
**His walls stop the light of the flat's other lamps** (`engine/cell.js`). Until this day the lamps of the dining table, the kitchen, the landing and the bathroom shone through his
floor and walls and made every evening here too bright and flat along the foot of the walls; what comes in now comes through the open door.
The floor, the walls and the cloths have a relief of their own (`engine/relief.js`): boards brushed, some with nested arches (IMG_9528, 9884), a rolled wall (IMG_6960, 6961), a sheet pulled about
(IMG_6681, 7353).

## Measured in the built place (checks.mjs)

Ground floor 5.75 × 9.80 m wall to wall, his room 2.97 × 3.43 m; the door's middle at world x 3056.06, its face at
z 8835.71; both floors reached from the door by the walker's own rules; a frame at most 198 draw calls and 77 k
triangles; the same picture after a dispose and a second build.

## Looked at again by measure, 24/12/2026

Every built view from the nineteen stand points was held against its photograph cell by cell (a grid of 6 by 8; brightness after one gain for the whole picture, and colour), the worst first.
Two things were mended from what the pictures show:

- **The piano's chair on 12/7/2021**: on the 24th it was moved a hand towards the middle of the room, on IMG_7355's camera as solved before. That was wrong, and is taken back: the
  camera was at fault. Solved together with the chair (its feet, seat and top rail: 7 px of 1200) the picture puts it at 2.295, 7.985, about where the other pictures have it.
- **The sheet on the floor before the low table (13/3/2022)** was drawn 1.05 by 1.30 m and ran out under the camera; in IMG_9528 it is about as wide as the table and ends before his
  feet, with floor below it: 0.78 by 1.02 m. That picture's stand point is set by eye, so the sheet's size is good to a hand, not better.

Second round, 25/12/2026 (twenty-nine views; the mean difference of a cell after gain went from 26 to 15 of 255):

- **IMG_9528** has a camera of its own now (solved on the low table, its feet and the bed's corner); the sheet on the floor lies by its four corners, and the big carton stands by the
  ray in the closet's mouth, so the west door is taken to have stood open that night (a guess; on 26/3 it is shut: IMG_9770).
- **The closet on 12/7/2021** (IMG_7353, 7354): a blue down jacket, a navy shirt with short sleeves, two dark jackets, a bright blue one with dark cuffs, a dark red one, on blue hangers with
  empty ones between; the shelf's clothes and a yellow bag; the closet darkest at its top.
- **IMG_8503** (a clip's frame, 16:9): camera fitted on the piano's keys, the door and the switch; the tablet stands on the music rest.
- **The piano's black keys** lay in the order of a mirror (three, two … one from the player's left). They now begin with one, then two, three (IMG_6958).
- The desk's chair and the piano's chair of 13/3/2022, the things on the low table that night, the chairs' colours, jackets, slats and lacquer were set on their pictures.

Not mended: the food on the table (IMG_6958, 7353, 7354) is of the kind and in its place, its packs plain; the pictures on the screens are drawn, not his.
