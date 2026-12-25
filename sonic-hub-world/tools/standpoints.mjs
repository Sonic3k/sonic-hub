// The built room from the standpoints of his photographs (places/<id>/standpoints.js), so that each can be held against its picture.
// From the module's folder after a build: PLACE=<id> node tools/standpoints.mjs <out dir> [id,id…] [look]
// Writes <out dir>/<id>.png and <out dir>/sheet.png — built views only; a photograph is never read here.
import fs from 'fs';
import { launch, open, PLACE } from './lib.mjs';
const { STANDPOINTS } = await import(`../places/${PLACE}/standpoints.js`);

const [out = 'shots/standpoints', only = '', look = ''] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const list = STANDPOINTS.filter(s => !only || only.split(',').includes(s.id));
const browser = await launch(), DIAG = 43.27;
const shots = [];
const shape = s => { const k = s.wide ?? 4 / 3, long = Math.round(1000 * k / Math.hypot(k, 1)), short = Math.round(1000 / Math.hypot(k, 1)); return s.up ? [short, long] : [long, short]; };   // (`wide`: the long side by the short one: 4:3 a photograph, 16:9 a clip's frame)
for (const key of new Set(list.map(s => shape(s).join('x')))) {
  const [w, h] = key.split('x').map(Number), some = list.filter(s => shape(s).join('x') === key);
  const { page, ctx, logs } = await open(browser, { width: w, height: h, place: PLACE, mobile: false, query: look ? '?look=' + look : '' });
  await page.addStyleTag({ content: 'body > *:not(#scene):not(canvas), .hud, #ui { visibility: hidden !important }' });
  await page.evaluate(() => window.__world.hideIntro());
  for (const s of some) {
    const fov = 2 * Math.atan(h / 2 / (s.mm / DIAG * Math.hypot(w, h))) * 180 / Math.PI;
    const url = await page.evaluate(async ([s, fov]) => {
      const W = window.__world, cam = W.camera(), sc = W.scene();
      if (s.phase) await W.setPhase(s.phase); W.setYear(s.year); W.setHour(s.hour);   // (a place whose days have a sky each says which: `phase`)
      W.live().setDate(s.taken); W.live().door(!!s.shut); W.setFov(fov);
      W.setPose(...s.pose.slice(0, 5));
      sc.onBeforeRender = (r, q, c) => { if (c !== cam) return; c.rotation.z = s.pose[5] * Math.PI / 180; c.updateMatrixWorld(true); };
      const dots = []; sc.traverse(o => { if (o.isSprite) { dots.push(o); } }); for (const d of dots) d.material.opacity = 0;
      W.renderOnce(); W.renderOnce();
      const u = document.getElementById('scene').toDataURL('image/png'); for (const d of dots) d.material.opacity = 1; return u;
    }, [s, fov]);
    fs.writeFileSync(`${out}/${s.id}.png`, Buffer.from(url.split(',')[1], 'base64')); shots.push([s.id, url]);
  }
  if (logs.length) console.log(logs.slice(0, 10).join('\n'));
  await ctx.close();
}
shots.sort((a, b) => (a[0] < b[0] ? -1 : 1));
const page = await browser.newPage({ viewport: { width: 1500, height: 300 } });
await page.setContent(`<body style="margin:0;background:#222;font:12px sans-serif;color:#fff"><div style="display:flex;flex-wrap:wrap">${shots.map(([id, u]) => `<div style="width:300px;height:318px;text-align:center"><div>${id}</div><img src="${u}" style="max-width:294px;max-height:300px"></div>`).join('')}</div>`);
await page.screenshot({ path: `${out}/sheet.png`, fullPage: true });
await browser.close();
console.log(`${shots.length} standpoints → ${out}`);
