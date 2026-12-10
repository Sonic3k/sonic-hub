/* What his window looks out on, 67 m over IT Park's ground: the city to the north-north-east as it stood in 2021, in
   the room's own frame (view.json, written by places/cebu/data/site.py from OpenStreetMap and the Terrarium heights):
     · the ground on a grid of heights 4.8 × 3.6 km, painted on a canvas when the room is built — the streets, the
       greens, the lots, IT Park's paving, the trees of the map and as many more over the yards (his pictures show
       Lahug and Apas under trees); at night its street lights and windows as points of light;
     · every building in front of the window as a prism: its walls the map's colour over a face of windows (lit at
       night), its roof flat — the low houses' tin in the colours his pictures show;
     · the tower cranes on Avida Riala, with their red lamps;
     · the hills of Cebu beyond (hills.json), drawn far off as the world draws them: scaled about the eye, before
       everything else, in the haze of the hour.
   Nothing is made when this file is read. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import V from './view.json';
import HILLS from '../cebu/hills.json';

export const FRAME = V.frame;
const G = V.ground;
/** a point of the world (x east, z south of IT Park's middle) in the room's frame */
export function toRoom(x, z) { const F = V.frame, dx = x - F.p0[0], dz = z - F.p0[1]; return [F.wx + dx * F.r[0] + dz * F.r[1], -(dx * F.n[0] + dz * F.n[1])]; }
/** the ground's height (from his floor) under a point of the room's frame */
export function groundAt(x, z) {
  const fi = Math.max(0, Math.min(G.n - 1e-6, (x - G.x0) / (G.x1 - G.x0) * G.n)), fj = Math.max(0, Math.min(G.n - 1e-6, (z - G.z0) / (G.z1 - G.z0) * G.n));
  const i = Math.floor(fi), j = Math.floor(fj), a = fi - i, b = fj - j, h = G.h;
  return h[j][i] * (1 - a) * (1 - b) + h[j][i + 1] * a * (1 - b) + h[j + 1][i] * (1 - a) * b + h[j + 1][i + 1] * a * b;
}
const HAZE = { sang: ['#cdd8df', '#5d7b4f', '#7f97a6'], chieu: ['#e2cbb4', '#6b6f47', '#a08e86'], toi: ['#1e2232', '#131818', '#1a1f2e'] };   // the air's colour, the land's, the sea's
const TINT = { sang: [1.3, 1.32, 1.33], chieu: [1.3, 1.1, 0.9], toi: [1, 1, 1] };   // the light of the hour on the city (unlit materials; past 1: a bright day through glass)
export const FOG = { sang: ['#cdd8df', 0, 9500], chieu: ['#e2cbb4', 0, 9500], toi: ['#1e2232', 0, 8000] };

