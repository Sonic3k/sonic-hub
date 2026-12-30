/* What stands on the far side of Nguyễn Đình Chiểu and Đại Cồ Việt and is seen from everywhere in the park: the television tower of Vân Hồ, the glass office further north, the railing of the polytechnic.
   Measured on pictures all round from the street of 2017 to 2019 and on a photograph of the tower over the lake from the winter of 2005 to 2006; when each went up, on pictures from the air (data/khu/EVIDENCE.md).
   Guessed: how many bars the lattice has, the tower between November 2002 and that winter, the backs. */
import { house, frame, hoard } from '../nha.js';

/* ── the television tower: four thin legs that lean together round a straight shaft, a round room with a pointed roof on them, a mast; its feet lie square to the street ── */
export const TOWER = [3869.5, 939.2]; const C = Math.cos(0.314), S_ = Math.sin(0.314);
/** how far from the middle a leg stands, and a corner of the mast above the round room, by height */
const LEG = [[0, 16], [6, 13.2], [12, 10.9], [18, 9.2], [22.4, 8.4], [30, 7.2], [34, 6.6], [40, 5.7], [47, 4.9], [54, 4.4], [60, 4], [66, 3.6], [75, 3.1]], MAST = [[75, 2.9], [85, 2.9], [97, 2.25], [110, 1.9], [132, 1.35], [139, 1.1], [148, 0.35]];
const at = (L, y) => { let i = 0; while (i < L.length - 2 && L[i + 1][0] < y) i++; const [a, r] = L[i], [b, s] = L[i + 1]; return r + (s - r) * Math.max(0, Math.min(1, (y - a) / (b - a))); };
const RED = '#b0333f', WHITE = '#dedfdb', GREY = '#a9aeb0', BANDS = [[21, RED], [30.6, WHITE], [42, RED], [53.5, WHITE], [65, RED], [85, WHITE], [99, RED], [139, WHITE], [148, RED], [999, GREY]], tone = y => BANDS.find(b => y < b[0])[1];
/** heights from a to b, a step where the paint changes */
const levels = (a, b, step) => { const o = [a]; for (const c of [...BANDS.map(q => q[0]).filter(v => v > a && v < b), b]) { const l = o[o.length - 1], n = Math.max(1, Math.round((c - l) / step)); for (let i = 1; i <= n; i++) o.push(l + (c - l) * i / n); } return o; };
const FOUR = [[1, 0], [0, 1], [-1, 0], [0, -1]];
/** fine: as one sees it from its foot; else as from across the lake, fewer bars and thicker. top: how far it has got */
function lattice(S, fine, top) {
  const p = S.pile().at(TOWER[0], TOWER[1], C, S_), n = fine ? 4 : 3, bar = (A, B, r) => { p.wear('plain', tone((A[1] + B[1]) / 2)); p.pipe([A, B], r, n); }, end = Math.min(74, top);
  for (const [u, v] of FOUR) {      // the legs, each four bars with others across
    const wide = y => (y < 22 ? 2.6 - y * 0.06 : 1.28 - (y - 22) * 0.004), at_ = (y, i) => { const w = wide(y) / 2, r = at(LEG, y) + (i & 1 ? w : -w), t = i > 1 ? w : -w; return [u * r - v * t, y, v * r + u * t]; }, L = levels(0, end, fine ? 2.4 : 6);
    for (let k = 0; k + 1 < L.length; k++) { const a = L[k], b = L[k + 1]; for (const i of [0, 1, 2, 3]) bar(at_(a, i), at_(b, i), fine ? 0.085 : 0.17); for (const [i, j] of fine ? [[0, 1], [1, 3], [3, 2], [2, 0]] : [[0, 3], [1, 2]]) { bar(at_(a, k % 2 ? i : j), at_(b, k % 2 ? j : i), fine ? 0.045 : 0.11); if (fine) bar(at_(b, i), at_(b, j), 0.04); } }
    p.wear('concrete', '#a9a598'); p.in(u * 16, 0, v * 16).box(-1.9, 0, -1.9, 1.9, 0.8, 1.9).out();
  }
  const shaft = (L, prof, r0, x) => { for (let k = 0; k + 1 < L.length; k++) { const a = L[k], b = L[k + 1], q = (y, i) => { const h = at(prof, y), [u, v] = FOUR[i % 4]; return [u * h, y, v * h]; }, t = 1 - 0.5 * Math.max(0, (a - 85) / 60); for (const i of [0, 1, 2, 3]) { bar(q(a, i), q(b, i), r0 * t); bar(q(a, i), q(b, i + 1), x * t); bar(q(a, i + 1), q(b, i), x * t); if (fine) bar(q(b, i), q(b, i + 1), x * t); } } };
  shaft(levels(0, end, fine ? 2.5 : 5), [[0, 2.8], [75, 2.6]], fine ? 0.1 : 0.2, fine ? 0.05 : 0.13);
  // the decks that tie legs and shaft together: a round one 30 m up, three square ones over it
  if (top > 31) {
    const R = 11.4, m = fine ? 28 : 14, y = 30.6, ring = (r, b, w) => { p.wear('plain', RED); const P = []; for (let i = 0; i <= m; i++) { const t = i / m * 2 * Math.PI; P.push([Math.cos(t) * r, b, Math.sin(t) * r]); } p.pipe(P, w, n); };
    p.wear('steel', '#8d3a42').turn(0, 0, [[8.6, y - 0.3], [R, y - 0.3], [R, y], [8.6, y]], m); ring(R, y + 1.15, fine ? 0.05 : 0.1); if (fine) { ring(R, y + 0.6, 0.03); for (let i = 0; i < m; i++) { const t = i / m * 2 * Math.PI, c = Math.cos(t) * R, s = Math.sin(t) * R; bar([c, y, s], [c, y + 1.15, s], 0.03); } }
    for (let i = 0; i < 8; i++) { const t = i / 8 * 2 * Math.PI; bar([Math.cos(t) * 2, y - 0.4, Math.sin(t) * 2], [Math.cos(t) * R, y - 0.3, Math.sin(t) * R], fine ? 0.12 : 0.18); }
  }
  for (const y of [39.6, 42, 53.5, 65]) if (y < end) { const h = at(LEG, y) + 1.1, q = FOUR.map(([u, v]) => [u * h, v * h]); p.wear('steel', tone(y - 1)).slab(q, y - 0.35, y, ''); if (fine) for (let i = 0; i < 4; i++) { const [a, b] = [q[i], q[(i + 1) % 4]]; bar([a[0], y + 1, a[1]], [b[0], y + 1, b[1]], 0.035); for (let k = 0; k < 4; k++) { const f = k / 4, x = a[0] + (b[0] - a[0]) * f, z = a[1] + (b[1] - a[1]) * f; bar([x, y, z], [x, y + 1, z], 0.03); } } }
  if (top < 160) return p;
  // the round room
  const m = fine ? 28 : 14; p.wear('plaster', '#f0f0ec', { wide: 0.7 }).turn(0, 0, [[2.4, 73.6], [3.3, 74.2], [4.95, 77.2], [5.25, 78.4], [5.25, 79.3]], m).wear('glass', '#8fa2aa', { glow: 0.3 }).turn(0, 0, [[5.05, 79.3], [5.1, 80.6]], m).wear('plaster', '#e2e3df').turn(0, 0, [[5.05, 80.6], [5.6, 80.7], [5.6, 81.4], [5, 81.5]], m).wear('glass', '#5d6a70').turn(0, 0, [[4.9, 81.5], [4.9, 82.4]], m).wear('plaster', '#e2e3df').turn(0, 0, [[4.9, 82.4], [5.5, 82.5], [5.5, 82.9]], m).wear('sheet', '#b4bfc1').turn(0, 0, [[5.5, 82.9], [2.4, 85.8], [0, 86]], m);
  // the mast, its aerials, the pole
  shaft(levels(84, 147.6, fine ? 2.3 : 5), MAST, fine ? 0.11 : 0.2, fine ? 0.05 : 0.12); p.wear('steel', '#c9ccca'); for (const y of [99, 132.6, 136.6]) p.turn(0, 0, [[0.4, y - 0.15], [2.5, y - 0.15], [2.5, y], [0.4, y]], fine ? 14 : 8);
  for (let i = 0; i < 10; i++) { const t = i / 10 * 2 * Math.PI; for (const y of [133, 137]) p.wear('plain', i % 3 ? '#e6e7e3' : '#8b9194').in(Math.cos(t) * 2.2, y, Math.sin(t) * 2.2, t).box(-0.09, 0, -0.2, 0.09, i % 2 ? 1.9 : 1.2, 0.2, '').out(); }
  p.wear('plain', GREY).pipe([[0, 147, 0], [0, 155, 0], [0, 161, 0]], fine ? 0.16 : 0.24, n); if (fine) for (let y = 149; y < 160; y += 1.2) for (const [u, v] of FOUR) p.pipe([[0, y, 0], [u * 0.75, y, v * 0.75]], 0.035, 3);
  for (const [k, y] of [[0, 62.5], [2, 48], [1, 70], [3, 104], [0, 112]]) { const [u, v] = FOUR[k], h = at(y > 85 ? MAST : LEG, y) + 1; p.wear('plain', '#c4c8c8').in(u * h, y, v * h, Math.atan2(v, u)).box(-0.15, -0.55, -0.55, 0.15, 0.55, 0.55, '').out(); }
  const e = fine ? 0.16 : 0.42; p.wear('plain', '#ff4030', { glow: 1 }); for (const [y, h] of [[31.9, 11.4], [66, 4.7], [100.1, 2.6], [139.6, 1.3]]) for (const [u, v] of FOUR) p.box(u * h - e, y, v * h - e, u * h + e, y + 2.2 * e, v * h + e, ''); p.box(-e, 161, -e, e, 161 + 2.2 * e, e, '');
  return p;
}
const tower = async (S, top) => S.group([await S.mesh(lattice(S, true, top), 'the tower, from near'), await S.mesh(lattice(S, false, top), 'the tower, from afar')]), nearer = (dt, clock, cam, g) => { const near = Math.hypot(cam.position.x - TOWER[0], cam.position.z - TOWER[1]) < 190; g.children[0].visible = near; g.children[1].visible = !near; };

