/* The bed, its head towards the left wall and no headboard (IMG_4521, IMG_4522, IMG_4527 the first night; IMG_4537 to
   IMG_4539 a morning after): the cream base — a padded rail round under the mattress, at the foot a post at each corner and
   between them a panel quilted in channels, down to the floor, and in the opening between, set back in its shadow, the front
   of the bed that pulls out from under it, quilted in standing bricks; the mattress under its fitted sheet; the
   pillows, the top sheet and the small thick towel at the edge as he left them on the morning of 22/11 — out of the photographs
   and let fall by data/cloth (linen.js lays them down). His black laptop bag stands before the base
   by the black chair (IMG_4538, IMG_4539). What stands beside it by the wardrobe is a folding chair, folded (furniture.js).
   Numbers from plan.js. */
import * as THREE from 'three';
import * as P from './plan.js';
import { rbox, soft, tube, ribbon, lathe, plate, cloth, shell, waves, padded, lines } from './shapes.js';

const { BED } = P;
/** the mattress as a block: what the sheet is drawn over */
export const MATTRESS = { x0: BED.x0 + 0.01, x1: BED.x1 - 0.012, z0: BED.z0 + 0.01, z1: BED.z1 - 0.008, y0: BED.base - 0.004, y1: BED.top, r: 0.02 };

