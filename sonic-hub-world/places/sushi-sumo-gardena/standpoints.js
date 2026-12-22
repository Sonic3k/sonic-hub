/* Where his three photographs and four frames of his clip were taken from (plan.js: the seat's own frame). PLACE=sushi-sumo-gardena node tools/standpoints.mjs <out dir> renders
   the seat from each, the belt standing where it stood then. `taken` is the moment by the belt itself (EVIDENCE.md: 17.8, 11.7 and 8.3 s before the clip; the camera's own clock says
   17, 11 and 8). A frame of the clip is wide and low (16 : 9): the picture made from it here is taller than his. */
const Y = 0.76;
export const STANDPOINTS = [
  { id: 'IMG_0049', taken: '2022-04-16T19:31:48.2', pose: [-0.030, Y + 0.346, 0.415, 6.0, -25.6, 1.9], mm: 26, wide: 0.75, year: 2022, hour: 'toi', from: 'solve', shows: 'the stacks of plates, the mug of straws going by, the pink plate' },
  { id: 'IMG_0050', taken: '2022-04-16T19:31:54.3', pose: [-0.061, Y + 0.379, 0.513, -5.7, -23.4, 0.1], mm: 26, wide: 0.75, year: 2022, hour: 'toi', from: 'solve', shows: 'the belt’s corner, the glass case, the far side' },
  { id: 'IMG_0051', taken: '2022-04-16T19:31:57.7', pose: [-0.081, Y + 0.435, 0.495, -3.0, -32.9, -0.6], mm: 26, wide: 0.75, year: 2022, hour: 'toi', from: 'solve', shows: 'the same from a little higher, the sheet on the table' },
  { id: 'IMG_0052@1.8', taken: '2022-04-16T19:32:07.8', pose: [-0.082, Y + 0.427, 0.484, 3.4, -31.4, -0.1], mm: 15.9, wide: 0.5625, year: 2022, hour: 'toi', from: 'solve', shows: '(the clip) the first black pot at the seat' },
  { id: 'IMG_0052@3.6', taken: '2022-04-16T19:32:09.6', pose: [-0.075, Y + 0.408, 0.445, 4.4, -32.6, 0.3], mm: 15.9, wide: 0.5625, year: 2022, hour: 'toi', from: 'solve', shows: '(the clip) the same, 1.8 s on' },
  { id: 'IMG_0052@5.4', taken: '2022-04-16T19:32:11.4', pose: [-0.058, Y + 0.398, 0.431, 2.5, -29.8, -0.5], mm: 15.9, wide: 0.5625, year: 2022, hour: 'toi', from: 'solve', shows: '(the clip) the bowl of beans at the corner' },
  { id: 'IMG_0052@7.2', taken: '2022-04-16T19:32:13.2', pose: [-0.063, Y + 0.397, 0.427, 2.9, -31.3, -0.5], mm: 15.9, wide: 0.5625, year: 2022, hour: 'toi', from: 'solve', shows: '(the clip) the second pot coming round' },
];
