/* The ground of the Lotte tower at the end of Liễu Giai, and what stood on it: a field behind a wall until 2009, then a building site behind blue sheets; the glass front toward the street, of which nothing
   but a bare frame stood in November 2013; its forecourt.

   What it rests on. The satellite's pictures of 30/3/2000, 5/11/2002 and 13/10/2008 (grass, a wall, trees before it), 22/6/2009 and 9/2/2010 (the same, blue sheets round it), 30/9/2012 (bare before the tower),
   3/11 and 3/12/2013 (a flat roof there), 17/12/2014 (finished). His picture of 30/11/2013 sees past the front's place: it was no higher than the trees then. Its outline and its 36 m: the map (way 1195985608); its
   glass with blue six-sided spots, the canopy round it, the shops below: the street's pictures of 4/2017. Guessed: when the frame began and when the glass was on, the wall's height, what lay on the forecourt.
   The map has little houses on this ground; the city leaves them out. */
import { rise, lid, sheet, dice } from './index.js';
const G0 = -13.4, flat = (x, z) => [x, z];
const LOT = [[-251, 392.5], [-234.5, 464.5], [-249.5, 492], [-326, 507.5], [-337, 412]];
const FRONT = [[-277.8, 397.4], [-259, 392.8], [-254.6, 393.4], [-251.6, 396.6], [-249.8, 402], [-248.9, 408], [-248.7, 414], [-250.2, 419.4], [-253, 423.4]];
/** what it was from which day on */
const TIMES = [['', 'field'], ['2009-04', 'site'], ['2013-10', 'frame'], ['2014-01', 'gates'], ['2014-06', 'open']];
/** the sheets along the street, and where they stand open from 2014 on, when the street's walk has its two ways in (data/city/drawn/lieu-giai.txt: mouths at 577 and 589): what is left of that side */
const LEFT = [[0, 0.43], [0.55, 0.6], [0.7, 1]], sheets = (THREE, gates, mat) => { const [A, B] = LOT, at = f => [A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f]; return gates ? [...LEFT.map(([a, b]) => [at(a), at(b)]), ...LOT.slice(1).map((q, i) => [q, LOT[(i + 2) % LOT.length]])].map(l => rise(THREE, l, G0, G0 + 2.4, flat, 4, 4, mat)) : [rise(THREE, LOT, G0, G0 + 2.4, flat, 4, 4, mat)]; };
// (the row of trees on the pavement before it, until 2013: data/city/drawn/lieu-giai.txt)

/** the two ways in slope up to the paving from the street's roadway: [the roadway's two corners, the paving's two] each */
const SLOPES = [[[-243.5, 422.55], [-242.15, 429.1], [-243.35, 429.35], [-244.7, 422.8]], [[-241.15, 433.85], [-240.05, 439.45], [-241.25, 439.7], [-242.35, 434.1]]], slope = (THREE, q, y, up, mat) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(q.flatMap(([x, z], i) => [x, i < 2 ? y : up, z]), 3)); g.setIndex([0, 2, 1, 0, 3, 2]); g.computeVertexNormals(); return new THREE.Mesh(g, mat); };

