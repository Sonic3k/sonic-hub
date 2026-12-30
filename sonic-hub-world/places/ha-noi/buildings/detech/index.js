/* Đại học FPT in toà nhà Detech, 8 Tôn Thất Thuyết, and the piece of the street round it, as they were on six days from
   autumn 2008 to autumn 2014: fields and a neighbour half built, pits, frames, ministries. The stage follows the moment's date
   (plan.js, STAGES); the city gives way to all of it (engine/city/city.js, give): its houses, its trees, what it puts on the
   street, and part of its traffic. Notes: data/EVIDENCE.md. */
import * as T3 from 'three';
import { FRAME, RING, STREET, LAMPS, LAMP_V, LAMP_H, STAGES, drill, home, inside, out, rect, ringOut, solids, stageOf, step, trees } from './plan.js';
import { Cuts, Lot, paints, pictures } from './mason.js';
import { ground, groundPaint, street, weeds } from './ground.js';
import { PORCH, bikes, people, school } from './school.js';
import { quarter } from './quarter.js';
import { signs } from './signs.js';

const G = FRAME.ground, ring = ringOut(RING), area = R => ({ rings: [ringOut(R)], box: null });
const boxed = p => { const r = p.rings[0], xs = r.filter((_, i) => i % 2 === 0), zs = r.filter((_, i) => i % 2); p.box = [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)]; return p; };
/** where one may go that is no walk of the city's: the yard before the front, the porch, the lane, the way round behind the wing, the yard behind with its shed, the way round the west end, the walk past the next house, the green between the roadways, the verge across. (The first is a square to the map: engine/world/foot.js takes a site into the streets by such a one) */
const AREAS = [[33, 6]].map(([u, v]) => { const [x, z] = out(u, v); return [x - 0.4, z - 0.4, x + 0.4, z + 0.4]; }).concat([rect(-3, 8.4, 91, 13.45), rect(0.3, 1.75, 29, 8.6), rect(28, 2.1, 37.6, 8.6), [PORCH.o0 + 0.15, PORCH.back + 0.55, PORCH.o1 - 0.15, PORCH.back + 0.55, PORCH.o1 - 0.15, 3, PORCH.o0 + 0.15, 3], rect(36.4, 1.75, 73, 8.6), rect(70.8, -7.9, 76.8, 8.8), [72.9, 8.8, 76.8, 8.8, 76.8, -51.6, 50.6, -51.6, 35.3, -46.8, 35.3, -41, 40.9, -46.5, 65.3, -46.5, 71, -40.8, 72.9, -40.8],
  [28.5, -29.5, 28.5, -35.4, 35.4, -35.4, 35.4, -54.1, -9.4, -42.9, -8.6, -29.5], [35.3, -46.8, 50, -51.6, 48.7, -57.5, 35.3, -54.1], rect(-8.6, -33.5, -4.9, 9), rect(91, 6.9, 166, 13.45), rect(-67, 21.1, 176, 30.3), rect(22, 38.8, 212, 45.8)].map(area).map(boxed));
const floor = (x, z) => { const [u, v] = home(x, z); if (u > PORCH.o0 - 0.3 && u < PORCH.o1 + 0.3 && v > PORCH.back && v < PORCH.face + 1.65) return G + (v < PORCH.face ? PORCH.floor : PORCH.floor - 0.161 * (Math.floor((v - PORCH.face) / 0.33) + 1)); if (v > 20.8 && v < 30.6) return G + 0.18; return G + 0.15; };
/** the ways of the street as they were laid: two lanes each way, the green ten metres wide between them (the map draws three and a hedge) */
/* Whatever meets the two roadways (the gaps in the green where one turns round, Phạm Hùng, the side streets) is brought along to where they were laid, else it ends short of them; a point on the edge of one of the city's squares stays on that
   edge, where the next square's piece finds it. Both were left out until 26/12/2026: the street was a row of dead ends, and nobody drove by the school. The map has it on a bridge for some metres (barred, 8), over a ditch that is under the ground: it goes through */