/* ── the ground's pictures ──────────────────────────────────────────────────────────────────────────────────────── */
const AREA = ['#6d6c68', '#4f6b3c', '#b4b1a7', '#9a8566', '#5a7380'];         // lots · greens · paving · bare · water
const TIN = ['#9b4a36', '#4f6f93', '#8b8f8c', '#7a5a43', '#a7643f', '#5f7d6a', '#b8b5ad', '#a33f33', '#c9c6bd', '#6b7f95'];
const ring = (g, a, X, Z) => { g.beginPath(); for (let i = 1; i + 1 < a.length; i += 2) (i === 1 ? g.moveTo : g.lineTo).call(g, X(a[i]), Z(a[i + 1])); g.closePath(); };
function paint(rect, w, h, night, seed) {
  return canvasTex(w, h, (g) => {
    const R = rng(seed), sx = w / (rect.x1 - rect.x0), sz = h / (rect.z1 - rect.z0), X = x => (x - rect.x0) * sx, Z = z => (z - rect.z0) * sz, m = (sx + sz) / 2;
    g.fillStyle = night ? '#000' : '#7f8566'; g.fillRect(0, 0, w, h);
    if (!night) {
      for (let k = 0; k < 2600; k++) { const x = R() * w, y = R() * h, r = (3 + R() * 14) * m * 2.2; g.fillStyle = R() < 0.5 ? 'rgba(150,126,104,0.22)' : 'rgba(80,104,70,0.25)'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
      for (const a of V.areas) {
        if (a[0] === 5) {   // residential land: its houses, roof by roof in rows along a grid, an alley between the rows (GUESSED, every one: the map draws few of them)
          ring(g, a, X, Z); g.save(); g.clip(); g.fillStyle = '#8a8270'; g.fill();
          let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity; for (let i = 1; i + 1 < a.length; i += 2) { x0 = Math.min(x0, a[i]); x1 = Math.max(x1, a[i]); z0 = Math.min(z0, a[i + 1]); z1 = Math.max(z1, a[i + 1]); }
          for (let z = z0; z < z1; z += 9 + R() * 3) for (let x = x0; x < x1; x += 7 + R() * 4) {
            if (R() < 0.12) continue; const rw = (5 + R() * 3.5) * sx, rh = (6 + R() * 3) * sz, px = X(x), py = Z(z);
            g.fillStyle = 'rgba(30,28,24,0.45)'; g.fillRect(px + 0.9 * m, py + 0.9 * m, rw, rh);                // its shadow, to the north-east
            g.fillStyle = TIN[Math.floor(R() * TIN.length)]; g.fillRect(px, py, rw, rh);
            if (R() < 0.3) { g.fillStyle = 'rgba(0,0,0,0.13)'; g.fillRect(px, py + rh / 2, rw, rh / 2); }        // the far slope of a gabled roof
          }
          g.restore(); continue;
        }
        ring(g, a, X, Z); g.fillStyle = AREA[a[0]] || AREA[0]; g.fill();
        if (a[0] === 1) { g.save(); g.clip(); let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity; for (let i = 1; i + 1 < a.length; i += 2) { x0 = Math.min(x0, a[i]); x1 = Math.max(x1, a[i]); z0 = Math.min(z0, a[i + 1]); z1 = Math.max(z1, a[i + 1]); }
          for (let n = Math.min(4000, (x1 - x0) * (z1 - z0) / 30); n > 0; n--) { const x = x0 + R() * (x1 - x0), z = z0 + R() * (z1 - z0); g.fillStyle = R() < 0.5 ? '#3c5a30' : '#486a39'; g.beginPath(); g.arc(X(x), Z(z), (2.4 + R() * 3) * m, 0, 7); g.fill(); }
          g.restore(); }   // the greens are woods and gardens in his pictures: their trees, crown by crown (GUESSED where)
      }
      for (let k = 0; k < 7000; k++) { const x = R() * w, y = R() * h, r = (2.2 + R() * 3.2) * m; g.fillStyle = R() < 0.5 ? '#46663a' : '#3d5a34'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }        // trees over the yards and the roofs (GUESSED where)
    }
    g.lineCap = 'round'; g.lineJoin = 'round';
    for (const r of V.roads) {
      const wd = r[0] / 10; g.beginPath(); for (let i = 1; i + 1 < r.length; i += 2) (i === 1 ? g.moveTo : g.lineTo).call(g, X(r[i]), Z(r[i + 1]));
      if (!night) { g.strokeStyle = '#a9a59b'; g.lineWidth = Math.max(1, (wd + 3) * m); g.stroke(); g.strokeStyle = '#56575a'; g.lineWidth = Math.max(1, wd * m); g.stroke(); continue; }
      // street lights every 30 m or so along the bigger roads, warm
      let s = R() * 30; for (let i = 3; i + 1 < r.length; i += 2) { const ax = r[i - 2], az = r[i - 1], bx = r[i], bz = r[i + 1], L = Math.hypot(bx - ax, bz - az); while (s < L) { if (wd >= 6) { const f = s / L, x = X(ax + (bx - ax) * f), y = Z(az + (bz - az) * f); g.fillStyle = '#ffb35a'; g.beginPath(); g.arc(x, y, Math.max(1.2, 1.6 * m), 0, 7); g.fill(); } s += 30; } s -= L; }
    }
    if (!night) for (const t of V.trees) { g.fillStyle = (t[0] + t[1]) & 1 ? '#3f5f35' : '#4a6a3c'; g.beginPath(); g.arc(X(t[0]), Z(t[1]), Math.max(1, t[2] / 10 * 0.55 * m), 0, 7); g.fill(); }
    if (night) for (let k = 0; k < 5200; k++) { g.fillStyle = R() < 0.75 ? 'rgba(255,196,120,0.9)' : 'rgba(225,235,255,0.85)'; g.fillRect(R() * w, R() * h, Math.max(1, m * 1.2), Math.max(1, m * 1.2)); }   // the windows of the houses too small for the map
  });
}
function gridMesh(rect, n, lift, mat, name) {
  const pos = [], uv = [], idx = [];
  for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) {
    const x = rect.x0 + (rect.x1 - rect.x0) * i / n, z = rect.z0 + (rect.z1 - rect.z0) * j / n;
    pos.push(x, groundAt(x, z) + lift, z); uv.push(i / n, 1 - j / n);
  }
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + 1, c = a + n + 1, d = c + 1; idx.push(a, c, b, b, c, d); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
  const m = new THREE.Mesh(g, mat); m.name = name; m.matrixAutoUpdate = false; m.receiveShadow = false; m.castShadow = false; return m;
}

