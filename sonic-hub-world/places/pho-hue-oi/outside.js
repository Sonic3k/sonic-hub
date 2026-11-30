/* What the glass shows: the walk under the arcade, its stone-faced pier, the two red umbrellas of the tables outside,
   the lot with cars standing nose-in, a few trees, the pet shop and the supermarket across the lot. Seen from inside
   only — nobody walks here; in the South Bay world the whole centre is a site of its own, built from the same
   pictures and the map, and a visitor who goes out by the door is there. */
import * as THREE from 'three';
import { M } from '../../engine/tex.js';
import { plantMaterial, treeAt, mergePlants, plantTime } from '../../engine/plants.js';
import { carGeo, CAR_COLOURS } from '../../engine/world/tiles.js';
import { X } from './mat.js';
import * as P from './plan.js';

const { ROOM, OUT, WORLD } = P, W = ROOM.w, D = ROOM.d;

export function buildOutside(b, scene, ctx) {
  const conc = M.concrete('#c4bfb4', 4, 0.5), asphalt = M.concrete('#4a4a49', 9, 0.35), stucco = M.concrete('#d7cbb5', 6, 0.35), white = M.plain('#e6e4dc', 0.85);
  const zw = D + 0.15, zl = D + OUT.walk, east = P.UNIT.x0 + 39.4 - WORLD.x;       // the walk begins at the wall's face; the lot at zl; the building's east end
  /* the ground: the walk level with the floor inside, the lot a kerb lower */
  b.box(conc, -6, -0.14, zw, east + 6, -0.005, zl, { uv: [2, 2], uvw: true });
  b.box(asphalt, -60, -0.3, zw - 40, 70, -0.13, D + 74, { uv: [3, 3], uvw: true });
  b.box(conc, -6, -0.14, zl, east + 6, -0.02, zl + 0.15, { uv: [2, 2], uvw: true });                          // the kerb
  /* the arcade: its soffit and fascia, the piers under its edge (ledge stone on a concrete foot, a cap) */
  b.box(stucco, -0.8, OUT.roof, zw, east + 0.6, OUT.roof + 0.3, zl + 0.25, { uv: [2, 2], uvw: true });
  b.box(stucco, -0.8, OUT.roof + 0.3, zl - 0.15, east + 0.6, OUT.roof + 1.5, zl + 0.25, { uv: [2, 2], uvw: true });
  b.box(stucco, -0.2, ROOM.h + 0.12, D, east, OUT.roof + 1.5, zw, { uv: [2, 2], uvw: true });                    // the wall over the storefronts
  const pw = OUT.pier / 2;
  for (const [x, z] of [...OUT.piers, ...[1, 2, 3].map(k => [OUT.piers[0][0] + k * 9.4, OUT.piers[0][1]])]) {
    b.box(X.ledge(), x - pw, 0.25, z - pw, x + pw, OUT.roof - 0.12, z + pw, { uv: [1.7, 1.7], uvw: true });
    b.box(conc, x - pw - 0.04, -0.01, z - pw - 0.04, x + pw + 0.04, 0.25, z + pw + 0.04, { uv: [2, 2] }); b.box(conc, x - pw - 0.05, OUT.roof - 0.12, z - pw - 0.05, x + pw + 0.05, OUT.roof, z + pw + 0.05, { uv: [2, 2] });
  }
  /* the neighbours' fronts, east along the walk: dark glass in bronze frames under the same bulkhead */
  b.box(M.plain('#20262a', 0.15), W + 0.3, 0.12, D + 0.05, east - 0.3, P.FRONT.head, D + 0.1, { cast: false });
  for (let x = W + 0.2; x < east; x += 1.88) b.box(X.bronze(), x, 0, D + 0.02, x + 0.07, P.FRONT.head, zw);
  b.box(X.bronze(), W + 0.2, P.FRONT.head, D + 0.02, east, P.FRONT.head + 0.08, zw); b.box(stucco, W + 0.1, P.FRONT.head + 0.08, D + 0.02, east, ROOM.h + 0.12, zw, { uv: [2, 2], uvw: true });

  /* the tables outside, before the unit next door: round black tables, chairs, the red umbrellas shut (7779, 7780) */
  const iron = M.plain('#1d1d1f', 0.5, 0.5), red = M.plain('#b3202a', 0.7);
  for (const [x, z] of OUT.umbrellas) {
    b.cyl(iron, x, 0, z, 0.2, 0.03, { seg: 12 }); b.cyl(iron, x, 0.03, z, 0.025, 0.7, { seg: 8 }); b.cyl(iron, x, 0.71, z, 0.42, 0.025, { seg: 18 });
    b.cyl(M.plain('#8a8d8e', 0.4, 0.6), x, 0.73, z, 0.02, 1.75, { seg: 8 });                                   // the pole
    b.cyl(red, x, 1.1, z, 0.1, 0.5, { r2: 0.145, seg: 10 }); b.cyl(red, x, 1.6, z, 0.145, 0.84, { r2: 0.035, seg: 10 }); b.cyl(red, x, 2.44, z, 0.035, 0.1, { r2: 0.012, seg: 8 });   // the canopy, shut and hanging loose in folds
    for (const a of [0.6, 2.7, 4.4]) { const cx = x + Math.cos(a) * 0.62, cz = z + Math.sin(a) * 0.62; b.cyl(iron, cx, 0.43, cz, 0.19, 0.02, { seg: 12 }); for (const d of [0, 1.57, 3.14, 4.71]) b.bar(iron, cx + Math.cos(d) * 0.15, 0, cz + Math.sin(d) * 0.15, cx + Math.cos(d) * 0.13, 0.43, cz + Math.sin(d) * 0.13, 0.018); b.box(iron, cx - 0.17, 0.45, cz - 0.012 + Math.sin(a) * 0.18, cx + 0.17, 0.82, cz + 0.012 + Math.sin(a) * 0.18); }
  }

  /* the lot: stalls nose-in to the walk, a cross aisle, a second row beyond it; lines; a few lamps */
  const stall = 2.7, depth = 5.4, rows = [[zl + 0.15, 1], [zl + 0.15 + depth + 7.6, -1], [zl + 0.15 + 2 * depth + 7.6, 1]];
  for (const [z0, dir] of rows) for (let x = -24; x <= 52; x += stall) b.box(white, x - 0.05, -0.128, dir > 0 ? z0 : z0 - 0, x + 0.05, -0.126, z0 + depth, { cast: false });
  b.box(white, -24, -0.128, rows[1][0] + depth - 0.05, 52, -0.126, rows[1][0] + depth + 0.05, { cast: false });
  for (const [x, z] of [[-9.5, zl + 9.2], [16.5, zl + 9.2], [42, zl + 9.2]]) { b.cyl(conc, x, -0.13, z, 0.3, 0.75, { seg: 10 }); b.cyl(M.plain('#55585a', 0.5, 0.6), x, 0.6, z, 0.07, 7.2, { seg: 8 }); b.box(M.plain('#55585a', 0.5, 0.6), x - 0.55, 7.7, z - 0.16, x + 0.55, 7.84, z + 0.16); b.box(ctx.lampMat('#ffe2b0', 2.4, 0.9, 0), x - 0.5, 7.685, z - 0.13, x + 0.5, 7.7, z + 0.13, { cast: false }); }

  /* the shops across the lot: the pet shop (its name in plain letters, read in 7779) and the supermarket west of it */
  const S = OUT.shop;
  b.box(stucco, S.x0, -0.13, S.z, S.x1, S.h, S.z + 30, { uv: [3, 3], uvw: true }); b.box(M.plain('#a9967d', 0.9), S.x0 - 0.3, S.h - 1.1, S.z - 0.5, S.x1 + 0.3, S.h + 0.5, S.z, { cast: false });
  b.box(M.plain('#1f2529', 0.2), S.x0 + 2, 0, S.z - 0.06, S.x1 - 2, 3.0, S.z, { cast: false });
  b.quad(X.word(S.word, '#f3f1ea', '#22507f', 512, 128, 92), '-z', (S.x0 + S.x1) / 2, S.h - 0.3, S.z - 0.52, 7.2, 1.8, { cast: false });
  b.box(stucco, -99, -0.13, S.z + 1.2, S.x0 - 0.4, 8.6, S.z + 60, { uv: [3, 3], uvw: true }); b.box(M.plain('#b2a48c', 0.9), -80, 6.4, S.z + 0.6, -30, 11.2, S.z + 1.2, { cast: false });

  /* ── cars and trees: the engine's own (one shape of parked car for every place; leaves on cards) ── */
  const R = (() => { let a = 7779; return () => { a = (a * 1664525 + 1013904223) >>> 0; return a / 4294967296; }; })();
  const cars = [];
  for (const [z0, dir] of rows) for (let x = -24 + stall / 2; x < 52; x += stall) { if (R() < 0.46) cars.push([x + (R() - 0.5) * 0.2, z0 + depth / 2 + (R() - 0.5) * 0.3, dir, (R() * CAR_COLOURS.length) | 0]); else R(); }
  const cm = new THREE.InstancedMesh(carGeo(true), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0.25 }), cars.length), d = new THREE.Object3D(), tint = new THREE.Color();
  cars.forEach(([x, z, dir, c], i) => { d.position.set(x, -0.13, z); d.rotation.set(0, dir > 0 ? 0 : Math.PI, 0); d.updateMatrix(); cm.setMatrixAt(i, d.matrix); cm.setColorAt(i, tint.set(CAR_COLOURS[c])); });
  cm.castShadow = true; cm.receiveShadow = true; cm.name = 'cars in the lot'; scene.add(cm);
  const trees = [[-6.5, zl + 8.4, 6.5, 2.6], [8.2, zl + 8.6, 7.2, 3.0], [27, zl + 8.3, 6.8, 2.8], [-18, zl + 21.6, 7.5, 3.1], [14, zl + 21.8, 7, 2.9], [36, zl + 21.5, 7.4, 3.0], [-30, zl + 8.5, 6.6, 2.7]]
    .map(([x, z, h, r], i) => treeAt('round', { h, r, seed: 11 + i, at: [x, -0.13, z] }));
  const pm = new THREE.Mesh(mergePlants(trees), plantMaterial()); pm.castShadow = true; pm.receiveShadow = false; pm.matrixAutoUpdate = false; pm.name = 'trees in the lot'; scene.add(pm);
  return { animate(dt, clock) { plantTime.value = clock; } };
}
