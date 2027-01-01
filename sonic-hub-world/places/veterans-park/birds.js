/* The gull that flew by him towards the sun (IMG_7870, 7871), wings spread, some six metres off; and the line of large birds that went along the coast low over the sea (the left of 7870). Small shapes that move: they wear one flat light of the hour, and
   go dark with everything else when the eye closes before the sun (place.js). Where the gull flies outside that one picture is a guess: a wide round over the grass, the road and the beach. */
import * as THREE from 'three';
const TINT = { chieu: { gull: '#e6e2d8', line: '#77746c' }, lan: { gull: '#d9cabf', line: '#5d5250' } };
/** the round it flies, closed: [x, up, z]; the third point is where IMG_7870 has it */
const ROUND = [[4, 5.2, 97], [-6, 3.5, 91.5], [-13.9, 2.62, 88.4], [-25, 3.4, 85.6], [-41, 6.2, 82], [-60, 8.2, 75], [-72, 9.2, 62], [-66, 9.6, 48], [-50, 9.4, 47], [-41, 8.8, 60], [-31, 8.2, 77], [-20, 7.2, 93], [-8, 6.2, 101]];
export function birds() {
  const group = new THREE.Group(), curve = new THREE.CatmullRomCurve3(ROUND.map(p => new THREE.Vector3(...p)), true, 'centripetal', 0.5), long = curve.getLength(); group.name = 'birds'; curve.arcLengthDivisions = 400; curve.updateArcLengths();
  const mat = new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide }), far = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, toneMapped: false }); mat.name = 'gull'; far.name = 'line of birds';
  const made = (P, T, C) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P.flat(), 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C.flatMap(c => new THREE.Color(c).toArray()), 3)); g.setIndex(T.flat()); return g; };
  /* the body: a spindle along −z, white, its back slate; a yellow bill */
  const rings = [[-0.30, 0.012, 0.01], [-0.25, 0.035, 0.012], [-0.19, 0.046, 0.012], [-0.09, 0.062, 0], [0.05, 0.066, -0.004], [0.17, 0.046, 0], [0.25, 0.024, 0.008]], bp = [], bc = [], bt = [], K = 8; rings.forEach(([z, r, y], i) => { for (let k = 0; k < K; k++) { const a = k / K * 2 * Math.PI; bp.push([Math.sin(a) * r, y + Math.cos(a) * r * 0.86, z]); bc.push(i === 0 ? '#c9a43a' : i > 2 && Math.cos(a) > 0.3 ? '#8b9097' : '#efece4'); } if (i) for (let k = 0; k < K; k++) { const a = (i - 1) * K + k, b = (i - 1) * K + (k + 1) % K; bt.push([a, a + K, b], [b, a + K, b + K]); } });
  const n0 = bp.length; bp.push([-0.02, 0.012, 0.22], [0.02, 0.012, 0.22], [0.075, 0.016, 0.36], [-0.075, 0.016, 0.36]); bc.push('#efece4', '#efece4', '#f4f2ec', '#f4f2ec'); bt.push([n0, n0 + 2, n0 + 1], [n0, n0 + 3, n0 + 2]);
  const bird = new THREE.Group(), body = new THREE.Mesh(made(bp, bt, bc), mat); bird.add(body);
  /* a wing: the arm, hinged at the shoulder, and the hand, hinged at the wrist, its last feathers black */
  const wings = [1, -1].map(s => {
    const arm = new THREE.Mesh(made([[0, 0, -0.085], [0.17, 0.01, -0.125], [0.33, 0.012, -0.135], [0.33, 0, 0.045], [0.17, -0.004, 0.075], [0, 0, 0.09]].map(([x, y, z]) => [x * s, y, z]), [[0, 1, 4], [0, 4, 5], [1, 2, 3], [1, 3, 4]], ['#d9d8d2', '#a3a7ac', '#9a9fa5', '#c9c9c4', '#dddbd4', '#e9e6df']), mat);
    const hand = new THREE.Mesh(made([[0, 0, -0.135], [0.16, 0, -0.115], [0.30, 0, -0.045], [0.375, 0, 0.035], [0.20, 0, 0.035], [0, 0, 0.045]].map(([x, y, z]) => [x * s, y, z]), [[0, 1, 4], [0, 4, 5], [1, 2, 4], [2, 3, 4]], ['#9a9fa5', '#83878d', '#3d3f43', '#26272a', '#8f9398', '#c9c9c4']), mat); hand.position.set(0.33 * s, 0.006, 0); arm.add(hand); arm.position.set(0.045 * s, 0.022, -0.03); bird.add(arm); return { s, arm, hand };
  });
  group.add(bird); for (const o of [body, ...wings.flatMap(w => [w.arm, w.hand])]) o.frustumCulled = false;
  const N = 13, tri = new THREE.BufferGeometry(); tri.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, -0.22, 1.05, 0, 0.04, 0, 0, 0.30], 3)); const line = new THREE.InstancedMesh(tri, far, N * 2); line.frustumCulled = false; line.name = 'line of birds'; group.add(line);
  const at = new THREE.Vector3(), to = new THREE.Vector3(), on = new THREE.Vector3(), M = new THREE.Matrix4(), S = new THREE.Matrix4(), up = new THREE.Vector3(0, 1, 0), smooth = t => { t = Math.min(1, Math.max(0, t)); return t * t * (3 - 2 * t); }; let t = 0;
  const pose = () => {
    const u = (t * 7.6 / long + 0.10) % 1; curve.getPointAt(u, at); curve.getPointAt((u + 0.012) % 1, to); curve.getPointAt((u + 0.030) % 1, on); const h1 = Math.atan2(to.x - at.x, to.z - at.z), h2 = Math.atan2(on.x - to.x, on.z - to.z); let turn = h2 - h1; if (turn > Math.PI) turn -= 2 * Math.PI; if (turn < -Math.PI) turn += 2 * Math.PI;
    bird.position.copy(at); bird.rotation.set(0, 0, 0); bird.lookAt(at.x * 2 - to.x, at.y * 2 - to.y, at.z * 2 - to.z); bird.rotateZ(Math.max(-0.6, Math.min(0.6, turn * 1.6)));
    const beat = smooth((Math.sin(t * 0.62) - 0.05) * 2.2), a = Math.sin(t * 13.5), lift = 0.30 + beat * 0.42 * a, bend = -0.20 + beat * 0.36 * Math.sin(t * 13.5 - 1.1); bird.position.y -= beat * 0.02 * a; for (const w of wings) { w.arm.rotation.set(0.26, 0, lift * w.s, 'ZXY'); w.hand.rotation.z = bend * w.s; }
    const run = (t * 9.5) % 620; for (let i = 0; i < N; i++) { const z = 190 - run + i * 4.4, x = -318 - Math.abs(i - 4) * 1.1, y = 4.9 + 0.6 * Math.sin(t * 0.5 + i * 0.55) + 0.25 * Math.sin(i * 2.1), f = 0.12 + 0.42 * Math.max(0, Math.sin(t * 0.8 + i * 0.35)) * Math.sin(t * 7.2 + i * 0.7); for (const s of [0, 1]) { M.makeTranslation(x, y, z); S.makeRotationZ((s ? -1 : 1) * f); M.multiply(S); if (s) M.multiply(S.makeScale(-1, 1, 1)); line.setMatrixAt(i * 2 + s, M); } } line.instanceMatrix.needsUpdate = true;
  };
  pose(); return { group, gull: bird, setHour(id) { mat.color.set(TINT[id].gull); far.color.set(TINT[id].line); }, tick(dt) { t += dt; pose(); }, set t(v) { t = v; pose(); }, dispose() { group.traverse(o => o.geometry && o.geometry.dispose()); mat.dispose(); far.dispose(); } };
}
