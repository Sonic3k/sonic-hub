# griffith-observatory — what each thing rests on

The hill of the Griffith Observatory at Los Angeles on Saturday 19/9/2015. His pictures of that day: IMG_1533 to IMG_1649 (117 of them), 11:51 to 14:28 by the camera's clock (California; Vietnam's stood 14 hours ahead):
some eighty out of doors (the look-out by the car park, the lawns, the terraces, the roof), the rest inside, which is not built. They are reference only: none is in this folder, none is on the page.
People are neither drawn nor described. Exhibits, their texts and screens, and the ticket among the pictures are not transcribed; the murals inside are not copied.

Frame: metres, x east, z south, y up from the lawn before the building (346.75 m over the sea); the origin is 34.11842 N, 118.30035 W.

## How it was measured
- **The laser survey of Los Angeles County of 2016** (U.S. Geological Survey, 3DEP, public domain; some seven points a square metre here): every height and outline of the building, the ground, the trees, the hills to a kilometre and a half (data/plan.py, land.json, crowns.json, hills.npz). Its brightness shows where lawn, paving and asphalt meet.
- **Seven of his pictures** solved against it one by one: 1537, 1583, 1584, 1585, 1593, 1601, 1615 (the building's edges, the domes, the monument, the lamps; misses of 1 to 6 dots of 1600). What the survey cannot see, the walls, comes from these: the joints, the windows and their grilles, the key frieze, the dentils, the doors, the lamps.
- **The building is alike on either side of the line x = -0.97**: where only the east side is in a picture the west is that in a glass.
- **What lies further off**: the elevation model of the U.S. Geological Survey and OpenStreetMap's buildings and streets, drawn as seen from the roof (two rings of picture, one of each to an hour).

## The building (data/obs.py)
| what | from |
|---|---|
| the wings: joints every 0.54 m, windows 1.25 m wide behind bronze grilles, the key frieze, the triglyph strips, dentils, cornice | heights: the survey; the rest: 1583, 1585; the north face: 1537 |
| the side domes: a ball of 4.74 m on a belt with brackets, laps of copper, the shutter's two ribs | the survey; 1583, 1586 to 1589, 1598 |
| the stairs that wind up round them | the survey (from bearing 15° to 165°, 1.0 to 7.5 m); **their first few steps are a guess** |
| the great dome: a ball of 12.6 m, sixteen pillars with gabled caps, flutes between them, copper in six rows of laps | the survey; 1584, 1615 |
| the walk round it, its ten piers with arches, the two doors with their broad landings | the survey; 1584 |
| the hall's eight-sided roof of green copper, the front pavilions, the porch | the survey; 1537, 1585; the porch's inner face: a guess |
| the middle blocks with their metal roofs, the green door, the slope up to it | 1585, 1615 |
| on the roof: the boxes with slats and lamps, the telescopes to look through | 1596, 1607, 1609, 1615, 1616 |

## The hill (data/ground.py, things.py, green.py)
| what | from |
|---|---|
| five lawns, the paths, the ring round the monument, the steps before the doors, both terraces | the survey's brightness; 1537, 1593, 1601 |
| the west lawn newly laid, mown in stripes, behind a chain-link fence with orange cones | 1593 to 1597, 1601 |
| the monument of the astronomers | its height and width: the survey, 1593; its six figures are plain standing shapes, no copies |
| the sundial, the lamps, the bins, the blue canopy, the notes' pillars (left blank), the white round tower on the west plaza | 1537, 1545, 1593, 1601, 1609 |
| the tree in pink seed on the east slope, the cypresses beside the porch | 1591, 1623; 1537, 1594 |
| the plants in the beds, each parked car | that they are there: 1537, 1593, 1601; each one's place and kind: guessed |
| the yards below the building on the east and the south | seen from above by the survey; guessed |

## Round about (data/hills.py)
The hills are the survey itself, laid over with a net as fine as each place asks from where a man walks here, in colours drawn after his pictures (dry brush, bare paths, green in the gullies); every tree and bush within some two hundred metres stands where the survey has a crown.
The white letters on the hill stand in their line and at their height by the survey, their shapes after 1632 to 1636; the mast behind them likewise. The town to the south and the ridges beyond are pictures on two rings: the houses are OpenStreetMap's, their colours guessed.

## Light (data/light.py)
The sun at 11:53: 156.0° from north, 55.0° up; at 13:36: 201.9°, 55.4°. A clear early-autumn noon with haze over the town. The building, the lawns and what stands on them have their light followed ray by ray; the hills' is reckoned from how much of the sun and of the sky each corner sees.