/** now: the phase the room is in (phases.js) */
export function buildBed(b, m, now) {
  const { x0, x1, z0, z1, base: B } = BED, xf = x1 - 0.092, yr = 0.234, Q = [0.1458, 0.146];
  /* the frame over the pull-out bed, on both long sides: a padded rail, at the foot a post down to the floor all of a piece with it, their edges round, the opening's
     corner a little round too; the cream cotton quilted in standing bricks (IMG_4538, IMG_4539) */
  const pull = [], X = [...lines(x0, xf, 0.045, 0.019).slice(0, -1), ...lines(xf, x1 - 0.002, 0.03, 0.019)], Y = [...lines(0.004, yr, 0.03, 0.019).slice(0, -1), ...lines(yr, B, 0.03, 0.019)];
  for (const [z, d] of [[z1, 1], [z0, -1]]) {
    padded(b, m.brick, X, Y, z, z - d * 0.1, 0.019, d, { keep: (x, y) => y > yr || x > xf, uv: Q, uvOff: [0.536, -0.05] });
    tube(b, m.brick, [[2.0365, 0.012, z - d * 0.0012], [2.0365, 0.12, z + d * 0.0002], [2.0365, 0.3, z + d * 0.0002]], 0.0021, { smooth: true, radial: 6, step: 0.03, cast: false });          // (the seam up the middle of its post: IMG_4521)
  }
  /* the foot, quilted in channels a hand's breadth wide, all the way up */
  rbox(b, m.channel, x1 - 0.06, 0.006, z0 + 0.03, x1, B, z1 - 0.03, 0.012, { seg: 3, uv: [0.35, 0.33], uvOff: [0.05, 0.0] });
  for (const z of [z0 + 0.07, z1 - 0.07]) b.cyl(m.black, x1 - 0.05, 0, z, 0.02, 0.014, { seg: 12 });
  b.box(m.cream, x0 + 0.02, B - 0.03, z0 + 0.03, x1 - 0.03, B - 0.002, z1 - 0.03, { cast: false });
  /* in the opening the black edging that shows round the pull-out bed, and that bed's front: bricks 7.3 cm wide and twice as high, their cross seams at 5 and at 12.5 cm by turns */
  for (const [a, c] of [[z1 - 0.055, z1 - 0.022], [z0 + 0.022, z0 + 0.055]]) { b.box(m.pit, x0 + 0.02, 0.196, a, xf + 0.004, yr + 0.004, c, { cast: false }); b.box(m.pit, xf - 0.02, 0.012, a, xf + 0.004, 0.2, c, { cast: false }); }
  b.box(m.dark, x0 + 0.03, 0.03, z0 + 0.09, xf, yr + 0.02, z1 - 0.09, { cast: false });
  for (const [z, d] of [[z1 - 0.031, 1], [z0 + 0.031, -1]]) pull.push(padded(b, m.brick, lines(x0 + 0.02, xf - 0.007, 0.05, 0.026), lines(0.026, 0.206, 0.025, 0.026), z, z - d * 0.1, 0.026, d, { uv: Q, uvOff: [0.2428, -0.05] }));
  /* at its foot corner a guard of white plastic, a step in it; under it, in the dark, scraps of the clear film it came in (IMG_4521, IMG_4522) */
  { const e = xf - 0.0072, g = [e - 0.116, e - 0.09, e - 0.062, e - 0.057, e - 0.053, e - 0.04, e - 0.026, ...[0.62, 0.3, 0.08, 0].map(k => e - 0.026 * k)], h = [0.0262, 0.0281, 0.0338, 0.0421, 0.046, 0.056, 0.07, 0.079, 0.083]; padded(b, m.white, g, h, 0, 0, 0, 1, { keep: (x, y) => y < 0.046 || x > e - 0.057, on: pull[0], over: 0.0017 }); }
  { const W = waves(91, 5); for (const [x, w, h] of [[1.563, 0.03, 0.016], [1.652, 0.02, 0.01], [1.758, 0.052, 0.02]]) cloth(b, m.film, (s, t) => [x + (s - 0.5) * w * (1 - 0.3 * t), 0.03 - t * h, z1 - 0.034 + 0.008 * W(s * 3 + x * 9, t * 2.5)], 8, 5, { U: 0.4, V: 0.3, cast: false }); }
  for (const x of [x0 + 0.12, (x0 + xf) / 2, xf - 0.12]) for (const z of [z1 - 0.085, z0 + 0.085]) lathe(b, m.black, [[0.001, -0.006], [0.012, -0.006], [0.013, 0], [0.012, 0.006], [0.001, 0.006]], x, 0.013, z, { seg: 14, rz: 90 });
  b.solid(x0, 0, z0, x1, BED.top, z1);
  /* a cord of its own cotton let into the pull-out bed's front, by the laptop bag; the clear film the base came in, still on its long side: it glints along the rail
     (IMG_4538, IMG_4539) */
  tube(b, m.brick, [[1.202, 0.196], [1.19, 0.174], [1.172, 0.145], [1.164, 0.104], [1.168, 0.07], [1.182, 0.036]].map(([x, y]) => [x, y, pull[0](x, y) + 0.0002]), 0.0022, { smooth: true, radial: 6, cast: false });
  const W1 = waves(31, 6), W2 = waves(47, 6); cloth(b, m.film, (s, t) => { const x = x0 + 0.01 + s * (x1 - x0 - 0.02), a = Math.min(1, t / 0.45) * Math.PI / 2, n = 0.0022 + 0.0016 * (W1(x * 5, t * 1.5) + W2(x * 13, t * 3)), r = 0.02 + n; return t < 0.45 ? [x, B - 0.02 + Math.cos(a) * r, z1 - 0.02 + Math.sin(a) * r] : [x, B - 0.02 - (t - 0.45) / 0.55 * 0.062, z1 + n]; }, 150, 9, { U: 7, V: 0.5, cast: false });

  if (now.laptopBag) laptopBag(b, m);
  if (now.bed === 'made') towels(b, m);
}

/* two bath towels laid before the pillows, measured in IMG_4522 and IMG_4526 at once: the nearer one folded in three (its right third turned in, its left third over that), a little askew, five grey lines woven across its top and two narrow
   ones at its end; the other rolled up from one end, its turns open towards the room, the last of it lying out flat beside it */