/* what stands round its yard: a workshop of old, the television's house of four floors in an elbow, a fence to the street */
const YARD = [3851.2, 931.8, 3854.5, 930.9, 3857.5, 922, 3869.5, 916.5, 3880.5, 920.5, 3893, 952.8, 3884, 951.6, 3867.3, 957.6, 3857, 960.5, 3851.4, 959.2, 3847.6, 946.6], WING = [3846, 907, 3866, 901, 3885, 906.5, 3902, 948, 3893, 954.5, 3879.5, 922, 3869.5, 918, 3856.5, 925.5];
const TV = { floors: 4, ground: 3.9, floor: 3.55, wall: ['plaster', '#ded5bf'], base: ['plaster', '#c9bfa6'], win: ['window', '#e6e8e6'], step: 3.3, band: '#cbc1a8', roof: 'clay' }, SHOP = { floors: 1, ground: 4.6, wall: ['aged', '#d9ceb0'], win: ['window', '#59645f'], step: 3.6, roof: 'clay' };
const wings = S => { const p = S.pile(); for (const r of [[3851.7, 910.8, 3865, 905.8, 3870, 916.3, 3857, 922.5], [3865.6, 906.6, 3882.6, 911.9, 3880, 919.8, 3870.4, 915.9], [3883, 911.7, 3898, 949.2, 3892.2, 951.9, 3880.3, 920.3]]) house(p, r, TV); return S.mesh(p, 'the television\'s house'); };
const RAIL = [[3853.9, 932.6, 3855.2, 936.6], [3856.9, 941.8, 3858.2, 945.8, 3862.6, 958.4, 3867.2, 956.9]];
function yard(S) {
  const p = S.pile(); for (const L of RAIL) for (let i = 0; i + 3 < L.length; i += 2) { const dx = L[i + 2] - L[i], dz = L[i + 3] - L[i + 1], l = Math.hypot(dx, dz), n = Math.max(1, Math.round(l / 3)); p.at(L[i], L[i + 1], dx, dz); for (let k = 0; k <= n; k++) p.wear('plaster', '#d9bf85').box(k * l / n - 0.2, 0, -0.2, k * l / n + 0.2, 2.3, 0.2, 'u'); p.wear('plaster', '#d9bf85').box(0, 0, -0.1, l, 0.7, 0.1, 'ulr').wear('rails', '#4f6f5f').pane(0, 0.7, l, 2.1, 0); }
  p.at(3855.2, 936.6, 1.7, 5.2).wear('sheet', '#3f6f5a').box(0.2, 0.1, -0.05, 5.2, 2.2, 0.05, ''); return S.mesh(p, 'the yard\'s fence');
}

