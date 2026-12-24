/* Where things lie round the school, and when: the ground under them, the trees, how high what stands there is for the city's
   light. Measured (data/EVIDENCE.md) on pictures from the air of nine days, 5 November 2002 to 3 December 2013, laid over one
   another by what lasts; on pictures round a point of October 2014 and April 2017; on his own of 2008 to 2012.

   The quarter's own frame: u along Phố Tôn Thất Thuyết, east; v across it, south; metres; nought at the south-west corner of
   the ground the school stands on (the map's). The roadways lie at v 13.6 – 20.8 and 30.6 – 38.4, the grass between them. */
import { dice } from './mason.js';

export const FRAME = { x: -2965.2, z: 2257.8, turn: 18.5 * Math.PI / 180, ground: -13.4 };
const co = Math.cos(FRAME.turn), si = Math.sin(FRAME.turn);
/** quarter → region and back; an outline [u, v, …] */
export const out = (u, v) => [FRAME.x + u * co + v * si, FRAME.z - u * si + v * co];
export const home = (x, z) => { const a = x - FRAME.x, b = z - FRAME.z; return [a * co - b * si, a * si + b * co]; };
export const ringOut = R => { const o = []; for (let i = 0; i < R.length; i += 2) o.push(...out(R[i], R[i + 1])); return o; };
export const rect = (u0, v0, u1, v1) => [u0, v0, u1, v0, u1, v1, u0, v1];

/* ── the days it was looked at from above; each stands for the time round it ── */
export const STAGES = [
  { id: '2008-10', from: '0000', what: 'ruộng và cỏ quanh trường, toà nhà bên cạnh đang xây' },
  { id: '2009-12', from: '2009-07', what: 'hai bộ đối diện đào móng, lô đất bên trái đào hố' },
  { id: '2010-07', from: '2010-05', what: 'khung nhà hai bộ lên dần' },
  { id: '2012-06', from: '2011-07', what: 'phố đã xong: các bộ, toà tháp cạnh trường' },
  { id: '2013-11', from: '2013-05', what: 'thêm toà tháp phía sau trường' },
  { id: '2014-10', from: '2014-01', what: 'trường sơn lại, chữ lớn trên mặt nhà' },
];
export const stageOf = day => { let s = STAGES[0]; for (const t of STAGES) if (day >= t.from) s = t; return s.id + (day >= '2008-09-01' && day <= '2008-10-15' ? '+' : ''); };
/** how far along the stages: 0 … 5 */
export const step = id => STAGES.findIndex(s => s.id === id.slice(0, 7));
/** the weeks his class came in: a cloth over the porch, coaches at the kerb, everybody in green (his pictures of that day; by the hub, September 2008) */
export const drill = id => id.endsWith('+');

/** all that is taken from the city: its houses, trees, poles go (outline, east then south) */
export const RING = [-128, -155, -35, -155, -35, -206, 140, -206, 140, -155, 206, -155, 232, -62, 400, -62, 400, 245, -45, 245, -45, 112, -170, 78, -170, 46, -238, 46, -238, -58, -128, -58];
/** the street itself, with its walks */
export const STREET = rect(-236, 7, 398, 46);
/** the pieces of green between the roadways: from, to */
export const MEDIANS = [[-222, -103], [-68, 177], [264, 372]], M0 = 20.8, M1 = 30.6;

