/* Gong Cha, S Western Ave, Gardena, 5/4/2022, 18:18: measured in December 2026 in his two pictures of that minute, eleven seconds apart (EVIDENCE.md). Metres. He stood at x 0, z 0; heading 0 looks to the wall of
   roses (−z), which is south; the front of the shop, with the low sun in it, is on his right (+x, west), the counter on his left. The floor's tiles, taken as 24 inch ones, give the scale.
   NOT SEEN: the wall behind him, the front itself, and what is behind the counter but its white wall. */
export const EYE = 1.59, SOUTH = -5.09, NORTH = 0.62, FRONT = 1.25, EAST = -4.6;
export const TILE = { x: -0.306, z: -3.745 };
/** the front: its panes stand between uprights at these z; the wide ones either side of −2.05 are the door's. Read off the bars of shadow on the floor */
export const GLASS = { sill: 0.12, head: 3.05, z0: -4.80, z1: 0.42, ups: [[-2.62, 0.13], [-1.47, 0.11], [-0.88, 0.07]] };
export const SUN = [-1, -0.198, -0.025];                                              // due west, 11 degrees up: worked out for the minute, and the bars of shadow agree
export const ROSES = { x0: -2.19, x1: 0.40, y0: 0.17, y1: 2.76 };
export const COUNTER = { x: -2.02, h: 0.80, z1: -3.05, white: { x: -1.97, z0: -1.27, z1: 0.30, y0: 0.745, y1: 1.56 } };
export const BULK = { x: -1.84, z: -3.60, y: 3.07, top: 4.55, in: [-2.44, -2.80], r: 0.62 };       // the white box over the counter: its edges, underside, the edge of the hollow in it
export const DUCT = { x: -0.42, y: 3.85, z: -4.80, r: 0.21, low: 3.73 };
export const STOOLS = [[0.21, -4.55, 0], [0.21, -3.95, 0], [0.28, -3.26, 0], [0.07, -0.70, 12]];
export const PLAN = [{ x0: EAST, z0: SOUTH, x1: FRONT, z1: NORTH }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh đứng chụp', pose: [0, EYE, 0, 342, 5] },
  'ca-quan': { name: 'Cả quán', pose: [0.09, EYE, 0.23, 322, 1] },
  'tuong-hoa': { name: 'Tường hoa hồng', pose: [-0.75, EYE, -2.2, 352, 0] },
  'quay': { name: 'Quầy', pose: [-0.55, EYE, -2.35, 296, -6] },
};
