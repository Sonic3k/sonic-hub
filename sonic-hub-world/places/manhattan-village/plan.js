/* The hall of a shopping mall on 18/9/2022, 15:36–15:38: solved in December 2026 from five of his seven pictures at once (EVIDENCE.md, "The hall, solved"). Metres. x runs across to his right,
   z back from where he stood for his first picture (he looks down the hall, towards −z), y up from the floor. The hall is taken as straight. */
const E = 1.52;
/** the beams under the ceiling: number k stands at z0 − d·k, its underside at y (solved: one every 2.005 m all the way) */
export const BEAM = { z0: -15.26, d: 2.005, y: 5.73, h: 0.30, w: 0.16, first: -8, last: 29 };
export const beamZ = k => BEAM.z0 - BEAM.d * k;
export const CEIL = BEAM.y + BEAM.h;
/** the skylights: from which beam each begins (solved: every four beams, the last after three); each is as long as two bays */
export const SKY = { at: [-8, -4, 0, 4, 8, 12, 16, 20, 23], x0: -0.45, x1: 3.70, len: 3.72 };
export const W = { L: -3.3, R: 6.1, R2: 6.4 };                      // the two sides; the right one a hand's breadth further out at the far end
export const END = { back: 1.3, far: -75 };                        // the plain wall behind him (a GUESS: nothing looks that way) and the dark front that shuts the hall
export const WALK = { x0: -2.9, x1: 5.95, z0: -56, z1: 0.7 };      // (he walks as far as he stood, and a few steps more)
export const FLOOR = { tile: 0.53, xl: -2.75, xr: 5.55, boards: [[0.9 + 0.4, -4.3], [-15.7, -20.4], [-44, -53]] };   // the zones of wooden boards; tiles between them (where the third begins is a GUESS)
export const PLAN = [{ x0: W.L, z0: END.far, x1: W.R2, z1: END.back }];
export const VIEWS = {
  'cua': { name: '15:36', pose: [3.02, E, 0, -9.6 + 360, 3.7] },
  'cho-2': { name: '15:37', pose: [0, E, -10.4, 0.1, 0.9] },
  'cho-3': { name: '15:38', pose: [4.95, E, -45.8, -10 + 360, 4] },
};
