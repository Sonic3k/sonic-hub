/* Cebu IT Park as he walked it in 2020–2021: what the tiles (data/bake.py) do not draw, built by hand on ground of its own
   (park/lay.js: the tiles leave a hole for it). This file puts the parts together and shows each only from as near as it
   can be made out; the parts are in park/:
     · ebloc3.js    eBloc 3, where he worked: the tower, the drop-off, the arcade with FPT's front, the 7-Eleven, the
                    milk-tea shop he took pictures of
     · pyramid.js   The Pyramid, the shop under it, its garden
     · garden.js    V. Padriga Street, the bank, Garden Bloc's paths, trees, poles, wires
     · here still   Avida Towers Cebu, Sugbo Mercado's tents and its arch, the tower cranes on Avida Riala (outlines and heights
                    from itpark.json, data/site.py), and the hills of Cebu behind the city, drawn far off (hills.json,
                    data/terrain.py): a ring of ground from 1.1 km to 25 km, scaled down about the eye so that it lies
                    inside the camera's reach and keeps the angles it is seen at.
   What rests on what: README "cebu: what it rests on". Nothing is made when this file is read. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { makeSolids } from '../../engine/world/solids.js';
import S from './itpark.json';
import HILLS from './hills.json';
import { Park, Sheet, makeWalk } from './park/kit.js';
import { P, mk } from './park/mat.js';
import { base } from './park/lay.js';
import { lampsAt } from './park/light.js';
import { plants } from './park/planting.js';
import * as EB from './park/ebloc3.js';
import * as PY from './park/pyramid.js';
import * as GA from './park/garden.js';

/** where he may walk round the site: outlines with holes (engine/nav.js inPiece) — the map's, and the shops' floors as they
    are built —, the ground's height there, and what stops him (filled in while the site is built) */
const WS = makeWalk();
export const walk = { area: [...S.walk.area], floor: (x, z, y) => WS.floorAt(x, z, y, base(x, z)), turned: null };
export const SITE = S;

const pairs = f => { const p = []; for (let i = 0; i + 1 < f.length; i += 2) p.push([f[i], f[i + 1]]); return p; };
const lin = c => new THREE.Color(c);

