/* The walk south of the two dark towers, between them and the parking structure: the way he went from his car to the door on working
   days. Paving in bands of two greys, long beds of grasses under date palms, clipped hedges, white tubes of light on steel posts,
   taller ones along the parking structure, silver pots before the glass. att-walk.json holds what stands where, what it rests on and
   what is guessed; att-yard.json the same for the yard a hundred metres further east, which he photographed on 29/4/2021: the tables
   under the palms, the sunshades folded, the row of steel bollards. Both are a part of the towers' site (att.js) and drawn when he is near. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { Acc } from '../../engine/world/sitekit.js';
import { plantMaterial, treeAt, shrubAt, hedgeBox, tuftAt, datePalmAt, dateMaterial, mergePlants } from '../../engine/plants.js';
import { lamplit } from '../../engine/world/lamplight.js';
import WALK from './att-walk.json';
import YARD from './att-yard.json';

/** pale concrete poured in place: a fine grain, a joint every 3.6 m */
const slabTex = () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(23); g.fillStyle = '#c3bdb0'; g.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { const x = R() * w, y = R() * h, r = 40 + R() * 110, q = g.createRadialGradient(x, y, 0, x, y, r), v = R() < 0.5 ? '90,84,74' : '235,230,220'; q.addColorStop(0, `rgba(${v},${0.05 + R() * 0.07})`); q.addColorStop(1, `rgba(${v},0)`); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  for (let i = 0; i < 9000; i++) { const v = R() < 0.5 ? 40 : 240; g.fillStyle = `rgba(${v},${v},${v},${0.04 + R() * 0.08})`; g.fillRect(R() * w, R() * h, 1.4, 1.4); } g.fillStyle = 'rgba(70,64,56,0.6)'; g.fillRect(0, 0, w, 2.4); g.fillRect(0, 0, 2.4, h);
}, { aniso: 8 });
/** plain shapes made one (mergePlants wants a colour and a sway of each corner) */
const one = list => mergePlants(list.map(g => { const n = g.attributes.position.count; g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(3 * n).fill(1), 3)); g.setAttribute('sway', new THREE.BufferAttribute(new Float32Array(n), 1)); return g; }));
const C = c => new THREE.Color(c), TOP = 0.035, KERB = 0.16;
/** small paving stones in a running bond, 2.4 m each way (a stone 30 × 15 cm): near white, each a little its own (their colour is on the corners) */
const paverTex = () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(17), nx = 8, ny = 16, a = w / nx, b = h / ny; g.fillStyle = '#a39f98'; g.fillRect(0, 0, w, h);
  for (let j = 0; j < ny; j++) for (let i = -1; i < nx; i++) { const x = (i + (j % 2) / 2) * a, v = 218 + R() * 30, warm = (R() - 0.5) * 9; g.fillStyle = `rgb(${v + warm | 0},${v | 0},${v - warm | 0})`; for (const o of [0, w]) g.fillRect(x + o + 1.6, j * b + 1.6, a - 3.2, b - 3.2); }
  for (let i = 0; i < 9000; i++) { const v = R() < 0.5 ? 0 : 255; g.fillStyle = `rgba(${v},${v},${v},${0.03 + R() * 0.07})`; g.fillRect(R() * w, R() * h, 1 + R() * 2, 1 + R() * 2); }
  for (let i = 0; i < 26; i++) { const x = R() * w, y = R() * h, r = 30 + R() * 90, G = g.createRadialGradient(x, y, 0, x, y, r); G.addColorStop(0, `rgba(70,64,56,${0.03 + R() * 0.05})`); G.addColorStop(1, 'rgba(70,64,56,0)'); g.fillStyle = G; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
}, { aniso: 8 });

/** plain letters on a pale slab that is lit from within after dark, the first line the largest */
const signTex = words => canvasTex(256, 512, (g, w, h) => { g.fillStyle = '#eef2f4'; g.fillRect(0, 0, w, h); g.fillStyle = '#dfe9ee'; g.fillRect(w * 0.1, h * 0.36, w * 0.8, h * 0.56); g.fillStyle = '#1d2329'; g.textAlign = 'left'; g.textBaseline = 'middle'; words.forEach((t, i) => { g.font = `600 ${i ? 24 : 46}px "Be Vietnam Pro", Arial, sans-serif`; g.fillText(t, w * (i ? 0.18 : 0.14), i ? h * (0.36 + i * 0.075) : h * 0.13); }); }, { repeat: false });

