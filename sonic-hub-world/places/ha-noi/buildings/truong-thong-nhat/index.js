/* Trường THCS Thống Nhất, 42 ngõ 210 Đội Cấn: the school he went to from 2001 to 2005, and what it was rebuilt to afterwards. A plot that lays its own ground: the yard under its trees,
   the two-storey house with the stage before it, two rows of class-rooms, the wall along the lane with the gate.

   What rests on what is told in data/thong-nhat/README.md, in short: where things stand comes from pictures from the air (2000 to 2017) laid over the map, how they look from his seven class
   pictures of 2002 to 2005 and, for the later school, from the lane in 2018. The gate of his years, the insides of the class-rooms and the day the old rows went are guesses.
   No pupil is here, by face or by name.

   Its shapes, their light and its walk net are made beforehand in the school's own axes (data/thong-nhat/make): metres east (u) and south (v) of the north-west corner of the two-storey
   house, turned 24.3° against the region's. */
import { DOTS, card, embassyCard } from './cards.js';

const AT = [339.7, -160.9], TURN = 24.3 * Math.PI / 180, C = Math.cos(TURN), S = Math.sin(TURN), GROUND = -13.4, NEW = '2006-07';
/** metres on the school's axes → the region, and back */
const place = (u, v) => [AT[0] + u * C + v * S, AT[1] - u * S + v * C], axes = (x, z) => { const a = x - AT[0], b = z - AT[1]; return [a * C - b * S, a * S + b * C]; };
const ring = (...p) => p.flatMap(([u, v]) => place(u, v)), box = (u0, v0, u1, v1) => ring([u0, v0], [u1, v0], [u1, v1], [u0, v1]);

/* the trees on its ground: metres on its axes, what it is (engine/city/work.js: CROWN), how high. Which stood where is from the air; the kinds by their crowns and by his pictures */
const [XA_CU, BANG, BANG_LANG, PHUONG, SAO_DEN, MUONG, DA, NHAN] = [0, 2, 3, 4, 6, 10, 11, 16];
const trees = l => l.map(([u, v, kind, h], i) => { const [x, z] = place(u, v), d = Math.sin((i + 1) * 127.1 + kind * 31.7) * 43758.5453; return [+x.toFixed(2), +z.toFixed(2), kind, h, +(d - Math.floor(d)).toFixed(3)]; });
const EAST = [[17.35, 8.2, DA, 14], [17.75, -9.7, MUONG, 12]];                                             // (over the wall and the lane)
const OLD = trees([[-2.6, 1, BANG_LANG, 6.2], [-3, 3.6, BANG_LANG, 5.6], [-3.1, 10, BANG_LANG, 6], [-2.7, 12.4, PHUONG, 7.4], [-21.6, -6.4, BANG_LANG, 6.8], [-15.4, -5.9, PHUONG, 6.6], [-9, -6.3, BANG_LANG, 7], [-1.4, -5.2, BANG_LANG, 6.4], [6.4, -6.2, PHUONG, 7.6],
  [-24.2, 2.6, SAO_DEN, 15.5], [-23.2, 12.6, XA_CU, 14], [-25.4, 20.2, XA_CU, 13], [-14.6, 21.6, PHUONG, 8.6], [-6.4, 21.8, BANG, 8.2], [3.2, 20.6, PHUONG, 9.4], [10.4, 17.2, XA_CU, 13.5], [-31, -12, XA_CU, 14.5], [-38.2, -12.6, XA_CU, 13], [-46.6, -11.8, MUONG, 11], [-43.2, -6.2, MUONG, 12],
  [-49.2, -2.4, XA_CU, 13], [-48.6, 7.2, XA_CU, 14], [-49.4, 16.6, MUONG, 11.5], [-48.8, 26.2, XA_CU, 13.5], [-49, 36, BANG, 9], [-33.6, -4.2, XA_CU, 15], [-40.6, 1.6, XA_CU, 14], [-32.4, 6.8, MUONG, 11.5], [-42.8, 10.2, XA_CU, 15], [-34.8, 15.6, XA_CU, 13.5], [-41.4, 20.4, MUONG, 12], [-32.6, 23.2, BANG, 9],
  [-42.6, 29.4, XA_CU, 14], [-30.4, 37.2, BANG, 9], [-19.6, 37.6, NHAN, 8], [14.6, 28.6, NHAN, 8], ...EAST]);
