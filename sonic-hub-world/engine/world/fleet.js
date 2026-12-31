/* How the cars are drawn (A3): the moving ones (traffic.js says where each is), and, round the eye, the parked ones whole. ONE set
   of shapes for both (cars.js). Within NEAR metres a car is the whole one; beyond, its plain outline; past DOT the plainest. A moving car has its lamps:
   head and tail burning at night, the tail's brighter while it brakes, amber when it is about to turn; and the dark under it that a
   car has, for the sun's shadow map is not drawn again for what moves. Never more than some ten draw calls for all of them. */
import * as THREE from 'three';
import { carBody, carDot, carMaterial, lampsOf, CAR_SHAPES, CAR_COLOURS } from './cars.js';

export const NEAR = 42;
/** (1/1/2027) of the parked ones no more than these, the nearest, are drawn whole (3,500 triangles each: a full car park beside him was 61 of them), the others within NEAR as those beyond it; and a moving one past DOT metres is the plainest shape, one draw call for all of them */
export const WHOLE = 20, DOT = 150;
const KINDS = [0, 1, 2, 3], ZERO = new THREE.Matrix4().makeScale(0, 0, 0);

/** root: what they are drawn in; material: the cars' own (tiles.js); parked(x, z, r, each): calls each(x, z, a, colour, kind) for the
    parked cars within r and takes them out of their squares' plain ones */
