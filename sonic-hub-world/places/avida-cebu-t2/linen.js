/* The studio's cloth: the fitted sheet over the mattress, the three pillows, the top sheet pushed off in a heap as he left it on
   the morning of 22/11/2020 (IMG_4537 to IMG_4539), the two curtains drawn aside on their rod, his washing on its hangers
   (IMG_5050, IMG_5056). Each was let fall, pulled and pushed about as cloth by data/cloth (a small simulation: scenes.py),
   and is kept as the grid of points it came to rest in: world/avida-cebu-t2/cloth.bin, fetched when the room is built. The
   creases of the fitted sheet are the ones in his pictures, read off their light (data/cloth/wrinkle.py: crease.webp). Until they
   are here (or if they never come) plain stand-ins lie in their places. */
import * as THREE from 'three';
import * as P from './plan.js';
import { soft, cloth } from './shapes.js';
import { MATTRESS } from './bed.js';

const { CURTAINS, ROD, BED } = P;
/* the sheet over all, laid flat: how long and how wide (data/cloth/made.py: LX, LZ) */
const OVER = [1.8125, 2];

/** the stand-ins: the mattress in its sheet, the pillows, the curtains as waves of cloth */
export function plainLinen(b, m) {
  const M = MATTRESS;
  soft(b, m.sheet, M.x0, M.y0, M.z0, M.x1, M.y1, M.z1, { r: M.r, uv: [0.6, 0.6], step: 0.08, ny: 5 });
  const pillow = (cx, cz, ry, y, w = 0.46, d = 0.7, h = 0.17) => soft(b, m.sheet, cx - w / 2, y, cz - d / 2, cx + w / 2, y + h, cz + d / 2, { r: 0.08, pinch: 0.7, ry, uv: [0.6, 0.6], step: 0.05, ny: 6 });
  pillow(0.53, 1.48, 14, M.y1 - 0.02); pillow(0.5, 0.96, 90, M.y1 - 0.02); pillow(1.21, 0.93, 118, M.y1 - 0.02);
  for (const C of CURTAINS) cloth(b, m.curtain, (s, t) => { const y = ROD.y + 0.03 - t * (ROD.y + 0.02), k = Math.pow(t, 2.2), x0 = C.top[0] + (C.foot[0] - C.top[0]) * k, x1 = C.top[1] + (C.foot[1] - C.top[1]) * k; return [x0 + (x1 - x0) * s, y, ROD.z + (0.045 + 0.03 * k) * Math.sin(s * Math.PI * 9) + 0.05 * k]; }, 72, 14, { U: 11, V: 17 });
}

/** cloth.bin (or made.bin) read back (data/cloth/pack.py says how it is written): { crease: [x0, x1, z0, z1], corner: [cells over an edge, along x and along z], sheets: { name: { nu, nv, pos, ok } } } */
export async function readCloth(buf) {
  const v = new DataView(buf); if (String.fromCharCode(v.getUint8(0), v.getUint8(1), v.getUint8(2), v.getUint8(3)) !== 'CLTH') throw new Error('not cloth.bin');
  const n = v.getUint32(4, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n)));
  const raw = new Uint8Array(await new Response(new Blob([new Uint8Array(buf, 8 + n)]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());
  let o = 0; const out = {};
  for (const [name, h] of Object.entries(head.sheets)) {
    const W = h.nu + 1, N = W * (h.nv + 1), pos = new Float32Array(N * 3), g = new Int32Array(N);
    for (let k = 0; k < 3; k++) {
      const lo = o + k * N, hi = o + 3 * N + k * N;
      for (let i = 0; i < N; i++) { let d = raw[lo + i] | (raw[hi + i] << 8); if (d & 0x8000) d -= 65536; const x = i % W, L = x ? g[i - 1] : 0, U = i >= W ? g[i - W] : 0, D = x && i >= W ? g[i - W - 1] : 0; g[i] = d + L + U - D; pos[i * 3 + k] = h.at[k] + g[i] * head.step; }
    }
    o += 6 * N; let ok = null; if (h.holes) { ok = raw.subarray(o, o + N); o += N; }
    out[name] = { ...h, pos, ok };
  }
  return { crease: head.crease, corner: head.corner, seen: head.seen, sheets: out };
}

/** a sheet as a surface: its normals smooth over it, its picture laid on by the metre (tu × tv), only the cells `keep(i, j)` lets through;
 *  `at(i, j)` the picture's own place for a point instead */
export function surface(q, o = {}) {
  const { nu, nv, pos, ok } = q, W = nu + 1, idx = [], uv = new Float32Array(W * (nv + 1) * 2), h = o.h ?? 0.0125, [tu, tv] = o.uv ?? [0.6, 0.6], full = [];
  const there = (i, j) => !ok || ok[j * W + i];
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) {
    if (!(there(i, j) && there(i + 1, j) && there(i, j + 1) && there(i + 1, j + 1))) continue;
    const a = j * W + i, c = a + W, t = o.flip ? [a, a + 1, c, a + 1, c + 1, c] : [a, c, a + 1, a + 1, c, c + 1]; full.push(...t); if (!o.keep || o.keep(i, j)) idx.push(...t);
  }
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const k = (j * W + i) * 2, p = o.at ? o.at(i, j) : [i * h / tu, j * h / tv]; uv[k] = p[0]; uv[k + 1] = p[1]; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  g.userData = { sheet: q.name, nu, nv };                                                  // (which sheet it is a part of: its light is kept point by point, data/light)
  g.setIndex(full); g.computeVertexNormals(); g.setIndex(idx);                             // (the normals from the whole sheet, so that parts of it meet without a seam)
  return g;
}

