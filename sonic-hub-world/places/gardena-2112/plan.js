/* His room at 2112 W 157th St, Gardena, 30/3–29/12/2022: one room, solved in December 2026 from six of his photographs together
   (EVIDENCE.md, "The room, solved"). Nothing of the rest of the house is built.

   Metres, y up, the floor at 0. The place's axes are the ROOM's, not the world's (nothing is built outside for them to agree with): the window is
   in the wall at z = L, the piano stood along the wall at x = W, the closet's niche opens in the wall at z = 0. By the sun of 30/5/2022, 15:07 the window looks
   WEST (within some 15°): so +z here is the world's west, +x its south, and the sun's bearings are turned a quarter (place.js). */
export const W = 3.42, L = 3.66, H = 2.59, T = 0.14;
export const ROOM = {
  x0: 0, x1: W, z0: 0, z1: L,
  window: { x0: 0.75, x1: 2.61, y0: 1.38, y1: 2.23, mull: 1.70 },
  door: { z0: 0.29, z1: 1.13, y1: 2.03 },                               // in the piano's wall at the closet's end; hinges by the corner, opens in against the closet's wall
  niche: { x0: 0.68, x1: 1.52, z0: -1.94, rod: [2.20, -0.10], light: [1.06, -0.89], closet: { z0: -1.45, z1: -0.06, y1: 2.07, depth: 0.62 }, bath: { z0: -1.32, z1: -0.48, y1: 2.03 } },   // the niche to the closet (sliding mirrored doors on its x0 side) and the bathroom's door on its other side
  switch: [1.40, 1.27], outlets: { window: [1.66, 0.29], bed: [1.96, 0.38] }, smoke: [3.01, 0.31],
  fan: { x: 1.63, z: 1.925, span: 1.07 },
  /* the neighbouring house: a window about as high as his own opposite it. How far it stands is GUESSED (one picture shows it well) */
  across: { d: 3.5, window: [1.36, 2.66, 1.44, 2.30], mull: 2.0 },
};
/* the window's and the piano's walls, the niche: as rectangles for the plan on the place's card */
export const ROOMS = [{ x0: 0, z0: 0, x1: W, z1: L }, { x0: ROOM.niche.x0, z0: ROOM.niche.z0, x1: ROOM.niche.x1, z1: 0 }];
const E = 1.52;
export const VIEWS = {
  'cua': { name: 'Cửa phòng', pose: [2.94, E, 0.62, 218, -10] },
  'phong': { name: 'Cả phòng', pose: [1.02, E, 0.32, 160, -12] },
  'ban': { name: 'Bàn máy tính', pose: [1.95, E, 2.15, 135, -20] },
  'dan-piano': { name: 'Đàn piano', pose: [2.2, E, 1.35, 118, -24] },
  'giuong': { name: 'Giường', pose: [2.25, E, 1.7, 215, -24] },
  'tu': { name: 'Tủ quần áo', pose: [1.55, E, 1.9, 352, -12] },
};
