/* The lie of the land: the ground of the part of IT Park that is built by hand — how high it is, what it is made of, the
   streets and their kerbs, the garden's paths.

   The tiles' ground is flat; this is not. V. Padriga Street and eBloc 3's front lie in a hollow, some 2.4 m under the
   garden: a grass bank with a flight of steps goes up from the street to the pyramid (the map has the steps, 6.9 m of
   them; how deep the hollow is comes out of the office's picture of the drop-off, out of his pictures of the tower's front
   and out of the aerial of 9/1/2021, which put it between 1.2 and 3 m — the middle is taken). Elsewhere the park is laid
   level, though the real one falls a few metres towards the mall: the tiles round it are flat (GUESSED so, for their sake).

   Two frames: the map's (x east, z south) and the street's own, E — u along V. Padriga Street and eBloc 3's front, v
   across it into the building (the street and the garden are at −v). */
import * as THREE from 'three';
import { canvasTex, rng } from '../../../engine/tex.js';
import { P, mk, lawnTex, earthTex, gravelTex } from './mat.js';
import { tint, paint } from './kit.js';
import PLAN from './plan.json';

export const E = { x: -112.17, z: -35.67, deg: 26.95 };
const C = Math.cos(E.deg * Math.PI / 180), S = Math.sin(E.deg * Math.PI / 180);
export const toE = (x, z) => [(x - E.x) * C + (z - E.z) * S, -(x - E.x) * S + (z - E.z) * C];
export const ofE = (u, v) => [E.x + u * C - v * S, E.z + u * S + v * C];
export const HB = PLAN.ground;                                                       // the outline inside which the ground is this file's and not the tiles' (data/bake.py cuts it out of them)
export const STREET = -2.4, WALK = 0.12;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, smooth = t => t * t * (3 - 2 * t);

/** how high the ground is at (x, z), before what lies on it (a road's surface is at it; a lawn, a walk 12 cm over it, and the kerbs between) */
export function height(x, z) {
  const [u, v] = toE(x, z); if (u < -9 || u > 150 || v < -40 || v > 34) return 0;
  const low = u <= 84 ? STREET : u >= 146 ? 0 : STREET * (146 - u) / 62;                                    // along the street: it climbs to the level of Geonzon Street
  if (v > -3) { if (u > 72.5 && u < 87) return low * (1 - clamp((v + 3) / 30, 0, 1)); return u > 87 && v > -2.6 ? 0 : low; }   // (between eBloc 3 and eBloc 2 a drive climbs to the back)
  if (v > -20.6) return low;
  const top = u >= 45 ? -27.2 : u <= 30 ? -35 : mix(-35, -27.2, (u - 30) / 15); return low * (1 - smooth(clamp((v + 20.6) / (top + 20.6), 0, 1)));
}
/** the ground's slope there: its normal */
export function normal(x, z) { const e = 0.4, a = height(x + e, z) - height(x - e, z), b = height(x, z + e) - height(x, z - e), l = Math.hypot(a, 2 * e, b); return [-a / l, 2 * e / l, -b / l]; }