/* ── geometry by material: walls of outlines, caps, boxes, all merged ───────────────────────────────────────────── */
function Acc() {
  const P = [], N = [], U = [];
  const v = (x, y, z, nx, ny, nz, u = 0, w = 0) => { P.push(x, y, z); N.push(nx, ny, nz); U.push(u, w); };
  const A = {
    get empty() { return !P.length; },
    v,
    /** a quad by its four corners in order round it, facing n */
    quad(a, b, c, d, n, ua = [0, 0, 1, 0, 1, 1, 0, 1]) {
      const q = [a, b, c, d]; const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], wx = c[0] - a[0], wy = c[1] - a[1], wz = c[2] - a[2];
      const cx = uy * wz - uz * wy, cy = uz * wx - ux * wz, cz = ux * wy - uy * wx, ord = cx * n[0] + cy * n[1] + cz * n[2] >= 0 ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2];
      for (const k of ord) v(q[k][0], q[k][1], q[k][2], n[0], n[1], n[2], ua[2 * k], ua[2 * k + 1]);
    },
    /** a triangle facing the side n points to (its own normal, turned to that side) */
    tri(a, b, c, n) {
      const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], wx = c[0] - a[0], wy = c[1] - a[1], wz = c[2] - a[2];
      let cx = uy * wz - uz * wy, cy = uz * wx - ux * wz, cz = ux * wy - uy * wx; const l = Math.hypot(cx, cy, cz); if (l < 1e-9) return;
      const ok = cx * n[0] + cy * n[1] + cz * n[2] >= 0; if (!ok) { cx = -cx; cy = -cy; cz = -cz; }
      for (const p of ok ? [a, b, c] : [a, c, b]) v(p[0], p[1], p[2], cx / l, cy / l, cz / l, p[3] || 0, p[4] || 0);
    },
    /** the walls of an outline that turns the positive way (x, z), from y0 to y1; u in metres / tw along it, v (y − y0) / th */
    walls(pts, y0, y1, tw = 1, th = 1, pick = null) {
      let s = 0;
      for (let i = 0; i < pts.length; i++) {
        const a = pts[i], b = pts[(i + 1) % pts.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 0.01) continue;
        if (!pick || pick(i, L)) { const nx = (b[1] - a[1]) / L, nz = -(b[0] - a[0]) / L;
          A.quad([b[0], y0, b[1]], [a[0], y0, a[1]], [a[0], y1, a[1]], [b[0], y1, b[1]], [nx, 0, nz], [(s + L) / tw, 0, s / tw, 0, s / tw, (y1 - y0) / th, (s + L) / tw, (y1 - y0) / th]); }
        s += L;
      }
    },
    /** a flat top over an outline at y, facing up (or down) */
    cap(pts, y, up = true, ut = 0) {
      const idx = THREE.ShapeUtils.triangulateShape(pts.map(p => new THREE.Vector2(p[0], p[1])), []);
      for (const [a, b, c] of idx) A.tri([pts[a][0], y, pts[a][1], ut ? pts[a][0] / ut : 0, ut ? pts[a][1] / ut : 0], [pts[b][0], y, pts[b][1], ut ? pts[b][0] / ut : 0, ut ? pts[b][1] / ut : 0], [pts[c][0], y, pts[c][1], ut ? pts[c][0] / ut : 0, ut ? pts[c][1] / ut : 0], [0, up ? 1 : -1, 0]);
    },
    /** an upright box: centre (x, z), its long axis at heading-free angle a (radians, from +x towards +z), half sizes, y0…y1 */
    box(x, z, a, hl, hw, y0, y1) {
      const c = Math.cos(a), s = Math.sin(a), C = [[-hl, -hw], [hl, -hw], [hl, hw], [-hl, hw]].map(([l, w]) => [x + c * l - s * w, z + s * l + c * w]);
      const pts = C.slice(); const ar = (pts[1][0] - pts[0][0]) * (pts[2][1] - pts[0][1]) - (pts[1][1] - pts[0][1]) * (pts[2][0] - pts[0][0]);
      const ring = ar > 0 ? pts : pts.slice().reverse();
      A.walls(ring, y0, y1); A.cap(ring, y1, true); A.cap(ring, y0, false);
    },
    /** a bar from p to q (square section t) */
    bar(p, q, t) {
      const d = new THREE.Vector3(q[0] - p[0], q[1] - p[1], q[2] - p[2]), L = d.length(); if (L < 1e-4) return;
      d.normalize(); const up = Math.abs(d.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0), s = new THREE.Vector3().crossVectors(d, up).normalize().multiplyScalar(t / 2), r = new THREE.Vector3().crossVectors(s, d).normalize().multiplyScalar(t / 2);
      const P0 = new THREE.Vector3(...p), corner = (k, at) => P0.clone().addScaledVector(d, at).add(s.clone().multiplyScalar(k & 1 ? 1 : -1)).add(r.clone().multiplyScalar(k & 2 ? 1 : -1));
      const ring = [0, 1, 3, 2];
      for (let k = 0; k < 4; k++) { const i = ring[k], j = ring[(k + 1) % 4], a0 = corner(i, 0), b0 = corner(j, 0), b1 = corner(j, L), a1 = corner(i, L), n = a0.clone().add(b0).multiplyScalar(0.5).sub(P0).sub(d.clone().multiplyScalar(d.dot(a0.clone().add(b0).multiplyScalar(0.5).sub(P0)))).normalize(); A.quad(a0.toArray(), b0.toArray(), b1.toArray(), a1.toArray(), n.toArray()); }
    },
    mesh(mat, name, o = {}) {
      if (!P.length) return null;
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
      g.computeBoundingSphere();
      const m = new THREE.Mesh(g, mat); m.name = name; m.castShadow = o.cast !== false; m.receiveShadow = o.recv !== false; m.matrixAutoUpdate = false; return m;
    },
  };
  return A;
}

