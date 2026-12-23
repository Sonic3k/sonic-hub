/* The Pyramid and its garden, over the way from the office: a square pyramid 21 m to a side and 14.3 m high. Two faces are
   white, pierced by small round holes along vines, a glass bay standing out of each; two are dark glass in a lattice of
   black bars. Before the north-north-east face the letters of its name, a round bed with a lantern, a path of slabs;
   before the east-south-east one a terrace, its door, the garden with black woven chairs, small pyramids of concrete and
   the low white wall where the dog lay.

   All of it is measured off four pictures of his of 5/3/2021 (solved together: README "cebu: what it rests on") and the
   aerials of 9/1/2021; the holes are traced off two of them. GUESSED: the south-south-west face (built as the
   north-north-east one, whose twin it is in the aerials), the inside past what shows through the glass, how the tables
   stood on other days.
   The frame of a face k (0 NNE, 1 ESE, 2 SSW, 3 WNW): x along its foot from its middle, −z out of it, y up. */
import * as THREE from 'three';
import { oldWall } from './oldwall.js';
import { rng } from '../../../engine/tex.js';
import { paint, tone, swarm, spread, thing } from './kit.js';
import { fan } from './planting.js';
import { wild } from './trees.js';
import { P } from './mat.js';
import * as T from './things.js';
import { blob } from './blob.js';
import { bent } from './things.js';
import { height, WALK } from './lay.js';
import { row } from './goods.js';
import VINES from './vines.json';

const once = (() => { const c = new Map(); return (k, f) => { let v = c.get(k); if (!v) c.set(k, v = f()); return v; }; })();
const C = [-46.4, -51.8], DEG = 27.65, B = 10.57, H = 14.34, G = 0.12;               // middle, turn, half its foot at y 0, height, the garden's level
const SL = Math.hypot(B, H), CO = B / SL, SI = H / SL;                                // the slope: its length, cos and sin of its lean
const inset = y => -B * (1 - y / H);                                                // z of a face at height y
const side = (b, k, fn) => b.frame(C[0], C[1], DEG + 90 * k, fn);
/** works on a face laid flat: x across, y up the slope, −z out of it (0 on the face) */
const onFace = (b, fn) => { const m = new THREE.Matrix4().makeRotationX(Math.atan2(B, H)); m.setPosition(0, 0, -B); b.pushM(m); fn(); b.pop(); };
const half = t => B * (1 - t / SL);                                                 // half the face's width t up its slope

