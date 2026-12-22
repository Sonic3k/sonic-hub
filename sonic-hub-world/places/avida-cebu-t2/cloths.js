/* The surfaces of the studio's soft and woven things, drawn on canvases when the room is built: the pale blue cotton of
   his sheets and pillows, its weave and the tucks sewn along their hems (IMG_4532, IMG_4537), the cream cloth of the bed's
   base — bricks on the pull-out bed's front, channels down its foot (IMG_4527, IMG_4538) — the curtains' beige weave, the
   woven nylon of a suitcase and a backpack, the black cloth over the speakers, the black vinyl of the folding chairs'
   pads, terry towelling, the crackle of a thin plastic bag; each a colour and a normal map (the light catching the weave).
   Sizes: what one repeat stands for, in metres. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { normalTex } from './shapes.js';

/** creases of cotton that has been slept in: long soft folds and short sharp ones · 0.6 m */
function creases(g, w, h, seed, n) {
  const R = rng(seed);
  for (let i = 0; i < n; i++) {
    const x = R() * w, y = R() * h, a = R() * Math.PI, len = 14 + R() * 70, bend = (R() - 0.5) * 1.1, wd = 1 + R() * 2.4, k = 0.05 + R() * 0.16;
    for (const [off, col] of [[-wd * 0.45, `rgba(255,255,255,${k})`], [wd * 0.45, `rgba(0,0,0,${k})`]]) {
      g.strokeStyle = col; g.lineWidth = wd; g.lineCap = 'round';
      for (const sx of [0, -w, w]) for (const sy of [0, -h, h]) {               // drawn nine times over: the picture repeats without a seam
        const nx = -Math.sin(a) * off, ny = Math.cos(a) * off, cx = x + sx + nx, cy = y + sy + ny; if (cx < -len || cx > w + len || cy < -len || cy > h + len) continue;
        g.beginPath(); g.moveTo(cx - Math.cos(a) * len / 2, cy - Math.sin(a) * len / 2);
        g.quadraticCurveTo(cx + Math.cos(a + 1.57) * len * bend * 0.5, cy + Math.sin(a + 1.57) * len * bend * 0.5, cx + Math.cos(a) * len / 2, cy + Math.sin(a) * len / 2);
        g.stroke();
      }
    }
  }
}
export function cloths() {
  /* his sheets: a pale blue, the yarns a little uneven */
  const sheet = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = '#a6c2da'; g.fillRect(0, 0, w, h); const R = rng(41);
    for (let i = 0; i < 9000; i++) { const a = (R() * 0.022).toFixed(3), c = R() < 0.5 ? '50,88,126' : '240,248,254'; g.fillStyle = `rgba(${c},${a})`; if (R() < 0.5) g.fillRect(R() * w, R() * h, 1 + R() * 2, 1); else g.fillRect(R() * w, R() * h, 1, 1 + R() * 2); }
    for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '60,95,130' : '235,244,252'},${(R() * 0.02).toFixed(3)})`; const r = 4 + R() * 16; g.beginPath(); g.arc(R() * w, R() * h, r, 0, 7); g.fill(); }
  });
  const sheetN = normalTex(512, (g, w, h) => creases(g, w, h, 17, 90), 2.2, { blur: 4 });
  /* the hems of the sheet and the pillowcases: tucks sewn 6 mm apart, running from the seam (left) out to the edge (IMG_4537, IMG_4539) · 0.1 m from
     the seam out, 0.1 m of them */
  const tucks = canvasTex(64, 128, (g, w, h) => { g.fillStyle = '#a6c2da'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 8) { const gr = g.createLinearGradient(0, y, 0, y + 8); gr.addColorStop(0, 'rgba(38,66,98,0.86)'); gr.addColorStop(0.26, 'rgba(60,96,134,0.3)'); gr.addColorStop(0.8, 'rgba(244,250,255,0.22)'); gr.addColorStop(1, 'rgba(46,78,112,0.4)'); g.fillStyle = gr; g.fillRect(0, y, w, 8); } g.fillStyle = 'rgba(38,66,98,0.42)'; g.fillRect(0, 0, 1, h); g.fillStyle = '#a6c2da'; g.fillRect(52, 0, 12, h); g.fillStyle = 'rgba(38,66,98,0.3)'; g.fillRect(52, 0, 1, h); });
  const tucksN = normalTex(8, (g, w, h) => { for (let y = 0; y < h; y += 8) { const gr = g.createLinearGradient(0, y, 0, y + 8); gr.addColorStop(0, '#202020'); gr.addColorStop(0.25, '#e8e8e8'); gr.addColorStop(1, '#606060'); g.fillStyle = gr; g.fillRect(0, y, w, 8); } }, 1.1, { h: 128 });

  /* the pull-out bed's front: cream cloth quilted in two courses of bricks, long and short by turns · 0.72 m along, its
     whole height (0.15 m) up; the foot: channels 6 cm wide down it, a plain band at its head · 0.36 m along, 0.3 m up */
  const course = (w, h) => { const cells = [], unit = w / 6; for (const [j, off] of [[0, 0], [1, 0.5]]) { let x = off * unit * 0.8 - (j ? unit * 0.6 : 0); let k = 0; while (x < w) { const L = unit * (k % 2 ? 0.62 : 1.38); cells.push([x, j * h * 0.45 + h * 0.06, x + L, j * h * 0.45 + h * 0.5]); x += L; k++; } } return cells; };
  const brickC = canvasTex(1024, 256, (g, w, h) => {
    g.fillStyle = '#d2c5b3'; g.fillRect(0, 0, w, h); const S = rng(8);
    for (const [x0, y0, x1, y1] of course(w, h)) { const gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, '#ddd2c2'); gr.addColorStop(1, '#cfc2af'); g.fillStyle = gr; g.fillRect(x0 + 2, y0 + 2, x1 - x0 - 4, y1 - y0 - 4); g.strokeStyle = 'rgba(112,96,76,0.26)'; g.lineWidth = 2; g.strokeRect(x0 + 1, y0 + 1, x1 - x0 - 2, y1 - y0 - 2); }
    g.fillStyle = '#c9bca9'; g.fillRect(0, h * 0.965, w, h * 0.035);
    for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${S() < 0.5 ? '110,90,60' : '255,255,250'},${(S() * 0.09).toFixed(3)})`; g.fillRect(S() * w, S() * h, 2, 1.4); }
  });
  const brickN = normalTex(1024, (g, w, h) => { g.fillStyle = '#404040'; g.fillRect(0, 0, w, h); for (const [x0, y0, x1, y1] of course(w, h)) { const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2; g.save(); g.beginPath(); g.rect(x0 + 1, y0 + 1, x1 - x0 - 2, y1 - y0 - 2); g.clip(); g.translate(cx, cy); g.scale((x1 - x0) / 2, (y1 - y0) / 2); const gr = g.createRadialGradient(0, 0, 0.2, 0, 0, 1.3); gr.addColorStop(0, '#f4f4f4'); gr.addColorStop(0.62, '#d2d2d2'); gr.addColorStop(1, '#383838'); g.fillStyle = gr; g.fillRect(-1, -1, 2, 2); g.restore(); } }, 5, { h: 256 });
  const chanC = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = '#ded2bd'; g.fillRect(0, 0, w, h); const S = rng(18), n = 6;
    for (let k = 0; k < n; k++) { const gr = g.createLinearGradient(k * w / n, 0, (k + 1) * w / n, 0); gr.addColorStop(0, 'rgba(120,98,66,0.34)'); gr.addColorStop(0.12, 'rgba(255,250,240,0.12)'); gr.addColorStop(0.85, 'rgba(255,250,240,0.05)'); gr.addColorStop(1, 'rgba(120,98,66,0.34)'); g.fillStyle = gr; g.fillRect(k * w / n, h * 0.13, w / n + 0.5, h); }
    for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${S() < 0.5 ? '110,90,60' : '255,255,250'},${(S() * 0.09).toFixed(3)})`; g.fillRect(S() * w, S() * h, 1.4, 2); }
  });
  const chanN = normalTex(256, (g, w, h) => { g.fillStyle = '#c0c0c0'; g.fillRect(0, 0, w, h); const n = 6; for (let k = 0; k < n; k++) { const gr = g.createLinearGradient(k * w / n, 0, (k + 1) * w / n, 0); gr.addColorStop(0, '#303030'); gr.addColorStop(0.3, '#dcdcdc'); gr.addColorStop(0.5, '#f0f0f0'); gr.addColorStop(0.7, '#dcdcdc'); gr.addColorStop(1, '#303030'); g.fillStyle = gr; g.fillRect(k * w / n, h * 0.13, w / n + 0.5, h); } }, 1.8, { h: 256 });

  /* the curtains: a close beige weave with a little sheen · 0.12 m */
  const curtain = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#bfad93'; g.fillRect(0, 0, w, h); const R = rng(52); for (let i = 0; i < 2200; i++) { const c = R() < 0.5 ? '112,92,60' : '246,232,204', a = (R() * 0.035).toFixed(3); g.fillStyle = `rgba(${c},${a})`; if (R() < 0.5) g.fillRect(R() * w, R() * h, 10 + R() * 40, 1); else g.fillRect(R() * w, R() * h, 1, 10 + R() * 40); } });
  const curtainN = normalTex(256, (g, w, h) => { for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 4) { g.fillStyle = ((x / 4 + y / 2) % 2) ? '#929292' : '#6e6e6e'; g.fillRect(x, y, 4, 2); } }, 0.8);
  /* woven nylon (the suitcase, the backpack) · 4 cm */
  const weaveN = normalTex(128, (g, w, h) => {
    for (let y = 0; y < h; y += 4) for (let x = 0; x < w; x += 4) { const up = ((x + y) / 4) % 2 === 0; g.fillStyle = up ? '#b0b0b0' : '#5a5a5a'; g.fillRect(x, y, 4, 4); }
  }, 1.6, { blur: 1 });
  /* the speakers' black cloth: a fine knit · 1.5 cm */
  const knitN = normalTex(64, (g, w, h) => { for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) { g.fillStyle = (x / 2 + y / 2) % 2 ? '#a0a0a0' : '#606060'; g.fillRect(x, y, 2, 2); } }, 1.2);
  /* black vinyl: pebbled a little, scratched pale and creased by the years · 0.4 m */
  const vinylC = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#19191b'; g.fillRect(0, 0, w, h); const R = rng(63); for (let i = 0; i < 90; i++) { const x = R() * w, y = R() * h, a = R() * 6.28, l = 6 + R() * 34; g.strokeStyle = `rgba(200,196,190,${(0.05 + R() * 0.2).toFixed(2)})`; g.lineWidth = 0.5 + R() * 0.6; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * 0.5 + (R() - 0.5) * 8, y + Math.sin(a) * l * 0.5 + (R() - 0.5) * 8, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); } });
  const pebbleN = normalTex(512, (g, w, h) => { const R = rng(3); for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '255,255,255' : '0,0,0'},0.3)`; g.beginPath(); g.arc(R() * w, R() * h, 0.8 + R() * 1.4, 0, 7); g.fill(); } creases(g, w, h, 71, 60); }, 0.9, { blur: 1 });
  /* the folding chair's seat, seen from above (its front below): the vinyl folded once right across its middle and once along it, small folds
     round where they cross, the grain worn nearly flat (IMG_4538, laid out flat) · 0.4 m */
  const seatN = normalTex(512, (g, w, h) => {
    const R = rng(8); for (let i = 0; i < 7000; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '255,255,255' : '0,0,0'},0.05)`; g.beginPath(); g.arc(R() * w, R() * h, 0.7 + R() * 1.1, 0, 7); g.fill(); }
    /* a fold: a soft ridge and beside it a soft furrow, each laid on in many wide thin strokes */
    const fold = (pts, k, wd) => { for (const [ox, oy, c, W] of [[0.017, 0.02, 255, 46], [0.004, 0.005, 0, 24]]) for (let n = 1; n <= 9; n++) { g.strokeStyle = `rgba(${c},${c},${c},${(0.05 * k).toFixed(3)})`; g.lineWidth = W * wd * n / 9; g.lineCap = g.lineJoin = 'round'; g.beginPath(); pts.forEach(([x, y], i) => { const X = (x + ox) * w, Y = (y + oy) * h; if (!i) g.moveTo(X, Y); else { const [a, b] = pts[i - 1]; g.quadraticCurveTo((a + ox) * w, (b + oy) * h, ((a + x) / 2 + ox) * w, ((b + y) / 2 + oy) * h); if (i === pts.length - 1) g.lineTo(X, Y); } }); g.stroke(); } };
    fold([[0.86, 0.49], [0.716, 0.485], [0.592, 0.499], [0.478, 0.51], [0.327, 0.53], [0.186, 0.505], [0.1, 0.456]], 1.3, 1); fold([[0.37, 0.27], [0.4, 0.38], [0.46, 0.491], [0.43, 0.62]], 0.3, 1.3);
    fold([[0.52, 0.46], [0.57, 0.52], [0.62, 0.61]], 0.4, 0.8); fold([[0.34, 0.47], [0.38, 0.54], [0.37, 0.62]], 0.4, 0.8); fold([[0.66, 0.42], [0.6, 0.47], [0.52, 0.5]], 0.4, 0.8);
  }, 2.6, { blur: 2 });
  /* terry: loops · 5 cm */
  const terryN = normalTex(128, (g, w, h) => { const R = rng(29); for (let i = 0; i < 2600; i++) { const v = 90 + R() * 150 | 0; g.fillStyle = `rgb(${v},${v},${v})`; g.beginPath(); g.arc(R() * w, R() * h, 1.6 + R() * 1.6, 0, 7); g.fill(); } }, 1.6);
  /* a thin plastic bag, crackled in facets · 0.25 m */
  const crackleN = normalTex(256, (g, w, h) => { const R = rng(44); for (let i = 0; i < 170; i++) { const x = R() * w, y = R() * h, a = R() * 6.28, l = 20 + R() * 70, v = R() < 0.5 ? 255 : 0; const gr = g.createLinearGradient(x, y, x - Math.sin(a) * 16, y + Math.cos(a) * 16); gr.addColorStop(0, `rgba(${v},${v},${v},0.34)`); gr.addColorStop(1, `rgba(${v},${v},${v},0)`); g.fillStyle = gr; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.lineTo(x + Math.cos(a + 0.7) * l * 0.7, y + Math.sin(a + 0.7) * l * 0.7); g.closePath(); g.fill(); } }, 3);
  /* the small thing on the rod with its blotches of brown and grey (IMG_5056) · 14 cm */
  const camo = canvasTex(128, 128, (g, w, h) => { const R = rng(52); g.fillStyle = '#8a7c70'; g.fillRect(0, 0, w, h); for (const c of ['#5d574e', '#b3a594', '#3e3b37', '#75685c', '#a39382']) for (let i = 0; i < 7; i++) { const x = R() * w, y = R() * h; g.fillStyle = c; for (const ox of [-w, 0, w]) for (const oy of [-h, 0, h]) { g.beginPath(); for (let k = 0; k < 9; k++) { const a = k / 9 * 6.283, r = 6 + 11 * Math.abs(Math.sin(i * 7.1 + k * 2.3 + x)); g.lineTo(x + ox + Math.cos(a) * r * 1.5, y + oy + Math.sin(a) * r); } g.fill(); } } });
  return { sheet, sheetN, tucks, tucksN, brickC, brickN, chanC, chanN, curtain, curtainN, weaveN, knitN, vinylC, pebbleN, seatN, terryN, crackleN, camo };
}

/** the materials of the soft things, from those pictures */
export function clothMats(t) {
  /* through: how much of the light on its back comes through a cloth (lit.js); cotton some, a lined curtain or a towel next to none */
  const std = o => new THREE.MeshStandardMaterial(o), n = s => new THREE.Vector2(s, s), both = THREE.DoubleSide, thick = (m, k) => { m.userData.through = k; return m; }, gloss = (m, k) => { m.userData.shine = k; return m; };          // (gloss: lit.js)
  const clear = o => { const m = std({ transparent: true, depthWrite: false, side: both, normalMap: t.crackleN, ...o }); m.userData.noCast = true; m.userData.order = 2; m.userData.noBake = true; return m; };
  return {
    sheet: std({ map: t.sheet, normalMap: t.sheetN, normalScale: n(1.1), roughness: 0.82, side: both }),
    tucks: std({ map: t.tucks, normalMap: t.tucksN, normalScale: n(1.3), roughness: 0.85, side: both }),
    brick: std({ map: t.brickC, normalMap: t.brickN, normalScale: n(0.6), roughness: 0.92 }), channel: std({ map: t.chanC, normalMap: t.chanN, normalScale: n(0.8), roughness: 0.92 }),
    curtain: thick(std({ map: t.curtain, normalMap: t.curtainN, normalScale: n(0.22), roughness: 0.72, side: both }), 0.03), eyelet: std({ color: '#b9bbbd', roughness: 0.28, metalness: 0.85 }),
    navy: std({ color: '#1c2333', normalMap: t.weaveN, normalScale: n(0.5), roughness: 0.78 }),
    pack: std({ color: '#4b4b50', normalMap: t.weaveN, normalScale: n(0.5), roughness: 0.8 }), packB: std({ color: '#39474d', normalMap: t.weaveN, normalScale: n(0.5), roughness: 0.78 }), nylonBlack: std({ color: '#15161a', normalMap: t.weaveN, normalScale: n(0.45), roughness: 0.72 }),
    knit: std({ color: '#161718', normalMap: t.knitN, normalScale: n(0.7), roughness: 0.92 }),
    vinyl: std({ map: t.vinylC, normalMap: t.pebbleN, normalScale: n(0.5), roughness: 0.36 }), vinylSeat: gloss(std({ map: t.vinylC, normalMap: t.seatN, normalScale: n(0.8), roughness: 0.32 }), 1.1), vinylBack: gloss(std({ map: t.vinylC, normalMap: t.pebbleN, normalScale: n(0.3), roughness: 0.34 }), 3.4),          // (backs shine where many backs have leant: IMG_4539)
    terry: thick(std({ color: '#e6d8ce', normalMap: t.terryN, normalScale: n(1), roughness: 0.98, side: both }), 0.02),
    camoTex: t.camo,
    clearBag: clear({ color: '#f6f8fa', roughness: 0.2, opacity: 0.5, normalScale: n(1.1) }), blueBag: clear({ color: '#9fc4e6', roughness: 0.14, opacity: 0.42, normalScale: n(1.2) }),
  };
}
