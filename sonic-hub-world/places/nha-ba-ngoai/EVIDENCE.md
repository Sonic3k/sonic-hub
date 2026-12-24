# The grandmother's house on Cầu Gỗ — what it rests on

Built in December 2026 from family pictures of 1993–2019 in the hub, and gone over a second time picture by picture later that month. **This page and this repository are public**: the number of the
house, names of the family and the pictures' own numbers stay out of both.

Metres: x east, z away from the street, y up; the origin in the middle of the long room's front wall, inside, on the floor. The plan is drawn at the head of `plan.js`.

The house lies behind the shops of the street: a passage beside a shop, a small yard under the open sky, a long room behind four leaves of dark wood, the stair, a kitchen; above, two rooms and a terrace.

## How big it is

Two pictures taken down the length of the long room, one toward the back (19/10/2004) and one toward the doors (23/1/2012), were solved for the lens and the place of the camera against the corners of the room:
3.36 m wide, 8.2 m deep, 3.12 m to the beams, the doors 2.53 m wide and 2.1 m high under a row of lights, the opening at the back 0.92 m. Laid over the model from those two cameras, edges fall within a
few centimetres. Everything behind the long room was sized by things of known size in the pictures: tiles, doors, chairs.

## What the pictures show

| Phase | From pictures of | What stands there |
|---|---|---|
| 1993–1997 | 10/2/1993, New Year 1995, 23/4/1995, 3/3/1996 | the big sofa of blue-black cloth round the corner by the doors, a double seam on every back; a black lacquered table; kumquat with tinsel, narcissus on a carved stand; the tall leaning mirror; a white table on bent steel legs with folding chairs; a dark cabinet in the far corner; a floor of grey stone slabs |
| 1998–2003 | summer and 10/10/1998, 16/2/1999, 2002 | the wall papered with a photograph of a tulip garden under trees; a table inlaid with a lattice of mother-of-pearl; the long carved cabinet on the back wall with baskets and fruit on it; a motorbike before the garden. The first computer of the house: his own journal only (1999–2000) |
| 2004–2007 | 19/10/2004 | the front half an office: a white table, a black steel case with a screen, a telephone and gilt animals; the back wall bare but for a bank's calendar, its corner peeling |
| 2008–2009 | 24/2 and 15/4/2008, New Year 2009 | the carved seats with round *thọ* medallions, red mats, a glass table over lace, a light counter with helmets and bottles, four small stitched pictures in red mounts, a blue motorbike before the garden, damp under it |
| January–October 2010 | 1/1 and spring 2010 | walls of pale yellow-green, the garden gone, the wall under the stair cut down in three steps, a silver television below it, the seats along the other wall |
| November 2010–2014 | 23/1/2012, 9/2 and 16/2/2013, 8 and 9/2013, 2/2/2014 | white floor tiles; the bench across the room with its back to the doors (both New Years of 2012 and 2014); a limb of wild peach over the doors; lilies and roses about the television; blue stools; the kitchen with its long table, tiled walls and rose wall outside |
| 2015–2018 | 15/2/2018 (above), 5/2/2019 (the yard) | the front room above: three-door wardrobe, chair of bent birch, glass cabinet, a television waiting for a disc, frames; the yard with its rockery, tall palm and hanging pots |

Also: the back room above in two or three undated pictures of about the first years after 2000 (white shelves, an arched glass door with two calendars, the black wardrobe seen through it, a cuckoo clock, the
patterned floor), and the terrace in one of about the same time (red tiles, black parapet, a pillar with a pot, many plants, a steel tank, a long cream building with brown shutters).

A boundary between phases is the first picture that shows the change, or the year's end where none does. The page starts in 2008. A room may hold things from several days of its phase: the peach limb of
New Year 2012 beside the roses of New Year 2013.

## What is guessed

- The passage, its gate, meters and shoe rack; the yard before 2012; how deep the yard is.
- The stair above its landing. Before 2010 it is not seen at all and is drawn as it was later.
- The kitchen before 2013, but for a glimpse through the opening.
- The long room after 2014: seats and round table as in August 2013, the flat television after the one above.
- Above: beds, desk and the early television; the oval mirror and two small pictures are from an old picture of the house that does not say which room it is.
- Where the terrace lies in the house, how one gets to it, what is behind the camera; that it looked the same in every phase.
- The desk by the doors in 2004; the computer of 1999, its make and place; in 1999 the dining table stands a little further back than in the pictures, so that one can walk past the computer.
- Food follows the pictures of meals in kind, not in number.
- The hours: no picture says how the light of an ordinary morning or late afternoon lay in the house. The sky is that of Vạn Bảo with less blue in it (`look_house.py`), as over the middle of the town; the tubes burn by day too,
  as in nearly every picture.

## What is not shown

No faces: photographs in frames are drawn as blurred groups. No letters of a brand, no number plate, no name on a calendar. No altar pictures. The garden on the wall is a garden built in three dimensions and
rendered (`garden_wall.py`), not the picture itself; calendars, frames, stitched pictures, iron, tiles and cloth are drawn by `pics.py` and `pics_more.py`.

## Shapes and light

In `data/make/`: `house_make.py` (the rooms and what stands where in each phase), `house_things.py` (each thing by itself), `house_terrace.py` (the terrace and the roofs round it), `pics.py`, `pics_more.py`,
`garden_wall.py` (what they wear), `look_house.py` (quick pictures), `bake_house.py` (`python3 bake_house.py out phases hours`: shapes, light on a page and on corners, how far the eye opens in each room and what it
takes for white), `solids_house.py` (what stops the walker). They need the kit of `places/van-bao-507/data/make` and its light tracer. The page reads them by `engine/rooms.js`.
`node places/nha-ba-ngoai/checks.mjs` walks from the street to the terrace in every phase.
