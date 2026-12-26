/* Văn Miếu – Quốc Tử Giám from 2000 to 2018, with Vườn Giám to its west and Hồ Văn over the street: two plots that lay their own
   ground. He walks in from the pavement through the four pillars, and through the great gate, court after court, to the upper floor
   of the last hall; the moment's date says what stands.

   What rests on what: EVIDENCE.md. The shapes, their light and the walk net are made beforehand (data/make: README there) and lie in
   places/ha-noi/world/b/: `vm` what was there all the years; the last court while it was built again (`vm-dung`) and since it was
   opened (`vm-hoc`); the garden and the lake in the states the views from the air show; what was set out in the courts (`vm-bay-…`);
   feast days. The temple's own axes run 6.9° aslant of the region's: `axes` below turns a point into metres east (u) and north (v)
   of the middle of the great gate. */
import { DOTS, DOTS_HO, card } from './cards.js';

const AT = [2043.5, -202.1], TURN = 6.9 * Math.PI / 180, C = Math.cos(TURN), S = Math.sin(TURN), GROUND = -13.4;
/** a point of the region → metres east and north of the great gate, on the temple's own axes; and back */
export const axes = (x, z) => { const dx = x - AT[0], dz = z - AT[1]; return [dx * C - dz * S, -dx * S - dz * C]; };
export const place = (u, v) => [AT[0] + u * C - v * S, AT[1] - u * S - v * C];

const dots = o => Object.entries(o).map(([id, [u, v, y, r]]) => { const [x, z] = place(u, v); return { id, pos: [x, GROUND + y, z], r }; });

/* Who stands about by day: on the temple's axes [u, v, height over the street, the way he looks (degrees, 0 up the temple), figure]. On a day of New Year's fair more of them, in twos and threes before the calligraphers */
const WHO = ['t_arms', 't_hip', 't_wait', 't_call'], G0 = 0.13;
const ANY = [[-3.6, -12.2, G0, 20, 't_wait'], [-2.9, -11.4, G0, 200, 't_arms'], [4.2, -17.5, G0, 330, 't_call'], [2.4, 21.5, G0, 5, 't_hip'], [-0.6, 44.0, G0, 10, 't_wait'], [0.5, 44.6, G0, 250, 't_arms'], [4.4, 90.2, G0, 340, 't_call'], [3.3, 101.4, G0, 350, 't_arms'], [2.5, 101.9, G0, 330, 't_wait'], [-2.6, 97.0, G0, 12, 't_hip'],
  [-10.6, 149.6, G0, 168, 't_wait'], [-9.7, 149.7, G0, 176, 't_arms'], [6.4, 149.6, G0, 185, 't_call'], [-20.7, 119.6, G0, 262, 't_hip'], [-20.4, 141.0, G0, 270, 't_wait'], [19.6, 124.4, G0, 92, 't_arms'], [19.3, 143.8, G0, 84, 't_wait'], [19.5, 144.7, G0, 96, 't_hip'],
  [-7.4, 175.2, G0, 15, 't_arms'], [-6.4, 175.4, G0, 330, 't_wait'], [6.8, 169.0, G0, 340, 't_call'], [3.6, 183.8, G0, 350, 't_hip'], [-5.2, 246.0, G0, 10, 't_wait'], [-4.3, 246.3, G0, 300, 't_arms'], [8.2, 236.4, G0, 330, 't_hip'], [-66.0, 58.0, G0, 80, 't_call'], [-52.4, 30.2, G0, 20, 't_wait'],
  // … and in the halls, before the altars and the show-cases (the last number: what comes in of the sky's light)
  [1.9, 190.6, 0.56, 350, 't_arms', 0.05], [-3.3, 191.4, 0.56, 24, 't_wait', 0.04], [9.8, 193.3, 0.56, 70, 't_hip', 0.03], [-1.9, 204.7, 0.62, 12, 't_arms', 0.025], [2.7, 205.0, 0.62, 300, 't_wait', 0.025], [-8.6, 205.6, 0.62, 80, 't_call', 0.02],
  [-7.7, 278.9, 0.72, 350, 't_hip', 0.02], [3.4, 278.7, 0.72, 300, 't_arms', 0.02], [-4.7, 261.8, 0.72, 330, 't_wait', 0.025], [5.6, 262.6, 0.72, 10, 't_arms', 0.02]];