/* ── the glass office of 2009 to 2012: thirteen floors, its broad side along the street ── */
const OFFICE = [3768.6, 503.5, 3789.1, 498.8, 3797.1, 534.8, 3776.6, 539.5], OFFICE_LOT = [3766.4, 500.8, 3800.5, 494.5, 3806.5, 533, 3788.6, 541.6, 3777.8, 541.4], BEHIND = [3780.8, 498.2, 3800.2, 494.6, 3806.2, 531.6, 3783.4, 535.2];
const GLASS = { floors: 13, ground: 5.4, floor: 3.6, wall: ['slabs', '#dccba8'], base: ['slabs', '#7a3f38'], win: ['curtain', '#9ad6cc'], step: 5.1, w: 0.76, h: 2.7, sill: 0.42, deep: 0.3, band: '#d2c09a', shops: '#6f5a56', top: { h: 1.7, tone: '#4f8583', over: 1 }, roof: '#a9aaa4', hut: [9, 7, 4.2] };
const RISE = [['vp-1', frame(4, 5.4, 3.6), 2009.1, 2009.45], ['vp-2', frame(9, 5.4, 3.6), 2009.45, 2009.9], ['vp-3', frame(13, 5.4, 3.6), 2009.9, 2010.9], ['vp', GLASS, 2010.9, 9999]], OFFICE_TIN = [3778.3, 541.2, 3768.0, 500.4, 3789, 495.8];
const office = (S, id, m) => { const p = S.pile(); house(p, OFFICE, m); if (m === GLASS) { p.at(3768.6, 503.5, 8, 36); p.wear('slabs', '#7a3f38').box(17, 4.7, 0, 30, 5.5, 2.2, '').wear('steel', '#c7a55a').box(17, 5.5, 2.0, 30, 5.65, 2.3, ''); for (const a of [17.6, 29.4]) p.wear('slabs', '#5d322d').box(a - 0.4, 0, 0.95, a + 0.4, 4.7, 1.5, 'ut'); p.wear('washed', '#5a4a46'); for (let i = 0; i < 4; i++) p.box(18.3, 0, 0, 28.7, 0.6 - i * 0.15, 0.5 + i * 0.28, 'k');      /* (the kerb lies 1.7 to 2.7 m before this stretch of its front, nearer farther north: the way in keeps off the roadway) */ } return S.mesh(p, id); };