export function pyramid(b, env, walk) {
  const wht = P.plaster('#eceef3', 4, 0.55), rim = paint('#eef0f3', 'satin'), blk = paint('#131417', 'satin'), alu = paint('#a3a9ae', 'metal'), smoke = P.smoke(), violet = env.led('#7a35ff', 2.8), bars = paint('#454450', 'satin'), hotA = env.lamp('#f2a24c', 2.4, 0.92, 0.6), hotB = env.hole;
  const uv = [5, 5], topT = 2.6 / SI, TH = 0.3;
  for (const k of [0, 2]) side(b, k, () => {
    const shop = k === 0, xl = -6.54, xr = 5.6, xL = -8.35, xR = 7.35, w0 = -2.45, w1 = 2.88, y0 = 5.59, y1 = 8.06, t0 = y0 / SI, t1 = 8.42 / SI;   // the shop's mouth (top edge, foot), the bay's sides, its foot and head
    /* the white shell, its mouth and the hole behind the bay cut out; its thickness at the edges */
    onFace(b, () => {
      const zf = 0, foot = 0.1 / SI, out = shop ? [[half(foot), foot, zf], [xR, foot, zf], [xr, topT, zf], [xl, topT, zf], [xL, foot, zf], [-half(foot), foot, zf], [0, SL, zf]] : [[half(foot), foot, zf], [-half(foot), foot, zf], [0, SL, zf]];
      b.face(wht, out, { uv, holes: [[[w0, t0, zf], [w1, t0, zf], [w1, t1, zf], [w0, t1, zf]]] });
      if (shop) b.box(wht, xl, topT, 0.005, xr, topT + 0.02, TH, { uv });
      /* the holes along their vines */
      const D = new THREE.CircleGeometry(0.062, 9), R = rng(3 + k); D.rotateY(Math.PI); const rimG = new THREE.RingGeometry(0.058, 0.076, 10); rimG.rotateY(Math.PI);
      for (const [li, l] of VINES.lines.entries()) {
        const pts = Array.from({ length: l.length / 2 }, (_, i) => new THREE.Vector3((k ? -1 : 1) * l[2 * i] / 100, l[2 * i + 1] / 100, 0)), c = new THREE.CatmullRomCurve3(pts), n = Math.max(2, Math.round(c.getLength() / 0.228)), hot = R() < 0.42;
        c.getSpacedPoints(n).forEach(p => { if (Math.abs(p.x) > half(p.y) - 0.12 || (shop && p.y < topT + 0.12 && p.x > xL - 0.1 && p.x < xR + 0.1)) return; b.put((hot ? R() < 0.8 : R() < 0.12) ? hotA : hotB, D, p.x, p.y, -0.004, 0, 1, { cast: false }); b.put(paint('#b9bcc2'), rimG, p.x, p.y, -0.003, 0, 1, { cast: false }); });
      }
    });
    /* the bay: upright glass in a silver frame, a glass roof back to the slope, a black table and chairs behind it */
    const zg = inset(y0), zb = inset(8.42), n = 4, w = (w1 - w0) / n, g = env.glass; b.quad(g, '-z', (w0 + w1) / 2, (y0 + y1) / 2, zg, w1 - w0, y1 - y0, { cast: false }); for (let i = 0; i < n; i++) for (const [a, c] of [[y0, y0 + 1.25], [y0 + 1.25, y1]]) b.quad(P.film(['#c9c4b6', '#b9b8b2', '#d3ccba', '#a9adb0'][(i * 3 + (a > y0 ? 1 : 0)) % 4], 0.62), '-z', w0 + (i + 0.5) * w, (a + c) / 2, zg + 0.012, w - 0.05, c - a - 0.03, { cast: false });
    b.face(g, [[w1, y1, zg], [w0, y1, zg], [w0, 8.42, zb], [w1, 8.42, zb]], { cast: false }); for (const x of [w0, w1]) { b.face(g, x === w0 ? [[x, y0, zg], [x, y1, zg], [x, 8.42, zb]] : [[x, y0, zg], [x, 8.42, zb], [x, y1, zg]], { cast: false }); b.bar(alu, x, y0, zg, x, y1, zg, 0.06); b.bar(alu, x, y1, zg, x, 8.42, zb, 0.06); b.bar(alu, x, y0, zg, x, 8.42, zb, 0.05); }
    for (let i = 1; i < n; i++) { const x = w0 + i * w; b.bar(alu, x, y0, zg, x, y1, zg, 0.05); b.bar(alu, x, y1, zg, x, 8.42, zb, 0.05); } for (const y of [y0, y1]) b.bar(alu, w0, y, zg, w1, y, zg, 0.07); b.bar(alu, w0, 8.42, zb, w1, 8.42, zb, 0.06); const xo = shop ? w0 : w1 - w; b.bar(alu, xo, y0 + 1.25, zg - 0.01, xo + w, y0 + 1.25, zg - 0.01, 0.07);
    b.box(paint('#8d8a84'), -5.4, 5.3, zg, 5.4, 5.55, 2.5);                                                                                                              // the upper floor it opens on
    { const zi = 1.6, hw = Math.min(4.9, half(9.6 / SI) - 0.4), y9 = 9.3, wl = P.plaster('#d9d2c6', 28, 0.4), dm = paint('#8b8378'); b.quad(dm, '-z', 0, (5.55 + y9) / 2, zi, 2 * hw, y9 - 5.55, { cast: false }); b.quad(paint('#b9b2a6'), '-y', 0, y9 - 0.35, (inset(y9) + zi) / 2, 2 * hw, zi - inset(y9), { cast: false }); for (const s of [-1, 1]) b.face(wl, s < 0 ? [[-hw, 5.55, inset(5.55)], [-hw, 5.55, zi], [-hw, y9, zi], [-hw, y9, inset(y9)]] : [[hw, 5.55, zi], [hw, 5.55, inset(5.55)], [hw, y9, inset(y9)], [hw, y9, zi]], { uv: [2, 2], cast: false }); for (const x of [-2.6, 0.4, 3]) b.box(paint('#cfc7ba'), x, 5.55, zi - 0.03, x + 0.12, y9 - 0.35, zi, { cast: false }); }
    b.rounded(blk, -1.7, 6.24, zg + 1, 1.5, 6.3, zg + 1.9, 0.01, 1); for (const x of [-1.4, -0.7, 0.05, 0.8, 1.3]) for (const q of T.rattanChair()) b.put(q.mat, q.geo, x, 5.55, zg + 0.62, 180); for (const x of [-1.5, 1.3]) b.box(blk, x - 0.03, 5.55, zg + 1.4, x + 0.03, 6.24, zg + 1.46); for (const q of T.rattanChair()) b.put(q.mat, q.geo, w1 - 0.6, 5.55, zg + 0.9, 70);
    for (const x of [-1.6, -0.2, 1.6]) { b.cyl(blk, x, 7.2, zg + 1.6, 0.008, 1.4, { seg: 5 }); b.sphere(env.lamp('#ffcf8a', 3.2, 1, 2), x, 7.16, zg + 1.6, 0.05, { seg: 8 }); b.lamp(x, 7.1, zg + 1.6, '#ffc67c', 2.2, 0); }
    if (shop) shopFront(b, env, { xl, xr, xL, xR, wht, uv });
  });
  for (const k of [1, 3]) side(b, k, () => {
    const door = k === 1, dw = 2.06, dt = 5.53 / SI, bw = 0.92;                                                                                                                 // the door's half width, its head up the slope; the white border along the arrises
    onFace(b, () => {
      const foot = 0.12 / SI, ht = t => half(t) - bw, tt = SL - bw * SL / B, hole = door ? [[-dw, foot, 0], [dw, foot, 0]] : null, outer = door ? [[ht(foot), foot, 0.05], [dw, foot, 0.05], [dw, dt, 0.05], [-dw, dt, 0.05], [-dw, foot, 0.05], [-ht(foot), foot, 0.05], [0, tt, 0.05]] : [[ht(foot), foot, 0.05], [-ht(foot), foot, 0.05], [0, tt, 0.05]];
      b.face(smoke, outer, { cast: false }); for (const s of [-1, 1]) { const q = [[s * half(foot), foot, -0.02], [s * ht(foot), foot, -0.02], [0, tt, -0.02], [0, SL, -0.02]]; b.face(rim, s > 0 ? q : q.slice().reverse(), {}); b.bar(rim, s * ht(foot), foot, 0.02, 0, tt, 0.02, 0.09); }
      /* the lattice */
      const inside = (x, t) => t > foot && Math.abs(x) < ht(t) - 0.04 && !(door && Math.abs(x) < dw + 0.19 && t < dt + 0.19), slope = 1.32; for (const s of [-1, 1]) for (let c = -34; c < 34; c += 1.62) { let from = null; for (let i = 0; i <= 260; i++) { const t = foot + i * 0.068, x = s * (t - c) / slope, on = inside(x, t); if (on && !from) from = [x, t]; if (!on && from) { const t1 = t - 0.068, x1 = s * (t1 - c) / slope; if (t1 - from[1] > 0.12) b.bar(bars, from[0], from[1], 0.02, x1, t1, 0.02, 0.042, { t2: 0.08 }); from = null; } } }
      b.box(blk, -ht(foot), foot - 0.02, -0.03, ht(foot), foot + 0.1, 0.1);
      if (door) { for (const s of [-1, 1]) b.box(rim, s * dw - 0.17, foot, -0.24, s * dw + 0.17, dt + 0.17, 0.12); b.box(rim, -dw - 0.17, dt - 0.17, -0.24, dw + 0.17, dt + 0.17, 0.12); }
    });
    if (door) {                                                                                                                                                      // the way in: the sloping cut, its upright wall of dark glass with crossed bars, the double door
      const zd = inset(5.53) + 0.02, y = 0.8; for (const s of [-1, 1]) b.face(smoke, s > 0 ? [[dw, y, inset(y)], [dw, 5.53, zd], [dw, y, zd]] : [[-dw, y, inset(y)], [-dw, y, zd], [-dw, 5.53, zd]], { cast: false }); b.quad(smoke, '-z', 0, (y + 5.5) / 2, zd, 2 * dw, 5.5 - y, { cast: false });
      for (const s of [-1, 1]) { b.bar(blk, s * dw, y, zd, -s * dw * 0.1, 5.5, zd, 0.07); b.bar(blk, s * dw * 0.98, 3.2, zd, s * dw * 0.4, y, zd, 0.07); b.box(blk, s * dw - 0.04, y, zd - 0.04, s * dw + 0.04, 5.5, zd + 0.04); } b.box(blk, -1.05, y, zd - 0.05, -0.98, 3.1, zd + 0.05); b.box(blk, 0.98, y, zd - 0.05, 1.05, 3.1, zd + 0.05); b.box(blk, -0.03, y, zd - 0.05, 0.03, 3.1, zd + 0.05); b.box(blk, -1.05, 3.05, zd - 0.05, 1.05, 3.12, zd + 0.05); for (const s of [-1, 1]) b.cyl(alu, s * 0.12, 1.5, zd - 0.09, 0.014, 0.8, { seg: 8 }); b.solid(-dw, 0, zd - 0.06, dw, 5, zd + 0.06);
      b.box(paint('#4b4137'), -dw, 0.7, inset(0.8), dw, y, zd); for (const [x, q] of [[-0.2, 'WELCOME'], [0.5, 'MASK']]) b.sign(env.sheet, env.sheet.board('pyr ' + q, 150, 200, '#f3f2ed', [[q, 26, '#8a2a30', '900', 0.2], ['7 AM – 12 MN', 18, '#33363a', 'bold', 0.5], ['ALL DAY', 18, '#33363a', 'bold', 0.65]]), x, 2.2, zd - 0.03, 0.24, 0.32);
    }
  });
  /* inside: the lower floor, the stair, the bar, the bulbs hanging from the dark; the arrises' violet light */
  side(b, 1, () => {
    b.box(P.boards('#5a4030', 6), -9.3, 0.5, -9.4, 9.3, 0.8, 5.2, { uv: [2.4, 1.2], cast: false }); { const w = y => B * (1 - y / H) - 0.45, q = [[-w(0.8), 0.8, 5.1], [w(0.8), 0.8, 5.1], [w(5.3), 5.3, 5.1], [-w(5.3), 5.3, 5.1]]; b.face(paint('#2a2320'), q, {}); b.face(paint('#2a2320'), q.slice().reverse(), {}); } b.quad(paint('#3a332e'), '-y', 0, 5.29, 0, 13, 9);
    b.rounded(P.boards('#3b2a20', 5), -4.6, 0.8, 1.4, 1.4, 1.9, 2.1, 0.02, 1, { uv: [2, 1.2] }); b.box(paint('#14110f', 'gloss'), -4.7, 1.9, 1.3, 1.5, 1.95, 2.2); for (const y of [2.2, 2.75, 3.3]) { b.box(paint('#6b4a30', 'satin'), -4.4, y, 4.6, 1.2, y + 0.04, 4.95); const R = rng(Math.round(y * 10)); row(b, -4.3, 1.1, y + 0.04, 4.65, 'bottle', R, { h: 0.4, drink: true }); } b.box(env.lamp('#ffb866', 1.4, 0.9, 1.0), -4.4, 3.8, 4.7, 1.2, 3.86, 4.94);
    for (let i = 0; i < 15; i++) b.box(paint('#8f8a80'), 3.2 + i * 0.28, 0.8 + i * 0.3, 1.6, 3.5 + i * 0.28, 1.1 + i * 0.3, 2.9); b.bar(blk, 3.2, 1.8, 1.6, 7.3, 6.2, 1.6, 0.04); for (let i = 0; i < 15; i += 2) b.bar(blk, 3.3 + i * 0.28, 1.1 + i * 0.3, 1.6, 3.3 + i * 0.28, 1.9 + i * 0.3, 1.6, 0.02);
    const R = rng(9), glow = env.lamp('#ffc679', 3.4, 1, 2.2); for (let i = 0; i < 46; i++) { const x = (R() - 0.5) * 11, z = -5.4 + R() * 7, y = 2.9 + R() * 2; if (Math.abs(x) > B * (1 - y / H) - 1.2 || z < inset(y) + 0.8 || (Math.abs(x) < 2.3 && z < -6)) continue; b.cyl(blk, x, y + 0.05, z, 0.005, Math.max(0.3, 5.3 - y), { seg: 4 }); b.sphere(glow, x, y, z, 0.05, { seg: 8 }); if (i % 3 === 0) b.lamp(x, y, z, '#ffbd6e', 2.6, 0); }
    for (const [x, z] of [[-6, -4.6], [-4, -5.2], [5.6, -4.4], [4, -3], [-6.4, -2], [6.4, -1.4]]) { for (const q of T.rattanTable()) b.put(q.mat, q.geo, x, 0.8, z); for (const [dx, dz, r] of [[0, -0.7, 180], [0, 0.7, 0], [0.75, 0, 270], [-0.75, 0, 90]]) for (const q of T.rattanChair()) b.put(q.mat, q.geo, x + dx, 0.8, z + dz, r); }
    b.box(paint('#a83a34', 'cloth'), -5.6, 2.2, 4.9, -4.8, 4.4, 4.98); for (const s of [-1, 1]) for (const t of [0, 1]) b.bar(violet, s * B * 0.995, 0.15, t ? B * 0.995 : -B * 0.995, 0, H + 0.03, 0, 0.06);
  });
  /* what stops him: the four faces' feet (cut open before the shop and the door) */
  side(b, 0, () => { b.solid(-B, 0, -B + 0.9, -8.35, 3, -B + 1.6); b.solid(7.35, 0, -B + 0.9, B, 3, -B + 1.6); b.solid(-B, 0, B - 1.6, B, 3, B - 0.4); });
  side(b, 1, () => { b.solid(-B, 0.5, -B + 0.7, -2.1, 3, -B + 1.4); b.solid(2.1, 0.5, -B + 0.7, B, 3, -B + 1.4); b.solid(-B, 0, B - 1.6, B, 3, B - 0.4); });
}
/** the shop under the north-north-east face: glass between black bars; from its left as one looks in: shelves of snacks, a pink banner, the double door with its notices, the stair, the milk-tea counter's dark-red banner, pink again */
function shopFront(b, env, { xl, xr, xL, xR, wht, uv }) {
  const S = env.sheet, blk = paint('#141518', 'satin'), zg = inset(2.6) + 0.05, y0 = G, R = rng(21), hot = env.lamp('#f2a24c', 2.2, 0.92, 0.5);
  for (const [xt, xb, s] of [[xl, xL, -1], [xr, xR, 1]]) { const p = [[xt, 2.6, inset(2.6)], [xb, 0.1, inset(0.1)], [xt, 0.1, zg]]; b.face(wht, s < 0 ? p : [p[0], p[2], p[1]], { uv }); const ring = Array.from({ length: 11 }, (_, i) => { const a = 0.4 + i / 10 * 3.9; return [0.45 + 0.2 * Math.cos(a), 0.36 + 0.3 * Math.sin(a)]; }); for (const [q, h] of ring) { const x = xt + (xb - xt) * q * (1 - h * 0.6), z = zg + (inset(0.1) - zg) * q * (1 - h * 0.6), y = 0.2 + h * 1.9; b.sphere(hot, x, y, z, 0.055, { seg: 8 }); } }
  const at = d => xr - d, bars = [0.05, 0.27, 1.49, 2.66, 3.91, 5.04, 6.01, 6.92, 8.03, 9.24, 10.41, 12.1]; for (const d of bars) b.box(blk, at(d) - 0.035, y0, zg - 0.05, at(d) + 0.035, 2.6, zg + 0.05); b.box(blk, xl, 2.5, zg - 0.05, xr, 2.6, zg + 0.05); b.box(blk, xl, y0, zg - 0.05, xr, y0 + 0.08, zg + 0.05); b.quad(env.glass, '-z', (xl + xr) / 2, (y0 + 2.55) / 2, zg, xr - xl, 2.45, { cast: false }); b.solid(at(5), 0, zg - 0.07, xr, 2.6, zg + 0.07); b.solid(xl, 0, zg - 0.07, at(6.95), 2.6, zg + 0.07); b.solid(at(6), 0, zg - 0.05, at(5), 2.6, zg + 0.05);
  const ban = (key, bg, lines, d0, d1) => b.sign(S, S.board('ban ' + key, 230, 460, bg, lines, { more: (g, w, h) => { g.globalAlpha = 0.16; g.fillStyle = '#fff'; for (let i = 0; i < 40; i++) { g.beginPath(); g.arc((i * 73) % w, (i * 131) % h, 2 + i % 5, 0, 7); g.fill(); } g.globalAlpha = 1; } }), (at(d0) + at(d1)) / 2, (y0 + 2.5) / 2 + 0.03, zg + 0.03, Math.abs(d1 - d0) - 0.06, 2.36);
  ban('oppa', '#b23a5e', [["OPPA'S", 46, '#f3d9b8', '900', 0.3], ['KITCHEN', 46, '#f3d9b8', '900', 0.42]], 3.91, 5.04); ban('bear', '#7b2230', [["D'BEAR", 48, '#f0dfc0', '900', 0.28], ['TEA-TEE', 34, '#f0dfc0', 'bold', 0.38], ['MILK TEA', 26, '#d9b27a', 'bold', 0.62]], 9.24, 10.41); ban('oppa', '#b23a5e', [], 10.41, 12.05);
  for (const [d, y, k] of [[5.3, 1.62, 0], [5.72, 1.75, 1], [6.2, 1.66, 2], [6.55, 1.4, 3], [5.35, 1.2, 4], [7.3, 1.6, 5]]) b.sign(S, S.board('nt' + k, 120, 150, k % 2 ? '#f5f5f1' : '#e9ecf4', [[['NO MASK', 'OPEN', 'NOTICE', 'WIFI', 'HOURS', 'MENU'][k], 20, k % 2 ? '#b02a2a' : '#2a4f9a', '900', 0.2]], { more: (g, w, h) => { g.fillStyle = '#7b7f84'; for (let i = 0; i < 7; i++) g.fillRect(14, h * 0.34 + i * 13, w - 28 - (i * 31 % 44), 4); } }), at(d), y, zg - 0.03, 0.22, 0.28);
  /* inside: snacks on steel shelves, the warm wall, a stair of pale steps, the counter */
  b.box(P.shopTile(), xl, 0, zg, xr, y0 + 0.004, -4.6, { uv: [1.2, 1.2] }); b.box(paint('#d9b98a'), xl, y0, -4.7, xr, 2.75, -4.6); b.quad(paint('#cfc4b2'), '-y', (xl + xr) / 2, 2.62, (zg - 4.6) / 2, xr - xl, -4.6 - zg); b.floor(xl, zg - 1.9, xr, -4.7, y0); b.open(xL + 0.3, -B, xR - 0.3, -4.9);
  for (const [a, c] of [[1.6, 3.8]]) for (const y of [0.35, 0.75, 1.15, 1.55, 1.95]) { b.box(paint('#d9dbd9', 'satin'), at(c), y0 + y - 0.02, zg + 0.35, at(a), y0 + y, zg + 0.75); row(b, at(c) + 0.03, at(a) - 0.03, y0 + y, zg + 0.38, y > 1 ? 'bag' : 'mix', R, { h: 0.36 }); } b.solid(at(3.85), 0, zg + 0.3, at(1.5), 2, zg + 0.8);
  for (let i = 0; i < 9; i++) b.box(paint('#e5ddcc'), at(9) + i * 0.24, y0 + i * 0.27, -5.6, at(9) + 0.26 + i * 0.24, y0 + 0.06 + i * 0.27, -4.7); b.bar(paint('#e9e4d8', 'satin'), at(9), 1.1, -5.6, at(6.9), 3, -5.6, 0.05); b.solid(at(9), 0, -5.65, at(6.6), 2, -4.6);
  b.rounded(P.boards('#8a5f3c', 5), at(11.6), y0, -6.6, at(9.3), y0 + 1.05, -6.0, 0.02, 1, { uv: [1.6, 1.2], solid: true }); b.box(paint('#efe9dc', 'gloss'), at(11.7), y0 + 1.05, -6.7, at(9.2), y0 + 1.09, -5.95); const cups = ['#c79a6b', '#e3d2b4', '#8a4a2c', '#d9b5c0', '#cfd98a']; for (let i = 0; i < 6; i++) for (const q of T.teaCup(cups[i % 5], ['#d9483b', '#3a8f4a', '#2f6fb0'][i % 3], 'p' + i % 5)) b.put(q.mat, q.geo, at(11.4) + i * 0.3, y0 + 1.09, -6.5, i * 50, 1.1);
  b.box(paint('#6b4a30', 'satin'), at(11.8), 1.9, -4.95, at(9.2), 1.94, -4.7); for (let i = 0; i < 8; i++) b.cyl(paint(['#c9a26a', '#5a3a22', '#e7dcc6', '#8a9a4a'][i % 4], 'gloss'), at(11.6) + i * 0.29, 1.94, -4.82, 0.07, 0.2, { seg: 10 });
  const glow = env.lamp('#ffd08a', 3, 1, 2); for (const d of [0.9, 2.2, 3.3, 5.5, 7.4, 8.6, 10, 11.4]) { b.cyl(glow, at(d), 2.6, zg + 0.9, 0.06, 0.012, { seg: 10 }); b.lamp(at(d), 2.55, zg + 0.9, '#ffc67c', 1.7, 1); } for (const d of [6.6, 8.2]) { b.cyl(blk, at(d), 2.15, -6.2, 0.006, 0.45, { seg: 5 }); b.sphere(glow, at(d), 2.12, -6.2, 0.055, { seg: 8 }); }
}

