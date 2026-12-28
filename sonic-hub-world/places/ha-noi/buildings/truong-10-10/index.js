/* Trường Thể thao Thiếu niên 10-10, C5A Giảng Võ: where he learned to swim in the summers of 2002 and 2003, and chess in 2004, and trained with the district's team until January 2005. A plot that lays its own ground: the hall with two great
   rooms one over the other and four storeys of small ones along the yard, the pool on its columns, the round tower with its two winding stairs, the yard behind the fence and the gate, the playing field.

   What rests on what is told in data/truong-10-10/README.md, in short: shapes and sizes were reckoned from pictures other people took between 2014 and 2019 (two of them all round, one from the lane, one from the yard), laid over pictures from the air; what
   stood there in 2004 and what came later is from the air (2002 to 2013) and from the day it was built (2000). The class-room of the chess players is on pictures, which of the rooms it was is not.
   Nobody is here, by face or by name.

   Its shapes, their light and its walk net are made beforehand in the school's own axes (data/truong-10-10/make): metres along the hall's lane side toward the field (u) and toward the lane (v) from the
   hall's corner between yard and lane. */
import { DOTS, card } from './cards.js';

const AT = [873, 393], TURN = -21.68 * Math.PI / 180, C = Math.cos(TURN), S = Math.sin(TURN), GROUND = -13.4, LIFT = 0.13, LATE = '2010-02', TURF = '2013-11';
/** metres on the school's axes → the region, and back */
const place = (u, v) => [AT[0] + u * C + v * S, AT[1] - u * S + v * C], axes = (x, z) => { const a = x - AT[0], b = z - AT[1]; return [a * C - b * S, a * S + b * C]; };
const ring = (...p) => p.flatMap(([u, v]) => place(u, v)), box = (u0, v0, u1, v1) => ring([u0, v0], [u1, v0], [u1, v1], [u0, v1]), fix = v => +v.toFixed(2), dice = i => { const d = Math.sin((i + 1) * 127.1 + 11.7) * 43758.5453; return d - Math.floor(d); };
/** the way something looks on the school's axes (degrees, 0 away from the lane, 90 toward the field) → on the region's, in radians clockwise from its north */
const way = h => (h + 21.68) * Math.PI / 180;

/* the trees inside its walls: metres on its axes, what it is (engine/city/work.js: CROWN), how high: crowns seen from the air, kinds guessed where no picture shows a leaf (data/truong-10-10/make/tt.py: OLDT, NEWT) */
const [XA_CU, SAU, BANG, LIEU, MUONG, NHAN, CAU] = [0, 1, 2, 7, 10, 16, 18];
const trees = l => l.map(([u, v, kind, h], i) => { const [x, z] = place(u, v); return [fix(x), fix(z), kind, h, +dice(i * 3 + kind).toFixed(3)]; });
/** behind the pool two rows of areca palms, a willow and a few round crowns, as a picture taken from its rim in 2016 has them; from the air a row of small crowns stands there in 2002 already, so in his years they are young */
const BACK = k => [...[[-27.4, 7.8], [-24.6, 7.1], [-21.9, 8], [-19.2, 7.3], [-16.6, 7.7], [-9.2, 7.9], [-6.4, 7.1], [-3.4, 7.6]].map(([u, h], i) => [u, -38.4 - 0.5 * (i % 2), CAU, +(h * k).toFixed(1)]), ...[[-26, 6.1], [-23.2, 6.6], [-20.5, 5.9], [-17.9, 6.4], [-10.9, 6.2], [-7.8, 6.6], [-5, 6], [-2, 6.3]].map(([u, h], i) => [u, -37.3 + 0.3 * (i % 2), CAU, +(h * k).toFixed(1)]), [-13, -38.6, LIEU, +(8 * k).toFixed(1)], [-28.9, -39.9, NHAN, 6.6], [-14.9, -40, NHAN, 7], [-0.8, -39.9, NHAN, 6.8]];
const SIDE = [[-33.9, -24.5, SAU, 11], [-34.2, -31, SAU, 12], [-34.2, -39, XA_CU, 13], [5, -39.6, CAU, 8.5], [12.5, -39.7, SAU, 8.6], [20.5, -39.8, SAU, 9], [-31.2, -16.2, SAU, 9], [-30.5, -12.6, NHAN, 5.2], [-31.2, -9.2, SAU, 9.5], [-30.5, -6.2, NHAN, 4.8], [-31.2, -2.8, XA_CU, 9], [-30.5, 0.6, NHAN, 5.4], [-31.1, 4.6, SAU, 8.5],
  [33.5, -40.2, XA_CU, 13.5], [41, -40.3, SAU, 12], [49.2, -40.2, XA_CU, 14], [57, -40.3, MUONG, 12]];
