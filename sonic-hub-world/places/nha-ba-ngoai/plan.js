/* The plan of the house behind the shop on Cầu Gỗ. Metres; x runs east, z away from the street, y up; its own north (−z)
   is 5° east of the compass's. The origin is the middle of the long room's front wall, inside, on the floor.

        phố Cầu Gỗ
     ═[gate]═╤═══════════ z −9.6
      passage│ the shop
             │ (not ours)
     ┌───────┴──────────┐ z −3.1
     │  yard, open sky  │
     ╞══[four doors]════╡ z 0
     │                  │
     │  the long room   │
     │                  │
     ├[ ]──(or stepped)─┤ z 8.2
     │  stair           │
     ├─[ ]──────────────┤ z 10.4
     │  kitchen         │
     └──────────────────┘ z 14.2
   Upstairs: a room that looks down on the yard, another behind a partition, the head of the stair, and past it the terrace
   on the kitchen's roof.                                                                                                   */
export const UP = 3.45;                                                          // the upper floor
const RISE = UP / 18, RUN = 0.235, S0 = -0.52, LX = S0 + 7 * RUN, TOP = LX - 9 * RUN;      // the stair: seven steps east, a landing, nine back west (data/make/house_make.py: the_stairs)
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
export const ROOMS = { passage: R(-1.9, -9.6, -0.82, -3.1), yard: R(-1.9, -3.1, 1.9, -0.2), long: R(-1.68, 0, 1.68, 8.2), stair: R(-1.68, 8.4, 1.68, 10.3), kitchen: R(-1.68, 10.5, 1.68, 14.2) };

/** the height of what he stands on at (x, z) when his feet are at y: of what lies there, the highest he can step onto */
export function floor(x, z, y) {
  const at = [z < -3.1 ? -0.03 : z < -0.2 ? -0.06 : 0];
  if (z > 8.42 && z < 9.335 && x > S0) at.push(x > LX ? 8 * RISE : (Math.floor((x - S0) / RUN) + 1) * RISE);
  if (z >= 9.335 && z < 10.3 && x > TOP) at.push(x > LX ? 8 * RISE : (9 + Math.floor((LX - x) / RUN)) * RISE);
  if ((x <= TOP && z > 8.1 && z < 10.3) || (z > -0.1 && z <= 8.42) || (x < -0.6 && z >= 10.3 && z < 10.6) || z >= 10.5) at.push(UP);
  return at.reduce((b, h) => (h <= y + 0.5 && h > b ? h : b), at[0]);
}
/** which room a spot is in, by the names the light's files use */
export function room(x, y, z) {
  if (y > UP + 0.9) return z < -0.1 ? 'san' : z < 4.55 ? 'gac-truoc' : z < 8.3 ? 'gac-sau' : z < 10.42 ? 'dau-thang' : 'san-thuong';
  return z < -3.1 ? 'loi-vao' : z < -0.1 ? 'san' : z < 3.85 ? 'truoc' : z < 8.3 ? 'sau' : z < 10.4 ? 'thang' : 'bep';
}
/** where each room is entered when picked from the list: x, y, z, heading (0 = towards the street, 90 = east), pitch */
export const VIEWS = {
  'cua': { name: 'Lối vào', pose: [-1.36, 1.5, -8.9, 180, -3] },
  'san': { name: 'Sân trời', pose: [-1.3, 1.46, -2.72, 140, -4] },
  'phong-khach': { name: 'Phòng khách', pose: [0.38, 1.5, 1.32, 186, -7] },
  'cuoi-phong': { name: 'Cuối phòng nhìn ra', pose: [-1.1, 1.5, 7.95, 18, -6] },
  'cau-thang': { name: 'Cầu thang', pose: [-1.18, 1.5, 9.2, 80, 2] },
  'bep': { name: 'Bếp', pose: [-0.72, 1.5, 11.12, 148, -12] },
  'gac-sau': { name: 'Tầng trên, phòng sau', pose: [-0.35, UP + 1.5, 7.9, 2, -9] },
  'gac-truoc': { name: 'Tầng trên, phòng trước', pose: [-1.15, UP + 1.5, 3.95, 38, -13] },
  'san-thuong': { name: 'Sân thượng', pose: [-0.55, UP + 1.5, 10.95, 158, -9] },
};
/** what answers a touch, in each phase: x, y, z, how near a tap has to come */
const ALL = { 'cua': [-1.36, 1.15, -9.45, 0.45], 'guong': [1.5, 1.7, 1.82, 0.45], 'thang': [-0.3, 0.75, 8.85, 0.4], 'giuong': [-0.9, UP + 0.65, 1.7, 0.6], 'ke-sach': [-1.02, UP + 1.25, 4.92, 0.45], 'dong-ho': [1.34, UP + 1.96, 4.74, 0.3], 'san-thuong': [-0.7, UP + 0.95, 13.4, 0.6] };
const EARLY = { 'san': [1.4, 0.8, -2.6, 0.5], 'bep': [0.9, 1.0, 10.8, 0.5], 'tu-ao': [0.3, UP + 1.2, 3.42, 0.45], 'guong-nho': [-1.45, UP + 1.2, 3.02, 0.35] }, SOFA = { 'sofa': [-1.2, 0.75, 1.9, 0.5] }, LICH = { 'lich': [0.3, 1.9, 8.18, 0.35] };
const LATE = { 'ghe': [1.25, 0.75, 5.35, 0.5], 'tivi': [0.52, 0.92, 7.86, 0.4], 'san': [-0.36, 1.5, -2.6, 0.5], 'bep': [1.35, 1.1, 11.6, 0.5], 'ban-an': [-0.58, 0.85, 12.6, 0.45], 'xe': [-1.2, 0.85, 1.25, 0.45], 'tu-kinh': [1.4, UP + 0.72, 2.3, 0.45] };
export const DOTS = {
  a1995: { ...ALL, ...EARLY, ...SOFA, 'ban-tho': [1.02, 1.5, 7.95, 0.45], 'ban-an': [0.35, 0.8, 5.75, 0.45], 'cay-tet': [-1.34, 0.95, 3.32, 0.4] },
  b1999: { ...ALL, ...EARLY, ...SOFA, 'ban-tho': [0.6, 1.2, 7.72, 0.45], 'ban-an': [0.15, 0.8, 6.5, 0.45], 'tranh': [1.6, 1.8, 6.6, 0.6], 'may-tinh': [-1.3, 1.0, 4.92, 0.4], 'xe': [1.22, 0.85, 4.98, 0.45], 'cay-tet': [-1.36, 1.2, 3.3, 0.4] },
  c2004: { ...ALL, ...EARLY, ...LICH, 'van-phong': [-1.15, 1.0, 1.42, 0.45], 'tranh': [1.6, 1.8, 5.9, 0.7] },
  d2008: { ...ALL, ...EARLY, ...LICH, 'ghe': [-1.2, 0.75, 2.28, 0.5], 'tranh': [1.6, 1.9, 6.1, 0.7], 'xe': [1.2, 0.85, 6.05, 0.45], 'quay': [-1.45, 1.2, 3.9, 0.35] },
  e2010: { ...ALL, ...LATE },
  f2013: { ...ALL, ...LATE, 'ghe': [0.62, 0.75, 4.2, 0.5], 'cay-tet': [1.24, 1.35, 0.98, 0.4] },
  g2018: { ...ALL, ...LATE, 'san': [0.14, 0.6, -2.7, 0.5], 'cay-tet': [1.28, 0.95, 2.86, 0.4] },
};
