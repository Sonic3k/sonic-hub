# golden-cove — what each part rests on

The lawn on the cliff over Golden Cove, Rancho Palos Verdes, where he watched the sun go down on 28/12/2019, from 16:29 to 16:52. His pictures are looked at from a scratch folder and never copied into this repo. People
in them are not built or described; the park's board is blank; no plate, no make of car.

**Which lawn: sure.** The board he photographed (IMG_3476) is the reserve's own, with a mark for where one stands: the half-round car park on Calle Entradero. The sun, Catalina and the headland agree.

## What was measured, and by whom

| what | from |
|---|---|
| the ground, the cliffs, Catalina, the Santa Monica Mountains (`relief.js`) | the height model of the U.S. Geological Survey, 3DEP, public domain, read 26/12/2026; a metre to a step on the lawn and round the car park, two on the headland and the cliffs to the north, eight along the coast. `data/relief.py` writes it, and takes out what the model has not measured, far out at sea |
| the road, the car park and its kerb, the walk, the hedge, the trails, the belts of shrubs | read off the public-domain aerial picture of the U.S. Department of Agriculture (NAIP), a quarter of a metre to a point, beside OpenStreetMap (© OpenStreetMap contributors, ODbL) |
| the houses: outline and height (`houses.js`) | OpenStreetMap |
| the sky's colours at each height (`SKY` in `place.js`) | read off IMG_3475, 3478, 3480, 3483, 3489 and 3490; the two directions a telephone darkens and brightens by itself brought to one measure |

## Where he stood, solved

Each picture gives the sun (or Catalina's two ends) as the compass, the sea's edge as the level, and the line where the lawn ends against the sea. On the measured ground only one place gives that line. The lens is what
each file states (26 mm).

| picture | taken (there) | where (m east, north of 33.7548, -118.4146) | how it came out |
|---|---|---|---|
| IMG_3475 | 16:29 | -53, 130 | **solved** from the cliff's outline to the north: at the north end of the rail |
| IMG_3476, 3477 | 16:32 | -30, 64 | by eye, at the board |
| IMG_3478 | 16:35 | -9, 25 | **solved** |
| IMG_3479 | 16:36 | -4, 26 | **solved**: behind the walk, a tall weed five metres to the right |
| IMG_3480, 3481 | 16:36 | 4, 8 | **solved** twice, to the same half metre: Catalina, the headland and the lawn |
| IMG_3482, 3483 | 16:37, 16:40 | -10, 24 and -11, 25 | **solved** |
| IMG_3484 | 16:41 | -4, 16 | **solved** |
| IMG_3485 to 3488 | 16:42 to 16:44 | -63, 100 | **solved** from the heads of the shrubs: at the rail, west of the stalls |
| IMG_3489 | 16:49 | -25, 40 | **solved**, at the end of the big belt of shrubs |
| IMG_3490 | 16:50 | 5, 8 | **solved**: back where he had looked at Catalina |
| IMG_3491, 3492 | 16:52 | -46, 70 | from the stalls' lines and the car's width: behind his car |

**How sure:** about a metre. The lines where the lawn ends are met within a quarter of a degree in half of the readings (`EDGES` in `standpoints.js`; `checks.mjs` holds the place to them), and every one of the places lies on
the trail, the walk or the rim the aerial picture shows, which the solve did not know of.

## The three minutes

16:29, 16:37 and 16:50 are the clock of his own pictures. The sun is computed for the place and the minute, bent by the air, and stands where his five pictures of it have it. At 16:52 it was half gone (IMG_3491).

## GUESSED

- Which stall his car stood in: the way it points (226 degrees) is the picture's, and only two or three stalls of the half-round point so. The kinds of the two cars beside it. No other car is drawn.
- Every single shrub, clump of grass and stalk: where they grow is the pictures' and the aerial picture's.
- The rock's cracks and patches of colour. The larger rocks in the water are placed from IMG_3475 and 3480.
- The faces of the houses over the road, their roofs, the high hedge before them. No picture looks that way.
- The low hedge's height; the rail's height and the distance from post to post.
- The clouds stand where his pictures of 16:37 have them, at all three minutes. The sky behind his back.
- How dark the ground is: his telephone made it darker or lighter from one picture to the next.
- The drive there: that it leaves by Hawthorne Boulevard, as the one to Point Vicente does.

## LEFT OUT

People, the words on the board, the boats far out, the houses on the headland to the south.