/* ── the ground: a picture of 0.5 m a point, each point the kind that lies there (0: the city's own) ── */
export const KIND = { none: 0, earth: 1, grass: 2, scrub: 3, concrete: 4, sand: 5, paver: 6, hex: 7, rubble: 8, asphalt: 9, brick: 10, pale: 11 };
export const BOX = [-240, -206, 400, 246], STEP = 0.5;
const K = KIND;
/** what lies where on that day, one over the other */
function grounds(n) {
  const G = [], a = (k, ...R) => G.push([k, R.length === 4 ? rect(...R) : R]), late = n >= 3;
  a(K.scrub, ...RING);
  // north, from the west: the car house's yard, the lots, the school's, the next one's
  a(K.concrete, -238, -58, -122, 13.6); if (n === 1) a(K.earth, -122, -36, -90, 8); if (n >= 2) a(n === 2 ? K.sand : K.earth, -122, -36, -90, 8);
  a(n ? K.pale : K.earth, -122, 6, -38, 13.6); a(K.concrete, -128, -136, -54, -92); a(K.earth, -112, -128, -62, -100);
  if (n) a(K.earth, -72, -22, -38, 8); if (n >= 3) a(K.concrete, -92, -14, -36, 9);
  a(n === 0 ? K.earth : n < 3 ? K.earth : K.concrete, -42, -40, 0, 8); if (n === 0) a(K.concrete, -34, -34, -8, -4);
  a(K.concrete, 0, -64, 90, 2); a(n < 2 ? K.concrete : K.concrete, 68, 0, 90, 9);
  a(K.paver, 0, 0, 72, n >= 2 ? 13.6 : 10.2); if (n < 2) a(K.earth, 0, 10.2, 72, 13.6); a(n < 2 ? K.earth : K.paver, 72, 7, 166, 13.6);
  a(n === 0 ? K.earth : K.pale, 90, -62, 166, 7); if (n === 0) { a(K.rubble, 96, -8, 122, 4); a(K.sand, 140, -8, 158, 2); a(K.grass, 92, 7.5, 164, 9); }
  a(K.earth, 158, -155, 172, -155, 182, -70, 200, 8, 174, 8, 166, -62); if (n >= 1) a(K.earth, 166, -30, 206, 13.6);
  a(K.concrete, 206, -155, 216, -155, 240, -58, 240, 13.6, 226, 13.6, 226, -40);
  // the football ground, and the lots past it
  a(K.grass, 240, -60, 400, 8); if (n === 0) { a(K.earth, 252, -44, 300, -50, 330, -30, 396, -34, 396, 2, 262, 4); a(K.grass, 256, -36, 282, -14); }
  if (n === 1 || n === 2) { a(K.earth, 296, -46, 334, -4); a(K.sand, 241, -56, 297, -2); a(K.sand, 335, -54, 386, 2); } if (n === 3) { a(K.asphalt, 241, -58, 291, 10); a(K.sand, 336, -46, 386, 4); a(K.earth, 292, -40, 322, -26); } if (n > 3) { a(K.concrete, 241, -58, 292, 10); }
  a(n < 2 ? K.earth : K.paver, 240, 8, 400, 13.6);
  // behind the school
  if (n === 2) { a(K.sand, 30, -146, 100, -146, 96, -120, 34, -118); a(K.earth, 88, -98, 176, -62); } if (n >= 3) { a(K.concrete, 88, -100, 176, -62); a(K.earth, -46, -155, -36, -155, -28, -86, 32, -86, 32, -44, -46, -44); a(K.earth, 30, -140, 78, -96); if (n > 3) a(K.concrete, -30, -86, 32, -46); }
  a(K.concrete, -35, -206, 140, -157); if (n < 4) a(K.scrub, 104, -200, 140, -160);
  // south, from the west: the depot, the customs, the two ministries, the lots past the canal
  a(n ? K.paver : K.earth, -170, 38.4, -48, 46); a(K.asphalt, -170, 46, -46, 112); a(K.asphalt, -46, 44, 18, 245); a(n < 2 ? K.earth : K.paver, -48, 38.4, 20, 46);
  if (n === 0) { a(K.grass, 18, 38.4, 236, 192); a(K.scrub, 18, 70, 120, 192); a(K.scrub, 120, 130, 236, 192); }
  if (n === 1 || n === 2) { a(K.earth, 18, 38.4, 236, 192); if (n === 1) { a(K.pale, 35, 70, 94, 160); a(K.rubble, 48, 98, 88, 122); } else { a(K.sand, 130, 52, 206, 84); a(K.pale, 116, 184, 18, 192, 18, 186, 116, 178); } a(K.sand, 100, 44, 118, 190); }
  if (late) { a(K.paver, 18, 38.4, 236, 46); a(K.asphalt, 18, 44, 118, 176); a(K.brick, 18, 172, 110, 192); a(K.pale, 30, 41, 58, 47); a(K.pale, 74, 41, 100, 47); a(K.grass, 118, 46, 228, 192); a(K.pale, 134, 50, 180, 86); a(K.asphalt, 118, 88, 232, 97); a(K.asphalt, 216, 60, 224, 60, 236, 150, 226, 152, 214, 97); a(K.asphalt, 118, 146, 214, 154); a(K.concrete, 118, 158, 200, 192); }
  a(n < 2 ? K.grass : K.grass, 18, 192, 262, 245); a(K.scrub, 40, 200, 262, 245);
  a(K.scrub, 208, 38.4, 246, 38.4, 290, 245, 252, 245);
  if (n === 0) { a(K.grass, 244, 38.4, 400, 245); a(K.scrub, 300, 60, 400, 200); a(K.earth, 246, 38.4, 400, 42); }
  if (n === 1) { a(K.grass, 256, 38.4, 400, 245); a(K.sand, 256, 40, 392, 40, 396, 80, 372, 120, 300, 128, 262, 92); a(K.pale, 306, 50, 350, 98); a(K.earth, 278, 100, 358, 152); }
  if (n === 2) { a(K.grass, 262, 38.4, 400, 245); a(K.earth, 258, 38.4, 392, 38.4, 388, 130, 356, 160, 284, 156); a(K.sand, 340, 46, 392, 118); a(K.earth, 300, 158, 372, 208); }
  if (late) { a(K.earth, 250, 38.4, 400, 38.4, 400, 245, 300, 245); a(K.concrete, 272, 44, 346, 46, 350, 150, 292, 156); a(K.grass, 354, 60, 400, 200); a(K.earth, 246, 46, 262, 46, 300, 245, 284, 245); }
  return G;
}
/** that picture: bytes, 0.5 m a point, row after row from the north */
export function groundMap(id) {
  const w = Math.round((BOX[2] - BOX[0]) / STEP), h = Math.round((BOX[3] - BOX[1]) / STEP), a = new Uint8Array(w * h);
  const fill = (k, R) => { let v0 = 1e9, v1 = -1e9; for (let i = 1; i < R.length; i += 2) { v0 = Math.min(v0, R[i]); v1 = Math.max(v1, R[i]); } const n = R.length / 2; for (let r = Math.max(0, Math.floor((v0 - BOX[1]) / STEP)); r < Math.min(h, Math.ceil((v1 - BOX[1]) / STEP)); r++) { const y = BOX[1] + (r + 0.5) * STEP, X = []; for (let i = 0, j = n - 1; i < n; j = i++) { const p = R[2 * i + 1], q = R[2 * j + 1]; if ((p > y) !== (q > y)) X.push(R[2 * i] + (y - p) / (q - p) * (R[2 * j] - R[2 * i])); } X.sort((p, q) => p - q); for (let i = 0; i + 1 < X.length; i += 2) for (let c = Math.max(0, Math.ceil((X[i] - BOX[0]) / STEP - 0.5)); c <= Math.min(w - 1, Math.floor((X[i + 1] - BOX[0]) / STEP - 0.5)); c++) a[r * w + c] = k; } };
  for (const [k, R] of grounds(step(id))) fill(k, R);
  fill(0, rect(-240, 13.6, 400, 38.4)); for (const R of [[139, -206, 175, -206, 235, 13, 206, 13], [214, 40, 236, 40, 281, 245, 257, 245]]) canal(R, fill);               // (the roadways are laid by themselves; the water is the city's)
  return { a, w, h };
}
/** the canal: its water as the city has it, u at v (its middle, half its width) */
export const canalAt = v => (v < 13 ? 156.5 + (v + 270) * 0.2145 : 226.5 + (v - 42) * 0.2185);
function canal(R, fill) { const v0 = R[1] < 13 ? -206 : 40, v1 = R[1] < 13 ? 12.6 : 245, o = []; for (let v = v0; v <= v1; v += 6) o.push(canalAt(v) + 4.6, v); for (let v = v1; v >= v0; v -= 6) o.push(canalAt(v) - 4.6, v); fill(0, o); }

