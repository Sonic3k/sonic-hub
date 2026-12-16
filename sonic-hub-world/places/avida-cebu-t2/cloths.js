/* The surfaces of the studio's soft and woven things, drawn on canvases when the room is built: the pale blue cotton of
   his sheets and pillows with its creases, the cream quilted cloth of the bed's base in its rows of puffed oblongs
   (IMG_4527), the woven nylon of a suitcase and a backpack, the black cloth over the speakers, the black vinyl of the
   folding chair's pads; each a colour and a normal map (the light catching the weave). Sizes: what one repeat stands
   for, in metres. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { normalTex } from './shapes.js';

/** creases of cotton that has been slept in: long soft folds and short sharp ones · 0.8 m */
function creases(g, w, h, seed, n, soft = 1) {
  const R = rng(seed);
  g.filter = `blur(${(2.2 * soft).toFixed(1)}px)`;
  for (let i = 0; i < n; i++) {
    const x = R() * w, y = R() * h, a = R() * Math.PI, len = 18 + R() * 110, bend = (R() - 0.5) * 1.1, wd = 1.5 + R() * 4, k = 0.1 + R() * 0.28;
    for (const [off, col] of [[-wd * 0.45, `rgba(255,255,255,${k})`], [wd * 0.45, `rgba(0,0,0,${k})`]]) {
      g.strokeStyle = col; g.lineWidth = wd; g.lineCap = 'round';
      for (const sx of [0, -w, w]) for (const sy of [0, -h, h]) {               // drawn nine times over: the picture repeats without a seam
        g.beginPath();
        const nx = -Math.sin(a) * off, ny = Math.cos(a) * off, cx = x + sx + nx, cy = y + sy + ny;
        g.moveTo(cx - Math.cos(a) * len / 2, cy - Math.sin(a) * len / 2);
        g.quadraticCurveTo(cx + Math.cos(a + 1.57) * len * bend * 0.5, cy + Math.sin(a + 1.57) * len * bend * 0.5, cx + Math.cos(a) * len / 2, cy + Math.sin(a) * len / 2);
        g.stroke();
      }
    }
  }
  g.filter = 'none';
}

