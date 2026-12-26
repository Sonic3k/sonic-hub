/* Mo-Mo-Paradise, 21641 S Western Ave, Torrance, 21/8/2022: measured in December 2026 in two of his pictures (EVIDENCE.md). Two spots, each with what was seen from it: the seat at the table (11:43), the drinks' corner
   (11:33). Where the one lies from the other in the house no picture says: they are built apart, each in its own dark. Metres. At the table his telephone was at x 0, z 0, 29 cm over it; heading 0 looks along the
   table to its far end (−z), +x to his right. Scale: the cookers let into the table taken as 33 by 39 cm; in the corner the drink coolers as 41 cm wide.
   NOT SEEN: everything else. It is left dark (engine/eatery.js: darkness). */
export const EYE = [0, 1.04, 0], CORNER = [40, 0], EYE2 = [CORNER[0], 1.587, CORNER[1]];
export const TABLE = { x0: -0.853, x1: 0.066, z0: -1.50, z1: 0.62, h: 0.75 };
/** the walls round the table: planks up to a black rail, painted white over it; the bench stands along x = −1.5 */
export const WALLS = { left: -1.50, a: -1.46, step: -0.66, end: -2.24, right: 1.6, near: 1.4, rail: [1.27, 1.32], bench: 1.07, H: 2.75 };
export const HOBS = [{ x: -0.394, z: -0.205 }, { x: -0.378, z: -0.955 }], HOB = { w: 0.325, d: 0.386 };
/** the drinks' corner, from its own eye: the wall behind the counter, the wall on the right, the counter's front edge, the lit box hung over it */
export const NOOK = { back: -1.725, right: 1.631, left: -1.9, front: -0.735, counter: 0.91, box: { y0: 2.315, y1: 3.03, z: -1.233, beam: 2.497, bars: [-0.462, 0.226, 0.917, 1.611] }, H: 3.03, near: 1.2 };
export const PLAN = [{ x0: -1.5, z0: -2.24, x1: 1.6, z1: 1.4 }];
export const VIEWS = {
  'cua': { name: 'Bàn lẩu', pose: [...EYE, 322, -26] },
  'noi-lau': { name: 'Nồi lẩu', pose: [-0.12, 1.20, 0.16, 322, -42] },
  'quay-nuoc': { name: 'Quầy nước', pose: [...EYE2, 14, 1] },
};
