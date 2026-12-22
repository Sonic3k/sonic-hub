/* The oval table in the stretches of his stay that tech.js has not: bare but for two rolls of tissue the evening he came (IMG_4522, IMG_4526); an iced coffee before the Lenovo's
   lock screen on 12/12 and, at two in the morning of 18/1, the ThinkPad with chess on it, his friends in small windows beside the board (IMG_4609, IMG_4816); and the night of 3/3, laid out by its
   own picture (IMG_2815, its camera solved with the room's: every place below is where that picture's line of sight meets the table). And the pictures on the screens, drawn: no photograph, no face, no name. */
import * as THREE from 'three';
import * as P from './plan.js';
import { rbox, tube, lathe, card, cloth, slab, hexa } from './shapes.js';
import { rng } from '../../engine/tex.js';

const { TABLE } = P, th = TABLE.h;

/** a roll of tissue, its paper pressed with small waves (IMG_4526) */
export function tissueRoll(b, m, x, z, y = th, turn = 0) {
  lathe(b, m.tissue, [[0.019, 0], [0.053, 0], [0.0555, 0.003], [0.0555, 0.099], [0.053, 0.102], [0.019, 0.102], [0.019, 0.0]], x, y, z, { seg: 40 }); lathe(b, m.kraft, [[0.0192, 0.001], [0.0192, 0.1015], [0.0175, 0.1015], [0.0175, 0.001]], x, y, z, { seg: 20 });
  const a = turn * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); cloth(b, m.tissue, (u, t) => { const q = -0.0558 - 0.0032 * Math.sin(Math.PI * t) * (0.4 + u), w = -0.012 + 0.05 * u; return [x + c * w - s * q, y + 0.0015 + 0.099 * t, z + s * w + c * q]; }, 6, 6);
}

/** the Lenovo, open, facing −x (him), its keys lit; (x, z): the middle of its deck; `lean`: how far its lid leans back */
export function lenovo(b, m, screens, atlas, x, z, turn = 90, lean = 17) {
  /* (its edge a finger thick, under that drawn in all round, so that it seems to float: IMG_2815) */
  const lw = 0.181, ld = 0.127; b.push(x, th, z, turn);
  rbox(b, m.laptop, -lw, 0.0105, -ld, lw, 0.0205, ld, 0.0042, { seg: 3 }); hexa(b, m.black, [[-lw + 0.004, 0.0125, -ld + 0.003], [lw - 0.004, 0.0125, -ld + 0.003], [lw - 0.004, 0.0125, ld - 0.004], [-lw + 0.004, 0.0125, ld - 0.004]], [[-lw + 0.014, 0.003, -ld + 0.008], [lw - 0.014, 0.003, -ld + 0.008], [lw - 0.014, 0.003, ld - 0.02], [-lw + 0.014, 0.003, ld - 0.02]]); card(b, m.deck, 2 * lw - 0.01, 2 * ld - 0.012, 0, 0.0209, 0.001, { rx: -90 });
  for (const s of [-1, 1]) for (const t of [-1, 1]) b.cyl(m.black, s * 0.15, 0, t * 0.1, 0.008, 0.004, { seg: 10 });
  const L = 0.243, ca = Math.cos(lean * Math.PI / 180), sa = Math.sin(lean * Math.PI / 180), hy = 0.018, hz = -ld + 0.004, on = (v, d) => [hy + ca * v, hz - sa * v + ca * d];
  const [ly, lz] = on(L / 2, 0); rbox(b, m.laptop, -lw, ly - L / 2, lz - 0.0035, lw, ly + L / 2, lz + 0.0035, 0.0033, { rx: -lean, seg: 3 });
  const [by, bz] = on(L / 2 + 0.002, 0.0039); card(b, m.bezel, 2 * lw - 0.006, L - 0.008, 0, by + sa * 0.0039, bz, { rx: -lean });
  const [sy, sz] = on(L / 2 + 0.008, 0.0044); card(b, screens, 0.342, 0.1935, 0, sy + sa * 0.0044, sz, { rx: -lean, atlas });
  b.cyl(m.laptop, -0.13, hy - 0.002, hz, 0.0065, 0.26, { rz: -90, seg: 12 }); b.pop();
}

/** the iced coffee: a clear cup drawn in to its foot, milky coffee up to a finger under its rim, lumps of ice standing out of it, a flat clear lid with a lip, a thick black straw through it leaning, water
    beaded on it; the shop's black patch (IMG_4609) */
