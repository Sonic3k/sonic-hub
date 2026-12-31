// node places/griffith-observatory/data/car.mjs (from the module's folder): the street's own cars (engine/world/cars.js: four plain bodies, no make's) as parts for the kit → data/car.json
import fs from 'fs';
import { carBody } from '../../../engine/world/cars.js';
const r = (v, k) => Math.round(v * k) / k, KIND = ([a, b]) => a === 1 && b === 1 ? 'carpaint' : a < .06 ? (b > a * 1.2 ? 'carglass' : 'cartrim') : a > .7 ? 'carlight' : b > .3 ? 'carwheel' : 'cartail', out = [];
for (const kind of [0, 1, 2, 3]) {
  const g = carBody(kind, 0), p = g.attributes.position.array, n = g.attributes.normal.array, c = g.attributes.color.array, parts = {};
  for (let i = 0; i < p.length / 3; i++) {
    const k = KIND([c[3 * i], c[3 * i + 1], c[3 * i + 2]]), q = parts[k] || (parts[k] = { mat: k, P: [], N: [], T: [], seen: new Map() }), P = [r(p[3 * i], 1000), r(p[3 * i + 1], 1000), r(p[3 * i + 2], 1000)], N = [r(n[3 * i], 100), r(n[3 * i + 1], 100), r(n[3 * i + 2], 100)], key = P.join() + '|' + N.join();
    if (!q.seen.has(key)) { q.seen.set(key, q.P.length); q.P.push(P); q.N.push(N); }
    if (i % 3 === 0) q.T.push([]); q.T.at(-1).push(q.seen.get(key));
  }
  out.push(Object.values(parts).map(({ mat, P, N, T }) => ({ mat, P, N, T: T.filter(t => t[0] !== t[1] && t[1] !== t[2] && t[0] !== t[2]) })));
}
fs.writeFileSync(new URL('./car.json', import.meta.url), JSON.stringify(out)); console.log(out.map(k => k.map(q => `${q.mat} ${q.T.length}`).join(', ')).join('\n'));
