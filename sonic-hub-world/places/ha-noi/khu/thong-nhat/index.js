/* Thống Nhất park, Thiền Quang lake and the streets round them, 1998 to 2018. Its ground: data/khu/thong_nhat.py; what stands on it: the files beside this one, each with what it rests on. */
import { stuff } from '../../../../engine/city/stuff.js';
import { VAT } from '../vat.js';
import { mainGate, rails, pierced, GATE, ax } from './cong.js';
import * as B from './cong-phu.js';
import * as V from './vuon.js';
import * as H from './ho.js';
import * as T from './tau.js';
import * as W from './phia-tay.js';
import * as Q from './thien-quang.js';
import * as K from './kim-lien.js';
import * as R from './duong-sat.js';
import * as E from './phia-dong.js';
import * as M from './pho-moi.js';

/** what of a thing that stands in rows closes the way: half its width, half its length */
const FOOT = { den: [0.2, 0], cau: [0.2, 0], ghe: [0.3, 0.8], ghetrang: [0.3, 0.75], thung: [0.3, 0], coc: [0.15, 0], tung: [0.55, 0], bui: [0.6, 0], xich: [0.1, 0], dencao: [0.2, 0], chong: [0.5, 0] }, SHINE = { den: [3.3, 1.5], cau: [3.6, 2.2], coc: [0.8, 0.35], dencao: [8.4, 5.5] };
const rowsAt = (D, when) => D.rows.filter(r => when >= r[7] && when < r[8]);
/* things that are other than they were: each a part for every stretch of years */
const spans = (id, at, far, cuts, make, more = {}) => cuts.map((c, i) => ({ id: id + '-' + c, at, far, from: i ? c : 0, to: cuts[i + 1] ?? 9999, make, ...more })), live = { tick: (dt, clock, cam, l) => l.tick(dt, clock, cam), setHour: (id, l) => l.setHour && l.setHour(id) };
const HOUSES = Q.HOUSES; let now = 2013.44;
export default {
  id: 'thong-nhat', name: 'Công viên Thống Nhất và hồ Thiền Quang', file: 'khu/thong-nhat.json', at: [3470, 760], box: [2980, 74, 3990, 1560], reach: 420, names: [['Hồ Thiền Quang', 3440, 135], ['Công viên Thống Nhất', 3500, 690]],
  stuff: (C, base) => stuff(C, base + 'khu/'),
  /** what the ground is told besides: where nobody walks, what shines, what stands in the light's way */
  lay(D, when, C) {
    const net = [...V.netOf(when), ...W.netOf(when), ...B.netOf(), ...E.netOf(when), ...M.netOf(D, when)], lamps = []; now = when; C.dip = when >= K.TUNNEL ? K.dip(D) : null; if (when >= K.TUNNEL) for (const [, x, y, z] of K.lampsOf(D)) lamps.push([x, 9 + y, z, 14]); for (const l of D.lines.go) net.push([0, 0.2, l]); if (when >= K.FOOTBRIDGE) for (const r of K.footStairs()) net.push([2, 0, r]); for (const L of [...D.lines.rao, ...D.lines.raogach]) net.push([0, 0.3, L]);
    for (const a of [-14, -5, 5, 14]) for (const [d, y, s] of [[2.4, 7.2, 15], [-4, 6.6, 9]]) lamps.push([GATE[0] - 0.9306 * a - 0.366 * d, y, GATE[1] + 0.366 * a - 0.9306 * d, s]);      // (lamps under the slab of the main gate)
    for (const [a0, a1] of [[-13.65, -11.25], [-7.35, -6.6], [-2.7, -1.95], [1.95, 2.7], [6.6, 7.35], [11.25, 13.65]]) { const f = (a, d) => [GATE[0] - 0.9306 * a - 0.366 * d, GATE[1] + 0.366 * a - 0.9306 * d]; net.push([1, 0, [...f(a0 - 0.2, 0.2), ...f(a1 + 0.2, 0.2), ...f(a1 + 0.2, -2.8), ...f(a0 - 0.2, -2.8)]]); }
    for (const r of rowsAt(D, when)) { const f = FOOT[r[0]], s = SHINE[r[0]]; if (f) { const c = Math.cos(r[4]) * f[1], q = Math.sin(r[4]) * f[1]; net.push([0, f[0], [r[1] - c, r[3] - q, r[1] + c + 0.01, r[3] + q]]); } if (s) lamps.push([r[1], s[0], r[3], s[1]]); }
    return { net, lamps, masses: [...V.massesOf(when), ...W.massesOf(when), ...E.massesOf(when), [9, [...ax(-157.5, -21), ...ax(-157.5, 12), ...ax(-162, 12), ...ax(-162, -21)]]], plots: HOUSES.filter(h => when >= (h.from ?? 0) && when < (h.to ?? 9999)).map(h => D.lot[h.id.slice(4)]).filter(Boolean).concat(Q.YARDS, E.plots(when)), noWay: M.noWay(D, when), sign: [HOUSES.filter(h => when >= (h.from ?? 0)).length, when < 2001, when < 2010.5, when < 2011, when < K.TUNNEL, when < M.CUT, when < M.OPEN, E.CUTS.filter(y => when >= y).length].join() };
  },
  /** the city without it: no road dives, no gate is shut */
  leave(C) { C.dip = C.bars = null; },
  walk: { area: [...H.BRIDGES.map(B => H.ringOf(B)), K.footRing()].map(r => { const xs = r.filter((_, i) => i % 2 === 0), zs = r.filter((_, i) => i % 2); return { rings: [r], box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)] }; }), floor(x, z, y = -13.4) { if (x > 3930 && z < 1300 && now >= K.FOOTBRIDGE) { const h = K.footFloor(x, z, y + 13.4); if (h !== null) return -13.4 + h; } for (const B of H.BRIDGES) { const y = H.deck(B, x, z); if (y != null) return -13.4 + y; } return -13.4; }, shut: (x, z, y, free) => y < -10.4 && !free(x, z) && !H.BRIDGES.some(B => H.deck(B, x, z) != null), speed: 1.6 },
  under: { den: [0.75, 0.75, 0.5], cau: [0.75, 0.75, 0.5], ghe: [2.2, 1.2, 0.6], ghetrang: [2.0, 1.1, 0.5], thung: [0.9, 0.9, 0.55], coc: [0.5, 0.5, 0.5], tung: [2.2, 2.2, 0.6], bui: [2.1, 2.1, 0.6] },
  parts: [
    ...spans('cong', GATE, 620, [1998, 2003.2], o => mainGate(o.S, o.when)),
    ...spans('cong-phu', [3650, 1050], 1100, [1998, 2010], o => B.gates(o.S, o.when)),
    { id: 'rao', at: [3600, 860], far: 1500, make: o => rails(o.S, o.D.lines.rao) },
    { id: 'rao-gach', at: GATE, far: 500, make: o => pierced(o.S, o.D.lines.raogach) },
    { id: 'vat-1', at: [3550, 700], far: 1500, to: 2010.5, make: o => o.S.strew(VAT(o.S), rowsAt(o.D, o.when)), ...live }, { id: 'vat-2', at: [3550, 700], far: 1500, from: 2010.5, to: 2011, make: o => o.S.strew(VAT(o.S), rowsAt(o.D, o.when)), ...live }, { id: 'vat-3', at: [3550, 700], far: 1500, from: 2011, to: M.OPEN, make: o => o.S.strew(VAT(o.S), rowsAt(o.D, o.when)), ...live }, { id: 'vat-4', at: [3550, 700], far: 1500, from: M.OPEN, make: o => o.S.strew(VAT(o.S), rowsAt(o.D, o.when)), ...live },
    { id: 'dai-phun', at: [3460, 577], far: 460, make: o => V.fountain(o.S) }, { id: 'be-tron', at: [3500, 471], far: 260, make: o => V.pool(o.S) }, { id: 'gian', at: [3700, 775], far: 420, make: o => V.pergolas(o.S) }, ...spans('nha', [3545, 410], 420, [1998, 2001], o => V.halls(o.S, o.when)), { id: 'du-quay', at: [3420, 560], far: 420, make: o => V.rides(o.S) }, ...spans('san', [3512, 702], 420, [1998, 2008.3], o => V.square(o.S, o.when)),
    ...spans('cau', [3450, 950], 900, [1998, 2010.5], o => H.bridges(o.S, o.when)), { id: 'ben', at: [3560, 1050], far: 900, make: o => H.shore(o.S, o.when) }, { id: 'thien-nga', at: [3800, 1180], far: 700, make: o => H.boats(o.S, o.D, o.when), ...live },
    { id: 'ray', at: [3600, 1000], far: 1200, make: o => T.track(o.S, o.D) }, { id: 'ta-vet', at: [3600, 1000], far: 1200, make: o => T.sleepers(o.S, o.D), ...live }, { id: 'tau', at: [3600, 1000], far: 1200, make: o => T.train(o.S, o.D), ...live }, { id: 'ga-tau', at: T.HALT, far: 360, make: o => o.S.mesh(T.halt(o.S, o.D).p, 'the halt') },
    ...spans('xiec', [3235, 543], 900, [1998, 2008], o => W.circus(o.S, o.when)), ...spans('xiec-mat', [3222, 513], 420, [1998, 2010], o => W.circusFront(o.S, o.when)), { id: 'ten-nit', at: [3288, 500], far: 320, make: o => W.tennis(o.S) }, ...spans('lo-dat', [3282, 664], 420, [1998, 2008.4], o => W.lot(o.S, o.when)),
    { id: 'cung-tn', at: Q.ISLET, far: 700, make: o => Q.palace(o.S, o.D) }, { id: 'chua', at: Q.GATES, far: 260, make: o => Q.pagodas(o.S) }, { id: 'chua-nha', at: [3305, 232], far: 340, make: o => Q.halls(o.S) }, ...HOUSES,
    ...E.PARTS, ...M.parts(rails),
    { id: 'ham', at: [3650, 1440], far: 760, from: K.TUNNEL, make: o => K.trench(o.S, o.D) }, { id: 'ham-den', at: [3650, 1440], far: 620, from: K.TUNNEL, make: o => o.S.strew({ codoi: { near: K.doubleLamp(o.S), far: null, at: 520, to: 520, max: 20 } }, K.lampsOf(o.D)), ...live }, { id: 'cong-truong-kl', at: [3650, 1440], far: 620, from: K.WORKS, to: K.TUNNEL, make: o => K.site(o.S, o.D, o.when) }, { id: 'cau-bo-hanh', at: [3960, 1260], far: 700, from: K.FOOTBRIDGE, make: o => K.footbridge(o.S) },
    { id: 'duong-sat', at: [3300, 960], far: 1300, make: o => R.track(o.S, o.D) }, ...spans('tuong-ray', [3300, 960], 900, [1998, 2006], o => R.wall(o.S, o.D, o.when)), { id: 'chan-tau', at: [3400, 1000], far: 900, make: o => R.huts(o.S, o.D) }, ...spans('tau-chay', [3320, 960], 1100, [1998, 2002, 2007, 2010.5, 2015.2], o => R.line(o), live),
  ],
};
