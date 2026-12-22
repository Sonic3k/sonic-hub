/* What says somebody lives here: his washing on wire hangers on the curtain rod by the window, as it hung there in the
   early morning and in the evening (IMG_5050 of 25/2/2021, IMG_5056 of 26/2), stirring a little in the air; the grey backpack with its blue edges against the window end of the desk, its loose straps on the floor
   (IMG_4537), the other one, grey-green, an airline's tag on its handle, between the desk and the plastic chair (IMG_4532,
   IMG_2815); on the desk what lay there on 22/11 (IMG_4538): the thin carrier bag with a box in it standing on
   its handles, a yellow packet, a bottle of water, the router with its two flat aerials, his Switch in its dock, its red and blue controllers
   and their straps, the black power brick in its coil of lead, a letter over the edge; a heap of black lead on
   the plastic chair (IMG_4532). Numbers from plan.js. */
import * as THREE from 'three';
import * as P from './plan.js';
import { Builder, part } from '../../engine/kit.js';
import { M } from '../../engine/tex.js';
import { rbox, soft, tube, ribbon, lathe, cloth, waves, card, slab, plate, perlin } from './shapes.js';
import { PRINTS, SCREENS } from './tech.js';
import { mask, smoothie, papers, deskLate, socks, floorLate, counterLate, bedLate } from './moments.js';
import { washingMats } from './cloths.js';

const { W, ROD, DESK, MONO, WASHING } = P;

/** a wire hanger hooked on the rod, built about the hook, as a group of its own (it sways); zH: how far out its wire hangs */
function hung(scene, shared, wire, at, zH = 0.034, ry = 0) {
  const grp = new THREE.Group(); grp.position.set(at[0], ROD.y, at[1]); grp.rotation.order = 'YXZ'; grp.rotation.y = ry; grp.name = 'hanger';
  const b = new Builder(shared), yN = -0.075, yS = -0.15, half = 0.19;
  /* a hook over the rod, the wire down to the neck, out along both shoulders and the bar across */
  tube(b, wire, [[0.0, 0.0, -0.012], [0.0, 0.022, -0.012], [0.0, 0.03, 0.0], [0.0, 0.02, 0.012], [0.0, -0.03, 0.022], [0.0, -0.065, zH]], 0.0018, { smooth: true, seg: 14, radial: 5, caps: false });
  tube(b, wire, [[0, -0.065, zH], [0, yN, zH], [-half, yS, zH], [half, yS, zH], [0, yN, zH]], 0.0019, { bend: 0.012, radial: 5 });
  b.build(grp);
  scene.add(grp);
  return grp;
}

/* the grey backpack: its padded back and straps towards the room, leaning with its head on the desk's window end; the
   straps dark, pale mesh let into their lower half with a flash of bright blue along its inner side; the webbing of its belt and buckles trailing
   on the floor (IMG_4537) */
function packGrey(b, m) {
  /* its own frame: x across it, z from its padded back (−z) to its pockets; the back towards the room and the bed */
  b.push(2.845, 0, 0.626, 283);
  const L = 0.13, H = 0.5, at = (x, y, z) => [x, y, z + L * (y / H)];
  soft(b, m.pack, -0.138, 0.004, -0.085, 0.138, H, 0.1, { r: 0.07, bulge: 0.05, crown: 0.02, lean: [0, L], step: 0.04, wobble: 0.007, seed: 21, uv: [0.05, 0.05], fn: (x, y, z) => [x * (1 - 0.14 * Math.max(0, y / 0.25) ** 2), y, z] });
  soft(b, m.pack, -0.112, 0.03, 0.06, 0.112, 0.31, 0.165, { r: 0.045, pinch: 0.25, lean: [0, L * 0.55], step: 0.04, wobble: 0.004, seed: 23, uv: [0.05, 0.05] });
  /* the ribbed foam of its back */
  for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { const x = s * (0.026 + k * 0.0245), u = k / 3; tube(b, m.packRib, [at(x * 0.42, 0.462 - 0.012 * k, -0.086), at(x * 0.72, 0.37, -0.099), at(x * 1.0, 0.255, -0.104), at(x * 1.08, 0.15 + 0.02 * u, -0.1), at(x * 1.0, 0.1 + 0.035 * u, -0.09)], 0.0118, { smooth: true, seg: 18, radial: 8 }); }
  soft(b, m.packSlate, -0.108, 0.058, -0.101, 0.108, 0.108, -0.078, { r: 0.009, lean: [0, 0.012], step: 0.03, uv: [0.05, 0.05], seed: 24, wobble: 0.003 });
  /* the straps, webbing below */
  for (const s of [-1, 1]) {
    const path = [at(s * 0.03, 0.485, -0.07), at(s * 0.052, 0.45, -0.125), at(s * 0.068, 0.35, -0.155), at(s * 0.077, 0.24, -0.16), at(s * 0.08, 0.14, -0.145)], out = [s * 0.35, 0.1, -1];
    const c = new THREE.CatmullRomCurve3(path.map(p => new THREE.Vector3(...p)), false, 'centripetal'), bit = (a, z, dx, dz, w = () => dx) => Array.from({ length: 8 }, (_, k) => { const f = a + (z - a) * k / 7, p = c.getPointAt(f); const d = w(k / 7); return [p.x + d, p.y, p.z + dz + d * s * 0.35]; });
    ribbon(b, m.packDark, path, 0.056, out, { th: 0.013, seg: 26 });
    /* (a black band of rubber across it, a blue patch, the pale mesh with the blue along its inner side, a blue tip over the buckle) */
    ribbon(b, m.black, bit(0.3, 0.345, 0, -0.002), 0.052, out, { th: 0.013, seg: 4 }); ribbon(b, m.packMesh, bit(0.36, 0.42, s * 0.006, -0.0036), 0.036, out, { th: 0.012, seg: 4 }); ribbon(b, m.strapBlue, bit(0.4, 0.5, -s * 0.004, -0.0044), 0.036, out, { th: 0.012, seg: 5 });
    ribbon(b, m.packMesh, bit(0.47, 0.84, s * 0.005, -0.0038), 0.038, out, { th: 0.012, seg: 16 }); ribbon(b, m.strapBlue, bit(0.46, 0.86, 0, -0.0046, t => -s * (0.0145 - 0.003 * t)), 0.0125, out, { th: 0.012, seg: 16 }); ribbon(b, m.strapBlue, bit(0.8, 1.0, 0, -0.0042), 0.036, out, { th: 0.012, seg: 8 });
    rbox(b, m.black, s * 0.08 - 0.02, 0.108, -0.13, s * 0.08 + 0.02, 0.142, -0.108, 0.005); rbox(b, m.black, s * 0.08 - 0.012, 0.09, -0.128, s * 0.08 + 0.012, 0.112, -0.112, 0.004);
    ribbon(b, m.webbing, [at(s * 0.08, 0.13, -0.145), at(s * 0.09, 0.07, -0.15), at(s * 0.096, 0.03, -0.1)], 0.024, out, { th: 0.002 });
  }
  tube(b, m.webbing, [at(-0.045, 0.485, -0.02), at(-0.028, 0.53, -0.03), at(0.028, 0.53, -0.03), at(0.045, 0.485, -0.02)], 0.007, { smooth: true, radial: 8 });
  /* a tag, white and orange, on its head */
  cloth(b, m.tagWhite, (s, t) => at(-0.05 + s * 0.045, 0.49 - t * 0.045, -0.115 - 0.02 * t + 0.006 * Math.sin(s * 4)), 5, 4, { flip: true }); cloth(b, m.tagOrange, (s, t) => at(-0.044 + s * 0.03, 0.478 - t * 0.022, -0.119 - 0.02 * t + 0.006 * Math.sin(s * 3 + 0.4)), 4, 3, { flip: true });
  b.pop();
  /* the loose ends on the floor */
  const flat = (pts, w = 0.024) => ribbon(b, m.webbing, pts, w, [0, 1, 0.02], { th: 0.0022, step: 0.012 });
  flat([[2.69, 0.105, 0.575], [2.683, 0.05, 0.56], [2.668, 0.012, 0.535], [2.64, 0.006, 0.527], [2.605, 0.008, 0.541]]);
  flat([[2.7, 0.1, 0.6], [2.7, 0.055, 0.622], [2.678, 0.016, 0.65], [2.616, 0.006, 0.698], [2.511, 0.007, 0.801]]);
  flat([[2.705, 0.095, 0.655], [2.688, 0.05, 0.69], [2.66, 0.014, 0.724], [2.628, 0.008, 0.71], [2.618, 0.012, 0.65], [2.614, 0.018, 0.618]]);
  flat([[2.71, 0.1, 0.725], [2.716, 0.05, 0.77], [2.69, 0.012, 0.81], [2.65, 0.006, 0.846], [2.606, 0.008, 0.878]]);
  flat([[2.715, 0.085, 0.72], [2.71, 0.035, 0.775], [2.692, 0.008, 0.83], [2.67, 0.005, 0.905], [2.648, 0.007, 0.976]]);
  flat([[2.8, 0.1, 0.72], [2.814, 0.05, 0.735], [2.8, 0.012, 0.765], [2.765, 0.006, 0.785], [2.735, 0.02, 0.77]]);
  b.solid(2.69, 0, 0.47, 2.95, 0.5, 0.79);
}