const crowd = (n, u0, v0, u1, v1, look, seed) => Array.from({ length: n }, (_, i) => { const r = k => { const q = Math.sin((i + 1) * 127.1 + k * 311.7 + seed * 74.7) * 43758.5453; return q - Math.floor(q); }, f = (Math.floor(i / 2) + 0.5 + 0.35 * (r(1) - 0.5)) / Math.ceil(n / 2); return [u0 + (u1 - u0) * f + (i % 2 ? 0.8 : 0) * Math.sign(v1 - v0 ? 0.2 : 1) + 1.1 * (r(2) - 0.5), v0 + (v1 - v0) * f + (i % 2 ? 0.75 : 0) + 0.5 * (r(3) - 0.5), G0, look + 50 * (r(4) - 0.5), WHO[Math.floor(r(5) * 4)]]; });
const rowsOf = l => l.map(([u, v, y, h, who, dim]) => { const [x, z] = place(u, v); return [+x.toFixed(2), +z.toFixed(2), y, (h - 6.9) * Math.PI / 180, who, 0, ...(dim ? [undefined, dim] : [])]; });
/** New Year's fair of letters by the lake, from two or three days before the kitchen gods leave to the first full moon */
const FAIR = [['2014-01-22', '2014-02-14'], ['2015-02-10', '2015-03-05'], ['2016-01-31', '2016-02-22'], ['2017-01-19', '2017-02-11'], ['2018-02-07', '2018-03-02']];
/** New Year while the calligraphers still sat along the wall on Văn Miếu: a week before the first day to the full moon after it */
const FIRST = ['2001-01-24', '2002-02-12', '2003-02-01', '2004-01-22', '2005-02-09', '2006-01-29', '2007-02-17', '2008-02-07', '2009-01-26', '2010-02-14', '2011-02-03', '2012-01-23', '2013-02-10'], day = (d, n) => new Date(Date.parse(d) + n * 864e5).toISOString().slice(0, 10);

const fair = d => FIRST.some(q => day(q, -7) <= d && d <= day(q, 14)), fairHo = d => FAIR.some(([a, b]) => a <= d && d <= b);
const guests = d => rowsOf([...ANY, ...(d === '2013-11-16' ? [[22.8, 262.6, G0, 2, 't_call'], [24.0, 262.2, G0, 356, 't_wait'], [-9.7, 144.9, G0, 2, 't_call']] : []),      // (whoever takes the class's picture)
  ...(d && fair(d) ? [...crowd(34, 38.4, 14, 43.0, 150, 275, 3), ...crowd(10, -8, -20, 8, -20, 0, 5), ...crowd(8, -6, 170, 8, 170, 0, 7)] : [])]);
const guestsHo = d => rowsOf([[10.2, -58.4, G0, 190, 't_wait'], [11.0, -58.6, G0, 170, 't_arms'], [-14.0, -61.0, G0, 160, 't_hip'], ...(d && fairHo(d) ? crowd(26, -24, -60.4, 30, -60.4, 180, 9) : [])]);

/** cars parked aslant along the wall on Văn Miếu, as the panoramas of 2014 and 2018 have them; since when, no picture says (2007: guessed); not while the calligraphers sat there */
const CARS = (() => { const o = []; let k = 0; for (let v = 13; v < 92; k++) { const r = Math.sin(k * 91.7 + 4.1) * 43758.5453, u = r - Math.floor(r); if (u < 0.82) { const a = (232 + 5 * (u - 0.41)) * Math.PI / 180, du = Math.cos(a), dv = Math.sin(a), [x, z] = place(35.95 + v * 0.026, v); o.push([+x.toFixed(2), +z.toFixed(2), +Math.atan2(-du * S - dv * C, du * C - dv * S).toFixed(3), 6 + (u * 7.3) % 1]); } v += 3.35 + 0.35 * ((u * 13.7) % 1); } return o; })();
const parked = d => (d && d < '2007-03-10' || d && FIRST.some(q => day(q, -7) <= d && d <= day(q, 14)) ? [] : CARS);

