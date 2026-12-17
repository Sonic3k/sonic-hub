/* The bed, its head against the left wall and no headboard (IMG_4521, IMG_4522, IMG_4527 the first night; IMG_4537 to
   IMG_4539 a morning after): the cream base quilted in oblongs — a band under the mattress, flush with it, and the
   part below set back a few centimetres, on little casters (IMG_4538); the mattress in its fitted sheet of pale blue,
   creased where he slept; the two pillows at the head, big and soft; the top sheet pushed off in a heap from the
   pillows towards the window's side, as he left it in the mornings; a folded cloth at the edge. What stands in the
   corner by its head is a folding chair, folded (furniture.js). Numbers from plan.js. */
import * as P from './plan.js';
import { rbox, soft, cloth, waves, lathe, perlin } from './shapes.js';

const { BED } = P;

/** the mattress's top at (x, z) (its crown, as soft() made it) */
function topAt(x, z, M) {
  const u = (x - (M.x0 + M.x1) / 2) / ((M.x1 - M.x0) / 2), t = (z - (M.z0 + M.z1) / 2) / ((M.z1 - M.z0) / 2);
  return M.y1 + M.crown * Math.max(0, 1 - u * u) * Math.max(0, 1 - t * t);
}

export function buildBed(b, m) {
  const x0 = BED.x0, x1 = BED.x1, z0 = BED.z0, z1 = BED.z1;
  /* the base: the band under the mattress, the pull-out bed below it set back, the casters; the quilting's picture
     laid on by height, so its rows run on from the band to the part below */
  const B = BED.base, yb = 0.235, set = 0.032, q = (y0, y1) => ({ seg: 3, uv: [0.8, B - 0.045], grain: 'x', uvOff: [0, ((y0 + y1) / 2 - 0.045) / (B - 0.045)] });
  rbox(b, m.quilt, x0, yb, z0 + 0.004, x1, B, z1 - 0.004, 0.016, q(yb, B));
  rbox(b, m.quilt, x0 + set, 0.045, z0 + set, x1 - set, yb + 0.002, z1 - set, 0.012, q(0.045, yb + 0.002));
  for (const x of [x0 + 0.14, (x0 + x1) / 2, x1 - 0.14]) for (const z of [z0 + set + 0.08, z1 - set - 0.08]) {
    b.cyl(m.dark, x, 0.026, z, 0.011, 0.02, { seg: 8 });
    lathe(b, m.dark, [[0.001, -0.004], [0.017, -0.004], [0.019, 0.004], [0.017, 0.012], [0.001, 0.012]], x + 0.01, 0.014, z, { seg: 12, rz: 90 });
  }
  b.solid(BED.x0, 0, z0, x1, BED.top, z1);
  /* the mattress in its fitted sheet */
  const M = { x0: x0 + 0.004, x1: x1 - 0.004, z0: z0 + 0.008, z1: z1 - 0.008, y0: B - 0.012, y1: BED.top, crown: 0.012 };
  soft(b, m.sheet, M.x0, M.y0, M.z0, M.x1, M.y1, M.z1, { r: 0.065, crown: M.crown, bulge: 0.01, uv: [0.8, 0.8], step: 0.07, ny: 6, wobble: 0.003, seed: 3 });

  /* the two pillows at the head, the room's side one tipped against the other a little (IMG_4537, IMG_4539) */
  const T = (x, z) => topAt(x, z, M);
  const pillow = (cx, cz, ry, o = {}) => {
    const w = o.w ?? 0.47, d = o.d ?? 0.72, h = o.h ?? 0.23, y = T(cx, cz) - 0.03 + (o.dy ?? 0);
    soft(b, m.pillow, cx - w / 2, y, cz - d / 2, cx + w / 2, y + h, cz + d / 2, { r: 0.09, pinch: 0.72, bulge: 0.035, ry, rz: o.rz, rx: o.rx, dent: o.dent ?? [[-0.1, 0.05, 0.04, 0.75]], wobble: 0.008, seed: o.seed ?? 5, uv: [0.3, 0.3], step: 0.05, ny: 6 });
  };
  pillow(x0 + 0.28, z1 - 0.42, 5, { rz: 5, dy: 0.01, seed: 2 });
  pillow(x0 + 0.3, z0 + 0.43, -7, { rz: 4, dy: 0.0, seed: 9, dent: [[0.2, -0.2, 0.05, 0.7]] });

  /* the top sheet, pushed off in a heap: a long roll from the pillows towards the foot on the window's side, spread
     out round it, creased every way (IMG_4537, IMG_4539) */
  const wv = waves(31, 7), wv2 = waves(57, 6), n1 = perlin(5), n2 = perlin(9);
  /* crumpled: creases that wander, drawn out along the roll — the noise's zero lines sharp in its hollows, its tops
     round — over a warp that bends them */
  const dir = [0.88, -0.47], crumple = (x, z) => {
    const s = x * dir[0] + z * dir[1], c = -x * dir[1] + z * dir[0], wx = n2(s * 2.3, c * 2.3) * 0.3, wz = n2(s * 2.3 + 7.1, c * 2.3 - 3.4) * 0.3;
    let f = 0, amp = 1, fr = 1, tot = 0;
    for (let o = 0; o < 3; o++) { f += amp * Math.abs(n1((s + wx) * 2.6 * fr + o * 13.7, (c + wz) * 6 * fr)); tot += amp; amp *= 0.38; fr *= 2.1; }
    return f / tot;
  };
  const spine = [[x0 + 0.3, z1 - 0.5], [x0 + 0.72, z0 + 0.74], [x0 + 1.12, z0 + 0.5], [x0 + 1.5, z0 + 0.36], [x0 + 1.62, z0 + 0.3]];
  const along = (x, z) => {                                                              // how far from the roll's spine, and how far along it
    let best = 1e9, at = 0, run = 0;
    for (let i = 0; i < spine.length - 1; i++) {
      const [ax, az] = spine[i], [bx, bz] = spine[i + 1], dx = bx - ax, dz = bz - az, L2 = dx * dx + dz * dz, L = Math.sqrt(L2);
      const t = Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / L2)), d = Math.hypot(x - ax - dx * t, z - az - dz * t);
      if (d < best) { best = d; at = run + t * L; } run += L;
    }
    return [best, at / run];
  };
  const cx = x0 + 0.98, cz = z0 + 0.66, ra = 0.74, rb = 0.44;
  const edge = th => 1 + 0.16 * wv(Math.cos(th) * 0.7, Math.sin(th) * 0.7) + 0.06 * Math.sin(th * 5 + 1);
  cloth(b, m.sheet, (s, t) => {
    const th = s * Math.PI * 2, rr = Math.pow(t, 0.8) * edge(th);
    let x = cx + Math.cos(th) * ra * rr, z = cz + Math.sin(th) * rb * rr;
    x = Math.max(M.x0 + 0.12, Math.min(M.x1 - 0.06, x)); z = Math.max(M.z0 + 0.05, Math.min(M.z1 - 0.05, z));
    const [d, a] = along(x, z), roll = Math.exp(-Math.pow(d / (0.22 - 0.09 * a), 2)) * (0.2 - 0.12 * a);
    const lie = 1 - Math.pow(t, 6);                                                       // the edge lies flat on the bed
    const k = crumple(x, z), h = (roll * (0.4 + 1.15 * k) + 0.004 + 0.022 * k + 0.004 * wv2(x * 4, z * 4)) * lie;
    return [x + 0.03 * wv(z * 3, x * 3) * lie, T(x, z) + 0.004 + Math.max(0, h), z + 0.03 * wv2(x * 3, z * 3) * lie];
  }, 140, 48, { U: 4, V: 2, flip: true, ao: 14, aoR: 2, aoMin: 0.42, wrapU: true });

  /* a cloth folded at the edge on the room's side (IMG_4537, IMG_4539) */
  const tx = x0 + 0.62, tz = z1 - 0.21;
  soft(b, m.towel, tx - 0.16, T(tx, tz) - 0.006, tz - 0.12, tx + 0.16, T(tx, tz) + 0.045, tz + 0.12, { r: 0.022, ry: 9, crown: 0.01, pinch: 0.25, wobble: 0.007, seed: 12, step: 0.03, ny: 5 });
}
