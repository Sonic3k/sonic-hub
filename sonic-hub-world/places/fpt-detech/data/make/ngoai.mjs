// node places/fpt-detech/data/make/ngoai.mjs [folder [days [hours [squares: tren8,…]]]]     what lies outside the school's windows, taken from the quarter's own model (places/ha-noi/buildings/detech) as it
// stood on 28/4/2009 and on 28/8/2012 at the three hours: squares of 74° (../../view.js: from where, which way) → ngoai-<year>-<hour>-<floor><n>.png;
// ngoai.py packs them. Run from sonic-hub-world after a build.
import fs from 'fs'; import { launch, open } from '../../../../tools/lib.mjs'; import { out } from '../../../ha-noi/buildings/detech/plan.js'; import { VIEW } from '../../view.js';
const to = process.argv[2] || '.', N = 768, FLOOR = -13.4 + 0.95, T = 18.5;
/** a point of the plan (x, z) in the street's model: that one, measured on pictures from the air, is a little shorter (the rooms' ruler were their tiles); behind, from the stair's block, whose size is the same in both */
const at = (x, z) => (z < -20 && x > -4 ? out(32.35 + x, -34.9 + (z + 23.96) * 0.937) : out(31.35 + 0.974 * x, (z - 13.2) * 0.9395));
const SHOTS = [...VIEW.duoi.map((q, i) => ['duoi' + i, ...q]), ...VIEW.tren.map((q, i) => ['tren' + i, ...q])];
const days = (process.argv[3] || '2009-04-28,2012-08-28').split(','), hours = (process.argv[4] || 'sang,chieu,toi').split(','), only = process.argv[5] ? process.argv[5].split(',') : null;
process.env.PLACE = 'ha-noi'; const b = await launch();
for (const day of days) {
  const { page, logs } = await open(b, { width: N, height: N, place: 'ha-noi', mobile: false, query: '' });
  await page.evaluate(d => { const W = window.__world; document.documentElement.classList.remove('intro'); W.setWhen(d); const s = document.createElement('style'); s.textContent = 'body *:not(canvas){visibility:hidden !important}'; document.head.append(s); }, day);
  await page.evaluate(async () => { const W = window.__world; for (let n = 0; n < 600 && !(W.site('pho') && W.site('pho').city); n++) { W.step(0.03); await new Promise(q => setTimeout(q, 20)); } const C = W.site('pho').city; C.guests.clear(); C.guests.set = () => C.guests; C.few = () => 0; });      // (nobody stands still for ever outside a window, and nothing on the road; the motorbikes under their roofs stay)
  for (const h of hours) { await page.evaluate(h => window.__world.setHour(h), h);
    for (let i = 0; i < SHOTS.length; i++) {
      const [id, x, y, z, a] = SHOTS[i]; if (only && !only.includes(id)) continue; const [X, Z] = at(x, z), pose = [X, FLOOR + y, Z, a - T, 0];
      const n = await page.evaluate(async ([X, Y, Z, A]) => {
        const W = window.__world, hold = () => W.walker().setPose(X, Y, Z, A, 0); W.footTo(X, Z, A, 0); hold(); let n = 0;
        for (; n < 4000; n++) { W.step(0.03); hold(); const C = W.site('pho').city, B = W.site('detech'); if (C && n > 8 && C.settled(X, Z, 420) && C.things.length > 3 && (!B || (B.state === 'here' && C.planted.has('detech')) || B.state === 'failed') && ![...C.tiles.values()].some(T => [...T.cells.values()].some(c => !c.mesh && !c.none))) break; await new Promise(q => setTimeout(q, 10)); }
        for (let i = 0; i < 12; i++) { W.step(0.1); hold(); await new Promise(q => setTimeout(q, 5)); }
        W.scene().traverse(o => { if (o.name === 'street walkers') o.visible = false; }); W.renderOnce(); W.renderOnce(); return n;
      }, pose);
      await page.screenshot({ path: `${to}/ngoai-${day.slice(0, 4)}-${h}-${id}.png`, timeout: 120000 }); console.log(day, h, id, n);
    } }
  if (logs.length) console.log(logs.slice(0, 5).join('\n')); await page.close();
}
await b.close();