const rim = q => Math.abs(q) < 0.06 || Math.abs(q - 200) < 0.06, THIS = 'Phố Tôn Thất Thuyết';
const ways = drilling => ([kind, half, name, p], T) => {
  const its = name === THIS && kind & 4, o = []; let m = 0, n = 0, moved = false;
  for (let i = 0; i < p.length; i += 2) {
    const [u, v] = home(p[i] + T.i * 200, p[i + 1] + T.j * 200), k = Math.max(0, Math.min(1, (u + 262) / 30)) * Math.max(0, Math.min(1, (424 - u) / 30)), d = its || Math.abs(v - 19.2) < 1.6 || Math.abs(v - 33.2) < 1.7 ? ((v < 26 ? (drilling ? 18.8 : 17.1) : 34.6) - v) * k : 0; m += u; n++; if (d) moved = true;
    if (rim(p[i])) o.push(p[i], p[i + 1] + d / Math.cos(FRAME.turn)); else if (rim(p[i + 1])) o.push(p[i] + d / Math.sin(FRAME.turn), p[i + 1]); else { const [x, z] = out(u, v + d); o.push(x - T.i * 200, z - T.j * 200); }
  }
  if (!its) {                                                                                         // (a side street goes its own way up to the last few metres and turns to where the roadway was only there: brought over whole, one of them ran over the walk beside it)
    if (!moved) return null; const q = [], far = i => Math.hypot(o[i] - p[i], o[i + 1] - p[i + 1]) > 1.5;
    for (let i = 0; i < o.length; i += 2) { q.push(o[i], o[i + 1]); if (i + 3 >= o.length || far(i) === far(i + 2)) continue; const l = Math.hypot(p[i + 2] - p[i], p[i + 3] - p[i + 1]), f = far(i) ? 5 / l : 1 - 5 / l; if (l > 9) q.push(p[i] + (p[i + 2] - p[i]) * f, p[i + 1] + (p[i + 3] - p[i + 1]) * f); }
    return [kind, half, name, q];
  } m /= n;
  return [kind & ~8, m > -240 && m < 400 ? (drilling && home(p[0] + T.i * 200, p[1] + T.j * 200)[1] < 26 ? 1.9 : 3.7) : half, name, o];                  // (the coaches wait at the kerb: one lane goes by them)
};
const FEW = { '2008-10': 0.30, '2009-12': 0.45, '2010-07': 0.55, '2012-06': 0.8, '2013-11': 0.95, '2014-10': 1 };
/** what is in the way on the city's own walks: the fence and the hut next door, huts, walls */
const SHUT = n => [rect(91, 5.6, 165.4, 6.4), rect(-0.4, 0, 26.4, 1.6), rect(36.4, 0, 70.4, 1.6), ...(n < 3 ? [rect(-43.4, 6.2, -1, 7.4)] : []), ...(n > 0 && n < 3 ? [rect(20, 46.1, 226, 47.2)] : []), ...(n < 3 ? [[241, 40, 252, 40, 330, 245, 280, 245]] : [])].map(ringOut);
/** what stands on his way within its own: the steel stair, the bed and the steps behind the school; the hut at the next plot's corner; the way round the west end once the pit is dug; later the coffee house, the keeper's box,
    the end of the shed that came down, the ground behind the wall that was set nearer */
const WAY = n => [rect(3.9, -32.4, 12.1, -29), rect(9.2, -36.7, 19.4, -35.4), rect(32.5, -38.1, 35.8, -34.9), ...(n ? [rect(-9.6, -45, 0.3, 8.2)] : [rect(91.7, 4.4, 96.5, 9.2)]),
  ...(n < 3 ? [] : [rect(-6.5, 0.9, 8.4, 7.1), rect(66.9, 3.2, 70.6, 6.8), [-9.6, -29.3, 0.4, -29.3, 0.4, -39.2, 13, -44.3, 27.4, -48.1, 27.2, -51.1, 49.2, -57.1, 49.2, -60, -9.6, -60]])];
let way = WAY(0);
const plots = new Map();

export default {
  id: 'detech', name: 'Đại học FPT · toà Detech', ring, at: out(60, 20), reach: 560,
  walk: { area: AREAS, floor, shut: (x, z) => { const [u, v] = home(x, z); return way.some(R => inside(R, u, v)); } }, stage: stageOf,
  plot(id) {
    if (!plots.has(id)) { const n = step(id), a = FRAME.turn; plots.set(id, { ring, stage: id, solid: solids(id), street: ringOut(STREET), few: FEW[id.slice(0, 7)], ways: ways(drill(id)), shut: SHUT(n), lamps: LAMPS.flatMap(u => [-2.3, 2.3].map(d => { const [x, z] = out(u, LAMP_V + d); return [x, LAMP_H - 0.2, z, 4.2]; })), bikes: bikes(id).map(([u, v, w, q]) => [...out(u, v), w - a, q]), people: people(id).map(([u, v, w, how, green, y]) => [...out(u, v), y, w - a, how, 7, green ? 'drill' : '']) }); }
    return plots.get(id);
  },
  async make({ city, base, stage }) {
    const pics = await pictures(base), g = new T3.Group(), M = new Lot(), R = new Lot(), X = new Cuts(); g.position.set(FRAME.x, G, FRAME.z); g.rotation.y = FRAME.turn; g.name = 'detech ' + stage;
    street(M, R, X, stage); weeds(M, X, stage); school(M, X, stage); quarter(M, X, stage);
    const earth = ground(stage), faces = M.mesh('quarter faces'), road = R.mesh('quarter road'), cuts = X.mesh('quarter cuts'), words = signs(stage); g.add(earth, road, faces, cuts, words); await city.dress(g, ring, this.plot(stage), 'detech');
    const P = paints(city, pics); faces.material = P.solid; cuts.material = P.cut; road.material = P.solid.clone(); Object.assign(road.material.uniforms, P.solid.uniforms); road.material.polygonOffset = true; road.material.polygonOffsetFactor = -1; road.material.polygonOffsetUnits = -4; earth.material = groundPaint(city, pics, earth.userData.map); g.userData.own = [P.solid, P.cut, road.material, earth.material, earth.userData.map];
    return g;
  },
  here(id, o, city) { way = WAY(step(id)); city.plant('detech', trees(id).map(([u, v, k, h, q]) => [...out(u, v), k, h, q]), this.plot(id)).catch(e => console.warn('detech, its trees:', e && e.message || e)); },
  away(city) { city.plant('detech', null); },
  STAGES,
};
