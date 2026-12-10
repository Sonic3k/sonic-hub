// Pictures of the Cebu world on foot and of the studio behind Tower 2's door, with what each frame costs. Run from the
// module's folder after a build:  node places/cebu/shots.mjs <out dir> <w>x<h> [sang|chieu|toi …]
//   on foot: at each spot of the atlas, looking at its place; then up the room: its views.
import { launch, open } from '../../tools/lib.mjs';
import fs from 'fs';
const [out = 'shots/cebu', size = '1280x720', ...hours] = process.argv.slice(2);
const [w, h] = size.split('x').map(Number);
fs.mkdirSync(out, { recursive: true });
const browser = await launch();
const { page, logs } = await open(browser, { width: w, height: h, place: 'cebu', mobile: w < 700, dpr: w < 700 ? 2 : 1 });
const settle = () => page.evaluate(async () => { const W = window.__world; for (let k = 0; k < 600; k++) { W.step(0.016); if (k % 10 === 0) await new Promise(r => setTimeout(r, 25)); if (k > 30 && W.settled(2)) break; } W.step(0.0001); W.renderOnce(); W.renderOnce(); });
const POSES = {
  'sanh-thap-2': null,                                            // the start: the atlas's spot before Tower 2's door
  'pho-i-villa': [30, -140, 300, 2], 'sugbo': [12.3, -86, 0, 4], 'pyramid-ebloc3': [-30, -20, 250, 3], 'cong-vien': [60, -40, 330, 6], 'xa-avida': [-120, 60, 30, 10],
};
for (const hour of hours.length ? hours : ['chieu']) {
  await page.evaluate(hr => { document.documentElement.classList.remove('intro'); window.__world.setHour(hr); }, hour);
  for (const [name, p] of Object.entries(POSES)) {
    if (p) await page.evaluate(([x, z, hd, pt]) => window.__world.footTo(x, z, hd, pt), p);
    await settle();
    const c = await page.evaluate(() => { const W = window.__world, c = W.cost(); W.renderOnce(); return { calls: W.info().calls, tris: W.info().tris, foot: W.foot() && { x: +W.foot().x.toFixed(1), z: +W.foot().z.toFixed(1), walk: W.foot().walk, site: W.foot().site }, tiles: W.tiles().live }; });
    await page.screenshot({ path: `${out}/${w < h ? 'p' : 'l'}_${hour}_${name}.png` });
    console.log(hour, name, JSON.stringify(c));
  }
  /* through the door and up: the studio's views */
  const inn = await page.evaluate(async () => { const W = window.__world, d = W.doors()[0]; if (!d) return null; W.setWhen('2021-03-05'); await W.enter(d.id, true); return W.inside(); });
  console.log('inside', inn && { id: inn.id, hour: inn.hour, builtMs: inn.builtMs, meshes: inn.meshes, dots: inn.dots.length });
  if (inn) for (const [v, pose] of inn.views) {
    await page.evaluate(ps => { const W = window.__world; W.walker().setPose(...ps); W.step(0.016); W.renderOnce(); W.renderOnce(); }, pose);
    const i = await page.evaluate(() => window.__world.info());
    await page.screenshot({ path: `${out}/${w < h ? 'p' : 'l'}_${hour}_phong_${v}.png` });
    console.log(hour, 'room', v, i.calls, 'calls', i.tris, 'tris');
  }
  await page.evaluate(async () => { await window.__world.leave(true); });
}
if (logs.length) console.log('LOGS', logs.slice(0, 12).join('\n'));
await browser.close();