/* the other: grey-green, taller than it is wide. Its shape and what is sewn on it were read off IMG_2815 (its front, from the head down to the floor) and IMG_4532 (its side), each laid on this very shape by its own camera:
   a front whose middle panel is narrow by the waist and widens to its head and foot; either side of that a black wedge, its point up, and below it a round-shouldered black pocket with a cord across; a zip round
   the front, another round the whole of it farther back (on 20/11 it stood open on the side towards the bed, something with a silver edge in it); a pocket at each side with a black hem; the airline's paper strip
   round its handle. In November its back and its straps faced the room (IMG_4521, IMG_4532, IMG_4539), in March its front */
const curve = q => { const n = q.length, m = q.map((p, i) => { const a = q[Math.max(0, i - 1)], c = q[Math.min(n - 1, i + 1)]; return (c[1] - a[1]) / (c[0] - a[0]); }); return y => { let i = 0; while (i < n - 2 && y > q[i + 1][0]) i++; const h = q[i + 1][0] - q[i][0], t = Math.max(0, Math.min(1, (y - q[i][0]) / h)), a = t * t * (3 - 2 * t); return q[i][1] * (1 - a) + q[i + 1][1] * a + h * (m[i] * t * (1 - t) ** 2 + m[i + 1] * t * t * (t - 1)); }; };
const PACK = {
  wide: curve([[0, 0.098], [0.03, 0.113], [0.08, 0.121], [0.2, 0.125], [0.33, 0.123], [0.38, 0.117], [0.415, 0.106], [0.437, 0.088], [0.452, 0.062], [0.4595, 0.033], [0.462, 0.004]]),
  fore: curve([[0, 0.078], [0.03, 0.1], [0.08, 0.112], [0.2, 0.114], [0.3, 0.106], [0.36, 0.089], [0.41, 0.066], [0.437, 0.047], [0.452, 0.032], [0.4595, 0.019], [0.462, 0.004]]),
  back: curve([[0, 0.08], [0.03, 0.092], [0.08, 0.097], [0.38, 0.097], [0.42, 0.09], [0.44, 0.077], [0.452, 0.06], [0.4595, 0.037], [0.462, 0.004]]),
};
function packGreen(b, m, at) {
  b.push(at.x, 0, at.z, at.h);
  const { wide, fore, back } = PACK, E = 3.6, N1 = perlin(31), N2 = perlin(57), lean = at.straps ? -0.065 : 0, pw = (v, e) => Math.sign(v) * Math.abs(v) ** e, H = 0.0008;
  const dent = (v, c, w) => Math.exp(-(((v - c) / w) ** 2)), deep = (z, y) => (z < 0 ? fore : back)(y);
  /* a place on its skin and the way out of it there; `up`: how far off it. The cloth is not taut: it swells and gives a little everywhere, and sags in short creases beside the wedges */
  const off = ([x, y, z], up = 0) => {
    const w = wide(y), d = deep(z, y), a = Math.abs(x / w), c = Math.abs(z / d), v = Math.min(0.4615, Math.max(H, y)); let nx = pw(x / w, E - 1) / w, nz = pw(z / d, E - 1) / d, ny = -(a ** E * (wide(v + H * 0.5) - wide(v - H * 0.5)) / H / w + c ** E * (deep(z, v + H * 0.5) - deep(z, v - H * 0.5)) / H / d); const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    const s = Math.abs(x), k = z < 0 ? 1 : 0, e = up + 0.0032 * N1(x * 10 + z * 7, y * 9) + 0.0014 * N2(x * 24 - z * 18, y * 21) - k * (0.0042 * dent(y, 0.243 + (0.105 - s) * 0.25, 0.005) * dent(s, 0.104, 0.011) + 0.003 * dent(y, 0.316, 0.005) * dent(s, 0.096, 0.007) + 0.0036 * dent(y, 0.295 - (s - 0.03) * 0.12, 0.005) * dent(s, 0.036, 0.02) + 0.002 * dent(y, 0.22, 0.012) * dent(s, 0.03, 0.02));
    return [x + nx * e, y + ny * e, z + nz * e + lean * y];
  };
  const front = (x, y, up) => off([x, y, -fore(y) * Math.max(0, 1 - Math.abs(x / wide(y)) ** E) ** (1 / E)], up), side = (g, z, y, up) => off([g * wide(y) * Math.max(0, 1 - Math.abs(z / deep(z, y)) ** E) ** (1 / E), y, z], up);
  const over = (x, z, up) => { let lo = 0.3, hi = 0.4619; for (let k = 0; k < 26; k++) { const y = (lo + hi) / 2; if (Math.abs(x / wide(y)) ** E + Math.abs(z / deep(z, y)) ** E < 1) lo = y; else hi = y; } return off([x, lo, z], up); };
  const skin = (rows, mat) => cloth(b, mat, (s, t) => { const y = rows[Math.round(t * (rows.length - 1))], a = Math.PI / 2 + s * Math.PI * 2, c = Math.cos(a), q = Math.sin(a), r = (Math.abs(c / wide(y)) ** E + Math.abs(q / deep(q, y)) ** E) ** (-1 / E); return off([r * c, y, r * q]); }, 112, rows.length - 1, { uvAt: (s, t) => [s * 14, rows[Math.round(t * (rows.length - 1))] / 0.05] });
  skin([0, 0.004, 0.012, 0.022, 0.034], m.nylonBlack); skin([0.034, 0.05, 0.075, 0.1, 0.13, 0.16, 0.185, 0.205, 0.22, 0.232, 0.24, 0.248, 0.26, 0.275, 0.287, 0.295, 0.303, 0.311, 0.319, 0.33, 0.35, 0.37, 0.385, 0.4, 0.412, 0.422, 0.431, 0.439, 0.446, 0.4515, 0.4555, 0.4585, 0.4605, 0.4617], m.packB);
  const line = (mat, r, pts, o = {}) => tube(b, mat, pts, r, { smooth: true, radial: 6, seg: 72, ...o }), both = f => { f(1); f(-1); };
  /* the middle panel's seams, out of its waist to the foot and up along the wedge to the head's zip; the zip round the front; the one round all of it; the one along the back */
  both(g => line(m.strapBlack, 0.0012, [[0.034, 0.012], [0.029, 0.05], [0.025, 0.09], [0.022, 0.13], [0.0212, 0.17], [0.025, 0.2], [0.031, 0.222], [0.0365, 0.24], [0.046, 0.262], [0.058, 0.301], [0.073, 0.351], [0.0845, 0.392], [0.0865, 0.415], [0.084, 0.432]].map(([x, y]) => front(g * x, y, 0.0004)), { seg: 90 }));
  { const half = [[0.105, 0.036], [0.11, 0.07], [0.1115, 0.11], [0.1135, 0.15], [0.1135, 0.25], [0.1115, 0.3], [0.1085, 0.35], [0.1045, 0.38], [0.0985, 0.402], [0.0905, 0.42], [0.08, 0.434], [0.066, 0.4452], [0.045, 0.4532], [0.022, 0.4572]]; line(m.zip, 0.0025, [...half.map(([x, y]) => front(x, y, 0.0004)), front(0, 0.4582, 0.0004), ...half.map(([x, y]) => front(-x, y, 0.0004)).reverse()], { seg: 200 }); }
  const round = (z, top, r, skip) => { const up = g => z.map(([y, q]) => side(g, q, y, 0.0004)), head = [0.085, 0.065, 0.045, 0.02, 0, -0.02, -0.045, -0.065, -0.085].map(x => over(x, top, 0.0004)); if (skip) line(m.zip, r, [...up(1), ...head], { seg: 150 }); else line(m.zip, r, [...up(1), ...head, ...up(-1).reverse()], { seg: 220 }); };
  round([[0.05, 0.027], [0.12, 0.027], [0.2, 0.027], [0.33, 0.027], [0.37, 0.027], [0.4, 0.022], [0.425, 0.013], [0.436, 0.008]], 0.005, 0.0027, at.open);
  if (at.open) {
    /* the mouth of the middle zip, gaping towards the bed; in it something flat with a silver edge (IMG_4532: 20/11) */
    const L = curve([[0.272, 0.0273], [0.3, 0.025], [0.33, 0.0225], [0.355, 0.0175], [0.385, 0.0115], [0.41, 0.006], [0.43, 0.001], [0.448, -0.004]]), R = curve([[0.272, 0.0277], [0.3, 0.031], [0.33, 0.036], [0.355, 0.0415], [0.385, 0.0465], [0.41, 0.04], [0.43, 0.028], [0.448, 0.015]]);
    cloth(b, m.nylonBlack, (s, t) => { const y = 0.272 + 0.176 * t; return side(-1, R(y) + (L(y) - R(y)) * s, y, 0.0012); }, 6, 24, { U: 0.6, V: 3 }); for (const q of [L, R]) line(m.zip, 0.0021, Array.from({ length: 12 }, (_, k) => { const y = 0.272 + 0.176 * k / 11; return side(-1, q(y), y, 0.001); }));
    cloth(b, m.packSlate, (s, t) => { const y = 0.352 + 0.056 * t; return side(-1, 0.036 - 0.016 * t - (0.004 + 0.02 * t) * s, y - 0.004 * s * t, 0.0018); }, 4, 8, { cast: false }); line(m.greyMetal, 0.0013, [[0.348, 0.0375], [0.372, 0.0335], [0.395, 0.0298], [0.4065, 0.0245], [0.4155, 0.0145], [0.4225, 0.0035]].map(([y, z]) => side(-1, z, y, 0.0024)), { seg: 24 });
  }
  /* the wedges, the pockets under them, each pocket's stitched brow and its cord */
  const xr = curve([[0.24, 0.0375], [0.26, 0.0465], [0.3, 0.0588], [0.35, 0.0738], [0.391, 0.0846]]), xl = curve([[0.24, 0.05], [0.2435, 0.071], [0.253, 0.083], [0.27, 0.089], [0.3, 0.091], [0.36, 0.091], [0.38, 0.0885], [0.391, 0.0852]]);
  const pr = curve([[0.041, 0.031], [0.06, 0.0285], [0.09, 0.026], [0.13, 0.0232], [0.17, 0.0225], [0.19, 0.0252]]), pl = curve([[0.041, 0.05], [0.045, 0.063], [0.055, 0.072], [0.075, 0.081], [0.1, 0.0865], [0.12, 0.0885], [0.14, 0.089], [0.158, 0.0865], [0.172, 0.077], [0.183, 0.0615], [0.189, 0.042], [0.19, 0.03]]);
  both(g => {
    const patch = (lo, hi, a, c, nv, puff) => cloth(b, m.nylonBlack, (s, t) => { const y = lo + (hi - lo) * t, u = g > 0 ? s : 1 - s, A = a(y), C = c(y); return front(g * (A + (C - A) * u), y, 0.0012 + puff * Math.sin(Math.PI * s) * Math.sin(Math.PI * Math.min(1, t * 1.02))); }, 12, nv, { U: 1.4, V: 3 });
    patch(0.24, 0.391, xr, xl, 30, 0.0015); patch(0.041, 0.19, pr, pl, 34, 0.003);
    line(m.strapBlack, 0.0011, [[0.0255, 0.1985], [0.045, 0.1985], [0.06, 0.1945], [0.077, 0.185], [0.0895, 0.172], [0.0965, 0.156], [0.0975, 0.135], [0.095, 0.105], [0.088, 0.075]].map(([x, y]) => front(g * x, y, 0.0004)));
    line(m.strapBlack, 0.0011, [[0.0242, 0.113], [0.032, 0.1105], [0.042, 0.1098], [0.0505, 0.1125], [0.0535, 0.118], [0.05, 0.1225]].map(([x, y]) => front(g * x, y, 0.0052)));
    /* the pocket at the side, its mouth held by a black hem */
    const pouch = (s, t) => { const z = g * (s * 2 - 1) * 0.062, y = 0.006 + 0.17 * t, k = Math.max(0, (t - 0.32) / 0.68); return side(g, z, y, 0.0018 + 0.02 * k * k * (3 - 2 * k) * (1 - Math.abs(s * 2 - 1) ** 2.6)); };
    cloth(b, m.packB, pouch, 18, 16, { U: 2.5, V: 3.4 }); line(m.nylonBlack, 0.0034, Array.from({ length: 13 }, (_, k) => pouch(k / 12, 1))); cloth(b, m.nylonBlack, (s, t) => { const p = pouch(s, 1), q = side(g, g * (s * 2 - 1) * 0.062, 0.17); return p.map((v, i) => v + (q[i] - v) * t - (i === 1 ? 0.004 : 0)); }, 18, 2, { U: 2, V: 0.4 });
  });
  /* its handle, the airline's paper strip round it: in November both its ends out, one over the head towards the bed, one standing up behind; by March worn down to a flap that lay over the head (IMG_2815) */
  const hz = 0.1 + lean * 0.45; ribbon(b, m.strapBlack, [[-0.038, 0.428, hz - 0.012], [-0.035, 0.452, hz - 0.002], [-0.016, 0.469, hz], [0.016, 0.469, hz], [0.035, 0.452, hz - 0.002], [0.038, 0.428, hz - 0.012]], 0.018, [0, 0.45, 1], { th: 0.006, seg: 26 });
  if (at.straps) {
    cloth(b, m.tagWhite, (s, t) => { const a = s * 5.4 + 0.3, r = 0.0085 + 0.0025 * s; return [0.012 + (t - 0.5) * 0.048, 0.4675 + Math.cos(a) * r, hz - Math.sin(a) * r]; }, 18, 2);
    cloth(b, m.tagWhite, (s, t) => [0.004 + 0.084 * s + 0.004 * t, 0.4775 - 0.052 * s ** 1.7 + 0.0022 * Math.sin(s * 7) + 0.004 * t * (1 - t), hz + 0.004 - (0.056 + 0.008 * s) * t - 0.01 * s], 14, 4); cloth(b, m.tagWhite, (s, t) => [0.008 - 0.05 * s, 0.476 + 0.022 * s - 0.018 * s * s, hz - 0.012 - 0.048 * t + 0.012 * s], 8, 3);
  } else {
    /* (its four corners out of the picture, taken for a strip 54 mm wide; doubled, its long creases across it) */
    const Q = [[0.0047, 0.4925, 0.1218], [-0.0096, 0.4745, 0.0718], [0.0434, 0.4575, 0.0673], [0.0496, 0.469, 0.1176]], flap = (s, t, up) => [0, 1, 2].map(k => (Q[0][k] * (1 - t) + Q[1][k] * t) * (1 - s) + (Q[3][k] * (1 - t) + Q[2][k] * t) * s + (k === 1 ? up + 0.0042 * Math.sin(Math.PI * s) + 0.0011 * Math.sin(t * 17) + 0.0016 * Math.sin(t * 6 + 1) * (1 - s) : 0));
    cloth(b, m.tagWhite, (s, t) => flap(s, t, 0.0016 * (1 - s) + 0.0005), 10, 16); cloth(b, m.tagWhite, (s, t) => flap(s, t, -0.0016 * (1 - s) - 0.0005), 10, 16); cloth(b, m.tagWhite, (s, t) => { const a = -Math.PI / 2 - s * Math.PI, p = flap(0, t, 0); return [p[0] + Math.cos(a) * 0.004, p[1] + Math.sin(a) * 0.0021, p[2]]; }, 8, 8);
  }
  if (at.straps) {
    /* the evening he came it stood with its back to the room (IMG_4521, IMG_4522, IMG_4523): a pad of mesh, two broad slate straps bowed out from it, narrower towards their buckles by the floor */
    soft(b, m.packSlate, -0.105, 0.05, 0.068, 0.105, 0.36, 0.098, { r: 0.012, lean: [0, -0.024], step: 0.03, uv: [0.05, 0.05], seed: 36, wobble: 0.004 });
    for (const s of [-1, 1]) {
      const path = [[s * 0.045, 0.415, 0.052], [s * 0.056, 0.4, 0.094], [s * 0.07, 0.33, 0.126], [s * 0.078, 0.24, 0.143], [s * 0.088, 0.15, 0.152], [s * 0.112, 0.075, 0.158], [s * 0.128, 0.042, 0.159]], out = [s * 0.25, 0.12, 1];
      ribbon(b, m.packSlate, path, 0.066, out, { th: 0.014, seg: 30 }); const c = new THREE.CatmullRomCurve3(path.map(p => new THREE.Vector3(...p)), false, 'centripetal'), edge = d => Array.from({ length: 16 }, (_, k) => { const p = c.getPointAt(0.06 + 0.9 * k / 15); return [p.x + d, p.y, p.z + 0.0065 - d * s * 0.25]; });
      for (const d of [-0.031, 0.031]) tube(b, m.strapBlack, edge(d), 0.0028, { smooth: true, radial: 5, seg: 34 });
      rbox(b, m.black, s * 0.129 - 0.021, 0.014, 0.146, s * 0.129 + 0.021, 0.046, 0.168, 0.005); rbox(b, m.strapBlack, s * 0.12 - 0.017, 0.044, 0.1505, s * 0.12 + 0.017, 0.064, 0.166, 0.004);
    }
  }
  b.pop(); b.solid(at.x - 0.135, 0, at.z - 0.13, at.x + 0.135, 0.45, at.z + 0.13);
  const web = (pts, up = [0, 1, 0.05], w = 0.024) => ribbon(b, m.strapBlack, pts, w, up, { th: 0.0022, step: 0.012 });
  if (!at.straps) {
    /* the ends of its straps, come out from behind at the corner by the bed: one stood on its edge on the floor in a long loop, a narrow one standing off the pack's foot (IMG_2815, point by point by its camera) */
    const loop = [[2.79, 2.392], [2.768, 2.377], [2.7475, 2.356], [2.7274, 2.3345], [2.712, 2.3235], [2.6985, 2.3255], [2.686, 2.3405], [2.6795, 2.3545], [2.679, 2.3705], [2.6845, 2.388], [2.693, 2.405], [2.7045, 2.417], [2.722, 2.4245], [2.744, 2.424], [2.768, 2.418]];
    ribbon(b, m.strapBlack, loop.map(([x, z], k) => [x, 0.0135 + 0.0012 * Math.sin(k * 1.7), z]), 0.024, loop.map((p, k) => { const q = loop[Math.max(0, k - 1)], r = loop[Math.min(loop.length - 1, k + 1)], l = Math.hypot(r[0] - q[0], r[1] - q[1]); return [-(r[1] - q[1]) / l, 0.22 * Math.sin(k * 0.9), (r[0] - q[0]) / l]; }), { th: 0.0022, step: 0.008 });
    web([[2.735, 0.128, 2.322], [2.71, 0.12, 2.35], [2.7015, 0.106, 2.357], [2.7005, 0.09, 2.3465], [2.7045, 0.066, 2.332], [2.7142, 0.042, 2.319], [2.7275, 0.022, 2.3115], [2.75, 0.012, 2.312]], [0.55, 0.35, 0.6], 0.0085); return;
  }
  /* what hangs from the buckles, the loose ends out over the floor: where each was on the morning of 22/11 (IMG_4538, IMG_4539), and the evening he came */
  if (at.h < 10) { web([[2.98, 0.03, 2.37], [2.972, 0.012, 2.385], [2.945, 0.006, 2.41], [2.905, 0.0055, 2.447], [2.862, 0.005, 2.478], [2.832, 0.005, 2.494]]); web([[2.725, 0.03, 2.355], [2.735, 0.012, 2.385], [2.752, 0.006, 2.42], [2.775, 0.012, 2.435], [2.787, 0.03, 2.425], [2.783, 0.045, 2.4], [2.765, 0.05, 2.385]], [0.5, 0.2, 1], 0.02); web([[2.722, 0.02, 2.35], [2.7, 0.008, 2.352], [2.675, 0.0055, 2.359], [2.643, 0.005, 2.37]]); return; }
  web([[2.592, 0.045, 2.33], [2.566, 0.085, 2.325], [2.554, 0.128, 2.315], [2.572, 0.15, 2.3], [2.6, 0.13, 2.295], [2.612, 0.09, 2.31]], [0.2, 0.1, 1]); web([[2.59, 0.022, 2.335], [2.566, 0.011, 2.37], [2.52, 0.0065, 2.425], [2.468, 0.0085, 2.474], [2.408, 0.006, 2.536]]);
  web([[2.846, 0.045, 2.392], [2.886, 0.075, 2.41], [2.927, 0.118, 2.42], [2.92, 0.158, 2.405], [2.88, 0.15, 2.39], [2.856, 0.1, 2.388]], [0.1, 0.1, 1]); web([[2.835, 0.02, 2.396], [2.79, 0.009, 2.424], [2.74, 0.006, 2.447], [2.69, 0.0085, 2.46], [2.645, 0.006, 2.474]]);
}

