/* Concrete underfoot and under the wheels: one picture for the walks (a tile of 1.5 m), a freeway's slabs (3.6 × 4.5 m) and the parking structure's floors (3.2 m).
   Until 30/12/2026 it was the hotel's (esa-el-segundo-2015/mat.js concTex): there a stain is an oval, which on a freeway comes back with every slab, half a metre long, for eleven kilometres.
   Here nothing has an edge but the joints: clouds, sand and small stones. It is as light on the whole as the picture it took the place of, so that every tone read off the aerial picture against it stays. */
import { canvasTex, rng } from '../../engine/tex.js';
import { concTex } from '../esa-el-segundo-2015/mat.js';

const made = new Map(), S = 512;
/** the mean of a canvas, red, green and blue, 0 to 255 */
const mean = c => { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, m = [0, 0, 0]; for (let i = 0; i < d.length; i += 4) for (let k = 0; k < 3; k++) m[k] += d[i + k]; return m.map(v => v / (d.length / 4)); };

export function slabTex(base = '#c6c2b8', seed = 4, joint = true) {
  const key = base + seed + joint; if (made.has(key)) return made.get(key);
  const was = concTex(base, seed, joint), want = mean(was.image);
  const t = canvasTex(S, S, g => {
    const R = rng(seed * 131 + 17), F = new Float32Array(S * S);
    /* clouds: four sizes of them, each repeating with the tile */
    const cloud = (n, a) => { const q = Float32Array.from({ length: n * n }, () => R() * 2 - 1), e = v => v * v * (3 - 2 * v); for (let y = 0; y < S; y++) { const b = y / S * n, j = Math.floor(b), v = e(b - j), r0 = j * n, r1 = ((j + 1) % n) * n; for (let x = 0; x < S; x++) { const c = x / S * n, i = Math.floor(c), u = e(c - i), i1 = (i + 1) % n; F[y * S + x] += a * ((q[r0 + i] * (1 - u) + q[r0 + i1] * u) * (1 - v) + (q[r1 + i] * (1 - u) + q[r1 + i1] * u) * v); } } };
    cloud(5, 0.030); cloud(13, 0.026); cloud(37, 0.022); cloud(101, 0.026);
    for (let i = 0; i < S * S; i++) F[i] += (R() - 0.5) * 0.085;                     // sand
    const stone = (n, a, r) => { for (let k = 0; k < n; k++) { const x = Math.floor(R() * S), y = Math.floor(R() * S), v = a * (0.4 + 0.6 * R()), w = 1 + Math.floor(R() * r), h = 1 + Math.floor(R() * r); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) F[((y + j) % S) * S + (x + i) % S] += v; } };
    stone(5200, -0.10, 2); stone(3400, 0.085, 2); stone(420, -0.13, 3);
    if (joint) for (let k = 0; k < S; k++) for (let j = 0; j < 4; j++) { const v = j === 1 || j === 2 ? 0.44 : 0.68; F[j * S + k] = (1 + F[j * S + k]) * v - 1; F[k * S + j] = (1 + F[k * S + j]) * v - 1; }
    let m = 0; for (const v of F) m += 1 + v; m /= F.length;
    const im = g.createImageData(S, S); for (let i = 0; i < F.length; i++) { const v = (1 + F[i]) / m; for (let k = 0; k < 3; k++) im.data[4 * i + k] = want[k] * v; im.data[4 * i + 3] = 255; } g.putImageData(im, 0, 0);
  });
  t.name = 'concrete ' + key; made.set(key, t); return t;
}
