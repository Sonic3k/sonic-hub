/* The stairs of block K4, from flat 507's floor down to the lane: the scene between the flat and the street. Drawn by
   the block's own builder (k4.js) in full near the stairs — the landings, the flights with the strip for a bicycle up
   the middle, the parapets, the fins, the galleries with their doors and red shutters, as the 2013 clip (MVI_3110)
   shows them going down — and from far along the rest of the block. The city's squares round it are the ones the flat
   and the street show (engine/cells/city.js), seen through the fins.

   Frame: the flat's (x across the block, z along it), the fifth floor at y 0, the ground at GROUND (−13.4). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { FL, ST, GROUND_STEPS as GS, flightA, flightB, stairHall, gallery, body, BLOCK } from './k4.js';
import { GROUND } from '../van-bao-507/frame.js';

/** the stretch of each floor's gallery drawn in full here, and walked (z from … to) */
export const NEAR = [-21, -0.22];

export function buildStairs(w) {
  const g = new THREE.Group(); g.name = 'K4 near the stairs'; g.position.y = GROUND;
  const b = new Builder(null);
  stairHall(b, { detail: true });
  for (let f = 1; f <= 5; f++) {
    gallery(b, f, NEAR[0], NEAR[1], { detail: true, openings: [[ST.zN, ST.zL]] });
    gallery(b, f, BLOCK.z0 + 0.22, NEAR[0], {});
  }
  body(b);
  // a bulb under each landing's ceiling, lit at night
  const bulb = w.ctx.lampMat('#ffd9a0', 2.6, 0.95, 0);
  for (let f = 1; f <= 5; f++) b.sphere(bulb, -1.6, FL(f) + 2.82, -10, 0.06, { seg: 8, cast: false });
  b.build(g);
  g.traverse(o => { if (o.isMesh) o.updateMatrix(); });
  w.scene.add(g);
  return {};
}

/** where one can stand (the height of the floor under the feet; 99 where one cannot), given the feet's height now */
export function stairFloor(x, z, y) {
  const yg = y - GROUND, c = [], m = 0.22;
  for (let f = 1; f <= 5; f++) {
    const L = FL(f);
    if (x > 0.2 && x < 1.56 && z > NEAR[0] && z < -0.45) c.push(L);                                          // the gallery
    if (x > ST.xo + m && x <= 0.2 && z > ST.zN + m && z < ST.zL + 0.02) c.push(L);                            // the landing (open to the gallery)
    if (f >= 2) {
      if (x > ST.xo + m && x < ST.xa - m && z >= ST.zL && z <= ST.zH) c.push(flightA(f, z));
      if (x > ST.xb + m && x < ST.xi - m && z >= ST.zL && z <= ST.zH) c.push(flightB(f, z));
      if (x > ST.xo + m && x < ST.xi - m && z > ST.zH - 0.02 && z < ST.zS - m) c.push(L - 1.6);               // the half landing
    }
  }
  if (x > ST.xo + m && x < ST.xa - m && z >= GS.z0 && z <= GS.z1) c.push(FL(1) - 3 * GS.rise * (z - GS.z0) / (GS.z1 - GS.z0));   // the four steps
  if (x > ST.xo + m && x < ST.xa - m && z > GS.z1 && z <= ST.zS + 0.3) c.push(0);                            // the passage
  if (x > -4.4 && x < -0.75 && z > ST.zS + 0.3 && z < -0.8) c.push(0);                                        // outside its mouth (the street takes over)
  if (!c.length) return 99;
  let best = c[0]; for (const v of c) if (Math.abs(v - yg) < Math.abs(best - yg)) best = v;
  return best + GROUND;
}
