/* The whole road at once, seen from the side as the levels are: a small piece of every place it goes through, one after
   the other, and at the far end the palace, seven floors of it, with number 22 on top. */
import * as THREE from 'three';
import { layHill } from '../sim/compile.js';
import { landMat, hillMat, waterMat, landStrip, paint } from './mats.js';
import { Pile, place, rbox, turned, ball, egg, tube, rand, lerp, clamp } from './geo.js';
import { slab, hillMesh, mountain } from './land.js';
import { palm, poplar, grassOn, manyBy, farTree } from './flora.js';
import { pipeMesh, postBox } from './blocks.js';
import { makeFoe, itemMesh, flame } from './critters.js';
import { THEMES } from './themes.js';
import { piers, toadstools, terraces, stacks, cloudFloors, keep } from './places.js';

const PX = 124, FH = 3.5, fw = i => 18.5 - i * 1.75;
/** where every level stands */
export const SPOTS = [[0, 0], [9, 0], [18.2, 3.1], [27, 7.4], [35.5, 0], [43, 0], [51.5, 2.8], [60.5, 0], [69, 2.2], [78, 0], [88, 0], [96.5, 0], [105, 2.3], [112, 0]];
for (let i = 0; i < 7; i++) SPOTS.push([PX + (i % 2 ? 1 : -1) * (fw(i) / 2 - 2.0), i * FH + (i ? 0 : 0)]);
/** the hour at every level, for the sky above the map */
export const HOURS = ['coast', 'bay', 'ridge', 'cloud', 'valley', 'valley', 'caps', 'wood', 'terrace', 'terrace', 'road', 'pipes', 'stacks', 'hall1', 'hall1', 'hall1', 'hall4', 'hall4', 'hall5', 'hall6', 'hall7'];
/** the way from one spot to the next: u from 0 to 1 */
export function way(i, u) { const [x0, y0] = SPOTS[i], [x1, y1] = SPOTS[i + 1], flat = Math.abs(y1 - y0) < 0.2, up = i >= 14, k = flat ? 0 : up ? 1.1 : 0.7 + Math.abs(y1 - y0) * 0.16; return [lerp(x0, x1, u), lerp(y0, y1, flat ? u : u * u * (3 - 2 * u)) + Math.sin(Math.PI * u) * k + (flat && gap(i, u) ? Math.sin((u - gap(i, u)[0]) / (gap(i, u)[1] - gap(i, u)[0]) * Math.PI) * 1.3 : 0), flat && !gap(i, u)]; }
const GAPS = { 0: [0.3, 0.55], 4: [0.4, 0.72], 9: [0.44, 0.62], 10: [0.38, 0.6], 13: [0.2, 0.34] };
function gap(i, u) { const g = GAPS[i]; return g && u > g[0] && u < g[1] ? g : null; }

