/* The plan of the house behind the shop on Cầu Gỗ. Metres; x runs east, z away from the street, y up; its own north (−z)
   is 5° east of the compass's. The origin is the middle of the long room's front wall, inside, on the floor.

        phố Cầu Gỗ
     ═[gate]═╤═══════════ z −8.6
      passage│ the shop
             │ (not ours)         up the stair, to the right      up once more, to the right
     ┌───────┴──────────┐ z −2.8
     │  yard, open sky  │          ┌─ balcony ────────┐ z −1.1
     ╞══[four doors]════╡ z 0      ╞[gate]═══[window]═╡ z 0
     │                  │          │                  │
     │  the long room   │          │ the long bedroom │            ┌────[window]──────┐ z 5.2
     │                  │          │                  │            │ a small bedroom  │
     ├[ ]──(or stepped)─┤ z 8.07   ├──[ ]─────────────┤ z 8.07     ├──[ ]─────────────┤ z 8.07
     │  stair           │          │ its head │ stair │            │ its top  │ stair │
     │        ┌─────────┤ z 10.9   │        ┌─────────┤ z 10.9     │        ┌─────────┤ z 10.9
     │        │ washing │          │        │ closed  │            │        │ closed  │
     ├─[ ]────┴─────────┤ z 12.3   ├──[ ]───┴─────────┤ z 12.3     ├─[ ]────┴─────────┤ z 12.3
     │  dining room     │          │ grandmother's    │            │ the garden       │
     │                  │          │ room             │            │                  │
     └────[window]──────┘ z 17.5   └──────[window]────┘ z 17.6     └──────────────────┘ z 17.6
        (the long room's western wall is not straight: x −1.40 at the doors, −1.28 at its pilaster, −1.50 at the back)
                                    … and to the left               … and to the left                                       */
export const UP = 3.65, TOP = 6.65;                                              // the two floors above
/* the stair: nine steps east to a landing, three south along the wall to another, seven back west; the next storey six, three, seven (data/make/house_make.py: storey) */
const XM = 0.99, RA = 0.195, RM = 0.236, RB = 0.185, IN = 8.217, SIDE = 9.24, FIRST = 9.144, BACK = 9.95, OUT = 10.93, HEAD = XM - 6 * RB;      // (XM: the inner side of the steps along the wall; RA, RM, RB: how deep a step of each flight; IN, OUT: the well's north and south sides; SIDE, BACK: the open sides of the two long flights; FIRST: the lowest of the three between them; HEAD: where one steps out)
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
export const ROOMS = { passage: R(-1.505, -8.62, -0.53, -2.8), yard: R(-1.505, -2.8, 1.544, -0.2), long: R(-1.505, 0, 1.505, 8.07), stair: R(-1.505, 8.31, 1.505, 12.33), dining: R(-1.455, 12.57, 1.925, 17.49) };

/** how high above the floor it rises from he stands on a storey's stair at (x, z): its first flight of n steps, each `deep`; [r, m, b]: how high a step of each flight is; 0: beside the stair */
const steps = (x, z, n, deep, [r, m, b]) => {
  if (z <= IN || z >= OUT) return 0;
  if (x > XM) return n * r + (z < FIRST ? 0 : Math.min(3, 1 + Math.floor((z - FIRST) / RM))) * m;
  if (z < SIDE) return Math.max(0, n - 1 - Math.floor((XM - x) / deep)) * r;
  return z >= BACK && x > HEAD ? n * r + 3 * m + (1 + Math.floor((XM - x) / RB)) * b : 0;
};
const LOW = [1.68 / 9, 0.637 / 3, (UP - 2.317) / 7], NEXT = [1, 1, 1].map(() => (TOP - UP) / 16);
/** the height of what he stands on at (x, z) when his feet are at y: of what lies there, the highest he can step onto */
export function floor(x, z, y) {
  const at = [z < -2.8 ? -0.027 : z < -0.2 ? -0.054 : 0], a = steps(x, z, 9, RA, LOW), b = steps(x, z, 6, (XM - HEAD) / 5, NEXT);
  if (a) at.push(a);
  if (b) at.push(UP + b);
  const well = z > 8.1 && z < 12.5, door = (z > 8 && z <= 8.32) || (z >= 12.3 && z < 12.6);                                      // (the head of the stair and the way past it; the two doors in their walls)
  if ((z > -0.1 && z <= 8.1) || z >= 12.55 || (door && x > -1.1 && x < -0.03) || (well && x <= (z < OUT ? HEAD : 0.05))) at.push(UP);
  if ((z > 5.1 && z <= 8.1) || z >= 12.55 || (door && x > -1.1 && x < -0.08) || (well && x <= (z < OUT ? HEAD : 0.05))) at.push(TOP);
  return at.reduce((b, h) => (h <= y + 0.5 && h > b ? h : b), at[0]);
}
/** which room a spot is in, by the names the light's files use (on the stair a floor begins where his feet do, 60 cm short of his eyes; in the rooms, at the floor) */
export function room(x, y, z) {
  const well = z >= 8.2 && z < 12.45 ? 0.9 : 0.1;
  if (y > TOP + well) return z < 8.2 ? 'phong-nho' : z < 12.45 ? 'dau-thang-3' : 'san-vuon';
  if (y > UP + well) return z < -0.1 ? 'san' : z < 8.2 ? 'phong-dai' : z < 12.45 ? 'dau-thang' : 'phong-ba';
  return z < -2.8 ? 'loi-vao' : z < -0.1 ? 'san' : z < 3.66 ? 'truoc' : z < 8.2 ? 'sau' : z < 12.45 ? 'thang' : 'phong-an';
}
/** on the flight to the top floor the day from its roof comes nearer with every step: how open the eye is there lies between the two landings */
export const between = (x, y, z) => (z > 8.2 && z < 12.45 && y > UP + 1.75 && y < TOP + 1.2 ? ['dau-thang', 'dau-thang-3', Math.min(1, (y - UP - 1.75) / 1.9)] : null);
/* the parts of the house, by number, and which of them can be seen from each room: what cannot is not drawn.
   0 the passage · 1 the yard, the balcony · 2 the long room · 3 the stair · 4 the dining room · 5 the first landing · 6 the long bedroom · 7 the grandmother's room · 8 the top landing · 9 the small bedroom
   10 the garden and the roofs round it · 11 the well behind the dining room (−1: its far wall, which through the window one sees from the other end of the house, is always drawn) · 12 the half of the long room toward the doors, which from the head of the stair is out of sight
   13 what stands in the long bedroom below the sill of its window, out of sight from the yard · 14 what stands on the dining table, a hand high and fifteen metres off when one is in the yard
   15 · 16 of 12 and 2 what lies too far east and too low to be seen from the dining room: through the two doorways between them one looks along the western wall, and since 2009 over the wall under the stair as well */