/** put: how the site takes a mesh (name, whether it throws a shadow) · glassM: the glass of the towers' ground floors, the doors' too */
export function buildAttWalk({ put, glassM }) {
  const paveM = new THREE.MeshStandardMaterial({ map: paverTex(), vertexColors: true, roughness: 0.92, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 }), slabM = new THREE.MeshStandardMaterial({ map: slabTex(), roughness: 0.9, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 }), plainM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8 }), steelM = new THREE.MeshStandardMaterial({ color: '#b4b8bc', roughness: 0.32, metalness: 0.8 }), tubeM = new THREE.MeshStandardMaterial({ color: '#f3f2ee', roughness: 0.4, emissive: '#fff0d2', emissiveIntensity: 0 }), signM = new THREE.MeshStandardMaterial({ map: signTex(YARD.sign.words), roughness: 0.5, emissive: '#ffffff', emissiveIntensity: 0 }); signM.emissiveMap = signM.map; const hollowM = new THREE.MeshStandardMaterial({ color: '#22262a', roughness: 0.95, emissive: '#d8b27a', emissiveIntensity: 0 });
  const doorM = glassM.clone(); doorM.map = null;      // (after dark the light of the hall behind it)
  const P = Acc(1), S = Acc(1), G = Acc(2), D = Acc(3), blue = Acc(1), hollow = Acc(1), leaves = Acc(1), plants = [], palms = [], steel = [], tubes = [], spots = [], R = rng(41), pale = C('#c9c4b9'), earth = { grass: C('#6d5d49'), gravel: C('#c3ab80'), hedge: C('#5f5444') };
  const BLOND = ['#8f9660', '#a59c6e', '#7f8c56', '#9b9066', '#73854e'], IRON = C('#a7abae');
  const cyl = (r0, r1, h, x, y, z, n = 14, into = steel) => { const g = new THREE.CylinderGeometry(r1, r0, h, n, 1); g.translate(x, y + h / 2, z); into.push(g); }, post = (r, h, x, y, z, into) => cyl(r, r, h, x, y, z, 12, into);
  const flat = (A, x0, z0, x1, z1, k, m, y = TOP) => A.quad([x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], k, [x0 / m, -z1 / m, x1 / m, -z1 / m, x1 / m, -z0 / m, x0 / m, -z0 / m]);
  const frame = (x0, z0, x1, z1, y, k, c) => { G.box(x0, 0, z0, x1, y, z0 + k, c, 'y'); G.box(x0, 0, z1 - k, x1, y, z1, c, 'y'); G.box(x0, 0, z0 + k, x0 + k, y, z1 - k, c, 'yzZ'); G.box(x1 - k, 0, z0 + k, x1, y, z1 - k, c, 'yzZ'); };
  [WALK, YARD].forEach((W, w) => {
    const T = W.tones.map(C), of = k => W[k] || [];
    /* the ground */
    const slab = (x0, z0, x1, z1, k) => flat(P, x0, z0, x1, z1, T[k], 2.4), bands = (q, ks) => { for (let x = q.x0, n = 0; x < q.x1 - 0.01; x += q.step, n++) slab(x, q.z0, Math.min(q.x1, x + q.step), q.z1, ks[n % ks.length]); };
    of('bands').forEach(([x, k], i, B) => { if (i + 1 < B.length) slab(x, W.plaza[0], B[i + 1][0], W.plaza[1], k); }); if (W.tower) bands(W.tower, [0, 5]); if (W.south) bands(W.south, [0, 1, 5]); for (const [q, k] of [[W.drive, 4], [W.kerb, 2]]) if (q) slab(q.x0, q.z0, q.x1, q.z1, k);
    if (W.stripes) { const q = W.stripes; let x = q.x0; for (let a = q.first; x < q.x1 - 0.01; a += q.every) { const e = Math.min(q.x1, a); if (e > x) slab(x, q.z0, e, q.z1, 1); if (e < q.x1) slab(e, q.z0, Math.min(q.x1, e + q.pale), q.z1, 2); x = e + q.pale; } }
    for (const [x0, z0, x1, z1] of of('slabs')) flat(S, x0, z0, x1, z1, C('#ffffff'), 3.6);
    /* beds: a pale kerb, earth or gravel within; the raised one has a low wall */
    const grass = (x, y, z, r, tint, seed) => plants.push(seed % (w ? 9 : 4) ? tuftAt({ r: r * (w ? 1.35 : 1.1), h: (w ? 0.62 : 0.42) + r * 0.75, seed, at: [x, y - 0.04, z], tint: w && y < 0.3 ? '#66753f' : tint }) : shrubAt({ r: r * 0.95, seed, at: [x, y, z], tint: '#5f7d44', cards: 20 }));
    [...of('beds'), ...of('raised').map(q => [...q, 'grass', 0.5])].forEach(([x0, z0, x1, z1, kind, y = KERB], n) => {
      const k = y > 0.3 ? 0.28 : 0.14, e = y - 0.05; frame(x0, z0, x1, z1, y, k, pale); G.quad([x0 + k, e, z1 - k], [x1 - k, e, z1 - k], [x1 - k, e, z0 + k], [x0 + k, e, z0 + k], earth[kind]);
      if (kind === 'hedge') return; const step = kind === 'grass' ? 1.25 : 2.6, deep = w ? 0.6 : Math.min(kind === 'grass' ? 1.3 : 0.9, (z1 - z0) * 0.3); let i = 0;
      for (let x = x0 + 0.8; x < x1 - 0.5; x += step) for (let z = z0 + deep; z < z1 - deep + 0.1; z += step, i++) { if (R() < 0.18) continue; const u = x + (R() - 0.5) * 0.6, v = z + (R() - 0.5) * 0.6; if (W.palms.some(([a, b]) => Math.hypot(a - u, b - v) < 0.75) || W.hedges.some(h => u > h[0] - 0.4 && u < h[2] + 0.4 && v > h[1] - 0.4 && v < h[3] + 0.4)) continue; grass(u, y, v, 0.34 + R() * 0.22, BLOND[(R() * 5) | 0], 900 + w * 3000 + n * 100 + i); }
    });
    W.hedges.forEach(([x0, z0, x1, z1], k) => { const y = of('raised').some(q => x0 > q[0] && x1 < q[2] && z0 > q[1] && z1 < q[3]) ? 0.42 : KERB - 0.05, tall = of('beds').some(q => q[4] === 'hedge' && x0 >= q[0] && x1 <= q[2] && z0 >= q[1] && z1 <= q[3]); plants.push(hedgeBox({ x0, y0: y, z0, x1, y1: y + (tall ? 1.0 : 0.55), z1, seed: 31 + k + w * 20, tint: '#64803f' })); });
    if (W.row) for (let z = W.row.z0, k = 0; z <= W.row.z1; z += W.row.every, k++) plants.push(shrubAt({ r: 0.55, seed: 77 + k, at: [W.row.x, KERB, z], tint: '#5f7c3c', cards: 24 }));
    if (W.lawn) { const [x0, z0, x1, z1] = W.lawn, k = 0.3, y = 0.46; frame(x0, z0, x1, z1, y, k, C('#c4ab9a')); plants.push(hedgeBox({ x0: x0 + k - 0.05, y0: 0.2, z0: z0 + k - 0.05, x1: x1 - k + 0.05, y1: y - 0.02, z1: z1 - k + 0.05, seed: 91, tint: '#86a04a' })); }
    of('trees').forEach(([x, z, h, r], k) => { if (!W.beds.some(b => x > b[0] && x < b[2] && z > b[1] && z < b[3])) G.box(x - 0.75, TOP, z - 0.75, x + 0.75, TOP + 0.02, z + 0.75, C('#5a5248'), 'y'); plants.push(treeAt(w ? 'fig' : 'round', { h, r, seed: 83 + k, at: [x, 0.05, z], tint: w ? '#5b7540' : '#6d8748' })); });
    W.palms.forEach(([x, z, h], k) => palms.push(datePalmAt({ h, r: 4.2 + (k * 3 % 5) * 0.1, seed: 700 + k + w * 40, at: [x, 0.05, z] }))); of('fans').forEach(([x, z, h, r], k) => palms.push(datePalmAt({ h: h ?? 1.5 + (k * 5 % 4) * 0.3, r: r ?? 2.1, n: h ? 24 : 17, seed: 780 + k, tint: '#7f9a5c', at: [x, 0.1, z] })));
    for (const [x, z] of [...W.palms, ...of('fans')]) G.post(x, z, 0.26, 0.26, 0.04, 1.9, C('#6f6252'), 8, false); for (const [x, z] of of('trees')) G.post(x, z, 0.09, 0.09, 0.04, 1.7, C('#6f6252'), 6, false);      // (inside the trunks: what stops him)
    /* silver pots with dark red leaves, benches, bins */
    W.pots.forEach(([x, z], k) => { G.post(x, z, 0.22, 0.42, TOP, 0.84, C('#b4b8ba'), 20); plants.push(shrubAt({ r: 0.5, seed: 60 + k + w * 9, at: [x, 0.78, z], tint: k % 3 ? '#3c2029' : '#4c262b', cards: 26 })); });
    for (const [x, z] of W.benches) { const wood = C('#8c6f52'); for (let k = 0; k < 4; k++) G.box(x - 0.9, 0.43, z - 0.24 + k * 0.125, x + 0.9, 0.47, z - 0.14 + k * 0.125, wood); for (const s of [-0.7, 0.7]) G.box(x + s - 0.03, TOP, z - 0.22, x + s + 0.03, 0.43, z + 0.24, C('#8f9498')); }
    for (const [x, z] of W.bins) cyl(0.27, 0.27, 0.92, x, TOP, z, 18);
    /* tables of grey metal on one foot, two or three chairs of thin bars at each, sunshades folded round their poles (6754, 6755) */
    of('tables').forEach(([x, z, a], n) => {
      cyl(0.46, 0.46, 0.025, x, 0.72, z, 28); G.box(x - 0.045, TOP, z - 0.045, x + 0.045, 0.72, z + 0.045, IRON, 'yY'); G.box(x - 0.25, TOP, z - 0.25, x + 0.25, TOP + 0.02, z + 0.25, IRON, 'y');
      for (let k = 0; k < 2 + n % 2; k++) { const t = (a + k * (n % 2 ? 122 : 176)) * Math.PI / 180, ux = Math.cos(t), uz = Math.sin(t), at = (f, s) => [x + ux * f - uz * s, z + uz * f + ux * s], bar = (p, q, y0, y1, r) => G.bar([p[0], y0, p[1]], [q[0], y1, q[1]], r, IRON);
        for (const s of [-0.21, 0.21]) { bar(at(0.52, s), at(0.55, s), TOP, 0.44, 0.02); bar(at(0.92, s), at(0.99, s), 0.44, 0.86, 0.02); bar(at(1.0, s), at(0.92, s), TOP, 0.44, 0.02); } for (let j = 0; j < 7; j++) bar(at(0.55 + j * 0.062, -0.21), at(0.55 + j * 0.062, 0.21), 0.445, 0.445, 0.018); for (let j = 0; j < 5; j++) bar(at(0.935 + j * 0.012, -0.21), at(0.935 + j * 0.012, 0.21), 0.55 + j * 0.075, 0.55 + j * 0.075, 0.018); }
    });
    for (const [x, z] of of('shades')) { G.post(x, z, 0.3, 0.26, TOP, 0.13, C('#c9a99a'), 18); G.post(x, z, 0.022, 0.022, 0.13, 2.75, C('#b9875e'), 8); G.post(x, z, 0.17, 0.10, 1.05, 1.9, C('#d5cfc4'), 9); G.post(x, z, 0.10, 0.05, 1.9, 2.5, C('#cfc9be'), 9); G.post(x, z, 0.16, 0.03, 2.5, 2.72, C('#ddd8ce'), 9); }
    if (W.bollards) { const q = W.bollards; for (let z = q.z0; z <= q.z1 + 0.01; z += q.every) { post(0.065, 0.95, q.x, TOP, z, steel); cyl(0.13, 0.13, 0.03, q.x, TOP, z, 16); } }
    /* the parking structure's own front (6752, 6753): white columns every 6.1 m, a white breast wall to each deck, dark within; over the ninth deck a band of dark blue glass; green hanging from a few of the decks */
    for (const { side, at: o, a, b } of of('decks')) {
      const K = C('#dfe1e0'), dn = side === 'N' || side === 'W' ? -1 : 1, bx = (u0, y0, d0, u1, y1, d1, k, skip) => { const p = o + dn * d0, q = o + dn * d1; if (side === 'N') D.box(u0, y0, Math.min(p, q), u1, y1, Math.max(p, q), k, skip); else D.box(Math.min(p, q), y0, u0, Math.max(p, q), y1, u1, k, skip); };
      { const e = o + dn * 0.01, q = side === 'N' ? [[b, e], [a, e]] : side === 'W' ? [[e, a], [e, b]] : [[e, b], [e, a]]; hollow.quad([q[0][0], 0, q[0][1]], [q[1][0], 0, q[1][1]], [q[1][0], 36.6, q[1][1]], [q[0][0], 36.6, q[0][1]], C('#ffffff')); } const n = Math.round((b - a) / 6.1); for (let i = 0; i <= n; i++) { const u = a + (b - a) * i / n; bx(u - 0.29, 0, 0, u + 0.29, 36.6, 0.62, K, 'yY'); }
      for (let k = 0; k < 10; k++) { const y = 3.9 + 3.3 * k; bx(a, y - 0.32, 0, b, y + 0.86, 0.34, K, 'xX'); bx(a, y - 0.5, 0, b, y - 0.32, 0.18, C('#8d8272'), 'xX'); } bx(a - 0.1, 36.3, 0, b + 0.1, 37.0, 0.7, K, ''); if (side === 'N') blue.quad([b, 37, o - 0.3], [a, 37, o - 0.3], [a, 44.1, o - 0.3], [b, 44.1, o - 0.3], C('#ffffff')); else if (side === 'W') blue.quad([o - 0.3, 37, a], [o - 0.3, 37, b], [o - 0.3, 44.1, b], [o - 0.3, 44.1, a], C('#ffffff')); else blue.quad([o + 0.3, 37, b], [o + 0.3, 37, a], [o + 0.3, 44.1, a], [o + 0.3, 44.1, b], C('#ffffff'));
    }
    of('vines').forEach(([x, y, l], k) => plants.push(hedgeBox({ x0: x, y0: y - 0.85 - (k % 3) * 0.2, z0: -801.2, x1: x + l, y1: y + 0.3, z1: -800.75, seed: 140 + k, tint: '#5c7a3a' })));
    if (W.canopy) { const q = W.canopy, K = C('#e7e8e6'); for (const [y0, y1] of q.bands) G.box(q.x - 1.5, y0, q.z0, q.x, y1, q.z1, K, 'X'); for (let k = 0; k < q.columns; k++) G.post(q.x - 1.9, q.z0 + 1.6 + (q.z1 - q.z0 - 3.2) * k / (q.columns - 1), 0.34, 0.34, TOP, 9.0, K, 16); }      // (the next tower's front: two white bands and a row of round columns)
    if (W.sign) { const q = W.sign; for (const s of [-1, 1]) { const g = new THREE.PlaneGeometry(q.w, q.h); g.rotateY(s * Math.PI / 2); const m = new THREE.Mesh(g, signM); m.position.set(q.x + s * 0.13, TOP + 0.12 + q.h / 2, q.z); m.updateMatrix(); put(m, 'att fine walk sign ' + (s > 0 ? 'e' : 'w'), false); } G.box(q.x - 0.125, TOP, q.z - q.w / 2, q.x + 0.125, TOP + 0.16 + q.h, q.z + q.w / 2, C('#e3e8ea'), 'y'); }
    /* the lights: tubes on posts, blades along the parking structure, knee-high ones */
    for (const [x, z] of W.tubes) { post(0.075, 2.35, x, TOP, z, steel); post(0.095, 1.95, x, TOP + 2.35, z, tubes); post(0.1, 0.03, x, TOP + 4.3, z, steel); spots.push([x, z, 4.6]); }
    for (const [x, z] of W.blades) { G.post(x, z, 0.085, 0.07, TOP, 4.75, C('#e3e5e4'), 10); const c = Math.cos(0.16), s = Math.sin(0.16), q = (u, v, d) => [x + u, TOP + 4.78 - v * s + d * c, z - 0.55 + v * c + d * s], K = C('#e6e7e5'); for (const [d, f] of [[0.03, 1], [-0.03, -1]]) { const a = [q(-0.24, -0.8, d), q(0.24, -0.8, d), q(0.24, 0.8, d), q(-0.24, 0.8, d)]; G.quad(...(f > 0 ? a.reverse() : a), K); } const u = new THREE.BoxGeometry(0.3, 0.012, 1.2); u.rotateX(0.16); u.translate(x, TOP + 4.745, z - 0.55); tubes.push(u); spots.push([x, z - 0.6, 5.4]); }
    for (const [x, z] of of('lights')) { post(0.07, 0.55, x, TOP, z, steel); post(0.062, 0.4, x, TOP + 0.55, z, tubes); post(0.07, 0.03, x, TOP + 0.95, z, steel); spots.push([x, z, 1.7]); }
    /* the door (which of the building's it was is guessed): leaves of glass in steel, a thin roof over them */
    { const [x, z] = W.door, H = W.doorWide || 1.25, K = C('#9aa0a5'); for (const s of [-H, 0, H]) G.box(x + s - 0.04, TOP, z - 0.06, x + s + 0.04, 2.62, z + 0.05, K); G.box(x - H - 0.04, 2.54, z - 0.06, x + H + 0.04, 2.66, z + 0.05, K); G.box(x - H - 0.04, TOP, z - 0.05, x + H + 0.04, 0.12, z + 0.04, K); leaves.box(x - H, 0.12, z - 0.02, x + H, 2.54, z + 0.02, K, 'yYxXz'); for (const s of [-0.12, 0.12]) G.box(x + s - 0.018, 0.85, z + 0.06, x + s + 0.018, 1.55, z + 0.095, K); G.box(x - H - 0.45, 2.86, z - 0.05, x + H + 0.45, 2.96, z + 1.5, C('#4a5159')); spots.push([x, z + 1.2, 2.6]); }
  });
  put(P.mesh(paveM, 'x', false), 'att fine walk paving', false); put(S.mesh(slabM, 'x', false), 'att fine walk slabs', false);
  put(D.mesh(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85 }), 'x'), 'att towers deck', true); put(hollow.mesh(hollowM, 'x', false), 'att towers deck dark', false); put(blue.mesh(new THREE.MeshStandardMaterial({ color: '#33475e', roughness: 0.2, metalness: 0.6, envMapIntensity: 1.2 }), 'x', false), 'att towers deck glass', false);
  /* what the lights leave on the ground after dark; what stands by them takes the same light (engine/world/lamplight.js reads these pools from above with the streets' own) */
  const glowM = new THREE.MeshBasicMaterial({ map: canvasTex(128, 128, (g, w) => { const q = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); for (const [t, v] of [[0, 255], [0.3, 140], [0.65, 40], [1, 0]]) q.addColorStop(t, `rgb(${v},${v},${v})`); g.fillStyle = q; g.fillRect(0, 0, w, w); }, { repeat: false }), color: '#9c8664', blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8 });
  const glow = new THREE.InstancedMesh(new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2), glowM, spots.length), M4 = new THREE.Matrix4(); spots.forEach(([x, z, r], k) => { glow.setMatrixAt(k, M4.makeScale(r, 1, r).setPosition(x, TOP + 0.012, z)); glow.setColorAt(k, C('#ffffff')); }); glow.layers.enable(12); glow.renderOrder = 3; glow.visible = false; glow.frustumCulled = false; const dark = new THREE.Group(); dark.name = 'att fine walk night'; dark.add(glow); glow.matrixAutoUpdate = false;
  for (const m of [plainM, steelM]) lamplit(m); { const m = dateMaterial(); if (!m.userData.lamplit) { m.userData.lamplit = true; lamplit(m, true); } }
  put(G.mesh(plainM, 'x'), 'att fine walk beds', true); put(leaves.mesh(doorM, 'x', false), 'att fine walk doors', false); put(new THREE.Mesh(one(steel), steelM), 'att fine walk steel', true); put(new THREE.Mesh(one(tubes), tubeM), 'att fine walk tubes', false);
  put(new THREE.Mesh(mergePlants(plants), plantMaterial()), 'att trees walk', true);
  put(new THREE.Mesh(mergePlants(palms), dateMaterial()), 'att trees dates', true);
  return { night: dark, setHour(id) { const n = id === 'toi'; tubeM.emissiveIntensity = n ? 1.9 : 0; signM.emissiveIntensity = n ? 0.9 : 0; hollowM.emissiveIntensity = n ? 0.22 : 0; doorM.emissiveIntensity = n ? 0.6 : 0; glow.visible = n; } };
}
