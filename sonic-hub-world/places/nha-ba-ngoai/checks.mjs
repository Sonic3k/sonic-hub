// The house behind the shop on Cầu Gỗ, in every one of its times: in by the passage, across the yard, through the long room to the dining room; up the stair, to the left the grandmother's room, to the right the long bedroom;
// up once more, to the left the garden, to the right the small bedroom; and all the way down again.
// Run from the module's folder after a build: node places/nha-ba-ngoai/checks.mjs
import { inside } from '../../tools/inside.mjs';
import { UP as U, TOP as T, VIEWS, sight, part, seen } from './plan.js';
/* before the works of 2009 one comes in by the doors' eastern pair, since then by the western */
const IN = { early: [[-1.0, -3.2, 0], [-1.0, -2.2, 0], [0.6, -0.9, 0], [0.6, 0.4, 0]], late: [[-1.0, -3.2, 0], [-1.0, -1.9, 0], [-0.55, -0.9, 0], [-0.55, 0.4, 0]] }, BACK = [-0.9, 7.65, 0];
const DINE = [[-0.87, 10.6, 0], [-0.82, 12.45, 0], [-0.725, 13.5, 0], [-0.82, 12.45, 0], [-0.87, 10.6, 0]];
/* the heights: nine steps of 18.7 cm, a landing, three of 21.2 along the wall, a landing, seven of 19 back; then six, three and seven, each a sixteenth. A tread is 20 cm and he halts within 12 of where he is sent, so up and down each has its own spots */
const A = 1.68 / 9, M = 0.637 / 3, C = 2.317, B = (U - C) / 7, S = (T - U) / 16, FLIGHT = [[-0.95, 8.72, 0], [0.18, 8.72, 4 * A], [1.28, 8.72, 9 * A], [1.28, 9.54, 9 * A + 2 * M], [1.28, 10.45, C], [0.46, 10.45, C + 3 * B], [-0.5, 10.4, U]], NEXT = [[-0.5, 8.75, U], [0.5, 8.75, U + 3 * S], [1.28, 8.72, U + 6 * S], [1.28, 9.54, U + 8 * S], [1.28, 10.45, U + 9 * S], [0.46, 10.45, U + 12 * S], [-0.55, 10.4, T]];
const DOWN = [[-0.5, 10.4, U], [0.6, 10.45, C + 3 * B], [1.28, 10.45, C], [1.28, 9.42, 9 * A + 2 * M], [1.28, 8.72, 9 * A], [0.04, 8.72, 4 * A], [-0.95, 8.72, 0]], AGAIN = [[-0.55, 10.4, T], [0.6, 10.45, U + 12 * S], [1.28, 10.45, U + 9 * S], [1.28, 9.42, U + 8 * S], [1.28, 8.72, U + 6 * S], [0.36, 8.75, U + 3 * S], [-0.5, 8.75, U]];
/* the grandmother's room, between what stood there; back past the wardrobe at the head of the stair; the long bedroom as far as the door to the balcony */
const LEFT = { early: [[-0.5, 11.2, U], [-0.475, 13.1, U], [-0.325, 15.6, U], [-0.475, 13.1, U], [-0.5, 11.2, U]], late: [[-0.5, 11.2, U], [-0.475, 13.2, U], [1.325, 14.23, U], [-0.475, 13.2, U], [-0.5, 11.2, U]] };
const RIGHT = { early: [[-0.5, 9.3, U], [-0.45, 7.4, U], [-0.45, 0.8, U], [-0.45, 7.4, U], [-0.5, 9.3, U]], late: [[-0.5, 9.3, U], [-0.45, 7.4, U], [-0.2, 2.25, U], [-0.3, 2.0, U], [-0.45, 0.85, U], [-0.3, 2.0, U], [-0.2, 2.25, U], [-0.45, 7.4, U], [-0.5, 9.3, U]] };
const ABOVE = [[-0.55, 11.2, T], [-0.475, 13.1, T], [0.925, 15.4, T], [-0.475, 13.1, T], [-0.55, 11.2, T], [-0.6, 9.4, T], [-0.6, 7.6, T], [-0.05, 5.85, T], [-0.6, 7.6, T], [-0.6, 9.3, T]];
const way = (through, when) => [[-1.02, 1.5, -7.9], [...IN[when], ...through, ...DINE, ...FLIGHT, ...LEFT[when], ...RIGHT[when], ...NEXT, ...ABOVE, ...AGAIN, [-0.5, 9.6, U], ...DOWN, BACK]];