/** what the bed's cloth is made of, once its pictures have come: { creaseTex: the fitted sheet's creases, rumpleTex: small faint folds, heapTex: the pieces that are out of the photographs (only for the bed as he left it), madeTex: the creases of the sheet over all (only for the bed made up), caseTex: a pillowcase's gathers (for all beds but the one he left) } — see hangLinen */
export function linenMats(C, m, { creaseTex, rumpleTex, heapTex, madeTex, caseTex }) {
  const both = THREE.DoubleSide, std = o => new THREE.MeshStandardMaterial(o), map = m.sheet.map.clone(), folds = (k, x, y) => { const c = m.sheet.clone(), t = c.normalMap = rumpleTex.clone(); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(x, y); t.needsUpdate = true; c.normalScale.set(k, k); return c; };
  map.repeat.set((C.crease[1] - C.crease[0]) / 0.6, (C.crease[3] - C.crease[2]) / 0.6); creaseTex.anisotropy = rumpleTex.anisotropy = map.anisotropy; rumpleTex.wrapS = rumpleTex.wrapT = THREE.RepeatWrapping;
  const crease = std({ map, normalMap: creaseTex, roughness: 0.66, side: both }); crease.userData.shine = 3; let over = null, cased = null;
  if (madeTex) { const t = m.sheet.map.clone(); t.repeat.set(OVER[0] / 0.6, OVER[1] / 0.6); madeTex.anisotropy = map.anisotropy; over = std({ map: t, normalMap: madeTex, roughness: 0.7, side: both }); over.userData.shine = 0.8; }
  if (caseTex) { const t = m.sheet.map.clone(); t.repeat.set(0.7 / 0.6, 0.48 / 0.6); caseTex.anisotropy = map.anisotropy; cased = std({ map: t, normalMap: caseTex, normalScale: new THREE.Vector2(1.35, 1.35), roughness: 0.7, side: both }); cased.userData.shine = 0.6; }
  if (!heapTex) return { crease, cased, over };
  const slept = m.sheet.clone(); slept.userData.day = [1.02, 0.94, 0.9]; slept.normalMap = rumpleTex; slept.normalScale.set(0.26, 0.26);
  const crumpled = std({ map: heapTex, roughness: 0.72, side: both }), [, , tw, th] = C.seen.towel, [sw, sh] = C.seen.size, pressed = {}, loops = m.terry.normalMap.clone(); crumpled.userData.shine = 0.3; crumpled.userData.fade = [0.332, 0.509, 0.76]; loops.repeat.set(10 * sw / tw, 7 * sh / th); loops.needsUpdate = true;
  const towelled = std({ map: heapTex, normalMap: loops, normalScale: new THREE.Vector2(0.55, 0.55), roughness: 0.98, side: both }); towelled.userData.shine = 0.2; towelled.userData.through = 0.02; towelled.userData.fade = [0.913, 0.767, 0.687];
  for (const [k, n, wide, deep] of [['left', 'left', 0.56, 0.75], ['back', 'pillow_top2', 0.8, 0.48]]) { const c = pressed[k] = crumpled.clone(), t = c.normalMap = rumpleTex.clone(), [, , pw, ph] = C.seen[n]; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(wide / 0.6 * sw / pw, deep / 0.6 * sh / ph); t.needsUpdate = true; c.normalScale.set(0.16, 0.16); }
  return { crease, crumpled, slept, towelled, pressed };
}

