// The house behind the shop on Cầu Gỗ, in every one of its times: in by the passage, across the yard, through the long room to the kitchen; up the stair, to the left the grandmother's room, to the right the long bedroom;
// up once more, to the left the garden, to the right the small bedroom; and all the way down again.
// Run from the module's folder after a build: node places/nha-ba-ngoai/checks.mjs
import { inside } from '../../tools/inside.mjs';
import { UP as U, TOP as T, VIEWS, sight, part, seen } from './plan.js';
const IN = [[-1.36, -3.6, 0], [-1.25, -2.0, 0], [0.70, -1.0, 0], [0.72, 0.5, 0]], BACK = [-1.05, 7.7, 0];
const FLIGHT = [[-1.1, 8.9, 0], [0.4, 8.87, 0.86], [1.4, 9.05, 1.63], [1.4, 9.62, 2.02], [0.6, 9.8, 2.59], [-0.62, 9.8, U]], NEXT = [[-0.5, 8.9, U], [0.4, 8.87, U + 0.62], [1.4, 9.05, U + 1.34], [1.4, 9.62, U + 1.69], [0.6, 9.8, U + 2.22], [-0.62, 9.8, T]], down = w => [...w].reverse();
/* the grandmother's room, between what stood there; back past the wardrobe at the head of the stair; the long bedroom as far as the door to the balcony */
const LEFT = { early: [[-0.72, 10.9, U], [-0.62, 12.6, U], [-0.62, 13.6, U], [-0.62, 12.6, U], [-0.72, 10.9, U]], late: [[-0.72, 10.9, U], [0.5, 11.7, U], [1.2, 12.3, U], [0.5, 11.7, U], [-0.72, 10.9, U]] };
const RIGHT = { early: [[-0.68, 9.5, U], [-0.66, 8.0, U], [0.0, 7.0, U], [0.0, 4.2, U], [-0.4, 2.6, U], [-0.5, 0.9, U], [-0.4, 2.6, U], [0.0, 4.2, U], [0.0, 7.0, U], [-0.66, 8.0, U], [-0.68, 9.4, U]], late: [[-0.68, 9.5, U], [-0.66, 8.0, U], [0.1, 7.2, U], [0.1, 5.2, U], [-0.1, 3.4, U], [-0.35, 0.9, U], [-0.1, 3.4, U], [0.1, 5.2, U], [0.1, 7.2, U], [-0.66, 8.0, U], [-0.68, 9.4, U]] };
const ABOVE = [[-0.74, 10.9, T], [-0.3, 12.2, T], [0.7, 13.4, T], [-0.3, 12.2, T], [-0.74, 10.9, T], [-0.68, 9.5, T], [-0.66, 8.0, T], [0.0, 7.0, T], [-0.1, 5.7, T], [0.0, 7.0, T], [-0.66, 8.0, T], [-0.68, 9.4, T]];
const way = (through, when) => [[-1.36, 1.52, -8.6], [...IN, ...through, ...FLIGHT, ...LEFT[when], ...RIGHT[when], ...NEXT, ...ABOVE, ...down(NEXT), [-0.68, 9.5, U], ...down(FLIGHT), BACK]];

/* what is left undrawn is told by the plan alone: from every view the part one stands in is there, and every number is one of the parts */
const bad = Object.entries(VIEWS).filter(([, v]) => { const [x, y, z] = v.pose, s = seen(sight(x, y, z)); return !s.includes(part(x, z, y)) || s.some(n => !(n >= 0 && n < 12)); }).map(v => v[0]);
console.log(bad.length ? 'FAIL' : 'PASS', '·', 'where he stands is always drawn', bad.join(' ')); if (bad.length) process.exitCode = 1;

