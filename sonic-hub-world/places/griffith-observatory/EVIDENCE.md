# griffith-observatory — what each thing rests on

The hill of the Griffith Observatory at Los Angeles on Saturday 19/9/2015. His pictures of that day: IMG_1533 to IMG_1649 (117 of them), 11:51 to 14:28 by the camera's clock (California; Vietnam's stood 14 hours ahead):
some eighty out of doors (the look-out by the car park, the lawns, the terraces, the roof), the rest inside, which is not built. They are reference only: none is in this folder, none is on the page.
People are neither drawn nor described. Exhibits, their texts and screens, and the ticket among the pictures are not transcribed; the murals inside are not copied.

Frame: metres, x east, z south, y up from the lawn before the building (346.75 m over the sea); the origin is 34.11842 N, 118.30035 W.

## How it was measured
- **The laser survey of Los Angeles County of 2016** (U.S. Geological Survey, 3DEP, public domain; some seven points a square metre here): every height and outline of the building, the ground, the trees, the hills to a kilometre and a half (data/plan.py, land.json, crowns.json, hills.npz). Its brightness shows where lawn, paving and asphalt meet.
- **Fourteen of his pictures** solved against it one by one: 1537, 1545, 1583, 1584, 1585, 1593, 1596, 1599, 1601, 1607, 1609, 1615, 1616, 1617. What holds a camera: the building's edges and the domes; the edges of the lawns, which the survey sees to a hand's breadth (1593, 1601: fifteen and twenty-three places along them, misses of one to three dots of 1600); the monument, the lamps, the round tower, the letters and the mast on the hill, the tallest tower of the town, the parapets. The lens comes out at 26.3 to 26.9 mm, 54.4 for 1599, where he had zoomed. What the survey cannot see, the walls, comes from these: the joints, the windows and their grilles, the key frieze, the dentils, the doors, the lamps.
- **How bright each thing is**: his camera wrote its time, aperture and speed into each picture. Brought to one exposure (that of 1593), the paving, the lawns, the walls in the sun and in the shade, the copper, the roofs, the hills were read off fourteen of them and the colours here set so that the page shows the same (data/mats.py, GREY).
- **The building is alike on either side of the line x = -0.97**: where only the east side is in a picture the west is that in a glass.
- **What lies further off**: the elevation model of the U.S. Geological Survey and OpenStreetMap's buildings and streets, drawn as seen from the roof (two rings of picture, one of each to an hour).

