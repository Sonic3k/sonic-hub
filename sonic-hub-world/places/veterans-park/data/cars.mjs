// node places/veterans-park/data/cars.mjs (from the module's folder): the streets' own plain bodies (engine/world/carloft.js: four kinds, no make's), whole, as parts for the kit → data/cars.json
import fs from 'fs';
import { loft } from '../../../engine/world/carloft.js';
const r = (v, k) => Math.round(v * k) / k, KIND = (o, [a, b, c]) => o > .5 ? 'carpaint' : a > .2 && b < .1 ? 'cartail' : o < -.5 ? (a > .3 ? 'carlight' : 'carglass') : a > .6 ? 'plate' : a > .25 ? 'carwheel' : 'cartrim', out = [];
for (const kind of [0, 1, 2, 3]) {
  const g = loft(kind, true), n = g.position.length / 3, T = g.index || Array.from({ length: n }, (_, i) => i), parts = {};
  for (let t = 0; t < T.length; t += 3) {
    const v = [T[t], T[t + 1], T[t + 2]], k = KIND(g.own[v[0]], [0, 1, 2].map(q => g.color[3 * v[0] + q])), q = parts[k] || (parts[k] = { mat: k, P: [], N: [], T: [], seen: new Map() });
    q.T.push(v.map(i => { const P = [0, 1, 2].map(a => r(g.position[3 * i + a], 1000)), N = [0, 1, 2].map(a => r(g.normal[3 * i + a], 100)), key = P.join() + '|' + N.join(); if (!q.seen.has(key)) { q.seen.set(key, q.P.length); q.P.push(P); q.N.push(N); } return q.seen.get(key); }));
  }
  out.push(Object.values(parts).map(({ mat, P, N, T }) => ({ mat, P, N, T: T.filter(t => t[0] !== t[1] && t[1] !== t[2] && t[0] !== t[2]) })));
}
fs.writeFileSync(new URL('./cars.json', import.meta.url), JSON.stringify(out)); console.log(out.map(k => k.map(q => `${q.mat} ${q.T.length}`).join(', ')).join('\n'));
