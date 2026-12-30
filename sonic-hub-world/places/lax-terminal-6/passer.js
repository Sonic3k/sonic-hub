/* The lane by the palms moves while the others stand: a car goes by him now and then, its lamps burning, and is gone under the ramps. When and which: guessed. */
import * as THREE from 'three';
import { bodyParts } from '../../engine/world/cars.js';
import { lights } from '../../engine/points.js';
import { canvasTex } from '../../engine/tex.js';
import { shine } from '../../engine/nightlight.js';
import { P } from './plan.js';

/** [from, to (seconds of the round), ahead at first, at last, which car]; how long a round is */
export const LANE = -9.72, RUNS = [[5, 35, -72, 190, 0], [44, 82, -72, 190, 1]], ROUND = 92;
export function buildPasser({ scene, M, uPx, uMore }) {
  const G = [['sedan', [0.10, 0.105, 0.11]], ['suv', [0.018, 0.02, 0.026]]].map(([kind, tone]) => {
    const car = new THREE.Group(), { B, geo } = bodyParts(kind); car.name = 'passer'; for (const [k, m, c] of [['paint', 'body', tone], ['glass', 'glass', [0.02, 0.022, 0.024]], ['trim', 'rubber', null]]) { const g = geo[k].index ? geo[k].toNonIndexed() : geo[k].clone(), n = g.attributes.position.count; if (c) { const a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set(c, 3 * i); g.setAttribute('color', new THREE.BufferAttribute(a, 3)); } shine(g, () => [0.62, 0.55, 0.50]); const o = new THREE.Mesh(g, M[m]); o.frustumCulled = false; car.add(o); }
    const z = B.L / 2 + 0.05; car.add(lights([...[-1, 1].map(s => [s * (B.W / 2 - 0.39), B.head, -z, new THREE.Color(1, 0.95, 0.85), 0.5, 9]), ...[-1, 1].map(s => [s * (B.W / 2 - 0.27), B.tail, z, new THREE.Color(1, 0.09, 0.05), 0.34, 2.4])], uPx, uMore, 'its lamps'));
    /* the light its lamps lay on the road, white before it, red behind */
    const t = canvasTex(256, 64, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); const k = g.createRadialGradient(w * 0.30, h / 2, 2, w * 0.18, h / 2, w * 0.30); k.addColorStop(0, 'rgba(255,238,206,0.5)'); k.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = k; g.fillRect(0, 0, w * 0.5, h); const q = g.createRadialGradient(w * 0.70, h / 2, 1, w * 0.76, h / 2, w * 0.16); q.addColorStop(0, 'rgba(255,40,22,0.5)'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(w * 0.55, 0, w * 0.45, h); });
    const p = new THREE.Mesh(new THREE.PlaneGeometry(24, 5).rotateX(-Math.PI / 2).rotateY(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: t, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0.55 })); p.material.userData.noCast = true; p.position.set(0, 0.03, -2); p.frustumCulled = false; car.add(p); car.rotation.y = Math.PI / 2; car.visible = false; scene.add(car); return car; });
  return { cars: G, go(clock) { const s = clock % ROUND; for (const [a, b, s0, s1, k] of RUNS) { const on = s >= a && s < b, c = G[k]; c.visible = on; if (on) c.position.set(...P(s0 + (s1 - s0) * (s - a) / (b - a), LANE, 0)); } } };
}
