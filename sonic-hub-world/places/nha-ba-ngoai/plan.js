/* The plan of the house behind the shop on Cầu Gỗ. Metres; x runs east, z away from the street, y up; its own north (−z)
   is 5° east of the compass's. The origin is the middle of the long room's front wall, inside, on the floor.

        phố Cầu Gỗ
     ═[gate]═╤═══════════ z −9.6
      passage│ the shop
             │ (not ours)         up the stair, to the right      up once more, to the right
     ┌───────┴──────────┐ z −3.1
     │  yard, open sky  │          ┌─ balcony ────────┐ z −1.2
     ╞══[four doors]════╡ z 0      ╞[gate]═══[window]═╡ z 0
     │                  │          │                  │
     │  the long room   │          │ the long bedroom │            ┌────[window]──────┐ z 5
     │                  │          │                  │            │ a small bedroom  │
     ├[ ]──(or stepped)─┤ z 8.2    ├──[ ]─────────────┤ z 8.2      ├──[ ]─────────────┤ z 8.2
     │  stair           │          │ its head │ stair │            │ its top  │ stair │
     ├─[ ]──────────────┤ z 10.4   ├──[ ]─────────────┤ z 10.4     ├─[ ]──────────────┤ z 10.4
     │  kitchen         │          │ grandmother's    │            │ the garden       │
     └──────────────────┘ z 14.2   │ room             │            │                  │
                                   └──────[window]────┘ z 15.5     └──────────────────┘ z 15.5
                                    … and to the left               … and to the left                                       */
export const UP = 3.45, TOP = 6.47;                                              // the two floors above
/* the stair: seven steps east, four that wind round the post, six back west; the next storey six, four, six (data/make/house_make.py: the_stairs) */
const RISE = UP / 18, NEXT = (TOP - UP) / 17, RUN = 0.235, S0 = -0.52, LX = S0 + 7 * RUN, HEAD = LX - 6 * RUN, POST = 9.335;
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
export const ROOMS = { passage: R(-1.9, -9.6, -0.82, -3.1), yard: R(-1.9, -3.1, 1.9, -0.2), long: R(-1.68, 0, 1.68, 8.2), stair: R(-1.68, 8.4, 1.68, 10.3), kitchen: R(-1.68, 10.5, 1.68, 14.2) };

/** the height of what he stands on at (x, z) when his feet are at y: of what lies there, the highest he can step onto */
export function floor(x, z, y) {
  const at = [z < -3.1 ? -0.03 : z < -0.2 ? -0.06 : 0], wind = Math.min(3, Math.max(0, Math.floor(Math.atan2(x - LX, POST - z) / (Math.PI / 4))));      // (wind: which of the four at the turn)
  if (z > 8.42 && z < POST) {
    if (x > S0) at.push(x > LX ? (8 + wind) * RISE : (Math.floor((x - S0) / RUN) + 1) * RISE);
    if (x > HEAD) at.push(UP + (x > LX ? 7 + wind : Math.floor((x - HEAD) / RUN) + 1) * NEXT);
  }
  if (z >= POST && z < 10.3 && x > HEAD) { const n = Math.floor((LX - x) / RUN); at.push((x > LX ? 8 + wind : 12 + n) * RISE, UP + (x > LX ? 7 + wind : 11 + n) * NEXT); }
  const door = z > 8.1 && z <= 8.42 ? x > -1.1 && x < -0.2 : z >= 10.3 && z < 10.6 && x < -0.2, head = x <= HEAD && z > 8.1 && z < 10.6;
  if (head || door || (z > -0.1 && z <= 8.3) || z >= 10.5) at.push(UP);
  if (head || door || (z > 4.9 && z <= 8.3) || z >= 10.5) at.push(TOP);
  return at.reduce((b, h) => (h <= y + 0.5 && h > b ? h : b), at[0]);
}
/** which room a spot is in, by the names the light's files use (on the stair a floor begins where his feet do, 60 cm short of his eyes; in the rooms, at the floor) */
export function room(x, y, z) {
  const well = z >= 8.3 && z < 10.42 ? 0.9 : 0.1;
  if (y > TOP + well) return z < 8.3 ? 'phong-nho' : z < 10.42 ? 'dau-thang-3' : 'san-vuon';
  if (y > UP + well) return z < -0.1 ? 'san' : z < 8.3 ? 'phong-dai' : z < 10.42 ? 'dau-thang' : 'phong-ba';
  return z < -3.1 ? 'loi-vao' : z < -0.1 ? 'san' : z < 3.85 ? 'truoc' : z < 8.3 ? 'sau' : z < 10.4 ? 'thang' : 'bep';
}
/** on the flight to the top floor the day from its roof comes nearer with every step: how open the eye is there lies between the two landings */
export const between = (x, y, z) => (z > 8.3 && z < 10.42 && y > UP + 1.75 && y < TOP + 1.2 ? ['dau-thang', 'dau-thang-3', Math.min(1, (y - UP - 1.75) / 1.9)] : null);
/* the parts of the house, by number, and which of them can be seen from each room: what cannot is not drawn.
   0 the passage · 1 the yard, the balcony · 2 the long room · 3 the stair · 4 the kitchen · 5 the first landing · 6 the long bedroom · 7 the grandmother's room · 8 the top landing · 9 the small bedroom
   10 the garden and the roofs round it · 11 the well behind the kitchen */