/** now: the phase the room is in (phases.js) */
export function buildLife(b, m, scene, shared, now) {
  /* ── his washing on the rod (groups of their own: they move), as it hung there on 25 and 26/2/2021 (IMG_5050, IMG_5056): black shorts
     in front of a teal T-shirt, two small things farther along; an empty hanger or two (IMG_5007). By day, on 22/11/2020, there
     was nothing on it (IMG_4537). The clothes themselves are cloth that was let fall (linen.js): they come after ── */
  const white = M.plain('#f2f2ef', 0.4, 0.3), black = M.plain('#1c1c1e', 0.42, 0.2);
  const on = {}, hangers = Object.entries(now.washing ? WASHING : {}).map(([k, q]) => (on[k] = hung(scene, shared, k === 'b' || k === 'spare' ? black : white, [q.x, ROD.z], 0.034, q.ry * Math.PI / 180)));

  packGrey(b, m); packGreen(b, m, now.pack);
  if (now.desk === 'bare') { deskBare(b, m); return still(hangers, on); }
  if (now.desk === 'late') { deskLate(b, m, (x, z) => router(b, m, x, z, true, [[0.067, -0.0455], [0.066, 0.0455]])); socks(b, m, now.mono); floorLate(b, m); counterLate(b, m); bedLate(b, m); return still(hangers, on); }

  const dy = DESK.h, lead = (pts, r = 0.0024, c = m.cable) => tube(b, c, pts, r, { smooth: true, step: 0.012, radial: 6 });
  /* ── the carrier bag, measured on IMG_4538 and IMG_4539: thin milky film, as wide as a hand is long, its head drawn over to the left where its two handles stand up
     and meet; in it a flat box, dark red and blue with yellow letters, some lead; a red print on its far side ── */
  b.push(2.875, dy, 1.53, 3);
  rbox(b, m.boxBlue, -0.075, 0.002, -0.05, 0.073, 0.044, 0.055, 0.002); card(b, m.prints, 0.148, 0.042, -0.001, 0.023, 0.0558, { atlas: PRINTS.box });
  b.pop();
  lead([[2.8, dy + 0.082, 1.5], [2.83, dy + 0.105, 1.5], [2.86, dy + 0.08, 1.47], [2.88, dy + 0.102, 1.5], [2.91, dy + 0.08, 1.5], [2.88, dy + 0.096, 1.45], [2.84, dy + 0.08, 1.44], [2.82, dy + 0.1, 1.47]], 0.002);
  soft(b, m.dark, 2.815, dy + 0.045, 1.47, 2.86, dy + 0.082, 1.51, { r: 0.007, step: 0.02, ny: 3 });
  /* (its film: two sheets, the near one and the far one, meeting at its sides; how wide it is at each height and every crease is read off IMG_4538 (data/bag, world/avida-cebu-t2/bag.webp), so each point lies on the line of sight it has there) */
  { const EYE = [2.523, 1.364, 4.578], X0 = 2.745, Y0 = 0.563, Z = 1.5, wv = waves(33, 8), line = (y, q) => { let i = 0; while (i < q.length - 2 && y > q[i + 1][0]) i++; const [a, u] = q[i], [c, v] = q[i + 1]; return u + (v - u) * Math.min(1, Math.max(0, (y - a) / (c - a))); };
    const left = [[0, 25], [12, 7.5], [45, 4], [112, 5], [178, 12.5], [228, 24], [291, 35], [324, 45], [333, 52], [336.6, 57]], right = [[0, 225], [12, 241], [45, 242.5], [74, 238], [112, 226], [149, 214], [178, 197.5], [216, 177], [256, 155], [282, 141], [308, 126], [327, 105], [336.6, 80]];          // (millimetres on the plane: from its foot, from its left)
    const mid = [[0, 1.507], [105, 1.502], [155, 1.492], [210, 1.474], [245, 1.462], [337, 1.457]], deep = [[0, 0.118], [40, 0.128], [95, 0.122], [155, 0.095], [210, 0.05], [245, 0.026], [315, 0.017], [337, 0.004]];
    for (const s of [-1, 1]) cloth(b, m.bagMilk, (u, t) => { const h = 1 + 335.6 * t, l = line(h, left), r = line(h, right), e = u * 2 - 1, z = line(h, mid) + s * (line(h, deep) * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(e), 2.7)), 1 / 2.7) + 0.005 * (1 - e * e) * wv(u * 4 + s, t * 4)), k = (z - EYE[2]) / (Z - EYE[2]); return [EYE[0] + (X0 + (l + (r - l) * u) / 1000 - EYE[0]) * k, Math.max(dy + 0.001, EYE[1] + (Y0 + h / 1000 - EYE[1]) * k), z]; }, 28, 38, { flip: s > 0, uvAt: (u, t) => { const h = 1 + 335.6 * t, l = line(h, left), r = line(h, right); return [(l + (r - l) * u) / 250, h / 345]; } }); }
  /* ── the packet, yellow, lying on the router's end, puffed and torn open; the router: black, finned, its two flat aerials ── */
  soft(b, m.prints2, 2.992, dy + 0.022, 1.45, 3.162, dy + 0.044, 1.57, { r: 0.006, pinch: 0.75, wobble: 0.011, seed: 8, ry: 9, step: 0.011, ny: 4, rx: 27, atlas: PRINTS.snack });
  router(b, m, 3.062, 1.345);
  /* ── the bottle: clear, ribbed, its label blue and white with a mountain, a blue cap; half full ── */
  const wx = 3.105, wz = 1.02;
  lathe(b, m.bottle, [[0.001, 0.002], [0.024, 0.0], [0.0285, 0.006], [0.0298, 0.02], [0.028, 0.026], [0.0298, 0.033], [0.028, 0.04], [0.0298, 0.047], [0.0298, 0.054], [0.028, 0.061], [0.0298, 0.068], [0.0298, 0.09], [0.0285, 0.094], [0.0285, 0.136], [0.0298, 0.14], [0.027, 0.15], [0.018, 0.162], [0.0128, 0.167], [0.0128, 0.176]], wx, dy, wz, { seg: 30, cast: false });
  lathe(b, m.prints, [[0.0291, 0.097], [0.0291, 0.134]], wx, dy, wz, { seg: 30, atlas: PRINTS.water, ry: -60 }); b.cyl(m.cap, wx, dy + 0.169, wz, 0.0148, 0.018, { seg: 20 });

  /* ── the controllers: blue and red, each a rounded bar with its stick and four buttons; the red straps ── */
  const joy = (x, z, ry, mat, up) => { b.push(x, dy, z, ry); rbox(b, mat, -0.0175, 0.001, -0.051, 0.0175, 0.015, 0.051, 0.0065, { seg: 3 }); b.cyl(m.black, 0, 0.0145, up ? -0.024 : 0.012, 0.0085, 0.005, { seg: 14 }); b.cyl(m.dark, 0, 0.019, up ? -0.024 : 0.012, 0.0065, 0.0025, { seg: 14 }); for (const [a, c] of [[0, 0.0085], [0, -0.0085], [0.0085, 0], [-0.0085, 0]]) b.cyl(m.dark, a, 0.0148, (up ? 0.012 : -0.022) + c, 0.0034, 0.0022, { seg: 8 }); b.pop(); };
  joy(2.876, 1.688, 157, m.joyBlue, true); joy(3.079, 1.64, 165, m.joyRed, false);
  /* (a bright red strap, flat, in four loose turns and a tail: IMG_4538) */
  { const p = []; for (let k = 0; k <= 60; k++) { const a = k / 60 * Math.PI * 2 * 3.6 + 2.2, g = 1 + 0.12 * Math.sin(k * 0.9); p.push([2.788 + Math.cos(a) * 0.026 * g + 0.004 * Math.sin(k * 0.37), dy + 0.006 + 0.0042 * (k / 60 * 3.6), 1.797 + Math.sin(a) * 0.052 * g]); } p.push([2.812, dy + 0.02, 1.86], [2.835, dy + 0.013, 1.885], [2.868, dy + 0.007, 1.873], [2.885, dy + 0.005, 1.848]);
    ribbon(b, m.bandRed, p, 0.0125, [0.15, 1, 0.1], { th: 0.0022, seg: 190 }); }
  /* ── the power brick, its lead in a coil; white leads; the adapters by the wall ── */
  rbox(b, m.dark, 2.942, dy, 1.69, 3.006, dy + 0.031, 1.82, 0.006, { ry: 9, seg: 3 });
  { const p = []; for (let k = 0; k <= 74; k++) { const a = k / 74 * Math.PI * 2 * 4.3, r = 0.056 + 0.008 * Math.sin(k * 1.7) + 0.005 * Math.sin(k * 0.6); p.push([2.878 + Math.cos(a) * r * 0.92, dy + 0.004 + 0.0035 * (k % 17) / 3 + 0.006 * (k / 74), 1.795 + Math.sin(a) * r * 1.4]); } tube(b, m.cable, [[2.965, dy + 0.012, 1.745], ...p, [2.99, dy + 0.004, 1.67], [3.09, dy + 0.004, 1.64], [W - 0.03, dy + 0.004, 1.7]], 0.0021, { smooth: true, seg: 300, radial: 5 }); }
  lead([[2.83, dy + 0.003, 1.92], [2.8, dy + 0.003, 1.85], [2.85, dy + 0.014, 1.72], [2.96, dy + 0.012, 1.655], [3.08, dy + 0.018, 1.665], [3.09, dy + 0.006, 1.76], [3.01, dy + 0.034, 1.775], [3.1, dy + 0.012, 1.84]], 0.0019, m.leadWhite); lead([[3.02, dy + 0.004, 1.88], [2.95, dy + 0.004, 1.86], [2.92, dy + 0.004, 1.92], [2.99, dy + 0.004, 1.945], [3.07, dy + 0.004, 1.925], [3.11, dy + 0.014, 1.885]], 0.0019, m.leadWhite);
  /* (by the wall at the desk's near end, as IMG_4532 has them: a black block of two sockets, a white one beyond it with a square plug standing up in it and a round one, a white charger, its lead in a loop) */
  rbox(b, m.black, 3.135, dy, 1.872, 3.178, dy + 0.031, 1.952, 0.005, { seg: 2 }); for (const z of [1.898, 1.924]) b.cyl(m.leadWhite, 3.1345, dy + 0.016, z, 0.0032, 0.001, { rz: 90, seg: 8, cast: false }); rbox(b, m.leadWhite, 3.128, dy, 1.954, 3.182, dy + 0.027, 2.0, 0.004); rbox(b, m.dark, 3.13, dy + 0.027, 1.956, 3.17, dy + 0.068, 1.99, 0.004); b.cyl(m.dark, 3.126, dy + 0.013, 1.992, 0.011, 0.028, { rz: 90, seg: 14 });
  rbox(b, m.leadWhite, 3.035, dy, 1.812, 3.06, dy + 0.024, 1.85, 0.005, { ry: -8 }); rbox(b, m.black, 3.02, dy, 1.79, 3.105, dy + 0.018, 1.822, 0.004, { ry: 8 });
  lead([[3.15, dy + 0.06, 1.985], [3.165, dy + 0.066, 2.005], [3.178, dy + 0.02, 2.036], [3.182, 0.56, 2.062], [3.182, 0.48, 2.093], [3.182, 0.418, 2.13], [3.18, 0.345, 2.22], [3.18, 0.316, 2.325], [3.18, 0.32, 2.4], [3.172, 0.337, 2.45], [3.13, 0.36, 2.53], [3.05, 0.41, 2.6], [2.985, 0.435, 2.645]], 0.0036);
  cloth(b, m.tagWhite, (s, t) => { const a = s * 5.6; return [3.158 + Math.cos(a) * 0.006 - 0.02 * Math.max(0, s - 0.7), dy + 0.066 + Math.sin(a) * 0.006 + 0.004 * t, 1.99 + t * 0.022]; }, 14, 2);
  /* under it: a lead down the wall, a thick one from the window end's sockets slantwise to the floor; over the front edge a braided one, black and white (IMG_4532), standing out from it before it hangs to the floor (IMG_4538, IMG_4539) */
  lead([[3.19, dy - 0.03, 1.945], [3.192, 0.52, 1.952], [3.188, 0.476, 1.968], [3.192, 0.38, 2.0], [3.188, 0.282, 1.962], [3.18, 0.16, 1.94], [3.16, 0.02, 1.95], [3.05, 0.006, 1.97]], 0.0026); lead([[3.192, 0.56, 1.48], [3.19, 0.474, 1.564], [3.19, 0.4, 1.625], [3.19, 0.324, 1.685]], 0.0042);
  { const p = [[2.9, dy + 0.004, 1.76], [2.83, dy + 0.004, 1.745], [2.785, dy + 0.0035, 1.71], [2.755, dy + 0.001, 1.69], [2.73, dy - 0.022, 1.682], [2.714, dy - 0.055, 1.69], [2.708, 0.49, 1.7], [2.709, 0.38, 1.71], [2.713, 0.24, 1.725], [2.718, 0.1, 1.74], [2.712, 0.008, 1.765], [2.69, 0.005, 1.86]]; tube(b, m.leadGrey, p, 0.0021, { smooth: true, step: 0.012, radial: 6 }); const c = new THREE.CatmullRomCurve3(p.map(q => new THREE.Vector3(...q)), false, 'centripetal'); for (let k = 0; k < 62; k++) { const u = 0.13 + k * 0.0132, q = c.getPointAt(u), g = c.getTangentAt(u).multiplyScalar(0.0031); tube(b, m.cable, [[q.x - g.x, q.y - g.y, q.z - g.z], [q.x + g.x, q.y + g.y, q.z + g.z]], 0.00225, { seg: 1, radial: 6, caps: false }); } }
  /* ── a letter sticking out over the front edge, a red lead hanging down the window end, some foil and paper ── */
  slab(b, m.paper, [[2.703, 1.062], [2.91, 1.05], [2.926, 1.38], [2.72, 1.392]], dy + 0.001, dy + 0.0022, {}); slab(b, m.paper, [[2.757, 0.74], [2.965, 0.76], [2.945, 1.05], [2.738, 1.03]], dy + 0.0004, dy + 0.0009, {}); slab(b, m.paperBlue, [[2.73, 1.09], [2.88, 1.082], [2.882, 1.12], [2.732, 1.128]], dy + 0.0023, dy + 0.0026, {});
  lead([[2.862, dy + 0.005, 0.906], [2.828, dy + 0.004, 0.872], [2.808, dy + 0.004, 0.846], [2.775, dy + 0.004, 0.833], [2.752, dy + 0.004, 0.85], [2.728, dy + 0.0, 0.88], [2.7, dy - 0.012, 0.915], [2.681, dy - 0.021, 0.936], [2.676, dy - 0.022, 0.943], [2.684, dy - 0.02, 0.946], [2.712, dy - 0.007, 0.927], [2.742, dy + 0.004, 0.906], [2.771, dy + 0.004, 0.877], [2.79, dy + 0.004, 0.868], [2.808, dy + 0.004, 0.879], [2.862, dy + 0.005, 0.914]], 0.0013, m.cordRed);
  rbox(b, m.bandRed, 2.832, dy + 0.001, 0.884, 2.93, dy + 0.012, 0.902, 0.003, { ry: 21 }); slab(b, m.leaflet, [[2.86, 0.8], [2.985, 0.795], [2.99, 0.875], [2.866, 0.882]], dy + 0.001, dy + 0.0022, {});
  /* the console in its dock at the back, before the black stand (IMG_4538, IMG_4539): a black box, open at its head, the glass of the console standing a finger out of it */
  rbox(b, m.blackBoard, 2.97, dy, 0.823, 3.143, dy + 0.104, 0.838, 0.004, { seg: 2 }); rbox(b, m.blackBoard, 2.97, dy, 0.856, 3.143, dy + 0.104, 0.875, 0.004, { seg: 2 }); for (const x of [2.97, 3.131]) rbox(b, m.blackBoard, x, dy, 0.83, x + 0.012, dy + 0.1, 0.87, 0.003); rbox(b, m.phone, 2.9715, dy + 0.012, 0.8405, 3.1415, dy + 0.116, 0.8535, 0.003, { seg: 2 });
  soft(b, m.foil, 2.985, dy, 0.925, 3.085, dy + 0.045, 1.0, { r: 0.016, wobble: 0.02, seed: 41, step: 0.013, ny: 5, ry: 12 }); lead([[2.93, dy + 0.004, 0.92], [2.99, dy + 0.012, 0.86], [3.07, dy + 0.02, 0.88], [3.12, dy + 0.004, 0.95], [3.165, dy + 0.004, 1.05]], 0.0026);

  /* ── on the plastic chair's seat a heap of black lead, its plug ── */
  { const p = [], cx = MONO.x + 0.01, cz = MONO.z + 0.03; for (let k = 0; k <= 64; k++) { const a = k / 64 * Math.PI * 2 * 3.6 + 0.4, r = 0.062 + 0.018 * Math.sin(k * 0.83) + 0.008 * Math.sin(k * 2.1); p.push([cx + Math.cos(a) * r * 1.3 + 0.016 * Math.sin(k * 0.31), 0.4185 + 0.036 * Math.abs(Math.sin(k * 0.77)) * (0.4 + 0.6 * (k / 64)) + 0.02 * r * r * 40, cz + Math.sin(a) * r * 0.85]); } tube(b, m.cable, p, 0.0046, { smooth: true, seg: 330, radial: 7 }); rbox(b, m.dark, cx - 0.045, 0.415, cz - 0.03, cx + 0.03, 0.443, cz + 0.025, 0.005, { ry: 30 }); }

  /* the first Saturday evening, a cup of mango smoothie on the counter's leaf; before Christmas, his papers */
  const cup = now.table === 'first' && part(scene, null, q => smoothie(q, m), 'at night'); if (now.table === 'winter') papers(b, m, now.fold);
  return { ...still(hangers, on), setHour(id) { if (cup) cup.visible = id === 'toi'; } };
}

