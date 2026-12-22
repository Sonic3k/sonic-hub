/* The bed, its head towards the left wall and no headboard (IMG_4521, IMG_4522, IMG_4527 the first night; IMG_4537 to
   IMG_4539 a morning after): the cream base — a padded rail round under the mattress, at the foot a post at each corner and
   between them a panel quilted in channels, down to the floor, and in the opening between, set back in its shadow, the front
   of the bed that pulls out from under it, quilted in standing bricks; the mattress under its fitted sheet; the
   pillows, the top sheet and the small thick towel at the edge as he left them on the morning of 22/11 — out of the photographs
   and let fall by data/cloth (linen.js lays them down). His black laptop bag stands before the base
   by the black chair (IMG_4538, IMG_4539). What stands beside it by the wardrobe is a folding chair, folded (furniture.js).
   Numbers from plan.js. */
import * as P from './plan.js';
import { rbox, soft, tube, ribbon, lathe, plate, cloth, shell, waves } from './shapes.js';

const { BED } = P;
/** the mattress as a block: what the sheet is drawn over */
export const MATTRESS = { x0: BED.x0 + 0.01, x1: BED.x1 - 0.012, z0: BED.z0 + 0.01, z1: BED.z1 - 0.008, y0: BED.base - 0.004, y1: BED.top, r: 0.02 };

/** now: the phase the room is in (phases.js) */
export function buildBed(b, m, now) {
  const { x0, x1, z0, z1, base: B } = BED, xf = x1 - 0.092, yr = 0.234, Q = [0.1458, 0.146];
  /* the frame over the pull-out bed, on both long sides: a padded rail, at the foot a post down to the floor all of a piece with it, their edges round, the opening's
     corner a little round too; the cream cotton quilted in standing bricks (IMG_4538, IMG_4539) */
  for (const [a, c, o] of [[z1 - 0.1, z1, 0.4928], [z0, z0 + 0.1, 0.4928]]) {
    const p = [[x0, B], [x0, yr]]; for (let k = 0; k <= 5; k++) { const t = Math.PI / 2 * (1 - k / 5); p.push([xf - 0.014 + Math.cos(t) * 0.014, yr - 0.014 + Math.sin(t) * 0.014]); } p.push([xf, 0.004], [x1 - 0.002, 0.004], [x1 - 0.002, B]);
    plate(b, m.brick, p, 'z', a, c, { bevel: 0.019, bseg: 5, uv: Q, uvOff: [o, 0], round: 50 });
  }
  /* the foot, quilted in channels a hand's breadth wide, all the way up */
  rbox(b, m.channel, x1 - 0.06, 0.006, z0 + 0.03, x1, B, z1 - 0.03, 0.012, { seg: 3, uv: [0.35, 0.33], uvOff: [0.05, 0.0] });
  for (const z of [z0 + 0.07, z1 - 0.07]) b.cyl(m.black, x1 - 0.05, 0, z, 0.02, 0.014, { seg: 12 });
  b.box(m.cream, x0 + 0.02, B - 0.03, z0 + 0.03, x1 - 0.03, B - 0.002, z1 - 0.03, { cast: false });
  /* in the opening the black edging that shows round the pull-out bed, and that bed's front: bricks 7.3 cm wide and twice as high, their cross seams at 5 and at 12.5 cm by turns */
  for (const [a, c] of [[z1 - 0.055, z1 - 0.022], [z0 + 0.022, z0 + 0.055]]) { b.box(m.nylonBlack, x0 + 0.02, 0.196, a, xf + 0.004, yr + 0.004, c, { cast: false }); b.box(m.nylonBlack, xf - 0.02, 0.012, a, xf + 0.004, 0.2, c, { cast: false }); }
  b.box(m.dark, x0 + 0.03, 0.03, z0 + 0.09, xf, yr + 0.02, z1 - 0.09, { cast: false });
  for (const [a, c] of [[z1 - 0.13, z1 - 0.03], [z0 + 0.03, z0 + 0.13]]) rbox(b, m.brick, x0 + 0.02, 0.024, a, xf - 0.012, 0.203, c, 0.014, { seg: 4, uv: Q, uvOff: [0.2428, 0] });
  for (const x of [x0 + 0.12, (x0 + xf) / 2, xf - 0.12]) for (const z of [z1 - 0.085, z0 + 0.085]) lathe(b, m.black, [[0.001, -0.006], [0.012, -0.006], [0.013, 0], [0.012, 0.006], [0.001, 0.006]], x, 0.013, z, { seg: 14, rz: 90 });
  b.solid(x0, 0, z0, x1, BED.top, z1);
  /* a cord of its own cotton let into the pull-out bed's front, by the laptop bag; the clear film the base came in, still on its long side: it glints along the rail
     (IMG_4538, IMG_4539) */
  tube(b, m.cream, [[1.202, 0.192, z1 - 0.0285], [1.19, 0.174, z1 - 0.0275], [1.172, 0.145, z1 - 0.0275], [1.164, 0.104, z1 - 0.0275], [1.168, 0.07, z1 - 0.0275], [1.182, 0.034, z1 - 0.0285]], 0.0022, { smooth: true, radial: 6 });
  const W1 = waves(31, 6), W2 = waves(47, 6); cloth(b, m.film, (s, t) => { const x = x0 + 0.01 + s * (x1 - x0 - 0.02), a = Math.min(1, t / 0.45) * Math.PI / 2, n = 0.0022 + 0.0016 * (W1(x * 5, t * 1.5) + W2(x * 13, t * 3)), r = 0.02 + n; return t < 0.45 ? [x, B - 0.02 + Math.cos(a) * r, z1 - 0.02 + Math.sin(a) * r] : [x, B - 0.02 - (t - 0.45) / 0.55 * 0.062, z1 + n]; }, 150, 9, { U: 7, V: 0.5, cast: false });

  if (now.laptopBag) laptopBag(b, m);
  if (now.bed === 'made') towels(b, m);
}