const LATER = trees([[-2.8, 1.2, BANG_LANG, 7.4], [-3, 12, BANG, 9], [-9.2, 13.4, BANG_LANG, 5.4], [-19.1, 17.6, BANG_LANG, 5.8], [3.4, 20, PHUONG, 9.8], [10.6, 17.4, XA_CU, 14.5], [14.6, 28.6, NHAN, 9], [-26, 1.4, XA_CU, 15], [-25.4, 12.6, XA_CU, 15.5], [-27.6, 21, XA_CU, 14], [-38.2, -3.2, XA_CU, 14.5], [-46.8, -9.6, MUONG, 12],
  [-49.2, -1.4, XA_CU, 14], [-48.6, 8.2, XA_CU, 15], [-49.4, 17.6, MUONG, 12.5], [-48.8, 27.2, XA_CU, 14.5], [-33.6, 4.6, XA_CU, 16], [-41.6, 5.2, MUONG, 12.5], [-34.4, 13.2, XA_CU, 15], [-42.8, 13.4, XA_CU, 16], [-40.4, 21.8, MUONG, 13], [-33, 23.4, BANG, 10], [-42.6, 29.4, XA_CU, 15], [-41, 36.4, XA_CU, 14], ...EAST]);
/* how high what stands on it is, for the light on the lane and the houses round it */
const mass = (...l) => l.map(([h, ...q]) => ({ ring: box(...q), h })), LOW = mass([3.5, -26, -16.4, 10, -8.6], [3.5, -36, 25.6, 7.2, 33.4], [7.6, 0, 0, 12.2, 12.8], [2.75, 13.7, -3.4, 16.6, -0.2]), TALL = mass([12, -42.9, -16.4, 14.4, -6.6], [8.4, -36.8, 25.3, -7.4, 40.1], [9.2, 0, 0, 12.2, 12.8], [2.75, 13.7, -3.4, 16.6, -0.2]);
const old = d => !d || d < NEW;

/* what each part is called where he stands: [name, u0, v0, u1, v1, of the old school alone (1), of the later alone (2)] */
const PARTS = [['cổng trường Thống Nhất', 12, -8.4, 17.4, -1], ['sân khấu trường Thống Nhất', -3.6, 2.4, 0, 10.4, 1], ['sân khấu trường Thống Nhất', -17.6, -6.6, -6, -3, 2], ['lớp học, dãy bắc', -26, -16.4, 10, -10.4, 1], ['hành lang dãy bắc', -26.4, -10.4, 10.4, -8.4, 1], ['dãy nhà ba tầng', -43, -16.6, 14.4, -6.5, 2],
  ['lớp học, dãy nam', -36, 27.4, 7.2, 33.6, 1], ['hành lang dãy nam', -36.4, 25.4, 7.6, 27.4, 1], ['dãy nhà hai tầng phía nam', -36.8, 25.2, -7.4, 40.2, 2], ['nhà để xe', 13.2, 0.4, 16.6, 13.6], ['vườn cây trường Thống Nhất', -52, -17, -28, 41]];
let now = null;
const nameAt = (x, z) => { const [u, v] = axes(x, z), k = old(now) ? 2 : 1, p = PARTS.find(([, a, b, c, d, of]) => of !== k && u > a && v > b && u < c && v < d); return u > 16.6 && !p ? 'Ngõ 210 Đội Cấn' : p ? p[0] : 'sân trường THCS Thống Nhất'; };