export function part(x, z, y) {
  if (z < -2.82) return y < 3 ? 0 : 1; if (z < -0.1) return 1; if (z > 17.72 && y < 6.63) return z > 18.7 && y < 3.2 ? -1 : 11;
  if (x < -1.75 || x > (z > 12.4 ? 2.18 : 1.75) || z > 17.9) return 10; const level = y < 3.58 ? 0 : y < 6.55 ? 1 : 2;
  if (level === 0 && y > 0.752 && y < 1.1 && x > -0.70 && x < 0.18 && z > 14.8 && z < 16.6) return 14;
  if ((level > 0 && z > 8.2 && z < 11.1 && (z > 10.8 ? x > 0 : x > 1.49 || (z > 9.93 && z < 10.03 && y < 4.1 && x > -0.14))) || (level === 0 && z > 8.03 && z < 8.35)) return 3;      // (the walls round the well and the low wall of the last flight, of which one sees a hand's breadth from the doors; the wall under the stair)
  const east = y < 1 && x > -0.42 + 0.23 * (8.07 - z);
  return z < 8.2 ? [z < 5.2 ? (east ? 15 : 12) : east ? 16 : 2, y < UP + 1.25 ? 13 : 6, z < 5.05 ? 10 : 9][level] : z < 12.45 ? [3, 5, 8][level] : [4, 7, 10][level];
}
const SEES = {
  'loi-vao, ngoài': [0, 1, 2, 3, 4, 12, 15, 16], 'loi-vao': [0, 1, 2, 3, 4, 6, 12, 15, 16], 'san': [0, 1, 2, 3, 4, 6, 11, 12, 15, 16], 'truoc': [0, 1, 2, 3, 4, 11, 12, 14, 15, 16], 'sau': [0, 1, 2, 3, 4, 5, 8, 11, 12, 14, 15, 16], 'thang': [0, 1, 2, 3, 4, 5, 8, 11, 12, 14, 15, 16], 'thang, trên': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 15, 16], 'phong-an': [0, 1, 2, 3, 4, 5, 11, 12, 14],
  'dau-thang': [1, 2, 3, 5, 6, 7, 8, 10, 11, 13, 16], 'dau-thang, trên': [3, 5, 6, 7, 8, 9, 10, 11, 13], 'phong-dai': [1, 3, 5, 6, 7, 8, 10, 11, 13], 'phong-ba': [1, 2, 3, 5, 6, 7, 8, 10, 11, 13],
  'dau-thang-3': [1, 3, 5, 6, 7, 8, 9, 10, 11, 13], 'phong-nho': [1, 3, 5, 8, 9, 10, 11], 'san-vuon': [1, 3, 5, 8, 9, 10, 11],
};
/** where on the stair one's head is already over the next floor, and its doors come in sight; and the outer end of the passage, from under whose roof the kerb of the balcony hides all behind it */
export const sight = (x, y, z) => { const r = room(x, y, z); return (r === 'thang' && y > 2.75) || (r === 'dau-thang' && y > 5.65) ? r + ', trên' : r === 'loi-vao' && z < -4.5 ? 'loi-vao, ngoài' : r; };
export const seen = r => SEES[r] || SEES['san'];
/** where each room is entered when picked from the list: x, y, z, heading (0 = towards the street, 90 = east), pitch */
export const VIEWS = {
  'cua': { name: 'Lối vào', pose: [-1.02, 1.5, -7.95, 180, -3] },
  'san': { name: 'Sân trời', pose: [-0.95, 1.46, -2.5, 146, -4] },
  'phong-khach': { name: 'Phòng khách', pose: [0.66, 1.5, 0.6, 212, -11] },
  'cuoi-phong': { name: 'Cuối phòng nhìn ra', pose: [-1.0, 1.5, 7.7, 18, -6] },
  'cau-thang': { name: 'Cầu thang', pose: [-1.16, 1.5, 9.95, 66, 3] },
  'phong-an': { name: 'Phòng ăn', pose: [-0.755, 1.5, 13.02, 158, -10] },
  'phong-ba': { name: 'Tầng 2, phòng bà ngoại', pose: [1.375, UP + 1.5, 14.23, 238, -8] },
  'phong-dai': { name: 'Tầng 2, phòng ngủ dài', pose: [0.07, UP + 1.5, 6.55, 6, -13] },
  'san-vuon': { name: 'Tầng 3, sân vườn', pose: [-0.325, TOP + 1.5, 13.42, 160, -9] },
  'phong-nho': { name: 'Tầng 3, phòng ngủ nhỏ', pose: [-0.49, TOP + 1.5, 7.6, 26, -12] },
};
/** what answers a touch, in each phase: x, y, z, how near a tap has to come */
const ALL = { 'cua': [-1.02, 1.15, -8.45, 0.45], 'guong': [1.31, 1.45, 1.78, 0.45], 'thang': [-0.2, 0.95, 8.72, 0.4], 'ban-cong': [-0.8, UP + 1.0, 0.07, 0.45], 'ke-sach': [-1.075, UP + 1.25, 13.77, 0.45], 'ke-cham': [0.425, UP + 1.86, 12.84, 0.3], 'tu-den': [-1.1, UP + 1.3, 11.61, 0.45], 'san-vuon': [-0.375, TOP + 1.05, 15.8, 0.6], 'phong-nho': [0.98, TOP + 0.6, 6.55, 0.6] };
const EARLY = { 'san': [1.0, 0.9, -2.05, 0.5], 'phong-an': [-0.235, 0.85, 15.6, 0.5], 'phong-dai': [0.63, UP + 0.65, 1.05, 0.6], 'chieu': [0.0, UP + 0.1, 4.64, 0.6], 'phong-ba': [1.025, UP + 0.65, 15.97, 0.6] }, DESK = { 'ban-ong': [1.625, UP + 0.95, 14.37, 0.45] };
const SET = { 'ghe': [-1.12, 0.75, 2.15, 0.5], 'tranh': [1.45, 1.8, 5.9, 0.7], 'lich': [0.47, 1.6, 8.0, 0.35] };
const LATE = { 'ghe': [1.15, 0.75, 5.75, 0.5], 'tivi': [0.48, 1.05, 7.6, 0.4], 'san': [-0.3, 1.5, -2.4, 0.5], 'bep': [1.325, 1.05, 14.0, 0.5], 'phong-an': [-0.235, 0.85, 15.6, 0.5], 'phong-dai': [0.63, UP + 0.65, 1.05, 0.6], 'tivi-tren': [-0.655, UP + 0.92, 3.66, 0.45], 'tu-kinh': [-1.125, UP + 0.72, 15.27, 0.45], 'phong-ba': [0.425, UP + 0.65, 15.97, 0.6] };
export const DOTS = {
  a1995: { ...ALL, ...EARLY, ...DESK, 'sofa': [-0.9, 0.6, 1.75, 0.5], 'hoa': [-0.4, 1.2, 3.6, 0.45], 'ban-tho': [1.12, 1.35, 7.40, 0.45] },
  b1999: { ...ALL, ...EARLY, ...DESK, 'sofa': [-0.9, 0.6, 1.2, 0.5], 'ban-tho': [0.5, 1.25, 7.55, 0.45], 'ban-an': [0.39, 0.85, 5.6, 0.45], 'tranh': [1.45, 1.8, 5.9, 0.6], 'may-tinh': [-0.55, 1.19, 3.66, 0.4], 'cay-tet': [-1.12, 1.2, 3.42, 0.35] },
  c2004: { ...ALL, ...EARLY, ...SET, 'van-phong': [-0.75, 0.95, 4.7, 0.5] },
  d2008: { ...ALL, ...EARLY, ...SET, 'xe': [1.1, 0.85, 5.98, 0.45], 'quay': [-0.45, 1.24, 3.56, 0.4] },
  e2010: { ...ALL, ...LATE, 'ghe': [1.15, 0.75, 6.2, 0.5], 'xe': [-1.08, 0.85, 1.8, 0.45] },
  f2013: { ...ALL, ...LATE, 'xe': [-1.08, 0.85, 1.8, 0.45], 'cay-tet': [0.75, 1.6, 1.58, 0.4] },
  g2018: { ...ALL, ...LATE, 'xe': [-1.08, 0.85, 1.6, 0.45], 'san': [0.13, 0.55, -2.55, 0.5] },
};