const OLD = trees([...SIDE, ...BACK(1), [66.8, -38.6, XA_CU, 14.5], [73.4, -34.6, XA_CU, 14], [67.4, -29.8, SAU, 12], [73.2, -25.2, XA_CU, 15], [67.8, -20.6, MUONG, 11], [73, -15.8, SAU, 12], [68.4, -11.4, BANG, 9]]);
const LATER = trees([...SIDE, ...BACK(1.32), [73.6, -37.6, XA_CU, 15], [74, -29.6, SAU, 13], [74, -21.6, XA_CU, 15.5], [74, -13.8, SAU, 12.5]]);
/* how high what stands on it is, for the light on the lane and the houses round it */
const mass = (...l) => l.map(([h, ...q]) => ({ ring: box(...q), h })), FIRST = mass([13.7, 0, -36.3, 27.4, 0], [8.9, -29.3, -35.8, 0, -19.5], [3, 5, 4.1, 8.8, 8]), THEN = mass([13.7, 0, -36.3, 27.4, 0], [8.9, -29.3, -35.8, 0, -19.5], [3, 5, 4.1, 8.8, 8], [8.4, 63.6, -36, 71.6, -11]);
const old = d => !d || d < LATE;

/* what each part is called where he stands: [name, u0, v0, u1, v1, from which height over the yard, to which] */
const PARTS = [['cầu thang vòng, trường 10-10', -7, -20, -0.1, -14.6, 0.1, 9], ['dưới nước, bể bơi trường 10-10', -27.3, -32.8, -4.5, -21.5, 3.2, 4.4], ['bể bơi trường 10-10', -29.4, -36, 0, -19.4, 4.4, 9], ['tầng trệt dưới bể bơi', -29.4, -36, 0, -18.6, -1, 4.4], ['phòng học cờ, trường 10-10', 2.1, -21.1, 7.3, -14.9, 3.5, 6.6], ['cầu thang trong nhà, trường 10-10', 0, -6.9, 7.4, 0, -1, 13], ['sảnh trường 10-10', 0, -13.3, 7.4, -6.9, -1, 3.5], ['hành lang tầng hai, trường 10-10', 0, -36.4, 7.4, 0, 3.5, 6.6], ['hành lang tầng ba, trường 10-10', 0, -36.4, 7.4, 0, 6.6, 13],
  ['hội trường tầng dưới, trường 10-10', 7.4, -36.4, 25.5, 0, -1, 6.6], ['nhà thi đấu tầng trên, trường 10-10', 7.4, -36.4, 25.5, 0, 6.6, 14], ['hiên kính nhìn xuống sân bóng', 25.5, -36.4, 29, 0, 6.6, 14], ['thềm sân bóng trường 10-10', 25.5, -38, 31.4, 3.4, -1, 5], ['sân bóng trường 10-10', 31.4, -41.2, 63, 8.05, -1, 5], ['cổng trường 10-10', -7, 5, 5, 9, -1, 5]];
const nameAt = (x, z, y) => { const [u, v] = axes(x, z), f = (y ?? GROUND + 1.6) - GROUND - LIFT - 1.5, p = PARTS.find(([, a, b, c, d, lo, hi]) => u > a && v > b && u < c && v < d && f >= lo - 0.4 && f < hi - 0.1); return p ? p[0] : 'sân trường 10-10'; };

