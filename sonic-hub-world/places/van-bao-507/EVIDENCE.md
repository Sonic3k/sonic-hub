# Flat 507 and the estate round it — what they rest on

Written anew in December 2026, when the flat was measured again out of the two films and the estate was built in place of
the first sketch of the neighbourhood. Numbers are **real metres** in the flat's own axes: x east, z south, y up, the
origin at the living room's inner north-west corner, on the floor. The estate (`places/ha-noi`) is built in the same
axes; a storey is 3.2 m, so the ground lies 13.4 m below the flat's floor.

## Sources

| What | Where in the archive | Camera, lens |
|---|---|---|
| Walk through the flat, 9 June 2013, 18:05, 5 min | Hydrocity → [2013.06] Van Bao Home → `MVI_3109.MOV` | Canon PowerShot A3200 IS; f = 1075 px for its 1280 |
| The gallery and the stair, same evening from 18:10, 3.6 min | same album → `MVI_3110.MOV` | same |
| TV reportage about onthi.com, 23 April 2008: its first two minutes in the big room, the living room at 400–740 s | 2007 - 2017 → onthi.com → `onthi_vcd.mp4` | a VCD copy, 352 × 288 |
| Rehearsal at home, 22 Sept 2012 (5 photos) | v-westlife → Farewell Offline Event → Road to O2 | Canon IXY 200F, 28 mm equiv. |
| Big room, 25 May 2013; the flat, 7 Oct 2013, 2 and 6 Sept 2014 | Family, by year | Canon PowerShot A710 IS, 35 mm equiv. |
| **Vạn Bảo itself**, from the gate of number 34 looking south, 3 Feb 2011 (Tết) | Family, 2011 → `IMG_5673` | A710 IS |
| Fish tank with the quince branch, the statue on its glass table, Tết 2009 (27 Jan) | Family → 2009 → Nha | A710 IS |
| Piano, 20 Sept 2009 | Family, 2009 | A710 IS |
| The roofs south from the loggia and the skyline east, 29 June 2010 (`IMG_3716`, `3717`, `3721`) | Family, 2010 | A710 IS |
| **The row across Vạn Bảo**, out of the parents' cage in the rain, 13 July 2010 (`IMG_3831`–`3834`) | Family → 2010 → Home | A710 IS |
| The Fujitsu FMV by itself, Jan 2011 (`IMG_5657`–`5662`) | Tech box | A710 IS |
| Vạn Bảo from the gate of number 34 once more, 23 Jan 2012 (Tết; `IMG_7994`–`7996`) | Family, 2012 | A710 IS |

Beside them, to look at and to measure with only (nothing of theirs is in this repository): Google Street View of Vạn Bảo,
whose first drive here is of **April 2017** (four panoramas along 30 m of the street; a visitor's one of December 2023 shows
the north wing repainted yellow), the aerial pictures kept in the World Imagery archive from 2014 on, and the outline of the
block in OpenStreetMap (way 1292544282, "Khu tập thể 32 Vạn Bảo").

**Not this flat**, though filed among the family photos: the dark lacquered sofa on a cement floor (2008–2009), the
television on a carved cabinet with a tiled floor (Feb 2009), the house with the staircase (2012–2013), the countryside house (Feb 2011).

## How it was measured

1. The films were cut into pieces in which the camera moves enough, and the place of the camera in every frame was worked
   out together with a cloud of points (the lens held to what the camera is).
2. Each piece was set into the flat by things known to be straight, square or of a known size: the walls' own lines, the
   floor's half-metre tiles, the 1.2 m tube, doors, the counter. The pieces that look out were set by the block's own
   lines for what is near, and by the Lotte tower's place on the map for what is far; the two differ by 2.3°, and the far
   neighbours are swung by that much (`SWING` in `data/make/quarter.py`).
3. The shapes were drawn and then photographed from the very places the camera had stood in, and laid beside the frames,
   again and again, until lines fell on lines.