/* ── laying a flat outline over the ground: cut along a grid where the ground is not level ── */
const US = Array.from({ length: 62 }, (_, i) => -9 + i * 2.6), VS = [-40, ...Array.from({ length: 16 }, (_, i) => -36 + i * 1.03), -20.55, -12.5, -3, -2.6, 2, 7, 12, 17, 22, 27.1, 34];
function clip(poly, k, at, keepLess) {                                                // (Sutherland–Hodgman: a polygon of [u, v] cut by one line of the grid)
  const out = []; for (let i = 0; i < poly.length; i++) { const a = poly[i], b = poly[(i + 1) % poly.length], ia = keepLess ? a[k] <= at : a[k] >= at, ib = keepLess ? b[k] <= at : b[k] >= at; if (ia) out.push(a); if (ia !== ib) { const t = (at - a[k]) / (b[k] - a[k]); out.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } } return out;
}
/** an outline [[x, z], …] with its holes, laid `off` over the ground → geometry in the map's metres; o.uv metres a repeat, turned by o.turn degrees; o.tint(x, z) */
export function drape(ring, off, o = {}) {
  const holes = o.holes || [], all = [...ring, ...holes.flat()], V = p => new THREE.Vector2(p[0], p[1]), tris = THREE.ShapeUtils.triangulateShape(ring.map(V), holes.map(h => h.map(V))), pos = [], nor = [], uv = [], idx = [], seen = new Map(), t = o.uv || [1, 1], a = (o.turn || 0) * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
  const add = (x, z) => { const k = Math.round(x * 200) * 4e5 + Math.round(z * 200); let i = seen.get(k); if (i === undefined) { i = pos.length / 3; seen.set(k, i); pos.push(x, height(x, z) + off, z); nor.push(...normal(x, z)); uv.push((x * ca + z * sa) / t[0], (-x * sa + z * ca) / t[1]); } return i; };
  const tri = (p, q, r) => { const cr = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]); if (Math.abs(cr) < 1e-7) return; const i = add(...p), j = add(...q), k = add(...r); if (cr > 0) idx.push(i, k, j); else idx.push(i, j, k); };
  for (const [i, j, k] of tris) {
    const T = [all[i], all[j], all[k]], q = T.map(p => toE(...p)), us = q.map(p => p[0]), vs = q.map(p => p[1]), u0 = Math.min(...us), u1 = Math.max(...us), v0 = Math.min(...vs), v1 = Math.max(...vs);
    if (u1 < -9 || u0 > 146 || v1 < -36 || v0 > 27.1) { tri(...T); continue; }
    const ul = [-1e9, ...US.filter(g => g > u0 && g < u1), 1e9], vl = [-1e9, ...VS.filter(g => g > v0 && g < v1), 1e9];
    for (let m = 0; m + 1 < ul.length; m++) { let s = q; if (ul[m] > -1e8) s = clip(s, 0, ul[m], false); if (ul[m + 1] < 1e8) s = clip(s, 0, ul[m + 1], true); if (s.length < 3) continue;
      for (let n = 0; n + 1 < vl.length; n++) { let c = s; if (vl[n] > -1e8) c = clip(c, 1, vl[n], false); if (vl[n + 1] < 1e8) c = clip(c, 1, vl[n + 1], true); if (c.length < 3) continue; const w = c.map(p => ofE(...p)); for (let g = 1; g + 1 < w.length; g++) tri(w[0], w[g], w[g + 1]); } }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); if (o.tint !== undefined) tint(g, typeof o.tint === 'function' ? (x, y, z) => o.tint(x, z) : o.tint); return g;
}
/** the outline of a band w wide along a line of points (its corners mitred) */
export function band(line, w, w2 = w) {
  const n = line.length, L = [], R = []; for (let i = 0; i < n; i++) { const a = line[Math.max(0, i - 1)], b = line[Math.min(n - 1, i + 1)], p = line[i]; let dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz); dx /= l; dz /= l; const q = line[Math.min(n - 1, i + 1)], r = line[Math.max(0, i - 1)], e1 = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, k = i > 0 && i < n - 1 ? 1 / Math.max(0.5, Math.abs((q[0] - p[0]) / e1 * dx + (q[1] - p[1]) / e1 * dz)) : 1; L.push([p[0] + dz * w / 2 * k, p[1] - dx * w / 2 * k]); R.push([p[0] - dz * w2 / 2 * k, p[1] + dx * w2 / 2 * k]); } return [...L, ...R.reverse()];
}
/** a kerb along a line (the road to the right of the way it runs, unless `left`): its top 15 cm over the road, `w` wide */
export function kerb(b, mat, line, o = {}) {
  const w = o.w || 0.15, h = o.h || 0.15, sg = o.left ? -1 : 1, pts = []; for (let i = 0; i + 1 < line.length; i++) { const a = line[i], c = line[i + 1], L = Math.hypot(c[0] - a[0], c[1] - a[1]), n = Math.max(1, Math.ceil(L / 3)); for (let k = 0; k < n; k++) pts.push([a[0] + (c[0] - a[0]) * k / n, a[1] + (c[1] - a[1]) * k / n]); } pts.push(line[line.length - 1]);
  const pos = [], nor = [], uv = [], idx = []; let run = 0;
  pts.forEach((p, i) => { const a = pts[Math.max(0, i - 1)], c = pts[Math.min(pts.length - 1, i + 1)], l = Math.hypot(c[0] - a[0], c[1] - a[1]) || 1, rx = -(c[1] - a[1]) / l * sg, rz = (c[0] - a[0]) / l * sg, y = height(...p); if (i) run += Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1]);
    for (const [o_, dy, nx, ny, v] of [[0, -0.02, 1, 0, 0], [0, h - 0.02, 1, 0, h], [-0.02, h, 0, 1, h], [-w, h, 0, 1, h + w], [-w, h, -1, 0, h + w], [-w, -0.1, -1, 0, 2 * h + w]]) { pos.push(p[0] + rx * o_, y + dy, p[1] + rz * o_); nor.push(rx * nx, ny, rz * nx); uv.push(run / 1.6, v / 1.6); }
    if (i) { const s = i * 6, q = s - 6; for (const k of [0, 1, 2, 4]) { const A = q + k, B = q + k + 1, c_ = s + k + 1, d = s + k; if (o.left) idx.push(A, B, c_, A, c_, d); else idx.push(A, c_, B, A, d, c_); } } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); return b.geo(mat, g);
}

