/* Cars (their shapes: engine/world/cars.js, the one set the world's cars have too — A3). Five bodies (sedan, SUV, compact, minivan, pickup) are drawn once and set down as instances, so the four
   hundred-odd cars in the lots and on the streets cost about fifteen draw calls. A body is its side profile pushed out
   to the car's width with the wheel arches cut in; the glasshouse above the belt narrows toward the roof; pillars,
   roof panel, mirrors, lamps, plates and wheels are added. Only the paint is tinted per car. No make is copied: these
   are the shapes of a Californian car park in 2015, not particular models. */
import * as THREE from 'three';
import { rng } from '../../engine/tex.js';
import { BODIES, KINDS, bodyParts, faceU } from '../../engine/world/cars.js';
export { KINDS, bodyParts };

let MATS = null;
export function carMats() {
  return MATS ??= {
    paint: new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: 0.3, metalness: 0.3 }),
    glass: new THREE.MeshStandardMaterial({ color: '#1a2127', roughness: 0.06, metalness: 0.25 }),
    trim: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.72 }),
  };
}

/* ── the cars parked in the lots: recorded while the place is built, set down together at the end ── */
const COLOURS = [['#f1f1ee', 22], ['#18191b', 17], ['#b9bcbf', 15], ['#6e7174', 13], ['#8c1b1b', 8], ['#1f3550', 7], ['#4d6a85', 3], ['#c7bda6', 4], ['#2f3b2f', 2], ['#5a1e24', 3], ['#e7e5dd', 4], ['#a3742f', 2]];
const MIX = [['sedan', 40], ['suv', 26], ['compact', 13], ['pickup', 11], ['minivan', 10]];
const pick = (R, list) => { let t = R() * list.reduce((s, x) => s + x[1], 0); for (const [v, w] of list) { if ((t -= w) <= 0) return v; } return list[0][0]; };
export const pickKind = R => pick(R, MIX), pickColour = R => pick(R, COLOURS);
const FLEET = [];
/** a car parked at (x, z) of the builder's current frame, nose toward `face` (degrees clockwise from north) */
export function park(b, x, z, face, o = {}) {
  const R = rng(o.seed ?? ((x * 91 + z * 17) | 0)), kind = o.kind ?? pickKind(R), colour = o.color ?? pickColour(R), B = BODIES[kind];
  const m = b.m.clone().multiply(new THREE.Matrix4().makeRotationY(-face * Math.PI / 180).setPosition(x, 0, z));
  FLEET.push({ kind, colour, m });
  b.push(x, 0, z, face); b.solid(-B.W / 2, 0, -B.L / 2, B.W / 2, 1.5, B.L / 2); b.pop();
}
export function buildFleet(scene) {
  const by = {}, group = new THREE.Group(), mats = carMats(); group.name = 'parked cars';
  for (const c of FLEET) (by[c.kind] ||= []).push(c);
  for (const [kind, list] of Object.entries(by)) {
    const { geo } = bodyParts(kind);
    for (const k of ['paint', 'glass', 'trim']) {
      const im = new THREE.InstancedMesh(geo[k], mats[k], list.length);
      list.forEach((c, i) => { im.setMatrixAt(i, c.m); if (k === 'paint') im.setColorAt(i, new THREE.Color(c.colour)); });
      im.castShadow = k !== 'trim'; im.receiveShadow = true; im.computeBoundingSphere(); group.add(im);
    }
  }
  FLEET.length = 0; scene.add(group);
  return group;
}

/* ── cars that move: instanced too, placed again every frame; head and tail lamps after dark ── */
export function swarm(scene, specs) {
  const group = new THREE.Group(), mats = carMats(), slot = [], meshes = {};
  group.name = 'traffic'; scene.add(group);
  const count = {}; for (const s of specs) { slot.push([s.kind, count[s.kind] = (count[s.kind] ?? -1) + 1]); }
  for (const [kind, n] of Object.entries(count)) {
    const { geo } = bodyParts(kind); meshes[kind] = {};
    for (const k of ['paint', 'glass', 'trim']) { const im = new THREE.InstancedMesh(geo[k], mats[k], n + 1); im.castShadow = false; im.receiveShadow = true; im.frustumCulled = false; group.add(im); meshes[kind][k] = im; }
  }
  specs.forEach((s, i) => { const [k, j] = slot[i]; meshes[k].paint.setColorAt(j, new THREE.Color(s.colour)); });
  const N = specs.length, lg = new THREE.PlaneGeometry(0.34, 0.11);
  const head = new THREE.InstancedMesh(lg, new THREE.MeshBasicMaterial({ color: new THREE.Color('#fff2d2').multiplyScalar(4), toneMapped: false }), N * 2);
  const tail = new THREE.InstancedMesh(lg, new THREE.MeshBasicMaterial({ color: new THREE.Color('#ff2414').multiplyScalar(2.2), toneMapped: false }), N * 2);
  for (const im of [head, tail]) { im.frustumCulled = false; im.visible = false; group.add(im); }
  const lamp = specs.map(s => { const B = BODIES[s.kind]; return { hz: -faceU(B, B.head, 1) - 0.02, hy: B.head, tz: -faceU(B, B.tail, -1) + 0.02, ty: B.tail, x: B.W / 2 - 0.39 }; });
  const m = new THREE.Matrix4(), l = new THREE.Matrix4(), flip = new THREE.Matrix4().makeRotationY(Math.PI);
  return {
    /** car i at (x, z), heading a (radians, clockwise from north) */
    set(i, x, z, a) {
      const [k, j] = slot[i]; m.makeRotationY(-a).setPosition(x, 0, z);
      for (const im of Object.values(meshes[k])) im.setMatrixAt(j, m);
      const L = lamp[i];
      for (const [s, n] of [[-1, 0], [1, 1]]) {
        l.makeTranslation(s * L.x, L.hy, L.hz).premultiply(m).multiply(flip); head.setMatrixAt(i * 2 + n, l);
        l.makeTranslation(s * L.x, L.ty, L.tz).premultiply(m); tail.setMatrixAt(i * 2 + n, l);
      }
    },
    commit() { for (const g of Object.values(meshes)) for (const im of Object.values(g)) { im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; } head.instanceMatrix.needsUpdate = tail.instanceMatrix.needsUpdate = true; },
    setNight(n) { head.visible = tail.visible = n; },
  };
}