/* ── before it: the letters of its name, the round bed, the umbrellas ── */
export function front(b, env, parent, walk) {
  const wp = P.plaster('#eceef0', 9, 0.8); side(b, 0, () => {
    const z = -12.25, y = G + 0.2; b.box(wp, -11.4, 0, z - 0.24, 11.8, y, z + 0.24, { uv: [3, 3], solid: true }); const o = { font: '800 {} Arial, Helvetica, sans-serif' };
    for (const [t, x, w] of [['#', 10.9, 0.8], ['THE', 8.45, 2.6], ['PYRAMID', 2.15, 6.25], ['@', -2.45, 1.02], ['IT', -4.6, 1.1], ['PARK', -8.05, 3.6]]) { b.words(wp, t, x, y, z, 1, 0.13, 0, { ...o, width: w }); b.solid(x - w / 2, 0, z - 0.1, x + w / 2, 1.3, z + 0.1); }
    for (const [x, zz, r] of [[4.35, -11.0, -14], [-4.07, -11.0, 176]]) { for (const q of T.umbrellaBlack()) b.put(q.mat, q.geo, x, G, zz, r); b.post(x + (r > 90 ? -1.45 : 1.45), zz, 0.12, G, 2.4); }
    for (const [x, zz, r] of [[5.8, -10.2, 160], [6.6, -10.5, 250], [2.2, -9.6, 175], [-0.6, -9.6, 190], [-4.6, -10.1, 170], [-6.0, -10.4, 120]]) { for (const q of T.rattanChair()) b.put(q.mat, q.geo, x, G, zz, r); b.post(x, zz, 0.25, G, 0.9); } for (const [x, zz] of [[6.1, -9.85], [-5.3, -9.8]]) { for (const q of T.rattanTable()) b.put(q.mat, q.geo, x, G, zz, 20, 0.9); b.post(x, zz, 0.36, G, 0.9); }
    /* the water bottles by the wall's end, the blue cage of empties, the bin */
    for (let i = 0; i < 13; i++) { const x = -6.9 - (i % 4) * 0.31, zz = -10.35 + (i / 4 | 0) * 0.31; if (i < 9) for (const q of T.waterBottle()) b.put(q.mat, q.geo, x, G, zz, i * 33); else for (const q of T.waterBottle()) b.put(q.mat, q.geo, x + 0.1, G + 0.5, zz - 0.62, i * 20); } b.solid(-8, 0, -10.6, -6.7, 1, -9.6);
    { const c = paint('#4c9ad6', 'satin'), x0 = -9.6, z0 = -11.4; for (const x of [x0, x0 + 0.95]) for (const q of [z0, z0 + 0.95]) b.bar(c, x, G, q, x, G + 1.75, q, 0.04); for (let j = 0; j < 9; j++) { const yy = G + 0.12 + j * 0.2; b.bar(c, x0, yy, z0, x0 + 0.95, yy, z0, 0.016); b.bar(c, x0, yy, z0 + 0.95, x0 + 0.95, yy, z0 + 0.95, 0.016); b.bar(c, x0, yy, z0, x0, yy, z0 + 0.95, 0.016); b.bar(c, x0 + 0.95, yy, z0, x0 + 0.95, yy, z0 + 0.95, 0.016); } for (let i = 1; i < 8; i++) { b.bar(c, x0 + i * 0.12, G, z0, x0 + i * 0.12, G + 1.75, z0, 0.012); b.bar(c, x0, G, z0 + i * 0.12, x0, G + 1.75, z0 + i * 0.12, 0.012); } b.solid(x0, 0, z0, x0 + 0.95, 1.8, z0 + 0.95); for (let i = 0; i < 8; i++) for (const q of T.waterBottle('#8fc3e8', 'blue')) b.put(q.mat, q.geo, x0 + 0.25 + (i % 2) * 0.42, G + (i / 4 | 0) * 0.55, z0 + 0.25 + ((i / 2 | 0) % 2) * 0.42); }
    b.floor(-11, -12.1, 11, -10.5, G);
  });
  /* the bed with its lantern (the round of concrete is laid with the paths) */
  { const [x, z] = [-41.4, -65.9]; for (const q of T.lantern(env.lamp('#ffe0a8', 2.8, 0.95, 0.25))) b.put(q.mat, q.geo, x, G, z, 0, 1.3); b.cyl(P.conc('#cfccc4', 26, 4), x, 0, z, 0.095, 0.72, { seg: 12, uv: 1 }); b.lamp(x, G + 3.0, z, '#ffd89a', 5, 0, 0); b.solid(x - 0.2, 0, z - 0.2, x + 0.2, 2.4, z + 0.2); }
  /* a painted block of concrete by the path, a clump of long leaves before the letters */
  { b.push(-36.1, 0, -70.2, 28); b.rounded(P.plaster('#dcdedf', 27, 1), -0.32, 0, -0.32, 0.32, 0.88, 0.32, 0.015, 1, { uv: [2, 2], solid: true }); b.box(paint('#2f3f66'), -0.325, 0.62, -0.325, 0.325, 0.8, 0.325); b.pop(); for (let i = 0; i < 5; i++) env.plants.fern(b, -35 + (i % 3) * 0.35, G, [-62.9 + i * 0.16], 1.5); }
}

