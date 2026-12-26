/* Black Angus Steakhouse, 3405 W Carson St, Torrance, 28/5/2022, 17:59–19:00: measured in December 2026 in five of his nineteen pictures of the table (EVIDENCE.md). Metres. At 17:59 his telephone was at x 0, z 0, 13 cm
   over the table; heading 0 looks across the table into the room (−z), +x to his right. Scale: the salt cellar taken as 11.7 cm high; the glasses are then 15 cm, the plates 24, 28 and 33 cm long.
   NOT SEEN: what is behind him and at his sides. It is left dark (engine/eatery.js: darkness). */
export const EYE = [0.105, 1.15, 0.03];
export const TABLE = { x0: -0.42, x1: 0.50, z0: -1.04, z1: 0.06, h: 0.76, r: 0.09 };
/** his plate, the plate of bread behind it, salt and pepper, the two glasses */
export const PLATE = [0.116, -0.242], BREAD = [0.167, -0.455], SALT = [0.100, -0.576], PEPPER = [0.067, -0.622], GLASS = [[-0.050, -0.590], [0.318, -0.878]];
/** the room: the wall at its end, boards with three framed pictures under lamps; a dark beam across, small lamps under it; rows of benches */
export const ROOM = { far: -7.0, left: -5.2, right: 4.2, near: 1.0, H: 2.95, beam: [-4.75, -3.75, 2.45], pictures: [[0.35, 1.885, 0.54, 0.45], [1.185, 1.905, 0.66, 0.27], [1.96, 1.90, 0.55, 0.44]], wall: -0.43 };
export const LAMPS = [[0.82, -4.12], [0.89, -5.79], [0.37, -6.55], [1.90, -6.55], [-1.16, -5.9], [-1.56, -6.6], [2.12, -5.1], [3.18, -6.6]];
export const PLAN = [{ x0: ROOM.left, z0: ROOM.far, x1: ROOM.right, z1: ROOM.near }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [...EYE, 1, -30] },
  'dia-an': { name: 'Đĩa trước mặt', pose: [0.110, 1.08, -0.05, 2, -50] },
  'trong-quan': { name: 'Nhìn vào trong quán', pose: [0.02, 1.00, 0.0, 5, -9] },
};
