/* The floor he worked on, in the east one of the two dark towers on Imperial Highway: his desk by the south glass, the bars and the
   coffee corner in the west, the rooms behind glass, the passage along the desks, the tables in the east, as they were on 29 April
   2021, when he photographed them (IMG_6727 … 6747). A site of the South Bay world that stands high over its ground: through its
   glass lie the freeway with its cars, the airport, the hills — the world itself, not a picture of it.

   Its shapes and their light were made beforehand (data/att/: office.py, office_bake.py → world/office/; engine/glow.js reads
   them); att-office.json, written with them, holds what stops the walker. What is seen and what is guessed: data/att/office.py.
   Nothing of it is fetched before he is at its door. */
import { glow, filesOf } from '../../engine/glow.js';
import O from './att-office.json';

const [X, Y, Z] = O.at, [L, W] = O.size;
export const officeWalk = { area: [[X + 0.42, Z + 0.42, X + L - 0.42, Z + W - 0.42]], floor: () => Y, apart: Y, tapRange: 16, speed: 1.35 };
export const officeAt = [X + L / 2, Z + W / 2];

export function buildOffice({ scene, shared, ctx, renderer }) {
  for (const [x0, y0, z0, x1, y1, z1] of O.solids) shared.solids.push({ x0, y0, z0, x1, y1, z1 });
  ctx.hot.push({ id: 'thang-may', pos: O.lift, r: 0.35, to: O.down });
  let g = null, hour = ctx.hour, ready = false, stale = false, there = false, gone = false, rest = null;
  const inside = p => p.x > X - 0.5 && p.x < X + L + 0.5 && p.z > Z - 0.5 && p.z < Z + W + 0.5 && p.y > Y - 0.5 && p.y < Y + 4.5;
  function fetch_() {
    g = glow(filesOf('south-bay') + 'office/', 'office', { hour, quiet: true, cells: 15, least: 6000 }); scene.add(g.group);
    g.built.then(() => g.settled()).then(() => { if (gone) return; ready = stale = true; }, e => { console.warn('the office did not come:', e && e.message || e); ready = true; });
  }
  return {
    /** the page's black waits for it when he comes up by the lift */
    get waiting() { return there && !ready; },
    setHour(id) { hour = id; if (g) g.setHour(id).then(() => { stale = true; }, () => {}); },
    animate(dt, clock, cam) {
      there = inside(cam.position); const near = cam.onFoot && Math.hypot(cam.position.x - O.door[0], cam.position.z - O.door[2]) < 40;
      if (!g && (there || near)) fetch_();
      if (!g) return; g.group.visible = there && ready;
      if (there && ready && stale) { stale = false; const root = scene.parent || scene, hide = []; root.traverse(o => { if (o.isSprite) hide.push(o); }); g.mirror(renderer, root, hide); if (rest) rest.dispose(); rest = g.mirror(renderer, root, hide, 'nam'); if (rest) g.wear('', rest.texture); }   // (what is not said to stand in one part of the floor mirrors its middle, not the sky outside)
    },
    set: () => g, dispose() { gone = true; if (rest) rest.dispose(); if (g) g.dispose(); },
  };
}