/** the bed as he left it on the morning of 22/11/2020 */
function asSlept(S, C, m, { crumpled, slept, towelled, pressed }, put) {
  /* what is out of the photographs, shape and picture (data/cloth/heap.py, corner.py): the top sheet, crumpled as he left it, and the pillow behind it; the left pillow, a folded corner of the sheet and his towel */
  const seen = n => { const q = S[n], [x, y, w, h] = C.seen[n], [W, H] = C.seen.size; return (i, j) => [(x + 0.5 + i / q.nu * (w - 1)) / W, 1 - (y + 0.5 + j / q.nv * (h - 1)) / H]; };
  for (const [n, name, mat] of [['heap', 'linen heap', crumpled], ['pillow', 'linen pillow behind', crumpled], ['left', 'linen pillow left', pressed.left], ['cuff', 'linen corner', crumpled], ['cuff_in', 'linen corner', crumpled], ['towel', 'linen towel', towelled]]) put(surface(S[n], { at: seen(n) }), mat, name);
  put(surface(S.left_under, { h: 0.02 }), slept, 'linen pillow left');
  /* the pillow behind the left one: the case, on top what the photograph shows of it, its open end with the same tucks */
  for (const f of ['top', 'bot']) { const p = S[`pillow_${f}2`], k = 48, o = { flip: f === 'bot' }, top = f === 'top'; put(surface(p, { ...o, keep: i => i < k, h: 0.015, at: top ? seen('pillow_top2') : null }), top ? pressed.back : slept, 'linen pillow'); put(surface(p, { ...o, keep: i => i >= k, at: (i, j) => [(i - k) * 0.015 / 0.1, j * 0.015 / 0.1] }), m.tucks, 'linen pillow hem'); }
}
/** the bed as it was made up for him: the top sheet over all of it, hanging down at the foot and on both sides, its corners in points; four pillows at its head, two and two (IMG_4521, IMG_4522, IMG_4526, IMG_4527). In the last weeks
 *  (`bed`: 'pale') two on the pale sheet, slept on: no picture has that bed's head */
function asMade(S, m, { cased, over }, put, bed) {
  if (bed === 'made') {
    const q = S.over, k = q.hem; put(surface(q, { keep: i => i >= k, at: (i, j) => [i / q.nu, 1 - j / q.nv] }), over, 'linen over'); put(surface(q, { keep: i => i < k, at: (i, j) => [i / k, j * OVER[1] / q.nv / 0.1] }), m.tucks, 'linen over hem');
    for (const f of [S.foot, S.foot_far]) put(surface(f, { at: (i, j) => [(f.at0[0] + i / f.fine) / q.nu, 1 - (f.at0[1] + j / f.fine) / q.nv] }), over, 'linen over corner');          // (its two corners at the foot, in finer folds: pieces of their own)
  }
  /* (each case with one picture over it, its gathers along the seams: across it from its closed end, up it from seam to seam) */
  for (const n of bed === 'made' ? ['p0', 'p1', 'p2', 'p3'] : ['q0', 'q1']) for (const f of ['top', 'bot']) { const p = S[`${n}_${f}`], k = p.hem ?? p.nu, h = p.h ?? 0.015, o = { flip: f === 'bot' }; put(surface(p, { ...o, keep: i => i < k, at: (i, j) => [i / k, j / p.nv] }), cased, 'linen pillow'); if (k < p.nu) put(surface(p, { ...o, keep: i => i >= k, at: (i, j) => [(i - k) * h / 0.1, j * h / 0.1] }), m.tucks, 'linen pillow hem'); }
}

/** the real cloth, made into meshes. `M`, what it is made of: crease (the fitted sheet's cotton, its own creases on it), crumpled (the top sheet's and the pillows' that are out of the photographs, their folds on it), pressed (the two pillows' on the left, small faint folds
 *  under those), towelled (the towel's), slept (the other pillow's, small faint folds), cased (the pillows of the bed made up), over (the sheet over that bed). `bed`: as he left it on the morning of 22/11 ('slept'), made up as he found it ('made': the top sheet over it, four pillows — `L`, made.bin), or with the pale sheet of the last weeks
 *  ('pale'). Gives { meshes: [for the room], washing: { tee, shorts, a, b: [its front, its back] } (about their hangers) } */