await inside('nha-ba-ngoai', {
  calls: 200, tris: 2.9e5, kB: 2400,                                                         // (three floors of it, every piece there for its own sake: see EVIDENCE.md)
  /* between what stood in the long room in each of its times */
  ways: {
    a1995: [way([[0.95, 1.4, 0], [1.0, 2.0, 0], [0.62, 2.75, 0], [0.6, 4.1, 0], [-0.95, 4.5, 0], BACK], 'early')],
    b1999: [way([[0.95, 1.4, 0], [1.0, 2.0, 0], [0.62, 2.75, 0], [0.1, 4.1, 0], [-0.1, 4.9, 0], [-0.2, 5.36, 0], [-0.62, 5.5, 0], [-1.12, 5.85, 0], [-1.12, 7.4, 0], BACK], 'early')],
    c2004: [way([[0.62, 1.9, 0], [0.62, 4.2, 0], [-0.9, 5.0, 0], [-1.3, 6.0, 0], [-0.45, 6.6, 0], BACK], 'early')],
    d2008: [way([[0.72, 1.3, 0], [0.78, 2.4, 0], [0.5, 3.6, 0], [-0.3, 5.0, 0], BACK], 'early')],
    e2010: [way([[0.3, 2.2, 0], [-0.3, 3.4, 0], [-1.2, 4.7, 0], [-1.2, 6.2, 0], BACK], 'late')],
    f2013: [way([[0.62, 1.6, 0], [0.62, 3.0, 0], [-0.9, 3.3, 0], [-0.95, 4.9, 0], [-0.75, 6.4, 0], BACK], 'late')],
    g2018: [way([[0.3, 2.2, 0], [-0.4, 3.4, 0], [-0.9, 5.0, 0], [-0.78, 6.7, 0], BACK], 'late')],
  },
  sights: { phases: ['d2008', 'g2018'], from: [
    [-1.36, 1.5, -8.0], [-1.36, 1.5, -4.0], [-1.3, 1.5, -2.4], [0.8, 1.5, -1.0], [0.72, 1.5, 0.6], [0.62, 1.5, 3.0], [-1.1, 1.5, 5.0], [-1.1, 1.5, 7.8], [-1.0, 1.5, 9.2], [-0.7, 1.5, 11.2], [0.3, 1.5, 11.9],
    [0.4, 2.27, 8.87], [1.4, 3.03, 9.05], [1.4, 3.6, 9.62], [0.6, 4.2, 9.8], [0.0, 4.75, 9.8], [-0.7, 4.95, 9.3], [-0.5, 4.95, 9.9], [-0.72, 4.95, 10.8], [-0.6, 4.95, 13.0], [1.1, 4.95, 12.2], [-0.66, 4.95, 8.1], [0.0, 4.95, 7.0], [0.0, 4.95, 4.2], [-0.4, 4.95, 0.9],
    [0.4, 5.66, 8.87], [1.4, 6.2, 9.05], [1.4, 6.7, 9.62], [0.6, 7.2, 9.8], [-0.7, 7.97, 9.3], [-0.6, 7.97, 9.9], [-0.62, 7.97, 8.1], [0.0, 7.97, 7.0], [-0.2, 7.97, 5.6], [-0.75, 7.97, 10.8], [-0.5, 7.97, 12.0], [0.7, 7.97, 13.4], [0.8, 7.97, 11.4]] },
  /* the passage, the yard, the long bedroom's own wall and the balcony's door, the grandmother's window, the garden's parapet, the drop beside the stair on the top floor */
  walls: { all: [[[-1.36, 1.52, -7.0], [2.5, -7.0], 2.6], [[-1.3, 1.46, -2.0], [-5.0, -2.0], 2.5], [[-0.2, 4.95, 6.2], [4.0, 6.2], 2.0], [[-0.6, 4.95, 0.9], [-0.7, -3.0], 2.7], [[-0.4, 4.95, 12.8], [-0.4, 17.0], 1.4], [[0.6, 7.97, 11.5], [5.0, 11.5], 3.0], [[-0.7, 7.97, 9.0], [1.4, 9.0], 1.6]] },
});