/* ── the garden before its glass face: the terrace, the low walls, tables, small pyramids, the dog ── */
export function garden(b, env, parent, walk) {
  const top = P.conc('#a29f97', 12, 8), W = (x, z) => [x, z];
  /* the terrace: .8 m up, a lawn of green cloth on it, its edge of concrete, two steps of blocks down to the garden */
  const rot = (x, z) => { const a = (DEG + 90) * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); return [C[0] + x * c - z * s, C[1] + x * s + z * c]; }, E1 = rot(-B + 1.0, -B + 0.5), S1 = rot(B - 1.0, -B + 0.5), terr = [S1, E1, W(-31, -60), W(-28.6, -46.4), W(-41.8, -35)];
  b.slab(P.conc('#b2aea4', 13, 4), terr, 0, 0.78, { uv: [1.8, 1.8] }); b.slab(paint('#4a5f42'), [rot(6.6, -B + 0.4), rot(-5.6, -B + 0.4), W(-30.8, -56), W(-29.5, -47.2), W(-39.9, -37.6)], 0.78, 0.8); terraceFloor(b, terr, 0.8);
  const edge = (p, q, h = 0.32) => { const L = Math.hypot(q[0] - p[0], q[1] - p[1]); b.frame(p[0], p[1], Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI, () => { b.box(top, 0, 0.7, -0.22, L, 0.8 + h * 0, 0.22, { uv: [1.6, 1.6] }); b.solid(0, 0.2, -0.1, L, 0.79, 0.1); }); }; edge(terr[2], terr[3]);
  /* the hollows under its edge and the low block at its corner */
  { const [p, q] = [terr[3], terr[2]], L = Math.hypot(q[0] - p[0], q[1] - p[1]); b.frame(p[0], p[1], Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI, () => { const dk = paint('#17191a'), rim = P.conc('#9a978f', 12, 8); for (const [x0, x1, y0, y1] of [[0.7, 1.75, 0.58, 0.69], [1.95, 3.0, 0.26, 0.68], [3.2, 4.9, 0.6, 0.69], [5.3, 6.4, 0.36, 0.68]]) { b.box(dk, x0, y0, 0.0, x1, y1, 0.012, { cast: false }); b.box(rim, x0 - 0.05, y0 - 0.05, 0, x1 + 0.05, y0, 0.03, { cast: false }); } b.box(P.conc('#a8a59d'), 0.25, 0, 0.02, 1.35, 0.42, 0.95, { uv: [1.4, 1.4], solid: true }); }); }
  { const a = terr[3], c = terr[4], L = Math.hypot(c[0] - a[0], c[1] - a[1]), n = 9; b.frame(a[0], a[1], Math.atan2(c[1] - a[1], c[0] - a[0]) * 180 / Math.PI, () => { for (const [d, h] of [[-0.85, 0.27], [-0.42, 0.53]]) for (let i = 0; i < n; i++) b.rounded(P.conc('#bdb8ab', 14 + i % 2, 6), i * L / n + 0.015, 0, d, (i + 1) * L / n - 0.015, h, d + 0.44, 0.02, 1, { uv: [1.4, 1.4] }); b.floor(0, -0.86, L, -0.42, 0.27); b.floor(0, -0.43, L, 0.02, 0.53); }); }
  /* the low white wall with its paint coming off: the one by the slab path, and the shorter one across; a bush grown over its far half (IMG_5140, 5141) */
  oldWall(b, -31.7, -57.3, -15.15, -51.32, 0.6, 0.78, { seed: 5, gaps: [12.7, 17.7], holes: [[16.1, -1]], weeds: [[8.2, -1, 1], [9.4, -1, 0.8], [10.6, -1, 1.15], [11.7, -1, 0.9], [13.3, -1, 1.2, 0.1], [13.9, -1, 0.8], [15.0, -1, 1], [5.2, -1, 1.1], [3.1, -1, 0.9], [12.4, 1, 0.8], [7.5, 1, 1]] }); oldWall(b, -31.5, -51.5, -29.2, -46.9, 0.55, 0.5, { seed: 6 }); oldWall(b, -27, -31.2, -8.6, -21.7, 0.4, 1.1, { seed: 7 });
  { const W0 = [-15.15, -51.32], d = [-0.9405, -0.3399], n = [-0.3399, 0.9405], pt = (s, o) => [W0[0] + d[0] * s + n[0] * o, W0[1] + d[1] * s + n[1] * o]; for (const [s, o, r, h, k] of [[6.75, 1.05, 0.92, 1.42, 3], [8.1, 1.2, 1.1, 1.74, 4], [9.6, 1.25, 1.16, 1.84, 5], [11.1, 1.15, 1.0, 1.62, 6]]) { const [x, z] = pt(s, o); wild(b, x, z, r, r, h, 40 + k, 130, '#74826f', { size: 0.19, per: 7 }); b.sphere(paint('#262e20'), x, h * 0.5, z, r * 0.66, { sy: h * 0.6 / (r * 0.8), seg: 10, cast: false }); } b.push(...[pt(5.9, 0.4)].map(p => [p[0], 0, p[1]])[0], 199.9); b.solid(0, 0, -1.6, 6, 1.4, 0); b.pop(); }
  /* the small pyramids of concrete */
  for (const [x, z, a, h, c, way = DEG] of [[-30.5, -42.1, 1.83, 1.36, '#e3dcbd', 54.7], [-25.7, -51, 1.4, 0.72, '#b9b7b0'], [-22.4, -44.4, 1.1, 1.5, '#cfc6a8']]) { const g = new THREE.ConeGeometry(a * Math.SQRT2, h, 4, 1, true).toNonIndexed(); g.computeVertexNormals(); const n = g.attributes.position.count, uv = new Float32Array(n * 2), p = g.attributes.position; for (let i = 0; i < n; i++) { uv[2 * i] = (p.getX(i) + p.getZ(i)) / 1.6; uv[2 * i + 1] = p.getY(i) / 1.6; } g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex([...Array(n).keys()]); b.put(P.conc(c, 15, 7), g, x, h / 2 + 0.02, z, 45 + way); b.contact(x, z, a * 0.9, a * 0.9, 0.55, G, way); b.push(x, 0, z, way); b.solid(-a * 0.75, 0, -a * 0.75, a * 0.75, h, a * 0.75); b.pop(); }
  /* tables and chairs of black weave; the sofas by the wall */
  const at = [[], []], ch = [], tb = [], so = [], ar = [], lo = []; const set = (x, z, r, y = G) => { tb.push([x, y, z, r]); for (const [dx, dz, q] of [[0, -0.72, 180], [0, 0.72, 0], [0.76, 0.02, 270], [-0.76, -0.03, 90]]) { const a = r * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), X = x + dx * c - dz * s, Z = z + dx * s + dz * c; ch.push([X, y, Z, r + q + ((X * 37 + Z * 11) % 14 - 7)]); if (walk) walk.turned.push([10, X, Z, 1, 0, 0, 0, 0.24, y, y + 0.85]); } if (walk) walk.turned.push([10, x, z, Math.cos(r * Math.PI / 180), Math.sin(r * Math.PI / 180), 0.4, 0.4, 0, y, y + 0.72]); };
  /* the tables where IMG_5140 and 5141 show them, the rest about them; on each a red paper cup and a small dish with a yellow flower */
  for (const [x, z, r] of [[-23.1, -48.6, 49], [-22.3, -46.7, -11], [-19.9, -47.6, 30], [-24.9, -45.6, 15], [-26.2, -49.9, 24], [-19.4, -44.9, 40], [-25.4, -41.2, 32], [-33.6, -37.4, 27], [-22.2, -40.9, 60]]) set(x, z, r); for (const [x, z, r] of [[-33.6, -50.5, 27], [-34.6, -47.6, 30], [-36.2, -44.6, 20], [-38.6, -40.6, 27], [-32.2, -53.6, 27], [-36.9, -42.2, 45], [-31.2, -50.0, 10]]) set(x, z, r, 0.8);
  so.push([-18.73, G, -50.91, -152.1, 0.88]); ar.push([-18.59, G, -49.81, -70, 0.88], [-20.35, G, -50.75, 118, 0.88]); lo.push([-19.35, G, -50.2, -152.1, 0.9]);         // (as they stand in IMG_5140 and 5141)
  for (const [l, r] of [[so, 0.62], [ar, 0.42], [lo, 0.4]]) for (const [x, , z] of l) if (walk) walk.turned.push([10, x, z, 1, 0, 0, 0, r, 0, 0.75]);
  swarm(parent, T.rattanTable(), tb, 'garden seats', { stand: [0.42, 0.42, 0.5] }); swarm(parent, T.rattanChair(), ch, 'garden seats', { stand: [0.25, 0.26, 0.55] });
  swarm(parent, once('laid', () => thing(q => { q.lathe(paint('#c4191f', 'satin'), [[0.026, 0], [0.036, 0.095], [0.0375, 0.1]], 0.12, 0.735, -0.1, { seg: 12 }); q.cyl(paint('#e9ecee', 'satin'), 0.12, 0.828, -0.1, 0.035, 0.003, { seg: 12 }); q.lathe(paint('#eef1f2', 'satin'), [[0.001, 0.004], [0.05, 0.004], [0.07, 0.014], [0.072, 0.016]], -0.13, 0.735, 0.08, { seg: 16 }); q.sphere(paint('#efb91c'), -0.13, 0.748, 0.08, 0.017, { seg: 7, sy: 0.7 }); })), tb.map(([x, y, z, r]) => [x, y, z, r + 20]), 'garden seats');
  for (const [f, l, w, d] of [[T.rattanSofa, so, 0.85, 0.4], [T.rattanArmchair, ar, 0.42, 0.4], [T.rattanLow, lo, 0.3, 0.3]]) for (const [x, y, z, r, k = 1] of l) { b.contact(x, z, w * k, d * k, 0.8, y, r); for (const q of f()) b.put(q.mat, q.geo, x, y, z, r, k); }
  /* behind the pale pyramid: round bushes and a fan palm, as in both pictures */
  for (const [x, z, r] of [[-39.2, -34.2, 1.05], [-42.4, -31.4, 0.95], [-36.2, -31.0, 0.8]]) env.plants.bush(b, x, height(x, z) + 0.05, z, r, '#8c9a63', 3 + Math.round(r * 10)); fan(b, -41.4, -36.4, 1.5, 4); fan(b, -44.2, -34.2, 1.2, 6);
  dog(b, -16.8, 0.78, -51.8, 228);
}
/** the terrace's floor, for the walker: strips across it */
function terraceFloor(b, poly, y) { const xs = poly.map(p => p[0]), x0 = Math.min(...xs), x1 = Math.max(...xs), n = 24; for (let i = 0; i < n; i++) { const x = x0 + (i + 0.5) * (x1 - x0) / n, cut = []; poly.forEach((p, k) => { const q = poly[(k + 1) % poly.length]; if ((p[0] > x) !== (q[0] > x)) cut.push(p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0])); }); if (cut.length > 1) b.floor(x - (x1 - x0) / n / 2, Math.min(...cut), x + (x1 - x0) / n / 2, Math.max(...cut), y); } }