/* ── the buildings ──────────────────────────────────────────────────────────────────────────────────────────────── */
const ROOF_TIN = ['#9b4a36', '#4f6f93', '#8b8f8c', '#7a5a43', '#a7643f', '#5f7d6a', '#b8b5ad', '#a33f33'];
function faceTex(lit) {
  return canvasTex(128, 128, (g, w, h) => {
    const R = rng(lit ? 21 : 20); g.fillStyle = lit ? '#000' : '#ffffff'; g.fillRect(0, 0, w, h);
    for (let s = 0; s < 2; s++) for (const cx of [0.27, 0.73]) {
      const x = cx * w - w * 0.11, y = s * h / 2 + h / 2 * 0.24, ww = w * 0.22, hh = h / 2 * 0.46;
      if (lit) { if (R() < 0.42) { g.fillStyle = R() < 0.7 ? '#ffd49a' : '#e6eeff'; g.fillRect(x + 2, y + 2, ww - 4, hh - 4); } continue; }
      g.fillStyle = '#56636b'; g.fillRect(x, y, ww, hh); g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(0, s * h / 2 + h / 2 - 3, w, 3);
    }
  });
}
function buildingsMesh(mats) {
  const P = [], N = [], U = [], C = [], rP = [], rN = [], rC = [], col = new THREE.Color(), rc = new THREE.Color();
  V.buildings.forEach((b, k) => {
    const y0 = b[0] / 10, ht = b[1] / 10, y1 = y0 + ht, pts = []; for (let i = 4; i + 1 < b.length; i += 2) pts.push([b[i] / 10, b[i + 1] / 10]);
    if (pts.length < 3) return;
    col.set(b[2]).convertSRGBToLinear(); rc.set(ht < 9.5 ? ROOF_TIN[(k * 7 + pts.length) % ROOF_TIN.length] : '#a8a6a0').convertSRGBToLinear();
    let s = 0; const yb = y0 - 3;                                                    // (its walls go down into the ground: the grid is coarser than a slope)
    for (let i = 0; i < pts.length; i++) {
      const a = pts[i], c = pts[(i + 1) % pts.length], L = Math.hypot(c[0] - a[0], c[1] - a[1]); if (L < 0.05) continue;
      const nx = (c[1] - a[1]) / L, nz = -(c[0] - a[0]) / L, u0 = s / 6, u1 = (s + L) / 6, v0 = (yb - y0) / 5.8, v1 = ht / 5.8;
      for (const [x, y, z, u, v] of [[c[0], yb, c[1], u1, v0], [a[0], yb, a[1], u0, v0], [a[0], y1, a[1], u0, v1], [c[0], yb, c[1], u1, v0], [a[0], y1, a[1], u0, v1], [c[0], y1, c[1], u1, v1]]) { P.push(x, y, z); N.push(nx, 0, nz); U.push(u, v); C.push(col.r, col.g, col.b); }
      s += L;
    }
    const idx = THREE.ShapeUtils.triangulateShape(pts.map(p => new THREE.Vector2(p[0], p[1])), []);
    for (const [a, c, d] of idx) {
      const cr = (pts[c][0] - pts[a][0]) * (pts[d][1] - pts[a][1]) - (pts[c][1] - pts[a][1]) * (pts[d][0] - pts[a][0]);
      for (const q of cr < 0 ? [a, c, d] : [a, d, c]) { rP.push(pts[q][0], y1, pts[q][1]); rN.push(0, 1, 0); rC.push(rc.r, rc.g, rc.b); }
    }
  });
  const mk = (p, n, c, u, mat, name) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); if (u) g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.computeBoundingSphere(); const m = new THREE.Mesh(g, mat); m.name = name; m.matrixAutoUpdate = false; return m; };
  const walls = mk(P, N, C, U, mats.walls, 'view buildings walls'), roofs = mk(rP, rN, rC, null, mats.roofs, 'view buildings roofs');
  walls.userData.base = Float32Array.from(C); roofs.userData.base = Float32Array.from(rC);
  return [walls, roofs];
}