/** 12 m by 12 m of its glass: pale panes, on each a blue spot with six sides, every second row half a pane on */
const spots = THREE => sheet(THREE, 512, 512, g => {
  const r = dice(17); g.fillStyle = '#8d9da6'; g.fillRect(0, 0, 512, 512); for (let y = 0; y < 8; y++) for (let x = 0; x < 9; x++) { const X = x * 64 - (y % 2) * 32, Y = y * 64, l = 0.92 + 0.14 * r(); g.fillStyle = `rgb(${146 * l | 0},${163 * l | 0},${172 * l | 0})`; g.fillRect(X + 1, Y + 1, 62, 62); g.fillStyle = `rgb(${74 * l | 0},${108 * l | 0},${152 * l | 0})`; g.beginPath(); for (const [a, b] of [[8, 32], [20, 12], [44, 12], [56, 32], [44, 52], [20, 52]]) g.lineTo(X + a, Y + b); g.fill(); }
  g.fillStyle = '#6f7f89'; for (let y = 0; y < 8; y++) g.fillRect(0, y * 64, 512, 2);
});
/** 8 m by 7 m of the shops under the canopy; lit from inside by night */
const shop = THREE => sheet(THREE, 512, 448, g => {
  const r = dice(19); g.fillStyle = '#4c5458'; g.fillRect(0, 0, 512, 448); for (let x = 0; x < 4; x++) for (let y = 0; y < 2; y++) { const l = 0.8 + 0.4 * r(); g.fillStyle = `rgb(${104 * l | 0},${122 * l | 0},${128 * l | 0})`; g.fillRect(x * 128 + 5, y * 210 + 6, 118, 200); } g.fillStyle = '#8b9296'; g.fillRect(0, 426, 512, 22);
});
/** a flat ground inside a ring that has no hollow, in pieces of `s` metres so that shade can lie on it */
function ground(THREE, ring, y, s, w, mat) {
  let area = 0; ring.forEach(([a, b], i) => { const [c, d] = ring[(i + 1) % ring.length]; area += a * d - c * b; }); const R = area > 0 ? ring : [...ring].reverse(), p = [], u = [], ix = [], x0 = Math.min(...R.map(q => q[0])), x1 = Math.max(...R.map(q => q[0])), z0 = Math.min(...R.map(q => q[1])), z1 = Math.max(...R.map(q => q[1]));
  for (let x = x0; x < x1; x += s) for (let z = z0; z < z1; z += s) {
    let P = [[x, z], [x + s, z], [x + s, z + s], [x, z + s]]; for (let i = 0; i < R.length && P.length; i++) { const [a, b] = R[i], [c, d] = R[(i + 1) % R.length], side = q => (c - a) * (q[1] - b) - (d - b) * (q[0] - a), Q = []; P.forEach((q, k) => { const n = P[(k + 1) % P.length], e = side(q), f = side(n); if (e >= 0) Q.push(q); if ((e >= 0) !== (f >= 0)) { const t = e / (e - f); Q.push([q[0] + (n[0] - q[0]) * t, q[1] + (n[1] - q[1]) * t]); } }); P = Q; }
    if (P.length < 3) continue; const v = p.length / 3; for (const [a, b] of P) { p.push(a, y, b); u.push(a / w, b / w); } for (let k = 1; k + 1 < P.length; k++) ix.push(v, v + k + 1, v + k);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setIndex(ix); g.computeVertexNormals(); return new THREE.Mesh(g, mat);
}
/** 8 m by 8 m of rough grass, of paving */
const grass = THREE => sheet(THREE, 256, 256, g => { const r = dice(23); g.fillStyle = '#5f6b3c'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 2600; i++) { const l = 0.7 + 0.6 * r(); g.fillStyle = r() < 0.16 ? `rgba(${132 * l | 0},${116 * l | 0},${82 * l | 0},0.5)` : `rgba(${92 * l | 0},${108 * l | 0},${54 * l | 0},0.7)`; g.fillRect(r() * 256, r() * 256, 2 + 7 * r(), 2 + 5 * r()); } });
const slabs = THREE => sheet(THREE, 256, 256, g => { const r = dice(29); for (let y = 0; y < 10; y++) for (let x = 0; x < 10; x++) { const l = 0.93 + 0.1 * r(); g.fillStyle = `rgb(${150 * l | 0},${148 * l | 0},${142 * l | 0})`; g.fillRect(x * 25.6, y * 25.6, 25, 25); } });

export default {
  id: 'lotte-dat', name: 'khu đất Lotte Center', at: [-290, 450], reach: 900,
  ring: [-252, 389.5, -232.5, 464.5, -248.4, 493, -353.3, 512, -353.3, 496.1, -370.1, 417.4, -277.8, 396],
  stage: d => TIMES.filter(q => q[0] <= d).pop()[1],
  make({ THREE, stage }) {
    const std = o => new THREE.MeshStandardMaterial(o), both = { side: THREE.DoubleSide }, o = new THREE.Group(), bare = std({ color: '#8f8a80' });
    if (stage === 'field') o.add(ground(THREE, LOT, G0 + 0.06, 5, 8, std({ map: grass(THREE) })), rise(THREE, LOT, G0, G0 + 1.9, flat, 4, 4, std({ color: '#a59d8a', ...both })));
    if (stage === 'site' || stage === 'frame' || stage === 'gates') o.add(...sheets(THREE, stage === 'gates', std({ color: '#8390bd', ...both })));
    if (stage === 'frame' || stage === 'gates') o.add(rise(THREE, FRONT, G0, G0 + 8.2, flat, 4, 4, std({ color: '#7b4a3c' })), lid(THREE, FRONT, G0 + 8.2, flat, bare));
    if (stage === 'open') {
      const lights = shop(THREE), rim = std({ color: '#9fb0ba' }), out = ([x, z]) => { const a = Math.atan2(z - 408, x + 270); return [x + Math.cos(a) * 4.2, z + Math.sin(a) * 4.2]; }, brim = [FRONT[1], ...FRONT.slice(1, -1).map(out), FRONT[8]];
      o.add(rise(THREE, FRONT, G0, G0 + 7, flat, 8, 7, std({ map: lights, emissive: '#ffd9a0', emissiveMap: lights, emissiveIntensity: 0.9 })), rise(THREE, FRONT, G0 + 7, G0 + 36, flat, 12, 12, std({ map: spots(THREE) })), lid(THREE, FRONT, G0 + 36, flat, bare));
      o.add(rise(THREE, brim, G0 + 6.9, G0 + 7.4, flat, 4, 4, rim), lid(THREE, brim, G0 + 7.4, flat, rim), ground(THREE, LOT, G0 + 0.14, 5, 8, std({ map: slabs(THREE) })), ...SLOPES.map(q => slope(THREE, q, G0 + 0.012, G0 + 0.146, std({ color: '#8d8a83' }))));      // (a finger over the walk that reaches in under it)
    }
    return o;
  },
};
