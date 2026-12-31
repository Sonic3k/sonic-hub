/* The long garden of the villa at Malibu. Metres in the garden's own frame: x to the right hand of one who looks up to the house, z down the garden, y up from its paths; its middle is 34.04494 N, 118.56522 W and its long axis
   runs 34.65° east of north, so heading 0 here is that way. Where things stand was measured in his pictures of 23/8/2015 (EVIDENCE.md); the shapes are made beforehand by data/*.py (the same numbers: data/plan.py). */
export const TURN = 34.65, WALK = 0.25, SOUTH = 0, PORCH = 1.24;
const B = 90.26 / 22, ZN = -45.6, ZS = ZN + 22 * B, X = 13.95, XW = 18.65, CROSS = [-26.95, -10.45, 10.2, 26.7];
export const BOUNDS = { x0: -19.2, x1: 19.2, z0: -49.6, z1: 51.0 };
/** the south walk's floor: level, but for the ramp that goes down eastwards along the terrace's railing */
const foot = (x, z) => (x > 5.55 && z > 49.59 ? SOUTH - Math.min(1, (x - 5.55) / 13.65) : SOUTH);
/** the floor under a point: the paths, the long walks a step over them, the house's porch over its stair, the south walk and its terrace, level with the paths; null where nobody may stand */
export const walk = (x, z) => {
  const a = Math.abs(x);
  if (z < -45.2) { if (a < 14.5) return PORCH; if (a < 15.0) return PORCH - (a - 14.5) / 0.5 * (PORCH - WALK); return a < XW - 0.1 ? WALK : null; }                       // the porch; the arches at its ends; the small halls behind the walks
  if (a < 1.18 && z < -43.2) return PORCH * Math.min(1, Math.max(0, (-43.2 - z) / 2.0));                                                                               // its stair
  if (a >= X) { if (a > (z < ZS + 0.22 ? XW - 0.1 : 19.1)) return null; return z < ZS + 0.22 ? WALK : z > ZS + 0.6 && z < 50.9 ? foot(x, z) : null; }                         // the long walks, a railing across their south ends; behind it the south walk's own ends
  if (z > ZS - 0.34) return z < 50.9 && (a < 0.88 || z > ZS + 0.34) ? foot(x, z) : null;                                                                              // the south walk, through the gap in its bench
  if (a > X - 0.62 && CROSS.some(c => Math.abs(z - c) < 0.9)) return WALK * (a - X + 0.62) / 0.62;                                                                      // two steps where a cross path meets a walk
  if ((a < 4.02 && z > -31.75 && z < 31.45) || (a < 2.62 && z > -33.7 && z < 33.4)) return null;                                                                        // the pool, dry as it is
  return z > -44.9 ? 0 : null;
};
const v = (name, x, z, h, p, o = {}) => ({ name, pose: [x, (o.y ?? 1.56) + (walk(x, z) ?? 0), z, h, p], ...(o.hour ? { hour: o.hour } : {}) });
/** where he stood (heading from the way up the garden, clockwise) */
export const VIEWS = {
  'dau-vuon': v('Đầu vườn', 0.3, -45.35, 180, -5),
  'ho-can': v('Hồ cạn', 6.35, -20.9, 336, 6),
  'gian-nho': v('Giàn nho', -6.4, -11.9, 0, 6),
  'loi-soi': v('Lối sỏi', -11.2, 8.7, 2, -5),
  'ghe-tron': v('Ghế tròn', 3.45, -37.1, 37, 0),
  'hanh-lang': v('Hành lang', -16.7, -31.5, 178, 1),
  'hien-nam': v('Hiên nam', -2.6, 47.0, 8, 4),
  'lan-can': v('Lan can', 3.2, 48.0, 186, 3),
};
/** how long his camera looked that morning, against IMG_0577 (its time × its sensitivity ÷ its aperture squared): [x, z, heading, pitch, how much more light]. Where he stood close to leaves and little sky was in the picture it opened up to five times as far.
    Off his pictures without the ones drawn near (over 60 mm) and those under the long walks' roofs. */
export const EYE = [[-3.6, -46.2, 175, -2, 1.0], [0.3, -46.0, 180, -6, 1.0], [0.5, -38.9, 84, -1, 1.98], [0.3, -35.2, 236, 4, 1.01], [3.5, -37.2, 35, -2, 1.58], [6.9, -23.3, 183, 15, 2.47], [7.1, -23.4, 184, 21, 2.47], [6.6, -20.9, 180, 32, 9.89], [4.3, -18.0, 236, 12, 1.01], [4.1, -18.5, 342, 10, 0.81], [7.0, -32.4, 29, 6, 2.47], [-5.7, -46.2, 198, -13, 2.47], [6.5, 50.8, 178, -1, 2.47], [2.3, 47.9, 356, 3, 1.98], [3.4, 47.7, 342, 5, 3.16], [3.5, 47.0, 344, 6, 1.98], [2.9, 45.1, 179, 6, 1.27], [3.5, 46.0, 181, 7, 1.27], [3.2, 47.1, 185, -4, 1.98], [-12.6, 9.4, 40, -4, 2.47], [-11.1, 9.0, 12, 0, 1.98], [-11.0, 9.9, 359, -6, 4.94]];
