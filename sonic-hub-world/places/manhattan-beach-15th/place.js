/* 15th Street, Manhattan Beach, on the afternoon of 6/10/2019: six old cars with wooden bodies, their backs to the kerb, the street closed for the fair. A place of its own, outside the baked South Bay. */
import * as THREE from 'three';
import { plantTime, plantMaterial, treeAt, palmAt, shrubAt } from '../../engine/plants.js';
import meta from './meta.js';
import * as P from './plan.js';
import { CARS } from './row.js';
import { woodie } from './car.js';
import { NAMES, skins as paints, around } from './skins.js';
import { ALL, buildGround, buildHouses, fresh, geometry, skins } from './street.js';
import { card, notes } from './cards.js';

/** the sun at 14:21 that day: 215.8° from north, 44.4° up */
export const SUN = [215.8, 44.4];
const from = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const shadow = { center: [2, 0, 0], left: -26, right: 26, top: 26, bottom: -26, near: 1, far: 160, back: 80, follow: 14, bias: -0.0004, normalBias: 0.03 };
export const LIGHT = { sun: from(...SUN), outdoor: true, shadow, lamps: {}, hours: { chieu: { dir: from(...SUN), lamps: {}, lit: false, exposure: 1.0, sky: { top: '#2f6fc0', mid: '#79ade6', horizon: '#d3e3ee', ground: '#6b6863', sun: '#fff4dc', glow: '#fff0d0', stars: 0, bands: 0 }, sun: ['#fff0d6', 3.9], hemi: ['#aecbf0', '#7d7468', 0.85], room: ['#bcd2ea', '#a9a59b', '#77705f', '#ffffff'], env: 0.5, fog: ['#bdd2e4', 60, 2600] } } };

export default {
  meta, near: 0.06, far: 12000, views: P.views(), start: 'xe-xanh', arrive: 'xe-xanh', bounds: P.BOUNDS, floor: (x, z) => P.walk(x, z) ?? 999, speed: 1.6, tapRange: 26, light: LIGHT, notes, card,
  build({ scene, renderer }) {
    const world = around(renderer), S = fresh(ALL), M = skins(world.texture); buildGround(S); buildHouses(S); const made = [];
    for (const k in S) if (!S[k].empty) { const o = new THREE.Mesh(geometry(S[k]), M[k]); o.name = k; o.castShadow = !['asphalt', 'concrete', 'grass', 'mulch', 'white', 'tape', 'sea', 'plate'].includes(k); o.receiveShadow = true; scene.add(o); made.push(o); }
    const C = fresh(NAMES), W = paints(world.texture); for (const [id, s, t, a] of P.CARS) { const [x, z] = P.at(s, t); woodie(C, [x, 0, z], P.NOSE + a * Math.PI / 180, CARS[id]); }
    for (const k in C) if (!C[k].empty) { const o = new THREE.Mesh(geometry(C[k]), W[k]); o.name = 'xe ' + k; o.castShadow = k !== 'glass'; o.receiveShadow = k !== 'glass'; if (k === 'glass') o.renderOrder = 3; scene.add(o); made.push(o); }
    const leaves = plantMaterial(), T = P.TREES.map(([s, t, h, r, kind, tint], i) => treeAt(kind, { at: [P.at(s, t)[0], P.land(...P.at(s, t)), P.at(s, t)[1]], h, r, seed: i + 3, tint, cards: i < 4 ? 120 : 70 })), Q = P.PARK.map(([s, t, h, r, kind], i) => { const [x, z] = P.at(s, t); return treeAt(kind, { at: [x, P.land(x, z), z], h, r, seed: i + 41, cards: 46 }); });
    for (const g of [...T, ...Q, ...P.PALMS.map(([s, t, h], i) => { const [x, z] = P.at(s, t); return palmAt({ at: [x, P.land(x, z), z], h, seed: i + 5 }); }), ...P.BUSHES.map(([s, t, r], i) => { const [x, z] = P.at(s, t); return shrubAt({ at: [x, P.land(x, z), z], r, seed: i + 7, cards: 22 }); })]) { const o = new THREE.Mesh(g, leaves); o.castShadow = true; o.receiveShadow = true; scene.add(o); made.push(o); }
    return { setYear() {}, setDate() {}, setHour() {}, door() {}, animate(dt, clock) { plantTime.value = clock; }, dispose() { world.dispose(); } };
  },
};
