/* Đại học FPT in toà nhà Detech, 8 Tôn Thất Thuyết, and the piece of the street round it, as they were on six days from
   autumn 2008 to autumn 2014: fields and a neighbour half built, pits, frames, ministries. The stage follows the moment's date
   (plan.js, STAGES); the city gives way to all of it (engine/city/city.js, give): its houses, its trees, what it puts on the
   street, and part of its traffic. Notes: data/EVIDENCE.md. */
import * as T3 from 'three';
import { FRAME, RING, STREET, LAMPS, LAMP_V, LAMP_H, STAGES, drill, home, out, rect, ringOut, solids, stageOf, step, trees } from './plan.js';
import { Cuts, Lot, paints, pictures } from './mason.js';
import { ground, groundPaint, street, weeds } from './ground.js';
import { PORCH, bikes, people, school } from './school.js';
import { quarter } from './quarter.js';
import { signs } from './signs.js';

const G = FRAME.ground, ring = ringOut(RING), area = R => ({ rings: [ringOut(R)], box: null });
const boxed = p => { const r = p.rings[0], xs = r.filter((_, i) => i % 2 === 0), zs = r.filter((_, i) => i % 2); p.box = [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)]; return p; };
/** where one may go that is no walk of the city's: the yard before the front, the porch, the lane and the shed, the walk past the next house, the green between the roadways, the verge across. (The first is a square to the map: engine/world/foot.js takes a site into the streets by such a one) */
const AREAS = [[33, 6]].map(([u, v]) => { const [x, z] = out(u, v); return [x - 0.4, z - 0.4, x + 0.4, z + 0.4]; }).concat([rect(-3, 8.4, 91, 13.45), rect(4.7, 1.75, 29.4, 8.6), rect(28.6, 2.6, 36.2, 8.6), [PORCH.o0 + 0.15, PORCH.back + 0.55, PORCH.o1 - 0.15, PORCH.back + 0.55, PORCH.o1 - 0.15, 3, PORCH.o0 + 0.15, 3], rect(35.4, 1.75, 70.9, 8.6), [70.8, -60, 88.4, -60, 88.4, -9.9, 78.2, -9.9, 78.2, 8.8, 70.8, 8.8], rect(66.9, -40, 71, 1.9), rect(91, 6.9, 166, 13.45), rect(-67, 21.1, 176, 30.3), rect(22, 38.8, 212, 45.8)].map(area).map(boxed));
const floor = (x, z) => { const [u, v] = home(x, z); if (u > PORCH.o0 - 0.3 && u < PORCH.o1 + 0.3 && v < PORCH.face + 1.65) return G + (v < PORCH.face ? PORCH.floor : PORCH.floor - 0.161 * (Math.floor((v - PORCH.face) / 0.33) + 1)); if (v > 20.8 && v < 30.6) return G + 0.18; return G + (u > 77.8 && v < 0 ? 0.155 : 0.15); };
/** the ways of the street as they were laid: two lanes each way, the green ten metres wide between them (the map draws three and a hedge) */
const ways = drilling => ([kind, half, name, p], T) => {
  if (name !== 'Phố Tôn Thất Thuyết' || !(kind & 4)) return null; const o = []; let m = 0, n = 0;
  for (let i = 0; i < p.length; i += 2) { const [u, v] = home(p[i] + T.i * 200, p[i + 1] + T.j * 200), k = Math.max(0, Math.min(1, (u + 262) / 30)) * Math.max(0, Math.min(1, (424 - u) / 30)); m += u; n++; const [x, z] = out(u, v + ((v < 26 ? (drilling ? 18.8 : 17.1) : 34.6) - v) * k); o.push(x - T.i * 200, z - T.j * 200); }
  m /= n; return [kind, m > -240 && m < 400 ? (drilling && p && home(p[0] + T.i * 200, p[1] + T.j * 200)[1] < 26 ? 1.9 : 3.7) : half, name, o];                  // (the coaches wait at the kerb: one lane goes by them)
};
const FEW = { '2008-10': 0.30, '2009-12': 0.45, '2010-07': 0.55, '2012-06': 0.8, '2013-11': 0.95, '2014-10': 1 };
/** what is in the way on the city's own walks: the fence and the hut next door, huts, walls */
const SHUT = n => [rect(91, 5.6, 165.4, 6.4), n < 2 ? rect(79, -8.4, 87, -0.7) : rect(79.2, 0.4, 85.6, 4.3), rect(4.6, 0, 28, 1.6), rect(37, 0, 66.6, 1.6), ...(n < 3 ? [rect(-43.4, 6.2, -1, 7.4)] : []), ...(n > 0 && n < 3 ? [rect(20, 46.1, 226, 47.2)] : []), ...(n < 3 ? [[241, 40, 252, 40, 330, 245, 280, 245]] : [])].map(ringOut);
const plots = new Map();

export default {
  id: 'detech', name: 'Đại học FPT · toà Detech', ring, at: out(60, 20), reach: 560,
  walk: { area: AREAS, floor }, stage: stageOf,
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
  here(id, o, city) { city.plant('detech', trees(id).map(([u, v, k, h, q]) => [...out(u, v), k, h, q]), this.plot(id)).catch(e => console.warn('detech, its trees:', e && e.message || e)); },
  away(city) { city.plant('detech', null); },
  STAGES,
};