/** he who keeps the gate, and one or two who wait for a child by the steps: [u, v, floor over the street, the way he looks, figure]. On the days of a tournament grown-ups stand along the hall's walls */
const who = l => l.map(([u, v, y, h, f, lit]) => { const [x, z] = place(u, v); return [fix(x), fix(z), +(y + LIFT).toFixed(2), way(h), f, 0, ...(lit != null ? [undefined, lit] : [])]; });
const DAILY = who([[3.6, 3.4, 0, 250, 't_arms'], [-9.4, -16.9, 0, 200, 't_wait'], [-3.4, -10.6, 0, 80, 't_hip']]);
const WATCH = [...DAILY, ...who([[8.5, -18.9, 0.3, 90, 't_wait', 0.12], [8.5, -22.6, 0.3, 90, 't_arms', 0.12], [24.6, -12.4, 0.3, 270, 't_hip', 0.14], [24.7, -26.4, 0.3, 270, 't_wait', 0.14], [14.6, -4.2, 0.3, 350, 't_arms', 0.13], [19.4, -34.6, 0.3, 10, 't_wait', 0.12], [-1.2, -9, 0.3, 270, 't_call']])];
/* the three tournaments of his papers that were held here, or most likely were: [the cloth's set, from, to] */
const PLAY = [['tt-bg08', '2004-08-29', '2004-08-29'], ['tt-bg11', '2004-11-12', '2004-11-14'], ['tt-bg01', '2005-01-08', '2005-01-09']], playing = d => !!d && PLAY.some(([, a, b]) => a <= d && d <= b);

/** a swimming class: on every summer's day from June to August, mornings and afternoons (that it was so on all of them is guessed: the papers call the summer the school's third term). In the water and on the deck one group, another warming up on the open floor below; parents by the doors and on the steps, for they were asked not to go up (what stands in red on the tower) */
const LESSON = (d, h) => !!d && d >= '2001' && /^....-0[678]/.test(d) && h !== 'toi';
/** the chess players' lesson: Thursday to Sunday, seven to nine in the evening, as his card of the district's team has it (that it was so from the summer of 2004 on is guessed); none in the first half of September, the school's one holiday, nor on a day of play */
const CHESS = (d, h) => !!d && h === 'toi' && d >= '2004-06' && !/^....-09-(0|1[0-5])/.test(d) && !playing(d) && (new Date(d + 'T12:00').getDay() + 6) % 7 > 2;
const FETCH = [...DAILY, ...who([[-12.5, -20.5, 0.44, 352, 't_wait', 0.3], [-11.8, -20.2, 0.44, 20, 't_arms', 0.3], [-10.7, -20.6, 0.44, 340, 't_hip', 0.3], [-14.3, -19.7, 0.44, 210, 't_call', 0.4], [-8.4, -17.9, 0, 300, 't_arms'], [-19.4, -17.6, 0, 10, 't_wait'], [-6.6, -9.2, 0, 320, 't_hip']])];
/** motorbikes: in his years a few by the hall's yellow wall and in the shade along the fence, on a day of play the yard's middle in rows (as pictures of 2014 have it); since 2009 most of them under the roof by the fence (the yard's all-round picture of 9/2015) */
const one = (u, v, h, k) => { const [x, z] = place(u, v), a = (h - 90 + 21.68 + 7 * (dice(k * 2.3) - 0.5)) * Math.PI / 180; return [fix(x), fix(z), +a.toFixed(3), +(dice(k * 3.1) * 0.98).toFixed(3)]; };
const rank = (n, u, v, du, dv, h, seed, full) => Array.from({ length: n }, (_, i) => dice(seed + i * 1.7) > full ? null : one(u + i * du + 0.14 * (dice(seed + i) - 0.5), v + i * dv + 0.14 * (dice(seed + i * 1.3) - 0.5), h, seed + i)).filter(Boolean);
const WALL = rank(5, -1.25, -3.6, 0, 0.74, 90, 5, 0.9), SHADE = rank(19, -26.4, 6.55, 0.98, 0, 180, 61, 0.5), ROOF = rank(23, -24.2, 5.75, 0.74, 0, 180, 17, 0.86), MIDDLE = [...rank(17, -4.9, -12, 0, 0.72, 90, 3, 0.6), ...rank(20, -10.4, -13.2, 0, 0.72, 90, 41, 0.94), ...rank(20, -12.6, -13.2, 0, 0.72, 270, 83, 0.86), ...rank(16, -19.6, -11, 0, 0.74, 90, 127, 0.78)];
const FEW = [...WALL, ...SHADE], PLAYDAY = [...WALL, ...SHADE, ...MIDDLE], MANY = [...WALL, ...ROOF, ...MIDDLE], CLASSDAY = [...WALL, ...SHADE, ...MIDDLE.filter((_, i) => dice(i * 1.37 + 5) < 0.55)], parked = (d, h) => (d && d >= '2009' ? MANY : playing(d) ? PLAYDAY : LESSON(d, h) ? CLASSDAY : FEW);

