// The Children's Palace: in from the terrace, up the stair behind the pierced screen, along the corridor, into the drawing room and the table-tennis room.
// Run from the module's folder after a build: node places/cung-thieu-nhi/checks.mjs
import { inside } from '../../tools/inside.mjs';
const D = -3.6;
await inside('cung-thieu-nhi', {
  ways: { all: [[[40.4, D + 1.52, 1.2], [[40.4, -0.3, D], [40.4, -4.9, -1.8], [37.5, -4.9, -1.8], [37.5, 0.6, 0], [30.4, 1.2, 0], [30.4, -1.4, 0], [30.4, 1.2, 0], [15.0, 1.3, 0], [15.0, 4.0, 0], [15.0, 1.3, 0]]]] },
  walls: { all: [[[34.6, 1.52, 1.3], [34.6, 8.0], 4], [[34.6, 1.52, 1.3], [34.6, -6.0], 4], [[39.0, 1.52, 0.8], [39.0, 9.0], 5]] },
});