export function setupFleet(root, material, most = 260) {
  const inst = (geo, mat, n, name, cast) => { const m = new THREE.InstancedMesh(geo, mat, n); m.count = 0; m.visible = false; m.frustumCulled = false; m.castShadow = !!cast; m.receiveShadow = true; m.matrixAutoUpdate = false; m.name = name; root.add(m); return m; };
  const still = KINDS.map(k => inst(carBody(k, 0), material, 90, 'parked cars whole', true)), near = KINDS.map(k => inst(carBody(k, 0), material, 60, 'moving cars whole')), far = KINDS.map(k => inst(carBody(k, 1), material, most, 'moving cars')), dots = inst(carDot(), material, most, 'moving cars far off');
  const lampMat = new THREE.MeshBasicMaterial({ toneMapped: false }), lamps = inst(new THREE.PlaneGeometry(0.36, 0.13), lampMat, most * 4, 'moving cars lamps'); lamps.receiveShadow = false;
  const dark = shadeMaterial(), under = inst(shade(), dark, most, 'moving cars shade'); under.receiveShadow = false; under.renderOrder = 1;
  const below = inst(shade(), dark, 360, 'parked cars shade'); below.receiveShadow = false; below.renderOrder = 1;      // (a parked one has the sun's shadow beside it, but under it no sky comes in either)
  const pool = inst(beam(), new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }), 120, 'moving cars light on the road'); pool.receiveShadow = false; pool.renderOrder = 3;
  const TINT = CAR_COLOURS.map(c => new THREE.Color(c)), LAMP = KINDS.map(lampsOf), m = new THREE.Matrix4(), l = new THREE.Matrix4(), e = new THREE.Euler(0, 0, 0, 'YXZ'), flip = new THREE.Matrix4().makeRotationY(Math.PI), s = new THREE.Matrix4();
  const HEAD = new THREE.Color('#fff2d2').multiplyScalar(4), TAIL = new THREE.Color('#ff2414').multiplyScalar(1.1), BRAKE = new THREE.Color('#ff2a18').multiplyScalar(3), AMBER = new THREE.Color('#ffa21a').multiplyScalar(3), c = new THREE.Color();
  const show = q => { q.visible = q.count > 0; if (q.count) { q.instanceMatrix.needsUpdate = true; if (q.instanceColor) q.instanceColor.needsUpdate = true; } };
  return {
    /** the parked cars round the eye: list of { x, z, a (its nose, radians, atan2(dz, dx)), colour, kind, whole (drawn here; else its square draws it plainer, and only the dark under it is made here) } */
    stand(list) {
      const n = [0, 0, 0, 0]; let u = 0; for (const p of list) { const q = still[p.kind]; m.makeRotationY(-Math.PI / 2 - p.a).setPosition(p.x, 0, p.z); if (p.whole) { q.setMatrixAt(n[p.kind], m); q.setColorAt(n[p.kind]++, TINT[p.colour % TINT.length]); } if (u < 360) below.setMatrixAt(u++, under_(s, p.kind).premultiply(m)); }
      still.forEach((q, k) => { q.count = n[k]; show(q); }); below.count = u; show(below);
    },
    /** the moving cars, every frame: { x, z, y, a, pitch, kind, colour, brake, turn } · eye: where he is · clock: the blinkers' */
    drive(cars, eye, night, clock) {
      const a = [0, 0, 0, 0], b = [0, 0, 0, 0], blink = clock % 0.8 < 0.45; let nl = 0, ns = 0, np = 0, nd = 0;
      for (const v of cars) {
        const d = Math.hypot(v.x - eye.x, v.z - eye.z), k = v.kind; e.set(v.pitch || 0, -Math.PI / 2 - v.a, 0); m.makeRotationFromEuler(e).setPosition(v.x, v.y, v.z);
        const whole = d < NEAR && a[k] < 60, q = whole ? near[k] : d > DOT ? dots : far[k], i = whole ? a[k]++ : d > DOT ? nd++ : b[k]++; if (i >= most) continue; q.setMatrixAt(i, m); q.setColorAt(i, TINT[v.colour % TINT.length]);
        if (d < 200 && ns < most) under.setMatrixAt(ns++, under_(s, k).premultiply(m));
        if (night && d < 160 && np < 120) { s.makeTranslation(0, 0, -CAR_SHAPES[k][0] / 2).premultiply(m); pool.setMatrixAt(np++, s); }
        const L = LAMP[k]; for (const side of [-1, 1]) {
          const amber = blink && v.turn === side;
          if (night || amber) { l.makeTranslation(side * L.hx, L.hy, L.hz).multiply(flip).premultiply(m); lamps.setMatrixAt(nl, l); lamps.setColorAt(nl++, amber && !night ? AMBER : HEAD); }
          if (night || v.brake || amber) { l.makeTranslation(side * L.tx, L.ty, L.tz).premultiply(m); lamps.setMatrixAt(nl, l); lamps.setColorAt(nl++, amber ? AMBER : v.brake ? BRAKE : TAIL); }
        }
      }
      near.forEach((q, k) => { q.count = Math.min(60, a[k]); show(q); }); far.forEach((q, k) => { q.count = Math.min(most, b[k]); show(q); }); dots.count = Math.min(most, nd); show(dots); lamps.count = nl; show(lamps); under.count = ns; show(under); pool.count = np; show(pool); void c;
    },
    /** after dark: the lamps he sees of the cars round him, each(x, y, z, the road's height there, r, g, b, how broad, how far off). A car shows him the lamps of the side it turns to him; from 60 m on the two of a pair are one */
    lights(cars, x, z, far, each) {
      for (const v of cars) {
        const dx = v.x - x, dz = v.z - z, d = Math.hypot(dx, dz); if (d > far || d < 2.5) continue;
        const cs = Math.cos(v.a), sn = Math.sin(v.a), f = -(dx * cs + dz * sn) / d, front = f > 0, k = front ? f ** 3 : Math.min(1, -1.4 * f); if (k < 0.08) continue;
        const L = LAMP[v.kind], w = front ? L.hx : L.tx, y = v.y + (front ? L.hy : L.ty), n = -(front ? L.hz : L.tz), C = front ? [0.95, 0.85, 0.66] : v.brake ? [0.95, 0.05, 0.03] : [0.5, 0.03, 0.018], px = v.x + cs * n, pz = v.z + sn * n;
        if (d > 60) each(px, y, pz, v.y, C[0] * k, C[1] * k, C[2] * k, 1, d); else for (const s of [-1, 1]) each(px - sn * w * s, y, pz + cs * w * s, v.y, C[0] * k, C[1] * k, C[2] * k, 0.4, d);
      }
    },
    ZERO,
  };
}
/** what its headlights throw on the road before it: 11 m long, widening, gone at its edges (it lies along −z, the way a car's nose points) */
function beam() {
  const g = new THREE.PlaneGeometry(1, 1, 6, 8).rotateX(-Math.PI / 2).translate(0, 0.02, -0.5), p = g.attributes.position, c = new Float32Array(p.count * 3);
  for (let i = 0; i < p.count; i++) { const u = p.getX(i) * 2, t = -p.getZ(i), f = 0.34 * Math.min(1, t * 6) * (1 - t) ** 1.4 * Math.max(0, 1 - u * u); c[3 * i] = f; c[3 * i + 1] = f * 0.93; c[3 * i + 2] = f * 0.76; p.setX(i, u * (0.9 + 1.7 * t)); p.setZ(i, -t * 11); }
  g.setAttribute('color', new THREE.BufferAttribute(c, 3)); return g;
}
/** (1/1/2027) the cars a place built by hand in the world stands in its lots, rows of [x, z, its turn about the upright, its colour's number]: the `many` nearest to him whole, the others the plainer shape (each whole one is 3,500 triangles, and one lot holds two hundred).
    → { meshes, look(p) }: look, each frame, with where his eye is — chosen anew when he has gone a step or two */