export function coffee(b, m, label, atlas, x, z, turn) {
  const y = th, R = rng(12), r = h => 0.0305 + 0.0145 * h / 0.13;
  lathe(b, m.coffee, [[0.001, 0.0022], [0.0295, 0.0022], [r(0.01) - 0.001, 0.01], [r(0.108) - 0.001, 0.108], [0.001, 0.1085]], x, y, z, { seg: 36 }); for (const [a, q] of [[0.4, 0.022], [2.1, 0.026], [3.6, 0.018], [5.0, 0.028]]) rbox(b, m.coffee, x + Math.cos(a) * q - 0.009, y + 0.101, z + Math.sin(a) * q - 0.009, x + Math.cos(a) * q + 0.009, y + 0.1125, z + Math.sin(a) * q + 0.009, 0.004, { ry: a * 57, rx: 12 });
  lathe(b, m.lid, [[0.0285, 0.0], [0.0305, 0.003], [r(0.112), 0.112], [r(0.118) + 0.0008, 0.118], [r(0.13), 0.13], [0.0492, 0.1315], [0.0505, 0.134], [0.0492, 0.1365], [0.046, 0.1362], [0.0445, 0.1335], [0.02, 0.1345], [0.001, 0.1345]], x, y, z, { seg: 40, cast: false });
  { const a0 = (turn - 29) * Math.PI / 180, a1 = (turn + 29) * Math.PI / 180; cloth(b, label, (s, t) => { const a = a1 + (a0 - a1) * s, h = 0.092 - 0.036 * t, q = r(h) + 0.0007; return [x - Math.sin(a) * q, y + h, z + Math.cos(a) * q]; }, 14, 1, { atlas: [atlas[0], atlas[3], atlas[2], atlas[1]] }); }
  for (let k = 0; k < 90; k++) { const a = R() * 6.283, h = 0.012 + R() * 0.108, q = r(h) - 0.0001; b.sphere(m.bead, x + Math.cos(a) * q, y + h, z + Math.sin(a) * q, 0.0005 + R() * R() * 0.0013, { seg: 7, sy: 1.3, cast: false }); }
  tube(b, m.black, [[x - 0.004, y + 0.006, z + 0.008], [x + 0.004, y + 0.135, z - 0.002], [x + 0.012, y + 0.232, z - 0.018]], 0.0046, { seg: 2, radial: 10 });
}

/** the table on the night of 3/3/2021: between the speakers, pushed together behind it, the Lenovo with a white page on its screen; the phone leaning on the right speaker; the mouse without its pad; a silver disk and a dark
    one, each on its lead; scissors, a clear ruler, a blue pen, the pencil of a small screen */
