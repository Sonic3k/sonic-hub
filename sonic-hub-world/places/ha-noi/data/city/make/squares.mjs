/* node squares.mjs x0 z0 x1 z1 out.json : what the city's squares hold in a box, in the region's metres, read out of the files the page reads (world/ha-noi/city):
   houses, walls, trees, poles, ground (ty: 0 roadway, 1 walk …) with the square and the number each has there, the ways by name. For drawn.py. */
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
import { cityWork } from '../../../../../engine/city/work.js'; import { ears } from '../../../../../engine/city/ears.js';
const dir = path.join(path.dirname(fileURLToPath(import.meta.url)), '../../../world/city'), [x0, z0, x1, z1, out] = process.argv.slice(2).map((v, i) => (i < 4 ? +v : v)), TS = 200;
globalThis.fetch = async u => { const f = path.join(dir, u); return fs.existsSync(f) ? { ok: true, arrayBuffer: async () => { const q = fs.readFileSync(f); return q.buffer.slice(q.byteOffset, q.byteOffset + q.byteLength); } } : { ok: false, status: 404 }; };
const src = cityWork.toString().replace('  return {\n    async init(m) {', '  return {\n    read,\n    async init(m) {'), W = (0, eval)('(' + src + ')')(ears()), index = JSON.parse(fs.readFileSync(path.join(dir, 'index.json')));      // (its reader is inside the Worker's function: handed out here)
await W.init({ base: '', kit: null, rules: {}, suns: [], index }); const O = { n: {}, houses: [], walls: [], trees: [], poles: [], ways: [], ground: [] };
for (let i = Math.floor(x0 / TS); i <= Math.floor(x1 / TS); i++) for (let j = Math.floor(z0 / TS); j <= Math.floor(z1 / TS); j++) {
  const t = await W.read(i, j); if (!t) continue; const sq = i + '_' + j, X = v => +(v / 100 + i * TS).toFixed(2), Z = v => +(v / 100 + j * TS).toFixed(2), pts = (p, a, n) => Array.from({ length: n }, (_, k) => [X(p[2 * (a + k)]), Z(p[2 * (a + k) + 1])]);
  O.n[sq] = [t.hn.length, t.fn.length, t.tp.length / 2, t.sp.length / 2]; let a = 0;
  for (let k = 0; k < t.hn.length; k++) { const n = t.hn[k]; O.houses.push({ sq, k, ring: pts(t.hp, a, n), h: t.hh[k] / 100, kind: t.hk[k], street: (t.streets || [])[t.hw[k]] || '' }); a += n; }
  a = 0; for (let k = 0; k < t.fn.length; k++) { O.walls.push({ sq, k, kind: t.fk[k], line: pts(t.fp, a, t.fn[k]) }); a += t.fn[k]; }
  for (let k = 0; k < t.tp.length / 2; k++) O.trees.push({ sq, k, at: [X(t.tp[2 * k]), Z(t.tp[2 * k + 1])], kind: t.tk[3 * k], h: t.tk[3 * k + 1] / 10 });
  for (let k = 0; k < t.sp.length / 2; k++) O.poles.push({ sq, k, at: [X(t.sp[2 * k]), Z(t.sp[2 * k + 1])], kind: t.sk[3 * k], a: t.sk[3 * k + 1], u: t.sk[3 * k + 2] });
  a = 0; for (let k = 0; k < t.wn.length; k++) { O.ways.push({ sq, k, kind: t.wk[k], w: t.ww[k] / 20, name: t.names[t.wi[k]] || '', line: pts(t.wp, a, t.wn[k]) }); a += t.wn[k]; }
  let pa = 0, ra = 0; for (let k = 0; k < t.gt.length; k += 2) { const R = []; for (let r = 0; r < t.gt[k + 1]; r++) { const n = t.gn[ra++]; R.push(pts(t.gp, pa, n)); pa += n; } O.ground.push({ sq, k: k / 2, ty: t.gt[k] & 15, own: t.gt[k] >> 4, rings: R }); }
}
fs.writeFileSync(out, JSON.stringify(O)); console.log(Object.entries(O).map(([k, v]) => k + ' ' + (v.length ?? Object.keys(v).length)).join(', '));