function towels(b, m) {
  const top = BED.top + 0.0058;
  /** a strip of terry along a line of points (its way across: right, up), `th` thick, drawn out from o along `ax`; `ri` which way its right lies: gives where a place of it is (how far along the line, how far out, how far off it) */
  const strip = (pts, o, ri, ax, th, nu, nv, seed, ease = 0) => {
    const c = new THREE.CatmullRomCurve3(pts.map(([x, y]) => new THREE.Vector3(x, y, 0)), false, 'centripetal'), W1 = waves(seed, 5), W2 = waves(seed + 7, 6), L = Math.hypot(...ax), rl = Math.hypot(...ri);
    const at = (s, t, off = 0) => { const p = c.getPointAt(Math.min(1, Math.max(0, s))), q = c.getTangentAt(Math.min(1, Math.max(0, s))), e = (t - 0.5) * L, h = p.y / 0.045, u = p.x - q.y * off + 0.004 * W1(e * 5 + s, s * 5) + ease * (s - 0.5) * (t - 0.5), y = p.y + q.x * off + (0.0032 * W1(p.x * 3.4 + 2, e * 2.6) + 0.0018 * W2(p.x * 8, e * 7)) * Math.min(1.2, h), v = t + 0.012 * W2(s * 3 + 5, 0.4) + 0.006 * W1(s * 14, 2);
      return [o[0] + ri[0] / rl * u + ax[0] * v, top + Math.max(th / 2 + 0.0004, y), o[1] + ri[1] / rl * u + ax[1] * v]; };
    shell(b, m.towel, at, th, nu, nv, { rim: 0.018, even: true, uv: [0.1, 0.1] }); return at;
  };
  /* the folded one: from its end inside, out to the right, round, back under all of it to the left, round, over all of it to the right */
  const lay = [[0.072, 0.0215], [0.12, 0.0212], [0.2, 0.0208], [0.226, 0.0195], [0.2345, 0.0132], [0.226, 0.0072], [0.2, 0.0066], [0.12, 0.0066], [0.03, 0.0066], [0.009, 0.0092], [0.0005, 0.0185], [0.0065, 0.0285], [0.026, 0.0348], [0.08, 0.0372], [0.15, 0.0362], [0.223, 0.0345]];
  const at = strip(lay, [0.905, 1.704], [0.997, -0.072], [-0.152, -0.302], 0.0126, 120, 26, 5), long = [0]; for (let k = 1; k < lay.length; k++) long.push(long[k - 1] + Math.hypot(lay[k][0] - lay[k - 1][0], lay[k][1] - lay[k - 1][1]));
  const L = long[long.length - 1], over = u => { const i = lay.findIndex(([x], k) => k > 11 && x >= u); return (long[i - 1] + (long[i] - long[i - 1]) * (u - lay[i - 1][0]) / (lay[i][0] - lay[i - 1][0])) / L; };
  for (const [u, w] of [[0.05, 0.0036], [0.0625, 0.0036], [0.0755, 0.0036], [0.09, 0.0036], [0.104, 0.0036], [0.203, 0.0016], [0.21, 0.0016]]) cloth(b, m.terryLine, (s, t) => at(over(u) + (s - 0.5) * w / L, 0.012 + 0.976 * t, 0.0126 / 2 + 0.0009), 1, 40, { flip: false });
  /* the rolled one */
  strip([[0.104, 0.0082], [0.07, 0.008], [0.03, 0.0078], [-0.015, 0.0078], [-0.045, 0.0125], [-0.0605, 0.031], [-0.0625, 0.054], [-0.05, 0.0765], [-0.024, 0.089], [0.008, 0.0905], [0.037, 0.0805], [0.0535, 0.059], [0.05, 0.0385], [0.03, 0.0272], [0.004, 0.0245], [-0.021, 0.0295], [-0.0375, 0.0435], [-0.036, 0.06], [-0.0185, 0.0705], [0.004, 0.0715], [0.0245, 0.063], [0.0305, 0.0495], [0.018, 0.0415], [0, 0.043], [-0.011, 0.051]], [0.915, 1.2], [0.94, 0.342], [0.104, -0.286], 0.0132, 150, 26, 12, 0.03);
}

