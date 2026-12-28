/* A car goes by now and then, as cars did at the end of the street in IMG_1310: from the west on the far side, then one from behind him. Its lamps run before it over the road. When and which: guessed. */
import * as THREE from 'three';
import { bodyParts } from '../../engine/world/cars.js';
import { canvasTex } from '../../engine/tex.js';
import { lights } from '../../engine/points.js';
import { shine } from '../../engine/nightlight.js';
import { ground } from './plan.js';

/** [from, to (seconds of the round), first easting, last, northing, heading] of the two; how long a round is */
export const RUNS = [[9, 47, -300, 175, -9.4, 90], [58, 96, 175, -300, -3.7, 270]], ROUND = 104;
export function buildPasser({ scene, M, uPx, uMore }) {
  const car = new THREE.Group(), { geo } = bodyParts('sedan'); car.name = 'passer';
  for (const [k, m, c] of [['paint', 'body', [0.05, 0.055, 0.065]], ['glass', 'glass', [0.02, 0.022, 0.024]], ['trim', 'metal', null]]) { const g = (geo[k].index ? geo[k].toNonIndexed() : geo[k].clone()), n = g.attributes.position.count; if (c) { const a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set(c, 3 * i); g.setAttribute('color', new THREE.BufferAttribute(a, 3)); } shine(g, () => [0.5, 0.42, 0.28]); const o = new THREE.Mesh(g, M[m]); o.frustumCulled = false; car.add(o); }
  car.add(lights([...[-0.62, 0.62].map(x => [x, 0.68, -2.36, new THREE.Color(1, 0.95, 0.84), 0.5, 13]), ...[-0.70, 0.70].map(x => [x, 0.84, 2.34, new THREE.Color(1, 0.05, 0.03), 0.22, 4])], uPx, uMore, 'its lamps'));
  const t = canvasTex(256, 128, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); for (const y of [0.36, 0.64]) { const r = g.createRadialGradient(w * 0.12, h * y, 2, w * 0.42, h * y, w * 0.46); r.addColorStop(0, 'rgba(255,244,216,0.55)'); r.addColorStop(0.4, 'rgba(255,240,205,0.22)'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, w, h); } });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(26, 9).rotateX(-Math.PI / 2).rotateY(Math.PI / 2), new THREE.MeshBasicMaterial({ map: t, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0.32 })); p.material.userData.noCast = true; p.position.set(0, 0.10, -15); p.frustumCulled = false; car.add(p); car.visible = false; scene.add(car);
  return { car, go(clock) { const s = clock % ROUND, r = RUNS.find(q => s >= q[0] && s < q[1]); car.visible = !!r; if (!r) return; const E = r[2] + (r[3] - r[2]) * (s - r[0]) / (r[1] - r[0]), N = r[4], a = 4 * Math.sign(r[3] - r[2]); car.position.set(E, ground(E, N) + 0.01, -N); car.rotation.set(0, -r[5] * Math.PI / 180, 0); car.rotateX(Math.atan2(ground(E + a, N) - ground(E - a, N), 8)); } };
}
