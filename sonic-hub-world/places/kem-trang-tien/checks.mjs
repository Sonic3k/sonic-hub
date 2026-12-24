// The ice-cream hall at 35 Tràng Tiền: from the kerb through the way in to the counter and back, its walls, its cards, what a frame costs.
// Run from the module's folder after a build: node places/kem-trang-tien/checks.mjs
import { inside } from '../../tools/inside.mjs';
await inside('kem-trang-tien', {
  tris: 1.6e5,
  ways: { all: [[[1.9, 1.52, -3.6], [[1.9, 1.0, 0], [1.9, 7.0, 0], [0.4, 12.0, 0], [0.4, 22.0, 0], [0.4, 12.0, 0], [1.9, 5.0, 0]]]] },
  walls: { all: [[[0.4, 1.52, 24.0], [0.4, 32.0], 3], [[1.0, 1.52, 5.0], [9.0, 5.0], 4]] },
});
