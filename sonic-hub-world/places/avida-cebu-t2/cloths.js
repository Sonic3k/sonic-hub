/* The surfaces of the studio's soft and woven things, drawn on canvases when the room is built: the pale blue cotton of
   his sheets and pillows, its weave and the tucks sewn along their hems (IMG_4532, IMG_4537), the cream cloth of the bed's
   base — standing bricks on it and on the pull-out bed's front, channels down its foot (IMG_4527, IMG_4538) — the curtains' beige weave, the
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
/** `pale`: the sheets of his last weeks, silvery white under the lamps (IMG_5118, IMG_5122 to IMG_5124) */
export function cloths(pale) {
  /* his sheets: a pale blue, the yarns a little uneven */
  const cotton = pale ? '#d3d8e0' : '#9cbde2';
  const sheet = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = cotton; g.fillRect(0, 0, w, h); const R = rng(41);
    for (let i = 0; i < 9000; i++) { const a = (R() * 0.022).toFixed(3), c = R() < 0.5 ? '50,88,126' : '240,248,254'; g.fillStyle = `rgba(${c},${a})`; if (R() < 0.5) g.fillRect(R() * w, R() * h, 1 + R() * 2, 1); else g.fillRect(R() * w, R() * h, 1, 1 + R() * 2); }
    for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '60,95,130' : '235,244,252'},${(R() * 0.02).toFixed(3)})`; const r = 4 + R() * 16; g.beginPath(); g.arc(R() * w, R() * h, r, 0, 7); g.fill(); }
  });
  const sheetN = normalTex(512, (g, w, h) => creases(g, w, h, 17, 90), 2.2, { blur: 4 });
  /* the hems of the sheet and the pillowcases: tucks sewn 6 mm apart, running from the seam (left) out to the edge (IMG_4537, IMG_4539) · 0.1 m from
     the seam out, 0.1 m of them */
  const tucks = canvasTex(64, 128, (g, w, h) => { g.fillStyle = cotton; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 8) { const gr = g.createLinearGradient(0, y, 0, y + 8); gr.addColorStop(0, 'rgba(38,66,98,0.5)'); gr.addColorStop(0.26, 'rgba(60,96,134,0.2)'); gr.addColorStop(0.8, 'rgba(244,250,255,0.16)'); gr.addColorStop(1, 'rgba(46,78,112,0.22)'); g.fillStyle = gr; g.fillRect(0, y, w, 8); } g.fillStyle = 'rgba(38,66,98,0.42)'; g.fillRect(0, 0, 1, h); g.fillStyle = '#9cbde2'; g.fillRect(52, 0, 12, h); g.fillStyle = 'rgba(38,66,98,0.3)'; g.fillRect(52, 0, 1, h); });
  const tucksN = normalTex(8, (g, w, h) => { for (let y = 0; y < h; y += 8) { const gr = g.createLinearGradient(0, y, 0, y + 8); gr.addColorStop(0, '#202020'); gr.addColorStop(0.25, '#e8e8e8'); gr.addColorStop(1, '#606060'); g.fillStyle = gr; g.fillRect(0, y, w, 8); } }, 1.1, { h: 128 });

  /* the base's cream cotton, quilted in standing bricks: 7.3 cm wide and 14.6 high, each row of them half a brick up from the next (measured in IMG_4526, IMG_4527 and
     IMG_4538) · two of them across, one up; the foot: channels 7 cm wide · 0.35 m along, 0.33 m up */
  const BR = [[0, 0.356], [0.5, 0.856]], bricks = (w, h, f) => { for (const [u, v] of BR) for (const k of [0, 1]) f(u * w, h * (1 - v - k), (u + 0.5) * w, h * (2 - v - k)); }, S4 = (g, w, h, seed, n) => { const S = rng(seed); for (let i = 0; i < n; i++) { g.fillStyle = `rgba(${S() < 0.5 ? '110,90,60' : '255,255,250'},${(S() * 0.07).toFixed(3)})`; g.fillRect(S() * w, S() * h, 2, 1.4); } };
  const brickC = canvasTex(512, 512, (g, w, h) => {
    g.fillStyle = '#d1cbc5'; g.fillRect(0, 0, w, h);
    bricks(w, h, (x0, y0, x1, y1) => { g.strokeStyle = 'rgba(104,86,62,0.05)'; g.lineWidth = 14; g.strokeRect(x0, y0, x1 - x0, y1 - y0); g.strokeStyle = 'rgba(104,86,62,0.09)'; g.lineWidth = 3; g.strokeRect(x0, y0, x1 - x0, y1 - y0); });
    S4(g, w, h, 8, 9000);
  });
  /* (each brick a cushion: flat over most of it, rounding down within a finger's breadth of its seams) */
  const brickN = normalTex(512, (g, w, h) => {
    const d = g.createImageData(w, h), sd = (v, a, b) => Math.min(v - a, b - v);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const c = x < w / 2 ? 0 : 1, sx = sd(x, c * w / 2, (c + 1) * w / 2), v = ((1 - y / h) - BR[c][1] + 1) % 1, sy = Math.min(v, 1 - v) * h, e = Math.min(1, Math.max(0, Math.min(sx, sy) - 3) / 34), t = 1 - (1 - e) * (1 - e), i = (y * w + x) * 4; d.data[i] = d.data[i + 1] = d.data[i + 2] = 40 + 200 * t; d.data[i + 3] = 255; }
    g.putImageData(d, 0, 0);
  }, 3, { blur: 2 });
  const chanC = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = '#ddd8d2'; g.fillRect(0, 0, w, h); const n = 5;
    for (let k = 0; k <= n; k++) { const x = k * w / n, gr = g.createLinearGradient(x - 9, 0, x + 9, 0); gr.addColorStop(0, 'rgba(104,86,62,0)'); gr.addColorStop(0.5, 'rgba(104,86,62,0.17)'); gr.addColorStop(1, 'rgba(104,86,62,0)'); g.fillStyle = gr; g.fillRect(x - 9, 0, 18, h); }
    S4(g, w, h, 18, 2600);
  });
  const chanN = normalTex(256, (g, w, h) => { const n = 5, L = w / n; for (let x = 0; x < w; x++) { const q = x % L, e = Math.min(1, Math.min(q, L - q) / 14), t = 1 - (1 - e) * (1 - e), v = 40 + 200 * t | 0; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(x, 0, 1, h); } }, 2.6);

  /* the curtains: a close beige weave with a little sheen · 0.12 m */
  const curtain = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#ae9e83'; g.fillRect(0, 0, w, h); const R = rng(52); for (let i = 0; i < 2200; i++) { const c = R() < 0.5 ? '112,92,60' : '246,232,204', a = (R() * 0.035).toFixed(3); g.fillStyle = `rgba(${c},${a})`; if (R() < 0.5) g.fillRect(R() * w, R() * h, 10 + R() * 40, 1); else g.fillRect(R() * w, R() * h, 1, 10 + R() * 40); } });
  const curtainN = normalTex(256, (g, w, h) => { for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 4) { g.fillStyle = ((x / 4 + y / 2) % 2) ? '#929292' : '#6e6e6e'; g.fillRect(x, y, 4, 2); } }, 0.8);
  /* woven nylon (the suitcase, the backpack) · 4 cm */
  const weaveN = normalTex(128, (g, w, h) => {
    for (let y = 0; y < h; y += 4) for (let x = 0; x < w; x += 4) { const up = ((x + y) / 4) % 2 === 0; g.fillStyle = up ? '#b0b0b0' : '#5a5a5a'; g.fillRect(x, y, 4, 4); }
  }, 1.6, { blur: 1 });
  /* the speakers' black cloth: a fine knit · 1.5 cm */
  const knitN = normalTex(64, (g, w, h) => { for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) { g.fillStyle = (x / 2 + y / 2) % 2 ? '#a0a0a0' : '#606060'; g.fillRect(x, y, 2, 2); } }, 1.2);
  /* black vinyl: pebbled a little, scratched pale and creased by the years · 0.4 m */
  const vinylC = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#1f1f21'; g.fillRect(0, 0, w, h); const R = rng(63); for (let i = 0; i < 90; i++) { const x = R() * w, y = R() * h, a = R() * 6.28, l = 6 + R() * 34; g.strokeStyle = `rgba(200,196,190,${(0.05 + R() * 0.2).toFixed(2)})`; g.lineWidth = 0.5 + R() * 0.6; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * 0.5 + (R() - 0.5) * 8, y + Math.sin(a) * l * 0.5 + (R() - 0.5) * 8, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); } });
  /* the same where many backs have leant on it: worn paler (IMG_4538, IMG_4539) */
  const vinylBackC = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#48484b'; g.fillRect(0, 0, w, h); const R = rng(64); for (let i = 0; i < 60; i++) { const x = R() * w, y = R() * h; g.fillStyle = `rgba(${R() < 0.5 ? '20,20,22' : '150,147,142'},${(R() * 0.06).toFixed(3)})`; g.beginPath(); g.ellipse(x, y, 8 + R() * 40, 5 + R() * 20, R() * 3, 0, 7); g.fill(); } });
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
  return { sheet, sheetN, tucks, tucksN, brickC, brickN, chanC, chanN, curtain, curtainN, weaveN, knitN, vinylC, vinylBackC, pebbleN, seatN, terryN, crackleN };
}

/** the materials of the soft things, from those pictures */
export function clothMats(t) {
  /* through: how much of the light on its back comes through a cloth (lit.js); cotton some, a lined curtain or a towel next to none */
  const std = o => new THREE.MeshStandardMaterial(o), n = s => new THREE.Vector2(s, s), both = THREE.DoubleSide, thick = (m, k) => { m.userData.through = k; return m; }, gloss = (m, k) => { m.userData.shine = k; return m; };          // (gloss: lit.js)
  const day = (m, ...k) => { m.userData.day = k; return m; };          // (how much lighter by day than under the lamps, red, green, blue: IMG_4538, IMG_4539 beside IMG_4521, IMG_4527 · lit.js)
  const thin = m => { m.userData.clear = true; return m; };          // (lit from behind as from before: lit.js)
  const clear = o => { const m = std({ transparent: true, depthWrite: false, side: both, normalMap: t.crackleN, ...o }); m.userData.noCast = true; m.userData.order = 2; m.userData.noBake = true; return m; };
  return {
    sheet: std({ map: t.sheet, normalMap: t.sheetN, normalScale: n(1.1), roughness: 0.82, side: both }),
    tucks: std({ map: t.tucks, normalMap: t.tucksN, normalScale: n(1.3), roughness: 0.85, side: both }),
    brick: day(std({ map: t.brickC, normalMap: t.brickN, normalScale: n(0.27), roughness: 0.5 }), 1.4, 1.25, 1.05), channel: day(gloss(std({ map: t.chanC, normalMap: t.chanN, normalScale: n(0.55), roughness: 0.42 }), 4), 1.1, 1.15, 1.3),
    curtain: thick(std({ map: t.curtain, normalMap: t.curtainN, normalScale: n(0.22), roughness: 0.72, side: both }), 0.006), seam: std({ color: '#93866b', roughness: 0.8 }), eyelet: std({ color: '#c6c8ca', roughness: 0.24, metalness: 0.85 }), hole: std({ color: '#2b251d', roughness: 0.95, side: both }),
    navy: std({ color: '#253550', normalMap: t.weaveN, normalScale: n(0.5), roughness: 0.78 }),
    pack: std({ color: '#4b4b50', normalMap: t.weaveN, normalScale: n(0.5), roughness: 0.8 }), packB: std({ color: '#424d50', normalMap: t.weaveN, normalScale: n(0.5), roughness: 0.78 }), nylonBlack: std({ color: '#25313a', normalMap: t.weaveN, normalScale: n(0.45), roughness: 0.72 }),
    knit: std({ color: '#2b2c30', normalMap: t.knitN, normalScale: n(0.7), roughness: 0.92 }),
    vinyl: std({ map: t.vinylC, normalMap: t.pebbleN, normalScale: n(0.5), roughness: 0.36 }), vinylSeat: (c => { c.userData.night = 0.4; return c; })(gloss(std({ map: t.vinylC, normalMap: t.seatN, normalScale: n(0.8), roughness: 0.27 }), 0.6)), vinylBack: day(gloss(std({ color: '#9b9b9b', map: t.vinylBackC, normalMap: t.pebbleN, normalScale: n(0.3), roughness: 0.32 }), 5), 10.4, 10.1, 9.8),          // (backs shine where many backs have leant: IMG_4539; under the lamps it is black: IMG_4521, IMG_4526)
    terry: thick(std({ color: '#f5e3d8', normalMap: t.terryN, normalScale: n(1), roughness: 0.98, side: both }), 0.02), towel: thick(std({ color: '#f9f3ec', normalMap: t.terryN, normalScale: n(1), roughness: 0.98, side: both }), 0.02), pit: std({ color: '#0d0d0e', roughness: 0.95 }),
    film: clear({ color: '#f6f8f8', roughness: 0.14, opacity: 0.075, normalScale: n(1.5) }), bagBand: std({ color: '#1f1e25', normalMap: t.weaveN, normalScale: n(0.4), roughness: 0.8 }), bagMilk: thin(clear({ color: '#fbfcff', roughness: 0.32, opacity: 0.4, normalMap: null })), blueBag: clear({ color: '#d6e2ea', roughness: 0.1, opacity: 0.26, normalScale: n(2) }),
  };
}

/** his washing, each piece cut out flat (as wide and as long as its points lie on it: data/cloth/scenes.py): the teal T-shirt with its sewn hems, the black shorts with their waistband, flap, pockets and three bright
    studs (IMG_5056), two pairs of briefs, one spotted brown and grey, one black, a pale thread along their legs */
export function washingMats(folds) {
  const both = THREE.DoubleSide, make = (map, through, rep, k, more = {}) => { const f = folds.clone(); f.repeat.set(rep, rep); f.needsUpdate = true; const c = new THREE.MeshStandardMaterial({ map, normalMap: f, normalScale: new THREE.Vector2(k, k), roughness: 0.92, side: both, ...more }); c.name = 'washing'; c.userData.through = through; return c; };
  const speck = (g, w, h, R, n, a) => { for (let i = 0; i < n; i++) { g.fillStyle = R() < 0.5 ? `rgba(0,0,0,${a})` : `rgba(255,255,255,${a * 0.6})`; g.fillRect(R() * w, R() * h, 1 + R() * 2, 1 + R() * 3); } };
  /** a piece W × L metres on w × h points; draw(g, X, Y, seam): X, Y from metres to points (x from its middle), seam: a line of stitches beside a line of shade */
  const piece = (w, h, W, L, base, draw, seed, a = 0.045) => canvasTex(w, h, g => {
    g.fillStyle = base; g.fillRect(0, 0, w, h); speck(g, w, h, rng(seed), w * h / 34, a); const X = x => (x / W + 0.5) * w, Y = y => y / L * h;
    draw(g, X, Y, (pts, dark, light, by = 1.6) => { const go = (c, d, dash) => { g.strokeStyle = c; g.lineWidth = 1.2; g.setLineDash(dash); g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(X(x), Y(y) + d) : g.moveTo(X(x), Y(y) + d))); g.stroke(); }; go(dark, 0, []); go(light, by, [3, 2]); g.setLineDash([]); });
  }, { repeat: false, aniso: 8 });
  const tee = front => piece(400, 374, 0.775, 0.725, '#18625f', (g, X, Y, seam) => {
    const band = (x0, x1, y0, y1, c) => { g.fillStyle = c; g.fillRect(X(x0), Y(y0), X(x1) - X(x0), Y(y1) - Y(y0)); }, d = 'rgba(2,34,44,0.75)', l = 'rgba(92,158,170,0.4)';
    band(-0.26, 0.26, 0.701, 0.725, 'rgba(0,18,26,0.14)'); seam([[-0.26, 0.7], [0.26, 0.7]], d, l);                       // the hem, turned up and sewn
    for (const s of [-1, 1]) { band(Math.min(s * 0.354, s * 0.375), Math.max(s * 0.354, s * 0.375), 0, 0.165, 'rgba(0,18,26,0.14)'); seam([[s * 0.353, 0], [s * 0.353, 0.165]], d, l, 0); seam([[s * 0.25, 0], [s * 0.246, 0.09], [s * 0.25, 0.165]], d, l, 0); }          // the cuffs; the sleeves set in
    band(-0.087, 0.087, 0, 0.017, 'rgba(0,18,26,0.18)'); seam([[-0.087, 0.018], [0.087, 0.018]], d, l); if (!front) { g.fillStyle = 'rgba(214,224,224,0.8)'; g.fillRect(X(-0.014), Y(0.02), X(0.014) - X(-0.014), Y(0.045) - Y(0.02)); }          // the collar, the label at its back
  }, 61);
  const shorts = front => piece(256, 352, 0.375, 0.525, '#141416', (g, X, Y, seam) => {
    const d = 'rgba(0,0,0,0.8)', l = 'rgba(104,104,110,0.42)', w = X(0.006) - X(-0.006); g.fillStyle = 'rgba(255,255,255,0.03)'; g.fillRect(0, 0, 256, Y(0.038)); seam([[-0.19, 0.038], [0.19, 0.038]], d, l); seam([[-0.19, 0.5], [0.19, 0.5]], d, l, -2);
    for (const x of front ? [-0.13, -0.055, 0.055, 0.13] : [-0.12, 0, 0.12]) { g.fillStyle = '#1c1c1f'; g.fillRect(X(x) - w / 2, 0, w, Y(0.046)); g.strokeStyle = 'rgba(0,0,0,0.7)'; g.lineWidth = 1; g.strokeRect(X(x) - w / 2, -2, w, Y(0.046) + 2); }
    if (front) {
      seam([[0, 0.038], [0, 0.38]], d, l, 0); seam([[0.03, 0.04], [0.03, 0.16], [0.022, 0.185], [0, 0.2]], 'rgba(0,0,0,0.3)', l, 0); for (const s of [-1, 1]) seam([[s * 0.085, 0.04], [s * 0.1, 0.09], [s * 0.135, 0.135], [s * 0.19, 0.155]], d, l);
      for (const [x, y] of [[-0.092, 0.254], [0.066, 0.242], [-0.013, 0.348]]) { const r = X(0.0042) - X(0), q = g.createRadialGradient(X(x) - r * 0.3, Y(y) - r * 0.3, 0, X(x), Y(y), r); q.addColorStop(0, '#f4f6f6'); q.addColorStop(0.55, '#a9adb0'); q.addColorStop(1, '#2a2b2d'); g.fillStyle = q; g.beginPath(); g.arc(X(x), Y(y), r, 0, 7); g.fill(); }
    } else { seam([[-0.19, 0.075], [0, 0.1], [0.19, 0.075]], d, l); for (const s of [-1, 1]) seam([[s * 0.04, 0.115], [s * 0.15, 0.112], [s * 0.152, 0.23], [s * 0.095, 0.255], [s * 0.038, 0.232], [s * 0.04, 0.115]], d, l, 0); }
  }, 62, 0.07);
  const small = (base, blots, thread, seed) => piece(224, 128, 0.38, 0.25, base, (g, X, Y, seam) => {
    const R = rng(seed); for (const c of blots) for (let i = 0; i < 9; i++) { const x = R() * 224, y = R() * 128; g.fillStyle = c; g.beginPath(); for (let k = 0; k < 9; k++) { const a = k / 9 * 6.283, r = 5 + 9 * Math.abs(Math.sin(i * 7.1 + k * 2.3 + x)); g.lineTo(x + Math.cos(a) * r * 1.5, y + Math.sin(a) * r); } g.fill(); }
    g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(0, 0, 224, Y(0.032)); seam([[-0.19, 0.033], [0.19, 0.033]], 'rgba(0,0,0,0.6)', thread); g.fillStyle = thread; g.fillRect(0, 124, 224, 1.5); g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(0, 118, 224, 1);
  }, seed);
  return { tee: [make(tee(true), 0.09, 1.25, 0.24), make(tee(false), 0.09, 1.25, 0.24)], shorts: [make(shorts(true), 0.01, 0.8, 0.1, { roughness: 0.86 }), make(shorts(false), 0.01, 0.8, 0.1, { roughness: 0.86 })],
    a: [small('#483c35', ['#2d2824', '#5e5248', '#39312c', '#6b5f52'], 'rgba(168,156,140,0.7)', 52)].flatMap(t => { const c = make(t, 0.08, 0.7, 0.3); return [c, c]; }), b: [small('#151518', [], 'rgba(120,120,126,0.6)', 53)].flatMap(t => { const c = make(t, 0.02, 0.6, 0.3); return [c, c]; }) };
}
