/* His room at 20606 Anza Ave: what of it is only this place's — the closet, the blinds, the door, the living room's west side — and how its
   lights are set. What stands where, on which dates and on what evidence is things.js; how each kind of thing is drawn, and what a room shown by date
   does, is engine/room.js (shared with the room at Gardena). */
import * as THREE from 'three';
import { M, canvasTex, rng } from '../../engine/tex.js';
import { part } from '../../engine/kit.js';
import { roomCell } from '../../engine/cell.js';
import { KINDS, nc, dark, noise, softBox, sheet, heap, corners, datedRoom } from '../../engine/room.js';
import { mats } from './shell.js';
import * as P from './plan.js';
import { THINGS, LIVING, NIGHTS, PIANO } from './things.js';
import { FIRST, garment, hanger, closetMay19, closetJuly20 } from './first.js';

const { UP, D } = P, R = P.ROOM, k = dark, FRAME = { UP, H: P.H, x0: R.x0, x1: R.x1, z0: R.z0, z1: D };

/* ── the kinds only this flat has ── */
const OWN = {
  ...FIRST,                                                                    // the things of his first year (first.js)
  /** the closet's two sliding doors: shut, meeting at `join`, or the west one drawn east so that the west end stands open (as on 12/7/2021, or `gap` metres of it) */
  closetDoors(b, t) {
    const C = R.closet, m = M.plain('#e9e6dc', 0.55), z = R.z0 - 0.05 - t.at[1], X = v => v - t.at[0], w = C.x1 - C.join, a = t.gap ? C.x0 + t.gap : t.open ? C.open[1] : C.x0, e = t.open ? a + (C.join - C.x0) : C.join + 0.03;
    b.box(m, X(a), 0.015, z + 0.004, X(e), C.y1 - 0.01, z + 0.024, { solid: true }); b.box(m, X(C.x1 - w - 0.02), 0.015, z - 0.026, X(C.x1), C.y1 - 0.01, z - 0.006, { solid: true });
    const s = M.plain('#c9c5b8', 0.5); for (const [x, q] of [[a, z + 0.024], [e - 0.016, z + 0.024], [C.x1 - 0.016, z - 0.006]]) b.box(s, X(x), 0.015, q, X(x + 0.016), C.y1 - 0.01, q + 0.003, nc);
  },
  /* the living room's west side */
  hutch(b, t) {
    const [w, h, d] = t.size, m = M.plain('#6a3f22', 0.55), dk = M.plain('#4b2b17', 0.6), G = rng(52), C = ['#b9b2a4', '#7d2f2a', '#2f4a66', '#c9a13a', '#e3dfd5', '#3b3b40', '#5d7a52', '#8a5b3a'], y0 = 0.74, s = (h - y0 - 0.02) / 3;
    b.box(m, -w / 2, y0 - 0.03, -d / 2, w / 2, y0, d / 2, {}); for (const x of [-w / 2, w / 2 - 0.025]) { b.box(m, x, 0, -d / 2, x + 0.025, y0 - 0.03, d / 2 - 0.02, {}); b.box(m, x, y0, -d / 2, x + 0.025, h, -d / 2 + 0.28, {}); } b.box(m, -0.012, y0, -d / 2, 0.012, h, -d / 2 + 0.28, {}); b.box(dk, -w / 2, 0.2, -d / 2, w / 2, h, -d / 2 + 0.012, nc);
    for (let i = 1; i <= 3; i++) b.box(m, -w / 2, y0 + i * s - 0.02, -d / 2, w / 2, y0 + i * s, -d / 2 + 0.28, {}); b.box(m, 0.02, 0.5, -d / 2 + 0.03, w / 2 - 0.03, y0 - 0.03, d / 2 - 0.02, {}); b.box(M.plain('#c7b27a', 0.4, 0.5), w / 4 - 0.03, 0.6, d / 2 - 0.02, w / 4 + 0.05, 0.612, d / 2 - 0.008, nc);
    for (let i = 0; i <= 3; i++) { let x = -w / 2 + 0.05; while (x < w / 2 - 0.14) { const q = 0.07 + G() * 0.16, k2 = Math.min(s - 0.06, 0.06 + G() * 0.2), y = y0 + i * s; if (!(x < 0.02 && x + q > -0.02) && G() > 0.12) b.box(M.plain(C[Math.floor(G() * C.length)], 0.8), x, y, -d / 2 + 0.03, x + q, y + k2, -d / 2 + 0.2 + G() * 0.06, nc); x += q + 0.012; } }
    for (const [x, q, c] of [[-0.62, 0.3, '#4a4d55'], [-0.28, 0.3, '#7a2a28']]) { b.box(M.plain(c, 0.8), x, 0, -0.1, x + q, 0.16, 0.2, nc); b.box(M.plain('#d9d5ca', 0.8), x, 0.16, -0.1, x + q, 0.3, 0.2, nc); }
  },
  calendar(b, t) { const [w, h] = t.size; b.box(M.plain('#e2cfa0', 0.8), -w / 2, 0, 0, w / 2, h, 0.004, nc); b.box(M.plain('#b0472f', 0.8), -w * 0.3, h * 0.62, 0.004, w * 0.3, h * 0.82, 0.005, nc); b.box(M.plain('#f0ece0', 0.8), -w * 0.2, h * 0.08, 0.004, w * 0.2, h * 0.36, 0.012, nc); b.box(M.plain('#7c8f5c', 0.8), -w * 0.4, h * 0.42, 0.004, w * 0.4, h * 0.56, 0.005, nc); },
  wallNotes(b, t) { const [w, h] = t.size, G = rng(73); for (let i = 0; i < 13; i++) { const x = (G() - 0.5) * w, y = G() * h; if (Math.abs(x) < 0.28 && y > 0.2) continue; b.push(x, y, 0.0012 * (i % 3) + 0.001); b.rbox(M.plain('#eeede8', 0.9), 0, 0, 0, 0.15 + G() * 0.06, 0.2 + G() * 0.06, 0.001, 0, { rz: (G() - 0.5) * 16, cast: false }); b.pop(); } },
  blackDrawers(b, t) { const [w, h, d] = t.size, f = k(), cl = M.plain('#8f969b', 0.35), n = 3, s = (h - 0.03) / n; b.box(f, -w / 2, 0, -d / 2, w / 2, h, d / 2 - 0.012, {}); for (let i = 0; i < n; i++) { b.box(cl, -w / 2 + 0.03, 0.03 + i * s, d / 2 - 0.012, w / 2 - 0.03, 0.03 + i * s + s - 0.04, d / 2, nc); b.box(f, -0.07, i * s + s - 0.02, d / 2 - 0.002, 0.07, i * s + s, d / 2 + 0.008, nc); } },
  stripedMat(b, t) { const [w, h, d] = t.size, n = 14; for (let i = 0; i < n; i++) b.box(M.plain(i % 3 === 1 ? '#6d665b' : i % 3 ? '#3f3d3b' : '#524d46', 0.98), -w / 2 + i * w / n, 0, -d / 2, -w / 2 + (i + 1) * w / n, h, d / 2, nc); },
  /** what the open part of the closet shows: a shelf of folded clothes, a rail of blue hangers, two suitcases below. Its frame is the closet's middle */
  closetInside(b, t, x) {
    const C = R.closet, m = mats(), x0 = C.x0 - (C.x0 + C.x1) / 2, x1 = -x0, zb = C.z0 - 6.0 + 0.01, rail = zb + 0.28; if (t.look) return (t.look === 'may19' ? closetMay19 : closetJuly20)(b, { x0, x1, zb, white: m.white }, x.once);
    b.box(m.white, x0, 1.70, zb, x1, 1.72, zb + 0.42, nc); b.bar(M.plain('#e9e8e4', 0.4), x0, 1.605, rail, x1, 1.605, rail, 0.03, { round: true });
    // 12/7/2021 (IMG_7353, 7354): a long dark coat in the corner, a blue down jacket and a navy shirt turned to the room, a thin dark jacket, a bright blue one with dark cuffs, a dark red one; empty hangers between them
    const hung = [[0.035, '#15161a', 0.62, 0.025, 0, {}], [0.265, '#1b5a9e', 0.80, 0.055, 42, { quilt: 'worm', w: 0.19 }], [0.365, '#21426c', 0.85, 0.034, 40, { sleeve: 0.35, w: 0.18 }], [0.435, '#1c304e', 0.87, 0.03, 20, { sleeve: 0.35, w: 0.18 }], [0.515, '#262e31', 0.74, 0.04, 34, { w: 0.19 }], [0.575, '#17181c', 0.78, 0.035, 12, {}], [0.665, '#2154b8', 0.80, 0.05, 32, { cuff: '#14161b' }], [0.735, '#671b23', 0.77, 0.04, 14, {}]];
    hung.forEach(([v, c, y, t, deg, o], i) => { garment(b, x0 + v, rail, { c, y, t, deg, seed: 21 + i * 2, ...o }, x.once); hanger(b, i ? '#1b2f86' : '#17181b', x0 + v, 1.605, rail, deg); }); for (const [v, deg] of [[0.205, 30], [0.315, 24], [0.405, -10], [0.460, 16], [0.485, -8], [0.545, 10], [0.605, -14], [0.630, 6], [0.700, 18]]) hanger(b, '#1b2f86', x0 + v, 1.605, rail, deg);
    // the shelf: clothes thrown on it, a yellow bag hanging over its edge, a dark red cloth, something white, a black one
    for (const [v, h, z, c, w, k, d, seed, deg] of [[0.13, 1.72, 0.24, '#1f3a72', 0.25, 0.12, 0.34, 7, 0], [0.33, 1.72, 0.17, '#24476a', 0.34, 0.19, 0.24, 5, 12], [0.64, 1.72, 0.26, '#6d1720', 0.30, 0.11, 0.30, 9, 0], [0.76, 1.79, 0.22, '#17181c', 0.28, 0.17, 0.28, 12, 20], [0.95, 1.72, 0.22, '#3a3d46', 0.30, 0.16, 0.30, 4, 0]]) { b.push(x0 + v, h, zb + z, deg); heap(b, M.plain(c, 0.95), w, k, d, seed, { folds: 0.8, n: 48, m: 16, crease: 0.3 }); b.pop(); }
    b.push(x0 + 0.53, 1.72, zb + 0.30, 0); heap(b, M.glass('#ecebe8', 0.8), 0.22, 0.14, 0.24, 15, { folds: 0.9, n: 44, m: 14, crease: 0.35 }); b.pop(); b.push(x0 + 0.25, 1.585, zb + 0.43, 0); heap(b, M.glass('#d8d02e', 0.86), 0.34, 0.21, 0.15, 9, { folds: 0.6, n: 52, m: 18, crease: 0.35 }); b.pop(); b.push(x0 + 0.33, 1.70, zb + 0.34, 10); heap(b, M.glass('#d8d02e', 0.86), 0.32, 0.12, 0.24, 6, { folds: 0.6, n: 48, m: 16, crease: 0.35 }); b.pop();
    // below: a big black suitcase lying behind the opening, a soft one on it, a dark red one on end at the left with a cloth thrown over
    const lay = (c, r, v, y, z, w, h, d, o) => { b.push(x0 + v, y, zb + z); softBox(b, M.plain(c, r), w, h, d, { nx: 14, nz: 10, ...o }); b.pop(); }; b.box(M.plain('#17191e', 0.75), x0 + 0.17, 0.02, zb + 0.03, x0 + 0.95, 0.31, zb + 0.51, { solid: true }); b.box(M.plain('#0b0c0f', 0.6), x0 + 0.17, 0.155, zb + 0.51, x0 + 0.95, 0.163, zb + 0.514, nc); lay('#23272f', 0.9, 0.55, 0.31, 0.27, 0.74, 0.085, 0.44, { r: 0.035, nx: 44, nz: 28, bump: (u, v) => 0.012 * noise(6)(u, v) });
    b.box(M.plain('#4a1019', 0.5), x0 + 0.022, 0.02, zb + 0.095, x0 + 0.146, 0.76, zb + 0.545, {}); for (let i = 0; i < 5; i++) b.box(M.plain('#350a12', 0.55), x0 + 0.146, 0.07, zb + 0.14 + i * 0.082, x0 + 0.150, 0.70, zb + 0.156 + i * 0.082, nc); b.push(x0 + 0.09, 0.75, zb + 0.34, 8); heap(b, M.plain('#3f4c5a', 0.95), 0.17, 0.13, 0.32, 8, { folds: 0.8, n: 44, m: 14, crease: 0.3 }); b.pop();
  },
};

