// How strong each light of a dated room is on a day, found by its photographs: the built view from each standpoint of that state is held
// against numbers read from the photograph (the mean colour of 8 by 6 cells; the photograph itself is never read here), and the state's
// `level` (things.js: NIGHTS) is searched for the smallest difference. A telephone opens its eye anew for every picture, so each
// picture has a gain of its own here; the gains of a state's pictures are held to a mean of 1. From the module's folder after a build:
//   PLACE=anza-20606 node tools/room-light.mjs <cells.json> <hour> <id,id…> [name=value …]     names: those of a row's `level` (engine/room.js: all bowl patch glow shade air fill sky env sun …); `!name=value` holds it, `at=[x,y,z]`, `tint=#…` as in NIGHTS; `law.back=0.5`: what the lamp does on every night (engine/room.js: LAMP; the rows then keep their own levels, and nights may be taken together)
// cells.json: { "<standpoint>": [[r, g, b] × 48] } row by row, null for a cell not to be counted (somebody stands there). Prints the level found and what is left cell by cell.
import fs from 'fs';
import { launch, open, PLACE } from './lib.mjs';
const { STANDPOINTS } = await import(`../places/${PLACE}/standpoints.js`), [file, hour, ids, ...set] = process.argv.slice(2), CELLS = JSON.parse(fs.readFileSync(file)), DIAG = 43.27;
const start = {}, held = new Set(); for (const s of set) { let [k, v] = s.split('='); if (k[0] === '!') { k = k.slice(1); held.add(k); } start[k] = v[0] === '#' ? v : v[0] === '[' ? JSON.parse(v) : +v; }
const list = STANDPOINTS.filter(s => ids.split(',').includes(s.id)), browser = await launch(), pages = {};
const shape = s => { const k = s.wide ?? 4 / 3, long = Math.round(500 * k / Math.hypot(k, 1)), short = Math.round(500 / Math.hypot(k, 1)); return s.up ? [short, long] : [long, short]; };
for (const key of new Set(list.map(s => String(shape(s))))) {
  const [width, height] = key.split(',').map(Number), { page } = await open(browser, { width, height, place: PLACE, mobile: false }); await page.addStyleTag({ content: 'body > *:not(#scene):not(canvas), .hud, #ui { visibility: hidden !important }' }); await page.evaluate(() => window.__world.hideIntro()); pages[key] = page;
}
const lum = c => 0.30 * c[0] + 0.59 * c[1] + 0.11 * c[2], gains = {};
const shot = (s, level, gain) => { const [w, h] = shape(s), fov = 2 * Math.atan(h / 2 / (s.mm / DIAG * Math.hypot(w, h))) * 180 / Math.PI;
  return pages[String(shape(s))].evaluate(([s, fov, hour, level, gain]) => {
    const W = window.__world, cam = W.camera(), sc = W.scene(), L = W.live(), at = s.taken; if (window.__at !== s.year + hour) { W.setYear(s.year); W.setHour(hour); window.__at = s.year + hour; }
    const n = L.room.parts.nights.find(q => (!q.from || at >= q.from) && (!q.to || at < q.to) && q[hour]); if (!n) throw new Error('no night for ' + s.id); const law = Object.entries(level).filter(q => q[0].startsWith('law.')); for (const [k, v] of law) L.room.parts.law[k.slice(4)] = v; if (!law.length) n[hour].level = level; L.setDate(at); L.door(!!s.shut); W.setFov(fov); W.setPose(...s.pose.slice(0, 5));
    let own = null; sc.onBeforeRender = (r, q, c) => { if (c !== cam) return; own ??= r.toneMappingExposure; r.toneMappingExposure = own * gain; c.rotation.z = s.pose[5] * Math.PI / 180; c.updateMatrixWorld(true); }; sc.onAfterRender = (r, q, c) => { if (c === cam && own) r.toneMappingExposure = own; };
    if (!window.__dots) { window.__dots = 1; sc.traverse(o => { if (o.isSprite) o.visible = false; }); }
    W.renderOnce(); const cv = document.getElementById('scene'), q = document.createElement('canvas'), nx = s.up ? 6 : 8, ny = s.up ? 8 : 6; q.width = nx * 10; q.height = ny * 10; const g = q.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(cv, 0, 0, q.width, q.height); const d = g.getImageData(0, 0, q.width, q.height).data, o = [];
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const c = [0, 0, 0]; for (let y = 0; y < 10; y++) for (let x = 0; x < 10; x++) for (let k = 0; k < 3; k++) c[k] += d[((j * 10 + y) * nx * 10 + i * 10 + x) * 4 + k] / 100; o.push(c.map(Math.round)); } return o;
  }, [s, fov, hour, level, gain]); };
const mean = (P, a) => { let t = 0, n = 0; P.forEach((p, i) => { if (p) { t += lum(a[i]); n++; } }); return t / n; };
const look = async level => { const out = {}; for (const s of list) { const P = CELLS[s.id], want = mean(P, P); let g = gains[s.id] ?? 1, got; for (let k = 0; k < 4; k++) { got = await shot(s, level, g); const r = want / Math.max(1, mean(P, got)); if (Math.abs(r - 1) < 0.02) break; g = Math.min(8, Math.max(0.12, g * r ** 1.6)); } gains[s.id] = g; out[s.id] = got; } return out; };
const score = got => { let e = 0, n = 0; for (const s of list) CELLS[s.id].forEach((p, i) => { if (!p) return; const b = got[s.id][i], d = Math.abs(lum(p) - lum(b)); e += Math.min(d, 60) + 0.1 * Math.abs((p[0] - p[2]) - (b[0] - b[2])); n++; }); const m = list.reduce((a, s) => a + Math.log(gains[s.id]), 0) / list.length; return e / n + 6 * Math.abs(m); };
let best = { ...start }, e = score(await look(best)), runs = 1; console.log('start', JSON.stringify(best), e.toFixed(2)); const keys = Object.keys(start).filter(k => !held.has(k) && typeof start[k] === 'number');
for (const f of [2, 1.5, 1.25, 1.1]) for (let again = true, turn = 0; again && turn < 4; turn++) { again = false; for (const k of keys) for (const q of [f, 1 / f]) { for (;;) { const t = { ...best, [k]: +(best[k] * q).toPrecision(3) }, x = score(await look(t)); runs++; if (x < e - 0.02) { best = t; e = x; again = true; } else break; } } }
const got = await look(best); console.log('found', JSON.stringify(best), e.toFixed(2), `(${runs} looks)`);
for (const s of list) { const P = CELLS[s.id], n = s.up ? 6 : 8; const lin = v => ((v / 255 + 0.055) / 1.055) ** 2.4, C = [0, 1, 2].map(k => { let a = 0, b = 0; P.forEach((p, i) => { if (p && Math.max(...p) < 236 && lum(p) > 40) { a += Math.log(lin(p[k]) / lin(p[1])); b += Math.log(lin(got[s.id][i][k] + 1) / lin(got[s.id][i][1] + 1)); } }); return Math.exp((a - b) / P.length); });
  console.log(`${s.id}: photograph ${Math.round(mean(P, P))}, built ${Math.round(mean(P, got[s.id]))}, gain ${gains[s.id].toFixed(2)}, its light is redder ×${C[0].toFixed(2)}, bluer ×${C[2].toFixed(2)}`); for (let j = 0; j < P.length / n; j++) console.log('   ' + Array.from({ length: n }, (_, i) => (P[j * n + i] ? `${Math.round(lum(P[j * n + i]))}/${Math.round(lum(got[s.id][j * n + i]))}` : '-').padStart(8)).join('')); }
await browser.close();