/** the dog of 5/3/2021 (IMG_5140): tan, short-haired, stout, white about the muzzle, the brows and the toes, lying along the wall with its head up, turned to look at him; +x is where its paws point */
export function dog(b, x, y, z, ry) {
  const tan = [0.31, 0.178, 0.098], dark = [0.2, 0.118, 0.072], light = [0.4, 0.255, 0.145], pale = [0.42, 0.4, 0.37], pink = [0.1, 0.045, 0.036], ink = [0.016, 0.014, 0.014], mix = (p, q, t) => p.map((v, i) => v + (q[i] - v) * Math.max(0, Math.min(1, t))), k = paint('#14100e', 'gloss'), D2 = (x, y, z, c) => Math.hypot(x - c[0], y - c[1], z - c[2]);
  /* the trunk, higher towards the shoulders; the thigh folded beside it; the neck; the head, that looks to its right (+z) */
  const body = [[-0.2, 0.112, 0, 0.108, 0.0, 0.12, 0, 0.108], [0.0, 0.12, 0, 0.108, 0.16, 0.152, 0, 0.1], [-0.2, 0.085, 0.05, 0.08, -0.07, 0.058, 0.08, 0.055], [-0.2, 0.085, -0.05, 0.08, -0.07, 0.058, -0.08, 0.055], [-0.1, 0.03, 0.095, 0.03, -0.26, 0.022, 0.115, 0.021],
    [0.15, 0.13, 0.055, 0.066, 0.235, 0.048, 0.082, 0.038], [0.15, 0.13, -0.055, 0.066, 0.24, 0.05, -0.08, 0.036], [0.235, 0.042, 0.082, 0.034, 0.37, 0.026, 0.075, 0.021], [0.24, 0.042, -0.08, 0.032, 0.39, 0.024, -0.05, 0.021], [0.37, 0.024, 0.075, 0.025, 0.405, 0.02, 0.072, 0.023], [0.39, 0.024, -0.05, 0.025, 0.425, 0.02, -0.048, 0.022],
    [0.17, 0.18, 0, 0.086, 0.235, 0.262, 0.01, 0.06], [0.235, 0.262, 0.01, 0.06, 0.25, 0.302, 0.028, 0.055], [-0.28, 0.1, 0, 0.044, -0.37, 0.05, 0.02, 0.025], [-0.37, 0.05, 0.02, 0.025, -0.43, 0.02, 0.06, 0.015]];
  const skull = [[0.25, 0.302, 0.02, 0.054, 0.25, 0.318, 0.04, 0.06], [0.25, 0.318, 0.04, 0.06, 0.252, 0.312, 0.075, 0.053], [0.252, 0.297, 0.095, 0.039, 0.254, 0.27, 0.158, 0.0245], [0.252, 0.281, 0.09, 0.03, 0.254, 0.262, 0.145, 0.02]];
  const cx = 0.252, fur = (x, y, z) => 0.95 + 0.05 * Math.sin(x * 210 + Math.sin(y * 160 + z * 90) * 2.2) * Math.sin(y * 150 - z * 120) + 0.08 * Math.sin(x * 57 + y * 91 + z * 73);
  b.push(x, y, z, ry); b.contact(-0.05, 0.01, 0.27, 0.12, 0.75, 0.002); b.contact(0.33, 0.01, 0.1, 0.09, 0.5, 0.002); b.contact(-0.38, 0.03, 0.06, 0.03, 0.4, 0.002); const skin = { bump: (x, y, z) => 0.0009 * Math.sin(x * 90 + y * 60) * Math.cos(z * 110 + x * 30), colour: (x, y, z, n) => {
    let c = mix(tan, dark, 0.35 + 0.5 * n[1] - (x > 0.2 ? 0.55 : 0) + 0.25 * Math.sin(x * 9 + 1)); c = mix(c, light, x > 0.08 && x < 0.24 && y > 0.12 ? 0.55 * Math.max(0, Math.sin((x - 0.08) * 19)) : 0); c = mix(c, light, y > 0.31 ? 0.7 : 0);
    if (z > 0.075 && y > 0.235) { c = mix(c, pale, (0.31 - y) * 26 * Math.min(1, (z - 0.075) * 26)); c = mix(c, light, y > 0.3 && Math.abs(x - cx) < 0.02 ? 0.8 : 0); for (const s of [-1, 1]) c = mix(c, pale, 1.2 - D2(x, y, z, [cx + s * 0.027, 0.336, 0.118]) * 68); if (z > 0.172) c = mix(c, ink, (z - 0.172) * 160); }
    c = mix(c, pale, x > 0.35 && y < 0.06 ? (x - 0.35) * 24 : 0); c = mix(c, pale, x > 0.2 && x < 0.32 && y < 0.2 && y > 0.07 && Math.abs(z) < 0.05 ? 0.35 : 0); if (x > 0.41) c = mix(c, ink, (x - 0.41) * 60); const f = fur(x, y, z); return c.map(v => v * f); } }; b.geo(P.cloth(), blob(body, { cell: 0.0098, k: 0.02, ...skin }));
  const HX = 0.25, HY = 0.27, HZ = 0.022; b.pushM(new THREE.Matrix4().makeTranslation(HX, HY, HZ).multiply(new THREE.Matrix4().makeRotationY(-0.36)).multiply(new THREE.Matrix4().makeRotationX(0.1)).multiply(new THREE.Matrix4().makeScale(1.14, 1.14, 1.14)).multiply(new THREE.Matrix4().makeTranslation(-HX, -HY, -HZ))); b.geo(P.cloth(), blob(skull, { cell: 0.0086, k: 0.018, ...skin }));
  /* nose, eyes, the ears open to the front and dark inside, a faded band about the neck */
  b.sphere(k, 0.254, 0.274, 0.181, 0.0135, { seg: 10, sy: 0.8 }); for (const s of [-1, 1]) { b.sphere(k, cx + s * 0.0285, 0.32, 0.121, 0.0082, { seg: 8 }); const ear = (r, h, c, dz, dy) => { const n = 9, pos = [], idx = []; for (let j = 0; j <= 5; j++) { const t = j / 5, w = r * (1 - Math.pow(t, 2.1)) * (1 + 0.35 * t); for (let i = 0; i <= n; i++) { const a = (i / n - 0.5) * 2.5; pos.push(cx + s * 0.043 + Math.sin(a) * w + s * t * 0.02, 0.353 + dy + h * t, 0.044 + dz - Math.cos(a) * w * 0.55 + 0.012 * t); } } for (let j = 0; j < 5; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i; idx.push(a, a + 1, a + n + 1, a + 1, a + n + 2, a + n + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); b.geo(paint(c, 'cloth'), g); }; ear(0.034, 0.096, '#94684a', 0, 0); ear(0.0286, 0.084, '#4a322a', 0.0035, 0.002); } b.pop();
  { const N = 20, pos = [], idx = []; for (let i = 0; i <= N; i++) { const a = i / N * 6.2832, c = Math.cos(a) * 0.072, s = Math.sin(a) * 0.074; for (const h of [-0.007, 0.007]) pos.push(0.222 + c * 0.86 + h * 0.6, 0.243 - c * 0.42 + h, 0.008 + s); } for (let i = 0; i < N; i++) idx.push(2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 1, 2 * i + 3, 2 * i + 2); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); b.geo(paint('#6d5470', 'cloth'), g, { cast: false }); }
  b.pop();
}
/** a street pole of concrete, square and tapered, with its pipe, its box and the arms that carry the wires; returns where the wires hang */
export function pole(b, x, z, h, deg = 0, o = {}) {
  const c = P.conc('#a3a097', 18, 6), y = height(x, z), m = paint('#7f8487', 'metal'); if (o.old) return oldPole(b, x, z, h, deg);
  b.frame(x, z, deg, () => {
    const g = new THREE.CylinderGeometry(0.125, 0.2, h, 4, 1, false, Math.PI / 4), uv = g.attributes.uv, p = g.attributes.position; for (let i = 0; i < p.count; i++) uv.setXY(i, (p.getX(i) + p.getZ(i)) / 1.6, p.getY(i) / 1.6); g.translate(0, h / 2, 0); const f = g.toNonIndexed(); f.computeVertexNormals(); f.setIndex([...Array(f.attributes.position.count).keys()]); b.geo(c, f); b.post(0, 0, 0.19, 0, 3, 5);
    if (o.box !== false) { b.cyl(paint('#54585c'), 0.17, 0.1, -0.04, 0.02, h * 0.62, { seg: 7 }); b.rounded(paint('#aeb3b6', 'satin'), 0.12, h * 0.3, -0.16, 0.34, h * 0.3 + 0.42, 0.1, 0.012, 1); } b.box(m, -0.62, h - 0.42, -0.05, 0.62, h - 0.34, 0.05); for (const s of [-0.55, 0, 0.55]) b.cyl(paint('#4a2f26', 'gloss'), s, h - 0.34, 0, 0.032, 0.11, { seg: 8 });
  }, y); const a = deg * Math.PI / 180; return [-0.55, 0, 0.55].map(s => [x + s * Math.cos(a), y + h - 0.22, z + s * Math.sin(a)]);
}
/** the short one before the letters (IMG_5138): 25 cm square at its foot, 21 at its head, the iron still standing out of it; a pipe up its side from a grey box, three insulators on its flank that the wires go out from */
function oldPole(b, x, z, h, deg) {
  const y = height(x, z), pipe = paint('#747c82', 'satin'), dk = paint('#5d666c', 'satin'), rust = paint('#8a4a2c'); b.frame(x, z, deg, () => {
    const n = 12, pos = [], uv = [], nor = [], col = [], idx = [], bright = 1.35; for (const [ax, az, nx, nz] of [[1, -1, 0, -1], [-1, -1, -1, 0], [-1, 1, 0, 1], [1, 1, 1, 0]]) for (let j = 0; j < n; j++) { const s = pos.length / 3; for (const [e, t] of [[0, j / n], [1, j / n], [1, (j + 1) / n], [0, (j + 1) / n]]) { const q = 0.125 - 0.02 * t, X = (e ? (nx ? nx : -ax) : ax) * q, Z = (e ? (nz ? nz : -az) : az) * q; pos.push(X, h * t, Z); nor.push(nx, 0, nz); uv.push((nx ? Z : X) / 1.3 + nx * 0.3, h * t / 1.3 + nz * 0.2); const d = t > 0.3 && t < 0.36 ? 0.5 : 1, l = (0.92 + 0.1 * Math.sin(t * 19 + ax)) * d * bright; col.push(l * 0.93, l * 0.92, l * 0.86); } idx.push(s, s + 1, s + 2, s, s + 2, s + 3); }
    const g = new THREE.BufferGeometry(); for (const [k, v, m] of [['position', pos, 3], ['normal', nor, 3], ['uv', uv, 2], ['color', col, 3]]) g.setAttribute(k, new THREE.Float32BufferAttribute(v, m)); g.setIndex(idx); b.geo(P.conc('#b4b0a4').mat, g); b.box(P.conc('#a5a298'), -0.105, h - 0.01, -0.105, 0.105, h + 0.012, 0.105); b.post(0, 0, 0.19, 0, 3, 5);
    for (const [u, v, l] of [[-0.06, -0.05, 0.62], [0.05, -0.06, 0.44], [0.06, 0.05, 0.5], [-0.05, 0.06, 0.3]]) b.cyl(rust, u, h, v, 0.008, l, { seg: 5 }); for (const q of [h - 0.28, h - 0.52, h - 0.8]) b.bar(rust, 0.05, q, -0.06, 0.34, q + 0.03, -0.06, 0.009, { round: true, seg: 5 });
    b.tube(pipe, [[-0.155, 0, -0.03], [-0.155, 1.4, -0.03]], 0.018, { seg: 8 }); b.tube(pipe, [[-0.15, 2.0, -0.02], [-0.135, 4.1, -0.02], [-0.145, 4.24, -0.02], [-0.2, 4.29, -0.02]], 0.026, { seg: 8 }); b.rounded(pipe, -0.25, 1.62, -0.1, -0.126, 2.02, 0.1, 0.012, 1); b.rounded(dk, -0.23, 1.33, -0.07, -0.126, 1.58, 0.07, 0.01, 1); b.cyl(paint('#a7adb0', 'satin'), -0.3, 1.74, 0, 0.05, 0.13, { rz: 90, seg: 12 }); for (const q of [2.6, 3.3, 3.9]) b.box(dk, -0.17, q, -0.05, -0.12, q + 0.03, 0.03);
    for (const q of [4.42, 4.62, 4.82]) { b.box(dk, -0.2, q - 0.012, -0.012, -0.1, q + 0.012, 0.012); b.lathe(paint('#33292a', 'gloss'), [[0.02, 0], [0.036, 0.02], [0.022, 0.04], [0.036, 0.06], [0.02, 0.08]], -0.2, q - 0.04, 0, { seg: 10 }); } b.tube(paint('#17181a'), [[-0.21, 4.29, -0.02], [-0.33, 4.2, -0.02], [-0.42, 4.36, 0], [-0.34, 4.56, 0], [-0.21, 4.62, 0]], 0.009, { seg: 5 }); b.tube(paint('#17181a'), [[-0.21, 4.28, 0], [-0.3, 4.06, 0], [-0.46, 4.16, 0.02], [-0.44, 4.44, 0], [-0.21, 4.44, 0]], 0.008, { seg: 5 });
  }, y); const a = deg * Math.PI / 180; return [4.42, 4.62, 4.82].map(q => [x - 0.21 * Math.cos(a), y + q, z - 0.21 * Math.sin(a)]);
}
/** a wire hanging between two points */
export function wire(b, p, q, sag = 0.5, r = 0.011) { const n = 14, pts = Array.from({ length: n + 1 }, (_, i) => { const t = i / n; return [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t - sag * 4 * t * (1 - t), p[2] + (q[2] - p[2]) * t]; }); b.tube(paint('#17181a'), pts, r, { seg: 4, caps: false }); }
export { spread };
