/* The two streets by his home in Gardena whose jacarandas he photographed in full flower, on 29/4, 2/5 and 3/5/2022 — W 157th St before
   his own door and S Cimarron Ave from W 154th St up — as a site of the South Bay world: the trees one by one, and the fallen flowers on
   the road, the walks and the grass. What stands round them (houses, lawns, cars) is the tiles'. Where each tree stands, how high and how
   wide it is, what was seen and what is a guess: gardena-streets.json. The trees stand there on every date; the flowers in their weeks
   (json `flower`), green leaves the rest of the year. The tiles stand no street tree of their own there (data/frontage_seen.json,
   `street_trees` of S Cimarron Ave). */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { jacarandaAt, plantMaterial, bellMaterial, mergePlants } from '../../engine/plants.js';
import D from './gardena-streets.json';

const NEAR = 190;                                                                 // m from a street's line: beyond it its trees are few big heads on bare limbs
/** fallen flowers, 2.4 m of ground each way: bells one by one, lilac, some faded, on nothing */
const fallenTex = () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(41); g.clearRect(0, 0, w, h);
  for (let i = 0; i < 520; i++) {
    const x = R() * w, y = R() * h, s = 3.2 + R() * 4.2, a = R() * 6.2832, old = R() < 0.22, c = old ? [178, 160, 168] : [118 + R() * 44, 96 + R() * 40, 178 + R() * 44];
    for (const [ox, oy] of [[0, 0], [w, 0], [-w, 0], [0, h], [0, -h]]) {
      g.save(); g.translate(x + ox, y + oy); g.rotate(a); g.fillStyle = `rgb(${c.map(v => v | 0)})`; g.beginPath(); g.ellipse(0, 0, s, s * 0.42, 0, 0, 7); g.fill();
      g.fillStyle = `rgb(${c.map(v => Math.min(255, v * 1.22) | 0)})`; g.beginPath(); g.ellipse(s * 0.6, 0, s * 0.42, s * 0.5, 0, 0, 7); g.fill(); g.restore();
    }
  }
}, { aniso: 8 });

export function buildGardenaStreets({ scene }) {
  const root = new THREE.Group(); root.name = 'jacarandas'; scene.add(root); const own = [], sets = []; let ground = null, inFlower = null;
  const put = (geo, mat, name, cast, at) => { const m = new THREE.Mesh(geo, mat); m.name = name; m.castShadow = cast; m.receiveShadow = true; m.matrixAutoUpdate = false; if (cast) { m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: mat.map, alphaTest: 0.5 }); own.push(m.customDepthMaterial); } own.push(geo); at.add(m); return m; };
  const groundM = () => ground || (ground = new THREE.MeshStandardMaterial({ map: fallenTex(), vertexColors: true, transparent: true, depthWrite: false, roughness: 0.9, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }));
  /** a street's trees: near (every twig) or far, in flower or in leaf */
  const grow = (S, far, flower) => { const W = [], B = []; for (const t of S.trees) { const q = jacarandaAt({ ...t, at: [t.at[0], 0.1, t.at[1]], far, leaf: !flower }); W.push(q.wood); B.push(q.bloom); } const w = mergePlants(W), b = mergePlants(B); for (const g of [...W, ...B]) g.dispose(); return [w, b]; };
  /** the fallen flowers: a sheet over the street, thinning out from each trunk to a little past the crown's edge, at the level of what it lies on */
  const fallen = S => {
    const pos = [], uv = [], col = [], idx = [], z = S.axis === 'z', [r0, r1] = S.road, back = S.strip + S.walk, U = (S.side === 'n' ? [[r0 - 9.5, r0 - 0.02, 0.135], [r0, r1, -0.006]] : [[r0 - 8, r0 - 0.02, 0.135], [r0, r1, -0.006], [r1 + 0.02, r1 + 8, 0.135]]), step = 1.2;
    const thick = (x, zz) => { let k = 0; for (const t of S.trees) { const d = Math.hypot(x - t.at[0] - t.lean[0], zz - t.at[1] - t.lean[1]) / t.r; k = Math.max(k, Math.min(1, (1.55 - d) / 0.75) * (t.full ?? 1)); } return Math.max(0, k); };
    for (const [a, b, y] of U) {
      const nu = Math.max(1, Math.round((b - a) / step)), nv = Math.round((S.to - S.from) / step), base = pos.length / 3;
      for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const u = a + (b - a) * i / nu, v = S.from + (S.to - S.from) * j / nv, x = z ? u : v, w = z ? v : u; pos.push(x, y, w); uv.push(x / 2.4, w / 2.4); col.push(1, 1, 1, thick(x, w)); }
      for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const p = base + j * (nu + 1) + i, q = p + nu + 1; if (col[4 * p + 3] + col[4 * p + 7] + col[4 * q + 3] + col[4 * q + 7] <= 0) continue; if (z) idx.push(p, q, p + 1, p + 1, q, q + 1); else idx.push(p, p + 1, q, p + 1, q + 1, q); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 4)); g.setIndex(idx); g.computeVertexNormals(); return g;
  };
  /** what a street needs for how it is seen now, grown when it is first asked for */
  const want = (s, far) => { const k = (far ? 'far' : 'near') + (inFlower ? ' flower' : ' leaf'); if (s.on === k) return; if (s.on) s.has[s.on].visible = false; s.on = k;
    if (!s.has[k]) { const g = s.has[k] = new THREE.Group(); g.name = `jacarandas ${s.S.id} ${k}`; root.add(g); const [w, b] = grow(s.S, far, inFlower); put(w, plantMaterial(), 'limbs', !far, g); put(b, inFlower ? bellMaterial() : plantMaterial(), inFlower ? 'flowers' : 'leaves', !far, g); if (inFlower && !far) { const f = put(fallen(s.S), groundM(), 'fallen flowers', false, g); f.renderOrder = 1; } }
    s.has[k].visible = true; };
  for (const S of D.streets) sets.push({ S, has: {}, on: '' });
  const away = (S, x, z) => { const [a, b] = S.axis === 'z' ? [z, x] : [x, z], m = (S.road[0] + S.road[1]) / 2; return Math.hypot(Math.max(0, S.from - a, a - S.to), b - m); };
  let eye = null; const look = (x, z) => { eye = [x, z]; for (const s of sets) { const d = away(s.S, x, z); want(s, d > (s.on.startsWith('near') ? NEAR + 25 : NEAR)); } };
  return {
    setWhen(d) { const f = d >= D.flower.from && d <= D.flower.to; if (f === inFlower) return; inFlower = f; if (eye) { for (const s of sets) if (s.on) { s.has[s.on].visible = false; s.on = ''; } look(...eye); } },
    animate(dt, t, camera) { if (camera && camera.position) look(camera.position.x, camera.position.z); },
    shown: () => sets.map(s => `${s.S.id} ${s.on}`).join(' · '),
    dispose() { for (const o of own) o.dispose(); if (ground) { ground.map.dispose(); ground.dispose(); } root.removeFromParent(); },
  };
}