/* ── the garden's own ground: earth, grass and grey stone running into one another ── */
const BOX = [-135, -205, 290, 270];                                                  // what the picture of it covers: x, z, wide, deep (m)
/** where there is grass (red), stone (green), fallen leaves (blue); the rest is trodden earth. Drawn from the aerials of August 2019 and of 9/1/2021 */
function splat() {
  return canvasTex(BOX[2] * 3, BOX[3] * 3, (g, w, h) => {
    const X = x => (x - BOX[0]) * 3, Z = z => (z - BOX[1]) * 3, poly = (pts, c, a = 1) => { g.globalAlpha = a; g.fillStyle = c; g.beginPath(); pts.forEach(([x, z], i) => g[i ? 'lineTo' : 'moveTo'](X(x), Z(z))); g.closePath(); g.fill(); g.globalAlpha = 1; };
    g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.globalCompositeOperation = 'lighter'; const R = rng(5);
    const blob = (x, z, r, c, a) => { const q = g.createRadialGradient(X(x), Z(z), 0, X(x), Z(z), r * 3); q.addColorStop(0, `rgba(${c},${a})`); q.addColorStop(0.55, `rgba(${c},${a * 0.8})`); q.addColorStop(1, `rgba(${c},0)`); g.fillStyle = q; g.fillRect(X(x - r), Z(z - r), r * 6, r * 6); };
    for (const [pts, a] of PLAN.lawns) poly(pts, '#ff0000', a); for (const [x, z, r, a] of PLAN.greens) blob(x, z, r, '255,0,0', a); for (const [pts, a] of PLAN.stones) poly(pts, '#00ff00', a); for (const [x, z, r, a] of PLAN.litter) blob(x, z, r, '0,0,255', a);
    g.globalCompositeOperation = 'source-over'; for (const [x, z, r, a] of PLAN.bare) { const q = g.createRadialGradient(X(x), Z(z), 0, X(x), Z(z), r * 3); q.addColorStop(0, `rgba(0,0,40,${a})`); q.addColorStop(1, 'rgba(0,0,40,0)'); g.fillStyle = q; g.fillRect(X(x - r), Z(z - r), r * 6, r * 6); }
    for (let i = 0; i < 700; i++) { const x = BOX[0] + R() * BOX[2], z = BOX[1] + R() * BOX[3], r = 0.4 + R() * 1.6, q = g.createRadialGradient(X(x), Z(z), 0, X(x), Z(z), r * 3), c = R() < 0.55 ? '110,0,0' : '0,0,60'; q.addColorStop(0, `rgba(${c},0.35)`); q.addColorStop(1, `rgba(${c},0)`); g.fillStyle = q; g.fillRect(X(x - r), Z(z - r), r * 6, r * 6); }
  }, { repeat: false, linear: true });
}
export const terrain = () => mk('terrain', () => {
  const m = new THREE.MeshStandardMaterial({ map: lawnTex(), roughness: 0.97 }), u = { uSplat: { value: splat() }, uEarth: { value: earthTex() }, uStone: { value: gravelTex() }, uSpBox: { value: new THREE.Vector4(...BOX) } };
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, u);
    sh.fragmentShader = sh.fragmentShader.replace('#include <map_pars_fragment>', '#include <map_pars_fragment>\nuniform sampler2D uSplat, uEarth, uStone; uniform vec4 uSpBox;').replace('#include <map_fragment>', `
  { vec2 gw = vPkP.xz; vec3 sp = texture2D(uSplat, vec2((gw.x - uSpBox.x) / uSpBox.z, 1.0 - (gw.y - uSpBox.y) / uSpBox.w)).rgb;
    vec3 ga = texture2D(uEarth, gw / 2.1).rgb * vec3(1.05, 0.99, 0.9), gg = texture2D(map, gw / 1.5).rgb, gs = texture2D(uStone, gw / 1.05).rgb;
    float gn = texture2D(uEarth, gw * 0.117).g * 1.5 + texture2D(map, gw * 0.29).g * 1.7 - 0.5, big = texture2D(uEarth, gw * 0.021 + 0.3).g;
    vec3 gl = mix(ga * vec3(0.92, 0.82, 0.68), ga * vec3(1.18, 0.86, 0.55), smoothstep(0.1, 0.3, gn));
    vec3 gc = mix(ga, gl, smoothstep(0.25, 0.7, sp.b + (gn - 0.2) * 0.5) * 0.75);
    gc = mix(gc, gg * (0.82 + big * 0.9), smoothstep(0.36, 0.58, sp.r + (gn - 0.2) * 0.42));
    gc = mix(gc, gs, smoothstep(0.42, 0.55, sp.g + (gn - 0.2) * 0.2));
    diffuseColor.rgb *= gc * (0.86 + big * 0.7); }`);
  };
  m.customProgramCacheKey = () => 'cebu terrain'; return m;
});