/** he who keeps the gate, and one who waits for a child on the way out: [u, v, floor, the way he looks (degrees, on the school's axes, 0 north), figure] */
const WHO = [[14.9, -4.1, 0.02, 80, 't_arms'], [19.4, -3.2, 0, 265, 't_wait'], [19.9, -7.6, 0, 285, 't_hip']].map(([u, v, y, h, who]) => { const [x, z] = place(u, v); return [+x.toFixed(2), +z.toFixed(2), y, (h - 24.3) * Math.PI / 180, who, 0]; });

/** the closing days whose pictures he has: the curtain hangs from a week or two before to a few days after (the days of the month are guessed) */
const CLOSING = ['02', '03', '05'].map(y => ({ set: 'tn-le' + y, from: `20${y}-05-18`, to: `20${y}-06-05` }));

export const school = {
  id: 'truong-thong-nhat', name: 'Trường THCS Thống Nhất', at: place(-17, 9), reach: 240, ground: true, box: [284.96, -183.92, 372.43, -102.05], speed: 1.6, nameAt, dots: DOTS.map(([id, u, v, y, r]) => { const [x, z] = place(u, v); return { id, pos: [x, GROUND + y, z], r }; }), card,
  ring: ring([-51.7, -16.7], [16.95, -16.7], [16.95, 34.5], [-6.3, 34.5], [-6.3, 40.5], [-51.7, 40.5]), stand: { at: [AT[0], GROUND, AT[1]], turn: TURN }, net: 'tn-di.bin',
  plants: d => (old(d) ? OLD : LATER), solid: d => (old(d) ? LOW : TALL), guests: () => WHO, setWhen(d) { now = d; }, open: ['sant', 'sand', 'vuoncay', 'loivao'],
  soil: { at: [284, -185, 374, -101], map: 'tn_nen', soil: 'vm_dat', leaf: 'vm_tan', floor: GROUND + 0.45, mats: { san: 'yard', xm: 'yard', dat: 'yard', hoa: 'yard' } },      // (leaves and damp on its ground, and the sun in flecks under its trees: engine/ground.js; the map: data/thong-nhat/make/tn_nen.py)
  glow: [{ set: 'tn-xua', to: '2006-06' }, { set: 'tn-xua-lop', to: '2006-06', near: [...place(-14, 9), 46], cells: 24, upto: 46 }, ...CLOSING, { set: 'tn-nay', from: NEW }, { set: 'tn-bien', from: '2010' }],      // (tn-bien: the sign over the lane's mouth at Đội Cấn, as in 4/2017; since when it hung there is guessed)
};

/** the gate of the Swedish embassy where the short way from the school comes out, ngõ 294 Kim Mã: the white gate, the guard's box, the flag (data/thong-nhat/make/sq.py). It takes no plot: its houses and walls are the city's (data/city/drawn/ngo-294.txt) */
const Q = [514.86, 61.77], q = -24.01 * Math.PI / 180, at = (u, v) => [Q[0] + u * Math.cos(q) + v * Math.sin(q), Q[1] - u * Math.sin(q) + v * Math.cos(q)], stops = (u0, v0, u1, v1, h) => { const o = []; const n = Math.max(1, Math.ceil((u1 - u0) / 0.7)); for (let i = 0; i < n; i++) { const [x, z] = at(u0 + (u1 - u0) * (i + 0.5) / n, (v0 + v1) / 2), r = Math.max((u1 - u0) / n, v1 - v0) / 2; o.push({ x0: x - r, x1: x + r, z0: z - r, z1: z + r, y0: GROUND - 1, y1: GROUND + h }); } return o; };
export const embassy = { id: 'cong-su-quan-thuy-dien', name: 'Đại sứ quán Thuỵ Điển', at: Q, reach: 190, stand: { at: [Q[0], GROUND, Q[1]], turn: q }, solids: [...stops(1.05, -13.15, 8.25, -12.85, 2), ...stops(-5.4, -11.3, -3, -9, 2.4)], glow: ['sq-cong'],
  dots: [{ id: 'sq-cong', pos: [at(-1.2, -8.7)[0], GROUND + 1.5, at(-1.2, -8.7)[1]], r: 0.5 }], card: embassyCard };