export function tableLate(b, m, parts) {
  const { speaker, mouse, SCREENS, lead } = parts, go = (p, r, c) => lead(b, m, p, r, c);
  speaker(b, m, 3.069, th, 3.033, 16); speaker(b, m, 3.033, th, 3.531, -5.5); b.push(3.033, th, 3.531, 84.5); b.sphere(m.red, -0.014, 0.032, 0.0335, 0.0026, { seg: 8, cast: false }); b.pop();
  lenovo(b, m, m.screens, SCREENS.laptop, 2.843, 3.281, 90.5, 18.5); mouse(b, m, 2.695, th, 3.544, 78);
  /* the phone on its edge against the speaker */
  b.push(2.972, th, 3.492, 113); b.stack[b.stack.length - 1].multiply(new THREE.Matrix4().makeRotationX(-15 * Math.PI / 180)); rbox(b, m.phone, -0.0378, 0, -0.0083, 0.0378, 0.1505, 0, 0.0039, { seg: 3 }); card(b, m.screens, 0.0705, 0.1435, 0, 0.0752, 0.0004, { atlas: SCREENS.phone }); for (const y of [0.112, 0.094]) rbox(b, m.greyMetal, 0.0374, y, -0.0055, 0.0384, y + 0.013, -0.0028, 0.0004); b.pop();
  /* the silver disk: a brushed lid over a darker body, its lead in one wide turn; the dark one, a red eye through its corner */
  b.push(2.73, th, 3.666, -16.6); slab(b, m.diskSide, round(-0.0525, -0.0375, 0.0525, 0.0375, 0.0075), 0.0005, 0.0165, { bevel: 0.002, bseg: 2 }); slab(b, m.diskLid, round(-0.0527, -0.0377, 0.0527, 0.0377, 0.0077), 0.0152, 0.0198, { bevel: 0.0014, bseg: 2 }); for (const [z, w] of [[-0.026, 0.014], [-0.0225, 0.018]]) b.box(m.diskSide, 0.045 - w, 0.0197, z - 0.0007, 0.045, 0.0199, z + 0.0007, { cast: false }); b.pop();
  go([[2.792, th + 0.008, 3.635], [2.818, th + 0.005, 3.645], [2.846, th + 0.0035, 3.629], [2.862, th + 0.004, 3.593], [2.855, th + 0.007, 3.547], [2.83, th + 0.004, 3.527], [2.798, th + 0.003, 3.528], [2.78, th + 0.003, 3.554], [2.785, th + 0.003, 3.586], [2.808, th + 0.003, 3.609], [2.837, th + 0.0035, 3.613], [2.874, th + 0.006, 3.599], [2.902, th + 0.006, 3.572]], 0.002);
  const plug = (x, z, turn, bare = true) => { b.push(x, th, z, turn); rbox(b, m.black, -0.0075, 0.0015, -0.018, 0.0075, 0.0095, 0.018, 0.0025); if (bare) rbox(b, m.silver, -0.006, 0.0032, -0.031, 0.006, 0.0078, -0.017, 0.0008); b.pop(); }; plug(2.916, 3.547, 214); plug(2.946, 3.502, 8);
  go([[2.942, th + 0.0055, 3.522], [2.939, th + 0.005, 3.551], [2.926, th + 0.0035, 3.59], [2.909, th + 0.003, 3.634], [2.897, th + 0.005, 3.665], [2.895, th + 0.0055, 3.683]], 0.0021);
  b.push(2.885, th, 3.736, 114); slab(b, m.diskGrey, round(-0.0475, -0.0252, 0.0475, 0.0252, 0.011), 0.0004, 0.0092, { bevel: 0.0024, bseg: 3 }); slab(b, m.black, round(0.0232, 0.0068, 0.0414, 0.0172, 0.0048), 0.0086, 0.0095, { bevel: 0.0002, bseg: 1, cast: false }); slab(b, m.orange, round(0.0195, 0.0038, 0.0448, 0.0203, 0.0072), 0.0083, 0.0098, { bevel: 0.0004, bseg: 1, holes: [round(0.0238, 0.0074, 0.0408, 0.0166, 0.0044).reverse()], cast: false }); b.pop();          // (a hole through its corner, orange inside)
  scissors(b, m, 2.938, 3.722); ruler(b, m); pens(b, m);
  /* the leads: the power, a ferrite block on it, its red tie; the pale green plug at the deck's left side; a tangle by the right speaker with two more plugs, a loop standing out of it */
  go([[2.964, th + 0.006, 3.009], [2.964, th + 0.007, 2.985], [2.959, th + 0.009, 2.942], [2.964, th + 0.01, 2.911], [2.994, th + 0.005, 2.888], [3.058, th + 0.004, 2.881], [3.133, th + 0.004, 2.903], [3.185, th - 0.02, 2.925], [3.19, 0.62, 2.914], [3.19, 0.32, 3.074]], 0.0031); lathe(b, m.cable, [[0.001, 0], [0.0072, 0.002], [0.0072, 0.026], [0.001, 0.028]], 2.957, th + 0.0095, 2.955, { rx: -90, ry: 4, seg: 12 }); tube(b, m.jackRed, [[2.958, th + 0.004, 3.006], [2.971, th + 0.004, 3.006], [2.971, th + 0.0125, 3.005], [2.958, th + 0.0125, 3.006]], 0.0019, { smooth: true, closed: true, radial: 6 }); go([[2.964, th + 0.0075, 3.009], [2.964, th + 0.0085, 3.037], [2.962, th + 0.0095, 3.079]], 0.0036);
  go([[2.854, th + 0.0095, 3.032], [2.856, th + 0.008, 3.003], [2.871, th + 0.0045, 2.985], [2.905, th + 0.003, 2.964], [2.952, th + 0.003, 2.959], [2.983, th + 0.004, 2.987], [3.013, th + 0.006, 3.036]], 0.0024); b.cyl(m.jackPale, 2.854, th + 0.0098, 3.057, 0.0044, 0.026, { rx: 90, seg: 10 });
  for (const [c, x, z, a] of [[m.jackPale, 3.137, 3.448, 62], [m.leadWhite, 3.122, 3.465, 70]]) { b.push(x, th, z, a); rbox(b, c, -0.016, 0.001, -0.0055, 0.016, 0.0115, 0.0055, 0.0027, { seg: 2 }); b.pop(); }
  go([[3.114, th + 0.006, 3.442], [3.084, th + 0.004, 3.405], [3.032, th + 0.004, 3.38], [3.011, th + 0.012, 3.412], [3.041, th + 0.016, 3.443], [3.094, th + 0.006, 3.421], [3.153, th + 0.004, 3.388], [3.185, th + 0.02, 3.419], [3.181, th + 0.055, 3.46], [3.168, th + 0.062, 3.497], [3.159, th + 0.035, 3.519], [3.164, th + 0.006, 3.509], [3.176, th + 0.004, 3.535], [3.177, th + 0.004, 3.598], [3.155, th + 0.004, 3.619]], 0.0021);
  go([[3.166, th + 0.004, 3.472], [3.144, th + 0.006, 3.504], [3.122, th + 0.004, 3.536], [3.141, th + 0.007, 3.577], [3.173, th + 0.004, 3.567], [3.181, th + 0.004, 3.504], [3.184, th - 0.03, 3.41], [3.19, 0.55, 3.245], [3.19, 0.33, 3.137]], 0.0019);
}
const round = (x0, z0, x1, z1, r) => { const p = []; for (const [cx, cz, a0] of [[x1 - r, z0 + r, -90], [x1 - r, z1 - r, 0], [x0 + r, z1 - r, 90], [x0 + r, z0 + r, 180]]) for (let k = 0; k <= 5; k++) { const a = (a0 + k * 18) * Math.PI / 180; p.push([cx + Math.cos(a) * r, cz + Math.sin(a) * r]); } return p; };
/* the scissors, shut: two steel blades one on the other, narrowing to a point, a pin, two black loops for the fingers */
function scissors(b, m, x, z) {
  b.push(x, th, z, 4); for (const [s, y] of [[1, 0.003], [-1, 0.0052]]) slab(b, m.blade, [[0.0005 * s, -0.082], [0.0075 * s, 0.004], [0.006 * s, 0.018], [-0.006 * s, 0.02], [-0.0045 * s, -0.01]], y, y + 0.0021, { bevel: 0.0004, bseg: 1 }); b.cyl(m.silver, 0, 0.0072, 0.0035, 0.0035, 0.0014, { seg: 14 });
  for (const [s, len] of [[-1, 0.034], [1, 0.029]]) { const p = [], cx = s * 0.0175, cz = 0.047; for (let k = 0; k < 18; k++) { const a = k / 18 * Math.PI * 2; p.push([cx + Math.cos(a) * 0.0125 + s * 0.004 * Math.sin(a), 0.0055, cz + Math.sin(a) * len * 0.62]); } tube(b, m.black, p, 0.0046, { smooth: true, closed: true, radial: 9, seg: 44 }); tube(b, m.black, [[s * 0.002, 0.005, 0.014], [s * 0.0075, 0.0055, 0.026], [s * 0.012, 0.0055, 0.034]], 0.0046, { radial: 8 }); }
  b.pop();
}
/* a clear ruler in its film, thirty centimetres less what lies behind the speaker, its marks along one side */
function ruler(b, m) {
  const A = [2.943, 3.5644], B = [3.1774, 3.6123], d = [B[0] - A[0], B[1] - A[1]], L = Math.hypot(...d), a = Math.atan2(d[1], d[0]) * 180 / Math.PI; b.push(A[0], th, A[1], a);
  rbox(b, m.acryl, 0, 0.0008, -0.0125, L, 0.0034, 0.0125, 0.0008); for (let k = 0; k < L / 0.005; k++) b.box(m.greyMetal, 0.004 + k * 0.005 - 0.00025, 0.0034, 0.0118 - (k % 2 ? 0.0035 : 0.0055), 0.004 + k * 0.005 + 0.00025, 0.0036, 0.0118, { cast: false }); cloth(b, m.film, (s, t) => [-0.012 + s * 0.03, 0.002 + 0.012 * Math.sin(Math.PI * t) * (1 - s) + 0.002 * Math.sin(s * 9 + t * 7), (t - 0.5) * 0.034], 6, 6); b.pop();
}
/* a blue pen by the wall, its end over the table's edge; the thin steel pencil at the left */
function pens(b, m) {
  tube(b, m.penBlue, [[3.14, th + 0.0048, 3.504], [3.157, th + 0.0048, 3.606]], 0.0036, { seg: 1, radial: 10 }); tube(b, m.capBlue, [[3.155, th + 0.0048, 3.594], [3.161, th + 0.0048, 3.634]], 0.0041, { seg: 1, radial: 10 }); tube(b, m.greyMetal, [[3.161, th + 0.0048, 3.634], [3.163, th + 0.0048, 3.64]], 0.0014, { seg: 1, radial: 8 });
  tube(b, m.steelDull, [[2.793, th + 0.0024, 3.039], [2.863, th + 0.0024, 2.968]], 0.0022, { seg: 1, radial: 10 }); tube(b, m.steelDull, [[2.789, th + 0.0028, 3.044], [2.793, th + 0.0028, 3.039]], 0.0012, { seg: 1, radial: 7 });
}

