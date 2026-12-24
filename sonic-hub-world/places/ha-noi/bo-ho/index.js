/* Bờ Hồ: Hoàn Kiếm lake, its banks and what stands round it, as they were from about 2000 to 2018. The city (engine/city) has the
   water, the streets, the lawns, the trees and an ordinary house on every plot; here is what it cannot know: what the walks were
   paved with and when that changed, the tower on its island, the bridge and the temple, the houses everybody knows by name.
   Every part was made beforehand (data/bo-ho/make, python) into world/b/<file>.glow and is dressed in the city's light; what stood
   there only for a time carries its days and is shown on them (engine/city/shapes.js: showAt).
   What each rests on, and what is guessed: data/bo-ho/EVIDENCE.md, README "Bờ Hồ". */
import * as THREE from 'three';
import { shapes, showAt } from '../../../engine/city/shapes.js';
import { filesOf } from '../../../engine/glow.js';
import { THINGS } from './things.js';
import { WALK, nameAt, solidsOf, setDay } from './walk.js';

/** what the public clocks show at each of the page's hours (meta.js) */
const CLOCK = { sang: [7, 45], chieu: [18, 5], toi: [21, 0] }, axis = new THREE.Vector3();
function hands(o, id) {
  const [h, m] = CLOCK[id] || CLOCK.chieu;
  for (const g of o.userData.nodes) { const n = g.userData.node, turn = n.kind === 'hour' ? (h % 12 + m / 60) / 12 : n.kind === 'minute' ? m / 60 : null; if (turn != null) g.quaternion.setFromAxisAngle(axis.fromArray(n.axis), -turn * 2 * Math.PI); }
}
/* the ground he walks on there is one site's (bh-dat): it holds what every one of them puts in his way, as it stood on the day */
const during = (t, d, h) => !d || ((!t.from || d >= t.from) && (!t.to || d <= t.to) && (!t.on || t.on(d, h))), STOPS = THINGS.map(t => [t, solidsOf(t.id)]);
const stops = (d, h) => STOPS.flatMap(([t, L]) => (during(t, d, h) ? L.filter(s => during(s, d)) : []));
/* (waited: put down before one of them he does not see the city's own guess first) */
export const LAKE = THINGS.map(t => ({ waited: t.ring ? 140 : 70, ...t, ...(t.id === 'bh-dat' ? { walk: WALK, nameAt, solids: stops } : {}), async make({ city }) { const o = await shapes(filesOf('ha-noi') + 'b/', t.file || t.id); if (t.trees) city.plant(t.id, t.trees.map((q, i) => [...q, i * 0.618 % 1]), { ring: t.ring }).catch(e => console.warn(t.id, 'its trees:', e && e.message || e)); return o; }, away(city) { if (t.trees) city.plant(t.id, null); }, setWhen(day, o) { showAt(o, day); if (t.id === 'bh-dat') setDay(day); }, setHour(id, o) { hands(o, id); } }));