/** what of the closet never moves: the rail its doors hang from and the track they stand in */
function closetTracks(b) { const C = R.closet, m = mats(), z = R.z0 - 0.05; b.box(m.trim, C.x0, C.y1 - 0.045, R.z0 - P.PART + 0.02, C.x1, C.y1 + 0.004, R.z0 - 0.002, nc); b.box(m.alu, C.x0, 0, z - 0.03, C.x1, 0.012, z + 0.03, nc); }

/* ── the blinds of his window ── */
/** seventeen slats hung in the recess, a mesh of instances so that they can turn with the hour and stir */
function slats() {
  const W = R.window, n = 21, w = 0.089, h = W.y1 - W.y0 - 0.05, g = new THREE.PlaneGeometry(w, h, 3, 1); { const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, 0.007 * Math.cos(p.getX(i) / w * Math.PI)); g.translate(0, -h / 2, 0); g.computeVertexNormals(); }
  const tone = canvasTex(32, 4, (g, w, h) => { const q = g.createLinearGradient(0, 0, w, 0); for (const [k, v] of [[0, 214], [0.07, 238], [0.35, 228], [0.75, 196], [0.95, 168], [1, 146]]) q.addColorStop(k, `rgb(${v},${v},${v})`); g.fillStyle = q; g.fillRect(0, 0, w, h); }, { repeat: false });   // (each darkens towards the edge the next one lies over: IMG_6682)
  const m = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ color: '#e6e5e1', map: tone, roughness: 0.75, side: THREE.DoubleSide }), n); m.name = 'blinds'; m.castShadow = true; m.receiveShadow = true; m.frustumCulled = false;
  const O = new THREE.Object3D(), span = W.x1 - W.x0;
  /** turn: degrees each slat stands from shut · part: the share at the west end that stands open (42°) whatever the rest does (IMG_6682) · open: the share of the width left bare at the west end (they are drawn to the east: IMG_8697, 9884) · t: the clock */
  m.set = (turn, open, part = 0, t = 0) => { for (let i = 0; i < n; i++) { const x = W.x1 - 0.045 - (i / (n - 1)) * (span * (1 - open) - 0.09), s = 1.0 * Math.sin(t * 0.55 + i * 0.5) + 0.5 * Math.sin(t * 1.3 + i * 1.1); O.position.set(x, UP + W.y1 - 0.035, D + 0.045); O.rotation.set(0.0035 * Math.sin(t * 0.6 + i * 0.45), Math.PI + ((part && i / (n - 1) > 1 - part ? 42 : turn) + s + ((i * 7) % 5 - 2) * 2.2) * Math.PI / 180, 0); O.updateMatrix(); m.setMatrixAt(i, O.matrix); } m.instanceMatrix.needsUpdate = true; };
  return m;
}
const OUT = { sang: '#ffffff', chieu: '#dbe6f2', toi: '#0d0f14' };           // the light on the building across the yard
const BLIND = { sang: [48, 0.18], chieu: [66, 0.18], toi: [50, 0.18] };       // the afternoon's: IMG_8697 (edge on, the wall across the yard shows between them); the night's: IMG_9884; the morning's is a guess between them

