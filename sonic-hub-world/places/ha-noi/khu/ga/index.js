/* Hà Nội station: its front on Lê Duẩn, the forecourt, the halls within, platforms, yard and trains, 1998 to 2018. Its ground: data/khu/ga.py; what stands on it: the files beside this one. */
import { stuff } from '../../../../engine/city/stuff.js';
import { O, P, uv, LIFT, FLOOR, EDGES, STAGE, TIDY } from './nen.js';
import * as M from './mat.js';
import * as I from './sanh.js';
import * as Y from './san.js';
import { VAT, FOOT, SHINE } from './vat.js';
import { KINDS, LINE, SEAM, lower, ofYear, overs, running, rails } from '../tau.js';
import { parts as houses } from '../nha.js';
import * as A from './doi-dien.js';

let now = 2013.44;
const rowsAt = (D, when) => D.rows.filter(r => when >= r[7] && when < r[8]), live = { tick: (dt, clock, cam, l) => l.tick(dt, clock, cam), setHour: (id, l) => l.setHour && l.setHour(id) };
const spans = (id, at, far, cuts, make, more = {}) => cuts.map((c, i) => ({ id: id + '-' + c, at, far, from: i ? c : 0, to: cuts[i + 1] ?? 9999, make, ...more }));
/* the railway's own houses north of the gate; the long one at the southern end: [a from, a to, storeys, manner] */
const ROW = { n21: [75.3, 87.4, 2, '#e6d3a0'], n22: [87.4, 109.5, 2, '#e2cd96'], n23: [109.5, 149.3, 2, '#e6d3a0'], s1: [-126.4, -77, 2, '#e4cd90'] };
const flank = (id, [a0, a1, n, tone], tidy) => { const r = [...P(-a0, -19.5), ...P(-a0, -4.6), ...P(-a1, -4.6), ...P(-a1, -19.5)]; return [id, r, { floors: n, ground: 4.7, floor: 4.2, step: 3.7, w: 0.46, h: 2.1, sill: 1.0, wall: ['plaster', tidy ? '#efdca2' : tone], win: ['louvre', '#6a4a34'], band: '#ecdcae', top: { h: 0.5, tone: '#e9d9ac', over: 0.45 }, roof: '#8f8c84' }]; };
const HOLES = [];
/** the trains that stand about: engines at the head of the longest rows */
const coachesAt = (D, when) => D.coaches.filter(c => when >= c[3] && when < c[4]).map(([t, u, k]) => { const [x, z] = P(u, D.at[t]); return [k, x, 0.17, z, Math.atan2(0.8949, 0.4463) + (t % 2 ? 0 : Math.PI)]; });
const enginesAt = (D, when) => { const k = ofYear(when)[0]; return [[k, ...((q => [q[0], 0.17, q[1]])(P(-166, D.at[3]))), 2.0327], [when < 2009 ? 'd9e' : 'd12e', ...((q => [q[0], 0.17, q[1]])(P(103, D.at[9]))), 2.0327], ['d11h', ...((q => [q[0], 0.17, q[1]])(P(-8, D.at[11]))), 2.0327]]; };
const KEEP = [['c98', 'c03', 'c09', 'c13', 'c15'], ['d9e', 'd12e', 'd11h', 'd19e']], eras = [1998, 2003, 2007, 2011, LIFT, 2016];
const train = o => { const rows = [...coachesAt(o.D, o.when), ...enginesAt(o.D, o.when)], n = [...KEEP[0], ...KEEP[1]].filter(k => rows.some(r => r[0] === k)); return o.S.strew(KINDS(o.S, n), rows); };
/** walls as they stand in the light's way, thin: what lies within keeps some of the sky (sanh.js) */
const wall = (h, a0, d0, a1, d1, t = 0.5) => { const l = Math.hypot(a1 - a0, d1 - d0), x = -(d1 - d0) / l * t, y = (a1 - a0) / l * t; return [h, [...P(-(a0 + x), d0 + y), ...P(-(a1 + x), d1 + y), ...P(-(a1 - x), d1 - y), ...P(-(a0 - x), d0 - y)]]; };
export default {
  id: 'ga', name: 'Ga Hà Nội', file: 'khu/ga.json', at: O, box: [2540, -480, 2990, 400], reach: 420,
  stuff: (C, base) => stuff(C, base + 'khu/'),
  lay(D, when) {
    now = when; const net = I.netOf((u, v) => P(u, v)), lamps = [], M_ = [];
    for (const r of rowsAt(D, when)) { const f = FOOT[r[0]], s = SHINE[r[0]]; if (f) { const c = Math.cos(r[4]) * f[1], q = Math.sin(r[4]) * f[1]; net.push([0, f[0], [r[1] - c, r[3] - q, r[1] + c + 0.01, r[3] + q]]); } if (s) lamps.push([r[1], s[0] + r[2], r[3], s[1]]); }
    for (const [, x, , z] of coachesAt(D, when)) net.push([0, 1.5, [x - 0.4463 * 10, z - 0.8949 * 10, x + 0.4463 * 10, z + 0.8949 * 10]]);
    for (let a = -50; a <= 50; a += 10) lamps.push([...((q => [q[0], 4.2, q[1]])(P(-a, 1.4))), 5]); for (const u of [-10, -5, 0, 5, 10]) lamps.push([...((q => [q[0], 4.2, q[1]])(P(u, 4.6))), 5]);
    if (when >= LIFT) { for (const [v1, v0] of EDGES) for (let u = -168; u < 112; u += 18) lamps.push([...((q => [q[0], 5.2, q[1]])(P(u, (v1 + v0) / 2))), 6]); } if (when >= 2010.5) for (let u = -170; u < 112; u += 16) lamps.push([...((q => [q[0], 4.2, q[1]])(P(u, -25.5))), 6]); else for (const u of [-42, -28, 24, 40]) lamps.push([...((q => [q[0], 4, q[1]])(P(u, -23.5))), 5]);
    for (const s of [-1, 1]) { M_.push(wall(17, s * 12.6, -23, s * 12.6, -2.2), wall(15, s * 13.6, -7.4, s * 49, -7.4), wall(15, s * 13.6, -17.6, s * 49, -17.6)); const [a, b] = s < 0 ? [-56, -50.4] : [50.4, 56]; M_.push([15, [...P(-a, -18), ...P(-a, -4.6), ...P(-b, -4.6), ...P(-b, -18)]]); } M_.push(wall(18, -12.6, -2.4, 12.6, -2.4), wall(18, -12.6, -23.2, 12.6, -23.2));
    for (const [a0, a1, n] of Object.values(ROW)) M_.push([9, [...P(-a0, -19), ...P(-a0, -4.9), ...P(-a1, -4.9), ...P(-a1, -19)]]); for (const [a0, a1] of [[57.4, 60], [65.2, 75.3], [-77, -67.4], [-62.2, -56.9]]) M_.push([9, [...P(-a0, -19), ...P(-a0, -5), ...P(-a1, -5), ...P(-a1, -19)]]);
    net.push(...A.netOf(D, when)); M_.push(...A.masses(D, when)); return { net, lamps, masses: M_, plots: A.plots(D, when), sign: [STAGE(when), TIDY(when), when < 2010.5, eras.findLastIndex(e => when >= e), A.masses(D, when).map(m => m[0])].join() };
  },
  walk: { area: [{ rings: [], box: [0, 0, 0, 0] }].flatMap(() => { const r = [...P(-186, -92), ...P(126, -92), ...P(126, 8), ...P(-186, 8)], xs = r.filter((_, i) => i % 2 === 0), zs = r.filter((_, i) => i % 2); return [{ rings: [r], box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)] }]; }), floor(x, z, y = -13.4) { const [u, v] = uv(x, z); return u > -186 && u < 126 && v > -92 && v < 8 ? -13.4 + Y.floorAt(u, v, y + 13.4, now) : -13.4; }, shut: (x, z, y, free) => y < -10.4 && !free(x, z), speed: 1.6 },
  under: { cot3: [1.1, 1.1, 0.45], cotsan: [0.5, 0.5, 0.45], cotcao: [0.8, 0.8, 0.5], ghesat: [2.5, 0.8, 0.45], ghesan: [2.5, 0.8, 0.45], xekeo: [2.0, 1.1, 0.5], thungxe: [2.1, 0.9, 0.5], cocdo: [1.4, 0.5, 0.5], cocda: [0.35, 0.35, 0.4], thung: [0.9, 0.9, 0.5] },
  parts: [
    ...A.PARTS,
    ...spans('giua', O, 1100, [1998, 2003, LIFT], o => M.middle(o.S, o.when)), ...spans('bang', O, 620, [1998, 2004.3, 2006.4, 2010, LIFT - 0.15, 2016], o => M.boards(o.S, o.when)), ...spans('mai', O, 700, [1998, LIFT], o => M.canopy(o.S, o.when)),
    ...[1, -1].flatMap(s => [...spans('canh' + s, P(-31 * s, -10), 900, [1998, LIFT], o => M.wing(o.S, o.when, s)), ...spans('dau' + s, P(-53 * s, -10), 900, [1998, LIFT], o => M.end(o.S, o.when, s)), ...spans('cong' + s, P(-66 * s, -10), 620, [1998, LIFT], o => M.gateHouse(o.S, o.when, s))]),
    { id: 'sanh', at: P(0, -12), far: 130, make: o => I.hall(o.S, o.when) }, { id: 'doi', at: P(-32, -12), far: 110, make: o => I.waiting(o.S, o.when) }, { id: 've', at: P(32, -12), far: 110, make: o => I.tickets(o.S, o.when) },
    ...Object.entries(ROW).flatMap(([id, q]) => spans('nha-' + id, P(-(q[0] + q[1]) / 2, -12), 620, [1998, LIFT], o => { const [, r, m] = flank(id, q, TIDY(o.when)); return houses([[id, O, m]])[0].make({ ...o, D: { nha: { [id]: r } } }); })),
    { id: 'ray', at: P(0, -60), far: 1000, make: o => rails(o.S, o.D.lines.ray, 'the tracks', overs(o.D, o.when)) },
    { id: 'mai-1', at: P(0, -50), far: 620, to: 2010.5, make: o => Y.shelters(o.S, o.when) }, { id: 'mai-2', at: P(0, -50), far: 620, from: 2010.5, to: LIFT, make: o => Y.shelters(o.S, o.when) }, { id: 'mai-dai', at: P(0, -26), far: 620, from: 2010.5, to: LIFT, make: o => Y.roofLong(o.S, o.when) }, { id: 'mai-dai-2', at: P(0, -26), far: 620, from: LIFT, make: o => Y.roofLong(o.S, o.when) }, { id: 'mai-moi', at: P(0, -60), far: 800, from: LIFT, make: o => Y.roofs(o.S) }, ...spans('cau', P(0, -50), 800, [LIFT, 2016], o => Y.walkways(o.S, o.when)).map(p => ({ ...p, from: Math.max(p.from, LIFT) })),
    ...eras.map((e, i) => ({ id: 'vat-' + e, at: P(0, -30), far: 420, from: i ? e : 0, to: eras[i + 1] ?? 9999, make: o => o.S.strew(VAT(o.S), rowsAt(o.D, o.when)), ...live })),
    ...eras.map((e, i) => ({ id: 'toa-' + e, at: P(0, -70), far: 900, from: i ? e : 0, to: eras[i + 1] ?? 9999, make: train, ...live })),
    ...[1998, 2002, 2007, 2010.5, 2015.2].map((e, i, a) => ({ id: 'tau-' + e, at: P(0, -33), far: 700, from: i ? e : 0, to: a[i + 1] ?? 9999, make: o => running(o.S, o.C, o.when, { id: 'ga', line: o.D.lines.qua, to: c => c - LINE.joint, from: s => s + LINE.joint, mine: c => c >= SEAM, low: lower(overs(o.D, o.when).get(o.D.lines.ray.length)) }), ...live })),
  ],
};