export function cloths() {
  /* his sheets: a pale blue, a little uneven in colour */
  const sheet = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = '#a7c4dc'; g.fillRect(0, 0, w, h); const R = rng(41);
    for (let i = 0; i < 400; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '60,95,130' : '235,244,252'},${(R() * 0.022).toFixed(3)})`; const r = 2 + R() * 12; g.beginPath(); g.arc(R() * w, R() * h, r, 0, 7); g.fill(); }
  });
  const sheetN = normalTex(512, (g, w, h) => creases(g, w, h, 17, 230), 3.0);
  /* the pillowcases: the same cotton with a faint stripe woven in */
  const pillow = canvasTex(128, 128, (g, w, h) => {
    g.fillStyle = '#a9c6de'; g.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 4) { g.fillStyle = 'rgba(70,105,140,0.07)'; g.fillRect(x, 0, 1.5, h); }
  });
  /* the base: cream cloth quilted in two rows of oblongs between bands, stitched (one repeat 0.8 m along, the base's
     whole height up) */
  const rows = [[0.05, 0.47], [0.47, 0.86]], R = rng(5), cells = [];
  for (const [i, [v0, v1]] of rows.entries()) { let u = i ? -0.05 : 0; while (u < 1) { const wd = 0.13 + R() * 0.07; cells.push([u, v0, Math.min(u + wd, 1.0), v1]); u += wd; } }
  const quilt = canvasTex(512, 256, (g, w, h) => {
    g.fillStyle = '#e7dcc4'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#ddd0b4'; g.fillRect(0, h * 0.86, w, h * 0.14);                       // the band along the foot
    g.fillStyle = '#efe6d2'; g.fillRect(0, 0, w, h * 0.05);
    for (const [u0, v0, u1, v1] of cells) {
      const x0 = u0 * w, y0 = v0 * h, x1 = u1 * w, y1 = v1 * h, gr = g.createLinearGradient(0, y0, 0, y1);
      gr.addColorStop(0, '#eee5d2'); gr.addColorStop(0.5, '#e9dec8'); gr.addColorStop(1, '#e0d3ba'); g.fillStyle = gr; g.fillRect(x0 + 2, y0 + 2, x1 - x0 - 4, y1 - y0 - 4);
      g.strokeStyle = 'rgba(140,118,84,0.32)'; g.lineWidth = 1.4; g.strokeRect(x0 + 1, y0 + 1, x1 - x0 - 2, y1 - y0 - 2);
    }
    const S = rng(8); for (let i = 0; i < 2400; i++) { g.fillStyle = `rgba(${S() < 0.5 ? '110,90,60' : '255,255,250'},${(S() * 0.07).toFixed(3)})`; g.fillRect(S() * w, S() * h, 1.5, 1.5); }
  });
  const quiltN = (() => {
    const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d');
    g.fillStyle = '#505050'; g.fillRect(0, 0, 512, 256);
    for (const [u0, v0, u1, v1] of cells) {
      const x0 = u0 * 512, y0 = v0 * 256, x1 = u1 * 512, y1 = v1 * 256, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, rx = (x1 - x0) / 2, ry = (y1 - y0) / 2;
      g.save(); g.translate(cx, cy); g.scale(rx, ry); const gr = g.createRadialGradient(0, 0, 0.1, 0, 0, 1.25); gr.addColorStop(0, '#f0f0f0'); gr.addColorStop(0.7, '#b8b8b8'); gr.addColorStop(1, '#303030'); g.fillStyle = gr; g.fillRect(-1, -1, 2, 2); g.restore();
    }
    g.fillStyle = '#202020'; g.fillRect(0, 0.47 * 256 - 1, 512, 2); g.fillRect(0, 0.86 * 256 - 1, 512, 3);
    const img = g.getImageData(0, 0, 512, 256).data, out = g.createImageData(512, 256), k = 2.4, H = (x, y) => img[((Math.min(255, Math.max(0, y))) * 512 + ((x + 512) % 512)) * 4] / 255;
    for (let y = 0; y < 256; y++) for (let x = 0; x < 512; x++) { const dx = (H(x + 1, y) - H(x - 1, y)) * k, dy = (H(x, y + 1) - H(x, y - 1)) * k, L = Math.hypot(dx, dy, 1), i = (y * 512 + x) * 4; out.data[i] = (-dx / L * 0.5 + 0.5) * 255; out.data[i + 1] = (dy / L * 0.5 + 0.5) * 255; out.data[i + 2] = (1 / L * 0.5 + 0.5) * 255; out.data[i + 3] = 255; }
    return canvasTex(512, 256, gg => gg.putImageData(out, 0, 0), { linear: true });
  })();
  /* woven nylon (the suitcase, the backpack) · 4 cm */
  const weaveN = normalTex(128, (g, w, h) => {
    for (let y = 0; y < h; y += 4) for (let x = 0; x < w; x += 4) { const up = ((x + y) / 4) % 2 === 0; g.fillStyle = up ? '#b0b0b0' : '#5a5a5a'; g.fillRect(x, y, 4, 4); }
    g.filter = 'blur(0.8px)'; g.drawImage(g.canvas, 0, 0); g.filter = 'none';
  }, 1.6);
  /* the speakers' black cloth: a fine knit · 1.5 cm */
  const knitN = normalTex(64, (g, w, h) => { for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) { g.fillStyle = (x / 2 + y / 2) % 2 ? '#a0a0a0' : '#606060'; g.fillRect(x, y, 2, 2); } }, 1.2);
  /* black vinyl, pebbled a little · 10 cm */
  const pebbleN = normalTex(128, (g, w, h) => { const R = rng(3); g.filter = 'blur(1px)'; for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '255,255,255' : '0,0,0'},0.5)`; g.beginPath(); g.arc(R() * w, R() * h, 1 + R() * 1.6, 0, 7); g.fill(); } g.filter = 'none'; }, 1.1);
  return { sheet, sheetN, pillow, quilt, quiltN, weaveN, knitN, pebbleN };
}

/** the materials of the soft things, from those pictures */
export function clothMats(t) {
  const std = o => new THREE.MeshStandardMaterial(o), n = s => new THREE.Vector2(s, s);
  return {
    sheet: std({ map: t.sheet, normalMap: t.sheetN, normalScale: n(0.45), roughness: 0.92, vertexColors: true }),
    pillow: std({ map: t.pillow, normalMap: t.sheetN, normalScale: n(0.6), roughness: 0.9 }),
    quilt: std({ map: t.quilt, normalMap: t.quiltN, normalScale: n(1), roughness: 0.94 }),
    navy: std({ color: '#1f2838', normalMap: t.weaveN, normalScale: n(0.5), roughness: 0.78 }),
    pack: std({ color: '#3a414b', normalMap: t.weaveN, normalScale: n(0.5), roughness: 0.8 }),
    knit: std({ color: '#1d1e20', normalMap: t.knitN, normalScale: n(0.7), roughness: 0.92 }),
    vinyl: std({ color: '#1a1a1c', normalMap: t.pebbleN, normalScale: n(0.35), roughness: 0.42 }),
  };
}