/* ── the pictures on the screens ── */
/** the taskbar of that system, light or dark: its window, the search box, a few round and square marks, the clock */
export function taskbar(g, w, h, dark, lines, marks = 7) {
  g.fillStyle = dark ? '#17191d' : '#dfe3e8'; g.fillRect(0, h - 26, w, 26); g.fillStyle = dark ? '#e9edf0' : '#2b3138'; for (const [x, y] of [[0, 0], [7, 0], [0, 7], [7, 7]]) g.fillRect(14 + x, h - 20 + y, 6, 6);
  g.fillStyle = dark ? '#eceff1' : '#f6f8fa'; g.fillRect(44, h - 23, 190, 20); g.fillStyle = '#7c848b'; g.font = '11px sans-serif'; g.fillText('Type here to search', 62, h - 9); const c = ['#2f9be0', '#f0c65a', '#2b7fd8', '#e8483b', '#46a94d', '#1b86d8', '#6a3bc0', '#8b939b', '#2d6fd0'];
  for (let i = 0; i < marks; i++) { g.fillStyle = c[i % c.length]; g.beginPath(); if (i % 3 === 1) g.arc(262 + i * 34, h - 13, 7, 0, 7); else g.roundRect(255 + i * 34, h - 20, 14, 14, 3); g.fill(); } g.fillStyle = dark ? 'rgba(235,238,241,0.9)' : '#23282e'; g.font = '10px sans-serif'; lines.forEach((t, i) => g.fillText(t, w - 78, h - 15 + i * 11));
}
/** the lock screen of 12/12: a coast with a light tower, drawn: sky, sea, dark rock, green, a palm; the hour and the day in white */
export function lockScreen(g, w, h) {
  const R = rng(41), sky = g.createLinearGradient(0, 0, 0, h * 0.52); sky.addColorStop(0, '#1c87c9'); sky.addColorStop(1, '#a9ddec'); g.fillStyle = sky; g.fillRect(0, 0, w, h); const sea = g.createLinearGradient(0, h * 0.42, 0, h); sea.addColorStop(0, '#0f4f9c'); sea.addColorStop(1, '#0a3a78'); g.fillStyle = sea; g.fillRect(0, h * 0.43, w, h);
  for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(150,200,235,${(R() * 0.25).toFixed(2)})`; g.fillRect(R() * w * 0.6, h * (0.45 + R() * 0.5), 10 + R() * 60, 1.5); }
  const shore = x => h * (0.47 + 0.09 * Math.sin(x * 0.011 + 1) + 0.05 * Math.sin(x * 0.043)) + Math.max(0, w * 0.3 - x) * 1.4; g.fillStyle = '#4a4750'; g.beginPath(); g.moveTo(w * 0.16, h); for (let x = w * 0.2; x <= w; x += 8) g.lineTo(x, shore(x) + (R() - 0.5) * 16); g.lineTo(w, h); g.fill();
  for (let i = 0; i < 520; i++) { const x = w * (0.24 + R() * 0.76), y = shore(x) + 14 + R() * (h - shore(x)); g.fillStyle = `rgba(${R() < 0.55 ? '148,142,150' : '22,20,28'},${(0.1 + R() * 0.3).toFixed(2)})`; g.beginPath(); g.ellipse(x, y, 6 + R() * 20, 3 + R() * 8, R() * 3, 0, 7); g.fill(); }
  g.fillStyle = '#e8e4da'; g.beginPath(); g.moveTo(w * 0.405, h * 0.47); g.lineTo(w * 0.418, h * 0.12); g.lineTo(w * 0.448, h * 0.12); g.lineTo(w * 0.462, h * 0.47); g.fill(); g.fillStyle = '#c23a2c'; g.fillRect(w * 0.415, h * 0.12, w * 0.036, h * 0.11); g.fillRect(w * 0.42, h * 0.075, w * 0.026, h * 0.045);
  const bush = x => h * (0.43 - 0.14 * Math.exp(-(((x / w - 0.63) / 0.06) ** 2)) - 0.08 * Math.exp(-(((x / w - 0.75) / 0.05) ** 2)) - 0.09 * Math.max(0, Math.min(1, (x / w - 0.8) / 0.08))) + 7 * Math.sin(x * 0.09) + 5 * Math.sin(x * 0.23);
  g.fillStyle = '#1f3f16'; g.beginPath(); g.moveTo(w * 0.545, shore(w * 0.545) + 16); for (let x = w * 0.545; x <= w; x += 6) g.lineTo(x, bush(x) + (R() - 0.5) * 9 + 8); g.lineTo(w, shore(w) + 20); for (let x = w; x >= w * 0.545; x -= 12) g.lineTo(x, shore(x) + 16); g.fill();
  for (let i = 0; i < 2100; i++) { const x = w * (0.545 + 0.455 * R()), t = R(), y = bush(x) + 6 + t * Math.max(8, shore(x) + 14 - bush(x)), l = 0.42 + 0.62 * (1 - t) * (0.4 + R() * 0.6); g.fillStyle = `rgb(${(70 * l + 16) | 0},${(128 * l + 22) | 0},${(44 * l + 10) | 0})`; g.beginPath(); g.ellipse(x, y, 3 + R() * 6, 2 + R() * 4, R() * 3, 0, 7); g.fill(); }
  g.strokeStyle = '#4b3b28'; g.lineWidth = 9; g.beginPath(); g.moveTo(w * 0.86, h * 0.5); g.quadraticCurveTo(w * 0.875, h * 0.36, w * 0.862, h * 0.24); g.stroke(); g.lineWidth = 5; for (let i = 0; i < 15; i++) { const a = -2.9 + i * 0.42, l = 60 + R() * 36; g.strokeStyle = i % 2 ? '#2f5f22' : '#4b8230'; g.beginPath(); g.moveTo(w * 0.862, h * 0.24); g.quadraticCurveTo(w * 0.862 + Math.cos(a) * l * 0.7, h * 0.24 + Math.sin(a) * l * 0.6 - 18, w * 0.862 + Math.cos(a) * l, h * 0.24 + Math.sin(a) * l * 0.8 + 26); g.stroke(); }
}
export function lockWords(g, w, h) { g.fillStyle = 'rgba(255,255,255,0.95)'; g.font = '300 78px "Segoe UI", sans-serif'; g.fillText('8:05', 26, h * 0.75); g.font = '34px "Segoe UI", sans-serif'; g.fillText('Saturday, 12 December', 30, h * 0.84); }
/** a page to write on, all white, the taskbar under it (3/3: too bright in his picture to read) */
export function whitePage(g, w, h) { g.fillStyle = '#fbfcfd'; g.fillRect(0, 0, w, h); g.fillStyle = '#eef0f3'; g.fillRect(0, 0, w, 10); taskbar(g, w, h, true, ['3:33 AM', '03/03/2021'], 9); }

/* the board on 18/1, square by square off IMG_4816 (white to move; red: the rook's square and the next) */
const BOARD = ['r..q..k.', '.R...p.p', '..P...p.', 'QP...b..', '....p...', '....P..P', '...B.PP.', 'b.....K.'];
/** the call at two in the morning: a friend shows his board; the others in small windows, as plain figures */
export function chessCall(g, w, h) {
  g.fillStyle = '#dfe5ea'; g.fillRect(0, 0, w, h); for (let i = 0; i < 17; i++) { g.fillStyle = i === 9 ? '#ffffff' : '#cdd4db'; g.beginPath(); g.roundRect(6 + i * w * 0.05, 3, w * 0.047, 14, 3); g.fill(); g.fillStyle = ['#d44638', '#e23b33', '#3a78c9', '#4aa64a', '#e48b2a'][i % 5]; g.fillRect(9 + i * w * 0.05, 7, 6, 6); } g.fillStyle = '#ffffff'; g.fillRect(0, 17, w, 15); g.fillStyle = '#aab2ba'; g.fillRect(70, 22, w * 0.42, 5);
  g.fillStyle = '#17191c'; g.fillRect(0, 32, w * 0.72, h - 110); g.fillStyle = '#2d3036'; g.fillRect(w * 0.72, 32, w * 0.28, h - 110);
  /* the shared screen: the board, a sea of blue lightning beside it */
  const sx = w * 0.035, sy = 58, sw = w * 0.665, sh = h - 148; g.fillStyle = '#0b1230'; g.fillRect(sx, sy, sw, sh); const n = g.createLinearGradient(sx, sy, sx + sw, sy + sh); n.addColorStop(0, '#0b1c5e'); n.addColorStop(0.55, '#0a1034'); n.addColorStop(1, '#05070f'); g.fillStyle = n; g.fillRect(sx, sy, sw, sh);
  const R = rng(7); for (const k of [0, 1]) { g.strokeStyle = k ? '#8fd0ff' : 'rgba(28,120,255,0.55)'; g.lineWidth = k ? 1.4 : 7; g.beginPath(); const Q = rng(7); for (let i = 0; i <= 40; i++) { const t = i / 40; g[i ? 'lineTo' : 'moveTo'](sx + sw * (0.66 + 0.34 * t), sy + sh * (0.98 - 0.42 * Math.sin(Math.min(1, t * 1.7) * 1.57) + 0.1 * Math.max(0, t - 0.6)) + (Q() - 0.5) * 14); } g.stroke(); }
  g.fillStyle = 'rgba(200,210,235,0.7)'; for (let i = 0; i < 8; i++) { g.fillRect(sx + 16, sy + 14 + i * 21, 24, 3.5); g.beginPath(); g.arc(sx + 8, sy + 16 + i * 21, 4, 0, 7); g.fill(); }
  const q = sh * 0.965 / 8, bx = sx + sw * 0.115, by = sy + 6; for (let r = 0; r < 8; r++) for (let c = 0; c < 8; c++) { g.fillStyle = r === 0 && c < 2 ? (c ? '#e4553f' : '#f27d67') : (r + c) % 2 ? '#7f93ad' : '#eef3f4'; g.fillRect(bx + c * q, by + r * q, q + 0.5, q + 0.5); const p = BOARD[r][c]; if (p !== '.') piece(g, p.toLowerCase(), bx + (c + 0.5) * q, by + (r + 0.93) * q, q * 0.86, p !== p.toLowerCase()); }
  g.fillStyle = '#f7b92f'; g.beginPath(); g.moveTo(bx + 1.1 * q, by + 0.4 * q); g.lineTo(bx + 0.72 * q, by + 0.4 * q); g.lineTo(bx + 0.72 * q, by + 0.26 * q); g.lineTo(bx + 0.48 * q, by + 0.52 * q); g.lineTo(bx + 0.72 * q, by + 0.78 * q); g.lineTo(bx + 0.72 * q, by + 0.64 * q); g.lineTo(bx + 1.1 * q, by + 0.64 * q); g.fill();
  g.fillStyle = '#ffffff'; g.fillRect(sx + sw * 0.66, sy + 8, sw * 0.27, 24); g.fillStyle = '#3a4048'; g.font = '11px sans-serif'; g.textAlign = 'center'; g.fillText('White to Move', sx + sw * 0.795, sy + 24); piece(g, 'p', sx + sw * 0.79, sy + sh * 0.27, 26, 0, '#e02b2b'); g.fillStyle = '#ffffff'; g.font = 'bold 17px sans-serif'; g.fillText('35', sx + sw * 0.79, sy + sh * 0.37); g.textAlign = 'left'; for (let i = 0; i < 36; i++) { g.fillStyle = i === 27 ? '#ff6a6a' : '#cfeac2'; g.fillRect(sx + sw * 0.695 + (i % 12) * 9, sy + sh * 0.41 + Math.floor(i / 12) * 13, 7, 7); }
  /* the others: a figure at a desk by a lit window, no face to it; two round marks */
  const tx = w * 0.73, tw = w * 0.26; g.fillStyle = '#8d8f92'; g.fillRect(tx, 58, tw, h * 0.235); g.fillStyle = '#c9cdd1'; g.fillRect(tx + tw * 0.72, 66, tw * 0.2, h * 0.12); g.fillStyle = '#4b453f'; g.fillRect(tx + tw * 0.45, 60, tw * 0.12, h * 0.09); g.fillStyle = '#9ccb2a'; g.beginPath(); g.ellipse(tx + tw * 0.5, 58 + h * 0.235, tw * 0.24, h * 0.08, 0, Math.PI, 0); g.fill(); g.fillStyle = '#c99a7d'; g.beginPath(); g.ellipse(tx + tw * 0.5, 58 + h * 0.115, tw * 0.09, h * 0.055, 0, 0, 7); g.fill(); g.fillStyle = '#1d1a19'; g.beginPath(); g.ellipse(tx + tw * 0.5, 58 + h * 0.082, tw * 0.1, h * 0.036, 0, 0, 7); g.fill();
  for (const [cy, c, t] of [[h * 0.52, '#ffffff', ''], [h * 0.715, '#6cbf1f', 'P']]) { g.fillStyle = c; g.beginPath(); g.arc(tx + tw * 0.5, cy, h * 0.066, 0, 7); g.fill(); if (t) { g.fillStyle = '#fff'; g.font = '30px sans-serif'; g.textAlign = 'center'; g.fillText(t, tx + tw * 0.5, cy + 10); g.textAlign = 'left'; } else { g.save(); g.beginPath(); g.arc(tx + tw * 0.5, cy, h * 0.066, 0, 7); g.clip(); g.fillStyle = '#1b3fae'; g.beginPath(); g.ellipse(tx + tw * 0.5, cy + 27, 24, 17, 0, 0, 7); g.fill(); g.fillStyle = '#d9b39a'; g.beginPath(); g.ellipse(tx + tw * 0.5, cy - 1, 9, 12, 0, 0, 7); g.fill(); g.fillStyle = '#17161a'; g.beginPath(); g.ellipse(tx + tw * 0.5, cy - 10, 10.5, 6.5, 0, 0, 7); g.fill(); g.restore(); } }
  g.fillStyle = '#ffffff'; g.fillRect(0, h - 78, w, 52); g.fillStyle = '#d7352b'; g.beginPath(); g.arc(w * 0.52, h - 53, 13, 0, 7); g.fill(); g.fillStyle = '#5a636c'; for (const x of [0.44, 0.48]) g.fillRect(w * x - 4, h - 57, 8, 8); g.font = '12px sans-serif'; g.fillText('Meeting details', 24, h - 48); g.fillStyle = '#ffffff'; g.fillRect(w * 0.74, 32, w * 0.25, 22); g.fillStyle = '#4a5158'; g.fillText('10:01 AM', w * 0.86, 47);
  taskbar(g, w, h, false, ['10:01 AM', '1/17/2021'], 9);
}
/** a chessman, drawn: k: which; (x, y): the middle of its foot; s: how tall; white or black */
function piece(g, k, x, y, s, white, own) {
  const f = own || (white ? '#f0cf4e' : '#4f5a69'), e = own ? '#8a1414' : white ? '#b48a1e' : '#2a313b'; g.save(); g.translate(x, y); g.scale(s, s); g.fillStyle = f; g.strokeStyle = e; g.lineWidth = 0.035; g.lineJoin = 'round';
  const P = pts => { g.beginPath(); pts.forEach(([a, b], i) => g[i ? 'lineTo' : 'moveTo'](a, -b)); g.closePath(); g.fill(); g.stroke(); }, C = (a, b, r) => { g.beginPath(); g.arc(a, -b, r, 0, 7); g.fill(); g.stroke(); };
  P([[-0.27, 0], [0.27, 0], [0.27, 0.08], [0.2, 0.13], [-0.2, 0.13], [-0.27, 0.08]]);
  if (k === 'p') { P([[-0.17, 0.13], [0.17, 0.13], [0.07, 0.42], [-0.07, 0.42]]); C(0, 0.55, 0.14); }
  else if (k === 'r') { P([[-0.18, 0.13], [0.18, 0.13], [0.14, 0.55], [-0.14, 0.55]]); P([[-0.22, 0.55], [0.22, 0.55], [0.22, 0.78], [0.11, 0.78], [0.11, 0.7], [0.05, 0.7], [0.05, 0.78], [-0.05, 0.78], [-0.05, 0.7], [-0.11, 0.7], [-0.11, 0.78], [-0.22, 0.78]]); }
  else if (k === 'b') { P([[-0.13, 0.13], [0.13, 0.13], [0.2, 0.36], [0.13, 0.6], [0, 0.8], [-0.13, 0.6], [-0.2, 0.36]]); C(0, 0.84, 0.045); g.strokeStyle = white ? e : '#dfe6ee'; g.beginPath(); g.moveTo(0.03, -0.42); g.lineTo(0.12, -0.6); g.stroke(); }
  else if (k === 'q') { P([[-0.17, 0.13], [0.17, 0.13], [0.3, 0.66], [0.15, 0.42], [0.1, 0.74], [0, 0.44], [-0.1, 0.74], [-0.15, 0.42], [-0.3, 0.66]]); for (const [a, b] of [[-0.3, 0.7], [0.3, 0.7], [-0.1, 0.79], [0.1, 0.79]]) C(a, b, 0.035); }
  else if (k === 'k') { P([[-0.17, 0.13], [0.17, 0.13], [0.3, 0.46], [0.2, 0.6], [0.05, 0.6], [0, 0.52], [-0.05, 0.6], [-0.2, 0.6], [-0.3, 0.46]]); P([[-0.035, 0.6], [0.035, 0.6], [0.035, 0.7], [0.1, 0.7], [0.1, 0.77], [0.035, 0.77], [0.035, 0.86], [-0.035, 0.86], [-0.035, 0.77], [-0.1, 0.77], [-0.1, 0.7], [-0.035, 0.7]]); }
  g.restore();
}