/* what each part is called: [name, u0, v0, u1, v1] on the temple's axes, the first that holds the point */
const PARTS = [
  ['Khuê Văn Các', -3.4, 106.6, 4, 114.4], ['Đại Trung Môn', -2.6, 60, 5.4, 66], ['Văn Miếu Môn', -4.4, -4.2, 4.4, 4], ['Đại Thành Môn', -4.4, 155.6, 2.8, 160.6], ['cửa Thái Học', -4, 218.4, 4, 223],
  ['nhà bia Tiến sĩ', 20.6, 112.8, 32.4, 154.6], ['nhà bia Tiến sĩ', -34, 113.8, -22.2, 154], ['Đại Bái Đường', -14.8, 189.2, 14.4, 201.3], ['Thượng Điện', -14.8, 201.3, 14.4, 215], ['Tả Vu', 15.8, 164, 23.4, 189.4], ['Hữu Vu', -24, 164.6, -16.2, 189.6],
  ['Tiền đường, khu Thái Học', -17.2, 256.8, 14.2, 269.4], ['Hậu đường, khu Thái Học', -18.8, 269.4, 15, 289], ['lầu chuông', -31, 269.2, -23.2, 277], ['lầu trống', 19.4, 269.6, 27, 277.2], ['sân Thái Học', -42.4, 222, 39.4, 303],
  ['sân Đại Bái', -16.2, 158, 15.8, 189.2], ['vườn bên Đại Thành', -39.4, 158, 38.8, 222], ['giếng Thiên Quang', -40.6, 112.3, 37.4, 158], ['sân Thành Đạt', -31.6, 63, 36.2, 112.3], ['sân Nhập Đạo', -32, -2.4, 34.2, 63], ['tiền án Văn Miếu', -32.8, -27.6, 31.8, -2.4], ['Vườn Giám', -110, -26, -30, 297]];
const KHU = [2014.09, -172.96, 1949.08, -166.6, 1939.47, -170.27, 1936.3, -177.34, 1935.56, -184.3, 1935.22, -193.73, 1955.79, -419.13, 1958.84, -446.4, 1963.06, -486.4, 1967.52, -491.17, 1978.14, -493.36, 2043.32, -506.58, 2045.68, -503.75, 2054.67, -435.23, 2055.25, -427.14, 2061.61, -362.13, 2065.88, -317.63, 2069.92, -267.65, 2075.3, -202.32, 2075.58, -199.23, 2077.28, -178.49];
const HO = [2034.67, -155, 2089.96, -159.58, 2091.41, -142.29, 2107.09, -137.93, 2122.31, -129.72, 2119.35, -112.41, 2124.59, -109.05, 2124.19, -101.56, 2126.05, -90.85, 2122.61, -78.61, 2117.77, -66.11, 2107.91, -54.19, 2099.84, -43.5, 2084.08, -39.46, 2057.43, -33.45, 2039.47, -31.3, 2027.31, -36.55, 2011.16, -52.17, 2004.99, -62.64, 2001.82, -76.78, 2003.07, -90.01, 2010.25, -103.57, 2017.78, -119.45, 2023.92, -129.13, 2034.18, -137.92];
const inside = (r, x, z) => { let c = false; for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) { const zi = r[2 * i + 1], zj = r[2 * j + 1]; if ((zi > z) !== (zj > z) && x < r[2 * i] + (z - zi) / (zj - zi) * (r[2 * j] - r[2 * i])) c = !c; } return c; };
const nameAt = (x, z, y) => {
  const [u, v] = axes(x, z); if (!inside(KHU, x, z)) return v < -20 ? 'Phố Quốc Tử Giám' : v > 296 ? 'Phố Nguyễn Thái Học' : u > 0 ? 'Phố Văn Miếu' : 'Đường Tôn Đức Thắng';      // (the pavements up to its walls are laid with it)
  const p = PARTS.find(([, a, b, c, d]) => u > a && v > b && u < c && v < d); return p ? (p[0] === 'Hậu đường, khu Thái Học' && y > GROUND + 5.4 ? 'gác Hậu đường, khu Thái Học' : p[0]) : 'Văn Miếu – Quốc Tử Giám';
};
/** the ground under the eight stele houses and the two pavilions between them, whose roofs were laid anew by 1/2015 */
const BIA = [[20, 112.6, 33.4, 155.2], [-34.4, 113.6, -21.6, 154.6]], bia = (x, z) => { const [u, v] = axes(x, z); return BIA.some(([a, b, c, d]) => u > a && v > b && u < c && v < d); };