/* two bath towels, cream, laid folded before the pillows (IMG_4522, IMG_4526, IMG_4527): the nearer one flat, folded in two, four grey lines woven along it; the other thicker, folded over once more, the turns of its cloth
   open towards the room */
function towels(b, m) {
  /* (a strip of terry led to and fro over itself: `n` layers `dy` apart, `w` wide; W: how it lies, no towel being flat) */
  const lay = (x, z, turn, w, l, n, dy, th, seed, stripes) => {
    const W1 = waves(seed, 5), W2 = waves(seed + 7, 6), r = dy / 2, L = n * w + (n - 1) * Math.PI * r, at = q => { let k = 0, d = q; while (k < n - 1 && d > w + Math.PI * r) { d -= w + Math.PI * r; k++; } const s = k % 2 ? -1 : 1, y = th / 2 + k * dy; if (d <= w) return [s * (d - w / 2), y, k]; const a = (d - w) / r; return [s * (w / 2 + Math.sin(a) * r), y + r - Math.cos(a) * r, k + a / Math.PI]; };
    const put = (q, v, up = 0) => { const [u, y, k] = at(q), e = v * l * (1 - 0.016 * k) + 0.004 * Math.sin(k * 2.1 + 1), h = y / (n * dy); return [u + 0.0045 * W1(e * 5, k * 0.7) + 0.003 * k, Math.max(th / 2 + 0.0004, y + (0.0042 * W1(u * 3.4 + 2, e * 2.6) + 0.0022 * W2(u * 8, e * 7)) * h + 0.0045 * h * (1 - (2 * u / w) ** 2) - 0.004 * h * Math.abs(v * 2) ** 5) + up, e + 0.0045 * W2(u * 4, k * 0.9 + 3)]; };
    b.push(x, BED.top + 0.0058, z, turn); shell(b, m.terry, (s, t) => put(s * L, t - 0.5), th, 34 * n, 30, { rim: 0.02, even: true, uv: [0.1, 0.1] });
    for (const u of stripes || []) { const k = n - 1, q = k * (w + Math.PI * r) + ((k % 2 ? -1 : 1) * u + 0.5) * w; cloth(b, m.terryLine, (s, t) => put(q + (s - 0.5) * 0.0045 * (k % 2 ? 1 : -1), (t - 0.5) * 0.985, th / 2 + 0.0008), 1, 44); }
    b.pop();
  };
  lay(0.945, 1.487, 25, 0.265, 0.345, 2, 0.0215, 0.0195, 5, [-0.2, -0.155, -0.11, -0.065]); lay(0.925, 1.02, 15.5, 0.172, 0.365, 3, 0.0265, 0.0215, 12);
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
