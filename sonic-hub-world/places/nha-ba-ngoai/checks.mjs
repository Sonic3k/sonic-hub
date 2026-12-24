// The house behind the shop on Cầu Gỗ, in every one of its times: in by the passage, across the yard, through the long room to the kitchen, up the stair.
// Run from the module's folder after a build: node places/nha-ba-ngoai/checks.mjs
import { inside } from '../../tools/inside.mjs';
const U = 3.45, IN = [[-1.36, -3.6, 0], [-1.3, -2.6, 0], [0.78, -1.3, 0], [0.95, 0.5, 0]], UPSTAIRS = [[-1.1, 8.9, 0], [0.4, 8.87, 0.74], [1.45, 8.9, 1.53], [1.45, 9.8, 1.53], [-0.7, 9.8, 3.02], [-1.2, 9.3, U]];
const way = through => [[-1.36, 1.52, -8.6], [...IN, ...through, ...UPSTAIRS]], WIDE = [[0.62, 1.9, 0], [0.62, 3.6, 0], [-0.9, 5.0, 0], [-1.05, 7.6, 0]], PAST = [[0.75, 1.15, 0], [0.27, 1.5, 0], [0.27, 2.7, 0], [0.6, 3.4, 0]];
await inside('nha-ba-ngoai', {
  /* between what stood in the long room in each of its times */
  ways: { a1995: [way([...PAST, [0.6, 4.3, 0], [-0.9, 4.75, 0], [-1.05, 7.6, 0]])], b1999: [way([...PAST, [0.1, 4.3, 0], [-0.1, 5.0, 0], [-0.15, 5.36, 0], [-0.62, 5.44, 0], [-1.05, 5.75, 0], [-1.1, 7.6, 0]])],
    c2004: [way(WIDE)], d2008: [way(WIDE)], e2010: [way(WIDE)], f2013: [way(WIDE)], g2018: [way(WIDE)] },
  walls: { all: [[[-1.36, 1.52, -7.0], [2.5, -7.0], 2.6], [[-1.3, 1.46, -2.6], [-5.0, -2.6], 2.5]] },
});