const dots = DOTS.map(([id, u, v, y, r]) => { const [x, z] = place(u, v); return { id, pos: [x, GROUND + LIFT + y, z], r }; });

export default {
  id: 'truong-10-10', name: 'Trường Thể thao Thiếu niên 10-10', from: '2000', at: place(12, -16), reach: 300, ground: true, box: [839.6, 342, 959.6, 429.5], speed: 1.6, nameAt, dots, card, setWhen(d) { for (const h of dots) h.off = !card(h.id, { date: d }); },      // (what is not there on that day has no dot)
  ring: ring([-31.7, -41.2], [75.7, -41.2], [75.7, 8.05], [-31.7, 8.05]), stand: { at: [AT[0], GROUND + LIFT, AT[1]], turn: TURN }, net: 'tt-di.bin',
  plants: d => (old(d) ? OLD : LATER), solid: d => (old(d) ? FIRST : THEN), guests: (d, h) => (playing(d) ? WATCH : LESSON(d, h) ? FETCH : DAILY), parked, open: ['sant', 'sanl', 'sanb', 'saus'],
  soil: { at: [836, 340, 962, 432], map: 'tt_nen', soil: 'vm_dat', leaf: 'vm_tan', floor: GROUND + 0.4, mats: { san: 'yard', xm: 'yard', dat: 'yard', datdo: 'yard', pave: 'yard' } },      // (leaves and damp on its ground, and the sun in flecks under its trees: engine/ground.js; the map: data/truong-10-10/make/tt_nen.py)
  tints: [{ set: 'tt-nha', mat: 'maihall', at: [['2000', '#80453a'], ['2009', '#8d5a50'], ['2013-06', '#638f8d']] }, { set: 'tt-nha', mat: 'maibe', at: [['2000', '#6f9d90'], ['2009', '#a9c9c0'], ['2013-06', '#638f8d']] }],      // (the roofs as they lie from the air: dark red and blue-green, both laid anew before 13 June 2013)
  /* the pool's water (engine/city/pool.js), on the school's axes: 22.6 m by 11, a metre deep at the far end and 1.35 at the blocks, as the red marks on its pillars say; reckoned from three pictures taken on its deck */
  pool: { set: 'tt-nha', mat: 'bebe', box: [-27.2, -32.65, -4.62, -21.65], level: 4.72, deep: [1, 1.35], tile: 1, lanes: { at: [-23.03, -25.75, -28.43, -31.15], end: 2 }, round: { eye: [-16, 5.6, -27.1], lo: [-27.47, 4.5, -32.9], hi: [-1.5, 8.4, -21.4] }, stir: 0.2, stirred: 0.9, by: 'tt-boi', under: 'tt_nuoi', over: ['tranbe', 'xanhtran'], cast: { sang: 0.24, chieu: 0.28, toi: 0.10 } },
  gleam: true,      // (varnished boards, wet paint and glazed tiles return the room they lie in)
  glow: [{ set: 'tt-nha' }, { set: 'tt-trong', near: [...place(4.7, -18), 60], cells: 12, upto: 40 }, { set: 'tt-dat', to: '2013-10' }, { set: 'tt-co', from: TURF }, { set: 'tt-nhab', from: LATE }, { set: 'tt-sau', from: '2009' }, { set: 'tt-boi', when: LESSON, near: [...place(-16, -27), 62], cells: 9, upto: 46 }, { set: 'tt-lop', when: CHESS, near: [...place(4.7, -18), 60], cells: 9, upto: 26 },
    ...PLAY.flatMap(([set, from, to]) => [{ set: 'tt-ban', from, to, near: [...place(16.4, -18), 52], cells: 9, upto: 34 }, { set, from, to, near: [...place(16.4, -18), 60] }])],
};
