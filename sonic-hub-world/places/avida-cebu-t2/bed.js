/* The bed, its head towards the left wall and no headboard (IMG_4521, IMG_4522, IMG_4527 the first night; IMG_4537 to
   IMG_4539 a morning after): the cream base — a padded rail round under the mattress, at the foot a panel down to the
   floor quilted in channels and turned round both corners, and in the opening between, set back in its shadow, the front
   of the bed that pulls out from under it, quilted in bricks, on small wheels; the mattress under its fitted sheet; the
   pillows and the top sheet as he left them on the morning of 22/11 — cloth, let fall and pushed about by
   data/cloth (linen.js lays it down, and a towel folded at the edge). His black laptop bag leans on the base
   by the black chair (IMG_4539). What stands beside it by the wardrobe is a folding chair, folded (furniture.js).
   Numbers from plan.js. */
import * as P from './plan.js';
import { rbox, soft, tube, ribbon, cloth, lathe } from './shapes.js';

const { BED } = P;
/** the mattress as a block: what the sheet is drawn over */
export const MATTRESS = { x0: BED.x0 + 0.01, x1: BED.x1 - 0.02, z0: BED.z0 + 0.01, z1: BED.z1 - 0.018, y0: BED.base - 0.012, y1: BED.top, r: 0.05 };

export function buildBed(b, m) {
  const { x0, x1, z0, z1, base: B } = BED, yr = 0.2, xf = x1 - 0.105;
  /* the rail round, padded, a seam along its head */
  soft(b, m.cream, x0, yr, z0, x1 - 0.001, B, z1, { r: 0.022, bulge: 0.003, step: 0.06, ny: 6, wobble: 0.0012, seed: 5 });
  tube(b, m.creamSeam, [[x0 + 0.02, B - 0.007, z1 - 0.004], [x1 - 0.03, B - 0.007, z1 - 0.004]], 0.0025, { caps: false, seg: 1, radial: 6 });
  /* the foot: a post down to the floor at each corner, all of a piece with the rail over it, and between them the panel quilted in channels */
  for (const [a, c] of [[z1 - 0.1, z1], [z0, z0 + 0.1]]) rbox(b, m.cream, xf, 0.012, a, x1 - 0.001, yr + 0.03, c, 0.022, { seg: 4 });
  rbox(b, m.channel, x1 - 0.06, 0.013, z0 + 0.022, x1, B - 0.003, z1 - 0.022, 0.006, { seg: 2, uv: [0.36, 0.3], uvOff: [0, 0.0] });
  for (const z of [z0 + 0.07, z1 - 0.07]) b.cyl(m.black, x1 - 0.05, 0, z, 0.02, 0.014, { seg: 12 });
  /* in the opening the dark, the black edging that shows round the pull-out bed, and that bed's front */
  for (const [a, c] of [[z1 - 0.05, z1 - 0.013], [z0 + 0.013, z0 + 0.05]]) { b.box(m.nylonBlack, x0 + 0.02, 0.184, a, xf + 0.004, yr + 0.004, c, { cast: false }); b.box(m.nylonBlack, xf - 0.014, 0.04, a, xf + 0.004, yr, c, { cast: false }); }
  b.box(m.dark, x0 + 0.03, 0.05, z0 + 0.09, xf, yr + 0.02, z1 - 0.09, { cast: false });
  rbox(b, m.brick, x0 + 0.02, 0.04, z1 - 0.13, xf - 0.012, 0.187, z1 - 0.028, 0.018, { seg: 4, uv: [0.72, 0.147], uvOff: [0, 0.5] });
  rbox(b, m.brick, x0 + 0.02, 0.04, z0 + 0.028, xf - 0.012, 0.187, z0 + 0.13, 0.018, { seg: 4, uv: [0.72, 0.147], uvOff: [0.3, 0.5] });
  for (const x of [x0 + 0.12, (x0 + xf) / 2, xf - 0.12]) for (const z of [z1 - 0.075, z0 + 0.075]) { lathe(b, m.black, [[0.001, -0.006], [0.016, -0.006], [0.018, 0], [0.016, 0.006], [0.001, 0.006]], x, 0.018, z, { seg: 14, rz: 90 }); b.cyl(m.steelDull, x, 0.03, z, 0.006, 0.016, { seg: 8 }); }
  b.solid(x0, 0, z0, x1, BED.top, z1);

  /* the laptop bag: soft black nylon, a pocket on its front, its zip, two handles standing up, the strap fallen
     over its left end */
  b.push(0.95, 0, z1 + 0.13, 2);
  const lean = 0.055;
  soft(b, m.nylonBlack, -0.175, 0, -0.045, 0.175, 0.27, 0.045, { r: 0.034, bulge: 0.04, lean: [0, -lean], step: 0.035, wobble: 0.006, seed: 15, uv: [0.05, 0.05] });
  soft(b, m.nylonBlack, -0.155, 0.02, 0.018, 0.155, 0.19, 0.07, { r: 0.022, pinch: 0.25, lean: [0, -0.036], step: 0.035, wobble: 0.004, seed: 16, uv: [0.05, 0.05] });
  tube(b, m.zip, [[-0.14, 0.185, 0.032], [0, 0.192, 0.036], [0.14, 0.185, 0.032]], 0.0028, { smooth: true, radial: 5 });
  for (const [z, h] of [[-0.075, 0.075], [-0.03, 0.06]]) ribbon(b, m.nylonBlack, [[-0.07, 0.225, z], [-0.066, 0.26 + h * 0.4, z + 0.002], [-0.035, 0.262 + h, z + 0.008], [0.035, 0.262 + h, z + 0.008], [0.066, 0.26 + h * 0.4, z + 0.002], [0.07, 0.225, z]], 0.022, [0, 0, 1], { th: 0.004 });
  ribbon(b, m.nylonBlack, [[-0.165, 0.245, -0.055], [-0.215, 0.235, -0.02], [-0.235, 0.13, 0.03], [-0.225, 0.04, 0.05], [-0.19, 0.01, 0.075], [-0.13, 0.006, 0.09]], 0.032, [[0.2, 1, 0], [-0.7, 0.7, 0], [-1, 0, 0], [-1, 0.3, 0], [-0.2, 1, 0], [0, 1, 0]], { th: 0.0035 });
  b.pop(); b.solid(0.77, 0, z1 + 0.05, 1.13, 0.28, z1 + 0.19);
}
