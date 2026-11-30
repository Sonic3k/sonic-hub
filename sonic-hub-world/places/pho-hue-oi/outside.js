/* What the glass shows: the covered walk under the arcade, its block piers, the two red umbrellas, the lot with cars
   standing nose-in to the walk, its islands and trees, the pet shop and the supermarket across it. Seen from inside
   only — nobody walks here; in the South Bay world the whole centre is a site of its own (built by `hueoi` from the
   same survey), and a visitor who goes out by the door is there. Numbers: plan.js, OUT (local metres). */
import * as THREE from 'three';
import { M } from '../../engine/tex.js';
import { plantMaterial, treeAt, hedgeBox, mergePlants, plantTime } from '../../engine/plants.js';
import { carGeo, CAR_COLOURS } from '../../engine/world/tiles.js';
import { X } from './mat.js';
import * as P from './plan.js';

const { ROOM, OUT, FRONT } = P, W = ROOM.w, D = ROOM.d;

export function buildOutside(b, scene, ctx) {
  const conc = M.concrete('#c9c3b6', 4, 0.5), asphalt = M.concrete('#4b4b4a', 9, 0.35), stucco = M.concrete('#d6c7ad', 6, 0.35);
  const cream = M.concrete('#e4dbc6', 6, 0.3), teal = M.plain('#2f7f86', 0.25, 0.1), pink = M.plain('#d9a294', 0.8), white = M.plain('#e6e4dc', 0.85);
  const red = M.plain('#b3262b', 0.75), iron = M.plain('#1d1d1f', 0.5, 0.5), mulch = M.plain('#5a4330', 0.95);
  const zw = D + 0.15, za = OUT.arcade, zl = OUT.lot, east = P.UNIT.x0 + 39.4 - P.WORLD.x;     // the walk begins at the front's face; the arcade's line; the lot; the row's east end

  /* ── the walk and the lot: the walk level with the floor inside, the lot a kerb lower ── */
  b.box(conc, -2.2, -0.14, zw, east + 1, -0.005, zl, { uv: [2, 2], uvw: true });
  b.box(conc, OUT.west.walk[0], -0.14, -6, -0.2, -0.005, zl, { uv: [2, 2], uvw: true });   // the walk along the west end
  b.box(asphalt, -90, -0.3, -30, 70, -0.13, 120, { uv: [3, 3], uvw: true });
  b.box(conc, -2.2, -0.14, zl - 0.15, east + 1, -0.01, zl, { uv: [2, 2], uvw: true });                       // the kerb

  /* ── the arcade [sv]: a tan soffit over the walk, the teal tile band and the tan wall above its edge, the piers ── */
  b.box(stucco, -0.6, OUT.soffit, zw, east + 0.6, OUT.soffit + 0.25, za + OUT.pierDeep / 2, { uv: [2, 2], uvw: true });
  b.box(stucco, FRONT.x0, FRONT.head, D + 0.15, W + 0.1, OUT.soffit, D + 0.2, { uv: [2, 2], uvw: true });   // the wall between the glass's head and the soffit
  b.box(teal, -0.6, OUT.band[0], za + OUT.pierDeep / 2, east + 0.6, OUT.band[1], za + OUT.pierDeep / 2 + 0.03, { cast: false });
  b.box(stucco, -0.6, OUT.band[1], za - 0.1, east + 0.6, 5.6, za + OUT.pierDeep / 2, { uv: [2, 2], uvw: true });
  b.box(pink, -0.6, 5.6, za - 0.1, east + 0.6, 5.85, za + OUT.pierDeep / 2 + 0.04, { cast: false });
  for (const p of OUT.piers) {
    const z0 = za - OUT.pierDeep / 2, z1 = za + OUT.pierDeep / 2;
    if (p.corner) { b.box(X.block(), p.x0, 0, z0, p.x1, 1.5, z1, { uv: [1.6, 1.6], uvw: true }); b.box(cream, p.x0 + 0.03, 1.5, z0 + 0.03, p.x1 - 0.03, OUT.band[0], z1 - 0.03, { uv: [2, 2], uvw: true }); }
    else b.box(X.block(), p.x0, 0, z0, p.x1, OUT.band[0], z1, { uv: [1.6, 1.6], uvw: true });
  }
  /* the west end of the building past the corner pier: its end wall in the tan stucco, the walk, a red awning [sv] */
  b.box(stucco, -0.4, 0, -6, -0.2, 5.6, zw, { uv: [2, 2], uvw: true });
  b.box(red, OUT.west.walk[0] + 0.4, 2.25, OUT.west.awning[0], -0.4, 2.3, OUT.west.awning[1]);

  /* ── the neighbours' fronts east along the walk: dark glass in bronze frames under the same bulkhead ── */
  const zn = D + 0.06;
  b.box(M.plain('#20262a', 0.15), W + 0.2, FRONT.sill, zn - 0.02, east - 0.3, FRONT.head, zn + 0.02, { cast: false });
  for (let x = W + 0.15; x < east; x += 1.62) b.box(X.bronze(), x, 0, zn - 0.05, x + 0.06, FRONT.head, zn + 0.05);
  b.box(X.bronze(), W + 0.1, FRONT.transom - 0.03, zn - 0.05, east, FRONT.transom + 0.03, zn + 0.05);

  /* ── the umbrellas, shut, and their tables under the arcade (7779, 7780) ── */
  for (const [x, z] of OUT.umbrellas) {
    b.cyl(iron, x, 0, z, 0.2, 0.03, { seg: 12 }); b.cyl(M.plain('#8a8d8e', 0.4, 0.6), x, 0.03, z, 0.02, 2.4, { seg: 8 });
    b.cyl(red, x, 1.05, z, 0.1, 0.55, { r2: 0.15, seg: 10 }); b.cyl(red, x, 1.6, z, 0.15, 0.84, { r2: 0.035, seg: 10 }); b.cyl(red, x, 2.44, z, 0.035, 0.1, { r2: 0.012, seg: 8 });   // the canopy, shut, hanging in folds
  }
  for (const [x, z] of [[4.6, D + 1.0], [1.9, D + 1.0]]) {                                                    // [sv] 3/2022: tables and chairs before the glass
    b.cyl(iron, x, 0, z, 0.22, 0.03, { seg: 12 }); b.cyl(iron, x, 0.03, z, 0.025, 0.7, { seg: 8 }); b.box(iron, x - 0.36, 0.71, z - 0.36, x + 0.36, 0.74, z + 0.36);
    for (const s of [-1, 1]) { const cx = x + s * 0.55; b.box(iron, cx - 0.2, 0.43, z - 0.2, cx + 0.2, 0.46, z + 0.2); for (const [dx, dz] of [[-0.18, -0.18], [0.18, -0.18], [-0.18, 0.18], [0.18, 0.18]]) b.box(iron, cx + dx - 0.012, 0, z + dz - 0.012, cx + dx + 0.012, 0.43, z + dz + 0.012); b.box(iron, cx + s * 0.18, 0.46, z - 0.2, cx + s * 0.2, 0.86, z + 0.2); }
  }

  /* ── the lot [sat]: the row of stalls nose-in to the walk, the aisle, the islands, the stalls beyond, the big lot west ── */
  const S = OUT.stalls, line = (x0, z0, x1, z1) => b.box(white, x0, -0.128, z0, x1, -0.126, z1, { cast: false });
  for (let i = 0; i <= S.n; i++) line(S.x0 + i * S.w - 0.05, S.z0, S.x0 + i * S.w + 0.05, S.z1);
  const R2 = OUT.rows2[0];
  for (let x = R2.x0; x <= R2.x1 + 0.01; x += 2.7) line(x - 0.05, R2.z0, x + 0.05, R2.z1);
  line(R2.x0, (R2.z0 + R2.z1) / 2 - 0.05, R2.x1, (R2.z0 + R2.z1) / 2 + 0.05);
  const R3 = OUT.rows2[1];
  for (let z = R3.z0; z <= R3.z1 + 0.01; z += 2.7) line(R3.x0, z - 0.05, R3.x1, z + 0.05);
  for (const [x0, z0, x1, z1, what] of OUT.islands) {
    b.box(red, x0, -0.13, z0, x1, 0.02, z1); b.box(mulch, x0 + 0.15, 0.02, z0 + 0.15, x1 - 0.15, 0.04, z1 - 0.15, { cast: false });
    if (what === 'lamp') { const x = (x0 + x1) / 2, z = (z0 + z1) / 2, grey = M.plain('#6a6d70', 0.5, 0.5); b.cyl(conc, x, 0, z, 0.25, 0.6, { seg: 10 }); b.cyl(grey, x, 0.6, z, 0.07, 6.9, { seg: 8 }); for (const s of [-1, 1]) { b.box(grey, x + s * 0.05, 7.4, z - 0.07, x + s * 0.75, 7.48, z + 0.07); b.box(grey, x + s * 0.55, 7.3, z - 0.22, x + s * 1.05, 7.5, z + 0.22); b.box(ctx.lampMat('#ffe2b0', 2.6, 0.9, 0), x + s * 0.58, 7.29, z - 0.19, x + s * 1.02, 7.3, z + 0.19, { cast: false }); } }
  }
  /* the big lot west of the building: rows of stalls running north–south [sat] */
  for (const x of [-12, -27, -42, -57]) { line(x - 0.05, -20, x + 0.05, 70); for (let z = -20; z <= 70; z += 2.7) { line(x - 5.4, z - 0.05, x - 0.05, z + 0.05); line(x + 0.05, z - 0.05, x + 5.4, z + 0.05); } }

  /* ── the shops across the lot [photo][map]: the supermarket's long front with the pet shop at its east end ── */
  const Sh = OUT.shop;
  b.box(stucco, -100, -0.13, Sh.z, Sh.x1, Sh.h, Sh.z + 40, { uv: [3, 3], uvw: true });
  b.box(M.plain('#a9967d', 0.9), Sh.x0 - 0.3, Sh.h - 1.1, Sh.z - 0.5, Sh.x1 + 0.3, Sh.h + 0.6, Sh.z, { cast: false });
  b.box(M.plain('#1f2529', 0.2), Sh.x0 + 2, 0, Sh.z - 0.06, Sh.x1 - 2, 3.0, Sh.z, { cast: false });
  b.quad(X.word(Sh.word, '#f3f1ea', '#22507f', 512, 128, 92), '-z', (Sh.x0 + Sh.x1) / 2, Sh.h - 0.25, Sh.z - 0.52, 7.2, 1.8, { cast: false });
  b.box(M.plain('#1f2529', 0.2), -60, 0, Sh.z - 0.06, -8, 3.2, Sh.z, { cast: false }); b.box(M.plain('#b2a48c', 0.9), -70, 7.0, Sh.z - 0.6, -2, 9.4, Sh.z, { cast: false });
  b.box(stucco, -100, -0.13, -60, -70, 7.5, -10, { uv: [3, 3], uvw: true });                                  // [sat] the four shops on the big lot's west edge, far off

  /* ── cars and trees: the engine's own (one shape of parked car for every place; leaves on cards) ── */
  const R = (() => { let a = 7779; return () => { a = (a * 1664525 + 1013904223) >>> 0; return a / 4294967296; }; })();
  const cars = [], put = (x, z, ry, p) => { if (R() < p) cars.push([x + (R() - 0.5) * 0.2, z + (R() - 0.5) * 0.3, ry + (R() - 0.5) * 0.04, (R() * CAR_COLOURS.length) | 0]); else R(); };
  for (let i = 0; i < S.n; i++) put(S.x0 + (i + 0.5) * S.w, (S.z0 + S.z1) / 2 + 0.2, 0, 0.55);               // nose to the walk (north)
  for (let x = R2.x0 + 1.35; x < R2.x1; x += 2.7) { put(x, R2.z0 + 2.1, 0, 0.5); put(x, R2.z1 - 2.1, Math.PI, 0.5); }
  for (let z = R3.z0 + 1.35; z < R3.z1; z += 2.7) put((R3.x0 + R3.x1) / 2, z, Math.PI / 2, 0.5);
  for (const x of [-12, -27, -42, -57]) for (let z = -18.65; z < 70; z += 2.7) { put(x - 2.7, z, -Math.PI / 2, 0.42); put(x + 2.7, z, Math.PI / 2, 0.42); }
  const cm = new THREE.InstancedMesh(carGeo(true), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0.25 }), cars.length), d = new THREE.Object3D(), tint = new THREE.Color();
  cars.forEach(([x, z, ry, c], i) => { d.position.set(x, -0.13, z); d.rotation.set(0, ry, 0); d.updateMatrix(); cm.setMatrixAt(i, d.matrix); cm.setColorAt(i, tint.set(CAR_COLOURS[c])); });
  cm.castShadow = true; cm.receiveShadow = true; cm.name = 'cars in the lot'; scene.add(cm);
  const [ix0, iz0, ix1, iz1] = OUT.islands[0], [wx0, wx1, wz0, wz1] = OUT.west.island;
  const plants = [
    treeAt('round', { h: 6.8, r: 2.8, seed: 11, at: [(ix0 + ix1) / 2, 0.04, (iz0 + iz1) / 2] }),
    treeAt('round', { h: 7.2, r: 3.0, seed: 12, at: [(wx0 + wx1) / 2, 0.04, wz0 + 3] }),                          // [sv] the pale-trunked tree by the west walk
    ...[[-20, 12], [-35, 31], [-50, 12], [-20, 48], [27, 22], [18, 40], [-6, 62]].map(([x, z], i) => treeAt('round', { h: 6.5 + (i % 3) * 0.6, r: 2.6 + (i % 2) * 0.4, seed: 20 + i, at: [x, -0.13, z] })),
    hedgeBox({ x0: wx0 + 0.3, y0: 0.04, z0: wz0 + 0.5, x1: wx0 + 1.0, y1: 0.9, z1: wz1 - 0.5, seed: 31 }),
  ];
  b.box(red, wx0, -0.13, wz0, wx1, 0.02, wz1); b.box(mulch, wx0 + 0.15, 0.02, wz0 + 0.15, wx1 - 0.15, 0.04, wz1 - 0.15, { cast: false });
  b.box(M.plain('#3d6b4a', 0.6, 0.2), wx1 - 1.6, 0.04, wz1 - 2.2, wx1 - 0.4, 1.25, wz1 - 1.3);                // [sv] the green transformer box
  const pm = new THREE.Mesh(mergePlants(plants), plantMaterial()); pm.castShadow = true; pm.receiveShadow = false; pm.matrixAutoUpdate = false; pm.name = 'trees in the lot'; scene.add(pm);
  return { animate(dt, clock) { plantTime.value = clock; } };
}
