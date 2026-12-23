/* The park as the light sees it: every triangle of what is built by hand and of the tiles round it, with its colour, and the
   lamps of the evening, for park.c. Run from sonic-hub-world after a build (node build.mjs):
     node places/cebu/data/light/export.mjs          → data/light/build/{park.bin, park.json}
   Taken off the page itself, so that what is lit is what is shown. Left out: the sky and the hills, what light goes through
   (glass), grass and fallen leaves. A triangle has its nine numbers, a colour (its material's, its picture's mean, its own)
   and a mark: 1 leaves (half of the rays go through), 2 both faces, 4 a frosted pane (as leaves). */
import fs from 'fs';
import path from 'path';
import { launch, open } from '../../../../tools/lib.mjs';

const OUT = path.join(path.dirname(new URL(import.meta.url).pathname), 'build'); fs.mkdirSync(OUT, { recursive: true });
const BOX = JSON.parse(process.argv[2] || 'null') || [-190, -290, 300, 140];
const browser = await launch(), { page, logs } = await open(browser, { width: 320, height: 240, place: 'cebu', query: '?nolight' });
/* the tiles come as the eye moves: it is put at a few places, and what stands is taken at each */
const spots = [[-30, -80], [60, -180], [180, -60], [80, 60]].filter(([x, z]) => x > BOX[0] && x < BOX[2] && z > BOX[1] && z < BOX[3]);
await page.evaluate(() => { window.__seen = new Set(); window.__tri = []; window.__col = []; window.__mark = []; });
for (const [x, z] of spots) {
  await page.evaluate(async ([x, z, BOX]) => {
    const W = window.__world; W.setHour('chieu'); W.from(); W.footTo(x, z, 0, 0); for (let k = 0; k < 400; k++) { W.step(0.016); if (k % 10 === 0) await new Promise(r => setTimeout(r, 15)); if (k > 20 && W.settled(1)) break; }
    const scene = W.scene(), lin = c => (c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4)), cv = document.createElement('canvas'), small = new Map(); cv.width = cv.height = 8; const g = cv.getContext('2d', { willReadFrequently: true });
    const mean = t => { if (!t || !t.image) return null; if (small.has(t.uuid)) return small.get(t.uuid); let r = null; try { g.clearRect(0, 0, 8, 8); g.drawImage(t.image, 0, 0, 8, 8); const d = g.getImageData(0, 0, 8, 8).data, s = [0, 0, 0]; let w = 0; for (let i = 0; i < 256; i += 4) { const a = d[i + 3] / 255; w += a; for (let c = 0; c < 3; c++) s[c] += lin(d[i + c] / 255) * a; } r = w > 0.5 ? s.map(v => v / w) : [0.1, 0.16, 0.05]; } catch { r = [0.35, 0.35, 0.34]; } small.set(t.uuid, r); return r; };
    scene.updateMatrixWorld(true); const V = { x: 0, y: 0, z: 0 };
    scene.traverse(o => {
      if (!o.isMesh || window.__seen.has(o.uuid)) return; window.__seen.add(o.uuid); const m = o.material; let up = o.name || ''; for (let p = o.parent; p; p = p.parent) up += '/' + (p.name || ''); if (!m || Array.isArray(m) || !m.isMeshStandardMaterial || /sky|hills|undergrowth|cloud|car /.test(up)) return;
      if (m.transparent && m.opacity < 0.7) return; const frost = m.transparent && m.opacity < 0.95, p = o.geometry.attributes.position, idx = o.geometry.index, n = idx ? idx.count : p.count, vc = m.vertexColors && o.geometry.attributes.color, t = mean(m.map), base = [m.color.r, m.color.g, m.color.b].map((v, i) => v * (t ? t[i] : 1)), mark = (m.alphaTest > 0.05 ? 1 : 0) | (m.side === 2 ? 2 : 0) | (frost ? 4 : 0);
      const mats = []; if (o.isInstancedMesh) for (let i = 0; i < o.count; i++) { const a = o.matrixWorld.clone(), b = o.matrixWorld.clone(); b.fromArray(o.instanceMatrix.array, i * 16); mats.push(a.multiply(b).elements.slice()); } else mats.push(o.matrixWorld.elements);
      for (let q = 0; q < mats.length; q++) {
        const e = mats[q]; let tint = null; if (o.isInstancedMesh && o.instanceColor) tint = [0, 1, 2].map(c => o.instanceColor.array[q * 3 + c]);
        for (let k = 0; k < n; k += 3) {
          const T = [], C = [0, 0, 0]; let inBox = false; for (let j = 0; j < 3; j++) { const i = idx ? idx.getX(k + j) : k + j, x = p.getX(i), y = p.getY(i), z = p.getZ(i), X = e[0] * x + e[4] * y + e[8] * z + e[12], Y = e[1] * x + e[5] * y + e[9] * z + e[13], Z = e[2] * x + e[6] * y + e[10] * z + e[14]; T.push(X, Y, Z); if (X > BOX[0] - 60 && X < BOX[2] + 60 && Z > BOX[1] - 60 && Z < BOX[3] + 60) inBox = true; if (vc) { C[0] += vc.getX(i) / 3; C[1] += vc.getY(i) / 3; C[2] += vc.getZ(i) / 3; } }
          if (!inBox) continue; for (const v of T) window.__tri.push(v); for (let c = 0; c < 3; c++) window.__col.push(Math.min(0.92, base[c] * (vc ? C[c] : 1) * (tint ? tint[c] : 1))); window.__mark.push(mark);
        }
      }
    });
  }, [x, z, BOX]);
}
const n = await page.evaluate(() => window.__mark.length), lamps = await page.evaluate(() => window.__world.site('cebu-itpark').lampList), parts = [], CH = 150000;
const take = async (name, per, F) => { for (let i = 0; i < n; i += CH) { const s = await page.evaluate(([name, a, b, F]) => { const u = new Uint8Array(new window[F](window[name].slice(a, b)).buffer); let t = ''; for (let i = 0; i < u.length; i += 0x8000) t += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(t); }, [name, i * per, Math.min(n, i + CH) * per, F]); parts.push(Buffer.from(s, 'base64')); } };
const head = Buffer.alloc(8); head.writeInt32LE(n, 0); head.writeInt32LE(lamps.length, 4); parts.push(head, Buffer.from(Float32Array.from(lamps.flat()).buffer)); await take('__tri', 9, 'Float32Array'); await take('__col', 3, 'Float32Array'); await take('__mark', 1, 'Uint8Array');
fs.writeFileSync(path.join(OUT, 'park.bin'), Buffer.concat(parts)); if (logs.length) console.log(logs.slice(0, 5).join('\n')); await browser.close();
console.log(n, 'triangles ·', lamps.length, 'lamps ·', (Buffer.concat(parts).length / 1048576).toFixed(1), 'MB');
