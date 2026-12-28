/* A sign over a freeway as it stands there: a round steel pole that bends over into the arm (or two of them, an arch), the panels before it, the rail with the lamps that light them from below. What the map alone gives
   (tiles.js, `fs` kinds 0–2) is put together from the names of the ways; this one is a sign somebody SAW: every panel with its words where they stand on it (a place's data/signs_seen.json → data/signs.py → a tile's `fs`):
   [3, x, z (cm in the tile: the pole's foot), the road's height (cm), its heading (0.1°: the travel the sign faces), 0, spec]
     spec.side 1 | −1  the pole stands on the right (left) of the travel · spec.arm the arm's length from the pole (m) · spec.arch 1: a second pole at the arm's end · spec.under: the panels' lower edge over the road (m) · spec.foot the pole's
     foot over the road (−0.9: on a stub beside the parapet) · spec.h the panels' height · spec.p [[its left edge, metres to the right of the pole (so: −12), its width, items…], …], left to right as the driver reads them
   [4, …] a board on a plain post: spec.under, spec.w, spec.h, spec.ground its colour (y yellow, w white, g green), spec.p its items; spec.off how far the board's middle is from the post's line
     spec.truss 1: like an arch, but its beam a lattice of thin steel on two pairs of legs (over all the lanes); 2: such a beam held out by one pole · spec.tee 1: a pole straight up under the middle of its panels (in a median) ·
     spec.bare 1: no lamps under it · spec.rust 1: its pole has rusted brown · spec.posts 2: a board on two posts · spec.deep: a lamp's housing behind it, so deep (m) ·
     spec.dia 1: a board that stands on its corner, w wide and high from corner to corner
     a panel's first item may be ['#', ground, top, height]: its own ground (g, w, or k: a board of lamps, dark while it says nothing), and where it is lower than the sign's highest: how far under that one's top it begins, how high it is
     an item, metres from the panel's upper left corner: ['t'|'k', words, x, y, the capitals' height, 'l'|'c'|'r', at most so wide] white | black letters · ['y', x0, y0, x1, y1] a yellow field · ['x', number, x0, y0, x1, y1] EXIT and its number in
     a frame open at the panel's edge · ['a'|'b', x, y, size, degrees] a white | black arrow (0 right, 90 up) · ['o', number, x, y, r] a route's number in a plain ring (no shield) · ['-', x0, x1, y] a black line across · ['m', x, y, r, 'r'|'y'|'g'] a signal's lamp, not lit, under its visor · ['v', x, y0, y1] a white line down · ['d', x0, y0, x1, y1] a carpool lane's mark: a white diamond on black ·
     ['l', x0, y0, x1, y1, how thick] a black stroke
   Plain letters: the state's own alphabet is not here. Lit after dark: lamps under the panels, and the cars' own light sent back. */
import * as THREE from 'three';
import { mergeGeoms } from '../kit.js';

export const GREEN = '#0d7d4e', WHITE = '#f4f4f0', BLACK = '#121212', YELLOW = '#f0b400';
const DARK = '#15171a', GROUND = { g: GREEN, w: WHITE, y: YELLOW, k: DARK };
const CAP = 0.716;   // (a capital's height in this letter, parts of its size)