/* ── the hills ──────────────────────────────────────────────────────────────────────────────────────────────────── */
const HILL_FROM = 1100, SCALE = 0.05;
function hillsMesh() {
  const R = HILLS.radii, Hh = HILLS.h, nA = 360 / HILLS.step, rings = R.map((r, k) => k).filter(k => R[k] >= HILL_FROM), y0 = V.frame.y0;
  const pos = [], far = [], sea = [];
  for (const k of rings) for (let a = 0; a < nA; a++) {
    const t = a * HILLS.step * Math.PI / 180, r = R[k], h = Hh[k][a], [x, z] = toRoom(r * Math.sin(t), -r * Math.cos(t));
    pos.push(x, Math.max(h, -HILLS.ground) - y0 - 2, z); far.push(Math.hypot(x, z)); sea.push(h <= -HILLS.ground + 1 ? 1 : 0);
  }
  const idx = [];
  for (let i = 0; i + 1 < rings.length; i++) for (let a = 0; a < nA; a++) { const p = i * nA + a, q = i * nA + (a + 1) % nA, r_ = (i + 1) * nA + a, s = (i + 1) * nA + (a + 1) % nA; idx.push(p, q, r_, q, s, r_); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(pos.length), 3));
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, fog: false, depthWrite: false, depthTest: false }));
  m.name = 'view hills'; m.renderOrder = -9; m.frustumCulled = false; m.matrixAutoUpdate = false;
  const nor = g.attributes.normal, tmp = new THREE.Color();
  m.userData.paint = (hour, sun) => {
    const [air, land, water] = HAZE[hour] || HAZE.sang, A = new THREE.Color(air), L = new THREE.Color(land), Wt = new THREE.Color(water), c = g.attributes.color;
    for (let i = 0; i < far.length; i++) {
      const lit = 0.72 + 0.4 * Math.max(0, -(nor.getX(i) * sun[0] + nor.getY(i) * sun[1] + nor.getZ(i) * sun[2]));
      tmp.copy(sea[i] ? Wt : L).multiplyScalar(sea[i] ? 1 : lit).lerp(A, Math.min(0.9, 1 - Math.exp(-far[i] / 8500))); c.setXYZ(i, tmp.r, tmp.g, tmp.b);
    }
    c.needsUpdate = true;
  };
  return m;
}

/** builds what the window looks out on into `scene`; lamp(c, k, base, day) makes a shade that glows at night.
    Returns { setHour(id, sun), animate(cam), dispose() } */