/* ── how high what stands there is: for the light ── */
const box = (u0, v0, u1, v1, h) => ({ ring: rect(u0 + 0.9, v0 + 0.9, u1 - 0.9, v1 - 0.9), h });                     // (a little within its walls: the light's net is of 2 m, and a wall is not to lie in its own dark)
export function solids(id) {
  const n = step(id), S = [box(4.6, -29, 66.6, 0, 13), box(32, -49, 66.6, -29, 15.5), box(5, -29, 60, -10, 16.5), box(60.4, -7, 66.6, 0, 16.8), box(78, -60, 89, -10, 3.4), box(100, -30, 112, -9, 34), box(147, -30, 159, -10, 34), box(112, -30, 147, -12.5, n ? 40 : 34), box(103, -28, 111, -11, 43), box(148, -28, 156, -12, 43), box(123, -54, 138, -30, 36),
    box(-220, -46, -187, 3, 22), box(-187, -50, -150, 2, 26), box(-154, 52, -69, 75, 16), box(-25, 66, 2, 84, 19), box(-32, 114, 13, 211, 9), box(76, -200, 100, -171, 32), box(-31, -194, 0, -170, n ? 34 : 18), box(36, -198, 67, -172, n ? 32 : 22)];
  if (n >= 1) S.push(box(7, -199, 24, -170, n === 1 ? 13 : 55)); if (n === 1) S.push(box(131, 100, 176, 146, 4)); if (n === 2) S.push(box(33, 84, 90, 118, 26), box(33, 118, 90, 160, 12), box(122, 98, 164, 146, 34), box(183, 104, 212, 133, 10), box(276, 54, 318, 90, 8));
  if (n >= 3) S.push(box(-28, -38, 0, -2, 60), box(31, 76, 89, 160, 17), box(34, 95, 79, 118, 68), box(122, 98, 162, 146, 56), box(182, 103, 212, 133, 14), box(276, 54, 318, 90, 30), box(284, 78, 336, 148, 15), box(114, -91, 148, -66, 34), box(-19, -84, 18, -57, n === 3 ? 14 : 66));
  if (n >= 4) S.push(box(40, -134, 59, -116, 34), box(311, 160, 348, 190, 24), box(104, -198, 134, -166, 10));
  return S.map(q => ({ ring: ringOut(q.ring), h: q.h }));
}

