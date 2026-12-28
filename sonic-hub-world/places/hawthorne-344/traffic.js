/* What moves on the boulevard: cars in their lanes, held by the lights and by each other, and two buses: line 344 up from the south, which draws in at its post by the bank and again at Del Amo Circle (IMG_0941 has it coming), and the
   town's line 1 the other way (IMG_0943). How many cars, which and when is guessed; the lanes are plan.js's. */
import * as THREE from 'three';
import { carBody, carMaterial, lampsOf } from '../../engine/world/cars.js';
import { CAR_SHAPES, kindOf } from '../../engine/world/carsizes.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { mergeGeoms } from '../../engine/kit.js';
import { ground, kw, ke } from './plan.js';
import { STALLS as ROWS } from './ground.js';

const FROM = -560, TO = 400, SPAN = TO - FROM, STOPS_N = [-169.8, 84.0], STOPS_S = [128.8, -127.0];         // (where a nose waits: going north, going south)
/** a lane: its easting at a northing, which way it runs */
const LANES = [...[2.3, 5.75, 8.8, 11.9].map(o => ({ f: N => ke(N) - o - (N < -168 ? 0 : 0), dir: 1 })), ...[2.4, 5.75, 8.75, 11.9].map(o => ({ f: N => (N > 124 ? -37.5 - 0.1344 * N : kw(N)) + o, dir: -1 }))];
const TINT = ['#d9dad8', '#17191c', '#3b3f44', '#8f9498', '#5d6266', '#b9bcbe', '#7c1f22', '#1f3a5c', '#e6e5e0', '#26292c', '#2c4f8f', '#a99f88'], near = 60;
/** the lights: the boulevard, who turns off it, the streets across; seconds of each */
const CYCLE = [['ns', 42], ['', 4], ['left', 11], ['', 3], ['ew', 22], ['', 4]], ROUND = CYCLE.reduce((s, c) => s + c[1], 0);
export const phaseAt = t => { let u = ((t % ROUND) + ROUND) % ROUND; for (const [k, l] of CYCLE) { if (u < l) return k; u -= l; } return ''; };

