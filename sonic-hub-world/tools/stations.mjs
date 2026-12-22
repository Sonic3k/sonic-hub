// Photographs a world from a list of stations (the shop's sheet tool). From the module's folder, after a build:
//   node tools/stations.mjs <list.json> <outdir> [sang|chieu|toi]   — list: [{ name, x, z, route, s, h?, eye?, look?, fov? }]: one
// picture each (512 × 384; from above unless eye/look are given). LOOK=hoat-hinh in the environment opens the page in that look.
import fs from 'fs';
import { launch, open } from './lib.mjs';
const [listFile, out, hour = 'chieu'] = process.argv.slice(2), list = JSON.parse(fs.readFileSync(listFile));
const browser = await launch();
const { page, logs } = await open(browser, { width: 512, height: 384, place: 'south-bay', query: process.env.LOOK ? '?look=' + process.env.LOOK : '' });
await page.evaluate(h => { const W = window.__world; W.go(); W.setHour(h); }, hour);
await page.addStyleTag({ content: '#top, #road, #bar, .pads, #intro, #arrive, #unit, #load, #speed, #stick, #card { display: none !important }' });
let cur = null;
for (const it of list) {
  await page.evaluate(async ([it, same]) => {
    const W = window.__world; if (!same) await W.route(it.route); W.at(it.s);
    for (let w = 0; w < 160 && !W.settled(2); w++) await new Promise(f => setTimeout(f, 50));
    const eye = it.eye || [it.x, it.h || 60, it.z], look = it.look || [it.x, 0, it.z - 0.05];
    W.from(eye, look, it.fov || 50); for (let k = 0; k < 8; k++) { W.step(1 / 60); await new Promise(f => setTimeout(f, 40)); }
    for (let w = 0; w < 100 && !W.settled(2); w++) await new Promise(f => setTimeout(f, 50));
    W.draw();
  }, [it, cur === it.route]);
  cur = it.route; await page.screenshot({ path: `${out}/${it.name}.png` });
}
console.log(list.length, 'pictures;', logs.slice(0, 3).join(' | '));
await browser.close();
