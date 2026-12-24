// The house behind the shop on Cầu Gỗ, in every one of its times: in by the passage, across the yard, through the long room to the kitchen, up the stair.
// Run from the module's folder after a build: node places/nha-ba-ngoai/checks.mjs
import { inside } from '../../tools/inside.mjs';
const U = 3.45, IN = [[-1.36, -3.6, 0], [-1.25, -2.0, 0], [0.70, -1.0, 0], [0.72, 0.5, 0]], STAIR = [[-1.1, 8.9, 0], [0.4, 8.87, 0.74], [1.45, 8.9, 1.53], [1.45, 9.8, 1.53], [-0.7, 9.8, 3.02], [-1.2, 9.3, U]];
/* above: through the back room and the door in the partition to the window over the yard; before 2010 round the black wardrobe that faced that door; and back, out onto the terrace */
const ABOVE = [[-1.15, 7.9, U], [-0.3, 7.5, U], [0.1, 5.6, U], [0.1, 4.2, U]], BACK_UP = [[0.1, 5.6, U], [-0.3, 7.5, U], [-1.15, 7.9, U], [-1.15, 9.4, U], [-1.15, 11.0, U], [0.3, 11.5, U], [0.85, 12.6, U]], EARLY = [...ABOVE, [-0.88, 3.9, U], [-0.88, 2.55, U], [0.45, 2.5, U], [0.55, 1.2, U]], LATE = [...ABOVE, [0.3, 3.2, U], [0.62, 1.75, U]];
const way = (through, above) => [[-1.36, 1.52, -8.6], [...IN, ...through, ...STAIR, ...above, ...[...above.slice(4, -1)].reverse(), [0.1, 4.2, U], ...BACK_UP]], BACK = [-1.05, 7.7, 0];
await inside('nha-ba-ngoai', {
  calls: 175, tris: 2.7e5, kB: 1700,                                                         // (every piece of it is there for its own sake: see EVIDENCE.md)
  /* between what stood in the long room in each of its times */
  ways: {
    a1995: [way([[0.95, 1.4, 0], [1.0, 2.0, 0], [0.62, 2.75, 0], [0.6, 4.1, 0], [-0.95, 4.5, 0], BACK], EARLY)],
    b1999: [way([[0.95, 1.4, 0], [1.0, 2.0, 0], [0.62, 2.75, 0], [0.1, 4.1, 0], [-0.1, 4.9, 0], [-0.2, 5.36, 0], [-0.62, 5.5, 0], [-1.12, 5.85, 0], [-1.12, 7.4, 0], BACK], EARLY)],
    c2004: [way([[0.62, 1.9, 0], [0.62, 4.2, 0], [-0.9, 5.0, 0], [-1.3, 6.0, 0], [-0.45, 6.6, 0], BACK], EARLY)],
    d2008: [way([[0.72, 1.3, 0], [0.78, 2.4, 0], [0.5, 3.6, 0], [-0.3, 5.0, 0], BACK], EARLY)],
    e2010: [way([[0.3, 2.2, 0], [-0.3, 3.4, 0], [-1.2, 4.7, 0], [-1.2, 6.2, 0], BACK], LATE)],
    f2013: [way([[0.62, 1.6, 0], [0.62, 3.0, 0], [-0.9, 3.3, 0], [-0.95, 4.9, 0], [-0.75, 6.4, 0], BACK], LATE)],
    g2018: [way([[0.3, 2.2, 0], [-0.4, 3.4, 0], [-0.9, 5.0, 0], [-0.78, 6.7, 0], BACK], LATE)],
  },
  walls: { all: [[[-1.36, 1.52, -7.0], [2.5, -7.0], 2.6], [[-1.3, 1.46, -2.0], [-5.0, -2.0], 2.5], [[-1.0, 4.95, 6.0], [-1.0, 3.0], 0.9], [[0.9, 4.95, 12.0], [4.0, 12.0], 2.4]] },
});
