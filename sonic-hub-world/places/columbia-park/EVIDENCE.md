# columbia-park — what each part rests on

Columbia Park, 4045 190th Street, Torrance, California. He was here twice: on 13/2/2022, under the pines by the gazebo at 15:42 and in the community garden from 17:10 to 17:19, and on 27/3/2022, a barbecue at a table by the car
park from 12:26 to 13:41. His pictures are looked at from a scratch folder and never copied into this repo. People in them are not built or described.

**Which park: sure.** The two albums carry its name. The two rows of steel towers, the wooden frame between them, the two thin masts beyond and the round-backed plastic house stand in his pictures where the map and the aerial picture have them.

## What was measured, and by whom

| what | from |
|---|---|
| the ground: `relief.js`, 2.5 m to a step where he was, 10 m round it; heights are over 24.00 m | the height model of the U.S. Geological Survey, 3DEP, public domain. `data/relief.py` writes it |
| how green the lawn was in 2022, spot by spot (`LAWN` in `relief.js`) | the red and the infrared of the public-domain aerial picture of the U.S. Department of Agriculture (NAIP) of 2022 |
| the walks, the sand, the rocks, the car parks and their stalls, the stage, the bocce lanes, every tree with its crown, the tables, the plots of the garden | the same aerial picture; walks, sand and roads also OpenStreetMap (© OpenStreetMap contributors, ODbL) |
| the towers, the wooden frames, the masts and which wires run between them | OpenStreetMap; how high they are, from IMG_9309, 9311 and 9316 |
| the houses across the streets (`around.js`) | OpenStreetMap |
| a plot of the garden is 20 feet square | the City of Torrance's own page on the garden |
| the sky's colours at each height (`sky.js`) | read off IMG_9304; 9309 and 9316; 9825; 9838 |

## Where he stood, solved

The sun is the compass (its bearing computed for the minute), the towers give the rest, the lens is what each file states (26 mm and 14 mm).

| picture | taken | east, north of 33.859955 N, 118.345635 W | how |
|---|---|---|---|
| IMG_9304 | 13/2/2022 15:42 | 37.8, 0.6 | the corner of the gazebo's eave at the picture's right edge, the walk's edge, the rocks: a metre either way |
| IMG_9309, 9316 | 17:10, 17:11 | 32.8, 195.3 | the towers and the sun give the direction; the beds' corners, seen from here and from the next two, the place: on the lane, at the plot's north-east corner |
| IMG_9311 | 17:10 | 33.2, 195.7 | the same, and the far end of the picket fence |
| IMG_9312 | 17:10 | 32.2, 194.4 | in the gap by that corner; seven corners of three beds |
| IMG_9326, 9328 | 17:13, 17:14 | 32.0, 191.8 and 30.4, 192.4 | between the beds: the beds' own edges |
| IMG_9824 | 27/3/2022 12:26 | -17.2, -89.3 | the next table, the lamp, the dark tree |
| IMG_9825 | 12:26 | -19.6, -88.7 | his own table, the tree at the left, the grill, the scooter |
| IMG_9838 | 13:33 | -12.2, -88.2 | the towers, the drums, the scooter, two trees |

**How sure:** the directions half a degree; the places by the table 0.3 m to one another (the scooter, the grill and three trees come out at one spot from two or three pictures), in the garden half a metre. Against the aerial picture all of
it can be a metre or two off. `checks.mjs` holds the sun and what stands in the pictures to where they have it (`sun` and `marks` in `standpoints.js`).

- **The beds** (`BEDS` in `plan.js`) were solved together with IMG_9309, 9311 and 9312: a low one by the gate, a high one of two boards in the middle, a third to the west.
- **The trees he sat under** are grown limb by limb (`boughs.js`): where the trunk stands, how high it forks and how wide the crown goes are his pictures' for the four round the tables, the aerial picture's for the rest.

## The four moments

15:42 and 17:11, 12:26 and 13:33 are the clock of his own pictures. The sun is computed for the place and the minute, bent by the air. Between 12:26 and 13:33 of 27/3 the skewers go from the grill to the trays on the table.

## GUESSED

- What the other plots of the garden grow, and their fences, poles and sheds: each plot is where it is, what is in it is the machine's.
- Every tree's kind but those near him; the trees far off are a few shapes for all.
- The hind sides of the play towers, the gazebo, the stage and the seats.
- The faces and the roofs of the houses round the park, the cars that stand there.
- What lay in the trays and dishes that his pictures show only in part.
- The colours of the ground: his telephone made it darker or lighter from one picture to the next. The garden stands between IMG_9316, set for the sun, where it is next to black, and IMG_9326, turned down on the beds.

## LEFT OUT

People and what they wear and carry, the words on packets and on the City's boards, the birds.
