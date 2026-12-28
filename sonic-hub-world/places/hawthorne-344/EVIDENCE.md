# hawthorne-344 — what each part rests on

Hawthorne Boulevard at Carson Street, Torrance, California, where he waited for bus 344 on the afternoon of 30/8/2015 (18:31 to 18:35), and the next crossing to the north, Del Amo Circle, where he watched the sun go down behind the
hotel (19:12 to 19:16). His pictures are looked at from a scratch folder and never copied into this repo. The people in them are not built or described.

**Which place: sure.** The street's name and number on the plate over the crossing, the line's number on the post, the names on the bank's tower and on the hotel.

**When: sure.** The camera was left on Vietnam's clock; fourteen hours back the sun stands where the pictures have it.

## What was measured, and by whom

| what | from |
|---|---|
| the ground along the boulevard, the hills of Palos Verdes (`relief.js`) | the height model of the U.S. Geological Survey, 3DEP, public domain, read 28/12/2026. `data/make.py` writes it |
| the kerbs (straight, thirty-four metres apart), the raised middle, the lanes, the round roofs, the streets across | the public-domain aerial picture of the U.S. Department of Agriculture (NAIP) of 2022. Roofs lean east in it, 0.30 m for each metre they are high |
| the outlines and heights of the bank's tower, the low curved house, the hotel, the flats, the bank by the stop and the town round them (`town.js`) | OpenStreetMap (© OpenStreetMap contributors, ODbL) |
| the sky's colours at each height (`SKY`), the clouds from the west round to the north (`CLOUDS`, `STROKES` in `sky.js`) | IMG_0922, 0927, 0931 (18:32) and IMG_0936, 0937 (19:13) |

## Where he stood, solved

East and north of 33.832825 N, 118.352617 W. The camera 1.6 m over the walk.

| picture | taken (there) | east, north | how |
|---|---|---|---|
| IMG_0922 | 18:31 | 12.7, -110.0 | **solved**: three corners of the tower's roof for the way he looked, the kerb's edge at two distances for how far from it he stood |
| IMG_0927 | 18:32 | 11.3, -110.0 | **solved**: the kerb's edge at four distances (they fall within 2 cm of one line), the horizon, the dark tower a kilometre south |
| IMG_0931 | 18:35 | 12.3, -110.0 | **solved**: the tower's corners; the lane's dashes, which are the ones of IMG_0922 |
| IMG_0936, 0937 | 19:12, 19:13 | -10.3, 92.9 | **solved** together: the hotel's four corners, the edge of the broad gutter across the mouth of the mall's street, the crossing's line. The bearing is good to a quarter of a degree, the place along it to two or three metres |

What stands in the pictures stands within two hundredths of the picture from where they have it; `checks.mjs` holds the place to that (`marks` in `standpoints.js`).

- **The mast at the corner** (IMG_0927): 14.2 east, 128.2 south; its arm leaves it 4.75 m up, rises to 6.85 and is 14.7 m long; the three heads hang 5.7, 10.0 and 14.3 m out; the lamp stands 11 m over the street.
- **The post of 344, the pierced bin, the hydrant**: by their feet in IMG_0927. **The plates by the walk** and the strip of bare earth, 1.4 m wide, 0.46 m from the kerb: by their feet in IMG_0922.
- **The pines** before the round houses: by their bearing from two of his pictures and how broad their crowns look.
- **The lanes' dashes** are seven feet long and seventeen apart.

## Set back to 2015

The aerial picture is of 2022. What his pictures have otherwise is as they have it: two plain lines at the crossings, not ladders; the northern crossing at Carson aslant, a scrap of the raised middle beyond it; asphalt to the gutter
where a concrete pad for the bus lies now; the strip of bare earth; cones and wire along the mall's side; no crossing painted over the mall's new street; the south-east corner of Carson torn up, a digger on it.

## The two minutes

18:32 and 19:13 are the clock of his own pictures. The sun is computed for the place and the minute, bent by the air.

## GUESSED

- The traffic: how many cars, which, and when the bus comes. That it drew in with its door at the post.
- The sides of the houses no picture shows: the tower's west and north, the bank's north and east, the backs of the houses south of Carson, the mall.
- The lower floor of the round houses, under their decks.
- The masts no picture shows whole; how far off the lamps of Del Amo Circle stand (their height taken as the others').
- Which tree is what, but for the pines, the thin tall one before the tower, the date palms at the hotel.
- What the board on the corner plot said: it has a picture of a tower and lines, no words.
- Each house on the hills; where they stand thick is IMG_0930's.
- Which windows of the flats were lit.

## LEFT OUT

People; the marks of the banks, the hotel and the bus line (their names stand in plain letters); the numbers on the bin; what was on the cash machines' screens.