/** the washing: its clothes, when they have come (linen.js), and how it stirs: a slow swing of a degree or two each, out of step */
function still(hangers, on) {
  let t = 0;
  return {
    /** the clothes (two faces each) on their hangers; `folds`: the small folds of what has dried (the top sheet's) */
    dress(w, folds) { if (!hangers.length) return; const mats = washingMats(folds); for (const [k, gs] of Object.entries(w)) gs.forEach((g, i) => { const q = new THREE.Mesh(g, mats[k][i]); q.name = 'washing'; Object.assign(q.userData, g.userData); q.castShadow = q.receiveShadow = true; on[k].add(q); }); },
    animate(dt) {
      t += Math.min(dt, 0.1);
      hangers.forEach((g, i) => { const k = i < 2 ? 0 : i, a = k ? 1 : 0.4; g.rotation.z = a * (0.014 * Math.sin(t * 0.9 + k * 1.7) + 0.005 * Math.sin(t * 2.3 + k)); g.rotation.x = a * 0.014 * Math.sin(t * 0.7 + k * 2.1); });          // (shorts and shirt lean on each other and on the pane: they stir together, and little)
    },
  };
}

/** the router: black, finned, its lights along one side, two flat aerials; turned as it stood (its middle at x, z) */
function router(b, m, x, z, turned, up = [[0.08, 0.058], [0.087, -0.052]]) {
  const y = DESK.h; b.push(x, y, z, turned ? 90 : 0);
  rbox(b, m.black, -0.078, 0.004, -0.055, 0.075, 0.034, 0.055, 0.006); for (let k = 0; k < 15; k++) b.box(m.blackPlastic, -0.068 + k * 0.0095, 0.034, 0.012, -0.064 + k * 0.0095, 0.037, 0.052, { cast: false });
  if (!turned) card(b, m.screens, 0.06, 0.007, -0.0755, 0.018, 0, { ry: -90, atlas: SCREENS.router }); b.pop();
  for (const [ax, az] of turned ? up.map(([u, v]) => [x + u, z + v]) : [[x + 0.064, z - 0.035], [x + 0.049, z + 0.085]]) { b.cyl(m.dark, ax, y + 0.012, az, 0.006, 0.02, { seg: 10 }); plate(b, m.dark, [[ax - 0.007, y + 0.024], [ax + 0.007, y + 0.024], [ax + 0.0072, y + 0.181], [ax - 0.0072, y + 0.189]], 'z', az - 0.0035, az + 0.0035, { bevel: 0.0012 }); }          // (both seen in IMG_4538, one behind the other)
}