/* ── the polytechnic's railing on Đại Cồ Việt: green sheets behind bars on a low wall, a course of tiles on top; its two gates, the keeper's house, a roof for motorbikes behind it ── */
const WALL = [[3654.6, 1487.6, 3716.6, 1454.4], [3744.6, 1437.4, 3758, 1429.2, 3777, 1418.2, 3798, 1404.4, 3805.6, 1399.4], [3815.6, 1393.4, 3833, 1383.6]], CAMPUS = [3680.5, 1475.5, 3722.8, 1451.8, 3731.5, 1476.8, 3716.4, 1484, 3712, 1494.5, 3697, 1503], CORNER = [3798.6, 1397.4, 3808, 1391.2, 3827.2, 1377.8, 3835.6, 1381, 3847, 1387, 3846, 1403, 3835, 1406, 3805, 1406];
function railing(S) {
  const p = S.pile(); for (const L of WALL) for (let i = 0; i + 3 < L.length; i += 2) {
    const dx = L[i + 2] - L[i], dz = L[i + 3] - L[i + 1], l = Math.hypot(dx, dz), n = Math.max(1, Math.round(l / 8.6)), w = l / n; p.at(L[i], L[i + 1], dx, dz);
    for (let k = 0; k <= n; k++) if (k < n || i + 4 >= L.length) { const a = k * w; p.wear('plaster', '#c9cdca').box(a - 0.24, 0, -0.24, a + 0.24, 2.6, 0.24, 'u').box(a - 0.3, 2.6, -0.3, a + 0.3, 2.72, 0.3, ''); }
    for (let k = 0; k < n; k++) { const a = k * w + 0.24, b = (k + 1) * w - 0.24; p.wear('plaster', '#d3d6d3').box(a, 0, -0.14, b, 0.68, 0.14, 'ulr').wear('sheet', '#2c5a44').box(a, 0.72, -0.06, b, 2.2, -0.02, 'lr').wear('rails', '#33423c').pane(a, 0.68, b, 2.24, 0.06).wear('slate', '#5b5650').quad([a, 2.24, 0.2], [b, 2.24, 0.2], [b, 2.42, 0], [a, 2.42, 0]).quad([b, 2.24, -0.2], [a, 2.24, -0.2], [a, 2.42, 0], [b, 2.42, 0]); }
  }
  // the keeper's house, the pillars at both gates, the long low stone with the college's name
  p.at(3721.6, 1451.8, -0.882, 0.472); p.wear('plaster', '#eceeea').wall(0, 0, 5.4, 2.9, 0.1, [[0.9, 1, 2.1, 2.1], [3.1, 0.9, 4.6, 2.1]], 0.12).box(0, 0, -3, 5.4, 2.9, 0.1, 'fu').wear('window', '#ffffff', { glow: 0.12 }).face(0.9, 1, 2.1, 2.1, -0.02).face(3.1, 0.9, 4.6, 2.1, -0.02).wear('concrete', '#d5d8d4').box(-0.3, 2.9, -3.3, 5.7, 3.06, 0.5, '');
  p.at(3743.8, 1439.6, -0.872, 0.49).wear('slabs', '#cfc4b0').box(0, 0, -0.45, 9.4, 1.5, 0.05, 'u').wear('slabs', '#b5a994').box(-0.15, 1.5, -0.55, 9.55, 1.62, 0.15, '').wear('plain', '#ffffff').sign('b_truong', 0.6, 0.72, 0.07, 8.2).wear('hedge', '#c9dcae').box(0, 0, 0.1, 9.4, 0.45, 0.8, 'uk');
  p.wear('steel', '#c9cccb'); for (const [x, z, a, l] of [[3722.6, 1451.4, 0, 6.6], [3806.2, 1398.8, 0, 8.4]]) { p.at(x, z, 0.86, -0.51).box(0, 0.9, -0.05, l, 1.02, 0.05, '').box(-0.25, 0, -0.2, 0.15, 1.15, 0.2, 'u'); }
  // the roof over the motorbikes
  p.at(3683, 1478.4, 19, -10.2); p.wear('sheet', '#d3d9da').quad([0, 3.4, 23.4], [21.6, 3.4, 23.4], [21.6, 4.6, 11.5], [0, 4.6, 11.5]).quad([0, 4.6, 11.5], [21.6, 4.6, 11.5], [21.6, 3.4, 0], [0, 3.4, 0]).shade(0.35).quad([21.6, 3.36, 23.4], [0, 3.36, 23.4], [0, 4.56, 11.5], [21.6, 4.56, 11.5]).quad([21.6, 4.56, 11.5], [0, 4.56, 11.5], [0, 3.36, 0], [21.6, 3.36, 0]).shade(1).wear('steel', '#8d979c'); for (let a = 0.3; a < 21.6; a += 5.25) for (const d of [0.2, 11.5, 23.2]) p.box(a - 0.06, 0, d - 0.06, a + 0.06, d > 5 && d < 20 ? 4.5 : 3.4, d + 0.06, 'ut');
  return S.mesh(p, 'the polytechnic\'s railing');
}