/** the rooms of its light that lie under trees (data/make/bake.py: eyes) */
const OUT = ['yard', 'court2', 'court1', 'tien', 'vuon'];
/** the low wall under the railings on Phố Quốc Tử Giám: grey blocks, not the courts' red brick */
const front = (x, z) => axes(x, z)[1] < -22;
/** what the years did to the ground, the roofs and the old stone: vm_nen (data/make/bando.py) says where it is worn, where leaves fall, where it is damp */
const SOIL = { at: [1926, -512, 2130, -28], map: 'vm_nen', soil: 'vm_dat', leaf: 'vm_tan', floor: GROUND + 0.45, mats: { g_vm_co: 'turf', g_vm_gach: 'yard', g_vm_dalat: 'yard', g_vm_ngoi: 'roof', g_vm_voi: 'stone' } };

export const vanMieu = {
  id: 'van-mieu', name: 'Văn Miếu – Quốc Tử Giám', at: [2020, -330], reach: 430, ground: true, box: [1926, -512, 2087, -153], speed: 1.6, mirror: /^vm$/, nameAt, within: (x, z) => inside(KHU, x, z) || inside(HO, x, z), dots: dots(DOTS), card, guests, parked,
  ring: KHU,
  net: 'vm-di.bin', plants: 'vm-cay.json', soil: SOIL, open: OUT, tints: [{ set: 'vm', mat: 'g_vm_ngoi', in: bia, at: [['', '#b9a69b'], ['2015', '#ffffff']] }, { set: 'vm', mat: 'g_vm_vo', in: front, at: [['', '#bfd7e3']] }],
  gleam: true,
  glow: [
    'vm', { set: 'vm-tham', from: '2000-10', cells: 24, upto: 58 }, { set: 'vm-tham-v', from: '2007', cells: 30, upto: 58 }, { set: 'vm-dung', to: '2000-09' }, { set: 'vm-hoc', from: '2000-10' },
    { set: 'vm-bia', near: [...place(-1, 134), 48], cells: 30 }, { set: 'vm-do', near: [...place(-0.2, 190), 46] },          // (the steles; what stands in the halls: from close by only)
    { set: 'vm-hocdo', from: '2000-10', near: [...place(-1.5, 273), 50] }, { set: 'vm-hoctuong', from: '2003-10', near: [...place(-1.9, 281), 32] },
    { set: 'vm-vuon-a', to: '2000' }, { set: 'vm-vuon-b', from: '2001', to: '2006' }, { set: 'vm-vuon-c', from: '2007', to: '2008' }, { set: 'vm-vuon-d', from: '2009' },
    { set: 'vm-bay-a', to: '2006' }, { set: 'vm-bay-b', from: '2007', to: '2010' }, { set: 'vm-bay-c', from: '2011', to: '2014' }, { set: 'vm-bay-d', from: '2015' },
    ...FIRST.map(d => ({ set: 'vm-tet11', from: day(d, -7), to: day(d, 14) })), { set: 'vm-tet13', from: '2013-02-05', to: '2013-02-24' }, { set: 'vm-den11', from: '2011-09-10', to: '2011-10' }, { set: 'vm-cunhan', from: '2013-11-16', to: '2013-11-16' },
  ],
};
export const hoVan = {
  id: 'ho-van', name: 'Hồ Văn', at: [2068, -92], reach: 330, ground: true, box: [2001, -160, 2127, -31], speed: 1.6, mirror: /^vm-ho-/, houses: true, nameAt: () => 'Hồ Văn', dots: dots(DOTS_HO), card, guests: guestsHo,
  ring: HO,
  net: 'vm-di.bin', plants: 'vm-cay-ho.json', soil: SOIL, open: OUT,
  glow: [{ set: 'vm-tham-h', from: '2007', cells: 30, upto: 58 }, { set: 'vm-ho-a', to: '2006' }, { set: 'vm-ho-b', from: '2007', to: '2016' }, { set: 'vm-ho-c', from: '2017' }, { set: 'vm-rao', from: '2018-05' }, ...FAIR.map(([from, to]) => ({ set: 'vm-hc', from, to }))],
};
