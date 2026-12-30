/* The forecourt of the temple on Orange Avenue, Long Beach. Metres east (x) and south (z) of 33.77821 N, 118.17644 W, up from the court (y). What stands where was measured in his pictures of 1/2/2022 (EVIDENCE.md);
   the shapes themselves are made beforehand by data/*.py. Here: where one may walk, and from where it is looked at. */
export const BOUNDS = { x0: -45, x1: 2.1, z0: -45, z1: 26.5 };
/** level ground: the court, the side yard, the car park, the pavement with its strip of trees; not over the kerb, not into the neighbours' */
export const walk = (x, z) => {
  if (x > -5.4 && x < 2.1 && z > -45 && z < 26.5) return x > -1.75 || (z > -28.3 && z < -8.0 + 3.2) ? 0 : null;       // the pavement; the strip before the fence where it is paved
  return x > -45 && x <= -5.4 && z > -28.3 && z < 7.5 ? 0 : null;
};
const E = 1.56, v = (name, x, z, h, p, o = {}) => ({ name, pose: [x, o.y ?? E, z, h, p], ...(o.hour ? { hour: o.hour } : {}) });
/** where he stood (heading from north, clockwise) */
export const VIEWS = {
  'ban-nen': v('Bàn nến', -8.62, -4.55, 350, -9),
  'truoc-dien': v('Trước chánh điện', -6.35, -8.75, 270, 4),
  'goc-bac': v('Góc bắc', -7.8, -11.75, 224, -1),
  'bo-de': v('Cây bồ đề', -8.55, -7.75, 128, 9),
  'san-ben': v('Sân bên', -16.6, 1.75, 178, -4),
  'cay-mai': v('Cây mai', -11.2, 2.7, 318, -3),
  'bai-xe': v('Bãi xe', -9.9, -11.55, 80, 5),
  'via-he': v('Vỉa hè Orange Ave', -.4, -9.6, 276, 3),
};
