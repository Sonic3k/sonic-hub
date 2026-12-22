/* The studio as the light sees it, as it stood in one phase of his stay (phases.js): every triangle of the built room with its colour, for bake.py. Run from sonic-hub-world after a
   build (node build.mjs):   node places/avida-cebu-t2/data/light/export.mjs [phase]   → data/light/build/<phase>/{room.json, room.bin}

   Taken off the page itself, so that what is lit is what is shown. Left out: what is outside,
   what light goes through (glass, thin plastic) and the painted shadows. A triangle has its nine numbers, a colour (its material's, its
   picture's where the triangle lies on it, its own) and a mark: which lamp it is part of (its colour then says how strongly it shines), whether it is washing, whether it stands so by day alone or at
   night alone (the table's leaf put up or hanging, the door shut or ajar). What is called `light only` is never drawn: it stands in the light's way, or shines, for this alone. The sheets of cloth are
   written point by point as well: their light is kept for each point; and so is every other thing, for how much light comes to each of its points. */
import fs from 'fs';
import path from 'path';
import { launch, open } from '../../../../tools/lib.mjs';

const PHASE = process.argv[2] || 'ngay-dau', OUT = path.join(path.dirname(new URL(import.meta.url).pathname), 'build', PHASE); fs.mkdirSync(OUT, { recursive: true });
const browser = await launch(), { page, logs } = await open(browser, { width: 320, height: 240, place: 'avida-cebu-t2', query: '?nobake' });
const r = await page.evaluate(async phase => {
  const w = window.__world; await w.setPhase(phase); if (w.phase() !== phase) throw new Error('no such phase: ' + phase); w.setHour(phase === 'toi-dau' ? 'toi' : 'chieu'); const L = w.live(); if (L.settled) await L.settled(); w.renderOnce();
  const scene = w.scene(), lin = c => (c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4)), N = 64, cv = document.createElement('canvas'); cv.width = cv.height = N; const g = cv.getContext('2d', { willReadFrequently: true }), small = new Map();
  /* a picture, small: its colour at (u, v) */
  const pic = t => { if (!t || !t.image) return null; let p = small.get(t.uuid); if (!p) { g.clearRect(0, 0, N, N); g.imageSmoothingQuality = 'high'; let im = t.image, W = im.width, H = im.height; const c2 = document.createElement('canvas'); while (W > N * 2) { W = Math.max(N, W >> 1); H = Math.max(N, H >> 1); const c3 = document.createElement('canvas'); c3.width = W; c3.height = H; const g3 = c3.getContext('2d'); g3.imageSmoothingQuality = 'high'; g3.drawImage(im, 0, 0, W, H); im = c3; } g.drawImage(im, 0, 0, N, N); p = g.getImageData(0, 0, N, N).data.slice(); small.set(t.uuid, p); } return p; };
  const LAMP = { 'den-may': 1, 'den-tron': 3, 'hanh-lang': 4 }, tri = [], col = [], tag = [], sheets = [], skip = o => { for (let p = o; p; p = p.parent) if (/^(view|outlook|sky|view hills|the call)$/.test(p.name)) return true; return false; };          // (the call: the picture on a screen that is dark most of the night: tech.js)
  scene.traverse(o => { if (o.name === 'linen curtain') { o.matrix.identity(); o.matrixWorldNeedsUpdate = true; } }); scene.updateMatrixWorld(true);          // (the curtains as they hang at rest)
  const V = o => o.elements;
  scene.traverse(o => {
    if (!o.isMesh || !o.visible || skip(o) || o.userData.near) return; const m = o.material; if (Array.isArray(m) || !m) return;
    const screen = m.isMeshBasicMaterial && m.map && !m.transparent && m.toneMapped === false && !o.isSprite;
    if (!(m.isMeshStandardMaterial || screen) || m.userData.noBake || (m.transparent && m.opacity < 0.7) || (o.geometry.type === 'RingGeometry')) return;
    const p = o.geometry.attributes.position.array, idx = o.geometry.index ? o.geometry.index.array : null, n = idx ? idx.length : p.length / 3, uv = o.geometry.attributes.uv ? o.geometry.attributes.uv.array : null, vc = m.vertexColors && o.geometry.attributes.color ? o.geometry.attributes.color.array : null;
    const im = pic(m.map), base = m.color, rep = m.map ? m.map.repeat : null, off = m.map ? m.map.offset : null, nm = o.name || '', wash = nm === 'washing' || (o.parent && o.parent.name === 'hanger');
    let t0 = 0; if (LAMP[m.userData.light]) { t0 = LAMP[m.userData.light]; if (t0 === 1 && o.geometry.attributes.position.count && m.side !== 2) t0 = 2; } if (screen) t0 = 5;
    const by = o.parent ? o.parent.name : '', leaf = by === 'by day' ? 64 : by === 'at night' ? 128 : 0, flag = t0 | (wash ? 16 : 0) | (m.side === 2 ? 32 : 0) | leaf, one = new Float32Array(16), mats = [];
    if (o.isInstancedMesh) { for (let i = 0; i < o.count; i++) { const e = o.matrixWorld.clone(), a = o.matrixWorld.clone(); a.fromArray(o.instanceMatrix.array, i * 16); e.multiply(a); mats.push(e.elements.slice()); } } else mats.push(V(o.matrixWorld).slice());
    for (const e of mats) {
      const at = i => [e[0] * p[i * 3] + e[4] * p[i * 3 + 1] + e[8] * p[i * 3 + 2] + e[12], e[1] * p[i * 3] + e[5] * p[i * 3 + 1] + e[9] * p[i * 3 + 2] + e[13], e[2] * p[i * 3] + e[6] * p[i * 3 + 1] + e[10] * p[i * 3 + 2] + e[14]];
      let first = tri.length / 9;
      for (let k = 0; k < n; k += 3) {
        const a = idx ? idx[k] : k, b = idx ? idx[k + 1] : k + 1, c = idx ? idx[k + 2] : k + 2; tri.push(...at(a), ...at(b), ...at(c));
        let R = base.r, G = base.g, B = base.b;
        if (im && uv) { let u = (uv[a * 2] + uv[b * 2] + uv[c * 2]) / 3 * rep.x + off.x, v = (uv[a * 2 + 1] + uv[b * 2 + 1] + uv[c * 2 + 1]) / 3 * rep.y + off.y; u -= Math.floor(u); v -= Math.floor(v); const q = (Math.min(N - 1, Math.floor((1 - v) * N)) * N + Math.min(N - 1, Math.floor(u * N))) * 4; R *= lin(im[q] / 255); G *= lin(im[q + 1] / 255); B *= lin(im[q + 2] / 255); }
        if (vc) { R *= (vc[a * 3] + vc[b * 3] + vc[c * 3]) / 3; G *= (vc[a * 3 + 1] + vc[b * 3 + 1] + vc[c * 3 + 1]) / 3; B *= (vc[a * 3 + 2] + vc[b * 3 + 2] + vc[c * 3 + 2]) / 3; }
        if (t0 && t0 !== 5) R = G = B = m.userData.strength ?? 1; const metal = t0 ? 0 : m.metalness || 0; col.push(R * (1 - metal * 0.5), G * (1 - metal * 0.5), B * (1 - metal * 0.5)); tag.push(flag);
      }
      if (o.userData.sheet) {
        const nr = o.geometry.attributes.normal.array, W = p.length / 3, P = [], Q = [], ix = []; for (let i = 0; i < W; i++) { P.push(...at(i)); Q.push(e[0] * nr[i * 3] + e[4] * nr[i * 3 + 1] + e[8] * nr[i * 3 + 2], e[1] * nr[i * 3] + e[5] * nr[i * 3 + 1] + e[9] * nr[i * 3 + 2], e[2] * nr[i * 3] + e[6] * nr[i * 3 + 1] + e[10] * nr[i * 3 + 2]); }
        for (let k = 0; k < n; k++) ix.push(idx[k]); sheets.push({ name: o.userData.sheet, nu: o.userData.nu, nv: o.userData.nv, first, count: n / 3, P, Q, ix });
      }
    }
  });
  /* every other thing's points, the way each looks, and how they hang together: how much light comes to each is kept as well (lit.js: pieces) */
  const things = [], TP = [], TN = [], TI = []; { let at0 = 0, first = 0; for (const [o, key] of L.lit.pieces(scene.children.filter(c => !/^(view|view hills|outlook|sky)$/.test(c.name)))) { const p = o.geometry.attributes.position.array, q = o.geometry.attributes.normal.array, ix = o.geometry.index.array, e = V(o.matrixWorld), n = p.length / 3; for (let i = 0; i < n; i++) { const [x, y, z] = [p[i * 3], p[i * 3 + 1], p[i * 3 + 2]], [a, b, c] = [q[i * 3], q[i * 3 + 1], q[i * 3 + 2]]; TP.push(e[0] * x + e[4] * y + e[8] * z + e[12], e[1] * x + e[5] * y + e[9] * z + e[13], e[2] * x + e[6] * y + e[10] * z + e[14]); TN.push(e[0] * a + e[4] * b + e[8] * c, e[1] * a + e[5] * b + e[9] * c, e[2] * a + e[6] * b + e[10] * c); } for (let k = 0; k < ix.length; k++) TI.push(ix[k] + at0); things.push([key, at0, n]); at0 += n; } }
  const b64 = a => { const u = new Uint8Array(a.buffer, a.byteOffset, a.byteLength); let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(s); };
  return { things, TP: b64(Float32Array.from(TP)), TN: b64(Float32Array.from(TN)), TI: b64(Uint32Array.from(TI)), n: tag.length, tri: b64(Float32Array.from(tri)), col: b64(Float32Array.from(col)), tag: b64(Uint8Array.from(tag)), sheets: sheets.map(s => ({ ...s, P: b64(Float32Array.from(s.P)), Q: b64(Float32Array.from(s.Q)), ix: b64(Uint32Array.from(s.ix)) })) };
}, PHASE);
if (logs.length) console.log(logs.slice(0, 5).join('\n'));
await browser.close();
const buf = s => Buffer.from(s, 'base64'), parts = [], head = { n: r.n, at: {}, sheets: [] }; let o = 0; const put = (k, b) => { head.at[k] = [o, b.length]; parts.push(b); o += b.length; };
put('tri', buf(r.tri)); put('col', buf(r.col)); put('tag', buf(r.tag)); while (o % 4) { parts.push(Buffer.alloc(1)); o++; }
r.sheets.forEach((s, i) => { put(`P${i}`, buf(s.P)); put(`Q${i}`, buf(s.Q)); put(`I${i}`, buf(s.ix)); head.sheets.push({ name: s.name, nu: s.nu, nv: s.nv, first: s.first, count: s.count }); });
put('TP', buf(r.TP)); put('TN', buf(r.TN)); put('TI', buf(r.TI)); head.things = r.things;
fs.writeFileSync(path.join(OUT, 'room.bin'), Buffer.concat(parts)); fs.writeFileSync(path.join(OUT, 'room.json'), JSON.stringify(head));
console.log(PHASE, '·', r.n, 'triangles ·', head.sheets.length, 'pieces of cloth ·', [...new Set(head.sheets.map(s => s.name))].length, 'sheets ·', r.things.length, 'other things of', r.things.reduce((s, t) => s + t[2], 0), 'points ·', (o / 1048576).toFixed(1), 'MB');
