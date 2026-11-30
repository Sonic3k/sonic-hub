/* What the two schools add to the squares, which already draw their buildings (one builder for every house) and keep
   made-up houses out of their grounds (data/city.py, SITES): the gate with its board, the wall round the grounds, the
   flag pole. The yards' trees come with the squares (from the aerial picture of 13/6/2013). World frame (x east, z south,
   y up), metres.

   Nguyễn Bá Ngọc (tiểu học): the gate is the one in his photographs of 2014 (IMG_4963–4970): two yellow posts under a
   green board, at the end of the lane from Đội Cấn; the lane's mouth on Đội Cấn has two white posts (IMG_4959–4960).
   Thống Nhất (THCS): no photograph; the gate's place on the lane, its colours, are GUESSES (sites.json says so). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { M, canvasTex } from '../../engine/tex.js';

const boardTex = (words, bg) => canvasTex(512, 128, (g, w, h) => {
  g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,0.7)'; g.lineWidth = 4; g.strokeRect(8, 8, w - 16, h - 16);
  g.fillStyle = '#f2d23a'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = 'bold 30px sans-serif'; g.fillText(words[0], w / 2, 40, w - 40);
  g.font = 'bold 44px sans-serif'; g.fillText(words[1], w / 2, 88, w - 40);
}, { repeat: false });

/** the gates, walls, yards, flags and trees of both schools; returns { group, floor(x, z) → 99 | null, gates } */
export function buildSchools(sites) {
  const group = new THREE.Group(); group.name = 'schools';
  const b = new Builder(null), walls = [];
  const wallMat = M.concrete('#e7dcb6', 31, 0.9), cap = M.concrete('#d6ccb0', 32, 0.8);
  for (const key of ['nbn', 'tn']) {
    const s = sites[key]; if (!s || !s.gate) continue;
    const G = s.gate, box = s.boxes[0], [gx, gz] = G.at, [fx, fz] = G.face, half = G.width / 2;
    // the wall round the grounds, broken for the gate
    for (let i = 0; i < box.length; i++) {
      const a = box[i], c = box[(i + 1) % box.length], L = Math.hypot(c[0] - a[0], c[1] - a[1]), ux = (c[0] - a[0]) / L, uz = (c[1] - a[1]) / L;
      // where along this side the gate is (if it is on it)
      const t = (gx - a[0]) * ux + (gz - a[1]) * uz, off = Math.abs(-(gx - a[0]) * uz + (gz - a[1]) * ux);
      const cuts = off < 1.5 && t > 0 && t < L ? [[t - half - 0.3, t + half + 0.3]] : [];
      let s0 = 0; const runs = []; for (const [p, q] of cuts) { if (p > s0) runs.push([s0, p]); s0 = q; } if (s0 < L) runs.push([s0, L]);
      for (const [p, q] of runs) {
        const len = q - p; if (len < 0.2) continue;
        const cx = a[0] + ux * (p + q) / 2, cz = a[1] + uz * (p + q) / 2, ry = -Math.atan2(uz, ux) * 180 / Math.PI;
        b.rbox(wallMat, cx, 1.1, cz, len, 2.2, 0.2, ry, { uv: [2, 2] }); b.rbox(cap, cx, 2.25, cz, len, 0.1, 0.3, ry, {});
        walls.push([a[0] + ux * p, a[1] + uz * p, a[0] + ux * q, a[1] + uz * q]);
      }
    }
    // the gate: two posts, the board on top facing the lane
    const ax = -fz, az = fx, ry = -Math.atan2(az, ax) * 180 / Math.PI;      // along the gate
    const posts = M.concrete(G.posts, 33, 0.6);
    for (const sgn of [-1, 1]) b.rbox(posts, gx + ax * sgn * (half + 0.25), 1.55, gz + az * sgn * (half + 0.25), 0.5, 3.1, 0.5, ry, { uv: [1, 1] });
    b.rbox(M.plain(G.board, 0.7), gx, 3.55, gz, G.width + 1.1, 0.9, 0.12, ry, {});
    const face = new THREE.Mesh(new THREE.PlaneGeometry(G.width + 1.0, 0.8), new THREE.MeshStandardMaterial({ map: boardTex(G.words, G.board), roughness: 0.7 }));
    face.position.set(gx + fx * 0.07, 3.55, gz + fz * 0.07); face.rotation.y = Math.atan2(fx, fz); face.name = 'board ' + key; group.add(face);
    // the flag pole inside the gate
    const px = gx - fx * 8, pz = gz - fz * 8;
    b.cyl(M.plain('#d8dadc', 0.3, 0.8), px, 0, pz, 0.05, 9, { seg: 8 });
    const flag = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.0), new THREE.MeshStandardMaterial({ map: canvasTex(96, 64, (g, w, h) => { g.fillStyle = '#da251d'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffde00'; g.beginPath(); for (let k = 0; k < 10; k++) { const r = k % 2 ? 9 : 22, a = -Math.PI / 2 + k * Math.PI / 5; g.lineTo(w / 2 + Math.cos(a) * r, h / 2 + Math.sin(a) * r); } g.fill(); }, { repeat: false }), side: THREE.DoubleSide, roughness: 0.9 }));
    flag.position.set(px + ax * 0.8, 8.3, pz + az * 0.8); flag.rotation.y = Math.atan2(ax, az) + Math.PI / 2; flag.name = 'flag ' + key; group.add(flag);
    // the yards' trees are the squares' (data/city.py: each crown where the picture of 13/6/2013 has it), not made up here
  }
  // the white posts at the mouth of ngõ 294 on Đội Cấn
  const m = sites.nbn && sites.nbn.mouth;
  if (m) { const l = Math.hypot(m.along[0], m.along[1]), ux = m.along[0] / l, uz = m.along[1] / l, ax = -uz, az = ux; for (const sgn of [-1, 1]) b.box(M.concrete('#eeeae0', 34, 0.7), m.at[0] + ax * sgn * (m.width / 2 + 0.2) - 0.25, 0, m.at[1] + az * sgn * (m.width / 2 + 0.2) - 0.25, m.at[0] + ax * sgn * (m.width / 2 + 0.2) + 0.25, 3.2, m.at[1] + az * sgn * (m.width / 2 + 0.2) + 0.25, { uv: [1, 1] }); }
  b.build(group);
  group.traverse(o => { if (o.isMesh) o.updateMatrix(); });
  const segDist = (x, z, [ax, az, bx, bz]) => { const dx = bx - ax, dz = bz - az, L = dx * dx + dz * dz; let t = L ? ((x - ax) * dx + (z - az) * dz) / L : 0; t = Math.max(0, Math.min(1, t)); return Math.hypot(x - ax - dx * t, z - az - dz * t); };
  return { group, floor: (x, z) => { for (const w of walls) if (segDist(x, z, w) < 0.32) return 99; return null; } };
}