/* ── the trees: [u, v, kind (data/city/make/stands.py), height, a throw of the dice] ── */
export function trees(id) {
  const n = step(id), T = [], r = dice(77), put = (u, v, k, h) => T.push([u, v, k, h * (0.88 + 0.24 * r()), Math.floor(r() * 256)]), row = (u0, u1, v, gap, k, h, miss = 0.06, off = 0.35) => { for (let u = u0; u < u1; u += gap * (0.9 + 0.2 * r())) if (r() > miss) put(u + (r() - 0.5) * off, v + (r() - 0.5) * off, Array.isArray(k) ? k[Math.floor(r() * k.length)] : k, h); };
  const grown = [1, 1.12, 1.2, 1.5, 1.7, 1.85][n];
  // along the walks: hoa sữa north, the same and bằng lăng south; before the school they had been set earlier
  const old = [7.4, 7.8, 8.2, 9.2, 9.8, 10.2][n]; row(3, 28, 12.1, 5.6, 5, old, 0); row(37.5, 71, 12.1, 5.6, 5, old, 0); row(82, 168, 11.9, 6, 5, (n ? 3.6 : 2.9) * grown, 0.1); row(-232, -8, 12.1, 6, 5, 3.4 * grown, 0.12); row(242, 398, 12.1, 6, 5, 3.3 * grown, 0.1);
  row(-166, 212, 40.4, 6, n ? [5, 5, 3] : 3, (n ? 3.4 : 2.6) * grown, n ? 0.08 : 0.35); row(246, 398, 40.4, 6, 5, 3.2 * grown, n ? 0.1 : 0.7);
  // the school's own: young royal palms before it and up its lane
  for (let u = 6; u < 28; u += 7) put(u + 1, 10.2, 9, 5.2 * grown); for (let u = 40; u < 66; u += 7) put(u + 1, 10.2, 9, 5.2 * grown); for (const v of [-3.4, -8.8, -46, -52, -58.5]) put(70.2, v, 9, 6.2 * Math.min(1.45, grown)); for (let v = -17; v > -54; v -= 5.4) put(90.4, v, 9, 7.2 * Math.min(1.3, grown));
  if (n) row(92, 162, 4.2, 6, [3, 8], 3 + n * 0.5, 0.1); if (n >= 2) put(84.5, 6.5, 2, 7.5 + n * 0.5);
  // the canal's banks, all of the time
  for (let v = -152; v < 8; v += 5.2) { put(canalAt(v) - 8.5 - 2.5 * r(), v, [3, 10, 2][Math.floor(r() * 3)], 6.5); put(canalAt(v) + 9 + 2.5 * r(), v + 2, [10, 2, 1][Math.floor(r() * 3)], 7.5); if (r() < 0.6) put(canalAt(v) + 14 + 3 * r(), v, 3, 5.5); }
  for (let v = 50; v < 240; v += 5.4) { put(canalAt(v) - 8.5 - 2.5 * r(), v, [3, 10, 2][Math.floor(r() * 3)], 6.5); put(canalAt(v) + 9 + 3 * r(), v + 2, [10, 2, 1][Math.floor(r() * 3)], 7); }
  // the gardens gone wild: rows of what had been set there, closed up
  const wood = (R, gap, k, h, left = 1) => { let v0 = 1e9, v1 = -1e9, u0 = 1e9, u1 = -1e9; for (let i = 0; i < R.length; i += 2) { u0 = Math.min(u0, R[i]); u1 = Math.max(u1, R[i]); v0 = Math.min(v0, R[i + 1]); v1 = Math.max(v1, R[i + 1]); } for (let v = v0 + gap / 2; v < v1; v += gap) for (let u = u0 + gap * r(); u < u1; u += gap * 0.85) { const x = u + (r() - 0.5) * gap * 0.5, y = v + (r() - 0.5) * gap * 0.4; if (r() < left && inside(R, x, y) && !busy(n, x, y)) put(x, y, k[Math.floor(r() * k.length)], h); } };
  const low = [3, 10, 3, 2, 8];
  wood([-52, -152, 156, -152, 160, -66, 90, -64, -2, -44, -44, -40, -52, -60], 7.2, low, 4.6, n < 3 ? 0.95 : 0.7); wood([-126, -90, -54, -90, -46, -40, -124, -38], 7.6, low, 4.4, 0.75); if (n === 0) wood(rect(-124, -36, -46, 4), 7.6, low, 4.2, 0.7);
  if (n === 0) { wood(rect(20, 72, 128, 190), 8.4, low, 3.4, 0.62); wood(rect(128, 126, 212, 190), 8.4, low, 3.4, 0.6); wood(rect(20, 50, 208, 72), 12, low, 2.8, 0.4); wood(rect(262, 60, 398, 240), 11, low, 3.4, 0.5); }
  wood(rect(20, 196, 250, 244), 8.2, low, 4, 0.75); if (n && n < 4) wood(rect(292, 160, 398, 240), 11, low, 3.8, 0.5); if (n < 3) wood(rect(242, -60, 398, 6), 16, low, 3.6, n ? 0 : 0.35);
  if (n >= 3) { for (let u = 136; u <= 212; u += 9.5) put(u, 57, 9, 8 + n * 0.6); row(124, 212, 48.5, 7, [3, 8, 2], 4.6 * grown / 1.5, 0.1); row(22, 116, 48.5, 8, [3, 8], 3.8, 0.3); row(-24, 14, 48, 6.5, [2, 3, 9], 6.5, 0); }
  if (n < 3) row(-24, 14, 48, 7, [3, 9], 4.6, 0.1); row(-150, -72, 49, 9, [3, 2], 4.4 * Math.min(1.3, grown), 0.2);
  return T;
}
export const inside = (R, u, v) => { let c = false; for (let i = 0, n = R.length / 2, j = n - 1; i < n; j = i++) { const p = R[2 * i + 1], q = R[2 * j + 1]; if ((p > v) !== (q > v) && u < R[2 * i] + (v - p) / (q - p) * (R[2 * j] - R[2 * i])) c = !c; } return c; };
/** no wild tree there: a house, a yard, a site */
function busy(n, u, v) {
  const at = (u0, v0, u1, v1) => u > u0 && u < u1 && v > v0 && v < v1; if (Math.abs(u - canalAt(v)) < 13 || at(-2, -66, 92, 14) || at(-46, -42, 2, 14) || at(88, -64, 172, 14) || at(-130, -138, -52, -90)) return true;
  if (n >= 1 && at(-72, -26, -38, 10)) return true; if (n === 2 && (at(28, -148, 102, -116) || at(86, -100, 178, -60))) return true; if (n >= 3 && (at(-48, -156, -26, -40) || at(-32, -88, 34, -42) || at(28, -142, 80, -94) || at(86, -102, 180, -60) || at(-126, -38, -36, 12))) return true; return n >= 1 && at(276, 40, 400, 160);
}

/* ── the lamps on the grass between the roadways: two arms each ── */
export const LAMPS = MEDIANS.flatMap(([a, b]) => { const o = []; for (let u = a + 14; u < b - 6; u += 32) o.push(u); return o; }), LAMP_V = 25.7, LAMP_H = 10.2;