/** a city bus twelve metres long, its nose to −z: a body with a band of dark glass, doors on its right side, a lit line of words over the windscreen */
function busBody(body, low, words) {
  const L = 12.2, W = 2.55, H = 3.05, C = { body: new THREE.Color(body), low: new THREE.Color(low), top: new THREE.Color('#b9bfc4'), glass: new THREE.Color('#14181d'), dark: new THREE.Color('#1a1b1d'), rim: new THREE.Color('#8f9396') }, G = [], put = (g, c) => { const n = g.attributes.position.count, K = new Float32Array(n * 3); for (let i = 0; i < n; i++) { K[3 * i] = c.r; K[3 * i + 1] = c.g; K[3 * i + 2] = c.b; } g.setAttribute('color', new THREE.BufferAttribute(K, 3)); G.push(g); }, box = (c, x0, y0, z0, x1, y1, z1) => { const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0); g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); put(g, c); }, w = W / 2, h = L / 2;
  box(C.low, -w, 0.32, -h, w, 1.05, h); box(C.body, -w, 1.05, -h, w, 1.32, h); box(C.glass, -w + 0.012, 1.32, -h + 0.02, w - 0.012, 2.42, h - 0.02); box(C.body, -w, 2.42, -h, w, H - 0.2, h); box(C.top, -w, H - 0.2, -h, w, H, h); box(C.top, -w + 0.25, H, -h + 1.4, w - 0.25, H + 0.22, h - 0.7); for (const z of [-h + 1.35, -h + 3.4, -h + 5.2, -h + 7.0, -h + 8.8, -h + 10.6]) for (const s of [-1, 1]) box(C.dark, s * w - 0.012, 1.32, z - 0.05, s * w + 0.012, 2.42, z + 0.05); box(C.body, -w, 1.32, h - 0.35, w, 2.42, h); for (const [z0, z1] of [[-h + 0.25, -h + 1.3], [0.4, 1.7]]) { box(C.dark, w - 0.02, 0.36, z0, w + 0.015, 2.5, z1); box(C.glass, w, 0.55, z0 + 0.08, w + 0.02, 2.3, (z0 + z1) / 2 - 0.04); box(C.glass, w, 0.55, (z0 + z1) / 2 + 0.04, w + 0.02, 2.3, z1 - 0.08); }
  box(C.glass, -w + 0.1, 1.12, -h - 0.02, w - 0.1, 2.4, -h + 0.05); box(C.dark, -w + 0.05, 0.3, -h - 0.10, w - 0.05, 0.72, -h); for (const s of [-1, 1]) { box(C.dark, s * (w + 0.18) - 0.09, 1.75, -h - 0.30, s * (w + 0.18) + 0.09, 2.2, -h - 0.18); for (const z of [-h + 2.55, h - 3.1]) { const t = new THREE.CylinderGeometry(0.49, 0.49, 0.3, 18); t.rotateZ(Math.PI / 2); t.translate(s * (w - 0.14), 0.49, z); put(t, C.dark); const r = new THREE.CylinderGeometry(0.26, 0.26, 0.31, 12); r.rotateZ(Math.PI / 2); r.translate(s * (w - 0.13), 0.49, z); put(r, C.rim); } }
  const geo = mergeGeoms(G), o = new THREE.Group(), m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.45, metalness: 0.1 })); m.castShadow = true; m.receiveShadow = true; o.add(m);
  const t = canvasTex(1024, 200, (g, a, c) => { g.fillStyle = '#0b0c0d'; g.fillRect(0, 0, a, c); g.fillStyle = '#ffc24a'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.font = '700 150px Arial, sans-serif'; g.fillText(words[0], 24, c / 2 + 6); g.font = '700 74px Arial, sans-serif'; const x = 60 + words[0].length * 88; words.slice(1).forEach((s, i, A) => g.fillText(s, x, A.length > 1 ? 56 + i * 90 : c / 2 + 4)); }, { repeat: false });
  const f = new THREE.PlaneGeometry(2.1, 0.41); f.rotateY(Math.PI); f.translate(0, 2.72, -h - 0.02); const s = new THREE.PlaneGeometry(1.7, 0.33); s.rotateY(Math.PI / 2); s.translate(w + 0.02, 2.72, -h + 2.5); const sm = new THREE.MeshStandardMaterial({ color: '#000000', emissive: '#ffffff', emissiveMap: t, emissiveIntensity: 1.1, roughness: 0.5 }); for (const g of [f, s]) { const q = new THREE.Mesh(g, sm); q.castShadow = false; o.add(q); } return { o, lamp: { hx: 0.95, hy: 0.62, hz: -h - 0.12, tx: 1.05, ty: 1.0, tz: h + 0.02 }, len: L };
}
export function buildTraffic({ scene }) {
  const G = rng(63), cars = [], mats = carMaterial(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), ONE = new THREE.Vector3(1, 1, 1), UPV = new THREE.Vector3(0, 1, 0), K = new THREE.Color();
  LANES.forEach((l, i) => { let s = 10 * G(); while (s < SPAN) { const kind = kindOf(G() * 100 | 0); cars.push({ lane: i, s, v: 13 + 3 * G(), want: 14.5 + 3.5 * G(), kind, len: CAR_SHAPES[kind][0], tint: TINT[G() * TINT.length | 0], lit: G() }); s += 24 + 120 * G() ** 1.3; } });
  const bus344 = { ...busBody('#c9622c', '#c9622c', ['344', 'HARBOR GATEWAY', 'TRANSIT CTR']), lane: 0, s: SPAN * 0.30, v: 9, want: 13, stops: [-112.4, 76.6], dwell: 0, done: new Set(), bus: true }, bus1 = { ...busBody('#e4e6e6', '#2f5f97', ['1', 'DEL AMO']), lane: 4, s: 60, v: 9, want: 13, stops: [66.0], dwell: 0, done: new Set(), bus: true }; for (const b of [bus344, bus1]) { cars.push(b); scene.add(b.o); }
  const nOf = c => (LANES[c.lane].dir > 0 ? FROM + c.s : TO - c.s), by = LANES.map(() => []);
  /* bodies: every kind near and far */
  const sets = [0, 1, 2, 3].flatMap(k => [0, 1, 2].map(lod => { const o = new THREE.InstancedMesh(carBody(k, lod).clone(), mats, 90); o.name = `cars ${k} ${lod}`; o.count = 0; o.frustumCulled = false; o.castShadow = lod < 2; o.receiveShadow = true; o.setColorAt(0, K.set('#ffffff')); scene.add(o); return o; }));
  const disc = new THREE.CircleGeometry(0.115, 10), lampM = c => new THREE.MeshBasicMaterial({ color: c }), heads = new THREE.InstancedMesh(disc, lampM('#fff3d6'), 260), tails = new THREE.InstancedMesh(disc.clone(), lampM('#d8210f'), 260); for (const o of [heads, tails]) { o.name = o === heads ? 'headlamps' : 'tail lamps'; o.count = 0; o.frustumCulled = false; o.castShadow = false; scene.add(o); }
  /* cars that stand: in the car parks' stalls */
  { const P = []; for (const [E0, N0, E1, N1, n, l] of ROWS) for (let i = 0; i < n; i++) { const full = E0 < 0 ? 0.82 : 0.38; if (G() > full) continue; const t = (i + 0.5) / n, d = Math.hypot(E1 - E0, N1 - N0), ux = -(N1 - N0) / d, uy = (E1 - E0) / d, E = E0 + (E1 - E0) * t + ux * l * 0.52, N = N0 + (N1 - N0) * t + uy * l * 0.52; P.push([E, N, Math.atan2(ux, uy) + (G() < 0.5 ? Math.PI : 0)]); } for (const k of [0, 1, 2, 3]) { const L = P.filter((_, i) => kindOf(i * 37 % 100) === k), o = new THREE.InstancedMesh(carBody(k, 1).clone(), mats, L.length); L.forEach(([E, N, h], i) => { o.setMatrixAt(i, M.compose(V.set(E, ground(E, N) + 0.03, -N), Q.setFromAxisAngle(UPV, -h), ONE)); o.setColorAt(i, K.set(TINT[(i * 7 + k * 3) % TINT.length])); }); o.name = 'parked ' + k; o.frustumCulled = false; o.castShadow = false; scene.add(o); } }
  let t = 20, dusk = 0; const eye = { x: 0, z: 0 };
  function step(dt) {
    t += dt; const go = phaseAt(t) === 'ns', soon = phaseAt(t + 2.2) !== 'ns';
    for (const L of by) L.length = 0; for (const c of cars) by[c.lane].push(c); for (const L of by) L.sort((a, c) => c.s - a.s);
    by.forEach((L, i) => { const dir = LANES[i].dir; L.forEach((c, j) => { let gap = 200, dv = 0; const ahead = L[j - 1]; if (ahead) { gap = ahead.s - ahead.len / 2 - c.s - c.len / 2; dv = c.v - ahead.v; }
      const n = nOf(c) + dir * c.len / 2; for (const w of dir > 0 ? STOPS_N : STOPS_S) { const d = (w - n) * dir; if (d > -0.4 && d < gap && !(go && !(soon && d > c.v * 2.6)) && d > c.v * c.v / 11 - 1.0) { gap = d; dv = c.v; } }
      if (c.bus) for (const w of c.stops) { const d = (w - nOf(c)) * dir - c.len / 2; if (c.done.has(w)) continue; if (d < 0.7 && c.v < 0.4) { c.dwell += dt; if (c.dwell > 13) { c.done.add(w); c.dwell = 0; } gap = 0.3; dv = c.v; } else if (d > -0.5 && d < gap) { gap = d + 0.6; dv = c.v; } }
      const g = Math.max(0.2, gap), want = 2.0 + c.v * 1.3 + c.v * dv / (2 * Math.sqrt(1.6 * 2.4)), a = 1.6 * (1 - (c.v / c.want) ** 4 - (Math.max(2.0, want) / g) ** 2); c.a = a; c.v = Math.max(0, c.v + Math.max(-6, a) * dt); c.s += c.v * dt; if (c.s > SPAN) { c.s -= SPAN; if (c.bus) c.done.clear(); const first = L.length > 1 ? L[L.length - 1] : null; if (first && first !== c && first.s - c.s < 14) { c.s = first.s - 14; } } }); });
    draw();
  }
  function draw() {
    for (const o of sets) o.count = 0; let h = 0, l = 0; const lampAt = (o, i, E, y, N, yaw) => o.setMatrixAt(i, M.compose(V.set(E, y, -N), Q.setFromAxisAngle(UPV, yaw), ONE));
    for (const c of cars) { const L = LANES[c.lane], N = nOf(c), E = L.f(N), e2 = L.f(N + 2 * L.dir), head = Math.atan2(e2 - E, 2 * L.dir), y = ground(E, N) + 0.02; if (c.s < 2) continue; const far = Math.hypot(E - eye.x, -N - eye.z), sn = Math.sin(head), cs = Math.cos(head);
      if (c.bus) { c.o.position.set(E - (0), y, -N); c.o.rotation.y = -head; } else { const o = sets[c.kind * 3 + (far < 26 ? 0 : far < near * 2.2 ? 1 : 2)], i = o.count++; o.setMatrixAt(i, M.compose(V.set(E, y, -N), Q.setFromAxisAngle(UPV, -head), ONE)); o.setColorAt(i, K.set(c.tint)); }
      const p = c.lamp || lampsOf(c.kind), at = (x, z) => [E + x * cs - z * sn, N - x * sn - z * cs]; if (c.lit < dusk || c.bus) for (const s of [-1, 1]) { const q = at(s * p.hx, p.hz - 0.03); lampAt(heads, h++, q[0], y + p.hy, q[1], Math.PI - head); } if (c.lit < dusk || c.bus || c.a < -0.7 || c.v < 0.3) for (const s of [-1, 1]) { const q = at(s * p.tx, p.tz + 0.03); lampAt(tails, l++, q[0], y + p.ty, q[1], -head); } }
    for (const o of sets) { o.instanceMatrix.needsUpdate = true; if (o.instanceColor) o.instanceColor.needsUpdate = true; } heads.count = h; tails.count = l; heads.instanceMatrix.needsUpdate = true; tails.instanceMatrix.needsUpdate = true;
  }
  for (let i = 0; i < 260; i++) step(0.1); bus344.s = -110 - FROM - 95; bus344.done.clear(); bus344.v = 9;
  for (let i = 0; i < 12; i++) step(0.05);
  /** how it stands: who has green, whether that has only just ended, and every car: its lane, which way it runs, its middle's northing, how long, how fast, which line it is if a bus */
  const state = () => ({ go: phaseAt(t) === 'ns', just: phaseAt(t) !== 'ns' && phaseAt(t - 3.2) === 'ns', north: STOPS_N, south: STOPS_S, cars: cars.map((c, i) => ({ id: i, lane: c.lane, dir: LANES[c.lane].dir, n: nOf(c), len: c.len, v: c.v, bus: c === bus344 ? '344' : c === bus1 ? '1' : null })) });
  return { step, state, setDusk(k) { dusk = k; }, look(x, z) { eye.x = x; eye.z = z; }, light: () => phaseAt(t), cars, draw };
}