/* ── the room, built ── */
/* its lights, in his room's own frame. The floor lamp and what its two bulbs do in a closed room is the same for every room it stood in
   (engine/room.js: LAMP); the small shade's bulb is bare to the room and throws the hard shadows of his pictures (IMG_6682, 8697, the clip
   IMG_7921), the ceiling over the bowl the soft ones. `fill`: the window's light by day, spread by the walls. The room is a cell of the flat
   (engine/cell.js): its walls stop the light of the flat's other lamps, which until 12/2026 came through them and through the floor. */
const LIGHT = { pane: { sang: ['#f7f5f0', 14, 1, 0.6], chieu: ['#f3f1ec', 15, 0.5, 0.6] }, seen: { sang: [0.34, [2.6, 2.75, 3.0]], chieu: [0.10, [0.95, 1.1, 1.35]], toi: [0, [0.004, 0.005, 0.009]] }, fill: { sang: ['#eef2f8', 2.7, [1.28, 1.62, 9.35]], chieu: ['#dbe2f0', 0.3, [1.28, 1.62, 9.35]], toi: ['#ffeedb', 1.15, [0.75, 1.35, 8.7]] } };
const BURN = { sang: [0, 0], chieu: [0, 1], toi: [1, 1] };                      // where no photograph of the date says (things.js: NIGHTS)

