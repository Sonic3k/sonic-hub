/* V. Padriga Street where it passes the mall's front, in the mall's own frame (mall.js M: x along the front from its south-east
   corner, the street at −z): two carriageways of concrete with a strip of green between them, palms and tall lamps on it, a red
   way across that comes out at the mall's porch, another between yellow bars further on, lawns, a clipped hedge and trees along
   the walk. Where each stands is read off a satellite picture turned into this frame (looked at, not copied), what grows there off
   three street pictures of 2023–2025 on Wikimedia Commons; how things stood in 2021, and the height of the palms, are GUESSED. */
import { rng } from '../../../engine/tex.js';
import { paint, spread } from './kit.js';
import { P } from './mat.js';
import { M, ofM } from './mall.js';
import { trees, palms, clumps, tufts } from './planting.js';
import { lamp } from './street.js';

const G = 0.12;
export function padriga(b, env, parent, walk) {
  const R = rng(63), kerb = P.conc('#b3afa5'), red = P.conc('#8d7068'), bar = paint('#d8cf9a'), wall = P.conc('#8a5c49'), rec = (x0, z0, x1, z1) => [[x0, z0], [x1, z0], [x1, z1], [x0, z1]], purple = [], straps = [], tf = [];
  b.frame(M.x, M.z, M.deg, () => {
    /* the concrete of the two carriageways and the walk, laid a finger over the tiles' own, so that the evening's lamps fall on them; the slabs' joints */
    const road = P.road(), pave = P.conc('#b9b1a6'), EDGE = [[2.6, -9.8], [30, -9.75], [40, -9.5], [50, -9.3], [60, -9.05], [71, -8.72]], off = d => EDGE.map(([x, z]) => [x, z + d]);          // (EDGE: the walk's kerb, as the map has it)
    b.quad(road, '+y', 40.75, -0.004, -24.1, 79.5, 10.8, { cast: false, uv: [3, 3] }); b.slab(road, [[1, -15.95], [80.5, -15.95], [80.5, -8.4], ...off(0.02).reverse(), [1, -9.75]], -0.02, -0.004, { uv: [3, 3] }); b.slab(kerb, [...off(-0.02), ...off(0.17).reverse()], -0.02, 0.15, { uv: [1.5, 1.5] }); b.slab(P.conc('#a39d93'), [...off(-0.7), ...off(0).reverse()], -0.02, 0.037, { uv: [1.5, 1.5] }); b.slab(pave, [...off(0.15), [71, 0.4], [54.4, 0.1], [54.4, -3.5], [0.4, -3.5], [0.4, -8.3]], 0.05, 0.127, { uv: [1.5, 1.5] });
    const joint = paint('#77736a'); for (const [z0, z1] of [[-15.95, -9.75], [-29.2, -18.75]]) { for (let x = -1; x < 82; x += 4.5) b.quad(joint, '+y', x, 0.002, (z0 + z1) / 2, 0.03, z1 - z0, { cast: false }); b.quad(joint, '+y', 40.5, 0.002, (z0 + z1) / 2, 83, 0.03, { cast: false }); }
    /* the ways across: red all over; the further one between two rows of yellow bars */
    for (const [z0, z1] of [[-29.2, -18.7], [-15.95, -9.75]]) { b.quad(red, '+y', 6.3, 0.007, (z0 + z1) / 2, 4, z1 - z0, { cast: false, uv: [2, 2] }); b.quad(red, '+y', 73.3, 0.007, (z0 + z1) / 2, 4.6, z1 - z0, { cast: false, uv: [2, 2] }); for (const x of [69.9, 76.7]) for (const z of spread(z0 + 0.5, z1 - 0.5, 0.95)) b.quad(bar, '+y', x, 0.013, z, 2.2, 0.46, { cast: false }); }
    /* the strip in the middle: kerbs, lawn; a line of clipped hedge on the open stretch, red leaves round the palms' feet */
    for (const [x0, x1] of [[-2.6, 4.2], [8.4, 68.4]]) { b.slab(kerb, rec(x0, -18.7, x1, -15.95), -0.1, 0.16, { uv: [2, 2] }); b.slab(P.lawn(), rec(x0 + 0.16, -18.54, x1 - 0.16, -16.11), 0.1, 0.175, { uv: [2, 2] }); for (let i = 0; i < (x1 - x0) * 2.2; i++) tf.push([...ofM(x0 + 0.4 + R() * (x1 - x0 - 0.8), -18.4 + R() * 2.1), 0.5 + R() * 0.4]); }
    env.plants.hedge(b, 9.2, -17.75, 23.6, -16.95, 0.16, 0.55, '#6f8440', 41); b.slab(kerb, rec(4.2, -18.7, 8.4, -15.95), -0.1, 0.005, { uv: [2, 2] }); b.quad(red, '+y', 6.3, 0.012, -17.3, 4, 2.75, { cast: false, uv: [2, 2] });
    for (const [x0, x1] of [[25.6, 34], [38.4, 67.6]]) for (let x = x0; x < x1; x += 0.34) for (const z of [-18.2, -17.75, -16.95, -16.5]) if (R() < 0.9) purple.push([...ofM(x + R() * 0.2, z + (R() - 0.5) * 0.3), 0.42 + R() * 0.16]);
    /* the walk before the mall: two strips of lawn with small shrubs, the clipped hedge before the canopy, beds under the trees with a hedge along the kerb */
    for (const [x0, z0, x1, z1] of [[8.7, -8.3, 21, -6.3], [8.7, -5.7, 18.4, -4.7]]) { b.slab(kerb, rec(x0, z0, x1, z1), 0.05, 0.16, { uv: [2, 2] }); b.slab(P.lawn(), rec(x0 + 0.1, z0 + 0.1, x1 - 0.1, z1 - 0.1), 0.1, 0.18, { uv: [2, 2] }); for (let i = 0; i < (x1 - x0) * (z1 - z0) * 2.4; i++) tf.push([...ofM(x0 + 0.3 + R() * (x1 - x0 - 0.6), z0 + 0.2 + R() * (z1 - z0 - 0.4)), 0.45 + R() * 0.4]); }
    for (const x of [14.1, 14.8, 15.6]) env.plants.bush(b, x, 0.16, -7.2 + (x % 1) * 0.5, 0.36 + (x % 1) * 0.14, '#7d8f3a', x * 10 | 0);
    env.plants.hedge(b, 5.6, -4.0, 18.4, -2.5, G, 0.72, '#6c8040', 42);
    for (const [x0, x1, zk] of [[28.6, 44.4, -9.0], [46.4, 66.4, -8.45]]) { b.slab(kerb, rec(x0, zk, x1, -5.6), 0.05, 0.24, { uv: [2, 2] }); b.slab(P.earth(), rec(x0 + 0.14, zk + 0.14, x1 - 0.14, -5.74), 0.1, 0.25, { uv: [2, 2] }); env.plants.hedge(b, x0 + 0.25, zk + 0.2, x1 - 0.25, zk + 0.9, 0.24, 0.62, '#66803a', 43 + x0); b.solid(x0, 0, zk, x1, 0.9, -5.6); for (let x = x0 + 0.5; x < x1 - 0.4; x += 0.62) { straps.push([...ofM(x + R() * 0.3, -7.6 + R() * 0.3), 0.8 + R() * 0.3]); if (R() < 0.75) straps.push([...ofM(x + R() * 0.3, -6.9 + R() * 0.3), 0.7 + R() * 0.3]); for (const z of [-6.45, -6.05]) purple.push([...ofM(x + R() * 0.4, z), 0.44 + R() * 0.2]); } }
    /* the mall's name in tall letters behind a low brown wall, a yellow-green hedge at its foot (in plain letters) */
    b.box(wall, 28.7, 0.05, -4.75, 39.6, 0.56, -4.55, { uv: [2, 2], solid: true }); b.box(wall, 28.7, 0.05, -4.55, 28.9, 0.56, -2.9, { uv: [2, 2], solid: true }); b.box(wall, 39.4, 0.05, -4.55, 39.6, 0.56, -2.9, { uv: [2, 2], solid: true }); b.box(P.earth(), 28.9, 0.1, -4.55, 39.4, 0.46, -2.9, { uv: [2, 2], cast: false }); b.solid(28.7, 0, -4.75, 39.6, 1.2, -2.8); env.plants.hedge(b, 29.0, -4.45, 38.2, -3.75, 0.45, 0.42, '#b3bd4e', 47); env.plants.bush(b, 38.7, 0.42, -3.9, 0.52, '#7f8f58', 4);
    const org = env.late('mall name', 1.1, { color: '#d9602c', roughness: 0.45, emissive: '#e0602a', emissiveIntensity: 0 }), wh = env.late('mall name 2', 0.8, { color: '#eeeeea', roughness: 0.45, emissive: '#f4f2ea', emissiveIntensity: 0 }), st = paint('#b4b8ba', 'metal'), f = { font: '800 {} Arial, Helvetica, sans-serif' }; b.words(org, 'AYALA MALLS', 34.2, 1.35, -3.3, 0.98, 0.16, 0, { ...f, width: 6.8 }); b.words(wh, 'CENTRAL BLOC', 33.0, 0.96, -3.34, 0.36, 0.08, 0, { ...f, width: 3.7 }); b.box(st, 30.7, 1.26, -3.27, 37.7, 1.33, -3.19); for (const x of [31.2, 34.2, 37.2]) b.box(st, x - 0.05, 0.4, -3.25, x + 0.05, 1.3, -3.17); b.lamp(34.2, 1.9, -4.2, '#ffcf9a', 3, 0, 0);
    /* tall drums of concrete with a round bush in each at the way across; a bin; the bollards that keep the cars off */
    for (const x of [3.1, 9.6]) { b.lathe(P.conc('#8f8f8a'), [[0.34, 0], [0.46, 0.05], [0.52, 0.72], [0.56, 0.76], [0.56, 0.84], [0.47, 0.84], [0.45, 0.74], [0, 0.74]], x, G, -8.9, { seg: 22 }); env.plants.bush(b, x, G + 0.66, -8.9, 0.5, '#75883c', x * 3 | 0); b.post(x, -8.9, 0.55, 0, 1.4); } for (const x of [4.7, 5.8, 6.9, 8.0]) { b.cyl(paint('#e8e3d6', 'satin'), x, G, -9.35, 0.055, 0.8, { seg: 12 }); b.cyl(paint('#c23a2c', 'satin'), x, G + 0.52, -9.35, 0.057, 0.14, { seg: 12 }); b.post(x, -9.35, 0.1, 0, 1); }
  });
  /* trees along the walk, by the crowns seen from above; the round dark one and the pale one at the corner; a tree and the palms of the middle strip */
  const at = (x, z, r, h, k) => [...ofM(x, z), r, h, k];
  trees(parent, [at(25.4, -7.7, 3.9, 8.4, 'open'), at(35.6, -7.1, 4.9, 8.8, 'rain'), at(43.7, -6.4, 4.4, 8, 'open'), at(49.2, -7.3, 4.8, 8.6, 'rain'), at(55, -6.8, 4.9, 9.2, 'round'), at(61, -7.6, 4.8, 9, 'rain'), at(66.2, -7.0, 3.7, 7.2, 'open'), at(2.4, -5.3, 3.5, 6.4, 'round'), at(-4.7, -1.8, 5.1, 8.6, 'open'), at(30.3, -17.3, 3.6, 7.4, 'rain')], 'padriga trees', walk);
  palms(parent, [[42.8, 7.4], [47.3, 6.6], [52.4, 7.8], [56.8, 7.1], [61.1, 7.9], [65.2, 6.4], [20.8, 6.9]].map(([x, h]) => [...ofM(x, -17.35), h]), 'padriga palms', walk);
  clumps(parent, purple, 'padriga red leaves', '#6d4340', 0.2); clumps(parent, straps, 'padriga straps', '#5f8036', 0.24); tufts(parent, tf, 'padriga grass', 0.15);
  for (const x of [13.5, 36.3, 59]) { const [X, Z] = ofM(x, -17.3); lamp(b, env, X, Z, M.deg); }
}
