/* Where his photographs of his room were taken from: the standpoints that tools/standpoints.mjs renders the built room
   from, so that a built view can be held against its photograph (the photographs stay in his library; nothing of them is
   here but where the camera stood). Worked out by one solve over twelve pictures at once — the room's corners, window,
   outlets, heater, switch, door, desk, table and piano in all of them, with the lens the picture says it had (13 or
   26 mm) and the sizes he measured himself (EVIDENCE.md, "His room, solved") — most points within 5 px of 1100.

   pose: x, y, z (metres; y from the ground floor), heading, pitch, roll (degrees) · mm: the lens, 35 mm equivalent ·
   up: held upright · door: he stood in the doorway · taken: the picture's own moment — the room is shown as it was then (things.js) · year, hour: the rest of the flat, the nearest it has · shut: his door is shut in the picture · from: 'solve' (all twelve
   together; those of 5/2019 by a second solve over nine pictures, the desk's things as points of their own), 'fit' (one picture against the solved room), 'eye' (set by hand: too few points) */
import { UP } from './plan.js';
const P = (x, y, z, h, p, r) => [x, UP + y, z, h, p, r];
export const STANDPOINTS = [
  { id: 'IMG_2088', door: true, taken: '2019-04-28T19:17', pose: P(3.335, 1.36, 6.665, 237.1, -25.6, -1.9), mm: 29, year: 2019, hour: 'chieu', from: 'fit', shows: '(blurred) from his door: the empty room, a foam mattress half unrolled in the far corner' },
  { id: 'IMG_2093', taken: '2019-05-02T00:38', pose: P(2.73, 0.88, 6.68, 205.0, -1.9, -0.3), mm: 29, year: 2019, hour: 'toi', from: 'solve', shows: 'the bed, the window, the lamp in the south-east corner, the end of the white shelf' },
  { id: 'IMG_2095', taken: '2019-05-02T00:40', pose: P(0.91, 0.69, 6.66, 167.2, 0.6, 2.4), mm: 29, year: 2019, hour: 'toi', from: 'solve', shows: 'the same from the closet: the white shelf open and empty, the lamp, the bed’s foot' },
  { id: 'IMG_2096', taken: '2019-05-02T00:41', pose: P(1.51, 0.60, 6.74, 179.1, 1.7, 0.1), mm: 29, year: 2019, hour: 'toi', from: 'solve', shows: 'the same, straight on' },
  { id: 'IMG_2108', taken: '2019-05-12T22:20', pose: P(1.62, 1.30, 6.85, 165.6, -6.4, -3.3), mm: 29, year: 2019, hour: 'toi', from: 'solve', shows: 'the desk with everything on it, the chair, the white shelf under the window' },
  { id: 'IMG_2109', taken: '2019-05-12T22:21', pose: P(2.01, 1.40, 6.95, 178.6, -7.8, -0.5), mm: 29, year: 2019, hour: 'toi', from: 'solve', shows: 'the same from a step east' },
  { id: 'IMG_2111', taken: '2019-05-12T22:22', pose: P(1.73, 1.02, 8.96, 319.2, -11.6, -2.3), mm: 29, year: 2019, hour: 'toi', from: 'solve', shows: 'the west wall: the throw on the bed, two brown bags, the blue pack, the coffee, the drawers' },
  { id: 'IMG_2112', taken: '2019-05-12T22:22', pose: P(1.75, 1.03, 8.95, 321.1, -3.4, -1.8), mm: 29, year: 2019, hour: 'toi', from: 'solve', shows: 'the same a little higher: the closet with its west door drawn back' },
  { id: 'IMG_2113', taken: '2019-05-12T22:32', pose: P(1.74, 1.53, 9.00, 98.4, -37.8, 2.9), mm: 29, year: 2019, hour: 'toi', from: 'solve', shows: 'the desk from its chair: the laptop, the book open on its keys, the mug, the jug, the sweets' },
  { id: 'IMG_3462', taken: '2019-12-25T16:53', pose: P(1.38, 0.89, 7.52, 283.1, -36.3, 0.6), mm: 26, year: 2019, hour: 'chieu', from: 'fit', shows: 'the low lacquered table, bare; the drawer unit behind its north end; the grey mattress' },
  { id: 'IMG_3964', taken: '2020-07-19T17:39', pose: P(2.37, 1.15, 9.49, 336.8, 3.6, 1.6), mm: 23, year: 2020, hour: 'chieu', shut: true, from: 'fit', shows: 'over the desk to the closet, its west half open: the red case, the blue pack, the cup of iced coffee' },
  { id: 'IMG_6681', taken: '2021-04-25T22:48', pose: P(1.77, 1.09, 9.00, 330.4, -16.0, -2.3), mm: 26, up: true, year: 2021, hour: 'toi', from: 'solve', shows: 'the north-west corner: the low table, the drawer unit, the closet shut, the big suitcase' },
  { id: 'IMG_6682', taken: '2021-04-25T22:49', pose: P(2.22, 1.49, 6.88, 188.7, -12.9, -0.5), mm: 26, up: true, year: 2021, hour: 'toi', from: 'solve', shows: 'the window wall: the lamp, the desk, a chair with a jacket, the green mattress' },
  { id: 'IMG_6683', taken: '2021-04-25T22:49', pose: P(1.18, 1.51, 7.72, 323.1, -39.7, -0.3), mm: 26, up: true, year: 2021, hour: 'toi', from: 'fit', shows: 'the low table and the drawer unit from above' },
  { id: 'IMG_6958', taken: '2021-05-23T17:21', pose: P(1.11, 1.40, 7.26, 266.9, -56.0, -1.6), mm: 26, year: 2021, hour: 'chieu', from: 'fit', shows: 'the low table from above, with the things of the day on it' },
  { id: 'IMG_6960', taken: '2021-05-23T19:44', pose: P(1.283, 1.401, 6.853, 139.8, -16.2, 0.35), mm: 25.7, year: 2021, hour: 'toi', from: 'solve', shows: 'the piano, the lamp, the desk, both chairs' },
  { id: 'IMG_6961', shut: true, taken: '2021-05-23T19:45', pose: P(1.75, 1.44, 8.00, 91.2, -32.7, 1.6), mm: 26, year: 2021, hour: 'toi', from: 'solve', shows: 'the piano from in front' },
  { id: 'IMG_7038', taken: '2021-06-11T11:47', pose: P(1.785, 1.291, 8.606, 130.3, -14.9, -0.3), mm: 26.9, year: 2021, hour: 'sang', from: 'solve', shows: 'the desk: two laptops, the monitor, the speakers, the mouse on its mat' },
  { id: 'IMG_7353', taken: '2021-07-12T13:29', pose: P(1.57, 0.94, 8.84, 329.2, -11.5, -0.1), mm: 26, up: true, year: 2021, hour: 'sang', from: 'solve', shows: 'the low table full of things, the closet open' },
  { id: 'IMG_7354', taken: '2021-07-12T13:29', pose: P(1.55, 0.94, 8.82, 322.5, -11.6, -1.0), mm: 26, up: true, year: 2021, hour: 'sang', from: 'solve', shows: 'the same, turned a little west' },
  { id: 'IMG_7355', shut: true, taken: '2021-07-12T13:29', pose: P(1.955, 0.974, 8.862, 21.6, -18.6, 5.7), mm: 26, up: true, year: 2021, hour: 'sang', from: 'solve', shows: 'the chair with the orange jacket, the shut door, the low end of the piano' },
  { id: 'IMG_8503', shut: true, taken: '2021-11-29T00:19', pose: P(2.504, 1.053, 8.547, 17.8, -14.6, -1.1), mm: 31.7, up: true, wide: 16 / 9, year: 2021, hour: 'toi', from: 'fit', shows: '(a clip) the piano from its high end, the lit tablet on its rest, the shut door' },
  { id: 'IMG_8655', taken: '2021-12-15T22:02', pose: P(1.98, 1.11, 9.176, 133.5, -6.4, 0.8), mm: 25.8, year: 2022, hour: 'toi', from: 'solve', shows: 'the monitor and the black laptop, both lit' },
  { id: 'IMG_8697', taken: '2021-12-23T15:32', pose: P(1.53, 1.55, 6.78, 169.2, -10.3, 0.2), mm: 26, year: 2022, hour: 'chieu', from: 'solve', shows: 'the window wall: piano, lamp, desk, chairs, the blue-green mattress, the building across' },
  { id: 'IMG_8698', taken: '2021-12-23T15:36', pose: P(1.74, 1.50, 6.66, 174.3, -7.8, -0.7), mm: 26, year: 2022, hour: 'chieu', from: 'solve', shows: 'the same from a step east' },
  { id: 'IMG_9528', taken: '2022-03-13T00:04', pose: P(1.51, 1.248, 7.865, 315.8, -61.2, 30.5), mm: 26.5, up: true, year: 2022, hour: 'toi', from: 'solve', shows: 'the low table as a second desk, a sheet on the floor before it' },
  { id: 'IMG_9770', shut: true, taken: '2022-03-26T03:03', pose: P(0.92, 0.60, 9.37, 59.1, 15.9, -16.7), mm: 13, up: true, year: 2022, hour: 'toi', from: 'solve', shows: 'from the mattress: the ceiling, the shut door, the closet, both chairs, the lamp' },
  { id: 'IMG_9884', taken: '2022-03-31T00:51', pose: P(1.76, 0.65, 6.97, 179.9, -1.8, -0.6), mm: 13, year: 2022, hour: 'toi', from: 'solve', shows: 'the room emptied: its walls, window, heater, outlets and the lamp' },
  { id: 'IMG_9885', taken: '2022-03-31T00:52', pose: P(1.64, 1.46, 6.95, 178.6, -7.1, -0.5), mm: 13, year: 2022, hour: 'toi', from: 'solve', shows: 'the same from standing height' },
];
