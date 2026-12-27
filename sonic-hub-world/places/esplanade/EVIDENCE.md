# esplanade — what each part rests on

The beach at Redondo Beach, California, seen from the bank along the Esplanade, where he watched the sun go down on 28/9/2019 (18:35 to 18:41) and on 29/10/2022 (17:26 to 17:58). His pictures are looked at from a scratch
folder and never copied into this repo. People in them are not built or described.

**Which beach: sure.** The pictures of 2022 carry the telephone's own position. Those of 2019 carry none: the storm drain with a fence on it (IMG_2692, 2693) stands on the sand at the foot of Avenue F in the public aerial
picture, and there is no other like it along this shore.

## What was measured, and by whom

| what | from |
|---|---|
| the ground, the bank, the headland to the south, the Santa Monica Mountains (`relief.js`) | the height model of the U.S. Geological Survey, 3DEP, public domain, read 27/12/2026; a metre to a step on the bank where he was. `data/relief.py` writes it, takes out the scraps of other tiles the model has far out at sea, and lays the sand by the water as his pictures have it |
| the walk, the low wall, the road, the ramps, the long flight, the zigzag, the Strand, the storm drain | the public-domain aerial picture of the U.S. Department of Agriculture (NAIP) and OpenStreetMap (© OpenStreetMap contributors, ODbL) |
| the houses: outline and height (`houses.js`) | OpenStreetMap |
| the sky's colours at each height (`SKY` in `sky.js`) | read off IMG_2690 and 2693, IMG_1174 and 1176, IMG_1177 and 1184 |
| the wisps of cloud of 29/10/2022 (`WISPS`) | IMG_1184: each a line of points, degrees from the sun and over the sea |
| the cloud of 28/9/2019 (`DECK`) | IMG_2690 and 2693: how light and how dark it is at four heights. Its shapes are the machine's |

## Where he stood, solved

The sun is the compass (its bearing computed for the minute), the sea's edge the level, the lens what each file states (29 mm; 13 and 26 mm).

| picture | taken (there) | east, north of 33.8262 N, 118.3902 W | how |
|---|---|---|---|
| IMG_2688, 2690, 2692 | 28/9/2019 18:35 to 18:36 | 23.5, -531.5 | **solved** together with IMG_2693: the drain's end and two bins on the sand seen from both places. On the walk, by Avenue G |
| IMG_2693 and after | 18:40 | 22.5, -471.3 | **solved**: sixty metres further north, by the head of the zigzag stairs |
| IMG_1174, 1176 | 29/10/2022 17:26 | -1.3, -76.2 and -1.3, -76.7 | **solved** together: the noses of the steps, the feet of the two rails, the flight's foot. At the head of the long flight, Avenue C |
| IMG_1177, 1178, 1184 | 17:55 to 17:58 | -3.2, 112.5 | the telephone's position, brought on to the low wall he sits on in IMG_1178 |

**How sure:** the stairs' head half a metre; the two places of 2019 two to three metres along the walk, one or two across it. What stands in the pictures (rails, fence post, hut, shower, net, bins, drain) stands within two
hundredths of the picture from where they have it; `checks.mjs` holds the place to that (`marks` in `standpoints.js`).

- **The steps** are counted: the noses in IMG_1176 fit one regular flight, 56 steps, 24.5 cm down and 36 cm in, the first one deeper.
- **The fence** stands 2.3 to 2.65 m over the measured ground: from the seat the tops of eleven posts, from the stairs three whole posts. Its foot is hidden by brush in every picture.
- **The water's edge** lies where the pictures of each day have it: the sea 1.05 m up on 28/9/2019, 0.4 m on 29/10/2022, the sand going down a metre in 22.

## The four minutes

18:36 and 18:40, 17:26 and 17:56 are the clock of his own pictures. The sun is computed for the place and the minute, bent by the air, and stands where his six pictures of it have it.

## GUESSED

- Which of the walk's two edges he stood at on 28/9/2019.
- Every single plant. Where the bank is green, brown and bare is the pictures' near the seat (grey and brown, with dead stems) and the stairs (thick and olive green), and the rule's elsewhere.
- The third net, the hut by Avenue F and the bins no picture shows. Where each piece of weed lies. How the wheel ruts run on out of the pictures.
- The rails of the zigzag, the shape of the street lamps, the cars along the kerb.
- The faces of the houses over the road, and which windows are lit. No picture looks that way.
- That the fence is one fence from the stairs to the ramp by Avenue A.
- The waves: how wide the surf was and how low the sea lay are the pictures'; each wave is the machine's.
- The colours of the ground: his telephone made it darker or lighter from one picture to the next. The bank at 17:56 stands between IMG_1177, set for the sky, where it is next to black, and IMG_1178 of the same minute, turned down on it.

## LEFT OUT

People, their bicycles, a red tent, the gulls, the second red car behind the hut, the houses on the headland to the south.