export function buildAtlas(S, o) {
  const T = THEMES, L = { n: 77, fluidY: -0.9, decos: [], rects: [], w: 150, top: 40 }, W = S.main = 146, G = [], solid = []; S.atlasFoes = [];
  const ground = (x0, x1, y, th, more) => { S.mesh(slab(x0, x1, y, -14, { rl: true, rr: true, r: 0.3, amp: 0.14, zf: 1.7, zb: -4, ...more }), landMat({ ...T[th].land, wet: -0.9 })); S.add(grassOn([[x0, x1, y, 3.4]], W, S.flora, { colors: T[th].tufts, seed: Math.round(x0 + 40), step: 0.26 })); for (let x = Math.floor(x0); x < x1; x++) solid[x + 60] = 1; G.push([x0, x1, y]); };
  const mt = (cx, h, l, r, th, z = -11, wood = 1.6) => { const g = mountain(cx, h, l, r, z, 6, Math.round(cx * 3 + h)), t = THEMES[th]; if (wood) S.add(manyBy(farTree(t.woods || 'round', ...(t.woodCol || ['#2f7a3d', '#a4d45c'])), S.flora.far ||= paint({ noise: [0.2, 0.2], rim: 0.25 }), g.trees(Math.round((r - l) * wood)), W, { cast: false })); S.mesh(g, hillMat({ ...(t.hill || t.plain), haze: 0.12 }), false); };
  const who = (k, x, y, dir = -1, more) => { const m = makeFoe(k), f = { id: S.atlasFoes.length, k, st: 'walk', t: 0, x, y, x0: x, dir, sp: 0.6, vx: 0, vy: 0, ground: true, hw: 0.4, h: 0.9, n: 0, plat: -1, ...more }; m.g.position.set(x, y, -1.6); m.g.scale.setScalar(0.8); S.add(m.g); S.atlasFoes.push([m, f]); };
  // 1 the coast
  ground(-34, 3.4, 0, 'coast'); mt(-7, 7, -17, 2, 'coast'); for (const [x, h] of [[-3.2, 4.6], [2.3, 3.6], [-9, 5]]) { const p = palm(h, Math.round(x * 3), S.flora); p.position.set(x, 0, -2.1); S.add(p); } who('pot', -1.9, 0);
  // 2 the jetties
  piers(S, L, [{ x0: 5.6, x1: 12.6, y1: 0 }]); mt(12, 7.5, 3.5, 20, 'bay', -13); mt(21, 11, 13, 29, 'ridge', -15); who('thorn', 11.4, 0);
  // 3 the summits
  { const h = layHill({ pts: [[13.6, -1.8], [15, 1.4], [16.6, 2.7], [18.2, 3.1], [19.8, 2.9], [21.2, 1.6], [22.4, -1.8]], x0: 13.6, x1: 22.4 }); S.mesh(hillMesh(h, 4), hillMat({ ...T.ridge.hill })); } who('wtort', 21.4, 4.1);
  // 4 up in the clouds
  cloudFloors(S, L, [{ x0: 24.2, x1: 30, y1: 7.4 }, { x0: 21.6, x1: 23, y1: 6.0 }, { x0: 31, x1: 32.4, y1: 5.2 }]); who('tortp', 28.7, 7.4);
  // 5 the valley, 6 the sign that says down
  ground(31.4, 38.4, 0, 'valley'); mt(33, 5.4, 26, 40, 'valley', -10); mt(42, 7.4, 34, 49, 'valley', -13); for (const [x, y, b] of [[32.2, 1.6, 0], [37.4, 1.0, 0]]) { const p = pipeMesh({ dir: 'u', x: x - 1, y: y * 1.4, base: b, col: 1, len: 2 }, S.bm); p.scale.setScalar(0.7); p.position.set(x, 0, -2.2); S.add(p); } who('helm', 36.6, 0);
  { ground(41, 45, 0, 'valley'); const p = new Pile(); p.add(place(turned([[0.08, 0], [0.07, 1.5]], 9, false), 0, 0, 0), '#6e4a2c', '#a87a48'); p.add(place(rbox(1.0, 0.8, 0.12, 0.05, 1), 0, 1.4, 0.05), '#a46f3e', '#e2b173'); for (const [a, w, h, y, r] of [[0, 0.12, 0.42, 1.45, 0], [-0.1, 0.12, 0.3, 1.27, 0.75], [0.1, 0.12, 0.3, 1.27, -0.75]]) p.add(place(rbox(w, h, 0.05, 0.02, 1), a, y, 0.13, 0, 0, r), '#fff4d8'); const s = p.build(S.bm.wood); s.position.set(44.2, 0, -1.7); S.add(s); }
  // 7 toadstools
  toadstools(S, L, [{ x0: 49, x1: 54, y1: 2.8 }, { x0: 46.4, x1: 48.4, y1: 1.4 }, { x0: 54.6, x1: 56.4, y1: 4.2 }]); who('crow', 53.2, 2.8, -1, { h: 1.6 });
  // 8 the wood
  ground(57, 64.6, 0, 'wood'); for (let i = 0; i < 10; i++) { const p = poplar(4 + (i * 7 % 4) * 0.5, i * 5, S.flora, { a: T.wood.tree[0], b: T.wood.tree[1] }); p.position.set(57.6 + i * 0.76, 0, -1.9 - (i * 5 % 3) * 0.9); S.add(p); }
  // 9 terraces
  terraces(S, L, T.terrace, [{ x0: 65.8, x1: 72.2, y1: 2.2 }, { x0: 70, x1: 74, y1: 0.7 }]); who('helm', 71, 2.2);
  // 10 the first keep, 11 the cannon road, 12 pipes
  ground(75, 82.4, 0, 'terrace'); { const k = keep(S, ['#8d7480', '#dcc4b8'], false); k.scale.setScalar(0.62); k.position.set(79.3, 0, -3.1); S.add(k); S.atlasFire = [77.5, 79.3, 81.1].map(x => { const f = flame(0.34); f.position.set(x, 0.15, -2.0); S.add(f); return f; }); }
  ground(84.2, 91.4, 0, 'road'); mt(88, 6.4, 80, 97, 'road', -12); who('crow', 90.2, 0, -1, { h: 1.6 }); { const p = new Pile(); p.add(rbox(0.95, 0.95, 0.95, 0.1, 2), '#8a5a30', '#d9a463'); p.add(place(turned([[0.3, -0.5], [0.42, -0.44], [0.4, 0.3], [0.5, 0.42], [0.5, 0.6], [0.36, 0.6], [0.34, 0.2]], 22, false), 0, 0.98, 0, 0, 0, Math.PI / 2), '#2a3348', '#5a6a8a'); const m = p.build(S.bm.enamel); m.position.set(85.4, 0.48, -1.9); S.add(m); }
  ground(93, 100.2, 0, 'pipes'); [[93.9, 1.5, 0], [95.1, 2.7, 1], [97.9, 1.1, 2], [99.2, 2.1, 0]].forEach(([x, y, c]) => { const p = pipeMesh({ dir: 'u', x: 0, y: y * 1.5, base: 0, col: c, len: 2 }, S.bm); p.scale.setScalar(0.66); p.position.set(x, 0, -2.2); S.add(p); });
  // 13 stacks, 14 the second keep
  stacks(S, L, { ...T.stacks, few: 1 }, [{ x0: 102.8, x1: 107.2, y1: 2.3 }, { x0: 101, x1: 102.2, y1: 0.9 }, { x0: 107.9, x1: 109, y1: 1.2 }]); who('wtortp', 107, 4.6);
  ground(110, 146, 0, 'iron', { zb: -9 }); { const k = keep(S, ['#4f6478', '#a8bcc4'], false); k.scale.setScalar(0.46); k.position.set(112.4, 0, -4.2); S.add(k); }
  palace(S, o);
  { const strip = landStrip(W, x => solid[Math.floor(x) + 60]), g = new THREE.PlaneGeometry(W + 900, 520); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, waterMat({ deep: '#14639a', shoal: '#4cc0c4', foam: '#ffffff', back: -4, front: 1.7 }, strip)); m.position.set(W / 2, -0.9, -224); m.frustumCulled = false; S.add(m); }
  marks(S, o);
}
function palace(S, o) {
  const wall = paint({ noise: [0.1, 0.16], rim: 0.35 }), gilt = paint({ gloss: 0.4, metal: 0.3, env: 0.8, noise: [0.4, 0.15], rim: 0.4 }), P = new Pile(), Q = new Pile(), D = new Pile(), Lit = new Pile(), R = new Pile(), tone = ['#8c9cc8', '#c0808c', '#6fa4a4', '#8fae84', '#a498cc', '#b08a9c', '#e6cf9c'], q = rand(8);
  for (let i = 0; i < 7; i++) {
    const w = fw(i), y = i * FH, top = i === 6, c = new THREE.Color(tone[i]), a = '#' + c.clone().multiplyScalar(0.82).getHexString(), b = '#' + c.clone().lerp(new THREE.Color('#ffffff'), 0.22).getHexString(); P.add(place(rbox(w, FH - 0.05, 4.4, 0.08, 1), PX, y + FH / 2, -4.6), a, b); Q.add(place(rbox(w + 0.4, 0.24, 4.8, 0.07, 1), PX, y + FH - 0.1, -4.6), '#b07a2c', '#ffe09a'); for (const s of [-1, 1]) { P.add(place(turned([[0.5, 0], [0.42, 0.3], [0.36, 0.5], [0.34, FH - 0.7], [0.44, FH - 0.4], [0.46, FH - 0.1]], 16), PX + s * (w / 2 - 0.05), y, -2.5), '#c9b89c', '#fff4dc'); }
    if (i) { P.add(place(rbox(w * 0.98, 0.28, 2.7, 0.08, 1), PX, y - 0.14, -1.0), '#c9b89c', '#fff4dc'); Q.add(place(rbox(w * 0.98 + 0.1, 0.1, 0.1, 0.03, 1), PX, y - 0.05, 0.36), '#b07a2c', '#ffe09a'); for (let x = -w / 2 + 0.6; x <= w / 2 - 0.5; x += 1.7) P.add(place(rbox(0.22, 0.5, 1.8, 0.06, 1), PX + x, y - 0.48, -1.5, 0.35), '#a8947c', '#e6d6b8'); }
    const n = Math.floor(w / 2.1), sx = SPOTS[14 + i][0]; for (let k = 0; k < n; k++) { const x = PX + (k - (n - 1) / 2) * 2.1; if (Math.abs(x - sx) < 1.0) continue; const s = new THREE.Shape(), r = 0.42; s.moveTo(-r, 0); s.lineTo(r, 0); s.lineTo(r, 1.05); s.absarc(0, 1.05, r, 0, Math.PI); s.closePath(); const on = q() < 0.62; (on ? Lit : D).add(place(new THREE.ShapeGeometry(s, 12), x, y + 0.85, -2.37), on ? (i > 4 ? '#ffd98a' : '#ffc46a') : '#1c2748'); P.add(place(new THREE.TorusGeometry(0.46, 0.06, 6, 16, Math.PI), x, y + 1.9, -2.36), '#c9b89c', '#fff4dc'); P.add(place(rbox(1.12, 0.12, 0.3, 0.04, 1), x, y + 0.8, -2.3), '#c9b89c', '#fff4dc'); Q.add(place(rbox(0.04, 1.4, 0.03, 0.01, 1), x, y + 1.55, -2.35), '#8a6a3a', '#c9a272'); }
    { const s = new THREE.Shape(), r = 0.55; s.moveTo(-r, 0); s.lineTo(r, 0); s.lineTo(r, 1.5); s.absarc(0, 1.5, r, 0, Math.PI); s.closePath(); D.add(place(new THREE.ShapeGeometry(s, 14), sx, y + 0.02, -2.36), '#120d1c'); P.add(place(new THREE.TorusGeometry(0.62, 0.1, 8, 20, Math.PI), sx, y + 1.5, -2.34), '#c9b89c', '#fff4dc'); for (const d of [-1, 1]) P.add(place(rbox(0.2, 1.5, 0.2, 0.05, 1), sx + d * 0.62, y + 0.75, -2.34), '#c9b89c', '#fff4dc'); } void top;
  }
  const y = 7 * FH, cone = (x, yy, r, h, z = -4.6) => { P.add(place(turned([[r * 0.8, 0], [r * 0.74, 1.8], [r * 0.92, 2.1], [r * 0.92, 2.4]], 20, false), x, yy, z), '#c9b89c', '#fff4dc'); R.add(place(turned([[r * 1.06, 0], [r * 0.6, h * 0.36], [r * 0.24, h * 0.72], [0, h]], 24), x, yy + 2.35, z), '#2f6f86', '#7cc8c8'); Q.add(place(turned([[0.05, 0], [0.03, 0.8], [0, 0.9]], 8), x, yy + 2.3 + h, z), '#ffdf92'); }; cone(PX, y, 1.9, 4.6); cone(PX - 2.7, y - 0.2, 1.0, 2.8); cone(PX + 2.7, y - 0.2, 1.0, 2.8); for (const s of [-1, 1]) { cone(PX + s * (fw(0) / 2 + 0.5), 2 * FH - 1, 1.35, 3.6, -5.4); P.add(place(turned([[1.2, 0], [1.05, 6]], 20, false), PX + s * (fw(0) / 2 + 0.5), 0, -5.4), '#a8947c', '#e6d6b8'); cone(PX + s * (fw(3) / 2 + 0.4), 5 * FH - 1.4, 0.95, 2.8, -5.2); P.add(place(turned([[0.85, 0], [0.75, 5.2]], 18, false), PX + s * (fw(3) / 2 + 0.4), 3 * FH, -5.2), '#a8947c', '#e6d6b8'); }
  S.add(P.build(wall)); S.add(Q.build(gilt)); S.add(R.build(paint({ gloss: 0.4, env: 0.8, noise: [0.4, 0.2], rim: 0.5 }))); const flat = c => new THREE.MeshBasicMaterial({ vertexColors: true, fog: true, color: c }); S.add(new THREE.Mesh(D.geo(), flat('#ffffff'))); if (!Lit.empty) S.add(new THREE.Mesh(Lit.geo(), flat(new THREE.Color(1.5, 1.35, 1.1)))); void o;
}
/** the numbers, the letters found, and the dotted line of the way */
function marks(S, o) {
  const dots = [], late = []; S.atlasMarks = SPOTS.map(([x, y], i) => {
    const g = new THREE.Group(), open = i <= o.open, p = new Pile(); p.add(place(turned([[0.86, 0], [0.9, 0.05], [0.86, 0.12], [0.66, 0.14], [0, 0.14]], 30), 0, 0.0, 0), o.done[i] ? '#b8332e' : open ? '#d99a2c' : '#5a6480', o.done[i] ? '#f07a62' : open ? '#ffe08a' : '#a0abc6'); g.add(p.build(S.bm.enamel)); const b = postBox(i + 1, S.bm); b.scale.setScalar(0.74); b.position.set(0, i >= 14 ? 2.75 : 2.55, i >= 14 ? -0.9 : -1.1); g.add(b); const q = new Pile(); q.add(place(turned([[0.1, 0], [0.07, 0.15], [0.06, 2.1]], 10), 0, 0, i >= 14 ? -0.9 : -1.1), '#6e4a2c', '#c99a5e'); g.add(q.build(S.bm.wood)); if (!open) b.traverse(m => { if (m.isMesh) { m.material = m.material.map ? m.material : S.dull ||= paint({ gloss: 0.6, color: '#8a94b0', noise: [0.4, 0.1] }); } });
    for (let k = 0; k < 3; k++) if (o.letters[i] >> k & 1) { const l = itemMesh('letter'); l.scale.setScalar(0.52); l.position.set((k - 1) * 0.55, (i >= 14 ? 2.75 : 2.55) + 0.78, i >= 14 ? -0.75 : -0.95); g.add(l); } g.position.set(x, y, 0); S.add(g); return { g, b };
  });
  for (let i = 0; i < SPOTS.length - 1; i++) { const n = Math.max(7, Math.round(Math.hypot(SPOTS[i + 1][0] - SPOTS[i][0], SPOTS[i + 1][1] - SPOTS[i][1]) / 0.75)); for (let k = 0; k < n; k++) { const u = (k + 0.5) / n; if (Math.min(u, 1 - u) * n < 1.3) continue; const [x, y] = way(i, u); (i < o.open ? dots : late).push({ x, y: y + 0.13, z: 0.1, s: 1 }); } }
  const add = (l, c, glow) => { if (l.length) S.add(manyBy(g2(), paint({ noise: [1, 0], rim: 0.2, color: c, glow: glow || 0, power: 0.35, key: 'dots' + c }), l, 150)); }; add(dots, '#fffbe8', '#ffe9a8'); add(late, '#8f9cc0');
}
const g2 = () => { const p = new Pile(); p.add(egg(0.15, 0.06, 0.15, 12, 8), '#ffffff'); return p.geo(); };
export { ball, tube, clamp };