export function part(x, z, y) {
  if (z < -3.12) return y < 3 ? 0 : 1; if (z < -0.1) return 1; if (z > 14.3 && y < 6.44 && (z > 15.55 || y < 3)) return 11;
  if (Math.abs(x) > 1.83 || z > 15.75) return 10; const level = y < 3.38 ? 0 : y < 6.36 ? 1 : 2;
  return z < 8.3 ? [2, 6, z < 4.8 ? 10 : 9][level] : z < 10.42 ? [3, 5, 8][level] : [4, 7, 10][level];
}
const SEES = {
  'loi-vao': [0, 1, 2, 3, 4, 6], 'san': [0, 1, 2, 3, 4, 6], 'truoc': [0, 1, 2, 3, 4, 5, 11], 'sau': [0, 1, 2, 3, 4, 5, 11], 'thang': [0, 1, 2, 3, 4, 5, 8, 11], 'thang, trên': [0, 1, 2, 3, 4, 5, 6, 7, 8, 11], 'bep': [0, 1, 2, 3, 4, 5, 11],
  'dau-thang': [1, 2, 3, 5, 6, 7, 8, 10, 11], 'dau-thang, trên': [3, 5, 6, 7, 8, 9, 10, 11], 'phong-dai': [1, 3, 5, 6, 7, 8, 10, 11], 'phong-ba': [1, 3, 5, 6, 7, 8, 10, 11],
  'dau-thang-3': [1, 3, 5, 6, 7, 8, 9, 10, 11], 'phong-nho': [1, 5, 8, 9, 10, 11], 'san-vuon': [1, 5, 8, 9, 10, 11],
};
/** where on the stair one's head is already over the next floor, and its doors come in sight */
export const sight = (x, y, z) => { const r = room(x, y, z); return (r === 'thang' && y > 2.8) || (r === 'dau-thang' && y > 5.7) ? r + ', trên' : r; };
export const seen = r => SEES[r] || SEES['san'];
/** where each room is entered when picked from the list: x, y, z, heading (0 = towards the street, 90 = east), pitch */
export const VIEWS = {
  'cua': { name: 'Lối vào', pose: [-1.36, 1.5, -8.9, 180, -3] },
  'san': { name: 'Sân trời', pose: [-1.3, 1.46, -2.72, 140, -4] },
  'phong-khach': { name: 'Phòng khách', pose: [0.38, 1.5, 1.32, 186, -7] },
  'cuoi-phong': { name: 'Cuối phòng nhìn ra', pose: [-1.1, 1.5, 7.95, 18, -6] },
  'cau-thang': { name: 'Cầu thang', pose: [-1.18, 1.5, 9.2, 80, 2] },
  'bep': { name: 'Bếp', pose: [-0.72, 1.5, 11.12, 148, -12] },
  'phong-ba': { name: 'Tầng 2, phòng bà ngoại', pose: [1.15, UP + 1.5, 12.16, 238, -8] },
  'phong-dai': { name: 'Tầng 2, phòng ngủ dài', pose: [0.08, UP + 1.5, 7.3, 6, -13] },
  'san-vuon': { name: 'Tầng 3, sân vườn', pose: [-0.55, TOP + 1.5, 11.35, 160, -9] },
  'phong-nho': { name: 'Tầng 3, phòng ngủ nhỏ', pose: [-0.55, TOP + 1.5, 7.75, 26, -12] },
};
/** what answers a touch, in each phase: x, y, z, how near a tap has to come */
const ALL = { 'cua': [-1.36, 1.15, -9.45, 0.45], 'guong': [1.5, 1.7, 1.82, 0.45], 'thang': [-0.3, 0.75, 8.85, 0.4], 'ban-cong': [-0.9, UP + 1.0, -0.12, 0.45], 'ke-sach': [-1.3, UP + 1.25, 11.7, 0.45], 'dong-ho': [0.27, UP + 1.96, 10.62, 0.3], 'tu-den': [-1.12, UP + 1.3, 9.6, 0.45], 'san-vuon': [-0.7, TOP + 0.95, 14.7, 0.6], 'phong-nho': [1.1, TOP + 0.6, 6.5, 0.6] };
const EARLY = { 'san': [1.4, 0.8, -2.6, 0.5], 'bep': [0.9, 1.0, 10.8, 0.5], 'phong-dai': [0.7, UP + 0.65, 1.2, 0.6], 'chieu': [0.0, UP + 0.1, 5.2, 0.6], 'phong-ba': [0.8, UP + 0.65, 13.9, 0.6] }, SOFA = { 'sofa': [-1.2, 0.75, 1.9, 0.5] }, LICH = { 'lich': [0.3, 1.9, 8.18, 0.35] }, DESK = { 'ban-ong': [1.4, UP + 0.95, 12.3, 0.45] };
const LATE = { 'ghe': [1.25, 0.75, 5.35, 0.5], 'tivi': [0.52, 0.92, 7.86, 0.4], 'san': [-0.36, 1.5, -2.6, 0.5], 'bep': [1.35, 1.1, 11.6, 0.5], 'ban-an': [-0.58, 0.85, 12.6, 0.45], 'xe': [-1.2, 0.85, 1.25, 0.45], 'phong-dai': [0.7, UP + 0.65, 1.2, 0.6], 'tivi-tren': [-0.78, UP + 0.92, 4.05, 0.45], 'tu-kinh': [-1.35, UP + 0.72, 13.2, 0.45], 'phong-ba': [0.2, UP + 0.65, 13.9, 0.6] };
export const DOTS = {
  a1995: { ...ALL, ...EARLY, ...SOFA, ...DESK, 'ban-tho': [1.02, 1.5, 7.95, 0.45], 'ban-an': [0.35, 0.8, 5.75, 0.45], 'cay-tet': [-1.34, 0.95, 3.32, 0.4] },
  b1999: { ...ALL, ...EARLY, ...SOFA, ...DESK, 'ban-tho': [0.6, 1.2, 7.72, 0.45], 'ban-an': [0.15, 0.8, 6.5, 0.45], 'tranh': [1.6, 1.8, 6.6, 0.6], 'may-tinh': [-1.3, 1.0, 4.92, 0.4], 'xe': [1.22, 0.85, 4.98, 0.45], 'cay-tet': [-1.36, 1.2, 3.3, 0.4] },
  c2004: { ...ALL, ...EARLY, ...LICH, 'van-phong': [-1.15, 1.0, 1.42, 0.45], 'tranh': [1.6, 1.8, 5.9, 0.7] },
  d2008: { ...ALL, ...EARLY, ...LICH, 'ghe': [-1.2, 0.75, 2.28, 0.5], 'tranh': [1.6, 1.9, 6.1, 0.7], 'xe': [1.2, 0.85, 6.05, 0.45], 'quay': [-1.45, 1.2, 3.9, 0.35] },
  e2010: { ...ALL, ...LATE },
  f2013: { ...ALL, ...LATE, 'ghe': [0.62, 0.75, 4.2, 0.5], 'cay-tet': [1.24, 1.35, 0.98, 0.4] },
  g2018: { ...ALL, ...LATE, 'san': [0.14, 0.6, -2.7, 0.5], 'cay-tet': [1.28, 0.95, 2.86, 0.4] },
};
