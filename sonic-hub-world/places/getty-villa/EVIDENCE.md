# getty-villa — what each thing rests on

The long garden (the "outer peristyle") of the Getty Villa on Sunday 23/8/2015. His pictures of that day: IMG_0573 to IMG_0752 (176 of them), 10:30 to 12:38 by the camera's clock (California; Vietnam's stood 14 hours ahead):
72 in this garden, 6 in the walk at its foot, the rest in the rooms, the inner court, the herb garden and the south entrance, which are not built. They are reference only: none is in this folder, none is on the page.
People are neither drawn nor described. The summer of 2015 the pool stood empty because of the drought (the Getty's own statement, and his pictures).

Frame: metres in the garden's own axes, x to the right hand of one who looks up to the house, z down the garden, y up from its paths; the middle is 34.04494 N, 118.56522 W, the long axis runs 34.65° east of north.

## How it was measured
- **The plan**: OpenStreetMap (paths, pool, arbours, benches), the public-domain aerial picture (USGS/NAIP 2022), and the Getty's own figures: the garden 308 by 105 feet, the pool 220 feet long.
- **The columns' spacing and heights**: eight of his pictures solved together with the plan's symmetry as ties (0577, 0578, 0594, 0595, 0617 and three more; f 1160 at 1600 by 1200): 3.92 m a bay, 23 bays, the rows 14.40 m to each side,
  a walk's column 4.00 m high and 0.64 m thick, the walks' floor 0.45 m over the paths, the porch's 1.05, the south walk's 0.55 under them. Along the garden good to some 0.2 m, across it to a few centimetres.
- **Where he stood**: standpoints.js. From columns, walls and palms (4 to 8 of them a picture): 0579, 0581, 0596, 0632, 0644, 0645, 0646, 0712; misses of 2 to 13 dots of 1600.
- **The lie of the land** round the garden and the hills: the elevation model of the U.S. Geological Survey (data/land.json). The garden itself is level (52.5 m over the sea).

## The garden (data/garden.py, data/plants.py)
| what | from |
|---|---|
| the pool: marble rim 0.42 m high, worn blue paint, three round stubs of pipes, slots under the rim, a bronze on a travertine block on a blue base at each end | 0577, 0578, 0594, 0595, 0599, 0617 |
| clipped hedges, the beds between them, the winding paths of pebbles between the laurels | the map's paths; 0577–0583, 0590–0593, 0644–0652; which bed has which hedge on the east side: the west side turned over |
| the hedges' gaps before the arbours, where one steps out to the rim | 0587–0591, 0612–0616 |
| the round benches with a lion's leg at each end, their floor of triangles | 0581, 0579, 0602, 0605 |
| the old pomegranates in fruit (3.9 m high, in a ring of clay) | 0579, 0582, 0596, 0598; those at the garden's foot: guessed |
| oleanders in rings of clay, box and ivy balls, laurels on bare stems, four date palms in their stubs | 0578, 0579, 0594, 0610, 0646–0652 |
| the arbours: white and dark red posts, grey beams, grapes | 0584–0589, 0592, 0620–0623 |
| busts on white posts, two deer, a draped bronze between the two palms of the west side, runners, one on a rock | 0577, 0578, 0582, 0594, 0605, 0610, 0632, 0646; the two draped ones on the east side stand by its symmetry: guessed |
| roses, lavender and the low green of the beds | that they are there: 0596, 0620, 0645–0649; each plant's place: guessed |

The bronzes are plain shapes of my own after what the pictures show of their pose; they are not measured copies of the casts that stand there.

## The walks, the porch, the south walk (data/villa.py)
- Columns with twenty flutes and a square slab, a white beam, a dark red band, a white cornice, a clay roof with a cover tile every 0.58 m and a palm leaf over each: 0578, 0579, 0596, 0644.
- The ceilings: three by three sunk squares a bay, a gilt moulding, a gilt flower on pale ground: 0644, 0645, 0712.
- The back wall: a bay with a garland, then a bay with a window, in turn; its order of base, white panels, green key band and stones is what he saw; **the painting itself is drawn anew** in the Roman manner and is no copy of the mural on the spot.
  The windows' marble slabs are pierced in three ways that come round in turn: arches, crossed squares, scales. Seen at five of them (0596, 0712: arches; 0579, 0594: crosses; 0594: scales); that the turn goes on is a guess.
- The walks' south ends: a railing across, behind it a painted wall with a latticed window (0644, 0712). How one goes down there to the sunk walk is in no picture: closed, as it looks.
- The floor: brick-red with white marble bands and a key pattern in small stones; every third square has a drawing in white lines: 0644, 0645, 0712.
- The house's front: eight columns with leaves, their foot dark red, the terrace with its pierced parapet, the upper floor's panels and gable, the wings with three windows: 0579, 0581, 0594–0596, 0633. The inner court is only light behind the door.
- The south walk: white columns on a bench of white, rose and grey marble, stone columns outside, a railing over the drive: 0631–0643.

## Round about (data/round_.py)
The trees stand where the aerial picture has their crowns; how high they are is read off 0578, 0594, 0595 and 0645 (how far each stands over the roofs); each is one of eight trees drawn for this place, seen from forty metres and more.
The drive under the sycamores, already turning brown in August: 0631, 0639–0643. The herb garden beside the west walk is only a hint behind the lattices.

## Light (data/light.py)
The sun at 10:34: 116.2° from north, 50.3° up, behind a grey deck; at 12:19: 156.9°, 65.7°, through a torn one (0711 to 0713). How bright the sky, the paths and the painted wall were beside one another comes from the pictures' own
exposures: the west walk's wall took some 0.38 of what a path took, the east one's 0.25: more than an even sky gives, so the sky is brighter low down. The ceilings' light keeps its strength and loses most of the red the floor gives it, as the
camera shows it. Under a roof the eye opens a little.