## The building (data/obs.py)
| what | from |
|---|---|
| the wings: joints every 0.54 m, each block stopping a finger short of the pilasters; windows 1.25 m wide in bays sunk .28 m, behind bronze grilles of six rows; the key frieze, the triglyph strips, dentils, cornice, a dark joint under the cope | heights: the survey; the rest: 1583, 1585; the north face: 1537 |
| beside the door under the grille: a plate (left blank), a low black lamp before the wall | 1583, 1585 |
| the side domes: a ball of 4.74 m on a belt with brackets, laps of copper greener towards the crown, the shutter's two ribs; what stands off the east one's crown (the shutter's end) | the survey; 1583, 1586 to 1589, 1598; the west one's end: in no picture, left out |
| the stairs that wind up round them | the survey (from bearing 15° to 165°, 1.0 to 7.5 m); **their first few steps, and how the wings' walls go round their corners to the domes', are a guess** |
| the great dome: a ball of 12.6 m, sixteen pillars with gabled caps, six hollow flutes between two of them with a dark cusp where they meet, copper in seven rings of sheets with standing seams, a small vent | the survey; 1584, 1615, 1617 |
| the walk round it, its ten piers with arches, the two doors with their broad landings, a floodlight on each pier | the survey; 1584, 1615, 1617; **how the walk ends against the middle blocks: a guess** |
| two more piers that rise out of the metal roofs | 1615, 1617; what is under them: a guess |
| an iron stand, pale green, on the roof's walk by the great dome | 1615, 1617; what it is for is not known |
| the hall's eight-sided roof of green copper, the front pavilions, the porch | the survey; 1537, 1585; the porch's inner face: a guess |
| the middle blocks with their metal roofs (8.47 m beside the walk, 6.47 at the parapet), a raised skylight in each, the green door, the slope up to it | the survey; 1585, 1615, 1617 |
| the parapets: a cope .55 m wide, a hand high on the roof's side, a low step at the foot; on top it is beige cement, stained, half as light as the walls | 1596, 1609, 1616, 1617 (the survey blurs it to .9 m) |
| on the roof: the boxes with slats and a lamp | their shape: 1596, 1615; where: 1596, 1609, 1615, 1616; two more on either wing from the survey, **the others by the glass: guessed** |
| the telescopes to look through: one on a post in a steel ring, two low ones on a beam for who sits | 1616, 1617; the west wing's three: guessed after the east's |
| the door under the grille of the east wing's third window | 1583; the west wing's: guessed |

## The hill (data/ground.py, things.py, green.py)
| what | from |
|---|---|
| five lawns, the paths, the ring round the monument, the steps before the doors, both terraces | the survey's brightness; 1537, 1593, 1601 |
| the west lawn newly laid, mown in stripes, behind a chain-link fence as high as a man, thirty-four orange cones round it | each cone and each bend of the fence: 1601, to a few hands' breadths; 1593, 1609 |
| the paving: slabs lighter and darker beside one another | the survey's brightness, a metre a cell |
| east of the lawns: the bed, the cement pad where the trail begins, the stair down between its walls, the green cabinet and the bins, the roof of sun panels over the lower terrace | 1593 and the survey; the terrace under the roof: a floor only |
| the row of cars by the lane, their colours from the near end; three beyond the island; the black one going round it | 1601, at 13:28; each one's make and the rest of the row: guessed |
| the car park to the north, full: three double rows | 1593, 1601; where the rows lie: the laser saw cars there in 2016; which stall had what: guessed |
| the terrace before the east wing: old grey cement, its joints filled white, the green bin by the ramp | 1583, 1585 |
| the monument of the astronomers | its height and width: the survey, 1593; its six figures are plain standing shapes, no copies |
| the sundial, the lamps, the bins, the notes' pillars (left blank), the white round tower on the west plaza and its dish | 1537, 1545, 1593, 1599, 1601, 1609; the tower's middle and width: the survey |
| the blue canopy | 1593, 1601 at 13:25; it was not there yet at 11:54 (1545): shown in the later hour only |
| the sage round the monument | the three mounds to the west: 1545; the four others: guessed after them |
| the look-out by the car park: level to its railing, the kerb, the posts toward the cars, the telescope | the survey; 1533, 1537 |
| the tree in pink seed on the east slope, the cypresses beside the porch | 1591, 1623; 1537, 1594 |
| the plants in the beds | that they are there: 1537, 1593, 1601; the larger ones' places: 1593 and the survey; the rest and their kinds: guessed |
| the yards below the building on the east and the south | seen from above by the survey; guessed |
| the west terrace: its wall toward the plaza, the two cheeks of its flight | guessed: in none of his pictures |
| how high the paving lies near its edges | as it lies three steps within: the survey's net rounds it off into the slope |

## Round about (data/hills.py)
The hills are the survey itself, laid over with a net as fine as each place asks from where a man walks here, in colours drawn after his pictures (dry brush, bare paths, green in the gullies); every tree and bush within some two hundred and seventy metres, and every tree over five metres to a kilometre, stands where the survey has a crown (data/crowns.json), as high and as wide; its kind goes by its height and by 1593, 1599, 1601 and 1609 (old pines in wide layers and young ones like cones by the car park, dusty oaks, gums, sumac, sage and dry brush): guessed tree by tree. The bare trees on the ridge to the north are the fire's of 2007 (1593, 1601); each one's place: guessed.
The white letters on the hill stand in their line and at their height by the survey, their shapes after 1632 to 1636; the mast behind them likewise. The town to the south and the ridges beyond are pictures on two rings: the houses are OpenStreetMap's, their colours guessed.

## Light (data/light.py, sky.js, plan.js)
The sun at 11:53: 156.0° from north, 55.0° up; at 13:36: 201.9°, 55.4°. A clear early-autumn noon with haze over the town. The sky's colour at each height over the horizon, toward the sun, beside it and away from it, is read off his pictures (1537; 1583, 1585, 1593, 1601, 1616, 1617), brought to one exposure; over 45° nothing of his says. How thick the haze lies was set by the letters' ridge in 1593 and the town in 1616. The building, the lawns and what stands on them have their light followed ray by ray; the hills' is reckoned from how much of the sun and of the sky each corner sees.
The eye opens and shuts from place to place as his camera did where he stood (plan.js, EYE: how much more light each of thirteen pictures let in than 1593): before a white wall in the sun it shuts and the sky goes deep, over the hills it opens, there half the way only.