function arrow(g, x, y, s, deg) { g.save(); g.translate(x, y); g.rotate(-deg * Math.PI / 180); g.beginPath(); g.moveTo(s * 0.5, 0); g.lineTo(0, -s * 0.46); g.lineTo(0, -s * 0.17); g.lineTo(-s * 0.5, -s * 0.17); g.lineTo(-s * 0.5, s * 0.17); g.lineTo(0, s * 0.17); g.lineTo(0, s * 0.46); g.closePath(); g.fill(); g.restore(); }
function frame(g, x, y, w, h, r, line) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); if (line) g.stroke(); else g.fill(); }
/** the items on a panel w × h metres, k canvas pixels a metre */
function items(g, L, k) {
  for (const q of L) { const [kind] = q;
    if (kind === 't' || kind === 'k') { const [, txt, x, y, s, a = 'c', max] = q; g.fillStyle = kind === 't' ? WHITE : BLACK; g.font = `700 ${s * k / CAP}px Arial, Helvetica, sans-serif`; g.textAlign = a === 'l' ? 'left' : a === 'r' ? 'right' : 'center'; g.textBaseline = 'alphabetic'; g.fillText(txt, x * k, (y + s / 2) * k, max ? max * k : undefined); }
    else if (kind === 'y') { const [, a, b, c, d] = q; g.fillStyle = YELLOW; frame(g, a * k, b * k, (c - a) * k, (d - b) * k, 0.05 * k); }
    else if (kind === 'x') { const [, n, a, b, c, d] = q, s = (d - b) * 0.62; g.strokeStyle = WHITE; g.lineWidth = 0.045 * k; frame(g, a * k, (b - 0.3) * k, (c - a) * k, (d - b + 0.3) * k, 0.12 * k, true); g.fillStyle = WHITE; g.textBaseline = 'alphabetic'; g.textAlign = 'left'; g.font = `700 ${s * 0.74 * k / CAP}px Arial, Helvetica, sans-serif`; g.fillText('EXIT', (a + 0.18) * k, (b + (d - b) * 0.5 + s / 2) * k, (c - a) * 0.5 * k); g.textAlign = 'right'; g.font = `700 ${s * k / CAP}px Arial, Helvetica, sans-serif`; g.fillText(n, (c - 0.16) * k, (b + (d - b) * 0.5 + s / 2) * k, (c - a) * 0.36 * k); }
    else if (kind === 'a' || kind === 'b') { g.fillStyle = kind === 'a' ? WHITE : BLACK; arrow(g, q[1] * k, q[2] * k, q[3] * k, q[4]); }
    else if (kind === 'o') { const [, n, x, y, r] = q; g.strokeStyle = g.fillStyle = WHITE; g.lineWidth = 0.05 * k; g.beginPath(); g.arc(x * k, y * k, r * k, 0, 7); g.stroke(); g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.font = `700 ${r * 0.95 * k / CAP}px Arial, Helvetica, sans-serif`; g.fillText(n, x * k, (y + r * 0.475) * k, r * 1.6 * k); }
    else if (kind === 'm') { const [, x, y, r, of] = q, X = x * k, Y = y * k, R = r * k; g.fillStyle = '#060708'; g.beginPath(); g.arc(X, Y, R * 1.2, 0, 7); g.fill(); g.fillStyle = { r: '#54201b', y: '#57401a', g: '#1a4334' }[of]; g.beginPath(); g.arc(X, Y, R, 0, 7); g.fill(); g.fillStyle = '#060708'; g.beginPath(); g.arc(X, Y, R * 1.2, Math.PI * 1.08, Math.PI * 1.92); g.quadraticCurveTo(X, Y - R * 0.05, X - R * 1.2 * Math.cos(Math.PI * 0.08), Y - R * 1.2 * Math.sin(Math.PI * 0.08)); g.fill(); }
    else if (kind === 'l') { g.strokeStyle = BLACK; g.lineWidth = q[5] * k; g.lineCap = 'butt'; g.beginPath(); g.moveTo(q[1] * k, q[2] * k); g.lineTo(q[3] * k, q[4] * k); g.stroke(); }
    else if (kind === 'v') { g.fillStyle = WHITE; g.fillRect((q[1] - 0.025) * k, q[2] * k, 0.05 * k, (q[3] - q[2]) * k); }
    else if (kind === 'd') { const [, a, b, c, d] = q, x = (a + c) / 2 * k, y = (b + d) / 2 * k, w = (c - a) * 0.30 * k, h = (d - b) * 0.36 * k; g.fillStyle = BLACK; g.fillRect(a * k, b * k, (c - a) * k, (d - b) * k); g.strokeStyle = WHITE; g.lineWidth = 0.055 * k; g.beginPath(); g.moveTo(x, y - h); g.lineTo(x + w, y); g.lineTo(x, y + h); g.lineTo(x - w, y); g.closePath(); g.stroke(); }
    else if (kind === '-') { g.fillStyle = BLACK; g.fillRect(q[1] * k, (q[3] - 0.012) * k, (q[2] - q[1]) * k, 0.024 * k); }
  }
}
/** the picture of a sign's panels, side by side from the far end to the near one: { canvas, w, h } in metres */
export function drawSign(spec, kind) {
  const w = kind === 4 ? spec.w : across(spec)[1] - across(spec)[0], h = spec.h, k = Math.min(84, (w > 14 ? 2048 : 1024) / Math.max(w, h)), c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(h * k); const g = c.getContext('2d');
  if (kind === 4 && spec.dia) { g.fillStyle = GROUND[spec.ground || 'y']; g.fillRect(0, 0, c.width, c.height); g.strokeStyle = BLACK; g.lineWidth = 0.028 * k; const m = 0.075 * k; g.beginPath(); g.moveTo(c.width / 2, m); g.lineTo(c.width - m, c.height / 2); g.lineTo(c.width / 2, c.height - m); g.lineTo(m, c.height / 2); g.closePath(); g.stroke(); items(g, spec.p, k); return { canvas: c, w, h }; }
  if (kind === 4) { g.fillStyle = GROUND[spec.ground || 'g']; g.fillRect(0, 0, c.width, c.height); g.strokeStyle = spec.ground && spec.ground !== 'g' ? BLACK : WHITE; g.lineWidth = 0.02 * k * (spec.w > 2.4 ? 2.2 : 1); frame(g, 0.04 * k, 0.04 * k, c.width - 0.08 * k, c.height - 0.08 * k, 0.06 * k, true); items(g, spec.p, k); return { canvas: c, w, h }; }
  for (const { x, y, w: wide, h: high, ground, L } of panels(spec)) { g.save(); g.translate((x - across(spec)[0]) * k, y * k); g.fillStyle = GROUND[ground]; g.fillRect(0, 0, wide * k, high * k);
    if (ground === 'k') { g.strokeStyle = '#3b3f43'; g.lineWidth = 0.09 * k; g.strokeRect(0.045 * k, 0.045 * k, (wide - 0.09) * k, (high - 0.09) * k); g.fillStyle = '#24282b'; const n = 0.16; for (let u = 0.3; u < wide - 0.25; u += n) for (let v = 0.3; v < high - 0.25; v += n) g.fillRect(u * k, v * k, 0.07 * k, 0.07 * k); }
    else { g.strokeStyle = ground === 'g' ? WHITE : BLACK; g.lineWidth = 0.055 * k; frame(g, 0.055 * k, 0.055 * k, (wide - 0.11) * k, (high - 0.11) * k, Math.min(0.26, high * 0.16) * k, true); }
    items(g, L, k); g.restore(); }
  return { canvas: c, w, h };
}