function laptopBag(b, m) {
  const { z1 } = BED;
  /* the laptop bag stands before it (measured on IMG_4538 and IMG_4539): soft black nylon, its lower corners round, a pocket over most of its front under a zip, two darker bands of
     webbing down the front, a round grip on two lugs, a ring at its right end */
  b.push(1.002, 0, z1 + 0.168, -6);
  const hw = 0.222, H = 0.298, lean = 0.032, R = 0.07, turn = (h2, y0, x0_) => (x, y, z) => { const cx = x0_ - R, cy = -h2 + R - y0, dx = Math.abs(x) - cx, dy = cy - y; if (dx > 0 && dy > 0) { const L = Math.hypot(dx, dy), k = Math.max(dx, dy) / L; x = Math.sign(x) * (cx + dx * k); y = cy - dy * k; } return [x, y, z]; };
  soft(b, m.nylonBlack, -hw, 0, -0.05, hw, H, 0.042, { r: 0.026, bulge: 0.025, lean: [0, -lean], step: 0.024, ny: 14, wobble: 0.004, seed: 15, uv: [0.05, 0.05], fn: turn(H / 2, 0, hw) });
  soft(b, m.nylonBlack, -hw + 0.012, 0.008, 0.012, hw - 0.012, 0.226, 0.052, { r: 0.016, bulge: 0.02, lean: [0, -lean * 0.73], step: 0.024, ny: 12, wobble: 0.003, seed: 16, uv: [0.05, 0.05], fn: turn(0.109, 0, hw - 0.012) });
  const zf = y => 0.0425 - lean * y / H;
  tube(b, m.zip, [[-hw + 0.02, 0.233, zf(0.233) - 0.004], [-0.1, 0.234, zf(0.233) + 0.002], [0.1, 0.234, zf(0.233) + 0.002], [hw - 0.02, 0.233, zf(0.233) - 0.004]], 0.0022, { smooth: true, radial: 5 });
  for (const s of [-1, 1]) {
    ribbon(b, m.bagBand, [[s * 0.051, 0.012, zf(0.01) + 0.0095], [s * 0.051, 0.1, zf(0.1) + 0.0135], [s * 0.051, 0.215, zf(0.215) + 0.0115], [s * 0.051, 0.236, zf(0.236) + 0.004], [s * 0.051, 0.29, zf(0.29) + 0.001]], 0.058, [0, 0, 1], { th: 0.002 });
    rbox(b, m.nylonBlack, s * 0.115 - 0.02, 0.276, zf(0.3) - 0.012, s * 0.115 + 0.02, 0.334, zf(0.3) - 0.002, 0.004, { rz: s * 24, seg: 2 });
  }
  tube(b, m.nylonBlack, [[-0.121, 0.308, zf(0.31) - 0.007], [-0.099, 0.346, zf(0.34) - 0.006], [-0.056, 0.365, zf(0.36) - 0.004], [0.01, 0.37, zf(0.36)], [0.056, 0.365, zf(0.36) - 0.004], [0.099, 0.346, zf(0.34) - 0.006], [0.121, 0.308, zf(0.31) - 0.007]], 0.0068, { smooth: true, radial: 8 });
  const ring = []; for (let k = 0; k < 16; k++) { const t = k / 16 * Math.PI * 2; ring.push([hw + 0.004 + Math.sin(t) * 0.004, 0.2 + Math.cos(t) * 0.01, 0.004]); } tube(b, m.steelDull, ring, 0.0013, { smooth: true, closed: true, seg: 28, radial: 6 });
  b.pop(); b.solid(0.78, 0, z1 + 0.11, 1.23, 0.3, z1 + 0.23);
}
