// node pairs.mjs <jobs.json>: [{ out, place, year, hour, eye:[x,y,z], h, p, fov, at?:[x,y,z] }]: the two pages from the places the camera stood in
import fs from 'fs';
process.chdir('/home/claude/sonic-hub/sonic-hub-world');
const { launch, open } = await import('/home/claude/sonic-hub/sonic-hub-world/tools/lib.mjs'); const jobs = JSON.parse(fs.readFileSync(process.argv[2])), b = await launch();
const css = 'body > *:not(canvas):not(#scene){visibility:hidden!important} canvas{visibility:visible!important}';
for (const place of ['van-bao-507', 'ha-noi']) {
  const js = jobs.filter(j => j.place === place); if (!js.length) continue; const { page, logs } = await open(b, { width: js[0].w || 960, height: js[0].hh || 540, mobile: false, place });
  await page.addStyleTag({ content: css }); if (place === 'van-bao-507') await page.evaluate(() => window.__world.hideIntro()); else await page.evaluate(async () => { document.documentElement.classList.remove('intro'); await window.__world.site('van-bao').round.ready('fifth', 'far', 'home', 'lower'); });
  for (const j of js) {
    await page.setViewportSize({ width: j.w || 960, height: j.hh || 540 });
    if (place === 'van-bao-507') await page.evaluate(async j => { const W = window.__world, L = W.live(); for (const o of W.scene().children) if (/dot|spark/i.test(o.name)) o.visible = false; W.setHour(j.hour); W.setYear(j.year); await L.settled(); W.setPose(...j.eye, j.h, j.p); for (let i = 0; i < 8; i++) W.step(0.1); W.setPose(...j.eye, j.h, j.p); W.setFov(j.fov); W.renderOnce(); }, j);
    else await page.evaluate(async j => { const W = window.__world, R = W.site('van-bao').round; W.setHour(j.hour); await Promise.all([...R.sets.values()].map(s => s.g.settled())); const k = W.walker(); if (W.mode && !W.mode()) W.footTo(j.eye[0], j.eye[2], j.h, j.p); k.setPose(...j.eye, j.h, j.p); W.step(0.02); W.from(j.eye, j.at, j.fov); W.renderOnce(); }, j);
    await page.screenshot({ path: `/home/claude/vb/sheets/${j.out}.png`, timeout: 240000 }); console.log(j.out);
    if (place === 'ha-noi') await page.evaluate(() => window.__world.from(null));
  }
  console.log(logs.filter(l => !/GPU stall/.test(l)).slice(0, 4)); await page.close();
}
await b.close();