/* the white desk the evening he came (IMG_4522, IMG_4526, IMG_4527): the flat's own router, a round white button on its front, a remote control and the end of another behind it; his mask, just taken off,
   lying aslant before it; by the wall the black block of an adapter, at the near end a white strip of sockets, their leads down behind */
function deskBare(b, m) {
  const y = DESK.h, lead = (pts, r = 0.0024, c = m.cable) => tube(b, c, pts, r, { smooth: true, step: 0.012, radial: 6 });
  router(b, m, 3.042, 1.432, true); b.cyl(m.leadWhite, 3.0925, y + 0.0185, 1.5095, 0.0085, 0.004, { rx: 90, seg: 18, cast: false }); for (let k = 0; k < 8; k++) b.box(m.blackPlastic, 2.99, y + 0.0075 + k * 0.0032, 1.5085, 3.078, y + 0.0088 + k * 0.0032, 1.5108, { cast: false });
  b.push(3.082, y, 1.147, -5); rbox(b, m.black, -0.083, 0.002, -0.022, 0.083, 0.018, 0.022, 0.006, { seg: 3 }); for (let i = 0; i < 11; i++) for (let j = 0; j < 3; j++) if ((i * 7 + j * 5) % 9) rbox(b, (i + j) % 4 ? m.greyMetal : m.leadWhite, -0.071 + i * 0.0128, 0.0175, -0.013 + j * 0.0105, -0.0645 + i * 0.0128, 0.0196, -0.008 + j * 0.0105, 0.0009, { cast: false }); b.pop();
  b.push(3.162, y, 1.246, 82); rbox(b, m.black, -0.045, 0.002, -0.02, 0.05, 0.016, 0.02, 0.006, { seg: 3 }); b.pop();
  /* the mask: two pleats, its far end up on the router's edge, a soft wire over its nose, a loop at each end */
  mask(b, m, y, [2.935, 1.488], [3.043, 1.812], m.maskBlue, (u, v) => 0.006 + 0.026 * Math.sin(Math.PI * Math.min(1, Math.max(0, u * 0.9 + 0.08))) * (0.75 + 0.25 * Math.cos(v * 40)) + 0.004 * Math.sin(u * 9 + 1));
  /* the adapter and the strip, the leads */
  rbox(b, m.black, 3.108, y, 1.772, 3.172, y + 0.034, 1.886, 0.006, { seg: 3, ry: 3 }); rbox(b, m.leadWhite, 3.046, y, 1.956, 3.142, y + 0.028, 2.0, 0.004, { ry: -4 }); for (const x of [3.066, 3.094, 3.122]) for (const z of [1.971, 1.984]) b.box(m.dark, x - 0.0032, y + 0.0278, z - 0.0008, x + 0.0032, y + 0.0284, z + 0.0008, { cast: false });
  lead([[3.09, y + 0.014, 1.36], [3.13, y + 0.012, 1.4], [3.16, y + 0.004, 1.52], [3.178, y + 0.004, 1.66], [3.16, y + 0.012, 1.77]]); lead([[3.1, y + 0.012, 1.505], [3.145, y + 0.006, 1.58], [3.176, y + 0.004, 1.7], [3.182, y + 0.004, 1.92], [3.186, y + 0.02, 2.036], [3.19, y - 0.1, 2.05], [3.19, 0.34, 2.12]]); lead([[3.142, y + 0.014, 1.98], [3.17, y + 0.02, 1.99], [3.186, y + 0.006, 2.036], [3.188, y - 0.16, 2.05], [3.19, 0.3, 2.3], [3.19, 0.3, 2.5]], 0.0032, m.leadWhite);
}