export function standingCars(rows, name, y = 0, many = 14) {
  const mat = carMaterial(), d = new THREE.Object3D(), tint = CAR_COLOURS.map(c => new THREE.Color(c)), AWAY = ZERO, at = { x: 1e9, z: 1e9 }, held = [], s = new THREE.Matrix4();
  const set = (geo, n, nm) => { const m = new THREE.InstancedMesh(geo, mat, n); m.name = nm; m.castShadow = m.receiveShadow = true; return m; }, put = i => { const [x, z, a] = rows[i]; d.position.set(x, y, z); d.rotation.set(0, a, 0); d.updateMatrix(); return d.matrix; };
  const plain = set(carBody(0, 1), rows.length, name), whole = set(carBody(0, 0), Math.min(many, rows.length), name + ' near'), dark = new THREE.InstancedMesh(shade(), shadeMaterial(), rows.length); whole.count = 0; whole.frustumCulled = false; dark.name = name + ' shade'; dark.renderOrder = 1;
  rows.forEach((r, i) => { plain.setMatrixAt(i, put(i)); plain.setColorAt(i, tint[r[3]]); dark.setMatrixAt(i, under_(s, 0).premultiply(put(i))); }); for (let k = 0; k < whole.instanceMatrix.count; k++) whole.setColorAt(k, tint[0]);
  plain.computeBoundingSphere(); dark.computeBoundingSphere();
  return { meshes: [plain, whole, dark], look(p) {
    if (Math.hypot(p.x - at.x, p.z - at.z) < 1.5) return; at.x = p.x; at.z = p.z; const L = []; rows.forEach(([x, z], i) => { const q = Math.hypot(x - p.x, z - p.z); if (q < NEAR) L.push([q, i]); }); if (!L.length && !held.length) return;
    L.sort((a, b) => a[0] - b[0]); L.length = Math.min(whole.instanceMatrix.count, L.length); for (const i of held) plain.setMatrixAt(i, put(i)); held.length = 0;
    L.forEach(([, i], k) => { whole.setMatrixAt(k, put(i)); whole.setColorAt(k, tint[rows[i][3]]); plain.setMatrixAt(i, AWAY); held.push(i); }); whole.count = L.length; whole.instanceMatrix.needsUpdate = whole.instanceColor.needsUpdate = plain.instanceMatrix.needsUpdate = true;
  } };
}
/** how large the dark under a car of a kind is: a matrix to put before the car's own */
export const under_ = (s, k) => s.makeScale(CAR_SHAPES[k][1] + 0.5, 1, CAR_SHAPES[k][0] + 0.5);
export const shadeMaterial = () => new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 });
/** the dark under a car: a square, black in the middle and nothing at its edge */
export function shade() {
  const g = new THREE.PlaneGeometry(1, 1, 6, 6).rotateX(-Math.PI / 2).translate(0, 0.015, 0), p = g.attributes.position, c = new Float32Array(p.count * 4);
  for (let i = 0; i < p.count; i++) { const x = Math.abs(p.getX(i)) * 2, z = Math.abs(p.getZ(i)) * 2, f = Math.min(1, (1 - Math.max(x, z)) * 3); c[4 * i + 3] = 0.42 * f; }
  g.setAttribute('color', new THREE.BufferAttribute(c, 4)); return g;
}