/* what is left undrawn is told by the plan alone: from every view the part one stands in is there, and every number is one of the parts */
const bad = Object.entries(VIEWS).filter(([, v]) => { const [x, y, z] = v.pose, s = seen(sight(x, y, z)); return !s.includes(part(x, z, y)) || s.some(n => !(n >= 0 && n < 17)); }).map(v => v[0]);
console.log(bad.length ? 'FAIL' : 'PASS', '·', 'where he stands is always drawn', bad.join(' ')); if (bad.length) process.exitCode = 1;

await inside('nha-ba-ngoai', {
  calls: 210, tris: 3e5, kB: 3500,                                                           // (three floors of it, every piece there for its own sake: see EVIDENCE.md; half a megabyte more than before for the flowers, the food, the chairs and the yard that were drawn after their photographs one by one,
                                                                                             // and half a one for pages of light saved without loss: a lossy one leaves squares on bare walls, worst under the tube lights)
  /* between what stood in the long room in each of its times */
  ways: {
    a1995: [way([[0.7, 2.0, 0], [1.08, 3.6, 0], [1.08, 4.5, 0], [-0.15, 6.15, 0], BACK], 'early')],
    b1999: [way([[0.67, 1.4, 0], [0.67, 3.2, 0], [-0.17, 4.0, 0], [-0.17, 5.1, 0], [-0.4, 5.58, 0], [-0.8, 5.62, 0], [-1.0, 5.9, 0], BACK], 'early')],
    c2004: [way([[0.45, 5.4, 0], [-0.36, 6.05, 0], [-0.52, 6.55, 0], [-0.55, 7.35, 0], BACK], 'early')],
    d2008: [way([[0.40, 2.0, 0], [0.38, 3.0, 0], [0.55, 3.85, 0], [-0.4, 7.15, 0], BACK], 'early')],
    e2010: [way([[-0.2, 1.6, 0], BACK], 'late')],
    f2013: [way([[-0.3, 1.85, 0], [-0.36, 3.2, 0], [-0.62, 4.1, 0], [-1.0, 5.3, 0], [-1.0, 7.5, 0], BACK], 'late')],
    g2018: [way([[0.2, 2.55, 0], [-0.15, 3.8, 0], [-0.75, 4.45, 0], BACK], 'late')],
  },
  sights: { phases: ['d2008', 'f2013', 'g2018'], from: [
    [-1.02, 1.5, -7.2], [-1.02, 1.5, -3.6], [-1.0, 1.5, -2.2], [0.6, 1.5, -0.9], [-0.55, 1.5, 0.6], [0.4, 1.5, 2.9], [-1.0, 1.5, 5.0], [-0.95, 1.5, 7.6], [-0.15, 1.5, 0.35], [-0.9, 1.5, 9.0], [0.2, 1.5, 9.7], [-0.87, 1.5, 11.4], [-1.22, 1.5, 12.85], [-0.67, 1.5, 13.2], [0.33, 1.5, 13.9],
    [0.1, 2.25, 8.72], [0.9, 2.99, 8.72], [1.26, 3.18, 8.5], [1.28, 3.6, 9.45], [1.26, 3.82, 10.4], [0.5, 4.39, 10.45], [-0.02, 4.96, 10.4], [-0.5, 5.15, 9.3], [-0.5, 5.15, 10.3], [-0.55, 5.15, 11.6], [-0.37, 5.15, 15.0], [1.32, 5.15, 14.2], [-0.5, 5.15, 7.9], [0.0, 5.15, 6.3], [0.0, 5.15, 3.8], [-0.35, 5.15, 0.9],
    [0.4, 5.71, 8.72], [1.26, 6.27, 8.5], [1.28, 6.65, 9.45], [1.26, 6.84, 10.4], [0.5, 7.4, 10.45], [-0.6, 8.15, 9.3], [-0.55, 8.15, 10.6], [-0.55, 8.15, 7.9], [-0.7, 8.15, 8.05], [0.0, 8.15, 6.9], [-0.15, 8.15, 5.8], [-0.52, 8.15, 13.0], [-0.27, 8.15, 14.1], [0.92, 8.15, 15.4], [1.02, 8.15, 13.4]] },
  /* the passage, the yard, the long bedroom's own wall and the balcony's door, the grandmother's window, the garden's parapet, the drop beside the stair on the top floor */
  walls: { all: [[[-1.02, 1.5, -6.3], [2.5, -6.3], 2.9], [[-1.0, 1.45, -1.6], [-5.0, -1.6], 3.0], [[-0.2, 5.15, 5.5], [4.0, 5.5], 2.3], [[-0.55, 5.15, 0.9], [-0.62, -3.0], 2.7], [[-0.18, 5.15, 14.8], [-0.18, 19.0], 1.4], [[0.82, 8.15, 13.5], [5.42, 13.5], 3.0], [[-0.6, 8.15, 9.6], [1.4, 9.6], 1.5]] },
});