/* ── the pictures the walls wear (drawn once a build; plain letters, no one's lettering) ────────────────────────── */
/** a tower's face: two storeys (2 × 2.9 m) and two flats' windows (6 m), cream or terracotta; lit: its windows at night */
function towerTex(wall, lit, seed) {
  return canvasTex(256, 256, (g, w, h) => {
    const R = rng(seed);
    g.fillStyle = lit ? '#000000' : wall; g.fillRect(0, 0, w, h);
    if (!lit) { for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(0,0,0,${(R() * 0.05).toFixed(3)})`; g.fillRect(R() * w, R() * h, 2, 2); } }
    for (let s = 0; s < 2; s++) {
      const y0 = s * h / 2;
      if (!lit) { g.fillStyle = 'rgba(0,0,0,0.10)'; g.fillRect(0, y0 + h / 2 - 5, w, 5); }                    // the slab's edge
      for (const cx of [0.27, 0.73]) {
        const x = cx * w, ww = w * 0.2, wy = y0 + h / 2 * 0.22, wh = h / 2 * 0.46;
        if (lit) { const on = R() < 0.48; g.fillStyle = on ? (R() < 0.7 ? '#ffd9a0' : '#e8f0ff') : '#0a0a0a'; g.fillRect(x - ww / 2 + 3, wy + 3, ww - 6, wh - 6); continue; }
        g.fillStyle = '#f4f3ef'; g.fillRect(x - ww / 2, wy, ww, wh);
        const gr = g.createLinearGradient(0, wy, 0, wy + wh); gr.addColorStop(0, '#6f8796'); gr.addColorStop(1, '#2f3c45'); g.fillStyle = gr; g.fillRect(x - ww / 2 + 3, wy + 3, ww - 6, wh - 6);
        g.fillStyle = '#f4f3ef'; g.fillRect(x - 1, wy, 2, wh);
        g.fillStyle = '#9a9b98'; g.fillRect(x + ww / 2 + 6, wy + wh * 0.62, w * 0.11, wh * 0.36);                  // the box of an air conditioner beside it
        g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(x - ww / 2, wy + wh, ww + w * 0.13, 4);                        // its ledge
      }
    }
  });
}
/** the podium: 8 m of its face, all its height (15 m): shops under a white band, three decks of parking under tan bands */
function podiumTex(lit) {
  return canvasTex(256, 512, (g, w, h) => {
    const y = m => h - m / 15 * h;
    g.fillStyle = lit ? '#000' : '#e8e4da'; g.fillRect(0, 0, w, h);
    if (lit) { g.fillStyle = '#ffdca8'; g.fillRect(10, y(3.6), w - 20, y(0.2) - y(3.6)); g.fillStyle = '#8fa0a0'; for (const m of [5.3, 8.8, 12.3]) g.fillRect(0, y(m + 2.2), w, (y(m) - y(m + 2.2)) * 0.25); return; }
    g.fillStyle = '#28333a'; g.fillRect(8, y(3.8), w - 16, y(0) - y(3.8));                                         // the glass of the shops
    g.fillStyle = '#c9cfd1'; for (const x of [8, w / 3, 2 * w / 3, w - 12]) g.fillRect(x, y(3.8), 4, y(0) - y(3.8));
    g.fillStyle = '#f3f1ec'; g.fillRect(0, y(4.6), w, y(3.8) - y(4.6));
    for (const m of [4.6, 8.1, 11.6]) {
      g.fillStyle = '#1c1f21'; g.fillRect(0, y(m + 2.4), w, y(m) - y(m + 2.4));                                    // the deck's opening
      g.fillStyle = '#b48a5e'; g.fillRect(0, y(m + 3.5), w, y(m + 2.4) - y(m + 3.5));                              // its tan band
      g.fillStyle = '#ddd8ce'; g.fillRect(0, y(m + 2.4), 10, y(m) - y(m + 2.4)); g.fillRect(w - 10, y(m + 2.4), 10, y(m) - y(m + 2.4));
    }
    g.fillStyle = '#b48a5e'; g.fillRect(0, 0, w, y(14.1));
  });
}
/** an office tower's face: 6 m, two storeys of 3.8 m — bands of grey-blue glass and pale spandrels */
function officeTex(lit, seed, glass = '#58707e', band = '#d9dcdb') {
  return canvasTex(256, 256, (g, w, h) => {
    const R = rng(seed);
    g.fillStyle = lit ? '#000' : band; g.fillRect(0, 0, w, h);
    for (let s = 0; s < 2; s++) {
      const y0 = s * h / 2 + h / 2 * 0.3, hh = h / 2 * 0.62;
      if (lit) { for (let k = 0; k < 4; k++) { g.fillStyle = R() < 0.55 ? '#f3f5ff' : '#111'; g.fillRect(k * w / 4 + 2, y0 + 2, w / 4 - 4, hh - 4); } continue; }
      const gr = g.createLinearGradient(0, y0, 0, y0 + hh); gr.addColorStop(0, glass); gr.addColorStop(1, '#2b3840'); g.fillStyle = gr; g.fillRect(0, y0, w, hh);
      g.fillStyle = 'rgba(230,232,232,0.8)'; for (let k = 0; k <= 4; k++) g.fillRect(k * w / 4 - 1, y0, 2, hh);
    }
  });
}
/** a board of plain capitals */
function signTex(text, { bg = '#1d2226', fg = '#ffffff', w = 1024, h = 128, font = 'bold 84px Arial, Helvetica, sans-serif', bulbs = false } = {}) {
  return canvasTex(w, h, (g) => {
    g.clearRect(0, 0, w, h); if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); }
    g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle';
    if (!bulbs) { g.fillStyle = fg; g.fillText(text, w / 2, h / 2 + 4); return; }
    // the letters drawn in bulbs: the text cut into dots where it is filled
    const c = document.createElement('canvas'); c.width = w; c.height = h; const q = c.getContext('2d'); q.font = font; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillStyle = '#fff'; q.fillText(text, w / 2, h / 2 + 4);
    const d = q.getImageData(0, 0, w, h).data, step = 9;
    for (let y = step / 2; y < h; y += step) for (let x = step / 2; x < w; x += step) if (d[(Math.floor(y) * w + Math.floor(x)) * 4 + 3] > 120) {
      const r = g.createRadialGradient(x, y, 0.5, x, y, 4.6); r.addColorStop(0, '#fff3c4'); r.addColorStop(0.5, fg); r.addColorStop(1, 'rgba(255,120,40,0)'); g.fillStyle = r; g.beginPath(); g.arc(x, y, 4.6, 0, Math.PI * 2); g.fill();
    }
  }, { repeat: false });
}
/** grass pavers: a grid of concrete with grass in its holes, 0.6 m a cell */
const paverTex = () => canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = '#a7a59c'; g.fillRect(0, 0, w, h); const R = rng(11);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { const x = i * w / 4, y = j * h / 4; g.fillStyle = `rgb(${80 + R() * 30},${108 + R() * 30},${60 + R() * 20})`; g.fillRect(x + 10, y + 10, w / 4 - 20, h / 4 - 20); }
  for (let k = 0; k < 1500; k++) { g.fillStyle = `rgba(0,0,0,${(R() * 0.08).toFixed(3)})`; g.fillRect(R() * w, R() * h, 2, 2); }
});

/* ── the hills, far off ───────────────────────────────────────────────────────────────────────────────────────────── */
const HILL_FROM = 1100, HILL_SCALE = 0.05;           // the rings from 1.1 km out; scaled by 1/20 about the eye (25 km → 1.25 km)
const HAZE = { sang: ['#c9d6dd', '#5c7a4e', '#7f97a6'], chieu: ['#e4cdb4', '#6a6e45', '#a08e86'], toi: ['#1f2333', '#141a1a', '#1b2030'] };   // the air's colour, the land's, the sea's
function hillsMesh() {
  const R = HILLS.radii, H = HILLS.h, nA = 360 / HILLS.step, rings = R.map((r, k) => k).filter(k => R[k] >= HILL_FROM);
  const pos = [], far = [], sea = [], shadeN = [];
  for (const k of rings) for (let a = 0; a < nA; a++) {
    const t = a * HILLS.step * Math.PI / 180, r = R[k], h = H[k][a];
    pos.push(r * Math.sin(t), Math.max(h, -HILLS.ground) - 1.5, -r * Math.cos(t)); far.push(r); sea.push(h <= -HILLS.ground + 1 ? 1 : 0);
  }
  const idx = [];
  for (let i = 0; i + 1 < rings.length; i++) for (let a = 0; a < nA; a++) {
    const p = i * nA + a, q = i * nA + (a + 1) % nA, r_ = (i + 1) * nA + a, s = (i + 1) * nA + (a + 1) % nA;
    idx.push(p, q, r_, q, s, r_);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(pos.length), 3));
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, fog: false, depthWrite: false, depthTest: false }));
  m.name = 'itpark hills'; m.renderOrder = -9; m.frustumCulled = false; m.matrixAutoUpdate = false;
  const nor = g.attributes.normal;
  m.userData.paint = (hour, sunDir) => {
    const [air, land, water] = HAZE[hour] || HAZE.sang, A = lin(air), L = lin(land), W = lin(water), c = g.attributes.color, tmp = new THREE.Color();
    for (let i = 0; i < far.length; i++) {
      const lit = 0.72 + 0.4 * Math.max(0, -(nor.getX(i) * sunDir[0] + nor.getY(i) * sunDir[1] + nor.getZ(i) * sunDir[2]));
      const k = Math.min(0.93, 0.5 + 0.45 * (1 - Math.exp(-far[i] / 9000)));
      tmp.copy(sea[i] ? W : L).multiplyScalar(sea[i] ? 1 : lit).lerp(A, k); c.setXYZ(i, tmp.r, tmp.g, tmp.b);
    }
    c.needsUpdate = true;
  };
  return m;
}

/* ── the site ─────────────────────────────────────────────────────────────────────────────────────────────────────── */
/** builds the site into `scene` (SUN: the world's sunlight at each hour, which lights the hills); returns { setHour(id), animate(dt, clock, eye), card(id), dispose() } */
export function buildItPark({ scene, shared, ctx, renderer }, SUN = null) {
  /* the parts: each a group of its own, shown when the eye is within `reach` of `at` (the towers: from anywhere) */
  const chunks = [], lampList = [], sheets = { work: new Sheet('work'), garden: new Sheet('garden') }, env = { ctx, sheet: sheets.work, plants, lamp: (c, k, b, day) => ctx.lampMat(c, k, b, day), glass: P.glass(), glassEdge: P.glassEdge(), frostWarm: P.film('#e4cfb6', 0.84), frostBlue: P.film('#b9ccd3', 0.86), frostBand: P.film('#e9edec', 0.6) }, night = new Map();
  /* what shines only in the evening and by day is what it is: a window pane like the others, a strip of lamps along a white edge */
  const late = (key, k, o) => { if (!night.has(key)) { const m = mk('late ' + key, () => new THREE.MeshStandardMaterial(o)); m.userData.noCast = true; night.set(key, { m, k }); } return night.get(key).m; };
  env.pane = (c, k) => late('pane' + c, k, { color: '#66768a', roughness: 0.12, metalness: 0.55, emissive: c, emissiveIntensity: 0 }); env.led = (c, k) => late('led' + c, k, { color: '#dfe1e6', roughness: 0.6, emissive: c, emissiveIntensity: 0 });
  env.hole = late('hole', 2.2, { color: '#6f6b74', roughness: 0.9, emissive: '#f2a24c', emissiveIntensity: 0 });
  function part(name, at, reach, fn, far = false) {
    const t0 = performance.now(), outer = new THREE.Group(), inner = new THREE.Group(), b = new Park(WS); env.sheet = sheets[/^pyramid|sugbo|avida|street/.test(name) ? 'garden' : 'work']; outer.name = 'itpark ' + (far ? 'towers ' : 'fine ') + name; outer.add(inner); scene.add(outer);
    fn(b, env, inner, WS); for (const m of b.build(inner)) m.name = name; lampList.push(...b.lampList); inner.traverse(o => { if (o.isInstancedMesh) o.updateMatrix(); }); chunks.push({ name, inner, at, reach }); (window.__parkMs = window.__parkMs || {})[name] = Math.round(performance.now() - t0);
  }
  part('ebloc3 tower', [-85, -10], 1e9, EB.tower, true); part('trees', [0, -80], 420, GA.grove); part('ground', [-20, -80], 700, GA.ground);
  part('arcade', [-83, -17], 150, EB.arcade); part('fpt', [-98, -24], 62, EB.fpt); part('store', [-87, -14], 55, EB.store); part('tea', [-72, -7], 55, EB.teaShop); part('lobby', [-70, -5], 90, EB.lobby); part('signs', [-84, -34], 130, GA.signs);
  part('pyramid', [-46, -52], 420, PY.pyramid); part('pyramid front', [-41, -63], 110, PY.front); part('pyramid garden', [-27, -47], 100, PY.garden);
  part('paths', [-15, -80], 150, GA.paths); part('furniture', [-20, -50], 260, GA.furniture); part('undergrowth', [-25, -65], 75, GA.undergrowth);
  { const by = new Map(), T = 500, so = makeSolids(); for (const q of WS.turned) { const i = Math.floor(q[1] / T), j = Math.floor(q[2] / T), k = i + '_' + j; if (!by.has(k)) by.set(k, [i, j, []]); by.get(k)[2].push(q[0], q[1] - i * T, q[2] - j * T, ...q.slice(3)); } for (const [i, j, l] of by.values()) so.set(i, j, Float32Array.from(l)); walk.turned = so; walk.area.push(...WS.area); }
  const mats = [], add = (m, name) => { mats.push(m); return m; };
  const std = (o) => add(new THREE.MeshStandardMaterial({ roughness: 0.85, ...o }));
  const cream = towerTex('#ece6d8', false, 3), creamLit = towerTex('#ece6d8', true, 3), terra = towerTex('#b4643e', false, 4), terraLit = towerTex('#b4643e', true, 4);
  const M = {
    tower: std({ map: cream, emissiveMap: creamLit, emissive: '#ffffff', emissiveIntensity: 0 }),
    terra: std({ map: terra, emissiveMap: terraLit, emissive: '#ffffff', emissiveIntensity: 0 }),
    podium: std({ map: podiumTex(false), emissiveMap: podiumTex(true), emissive: '#ffffff', emissiveIntensity: 0 }),
    office: std({ map: officeTex(false, 7), emissiveMap: officeTex(true, 7), emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.6 }),
    roof: std({ color: '#b9b6ae' }),
    white: std({ color: '#f1efe9' }),
    frame: std({ color: '#f4f3ee', roughness: 0.6 }),
    dark: std({ color: '#25292c', roughness: 0.7 }),
    glass: add(new THREE.MeshStandardMaterial({ color: '#8fb6c4', roughness: 0.12, metalness: 0.35, transparent: true, opacity: 0.72 })),
    tent: add(new THREE.MeshStandardMaterial({ color: '#f7f6f2', roughness: 0.9, side: THREE.DoubleSide })),
    stripe: std({ color: '#c8443a' }),
    paver: std({ map: paverTex(), roughness: 0.95 }),
    crane: std({ color: '#e9e6dc', roughness: 0.6 }),
    weight: std({ color: '#7b7d7c' }),
  };
  const lamp = ctx.lampMat('#ffcf8a', 2.2, 0.9, 0), red = ctx.lampMat('#ff3b2a', 3.0, 0.6, 0.6), bulb = ctx.lampMat('#ffd27a', 2.6, 0.95, 0.4);
  const groups = { towers: new THREE.Group(), fine: new THREE.Group(), cranes: new THREE.Group() };
  groups.towers.name = 'itpark towers'; groups.fine.name = 'itpark fine'; groups.cranes.name = 'itpark cranes';
  for (const g of Object.values(groups)) scene.add(g);
  const acc = {}; const A = k => (acc[k] = acc[k] || Acc());

  /* Avida Towers Cebu: the podium, its roof, the two towers (cream, their recessed faces terracotta: the band his
     pictures show), the white frames over their roofs */
  const av = S.avida, pod = pairs(av.podium), ph = av.podiumH, top = ph + (av.top - av.first + 1) * av.floor;
  A('podium').walls(pod, 0, ph, 8, ph); A('roof').cap(pod, ph, true);
  for (const key of ['t1', 't2']) {
    const t = pairs(av[key]);
    A('tower').walls(t, ph, top, 6, 5.8, (i, L) => L >= 12); A('terra').walls(t, ph, top, 6, 5.8, (i, L) => L < 12);
    A('roof').cap(t, top, true);
    // the frame on the roof: posts at its corners, a beam round it 5 m up (his pictures of the towers from below)
    for (let i = 0; i < t.length; i++) { const a = t[i], b = t[(i + 1) % t.length]; A('frame').bar([a[0], top, a[1]], [a[0], top + 5, a[1]], 0.45); A('frame').bar([a[0], top + 5, a[1]], [b[0], top + 5, b[1]], 0.5); }
  }
  /* Tower 2's lobby: a glass door with a canopy over it on the podium's face, the words over it */
  const D = S.door, [dx, dz] = D.face, [nx, nz] = D.n, tx = -nz, tz = nx, at = (s, o) => [dx + tx * s + nx * o, dz + tz * s + nz * o];
  { const p0 = at(-1.6, 0.06), p1 = at(1.6, 0.06); A('glassF').quad([p0[0], 0.12, p0[1]], [p1[0], 0.12, p1[1]], [p1[0], 2.6, p1[1]], [p0[0], 2.6, p0[1]], [nx, 0, nz]);
    const c = at(0, 1.4); A('white').box(c[0], c[1], Math.atan2(tz, tx), 2.4, 1.4, 2.9, 3.15); }
  const lobbySign = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 0.42), add(new THREE.MeshStandardMaterial({ map: signTex('AVIDA TOWERS CEBU  ·  TOWER 2', { w: 1024, h: 96, font: 'bold 60px Arial, Helvetica, sans-serif' }), roughness: 0.6 })));
  { const p = at(0, 2.84); lobbySign.position.set(p[0], 3.45, p[1]); lobbySign.rotation.y = Math.atan2(nx, nz); lobbySign.name = 'itpark fine lobby sign'; groups.fine.add(lobbySign); }

  /* Sugbo Mercado: its grass pavers, the white tents on their posts with a striped counter under each, the toilets'
     box, the arch of bulbs over the way in, strings of bulbs across */
  const tents = S.sugbo.tents.map(t => ({ h: t[0], p: pairs(t.slice(1)) }));
  { const all = tents.flatMap(t => t.p), hull = convexHull(all), grown = grow(hull, 3.5); A('paver').cap(grown, 0.135, true, 1.2);
    for (const t of tents) {
      const p = t.p; let cx = 0, cz = 0; for (const q of p) { cx += q[0]; cz += q[1]; } cx /= p.length; cz /= p.length;
      const eave = 2.5, top = Math.max(eave + 0.8, t.h);
      for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length]; A('dark').bar([a[0], 0.12, a[1]], [a[0], eave, a[1]], 0.08);
        A('tent').tri([a[0], eave, a[1]], [b[0], eave, b[1]], [cx, top, cz], [0, 1, 0]);
        const L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uz = (b[1] - a[1]) / L;
        A('tent').quad([a[0], eave - 0.32, a[1]], [b[0], eave - 0.32, b[1]], [b[0], eave, b[1]], [a[0], eave, a[1]], [uz, 0, -ux]);
        if (i === 0 && L > 2.4) { const m = [(a[0] + b[0]) / 2 - uz * 0.7, (a[1] + b[1]) / 2 + ux * 0.7]; A('stripe').box(m[0], m[1], Math.atan2(uz, ux), Math.min(L / 2 - 0.4, 2.2), 0.35, 0.12, 1.0); }
      }
      const lampP = new THREE.Mesh(new THREE.SphereGeometry(0.16, 10, 8), lamp); lampP.position.set(cx, eave - 0.1, cz); lampP.name = 'itpark fine tent lamp'; groups.fine.add(lampP);
    }
    const toilet = pairs(S.sugbo.toilet); A('white').walls(toilet, 0, 2.6); A('roof').cap(toilet, 2.6, true);
    /* the arch: two black posts, a curved black board, SUGBO MERCADO in orange bulbs */
    const [ax, az, ah] = S.sugbo.arch, a = (ah) * Math.PI / 180, fx = Math.sin(a), fz = -Math.cos(a), sx = -fz, sz = fx;   // f: the way it looks (south), s: across it
    for (const k of [-1, 1]) A('dark').bar([ax + sx * 3.6 * k, 0.12, az + sz * 3.6 * k], [ax + sx * 3.6 * k, 5.9, az + sz * 3.6 * k], 0.22);
    const segs = 16, board = new THREE.BufferGeometry(), P = [], U = [], N = [], I = [];
    for (let i = 0; i <= segs; i++) { const u = i / segs, s = (u - 0.5) * 7.6, y = 5.0 + 0.9 * (1 - (2 * u - 1) ** 2); for (const [dy, v] of [[-0.6, 0], [0.6, 1]]) { P.push(ax + sx * s + fx * 0.2, y + dy, az + sz * s + fz * 0.2); U.push(1 - u, v); N.push(fx, 0, fz); } }
    for (let i = 0; i < segs; i++) { const p = 2 * i; I.push(p, p + 2, p + 1, p + 1, p + 2, p + 3); }
    board.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); board.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); board.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); board.setIndex(I);
    const words = signTex('SUGBO MERCADO', { bg: '#15181c', fg: '#ff8a2a', w: 1024, h: 160, font: 'bold 118px Arial, Helvetica, sans-serif', bulbs: true });
    const archM = add(new THREE.MeshStandardMaterial({ map: words, emissiveMap: words, emissive: '#ffffff', emissiveIntensity: 0.55, roughness: 0.6, side: THREE.DoubleSide }));
    const archMesh = new THREE.Mesh(board, archM); archMesh.name = 'itpark fine sugbo arch'; groups.fine.add(archMesh); M.arch = archM;
    for (let i = 0; i <= segs; i += 2) { const u = i / segs, s = (u - 0.5) * 7.6, y = 5.0 + 0.9 * (1 - (2 * u - 1) ** 2); A('dark').bar([ax + sx * s + fx * 0.32, y - 0.62, az + sz * s + fz * 0.32], [ax + sx * s + fx * 0.32, y + 0.62, az + sz * s + fz * 0.32], 0.06); }
    // strings of bulbs from the arch over the way in to the far tents (GUESSED: where they hang)
    const bulbs = [], far = [...tents].sort((p, q) => Math.hypot(q.p[0][0] - ax, q.p[0][1] - az) - Math.hypot(p.p[0][0] - ax, p.p[0][1] - az)).slice(0, 3);
    for (const t of far) { const e = t.p[0]; for (let k = 1; k < 14; k++) { const f = k / 14; bulbs.push([ax + (e[0] - ax) * f, 5.4 + (2.5 - 5.4) * f - 0.8 * Math.sin(Math.PI * f), az + (e[1] - az) * f]); } }
    const bm = new THREE.InstancedMesh(new THREE.SphereGeometry(0.07, 8, 6), bulb, bulbs.length); bm.name = 'itpark fine bulbs';
    const mm = new THREE.Matrix4(); bulbs.forEach((b, i) => { mm.makeTranslation(...b); bm.setMatrixAt(i, mm); }); bm.castShadow = false; groups.fine.add(bm);
    ctx.hot.push({ id: 'sugbo', pos: [ax + fx * 1.2, 2.0, az + fz * 1.2], r: 0.45 }); }

  /* Avida Riala: the tower cranes on Tower 4 (topping out) and Tower 5 (its podium) — a mast, the jib and its counter-jib,
     the counterweight, the cab, a red lamp on the tip */
  const reds = [];
  for (const r of S.riala) for (const [cx, cz, h, hd] of r.cranes) {
    const a = hd * Math.PI / 180, ux = Math.sin(a), uz = -Math.cos(a);
    A('crane').box(cx, cz, 0, 0.85, 0.85, 0, h);
    A('crane').bar([cx - ux * 14, h + 0.8, cz - uz * 14], [cx + ux * 48, h + 0.8, cz + uz * 48], 1.2);
    A('crane').bar([cx, h, cz], [cx, h + 6, cz], 0.9); A('crane').bar([cx, h + 6, cz], [cx + ux * 30, h + 1.4, cz + uz * 30], 0.12); A('crane').bar([cx, h + 6, cz], [cx - ux * 12, h + 1.4, cz - uz * 12], 0.12);
    A('weight').box(cx - ux * 12, cz - uz * 12, Math.atan2(uz, ux), 1.6, 1.1, h - 1.6, h + 0.2);
    A('dark').box(cx + ux * 1.6, cz + uz * 1.6, Math.atan2(uz, ux), 0.9, 0.9, h - 2.4, h - 0.3);
    reds.push([cx + ux * 48, h + 1.6, cz + uz * 48], [cx, h + 6.5, cz]);
  }
  const redM = new THREE.InstancedMesh(new THREE.SphereGeometry(0.35, 8, 6), red, Math.max(1, reds.length)); redM.count = reds.length; redM.name = 'itpark cranes lamps';
  { const mm = new THREE.Matrix4(); reds.forEach((p, i) => { mm.makeTranslation(...p); redM.setMatrixAt(i, mm); }); groups.cranes.add(redM); }

  /* merged meshes, grouped by what shows from afar */
  const into = { podium: 'towers', tower: 'towers', terra: 'towers', roof: 'towers', frame: 'towers', office: 'towers', white: 'towers', glassP: 'towers', crane: 'cranes', weight: 'cranes', dark: 'fine', tent: 'fine', stripe: 'fine', paver: 'fine', glassF: 'fine' };
  const matOf = { glassP: M.glass, glassF: M.glass };
  for (const [k, a] of Object.entries(acc)) { const m = a.mesh(matOf[k] || M[k], 'itpark ' + into[k] + ' ' + k, { cast: k !== 'paver' && k !== 'glassF' }); if (m) { m.updateMatrix(); groups[into[k]].add(m); } }
  // (no solids of its own: the walk area keeps him off every wall — itpark.json, data/site.py)

  /* the door's bright dot is the world's (foot.js, from the atlas); the hills */
  const hills = hillsMesh(); scene.add(hills);
  const eye = new THREE.Vector3();
  let hour = ctx.hour;
  function setHour(id) {
    hour = id; const lit = id === 'toi';
    for (const k of ['tower', 'terra', 'podium', 'office']) M[k].emissiveIntensity = lit ? 1 : 0;
    M.arch.emissiveIntensity = lit ? 1.7 : 0.55; for (const q of Object.values(sheets)) q.litMat.emissiveIntensity = lit ? 1.1 : 0.55; for (const { m, k } of night.values()) m.emissiveIntensity = lit ? k : 0; lampsAt(id);
    hills.userData.paint(id, (SUN && SUN[id]) || [0.4, -0.6, 0.4]);
  }
  setHour(hour);
  return {
    setHour,
    /** the hills stay round the eye, at their angles (scaled about it) */
    animate(dt, clock, cam) {
      eye.copy(cam.position); let moved = false; for (const c of chunks) { const d = Math.hypot(eye.x - c.at[0], eye.z - c.at[1]), on = d < c.reach + (c.inner.visible ? 6 : 0); if (on !== c.inner.visible) { c.inner.visible = on; moved = true; } } if (moved && renderer) renderer.shadowMap.needsUpdate = true;
      hills.position.set(eye.x * (1 - HILL_SCALE), eye.y * (1 - HILL_SCALE), eye.z * (1 - HILL_SCALE)); hills.scale.setScalar(HILL_SCALE); hills.updateMatrix(); hills.updateMatrixWorld(true); },
    card, parts: () => chunks.map(c => [c.name, c.inner.visible]), lampList, walk: WS,
    dispose() { for (const m of mats) { for (const k of ['map', 'emissiveMap']) if (m[k]) m[k].dispose(); m.dispose(); } },
  };
}

/** what a bright dot of the site opens */
function card(id) {
  if (id === 'fpt') return { title: 'FPT Software · eBloc 3', body: [
    ['p', 'Chỗ làm của anh đợt onsite ở Cebu: văn phòng FPT ở tầng trệt toà eBloc 3, phố Geonzon, trong IT Park, đi bộ vài phút từ Avida.'],
    ['p', 'Toà nhà theo bản đồ OpenStreetMap (10 tầng, 34 m). Biển chữ, mái che và cửa nào là cửa văn phòng là đoán.', 'small'],
  ] };
  if (id === 'sugbo') return { title: 'Sugbo Mercado', body: [
    ['p', 'Chợ đêm ăn uống ngay dưới nhà, bên kia phố I. Villa: cổng vòm đen chữ bóng đèn cam, lều trắng, sân lát gạch cỏ. Ảnh anh chụp chiều 6/3/2021, lúc chợ còn khai báo y tế ở cổng.'],
    ['p', 'Chỗ các lều theo bản đồ; cổng đặt ở phía nam là đoán, dây bóng đèn là đoán.', 'small'],
  ] };
  return null;
}

/* ── small geometry ───────────────────────────────────────────────────────────────────────────────────────────────── */
function convexHull(pts) {
  const p = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), lo = [], up = [];
  for (const q of p) { while (lo.length >= 2 && cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
  for (const q of p.reverse()) { while (up.length >= 2 && cr(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); }
  return lo.slice(0, -1).concat(up.slice(0, -1));
}
/** a convex outline pushed out by d */
function grow(h, d) {
  let cx = 0, cz = 0; for (const p of h) { cx += p[0]; cz += p[1]; } cx /= h.length; cz /= h.length;
  return h.map(p => { const dx = p[0] - cx, dz = p[1] - cz, l = Math.hypot(dx, dz) || 1; return [p[0] + dx / l * d, p[1] + dz / l * d]; });
}
