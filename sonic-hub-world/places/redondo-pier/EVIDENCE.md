# redondo-pier — what each part rests on

The pier at Redondo Beach, California, where he watched the sun go down on 31/7/2021 (19:20 to 19:49), and the sand beside it, where he stood on 15/7/2022 (18:15). His pictures and clips are looked at from a scratch folder and
never copied into this repo. People in them are not built or described: on 31/7/2021 the west deck was full of them, on 15/7/2022 the beach.

**Which pier: sure.** The word on the wall, the deck in the shape of a horseshoe, the hull, the tower and the sails are one place's, and the map has each of them.

## What was measured, and by whom

| what | from |
|---|---|
| the ground, the beach, the bank behind it, the harbour's rocks, the headland to the south, the Santa Monica Mountains (`relief.js`) | the height model of the U.S. Geological Survey, 3DEP, public domain, read 28/12/2026; a metre to a step round the pier. `data/make.py` writes it |
| the decks, the outlines of what stands on them, the town's houses and their heights (`houses.js`), the jetty at the beach's far end | OpenStreetMap (© OpenStreetMap contributors, ODbL) |
| the sails, the lamps, the car park, the roofs | the public-domain aerial picture of the U.S. Department of Agriculture (NAIP). It leans: a roof's edge lies 0.34 m too far west for each metre it is high |
| how high the sea stood: 1.0 m at 19:20 and 0.92 m at 19:49 on 31/7/2021, 0.70 m on 15/7/2022 | the tide gauge at Santa Monica (NOAA) |
| the sky's colours at each height (`SKY` in `sky.js`) | read off IMG_7557, IMG_7558 and 7559, IMG_7560 and 7562, IMG_0880 and 0881 |
| the scraps of cloud of 31/7/2021 (`EARLY`, `LATE`) | IMG_7557, 7558, 7559 and IMG_7560, 7562: each by its bearing, its height and its size |

## Where he stood, solved

Heights are metres over the zero of the American height system, which lies close to the lowest tides.

| picture | taken (there) | east, north of 33.8395 N, 118.3925 W | how |
|---|---|---|---|
| IMG_7557 | 31/7/2021 19:20 | 76.8, 133.3; the eye 11.2 m up | **solved**: the sea's edge under the piles, the terrace's edge, the lamps, the rail's posts beside him. On the car park's top deck, a metre and a half inside its rail |
| IMG_7558, 7559 | 19:26 | -11.7, 103.0 and -10.9, 102.6; 9.1 m up | **solved**: the breakwater's light, the sun, the corner's posts, the lamp at the far corner. On the north arm, at its west edge |
| IMG_7560 to 7562 | 19:49 | the same place | the sun, the breakwater's light |
| IMG_0878, 0879 (clips) | 15/7/2022 18:15 | 153.3, -84.7; 5.3 m up | **solved**: the seven grey posts of the long house, the white wall's end |
| IMG_0880, 0881 (clips) | 18:15 | 153.7, -84.6 | the horizon, the headland's foot; the jetty's far end then stands within a tenth of a degree of where the map has it |

**How sure:** the corner and the car park about a metre; the beach two to three. What stands in the pictures stands within two hundredths of the picture from where they have it; `checks.mjs` holds the place to that (`marks` in
`standpoints.js`).

- **The decks** came out level at 7.5 m from the lamps' feet, ten metres from one to the next.
- **The rail** beside him in IMG_7559, solved against its own posts: they stand 1.52 m apart, the first at the corner before the brown timbers, its top 1.07 m over the deck, its feet a hand's breadth inside the slab's edge; at the third post
  a round plate, 0.57 m across, two dolphins on it.
- **The sea** at each minute has the dark, the bright and the grain his pictures have, band by band from the sky's edge to his feet (the mean and the darkest and brightest tenth of each; `FAR` in `place.js`).
- **The sand** of 15/7/2022 reached some six metres farther out than the height model has it: the crest in IMG_0878, the flags' feet in IMG_0881 (`out` in `plan.js`).
- **The breakers** of 31/7/2021: a line had broken 24.5 m out from the still water's edge, straight along the shore over 35 m, foam as a net between it and the sand, the next ones standing dark 29 and 48 to 61 m out (IMG_7557, set on the
  sea by its own pose). `SURF` in `place.js` starts there.

## The four minutes

19:20, 19:26 and 19:49 are the clock of his own pictures, 18:15 that of his clips. The sun is computed for the place and the minute, bent by the air, and stands where his three pictures of it have it.

## GUESSED

- The sides of the houses no picture shows: the restaurant by the north end, the shops on the terrace, the two low rows on the south arm, the third storey of the long house but for its word.
- Where each pile stands. Their rows, eight metres apart, and their lean are IMG_7557's.
- How often the round plate comes in the rail (here at every fifth post).
- The wall under the shops' terrace at the pier's root, and what covers the way behind the sand: the aerial picture has both from above, the height model how high they lie.
- The cars but for the black one beside him in IMG_7557, which is taken for his own.
- The boats in the marina, each stone of the moles, each house on the headland. The five boats behind the breakwater, the floats, the palms and the two houses on the point across the harbour's mouth stand on the lines of sight of
  IMG_7558 and 7560; how far off, their waterline says, to a tenth.
- Each wave, each gull but for those of IMG_0878 and the one on the corner's post.
- That the pair of houses, the ramp and the yellow boards at the beach's back in IMG_0881 are the lifeguards'.

## LEFT OUT

People, tents and what they had with them; the painted sign on the half-timbered house; the names of the restaurants.