export function hangLinen(C, m, M, bed, L) {
  const S = C.sheets, out = [], put = (g, mat, name) => { const k = new THREE.Mesh(g, mat); k.name = name; Object.assign(k.userData, g.userData); k.castShadow = k.receiveShadow = true; k.matrixAutoUpdate = false; out.push(k); return k; };
  for (const T of [S, L && L.sheets]) for (const [n, q] of Object.entries(T || {})) q.name = n;
  /* the fitted sheet: its top with his creases on it, and its sides, over whose edges they go on (their picture has the sides folded up round the top) */
  if (bed === 'made') for (let i = 0, p = S.sheet.pos; i < p.length; i += 3) { p[i] = Math.min(p[i], BED.x1 - 0.012); p[i + 1] -= 0.0055; p[i + 2] = Math.min(Math.max(p[i + 2], BED.z0 + 0.012), BED.z1 - 0.008); }          // (pressed flat under the sheet over it: none of its creases comes through)
  const q = S.sheet, W = q.nu + 1, [cu, cv] = C.corner, [x0, x1, z0, z1] = C.crease, flat = (i, j) => i >= cu && i < q.nu - cu && j >= cv && j < q.nv - cv;
  const at = (i, j) => { const k = (j * W + i) * 3, d = Math.max(0, MATTRESS.y1 + 0.002 - q.pos[k + 1]), x = q.pos[k] + (i < cu ? -d : i > q.nu - cu ? d : 0), z = q.pos[k + 2] + (j < cv ? -d : j > q.nv - cv ? d : 0); return [(x - x0) / (x1 - x0), 1 - (z - z0) / (z1 - z0)]; };
  put(surface(q, { keep: flat, at }), M.crease, 'linen sheet top').userData.fine = true;                                   // (its light is kept finer than its points: every crease of it)
  put(surface(q, { keep: (i, j) => !flat(i, j), at }), M.crease, 'linen sheet sides');
  if (bed === 'slept') asSlept(S, C, m, M, put); else asMade(L.sheets, m, M, put, bed);
  for (const f of ['left', 'right']) put(surface(S[`curtain_${f}`], { h: 0.0125, uv: [0.12, 0.059], flip: true }), m.curtain, 'linen curtain');
  /* the seam of the curtains' double head, a hand's breadth under it (IMG_4537) */
  for (const f of ['left', 'right']) { const q = S[`curtain_${f}`], w = q.nu + 1, p = Array.from({ length: w }, (_, i) => new THREE.Vector3().fromArray(q.pos, (4 * w + i) * 3)); const k = put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p, false, 'centripetal'), 160, 0.0011, 4), m.seam, 'linen curtain seam'); k.castShadow = false; }
  /* the curtains' eyelets, a metal ring each, where the rod goes through the cloth (data/cloth/scenes.py: six, the first 5 cm in, 3.5 cm under its head) */
  const rings = []; for (const f of ['left', 'right']) {
    const q = S[`curtain_${f}`], w = q.nu + 1, at = (i, j) => new THREE.Vector3().fromArray(q.pos, (j * w + i) * 3);
    for (let e = 0; e < 6; e++) { const i = Math.round((0.05 + e * 0.9 / 5) * q.nu), p = at(i, 2), n = at(i + 1, 2).sub(at(i - 1, 2)).cross(at(i, 3).sub(at(i, 1))).normalize(); rings.push(new THREE.Matrix4().compose(p, new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), n), new THREE.Vector3(1, 1, 1))); }
  }
  const R = new THREE.InstancedMesh(new THREE.TorusGeometry(0.0205, 0.0036, 7, 20), m.eyelet, rings.length); rings.forEach((t, i) => R.setMatrixAt(i, t)); R.name = 'linen eyelets'; R.castShadow = R.receiveShadow = true; R.matrixAutoUpdate = false; R.frustumCulled = false; out.push(R);
  const O = new THREE.InstancedMesh(new THREE.CircleGeometry(0.0195, 18), m.hole, rings.length); rings.forEach((t, i) => O.setMatrixAt(i, t)); O.name = 'linen eyelet holes'; O.receiveShadow = true; O.matrixAutoUpdate = false; O.frustumCulled = false; out.push(O);          // (the dark one sees through them)
  const wash = n => ['front', 'back'].map(f => { const q = S[`wash_${n}_${f}`]; return surface(q, { flip: f === 'front', at: (i, j) => [i / q.nu, 1 - j / q.nv] }); });          // (each face with its own picture over all of it: cloths.js, washingMats)
  /* the curtains stir a little in the air of the room: each swings from its rod, a finger's breadth at the floor, slowly and out of step with the other */
  const hung = out.filter(o => o.name === 'linen curtain'), stir = (o, i, t) => { const e = o.matrix.elements, a = 0.0024 * Math.sin(t * 0.61 + i * 2.2) + 0.0014 * Math.sin(t * 1.13 + i), c = 0.0015 * Math.sin(t * 0.47 + i * 1.3 + 1); e[4] = c; e[6] = a; e[12] = -c * ROD.y; e[14] = -a * ROD.y + Math.abs(a) * 0.4; o.matrixWorldNeedsUpdate = true; };
  return { meshes: out, stir(t) { hung.forEach((o, i) => stir(o, i, t)); }, washing: { tee: wash('tee'), shorts: wash('shorts'), a: wash('small_a'), b: wash('small_b') } };
}