export function buildView(scene, lamp) {
  const group = new THREE.Group(); group.name = 'view'; scene.add(group);
  const nearR = { x0: -520, x1: 520, z0: -1000, z1: 40 }, farR = { x0: G.x0, x1: G.x1, z0: G.z0, z1: G.z1 };
  const tex = [paint(farR, 1536, 1152, false, 3), paint(farR, 768, 576, true, 4), paint(nearR, 1024, 1024, false, 5), paint(nearR, 512, 512, true, 6), faceTex(false), faceTex(true)];
  /* unlit: what lights the room (its ambient, its lamp) is not what lights the city; each hour tints them, shades the
     walls by the sun and, at night, puts on the pictures of the lights */
  const mats = {
    far: new THREE.MeshBasicMaterial({ map: tex[0] }),
    near: new THREE.MeshBasicMaterial({ map: tex[2], polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }),
    walls: new THREE.MeshBasicMaterial({ vertexColors: true, map: tex[4] }),
    roofs: new THREE.MeshBasicMaterial({ vertexColors: true }),
    crane: new THREE.MeshBasicMaterial({ color: '#e9e6dc' }),
  };
  group.add(gridMesh(farR, G.n, 0, mats.far, 'view ground far'), gridMesh(nearR, 26, 0.6, mats.near, 'view ground near'));
  const [bWalls, bRoofs] = buildingsMesh(mats); group.add(bWalls, bRoofs);
  /* the cranes: a mast from the ground, the jib and its counter-jib, the counterweight, a red lamp on the tip and the top */
  const box = new THREE.BoxGeometry(1, 1, 1), parts = [], reds = [];
  for (const [x, z, top, hd] of V.cranes) {
    const base = groundAt(x, z), a = hd * Math.PI / 180, ux = Math.sin(a), uz = -Math.cos(a), put = (cx, cy, cz, sx, sy, sz, ry = 0) => { const g = box.clone(); g.scale(sx, sy, sz); g.rotateY(ry); g.translate(cx, cy, cz); parts.push(g); };
    put(x, (base + top) / 2, z, 1.7, top - base, 1.7);
    const ry = -Math.atan2(uz, ux);
    put(x + ux * 17, top + 0.8, z + uz * 17, 62, 1.2, 1.2, ry);
    put(x - ux * 12, top - 0.7, z - uz * 12, 3.2, 2.2, 2.2, ry);
    reds.push([x + ux * 48, top + 1.6, z + uz * 48], [x, top + 6.5, z]);
  }
  if (parts.length) { const g = mergeBoxes(parts); const m = new THREE.Mesh(g, mats.crane); m.name = 'view cranes'; m.matrixAutoUpdate = false; group.add(m); }
  const red = lamp('#ff3b2a', 3.0, 0.6, 0.6), rm = new THREE.InstancedMesh(new THREE.SphereGeometry(0.5, 8, 6), red, Math.max(1, reds.length)); rm.count = reds.length; rm.name = 'view crane lamps';
  { const mm = new THREE.Matrix4(); reds.forEach((p, i) => { mm.makeTranslation(...p); rm.setMatrixAt(i, mm); }); group.add(rm); }
  const hills = hillsMesh(); scene.add(hills);
  for (const o of group.children) { o.castShadow = false; o.receiveShadow = false; }
  return {
    hills,
    setHour(id, sun) {
      const lit = id === 'toi', tint = new THREE.Color().setRGB(...(TINT[id] || TINT.sang));
      mats.far.map = lit ? tex[1] : tex[0]; mats.near.map = lit ? tex[3] : tex[2]; mats.walls.map = lit ? tex[5] : tex[4];
      for (const m of [mats.far, mats.near]) { m.color.copy(lit ? new THREE.Color('#ffffff') : tint); m.needsUpdate = true; }
      mats.walls.color.copy(lit ? new THREE.Color('#ffffff') : tint); mats.walls.vertexColors = !lit; mats.walls.needsUpdate = true;
      mats.roofs.color.copy(lit ? new THREE.Color('#0c0d12') : tint); mats.crane.color.set(lit ? '#1a1b20' : '#e9e6dc').multiply(lit ? new THREE.Color('#ffffff') : tint);
      // the walls by the sun: those that face it lighter, the others in the shade of the hour
      const g = bWalls.geometry, n = g.attributes.normal, c = g.attributes.color, base = bWalls.userData.base;
      for (let i = 0; i < n.count; i++) { const k = 0.66 + 0.42 * Math.max(0, -(n.getX(i) * sun[0] + n.getZ(i) * sun[2]) / (Math.hypot(sun[0], sun[2]) || 1)); c.setXYZ(i, base[3 * i] * k, base[3 * i + 1] * k, base[3 * i + 2] * k); }
      c.needsUpdate = true;
      hills.userData.paint(id, sun);
    },
    animate(cam) { const e = cam.position; hills.position.set(e.x * (1 - SCALE), e.y * (1 - SCALE), e.z * (1 - SCALE)); hills.scale.setScalar(SCALE); hills.updateMatrix(); hills.updateMatrixWorld(true); },
    dispose() { for (const t of tex) t.dispose(); for (const m of Object.values(mats)) m.dispose(); box.dispose(); },
  };
}
function mergeBoxes(list) {
  const P = [], N = [], I = []; let o = 0;
  for (const g of list) { const p = g.attributes.position, n = g.attributes.normal; for (let i = 0; i < p.count; i++) { P.push(p.getX(i), p.getY(i), p.getZ(i)); N.push(n.getX(i), n.getY(i), n.getZ(i)); } for (const k of g.index.array) I.push(k + o); o += p.count; g.dispose(); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setIndex(I); g.computeBoundingSphere(); return g;
}