/* ── paths of concrete slabs, laid by hand ── */
/** one slab, its top at 0: the face, its worn paler rim (uneven), the dark sides down into the earth */
function slabGeo(hl, hw, R) {
  const P = [], N = [], U = [], C = [], I = [], put = (x, y, z, n, c) => { P.push(x, y, z); N.push(...n); U.push(x / 1.5 + y, z / 1.5 + y); C.push(c, c, c); return P.length / 3 - 1; }, j = () => (R() - 0.5) * 0.022, out = [[-hl + j(), -hw + j()], [j(), -hw + j() * 0.8], [hl + j(), -hw + j()], [hl + j() * 0.8, j()], [hl + j(), hw + j()], [j(), hw + j() * 0.8], [-hl + j(), hw + j()], [-hl + j() * 0.8, j()]], up = [0, 1, 0], n = out.length;
  const rim = out.map(([x, z]) => put(x, -0.004, z, up, 1.0)), inn = out.map(([x, z]) => put(x - Math.sign(Math.round(x / hl)) * (0.035 + R() * 0.03), 0, z - Math.sign(Math.round(z / hw)) * (0.035 + R() * 0.03), up, 0.93)), mid = put(0, 0, 0, up, 0.94);
  for (let i = 0; i < n; i++) { const k = (i + 1) % n; I.push(rim[i], inn[i], rim[k], rim[k], inn[i], inn[k], inn[i], mid, inn[k]); const [a, b] = [out[i], out[k]], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, m = [(b[1] - a[1]) / l, 0, -(b[0] - a[0]) / l], q = [put(a[0], -0.004, a[1], m, 0.62), put(b[0], -0.004, b[1], m, 0.62), put(b[0], -0.05, b[1], m, 0.4), put(a[0], -0.05, a[1], m, 0.4)]; I.push(q[0], q[1], q[2], q[0], q[2], q[3]); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); return g;
}
/** rows of slabs along a line: `n` across a path `w` wide, their tops `y` over the walk; some cracked, some a finger lower, earth and grass in the joints */
export function flags(b, line, w, n, o = {}) {
  const R = rng(o.seed || 3), T = o.tone || [1, 0.99, 0.965], gap = o.gap ?? 0.09, sw = w / n, mat = P.slab(), len = o.len || [0.82, 1.25];
  for (let i = 0; i + 1 < line.length; i++) {
    const [ax, az] = line[i], [bx, bz] = line[i + 1], L = Math.hypot(bx - ax, bz - az), dx = (bx - ax) / L, dz = (bz - az) / L, deg = Math.atan2(dz, dx) * 180 / Math.PI; let s = o.from && i === 0 ? o.from : 0; const end = L - (o.to && i === line.length - 2 ? o.to : 0);
    while (s < end - 0.3) {
      const ln = Math.min(len[0] + R() * (len[1] - len[0]), end - s);
      for (let k = 0; k < n; k++) {
        const cut = o.split && R() < o.split, parts = cut ? [[s, ln * (0.4 + R() * 0.2)], null] : [[s, ln]]; if (cut) parts[1] = [s + parts[0][1], ln - parts[0][1]];
        for (const [s0, l0] of parts) {
          if (R() < (o.miss || 0)) continue; const c = (k + 0.5) * sw - w / 2, x = ax + dx * (s0 + l0 / 2) - dz * c, z = az + dz * (s0 + l0 / 2) + dx * c; if (o.skip && o.skip(x, z)) continue;
          const y = height(x, z) + (o.y ?? 0.12) + (R() - 0.5) * 0.01, f = 0.86 + R() * 0.26, hw = (sw - gap) / 2, hl = (l0 - gap) / 2; if (hl < 0.05) continue;
          const g = slabGeo(hl, hw, R); { const uv = g.attributes.uv, ou = R(), ov = R(), q = g.attributes.color; for (let i = 0; i < uv.count; i++) { uv.setXY(i, uv.getX(i) + ou, uv.getY(i) + ov); q.setXYZ(i, q.getX(i) * f * T[0], q.getY(i) * f * T[1], q.getZ(i) * f * T[2]); } } g.rotateY(-(deg + (R() - 0.5) * 1.4) * Math.PI / 180); if (R() < 0.3) g.rotateX((R() - 0.5) * 0.02); g.translate(x, y, z); b.geo(mat, g, { cast: false });
        }
      }
      s += ln;
    }
  }
}
/** a floor of great slabs with grass between them, as it lies about the garden's tables (IMG_5140, 5141): within an outline, laid off a corner `at` along the way `deg`, each lu × lv, `gap` between; skip(x, z): not here. → the joints, [x, z] every 6 cm, for the grass */
export function field(b, o) {
  const R = rng(o.seed || 9), a = o.deg * Math.PI / 180, U = [Math.cos(a), Math.sin(a)], V = [-U[1], U[0]], mat = P.slab(), out = [], pt = (u, v) => [o.at[0] + U[0] * u + V[0] * v, o.at[1] + U[1] * u + V[1] * v], ok = (x, z) => inRing(o.poly, x, z) && !(o.skip && o.skip(x, z));
  for (let i = -14; i < 14; i++) for (let j = -14; j < 14; j++) { const [x, z] = pt((i + 0.5) * o.lu, (j + 0.5) * o.lv); if (ok(x, z)) { const f = (0.4 + R() * 0.12), g = slabGeo((o.lu - o.gap) / 2, (o.lv - o.gap) / 2, R), uv = g.attributes.uv, q = g.attributes.color, ou = R(), ov = R(); for (let k = 0; k < uv.count; k++) { uv.setXY(k, uv.getX(k) + ou, uv.getY(k) + ov); q.setXYZ(k, q.getX(k) * f * 0.8, q.getY(k) * f * 0.87, q.getZ(k) * f); } g.rotateY(-(o.deg + (R() - 0.5) * 1.6) * Math.PI / 180); g.translate(x, height(x, z) + 0.125 + (R() - 0.5) * 0.012, z); b.geo(mat, g, { cast: false }); }
    for (const [L, along] of [[o.lu, 1], [o.lv, 0]]) for (let s = 0; s < L; s += 0.06) { const q = (R() - 0.5) * o.gap * 0.8, [x, z] = along ? pt(i * o.lu + s, j * o.lv + q) : pt(i * o.lu + q, j * o.lv + s); if (ok(x, z)) out.push([x, z]); } }
  return out;
}
/** the floor a walker has at (x, z): the road's own surface, else the walk's */
const inRing = (r, x, z) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) if ((r[i][1] > z) !== (r[j][1] > z) && x < (r[j][0] - r[i][0]) * (z - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) c = !c; return c; };
export const within = inRing;
export const ROADS = [];                                                            // the outlines of the roads laid here ([ring, holes]), as they are laid
export function base(x, z) { for (const [r, hs] of ROADS) if (inRing(r, x, z) && !(hs || []).some(h => inRing(h, x, z))) return height(x, z); return height(x, z) + WALK; }

/** a flight of steps up (or down) the bank along a line, w wide, with its cheek walls */
export function steps(b, from, to, w, n) {
  const [x0, z0] = from, [x1, z1] = to, L = Math.hypot(x1 - x0, z1 - z0), deg = Math.atan2(z1 - z0, x1 - x0) * 180 / Math.PI, y0 = height(x0, z0) + WALK, y1 = height(x1, z1) + WALK, m = P.conc('#a9a497', 8, 3), t = L / n;
  b.frame(x0, z0, deg, () => { for (let i = 0; i < n; i++) b.box(m, i * t, y0 - 0.6, -w / 2, (i + 1) * t + 0.02, y0 + (y1 - y0) * (i + 1) / n, w / 2, { uv: [1.6, 1.6] }); for (const s of [-1, 1]) { b.slabWall(P.plaster('#cfccc4', 7, 1.6), s * (w / 2 + 0.1), L, y0, y1); b.solid(0, Math.min(y0, y1), s * (w / 2 + 0.1) - 0.1, L, Math.max(y0, y1) + 0.5, s * (w / 2 + 0.1) + 0.1); } b.floor(-0.05, -w / 2, L + 0.05, w / 2, y0, y1); });
}