/** what the city clears for them */
export const plots = when => [YARD, BEHIND, CAMPUS, CORNER, ...(when >= 2004.5 ? [WING] : []), ...(when >= 2008.6 ? [OFFICE_LOT] : [])];
export const netOf = when => [...(when >= 2002.3 ? FOUR.map(([u, v]) => { const x = TOWER[0] + (u * C - v * S_) * 16, z = TOWER[1] + (u * S_ + v * C) * 16; return [0, 1.9, [x, z, x + 0.1, z]]; }) : [[1, 0, [3854, 938, 3868, 933.5, 3872, 945, 3858, 950]]]), ...RAIL.map(l => [0, 0.2, l]), [0, 0.2, [3855.2, 936.6, 3856.9, 941.8]], ...WALL.map(l => [0, 0.3, l]), [1, 0, [3716.8, 1454.4, 3721.6, 1451.8, 3723, 1454.4, 3718.2, 1457]], [0, 0.4, [3735.6, 1444.2, 3743.8, 1439.6]], ...(when >= 2008.6 ? [[0, 0.2, when < 2010.9 ? OFFICE_TIN : [...OFFICE, OFFICE[0], OFFICE[1]]]] : []), ...(when >= 2004.5 ? [[0, 0.2, [3851.7, 910.8, 3857, 922.5, 3870, 916.3, 3880.3, 920.3, 3892.2, 951.9]]] : [])];
export const massesOf = when => [...(when >= 2004.5 ? [[14.6, [3851.7, 910.8, 3865, 905.8, 3883, 911.7, 3898, 949.2, 3892.2, 951.9, 3880.3, 920.3, 3870, 916.3, 3857, 922.5]]] : []), ...(when >= 2009.1 ? [[when < 2009.45 ? 16 : when < 2009.9 ? 34 : 49, OFFICE]] : [])];
export const CUTS = [2002.3, 2004.5, 2008.6, 2009.1, 2009.45, 2009.9, 2010.9];
export const PARTS = [
  { id: 'xuong-van-ho', at: [3863, 941], far: 260, to: 2001.8, make: o => { const p = o.S.pile(); house(p, [3854, 938, 3868, 933.5, 3872, 945, 3858, 950], SHOP); return o.S.mesh(p, 'the workshop'); } },
  { id: 'thap-1', at: TOWER, far: 2400, from: 2002.3, to: 2003.6, make: o => tower(o.S, 65), tick: nearer }, { id: 'thap', at: TOWER, far: 2400, from: 2003.6, make: o => tower(o.S, 161), tick: nearer },
  { id: 'nha-thap', at: [3876, 926], far: 420, from: 2004.5, make: o => wings(o.S) }, { id: 'san-thap', at: [3857, 945], far: 260, from: 2002.3, make: o => yard(o.S) },
  ...RISE.map(([id, m, from, to]) => ({ id, at: [3783, 519], far: m.floors > 8 ? 1000 : 500, from, to, make: o => office(o.S, id, m) })), { id: 'ton-vp', at: [3772, 520], far: 260, from: 2008.6, to: 2010.9, make: o => o.S.mesh(hoard(o.S.pile(), OFFICE_TIN, '#4c7ea6'), 'its hoarding') },
  { id: 'rao-bk', at: [3740, 1440], far: 420, make: o => railing(o.S) },
];
