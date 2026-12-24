// node /home/claude/sch/seeplace.mjs <out prefix> <phase> <hour> '<view name | x,y,z,h,p[=name]>;…' [w] [h] [fov]     (run in sonic-hub-world after a build)
import { launch, open } from '/home/claude/sonic-hub/sonic-hub-world/tools/lib.mjs';
const [out, phase, hour, list, w = '960', h = '640', fov = ''] = process.argv.slice(2), b = await launch(), { page, logs } = await open(b, { width: +w, height: +h, mobile: false, place: 'phan-dinh-phung' });
await page.evaluate(() => { window.__world.hideIntro(); const s = document.createElement('style'); s.textContent = 'body>*:not(canvas):not(#stage):not(#view){opacity:0!important}'; document.head.append(s); });
await page.evaluate(async ([p, h, f]) => { const W = window.__world; if (W.phase() !== p) await W.setPhase(p); W.setHour(h); await W.live().settled(); if (f) W.setFov(+f); }, [phase, hour, fov]);
let i = 0; for (const v of list.split(';').filter(Boolean)) {
  const [at, nm] = v.split('='), q = at.split(',').map(Number), n = nm || (q.some(Number.isNaN) ? at : String(i)); i++;
  const r = await page.evaluate(async ([at, q]) => { const W = window.__world, t = performance.now(); if (q.some(v => v == null || Number.isNaN(v))) W.goto(at); else W.setPose(...q); for (let k = 0; k < 4; k++) { W.renderOnce(); await new Promise(q => setTimeout(q, 30)); } return { ms: Math.round(performance.now() - t), ...W.info(), exp: 0 }; }, [at, q]);
  await page.screenshot({ path: `${out}_${n}.jpg`, type: 'jpeg', quality: 90, timeout: 120000 }); console.log(n, r.ms + ' ms', 'calls', r.calls, 'tris', r.tris, JSON.stringify(r.pose));
}
if (logs.length) console.log(logs.slice(0, 8).join('\n')); await b.close();