/** its panels: from its pole's foot x to the right, y down from the highest one's top */
export const panels = spec => spec.p.map(([x, w, ...L]) => { const own = L[0] && L[0][0] === '#' ? L[0] : null; return { x, w, y: own?.[2] ?? 0, h: own?.[3] ?? spec.h - (own?.[2] ?? 0), ground: own?.[1] ?? 'g', L: own ? L.slice(1) : L }; });

const bar = (x0, y0, z0, x1, y1, z1) => new THREE.BoxGeometry(Math.abs(x1 - x0), y1 - y0, z1 - z0).translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
/** the steel of it as one who drives at it sees it: x to his right from the pole's foot, y up from the road, z towards him → one geometry */
export function steel(spec, kind) {
  const G = []; if (kind === 4) { const o = spec.off || 0, t = spec.w > 2.4 ? 0.09 : 0.045; for (const x of spec.posts === 2 ? [o - spec.w * 0.3, o + spec.w * 0.3] : [0]) G.push(bar(x - t, spec.foot ?? 0, -t, x + t, spec.under + spec.h + 0.05, t)); if (spec.dia) G.push(new THREE.BoxGeometry(spec.w * Math.SQRT1_2, spec.h * Math.SQRT1_2, 0.025).rotateZ(Math.PI / 4).translate(o, spec.under + spec.h / 2, t + 0.0175)); else G.push(bar(o - spec.w / 2, spec.under, t + 0.005, o + spec.w / 2, spec.under + spec.h, t + 0.03)); if (spec.deep) G.push(bar(o - spec.w * 0.36, spec.under + 0.09, t - spec.deep, o + spec.w * 0.36, spec.under + spec.h - 0.09, t + 0.005)); return done(G); }
  const y = spec.under + spec.h * 0.42, R = Math.min(3.6, y - 1.2), foot = spec.foot ?? -0.9, end = -(spec.side || 1) * spec.arm, go = Math.sign(end), bend = (x0, dir) => { const o = []; for (let i = 0; i <= 8; i++) { const a = i / 8 * Math.PI / 2; o.push([x0 + dir * (R - R * Math.cos(a)), y - R + R * Math.sin(a)]); } return o; };
  if (spec.truss) truss(G, spec, foot, end); else if (spec.tee) { const [a, b] = across(spec), top = spec.under + spec.h; G.push(new THREE.CylinderGeometry(0.27, 0.30, top - foot, 12).translate(0, (top + foot) / 2, -0.5), bar(-0.45, foot, -0.95, 0.45, foot + 0.1, -0.05)); for (const Y of [spec.under + 0.45, top - 0.45]) G.push(bar(a + 0.3, Y - 0.09, -0.62, b - 0.3, Y + 0.09, -0.44)); } else {
  const pts = [[0, foot], [0, (foot + y - R) / 2], ...bend(0, go)]; if (spec.arch) pts.push([end / 2, y + 0.12], ...bend(end, -go).reverse(), [end, (foot + y - R) / 2], [end, foot]); else pts.push([(go * R + end) / 2, y], [end, y]);
  { const r0 = 0.30, r1 = spec.arch ? 0.30 : 0.23, P = pts.map(p => new THREE.Vector3(p[0], p[1], -0.5)), n = 12, pos = [], ix = [], L = P.length; let run = 0; const all = P.reduce((s, p, i) => s + (i ? p.distanceTo(P[i - 1]) : 0), 0);   // the pole: rings along the line, thinner towards the arm's end
    P.forEach((p, i) => { if (i) run += p.distanceTo(P[i - 1]); const a = P[Math.max(0, i - 1)], b = P[Math.min(L - 1, i + 1)], t = b.clone().sub(a).normalize(), s = new THREE.Vector3(-t.y, t.x, 0), r = r0 + (r1 - r0) * run / all; for (let j = 0; j < n; j++) { const q = j / n * Math.PI * 2; pos.push(p.x + s.x * Math.cos(q) * r, p.y + s.y * Math.cos(q) * r, p.z + Math.sin(q) * r); } });
    for (let i = 0; i < L - 1; i++) for (let j = 0; j < n; j++) { const a = i * n + j, b = i * n + (j + 1) % n, c = a + n, d = b + n; ix.push(a, b, c, b, d, c); } for (let j = 1; j < n - 1; j++) ix.push(0, j + 1, j, (L - 1) * n, (L - 1) * n + j, (L - 1) * n + j + 1);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(ix); g.computeVertexNormals(); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); if (spec.rust) g.userData.brown = true; G.push(g); }
  for (const x of spec.arch ? [0, end] : [0]) G.push(bar(x - 0.45, foot, -0.95, x + 0.45, foot + 0.1, -0.05), bar(x - 0.55, foot - 1.6, -1.05, x + 0.55, foot, 0.05)); }   // its flange, and the stub it stands on beside the parapet
  const [x0, x1] = across(spec), u = spec.under;
  for (const { x, w, y: down, h, ground } of panels(spec)) { const top = u + spec.h - down, deep = ground === 'k' ? 0.42 : 0.06; G.push(bar(x, top - h, -deep, x + w, top, -0.02)); for (let v = x + Math.min(0.7, w / 2); v < x + w; v += 1.75) G.push(bar(v - 0.04, Math.min(top - h + 0.15, y - 0.3), -0.5, v + 0.04, Math.max(top - 0.15, y + 0.3), -deep)); }   // the panels' backs (a board of lamps is a box), and what holds them to the arm
  if (spec.bare) return done(G);
  G.push(bar(x0 - 0.3, u - 0.16, 0.92, x1 + 0.3, u - 0.08, 1.02)); for (let x = x0 + 0.2; x <= x1; x += 1.75) G.push(bar(x - 0.035, u - 0.16, -0.1, x + 0.035, u - 0.06, 1.12));   // the rail
  const n = Math.max(2, Math.round((x1 - x0) / 3.6)); for (let i = 0; i < n; i++) { const x = x0 + (i + 0.5) * (x1 - x0) / n; G.push(bar(x - 0.24, u - 0.08, 0.80, x + 0.24, u + 0.12, 1.08)); }   // the lamps
  return done(G);
}
/** one geometry of them all, each vertex with its shade: the steel's own grey, or the brown of a pole that has rusted (spec.rust) */
const done = L => { for (const g of L) { const n = g.attributes.position.count, c = g.userData.brown ? [1.0, 0.66, 0.52] : [1, 1, 1], a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set(c, i * 3); g.setAttribute('color', new THREE.BufferAttribute(a, 3)); } return mergeGeoms(L); };
/** a rod from p to q, t thick */
const rod = (p, q, t) => { const a = new THREE.Vector3(...p), b = new THREE.Vector3(...q), d = b.clone().sub(a), g = new THREE.BoxGeometry(d.length(), t, t); g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(1, 0, 0), d.normalize())); return g.translate((a.x + b.x) / 2, (a.y + b.y) / 2, (a.z + b.z) / 2); };
/** a beam of thin steel over all the lanes, a pair of legs at each end; or held out by one pole (spec.truss 2) */
function truss(G, spec, foot, end) {
  const a = Math.min(0, end), b = Math.max(0, end), lo = spec.under - 0.08, hi = lo + Math.max(1.35, spec.h * 0.86), back = -1.75, front = -0.55, n = Math.max(4, Math.round((b - a) / 1.9)), X = i => a + (b - a) * i / n;
  for (const Y of [lo, hi]) for (const Z of [back, front]) G.push(bar(a - 0.2, Y - 0.07, Z - 0.07, b + 0.2, Y + 0.07, Z + 0.07));
  for (let i = 0; i <= n; i++) { const up = i % 2; if (i < n) { for (const Z of [back, front]) G.push(rod([X(i), up ? hi : lo, Z], [X(i + 1), up ? lo : hi, Z], 0.08)); for (const Y of [lo, hi]) G.push(rod([X(i), Y, up ? front : back], [X(i + 1), Y, up ? back : front], 0.06)); } for (const Z of [back, front]) G.push(rod([X(i), lo, Z], [X(i), hi, Z], 0.07)); }
  if (spec.truss === 2) { G.push(new THREE.CylinderGeometry(0.29, 0.31, hi + 0.15 - foot, 14).translate(0, (hi + 0.15 + foot) / 2, (back + front) / 2), bar(-0.6, foot - 1.6, back - 0.1, 0.6, foot + 0.05, front + 0.1)); return; }
  for (const x of [a, b]) { for (const Z of [back, front]) G.push(bar(x - 0.13, foot, Z - 0.13, x + 0.13, hi + 0.1, Z + 0.13)); const h = lo - foot, k = Math.max(2, Math.round(h / 1.7)); for (let i = 0; i < k; i++) G.push(rod([x, foot + h * i / k, i % 2 ? front : back], [x, foot + h * (i + 1) / k, i % 2 ? back : front], 0.07)); G.push(bar(x - 0.55, foot - 1.6, back - 0.5, x + 0.55, foot, front + 0.5)); }
}
/** from where to where its panels go, in the same axes */
export const across = spec => [Math.min(...spec.p.map(q => q[0])), Math.max(...spec.p.map(q => q[0] + q[1]))];
/** its face: a sheet for each panel, in the same axes, each with its part of the sign's picture (drawSign) */
export function faceOf(spec, kind) {
  const P = [], V = [], Q = [], sheet = (x0, y0, x1, y1, z, u0, v0, u1, v1) => { const n = P.length / 3; P.push(x0, y0, z, x1, y0, z, x1, y1, z, x0, y1, z); V.push(u0, v0, u1, v0, u1, v1, u0, v1); Q.push(n, n + 1, n + 2, n, n + 2, n + 3); };
  if (kind === 4 && spec.dia) { const o = spec.off || 0, z = (spec.w > 2.4 ? 0.09 : 0.045) + 0.04, y = spec.under + spec.h / 2; P.push(o, spec.under, z, o + spec.w / 2, y, z, o, spec.under + spec.h, z, o - spec.w / 2, y, z); V.push(0.5, 0, 1, 0.5, 0.5, 1, 0, 0.5); Q.push(0, 1, 2, 0, 2, 3); }
  else if (kind === 4) { const o = spec.off || 0, z = (spec.w > 2.4 ? 0.09 : 0.045) + 0.04; sheet(o - spec.w / 2, spec.under, o + spec.w / 2, spec.under + spec.h, z, 0, 0, 1, 1); }
  else { const [x0, x1] = across(spec); for (const { x, w, y, h } of panels(spec)) { const top = spec.under + spec.h - y; sheet(x, top - h, x + w, top, 0, (x - x0) / (x1 - x0), 1 - (y + h) / spec.h, (x + w - x0) / (x1 - x0), 1 - y / spec.h); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(V, 2)); g.setIndex(Q); g.computeVertexNormals(); return g;
}