4. Walls, roofs, the yard and the fronts across the street wear **pictures taken out of the same frames, laid straight**
   (several frames together, the evening's light taken off). No picture in which anybody can be recognised is used.
   The fronts of 41 to 49 are laid straight out of two photographs of July 2010 (the falling rain painted out, the colours
   brought to the film's evening): twelve megapixels from the very spot, where the film has a few hundred points a front.
5. The street side was tied down by the four street panoramas: where each was taken was worked out together with the block's
   own corners, the lamp, the posts of lane 32 and the window bars of number 43, which the film shows too (`data/geo/`).
   That gave the height of a storey (3.16–3.26 between the awnings),
   the wall, the gate, number 34, the houses to both sides. It also showed the film's view of the row across the street to
   have been set 12 % too small and 4° askew; the row was laid anew (`ME` in `quarter.py`).
6. The light was followed from surface to surface (sun, sky, lamps) and written down (`engine/glow.js`). The sun is that of
   9 June: at 18:08 at 292.5°, 5.6° up; at 7:45 at 75.5°, 32° up.
7. **The finished pages were laid beside the film**, from the very places its camera had stood in (`data/make/pairs.py`; 25 frames),
   and what differed was put right. The tubes lit in the afternoon had a seventh of the light such tubes give: with it the walls
   are white, as in the film, instead of yellow, and the tube's glow lies on the wall as at 1:50. The page balances its white the
   way the camera did (seven tenths of the way back to white from the light on a room's walls). The laminate is honey, the varnish
   redder, the curtains pale gold (`IMG_3068` of 2009 has them in daylight), the cages' bars weathered pale grey, dark against the light.
   **Cloth lets the light through** (`data/make/after.py`): the brocade is grey green where the wall stands behind it and orange where the
   evening does (83–86 s, 227–229 s); how much and of which colour was read off the frame against the white chest beside it. The blind outside
   the big window is a net of dark reeds with the street behind it (88 s). What grain was left on plain walls and ceilings is evened out (`data/rt/even.c`).

**North.** The flat's north is 28° east of the compass's. Four panes of evening sun lie on the living room's east wall at
2:04 of the first film: they put the sun at 264° of the flat's own circle. The outline on the map says 27.3°. (The first
drawing said 23°, from a patch of sun half hidden by the glass case.)

## The flat

| Room | Inside, east–west × north–south | From |
|---|---|---|
| Living room | 5.50 × 2.86, the lobby at its south-east corner 0.80 × 0.99 under a lowered ceiling | film 1:47–2:05, 3:16–3:36, 4:50–4:57; 22/9/2012 |
| Parents' room | 3.83 × 2.86, the niche of the wardrobe 0.80 × 1.77 | film 3:52–4:50 |
| Kitchen | 2.50 × 3.10 | film 2:05–2:20, 3:05–3:16 |
| Washing alcove, bathroom | 1.55 × 1.50 each | film 2:21–2:30 |
| Big room, with his corner in its west end | 7.04 × 3.10 | film 0:00–1:44; 2008, 2009, 2012, 25/5/2013 |
| Loggia | 3.30 × 1.08 | film 2:31–3:07 |
| West balcony; the cage before the parents' room | 0.98 × 2.70; 0.93 × 2.70 | film 4:57–5:01, 3:58–4:31; the stair film 78–88 s |
| Ceiling | 2.60 (lobby lower) | film; 22/9/2012 |

What the first drawing had wrong, now that it is measured: the southern rooms were **4.4 deep, they are 3.1**; the
compass; the block itself, which had been taken for another of the quarter's (N4 in lane 34). It is the south wing of
number **32**, and 507 is its last flat on the fifth floor.

What the owner has said and the pictures bear out: the kitchen's and the big room's south walls are one straight line; the
loggia does not touch the bathroom; the row of wardrobes cuts the big room's window in two; the parents' room has a door
to its balcony. Before the summer of 2004 living room and parents' room were one, and the strip where the front door and the
fish tank are was the end of the gallery, behind a green iron gate.

**Guessed in the flat:** what the film never shows (under the tables, inside the cupboards, behind the doors, the far
corner of the bathroom); the living room's door to the big room stands open here, in the film it is shut; the hours of the
morning and the night (no picture of them: worked out from where the sun and the lamps are). The sizes hold to a few
centimetres in the living room, the kitchen and the big room, to 10–15 in the wet rooms.

## The flat through the years

Walls, floors, doors, the big furniture and the view stay; four sets of what stands about in the rooms (`flat-<set>`):

| Set | Years shown in it | Drawn after | What is of that time |
|---|---|---|---|
| 2008 | 2005–2008 | the reportage of 23 April 2008; the Fujitsu's own pictures | silver tube television, silk lilies in a cobalt vase beside it, cups, red horses and bottles in the glass case, flowered pads on the seats, gladioli on the corner table; the Fujitsu on his desk; in the big room the study desk of honey-coloured wood by the window with its grey lamp and three chairs, a painted teapot and frames on the shelf |
| 2009 | 2009 | Tết (27 January) and 20 September 2009 | the Buddha on the corner table beside the telephone and a blue and white jar of larkspur, water plants in the tank; the piano, open, a small glass piano and roses on it, the electric keyboard on its folding stand; the laptop |
| 2012 | 2010–2012 | 22 September 2012 | flat television with a reddish carved horn beside it, a yellow basin on the tea table, the silver two-door refrigerator at the kitchen's north end with the counter beginning after it, his guitar on the bed, other covers |
| 2013 | 2013 | the films of 9 June, 25 May 2013 | everything else on this page: the Buddha by the television, the big grey refrigerator on the west side, the counter up to the kitchen's mouth, the dolls on the piano |

Over the first set lies `desk-2005` in the year 2005: an office tower with a tube screen in place of the Fujitsu, which came in
October of that year (the hub's own list of his machines).

**Guessed:** 2005 to 2007 have no picture from inside, they are shown as April 2008; the machine of 2005 is drawn after what
such machines looked like; the years in which the television (here 2010), the refrigerator (2013) and the Buddha (2013)
changed; where the silver refrigerator stood before 2012; a thing the pictures of a time do not reach stands as in 2013.

## The fifth floor's gallery and the stair (film 3110)

- 1–37 s: the gallery from 507's gate north. Width 1.96 from the wall of the flats to the outer edge; pillars at z −3.1,
  −6.5, −9.7, −13.0; flat 506's door at −4.3…−3.4, its two louvred openings beside. The bars of evening sun on the wall
  end 1.2 and 1.95 m up, as the light worked out for 18:11 has them.
- At its north end a parapet, and left of it the way into the north wing's gallery, which goes off east into the dark (48–58 s);
  its far end is not seen.
- The balustrade of ten slots (z −6.27…−3.78): its outer face is one picture put together out of twenty-three frames (94–103 s).
- The stair (22–28, 40–46, 60, 72–77, 95–109, 133–148 s) was measured by itself, 23 December 2026: it is described by ninety
  sizes, and those sizes and the cameras of 21 frames were solved together from some 500 corners and edges read off the frames,
  each frame's skew from the rolling shutter with them (`data/sfm/smodel.py`, `sclick.py`, `sfit.py`, `sfin5.py`). The ruler is the
  gallery's cement tiles, taken as 0.42 a repeat, as the flat and the block are built. The edges miss by 2 to 6 points of 1280;
  the sizes are good to about 5 cm, along the lower flight to about 10. Another 160 frames were then hung on the drawn shapes
  by what they have in common, and the way from the landing into the lower flight, carried from frame to frame, closes within
  6 cm.
  - Up from the landing to a floor 13 steps of 10.6 cm with treads of 0.353; on down to the next floor 12 of 15.2 with treads of
    0.356 (counted in frames 105.2, 135.6 and 139.2). The landing lies 1.38 below the floor, its south edge at z −3.10; the first
    riser up at −6.08, the first down at −5.84; the flights are 1.45 and 1.43 wide.
  - The west parapet (0.2 thick, stained ochre) runs up from −5.71 to −9.88, the pierced wall with nine slots and one bar stands
    outside it; two parapets back to back in the middle, the higher one ending in the wall across the head of the well; one under
    the gallery from −6.24. All under copings of cement laid by hand.
  - The stains, chips and patches on these walls are the film's own, laid straight plane by plane (`data/make/stpics.py`,
    `stpaint.py`). How light each paint is was set by laying the drawing, with its light worked out, beside thirteen frames
    (`strefit.py`). That also showed the evening's sky round the sun to be brighter and warmer than first drawn (`light.py: west`).
  - The fourth floor beside it (104–108, 115–134 s): 405's sliding door, the window with red shutters and a yellow grille, the
    urn, the stove, the broom, the brown board with the days on which each flat washes the stair (Thursdays, 9/5 to 20/6).
- **507's end of the gallery** was measured with it. At 27–34 s the camera turns once round itself by the iron rail: along its bars,
  over the post at its end, 507's gate, the corner and the long wall. Those frames, the bars counted and evenly set, and seven frames
  from the stair (77–83 s) were each solved for cameras and shapes (`data/make/endfit2.py`, `awnfit.py`). The last bay had been drawn
  32 cm too short, for want of knowing how far from his door the film begins; the two ways put the end wall 20 cm apart, it stands
  between them. What the frames show there and is drawn after them: the rail of nine long bars and nine short ones, its white
  post, the slab's peeling edge (laid straight from 78.6 and 81.8 s), the gate of thin uprights with its slotted band, the number at its
  *west* edge, the iron it slides on running on over the cage, the bagua, the coil of wire, two louvred windows by the corner, the little
  tin house for burning votive paper, two brooms.
- The roof ends straight above the landing's post, without eaves (25.2 s), and the sky is open over the landing's south side (77–79 s): a slab
  had been drawn there.
- The writing desk of light pine left on the landing is in the film at 75 and 95 s.
- **The halls of the third and the second floor** (150–176 s, 186–210 s) were each modelled from their own stretch of film, 62 and 105
  frames (`data/make/halls.py`, `sfm/hallmap.py`, `hallcam.py`): the points agree to 0.8 of a point of 1280, the two models were hung on the
  stair above and on the repeat of the floor's cement tiles (0.42) to within half a point, and the cameras fall on the shapes to about four.
  It showed that no two storeys are alike, where the page had one floor four times over:
  - the hall's north wall stands at z −15.4 on floors 4 to 2 (on the fifth at −13.4, where the kitchen of 505 was let out into it);
  - third floor: cement tiles in blue and sand, the shut sliding gate beside a dark shutter, the oven of bricks with its pots, a lattice of
    iron, the pale blue pillar; two bills glued to the stair's wall;
  - second floor: a sky-blue wall with a sash window of eighteen panes, cream shutters half open over a grille, the folding gate, washing on a
    line, a round table top against the parapet; behind it two bicycles (a red one, a green one), a ladder, boxes, slats and boards;
  - each parapet and coping has its own height: those below the fourth floor had been drawn 10 to 25 cm too low (`lips()` in `block32.py`).
- **The walls of the lower flights** wear what the film has of them, each storey its own (`stl4`, `ste4`, `stl3`, `ste3`). Where the two middle
  parapets meet, on the landing and in the hall, one rounded head of cement lies over both; the one in the fourth floor's hall has a white
  sticker on its brow (139–141 s).
- Faces that had lain in one another, some 22 m² along the stair, flickered as one walked: `twice.py` finds them, none is left that shows.
- The first floor is seen only from outside: its hall repeats the second's measures.

**Guessed:** the ground floor's back, the flats' insides.

## The yard and the west side of the wing (3110: 63–69 s, 84–94 s)

Done again on 24 December 2026, when 423 frames of the film (61–68 s, 91.6 s from straight above, 151–158 s) were solved as one
model and tied to the block by the stair's own cameras; the frames laid flat on the ground are the plan of the yard. What the first
drawing had wrong, and what stands there now, to some 20 cm (heights of what is seen from above only: 40 cm):

- **The storage shed right beside the last staircase**, 2.16 × 3.02 m, its flat roof 2.64 m over the ground with a rim round it. The first
  drawing had a low terrace with pots there. South of it, against the block, the lean-to with its brown grating.
- The estate's **water tank** is a slab one can lean on, 1.15 m high (not 0.37), 2.6 × 8.9 m, a corner cut off, three hatches.
- To the west not a wooden fence but an **old plastered wall**, 1.86 m high, broken down to 1.52 in the south, with iron stakes and wires over it;
  behind it the neighbour's court and his ochre room under a grey roof.
- At the foot of the shed a planted strip behind a kerb, a bar with towels, a white tub; at the north end a dead trunk with a creeper; the motorbikes
  each where it stood that afternoon; the blue tarpaulin at the bend, the mango. Under 507's balcony the cages of 407, 307 and 207 with their awnings, blinds and plants.
- The yard's end of the north wing, storey by storey: grey with damp, cream, ochre, the white cage at the first floor's hall, the red cloth on its line.

**Lane 32**, from the yard to the street, after Street View (April 2017, September 2018): the motorbikes along number 34's wall, the orange sheets over
them, the leaning tree, the tea stall at the block's corner.

**Guessed:** the shed's door (from above one sees only the roof and two walls), the lean-to's wall and door; that the sheets, the motorbikes and the stall of
lane 32 were there in 2013 already; the ground floor's walls, the wall behind the mango, the two bulbs that light the yard and the lane's bend at night.

## The neighbours

- **South** (loggia 173–184 s, stair 72–88 s): the villa with the red tile skirt and the roofed terrace, the white house
  beside it with its brown and white parasol, the long house with the green gable, the cream one, the pale blue one. Each was
  placed from both films.
- **The sheet over the last bay of the gallery and over 507's cage** (stair 77–80 s, gallery 33 s): pale underneath on two dark beams with
  cross pieces, rusty tin on top. It begins at the ceiling's edge, 2.80 up, and its outer edge, 1.5 further out, falls from 2.70 at the
  landing to 2.43 over the cage. The sun bears it out: the line where its shade ends on the gallery's long wall at 33.8 s is where the
  light worked out for that minute puts it.
- **West** (gallery 1–20 s, hall 63–66 s). Straight ahead the end wall of **nhà 222C**, the biggest block there, over whose roof the sun goes down: thirteen metres of
  concrete panels, a joint at every storey (3.40, then 2.96 m each), two rows of windows, the cages of its lane side seen from the edge. To the right, across its lane, the old
  block with the caged room on brackets, the turquoise screens and the blue-grey house before it; to the left the grey blind wall and the cream house. Until December 2026 these
  wore pieces cut from the frames, which ended in mid-wall; they are drawn now, each window and awning where those pieces have it (`data/make/westside.py`). The lane between them, its
  garden walls and trees: README, "The way to nhà 222C".
- **East**, across Vạn Bảo: numbers 37 and 39 wear pictures out of the first film (249–276 s); 41, 43, 45, 47 and 49 the
  photographs of 13 July 2010, taken from the same cage: the porch of 43 with its columns, the terrace, the balusters and the
  red hip roof of 45, the parapet and the hut on 47. The shapes were laid beside the
  photographs and beside the film and fall on both; what changed in those three years is washing and plants. Ground floors after the film (small, half behind
  leaves) and Street View. In 2017 number 47 was already being rebuilt: that one is after 2010 and 2013 alone.

## Vạn Bảo and the front of the block

Between z −60 and 72 **both sides of the street were drawn again** in December 2026 on squared sheets: the Street View pictures of April 2017 laid out along each side like an
architect's elevation, a metre to a metre (`data/make/vb2.py`, `fronts.py`), and every gate, shutter, balcony and pole set by them; the model's own sheet laid over the real one agrees to
0.2–0.5 m. On the west side, south of number 34: the lozenge-railed house at the corner of alley 34, then across its mouth the hotel's side, the villa with its garden, the tall house, eating houses, the low white house;
north of the block the guard post, the transformer, the gate and the stalls before the old wall. The hotel that used to close the mouth of alley 34 was made up and is gone.
What stands back behind the fronts was placed by its shift from one picture to the next: the flats behind the low white house 3.4 m, the house with green shutters behind the bakery 3.8 m. Behind the gate to the north stands the next
block of flats, by the outline the map has of it: ten metres off, yellow, its floors closed in with cages, as the picture shows them. Both rows end where alleys open on either side (z 72).
What the street looked like in 2013 where only the pictures of 2017 exist is a guess.

- **The block's front** (Street View, April 2017, from four spots): the cages, awnings, glazing and washing of each flat and
  storey; 507's own cage and blinds after the film of 2013. The front under one roof of leaves, the lamp wrapped in
  creepers, the light tree in flower at the lane's mouth: the film, 255–262 s. The brick wall, the gap that is the second way
  in, the telephone cabinet, the poles: Street View. The pavement: plain cement, patched and cracked, as his pictures of 3 February 2011 and 23 January 2012
  and the film of June 2013 have it; the eight-sided blocks of April 2017 were laid later. What lies behind the wall: *The yard before the block*, below.
- **Lane 32**: two concrete posts with cut tops, the blue sign, the white iron leaves, 20 m between number 34's wall and the
  block's south face. **Number 34**: its corner stands at 154.5° in the film and at 154.8° in Street View.
- **North** (z −13…−35): the clinic's shutter, the café, number 37 with its steel gate, the porridge shop at 35, the pole with the meters and
  the bundle of cables. **South** (z 14…46): the gate of lane 49, house 51 with its two loggias, the water tank on
  its roof and the creeper gone brown (all in the film at 259 s), the grocer's house of three bays, a hotel's board.
- The owner's own photograph of 3 February 2011 stands in the middle of that stretch: number 34's wall, its gate of dark red
  bars under a white concrete roof with the black lamp and the letter box on the post, the plate "Ngõ 49 phố Vạn Bảo", house 51, its green
  room under the roof, the tall house with the glass front, the pavement of plain concrete, the dark pole and the creepers off the wires were set by it (`data/make/phsee.py`
  lays it beside the shapes). Where it and Street View differ, it was followed: it is the nearer in time.
- The same spot on 23 January 2012 (`IMG_7994`–`7996`): the front of house 51 is laid straight out of the second of them.
- The boards of the shops say what kind of shop it is; names, telephone numbers and advertisements are left out.
- **What goes by** (five motorbikes, a bicycle with flowers) is nobody in particular; how many and when is made up.
- The seven-storey house at the end of lane 49 in Street View does not stand in the film (249–251 s look straight over its
  place), so it is not built.

**May be later than 2013:** the shops of the north stretch and the grocer's, the gates of 37 and 39, washing and awnings of the other
flats: Street View has no earlier drive, and in the film leaves cover them. **Guessed:** the rooms on the ground floor behind the yard and along the
lane, the windows and doors of the pale house that closes lane 49 (the film has its green roof only), what the street looked like in 2013 north of z −35 and south of z 46, the low houses
behind the white shop at its south end.

## The yard before the block

Between the ground floor's front and the old wall along Vạn Bảo lies **one wide floor of cement**, 19 m long and 6.5 to 7 m deep, a good 40 cm over the lane. (Until December 2026 a made-up garden of earth with sheds stood here.) It was measured on the
street's own pictures, solved together with the block, through both gates and over the wall: April 2017 (four of them, ± 0.15 m where two agree), and September 2018, June 2019, October 2021, April 2022 and January 2026 for what the first do not show.

- **The main gate** (from the lane): the ledge's edge at z 5.74 with its broken lip, two steps let into it 1.1 m wide, beside them the ramp for motorbikes with strips of iron across; to the right of it the wall's end.
- **The small gate** in the wall: 1.2 m wide, an iron leaf, the floor falling to it, an apron of cement out to the pavement. The wall bay by bay: brick posts, the pierced bays, the plaster fallen off where the pictures have it (`data/make/yardwalltex.py`), its foot not straight but bent
  as measured, 1.70 m high.
- **Along the ground floor**: the kitchen's opening, the red door and the window with green shutters of the southern dwelling, whose wall stands a metre behind the galleries' edge; a rust-red folding gate, a grey door, white folding gates, a green door north of it; over them roofs of cement sheet and green sheet, one
  yellow, striped awnings, a canvas on poles.
- **In June 2013**: the film (257 s) shows an orange sheet over the wall between the lamp and the small gate, seen through the leaves; the pictures from the air of September 2012 and November 2013 a pale strip of roof along the wall and the floor's middle open. So a shelter of pale sheet stands along the wall from z −4.7 to 1.3, the orange sheet over it, and the middle is bare.
- What stands in it (blue plastic chairs and low tables, motorbikes, washing on its lines, pots, a gas bottle) is of the kind the pictures show there in other years, not where it was on a day.

- **The stencils on the wall** (who drills and cuts concrete, in blue, washed out) are of the kind and in the bays April 2017 has them; the figures under them are nobody's: they cannot be read.

**Guessed:** what burns there after dark (a tube over the kitchen, a bulb over the red folding gate, one in the room behind the white one, one under the roof for the motorbikes); the kinds of doors on the ground floor and the eatery at the corner by the lane in 2013. No picture of that year shows them; they were taken from April 2017 on.

## Further off

- **Lotte**: 540 m off at 211.7° of the flat's circle; its glass nearly closed and the top still bare in June 2013. In the
  page it stands from 2011 on, lower in 2011 and 2012.
- **The skyline east** (first film 247–250 s; `IMG_3716`, `3717`): the tall house still without its windows, the pale one with
  the green canopy, the ochre tower, the tower with the red canopy, the masts: each by its direction and height in both.
- **South over the roofs** (`IMG_3721`): the low houses, the turning vents and the aerial on number 34, the grey house with the
  glass front and the bare frame on its roof, the towers of Giảng Võ behind.
- **The skyline west** (stair film 4.6–7 s, from the gallery's end): the white building with boxes on its roof at 268–273°, the grey office
  tower at 273–282°, the pale hotel with the green glass strip at 283–291°, the tower with rows of blue windows at 293–301°: each wears
  its own picture out of the film, at the bearing and height it has there; so do the huts and the steel tank on the roof of the block of panels.
- Further out, plain houses to the outline of the map, other towers by their directions.

**Guessed:** how much higher the last of these towers goes (the beam over the stair cuts it off in every frame); the lower right of the
white and blue block, which our own stair hides in the film (painted from the floors above it).

## How the files are made

`data/make/` holds the scripts, `data/rt/` the light's own program (C, over Embree and Open Image Denoise), `data/sfm/` the
measuring in the films, `data/geo/` with the map and the street panoramas. They read the films and photographs from a working folder that is not in the repository; they are kept so that a
later change starts from the same numbers. In short: shapes (`flatall.py` with the year of a set, `block32.py`, `quarter.py`) →
`bake_flat.py <set>`, `bake_desk.py` and `bake_out.py` → `.glow` and `.webp` files → `ship.py`, `ship_hn.py` (through `refit.py`: what was set after the light was made) into `world/`,
`solids_js.py` for what stops the walker. The yard before the block and the pavement at its wall were looked at a second time by themselves, five times as long
(`yardlight.py`, between `bake_out.py` and `ship_one.py`): one walks there, and under its roofs the first light had grain.