export function buildRoom(b, ctx, scene, shared, renderer) {
  const wall = P.LANDING.x0 - R.x1, cell = roomCell({ lo: [R.x0, UP, R.z0], hi: [R.x1, UP + P.H, D], wall, back: R.z0 - R.closet.z0, window: { x0: R.window.x0, x1: R.window.x1, y0: UP + R.window.y0, y1: UP + R.window.y1 }, door: { x: R.x1 + wall / 2, z0: R.door.z0, z1: R.door.z1, y1: UP + R.door.y1 } });
  /* his door: open, as a room one walks into needs it; shut only for the pictures that show it shut (tools) */
  const door = shut => part(scene, shared, q => { const d = R.door, m = mats(), w = d.z1 - d.z0 - 0.03; q.push(R.x1, UP, d.z0, shut ? 0 : 0); if (shut) { q.box(m.white, 0.03, 0.01, 0.015, 0.07, 2.02, w, {}); q.cyl(m.steel, 0.03, 0.92, w - 0.07, 0.012, 0.045, { rz: 90, seg: 8, cast: false }); q.sphere(m.steel, -0.022, 0.92, w - 0.07, 0.028, { seg: 12, cast: false }); } else { q.box(m.white, -0.74, 0.01, -0.006, -0.01, 2.02, 0.03, {}); q.cyl(m.steel, -0.68, 0.92, 0.03, 0.012, 0.05, { rx: 90, seg: 8, cast: false }); q.sphere(m.steel, -0.68, 0.92, 0.085, 0.028, { seg: 12, cast: false }); } q.pop(); }, shut ? 'door shut' : 'door open');
  const doorOpen = door(false), doorShut = door(true); doorShut.visible = false; cell.open(1);
  ctx.hot.push({ id: 'desk', pos: [2.60, UP + 1.12, 9.42], r: 0.35 }, { id: 'piano', pos: [PIANO.x0 + 0.12, UP + 0.95, (PIANO.z0 + PIANO.z1) / 2], r: 0.35 });
  const room = datedRoom({
    b, ctx, scene, shared, renderer, frame: FRAME, things: THINGS, more: [[LIVING, 0, 'living']], kinds: OWN, nights: NIGHTS, light: LIGHT, burn: BURN, hang: BLIND, blinds: slats(), cell,
    lamp: [2.8, 8.6], dusk: [1.28, UP + 1.6, D - 0.28], start: '2021-12-31', inside: cam => cam.position.y >= UP + 0.2 && cam.position.z >= 5.6 && cam.position.x <= 3.4,
    fixed(b, x) { b.push(0, UP, 0, 0, true); closetTracks(b); corners(b, x, FRAME); { const W = R.window, m = mats(); b.box(m.white, W.x0 + 0.004, W.y1 - 0.034, D + 0.022, W.x1 - 0.004, W.y1 - 0.002, D + 0.07, nc); } b.pop(); },
    outside(c, hour) { for (const q of mats().across) q.color.copy(q.userData.day).multiply(new THREE.Color(c ?? OUT[hour] ?? OUT.chieu)); },
  });
  return { ...room, close: () => cell.close(scene),
    door(shut) { doorOpen.visible = !shut; doorShut.visible = !!shut; cell.open(shut ? 0 : 1); if (renderer) renderer.shadowMap.needsUpdate = true; },
  };
}
