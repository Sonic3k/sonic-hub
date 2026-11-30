/* The streets of a Hanoi world, as the walker comes: squares of 160 m (places/<id>/world/tiles, written by the place's
   data/city.py) are fetched, turned into buffers off the frame's own time (citywork.js, in a Worker), and put into the
   scene one a frame; those left far behind are let go. One city serves every scene of a place (engine/cells/app.js):
   the flat looks out on the same squares the street walks through, turned into the flat's own frame.

   What a square costs: three draws (all its ground and plain walls under one material that picks, per vertex, one of
   the sixteen repeating pictures of the ground sheet; the fronts of the houses under the façade sheet; the paint on the
   roads), and the trees, poles and tanks it stands, each one instanced draw. Near the eye trees are drawn leaf by leaf
   (engine/plants.js); further off as a few big sprays. Whatever stands 24 m or more is also a plain box of the far
   skyline (far.json), shown where its square is not loaded.

   The walker's floor: each square carries a mask of half-metre cells (houses and water closed, the raised walks 15 cm
   up); floor(x, z) reads it. */
import * as THREE from 'three';
import { makeCityBuilder } from './citywork.js';
import { plantMaterial, plantTime, treeUnit, treeFarUnit, HANOI_TREES, HANOI_BLOB, hanoiFar, HANOI_FAR_BASE, HANOI_FAR_BARK } from '../plants.js';

const T = 160, MC = 0.5, MN = T / MC;

/* ── the ground sheet: 4 × 4 repeating pictures, each 256 px with a margin of 16 px that carries on the picture (so the
      smaller copies of the sheet do not mix a picture with its neighbour) ── */
const CELLPX = 256, PAD = 16, INNER = CELLPX - 2 * PAD;
export const GROUND_CELLS = ['asphalt', 'concrete', 'walk tiles', 'brick path', 'render', 'roof concrete', 'roof tiles', 'tin', 'grass', 'yard', 'water', 'raw concrete', 'earth', 'plain', 'balusters', 'bars'];
function groundSheet() {
  const c = document.createElement('canvas'); c.width = c.height = CELLPX * 4;
  const g = c.getContext('2d');
  let seed = 77; const R = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
  const tile = document.createElement('canvas'); tile.width = tile.height = INNER; const t = tile.getContext('2d');
  const S = INNER;
  /* draw on the small canvas so that it wraps: whatever is drawn is drawn again a tile over */
  const wrap = fn => { for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { t.save(); t.translate(dx, dy); fn(t); t.restore(); } };
  const noise = (n, a, dark = 0.5, size = 2) => { for (let i = 0; i < n; i++) { const x = R() * S, y = R() * S, w = 1 + R() * size, v = R() < dark ? 0 : 255; t.fillStyle = `rgba(${v},${v},${v},${(R() * a).toFixed(3)})`; t.fillRect(x, y, w, w); } };
  const blot = (n, rgba, r0, r1) => { for (let i = 0; i < n; i++) { const x = R() * S, y = R() * S, r = r0 + R() * (r1 - r0); wrap(q => { const gr = q.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, rgba); gr.addColorStop(1, 'rgba(0,0,0,0)'); q.fillStyle = gr; q.fillRect(x - r, y - r, r * 2, r * 2); }); } };
  const cells = [
    () => { t.fillStyle = '#5a5b5c'; t.fillRect(0, 0, S, S); blot(10, 'rgba(30,30,32,0.25)', 20, 60); blot(6, 'rgba(140,138,130,0.18)', 15, 45); noise(5000, 0.35, 0.5, 2); noise(700, 0.4, 0.2, 1.5);
      // a patch, and a crack
      wrap(q => { q.fillStyle = 'rgba(25,25,28,0.35)'; q.fillRect(40, 130, 70, 46); q.strokeStyle = 'rgba(20,20,20,0.5)'; q.lineWidth = 1.2; q.beginPath(); q.moveTo(150, 10); q.lineTo(162, 60); q.lineTo(155, 95); q.lineTo(170, 150); q.stroke(); }); },
    () => { t.fillStyle = '#a8a497'; t.fillRect(0, 0, S, S); blot(12, 'rgba(90,86,76,0.22)', 20, 70); noise(3500, 0.22, 0.6, 2);
      wrap(q => { q.strokeStyle = 'rgba(70,66,58,0.55)'; q.lineWidth = 1.5; q.beginPath(); q.moveTo(0, 0.5); q.lineTo(S, 0.5); q.stroke(); q.beginPath(); q.moveTo(30, 40); q.lineTo(70, 90); q.lineTo(64, 150); q.stroke(); }); },
    () => { // walk: 40 cm square tiles (three to the picture), mostly grey-beige, some red, some cracked or sunk
      for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { const red = R() < 0.25, base = red ? [150, 82, 62] : [176, 168, 150], k = 0.85 + R() * 0.25; t.fillStyle = `rgb(${base.map(v => Math.min(255, v * k) | 0).join(',')})`; t.fillRect(i * S / 3, j * S / 3, S / 3, S / 3); }
      noise(3000, 0.25, 0.6, 2); blot(6, 'rgba(60,55,45,0.25)', 10, 40);
      t.strokeStyle = 'rgba(60,56,50,0.8)'; t.lineWidth = 2; for (let k = 0; k <= 3; k++) { t.beginPath(); t.moveTo(k * S / 3, 0); t.lineTo(k * S / 3, S); t.stroke(); t.beginPath(); t.moveTo(0, k * S / 3); t.lineTo(S, k * S / 3); t.stroke(); } },
    () => { // a path of red bricks laid in a running bond
      t.fillStyle = '#6d4436'; t.fillRect(0, 0, S, S);
      const bh = S / 8, bw = S / 4;
      for (let r = 0; r < 8; r++) for (let k = -1; k < 5; k++) { const x = k * bw + (r % 2 ? bw / 2 : 0), v = 0.8 + R() * 0.3; t.fillStyle = `rgb(${(150 * v) | 0},${(78 * v) | 0},${(58 * v) | 0})`; t.fillRect(x + 1.5, r * bh + 1.5, bw - 3, bh - 3); }
      noise(2500, 0.25, 0.6, 2); },
    () => { // render: pale plaster, streaked from above by the rain, a stain at the foot
      t.fillStyle = '#e6e1d6'; t.fillRect(0, 0, S, S); noise(4000, 0.08, 0.6, 3);
      for (let i = 0; i < 18; i++) { const x = R() * S, w = 3 + R() * 12, l = 40 + R() * 160; wrap(q => { const gr = q.createLinearGradient(0, 0, 0, l); gr.addColorStop(0, `rgba(70,66,58,${0.04 + R() * 0.08})`); gr.addColorStop(1, 'rgba(70,66,58,0)'); q.fillStyle = gr; q.fillRect(x, 0, w, l); }); }
      blot(8, 'rgba(90,85,70,0.12)', 15, 50); },
    () => { // a flat concrete roof: grey, black with damp and moss along the cracks
      t.fillStyle = '#9d9a92'; t.fillRect(0, 0, S, S); blot(16, 'rgba(40,42,36,0.3)', 15, 60); blot(8, 'rgba(70,90,50,0.22)', 10, 35); noise(4000, 0.25, 0.6, 2);
      wrap(q => { q.strokeStyle = 'rgba(30,30,30,0.4)'; q.lineWidth = 2; q.beginPath(); q.moveTo(0, 100); q.lineTo(S, 112); q.stroke(); }); },
    () => { // clay tiles in rows, each row's lower edge darker — drawn pale: a roof's colour (terracotta, the green or blue
      // glazed tiles of the pavilions on the roofs) is its tint
      t.fillStyle = '#d8d2c8'; t.fillRect(0, 0, S, S);
      const rh = S / 8, tw = S / 8;
      for (let r = 0; r < 8; r++) for (let k = -1; k < 9; k++) { const x = k * tw + (r % 2 ? tw / 2 : 0), v = 0.8 + R() * 0.3; const gr = t.createLinearGradient(0, r * rh, 0, r * rh + rh); gr.addColorStop(0, `rgb(${(250 * v) | 0},${(246 * v) | 0},${(238 * v) | 0})`); gr.addColorStop(0.78, `rgb(${(214 * v) | 0},${(208 * v) | 0},${(198 * v) | 0})`); gr.addColorStop(1, `rgb(${(120 * v) | 0},${(112 * v) | 0},${(104 * v) | 0})`); t.fillStyle = gr; t.fillRect(x + 1, r * rh, tw - 2, rh); }
      blot(10, 'rgba(40,40,30,0.25)', 10, 40); noise(2000, 0.18, 0.6, 2); },
    () => { // a sheet of tin: ridges, rust
      for (let x = 0; x < S; x++) { const v = 0.62 + 0.38 * Math.sin(x / S * Math.PI * 2 * 14) ** 2; t.fillStyle = `rgb(${(128 * v) | 0},${(132 * v) | 0},${(130 * v) | 0})`; t.fillRect(x, 0, 1, S); }
      blot(14, 'rgba(140,70,30,0.45)', 10, 50); noise(2500, 0.2, 0.6, 2); },
    () => { t.fillStyle = '#5d7a3c'; t.fillRect(0, 0, S, S); blot(20, 'rgba(40,60,20,0.35)', 10, 40); blot(12, 'rgba(140,150,70,0.25)', 10, 30); for (let i = 0; i < 4000; i++) { t.fillStyle = `rgba(${R() < 0.5 ? '30,50,15' : '150,170,90'},${(R() * 0.4).toFixed(2)})`; t.fillRect(R() * S, R() * S, 1, 2 + R() * 3); } },
    () => { t.fillStyle = '#a49d8b'; t.fillRect(0, 0, S, S); blot(14, 'rgba(110,95,70,0.3)', 15, 60); blot(8, 'rgba(70,66,60,0.25)', 10, 40); noise(4500, 0.25, 0.6, 2); },
    () => { t.fillStyle = '#3f4a3a'; t.fillRect(0, 0, S, S); blot(12, 'rgba(90,110,90,0.3)', 20, 70); noise(1500, 0.15, 0.5, 2); },
    () => { // raw concrete: the bare side wall of a tube house standing over its neighbour — grey, the board marks of the
      // formwork every 80 cm, streaked black by the rain from the top, rust from the bars left sticking out
      t.fillStyle = '#9b9890'; t.fillRect(0, 0, S, S); blot(14, 'rgba(60,60,56,0.25)', 15, 60); noise(5000, 0.22, 0.55, 2);
      wrap(q => { q.strokeStyle = 'rgba(55,55,50,0.35)'; q.lineWidth = 1.5; for (let k = 0; k < 4; k++) { q.beginPath(); q.moveTo(0, k * S / 4 + 0.5); q.lineTo(S, k * S / 4 + 0.5); q.stroke(); } });
      for (let i = 0; i < 26; i++) { const x = R() * S, w = 2 + R() * 9, l = 30 + R() * 200; wrap(q => { const gr = q.createLinearGradient(0, 0, 0, l); gr.addColorStop(0, `rgba(30,30,28,${0.1 + R() * 0.2})`); gr.addColorStop(1, 'rgba(30,30,28,0)'); q.fillStyle = gr; q.fillRect(x, 0, w, l); }); }
      blot(5, 'rgba(120,70,40,0.18)', 6, 20); },
    () => { t.fillStyle = '#7f7362'; t.fillRect(0, 0, S, S); blot(16, 'rgba(60,50,40,0.35)', 15, 55); blot(8, 'rgba(120,130,80,0.25)', 10, 35); noise(5000, 0.3, 0.6, 2); },
    () => { t.fillStyle = '#ffffff'; t.fillRect(0, 0, S, S); noise(800, 0.05, 0.7, 2); },
    () => { // a balustrade of turned balusters (con tiện), a metre high: a rail on top, a plinth below, four balusters to
      // the metre, the dark of the balcony behind them; drawn white, a house's balustrade takes its own tint
      const top = S * 0.14, foot = S * 0.16;   // open between the balusters (cut by the material): the balcony behind shows
      t.fillStyle = '#f4f2ec'; t.fillRect(0, 0, S, top); t.fillRect(0, S - foot, S, foot);
      t.fillStyle = 'rgba(0,0,0,0.25)'; t.fillRect(0, top, S, 4); t.fillRect(0, S - foot, S, 2);
      for (let k = 0; k < 4; k++) {
        const cx = (k + 0.5) * S / 4, y0 = top, y1 = S - foot, hgt = y1 - y0;
        t.beginPath();
        const prof = [[0, 0.26], [0.1, 0.22], [0.22, 0.34], [0.42, 0.62], [0.58, 0.7], [0.7, 0.5], [0.8, 0.3], [0.9, 0.26], [1, 0.32]];
        prof.forEach(([v, w], i) => { const x = cx - w * S / 16, y = y0 + v * hgt; i ? t.lineTo(x, y) : t.moveTo(x, y); });
        prof.slice().reverse().forEach(([v, w]) => t.lineTo(cx + w * S / 16, y0 + v * hgt));
        t.closePath();
        const gr = t.createLinearGradient(cx - S / 16, 0, cx + S / 16, 0); gr.addColorStop(0, '#c9c6bf'); gr.addColorStop(0.4, '#fbfaf6'); gr.addColorStop(1, '#a9a69f');
        t.fillStyle = gr; t.fill();
      }
      t.globalCompositeOperation = 'source-atop'; noise(1500, 0.12, 0.6, 2); blot(4, 'rgba(60,60,50,0.18)', 10, 30); t.globalCompositeOperation = 'source-over'; },
    () => { // iron bars: the cage over a window or a whole balcony (chuồng cọp), a rail. Open between the bars (the sheet's
      // material cuts what is clear): what is behind — the wall, the window, the things kept in the cage — shows through.
      // Drawn light, each cage or rail takes its own paint
      for (let x = 0; x < S; x += S / 10) { t.fillStyle = '#d6d6d0'; t.fillRect(x, 0, 4, S); t.fillStyle = 'rgba(90,90,85,0.9)'; t.fillRect(x + 3, 0, 1, S); }
      for (const y of [0, S / 2 - 2, S - 6]) { t.fillStyle = '#d6d6d0'; t.fillRect(0, y, S, 6); t.fillStyle = 'rgba(90,90,85,0.9)'; t.fillRect(0, y + 5, S, 1); }
      t.globalCompositeOperation = 'source-atop'; blot(8, 'rgba(130,70,35,0.45)', 6, 22); t.globalCompositeOperation = 'source-over'; },
  ];
  cells.forEach((draw, k) => {
    t.clearRect(0, 0, S, S); draw();
    const cx = (k % 4) * CELLPX, cy = Math.floor(k / 4) * CELLPX;
    g.save(); g.beginPath(); g.rect(cx, cy, CELLPX, CELLPX); g.clip();
    for (const dx of [-1, 0, 1]) for (const dy of [-1, 0, 1]) g.drawImage(tile, cx + PAD + dx * INNER, cy + PAD + dy * INNER);
    g.restore();
  });
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace; tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping; tex.anisotropy = 4;
  return tex;
}
/** the material of the ground sheet: the uv repeats (metres over a picture's size), the `cell` attribute picks the picture */
function groundMaterial(map) {
  const m = new THREE.MeshStandardMaterial({ map, vertexColors: true, roughness: 0.93, alphaTest: 0.5 });   // the balusters' and bars' cells are open between
  const k = (CELLPX - 2 * PAD) / CELLPX / 4, p = PAD / CELLPX / 4;
  m.onBeforeCompile = s => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 cell;\nvarying vec2 vCell;')
      .replace('#include <uv_vertex>', '#include <uv_vertex>\n\tvCell = cell;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vCell;')
      .replace('#include <map_fragment>', `#ifdef USE_MAP
	vec2 cellUv = vec2( vCell.x * 0.25 + ${p.toFixed(6)}, 1.0 - ( vCell.y + 1.0 ) * 0.25 + ${p.toFixed(6)} ) + fract( vMapUv ) * ${k.toFixed(6)};
	vec4 sampledDiffuseColor = textureGrad( map, cellUv, dFdx( vMapUv ) * ${k.toFixed(6)}, dFdy( vMapUv ) * ${k.toFixed(6)} );
	diffuseColor *= sampledDiffuseColor;
#endif`);
  };
  m.customProgramCacheKey = () => 'city-ground-sheet';
  return m;
}

/* ── the façade sheet: 8 × 8 pictures of 128 px. Rows 0–3 a storey of a tube house (eight ways of building one), row 4
      a shop on the ground floor, 5 a bay of an estate block, 6 a school or office, 7 a tower. Words on the shops are
      plain words (no marks of any firm). The lit copy: the same windows, lit or dark, for the night ── */
const SHOPS = ['TẠP HÓA', 'PHỞ BÒ', 'SỬA XE', 'CẮT TÓC', 'ĐIỆN THOẠI', 'PHOTO', 'CƠM BÌNH DÂN', 'BIA HƠI'];
function facadeSheet(lit) {
  const C = 128, c = document.createElement('canvas'); c.width = c.height = C * 8;
  const g = c.getContext('2d');
  let seed = lit ? 905 : 401; const R = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
  const WALLS = ['#e8d9a8', '#efe8d6', '#cfdcc4', '#ecc9b8', '#f2f0ea', '#c9d9e0', '#cbc6bb', '#e9c48e'];
  const pane = (x, y, w, h, on = 0.45, warm = true) => {
    if (lit) { const o = R() < on; g.fillStyle = o ? (warm ? ['#ffd59a', '#ffe4b8', '#f8c47e'][(R() * 3) | 0] : '#dfeaf4') : '#000'; g.globalAlpha = o ? 0.6 + R() * 0.4 : 1; g.fillRect(x, y, w, h); g.globalAlpha = 1; return; }
    const gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, '#6f8796'); gr.addColorStop(1, '#2c3a44'); g.fillStyle = gr; g.fillRect(x, y, w, h);
  };
  const fill = (x, y, w, h, col) => { if (lit) return; g.fillStyle = col; g.fillRect(x, y, w, h); };
  const dirt = (x, y, w, h) => { if (lit) return; for (let i = 0; i < 160; i++) { g.fillStyle = `rgba(0,0,0,${(R() * 0.06).toFixed(3)})`; g.fillRect(x + R() * w, y + R() * h, 1 + R() * 3, 1 + R() * 6); } const gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, 'rgba(60,55,45,0.18)'); gr.addColorStop(0.3, 'rgba(60,55,45,0)'); g.fillStyle = gr; g.fillRect(x, y, w, h); };
  const bars = (x, y, w, h, n, col = '#3a3a36') => { if (lit) return; g.fillStyle = col; for (let i = 0; i <= n; i++) g.fillRect(x + i * w / n - 1, y, 2, h); g.fillRect(x, y, w, 2); g.fillRect(x, y + h - 2, w, 2); };
  const shutters = (x, y, w, h, col) => { if (lit) return; g.fillStyle = col; g.fillRect(x, y, w, h); g.fillStyle = 'rgba(0,0,0,0.25)'; for (let yy = y + 3; yy < y + h; yy += 5) g.fillRect(x + 2, yy, w - 4, 1.5); g.fillRect(x + w / 2 - 1, y, 2, h); };
  for (let row = 0; row < 8; row++) for (let col = 0; col < 8; col++) {
    const x = col * C, y = row * C;
    if (lit) { g.fillStyle = '#000'; g.fillRect(x, y, C, C); } else { g.fillStyle = WALLS[(col + row * 3) % 8]; g.fillRect(x, y, C, C); }
    if (row <= 3) {
      // a storey of a tube house, its front 3–5 m across. The wall is drawn near white: a house's paint is its tint. Four
      // kinds by (col + row) % 4 — 0 glass doors onto a balcony (aluminium frames), 1 a wide window of three panes,
      // 2 louvred wooden doors onto a balcony, the older way, 3 a window behind its iron cage. Balconies and their
      // balustrades are built (engine/cells/citywork.js), not drawn.
      const kind = (col + row) % 4; fill(x, y, C, C, '#f3f1ec');
      if (!lit) { g.fillStyle = 'rgba(0,0,0,0.05)'; g.fillRect(x, y + C - 10, C, 10); }
      if (kind === 0) {
        pane(x + 14, y + 26, 100, 88, 0.5);
        if (!lit) {
          g.fillStyle = '#e9ebec'; for (const fx of [14, 38, 63, 89, 112]) g.fillRect(x + fx, y + 26, 3, 88);   // the frames
          g.fillRect(x + 14, y + 26, 100, 3); g.fillRect(x + 14, y + 52, 100, 3);
          g.fillStyle = 'rgba(220,230,240,0.25)'; g.fillRect(x + 17, y + 29, 94, 22);                           // the transom's sky
          if (R() < 0.55) { g.fillStyle = ['#c9b18a', '#d9d3c7', '#9fb6c9', '#c98f86'][(R() * 4) | 0]; g.globalAlpha = 0.85; g.fillRect(x + 17, y + 56, 20, 56); g.fillRect(x + 91, y + 56, 20, 56); g.globalAlpha = 1; }   // curtains
        }
      } else if (kind === 1) {
        pane(x + 18, y + 30, 92, 60, 0.45);
        if (!lit) { g.fillStyle = '#eceeef'; for (const fx of [18, 48, 79, 107]) g.fillRect(x + fx, y + 30, 3, 60); g.fillRect(x + 18, y + 30, 92, 3); g.fillRect(x + 18, y + 87, 92, 3); g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(x + 14, y + 90, 100, 5); }
      } else if (kind === 2) {
        pane(x + 24, y + 24, 80, 92, 0.45);
        if (!lit) {
          const lc = R() < 0.6 ? '#4f7a55' : '#7a4f30'; shutters(x + 24, y + 24, 20, 92, lc); shutters(x + 84, y + 24, 20, 92, lc);
          g.fillStyle = '#e6e2d8'; g.fillRect(x + 20, y + 20, 88, 4); g.fillRect(x + 20, y + 20, 4, 96); g.fillRect(x + 104, y + 20, 4, 96);
          g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(x + 44, y + 24, 40, 20);
        }
      } else {
        pane(x + 32, y + 30, 64, 56, 0.45); if (!lit) { g.fillStyle = '#e6e2d8'; g.fillRect(x + 63, y + 30, 2, 56); }
        bars(x + 26, y + 24, 76, 66, 10, '#3a3a37');
        if (!lit) { g.fillStyle = 'rgba(0,0,0,0.22)'; g.fillRect(x + 26, y + 90, 76, 4); if (R() < 0.6) for (let i = 0; i < 4; i++) { g.fillStyle = ['#c44', '#36a', '#eee', '#da3', '#383'][(R() * 5) | 0]; g.fillRect(x + 32 + i * 16, y + 40 + R() * 8, 8, 20 + R() * 10); } }
      }
      dirt(x, y, C, C);
    } else if (row === 4) {
      // a shop: a board with its trade in plain words, the room open behind a rolled-up shutter, or the shutter down
      const open = col % 3 !== 2;
      fill(x, y, C, C, WALLS[(col * 3) % 8]);
      if (open) {
        if (lit) { g.fillStyle = ['#ffd9a0', '#fff1d8', '#e6f0ff'][col % 3]; g.globalAlpha = 0.85; g.fillRect(x + 8, y + 40, C - 16, 88); g.globalAlpha = 1; }
        else {
          // the room behind the open shutter: shelves along the back and sides, rows of small goods, a counter, a lamp
          const gr = g.createLinearGradient(0, y + 40, 0, y + C); gr.addColorStop(0, '#3a332c'); gr.addColorStop(1, '#5a4e42'); g.fillStyle = gr; g.fillRect(x + 8, y + 40, C - 16, 88);
          for (const sy of [58, 76, 94]) { g.fillStyle = '#2a241f'; g.fillRect(x + 10, y + sy, C - 20, 2); for (let px = x + 12; px < x + C - 14; px += 3 + R() * 4) { g.fillStyle = ['#c9a36a', '#8a5a3a', '#e8e0d0', '#b84a3a', '#4a8a5a', '#d8c040', '#5a7ab0'][(R() * 7) | 0]; const hgt = 5 + R() * 9; g.fillRect(px, y + sy - hgt, 2 + R() * 3, hgt); } }
          g.fillStyle = '#6a5440'; g.fillRect(x + 14, y + 106, 46, 22); g.fillStyle = '#8a7058'; g.fillRect(x + 14, y + 104, 46, 3);       // the counter
          g.fillStyle = '#f4ecd0'; g.fillRect(x + C / 2 - 6, y + 42, 12, 3);                                                                  // a tube lamp
        }
        fill(x + 8, y + 36, C - 16, 6, '#8d8f90');
      }
      else { if (!lit) { g.fillStyle = '#9a9c9a'; g.fillRect(x + 8, y + 40, C - 16, 88); g.fillStyle = 'rgba(0,0,0,0.22)'; for (let yy = y + 42; yy < y + C; yy += 4) g.fillRect(x + 8, yy, C - 16, 1.5); } }
      // the board
      if (!lit) { const bc = ['#1f4f8a', '#b8322a', '#f2d23a', '#2f7a45', '#f4f1e8', '#173b6b', '#c96f1e', '#6a2a7a'][col]; g.fillStyle = bc; g.fillRect(x + 4, y + 6, C - 8, 28); g.fillStyle = col === 2 || col === 4 ? '#1d1d1d' : '#ffffff'; g.font = 'bold 15px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(SHOPS[col], x + C / 2, y + 21, C - 14); }
      else if (open) { g.fillStyle = '#ffffff'; g.globalAlpha = 0.35; g.fillRect(x + 4, y + 6, C - 8, 28); g.globalAlpha = 1; }
    } else if (row === 5) {
      // a bay of an estate block of the 1970s–80s: grey render, a window behind its cage, the laundry, the stains
      fill(x, y, C, C, ['#d4d2cc', '#dcdad3', '#cbc9c3', '#d8d4ca'][col % 4]);   // neutral: the block's paint tints it
      if (!lit) { g.fillStyle = 'rgba(60,60,56,0.35)'; g.fillRect(x, y, 2, C); g.fillRect(x, y, C, 2); g.fillRect(x, y + 104, C, 2); }   // the joints of its panels
      pane(x + 36, y + 30, 56, 50, 0.5);
      if (col % 2 === 0) { bars(x + 26, y + 22, 76, 72, 9, '#3b3a36'); if (!lit) { g.fillStyle = '#8b6b4a'; g.fillRect(x + 26, y + 94, 76, 4); } }
      else { shutters(x + 36, y + 30, 14, 50, col % 4 === 1 ? '#7a5a3a' : '#6a7d5a'); shutters(x + 78, y + 30, 14, 50, col % 4 === 1 ? '#7a5a3a' : '#6a7d5a'); }
      if (!lit) { g.fillStyle = '#b9b4a7'; g.fillRect(x + 28, y + 20, 72, 6); g.fillStyle = 'rgba(30,30,28,0.35)'; g.fillRect(x + 30, y + 26, 68, 4); }   // the little hood over the window
      if (!lit && R() < 0.25) for (let i = 0; i < 3; i++) { g.fillStyle = ['#a8786a', '#76869c', '#d9d6cc', '#a89a72'][(R() * 4) | 0]; g.fillRect(x + 34 + i * 20, y + 40, 8, 16 + R() * 10); }
      dirt(x, y, C, C); if (!lit) { g.fillStyle = 'rgba(40,40,36,0.25)'; g.fillRect(x + 50, y + 80, 6, 48); }
    } else if (row === 6) {
      // a school (yellow, white trim, green shutters, a corridor's rail) or an office (tiles and blue glass)
      if (col < 4) {
        fill(x, y, C, C, '#e9c95a'); fill(x, y + 100, C, 6, '#f4efe2');
        pane(x + 18, y + 24, 40, 64, 0.35); pane(x + 70, y + 24, 40, 64, 0.35);
        if (!lit) { shutters(x + 14, y + 24, 6, 64, '#3f7a4a'); shutters(x + 56, y + 24, 6, 64, '#3f7a4a'); shutters(x + 66, y + 24, 6, 64, '#3f7a4a'); shutters(x + 108, y + 24, 6, 64, '#3f7a4a'); }
        if (col % 2) bars(x + 2, y + 96, C - 4, 26, 14, '#f4efe2');
      } else {
        fill(x, y, C, C, ['#d9d6cf', '#c8b9a5', '#e2e0da', '#b9c3c9'][col - 4]);
        pane(x + 10, y + 18, C - 20, 84, 0.55, col % 2 === 0); if (!lit) { g.fillStyle = 'rgba(200,220,240,0.25)'; g.fillRect(x + 10, y + 18, C - 20, 30); g.fillStyle = '#d0d0d0'; for (let k = 0; k < 4; k++) g.fillRect(x + 10 + k * (C - 20) / 3 - 1, y + 18, 2, 84); }
      }
      dirt(x, y, C, C);
    } else {
      // a tower: glass in a frame
      fill(x, y, C, C, ['#4b6a7e', '#5b7f74', '#6d7884', '#3f5468', '#7c8a8f', '#55707a', '#41606b', '#8a9aa0'][col]);
      for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) pane(x + 4 + i * 31, y + 6 + j * 62, 27, 54, 0.4, col % 3 !== 0);
      if (!lit) { g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(x, y, C, C / 3); g.fillStyle = '#c8ced2'; g.fillRect(x, y, C, 4); }
    }
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  return tex;
}

/* ── things stood many times: a concrete pole, a lamp on its arm, a steel water tank on its frame ── */
function poleGeo() {
  const g = new THREE.CylinderGeometry(0.09, 0.15, 8.6, 4, 1).rotateY(Math.PI / 4).translate(0, 4.3, 0);
  const arm = new THREE.BoxGeometry(1.4, 0.06, 0.06).translate(0.7, 7.2, 0), head = new THREE.BoxGeometry(0.42, 0.12, 0.22).translate(1.38, 7.12, 0);
  const box = new THREE.BoxGeometry(0.3, 0.42, 0.2).translate(0, 3.2, 0.12);           // a meter box strapped to it
  const parts = [g, arm, head, box].map(x => x.toNonIndexed());
  const n = parts.reduce((a, p) => a + p.attributes.position.count, 0), pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3);
  let o = 0; const cols = [[0.62, 0.6, 0.56], [0.3, 0.31, 0.32], [0.86, 0.86, 0.82], [0.55, 0.57, 0.55]];
  parts.forEach((p, k) => { pos.set(p.attributes.position.array, o * 3); nor.set(p.attributes.normal.array, o * 3); for (let i = 0; i < p.attributes.position.count; i++) col.set(cols[k], (o + i) * 3); o += p.attributes.position.count; });
  const out = new THREE.BufferGeometry(); out.setAttribute('position', new THREE.BufferAttribute(pos, 3)); out.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); out.setAttribute('color', new THREE.BufferAttribute(col, 3));
  return out;
}
function tankGeo() {
  const body = new THREE.CylinderGeometry(0.45, 0.45, 1.4, 10).rotateZ(Math.PI / 2).translate(0, 1.15, 0);
  const legs = [-0.5, 0.5].flatMap(x => [-0.3, 0.3].map(z => new THREE.BoxGeometry(0.05, 0.7, 0.05).translate(x, 0.35, z)));
  const parts = [body, ...legs].map(x => x.toNonIndexed());
  const n = parts.reduce((a, p) => a + p.attributes.position.count, 0), pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3);
  let o = 0; parts.forEach((p, k) => { pos.set(p.attributes.position.array, o * 3); nor.set(p.attributes.normal.array, o * 3); const c = k ? [0.4, 0.42, 0.44] : [0.82, 0.84, 0.86]; for (let i = 0; i < p.attributes.position.count; i++) col.set(c, (o + i) * 3); o += p.attributes.position.count; });
  const out = new THREE.BufferGeometry(); out.setAttribute('position', new THREE.BufferAttribute(pos, 3)); out.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); out.setAttribute('color', new THREE.BufferAttribute(col, 3));
  return out;
}

/** o: { base: the URL of the world's data, index, far (far.json), keep (squares kept round the walker), onError } */
export function createCity(o) {
  const index = o.index, have = new Map(index.tiles.map(([i, j]) => [i + '_' + j, { i, j }]));
  let KEEP = o.keep ?? 2;
  const root = new THREE.Group(); root.name = 'city';
  const sheet = facadeSheet(false), sheetLit = facadeSheet(true), ground = groundSheet();
  const M = {
    ground: groundMaterial(ground),
    facade: new THREE.MeshStandardMaterial({ vertexColors: true, map: sheet, emissiveMap: sheetLit, emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.85 }),
    mark: new THREE.MeshStandardMaterial({ color: '#e9e7e0', roughness: 0.7, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, side: THREE.DoubleSide }),
    pole: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85 }),
    lamp: new THREE.MeshBasicMaterial({ color: '#2a2520' }),
    wire: new THREE.LineBasicMaterial({ color: '#1c1c1c', transparent: true, opacity: 0.85 }),
    tank: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.35, metalness: 0.6 }),
    far: new THREE.MeshStandardMaterial({ color: '#c9c6bd', roughness: 0.9, emissive: '#3a3020', emissiveIntensity: 0 }),
    site: new THREE.MeshStandardMaterial({ color: '#9b978c', roughness: 0.95 }),
    pit: new THREE.MeshStandardMaterial({ color: '#7a6450', roughness: 1 }),
  };
  M.mark.userData.noCast = true;
  const G = { pole: poleGeo(), tank: tankGeo(), lampGlow: new THREE.PlaneGeometry(0.6, 0.32).rotateX(Math.PI / 2).translate(1.38, 7.04, 0), treeHi: treeFarUnit(26, 5, HANOI_FAR_BASE, HANOI_FAR_BARK), treeLo: treeFarUnit(12, 5, HANOI_FAR_BASE, HANOI_FAR_BARK), trunk: new THREE.CylinderGeometry(0.12, 0.16, 1, 5).translate(0, 0.5, 0), box: new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0) };
  const glowMat = new THREE.MeshBasicMaterial({ color: '#ffc77a', toneMapped: false });

  /* the builder: in a Worker made from the builder's own text, where the browser allows it */
  let worker = null, direct = null; const waiting = new Map(); let seq = 0;
  try {
    const src = `const build = (${makeCityBuilder.toString()})(); onmessage = e => { try { const r = build(JSON.parse(e.data.text), e.data.k); const tr = [r.atlas.pos.buffer, r.atlas.nor.buffer, r.atlas.uv.buffer, r.atlas.col.buffer, r.atlas.cell.buffer, r.atlas.idx.buffer, r.walk.buffer, r.trees.buffer, r.tanks.buffer, ...r.poles.map(p => p.buffer)]; for (const m of [r.facade, r.mark]) if (m) tr.push(m.pos.buffer, m.nor.buffer, m.uv.buffer, m.col.buffer, m.idx.buffer); postMessage({ id: e.data.id, r }, tr); } catch (err) { postMessage({ id: e.data.id, error: String(err && err.stack || err) }); } };`;
    worker = new Worker(URL.createObjectURL(new Blob([src], { type: 'text/javascript' })));
    worker.onmessage = e => { const f = waiting.get(e.data.id); waiting.delete(e.data.id); if (f) f(e.data); };
    worker.onerror = () => { worker = null; direct = makeCityBuilder(); for (const f of waiting.values()) f({ error: 'worker' }); waiting.clear(); };
  } catch { worker = null; }
  if (!worker) direct = makeCityBuilder();
  const buildOff = (text, k) => new Promise((res, rej) => {
    if (worker) { const id = ++seq; waiting.set(id, m => (m.error ? rej(new Error(m.error)) : res(m.r))); worker.postMessage({ id, text, k }); }
    else { try { res(direct(JSON.parse(text), k)); } catch (e) { rej(e); } }
  });

  const tiles = new Map(), ready = [];
  const st = { built: 0, msSum: 0, msMax: 0, live: 0, tris: 0, bytes: 0, failed: 0, fetched: 0, dropped: 0 };
  let night = false, year = 2007;
  const dummy = new THREE.Object3D();
  const geoOf = (b, cell) => {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(b.pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(b.nor, 3)); g.setAttribute('color', new THREE.BufferAttribute(b.col, 3)); g.setAttribute('uv', new THREE.BufferAttribute(b.uv, 2));
    if (cell) g.setAttribute('cell', new THREE.BufferAttribute(b.cell, 2));
    g.setIndex(new THREE.BufferAttribute(b.idx, 1)); g.computeBoundingSphere(); g.computeBoundingBox(); return g;
  };
  const bytesOf = b => Object.values(b).reduce((a, v) => a + (v && v.byteLength ? v.byteLength : 0), 0);

  /* trees: far, a few big sprays per tree in its square's one instanced draw; within NEAR the leaves (a pool per kind).
     The data's kinds (data/city.py, from the 2013 picture): 0 xà cừ, 1 bằng lăng, 2 sấu, 3 bàng, 4 phượng; a tree is as
     wide as its crown was */
  const NEAR = 90, POOL = 260, ZERO = new THREE.Matrix4().makeScale(0, 0, 0);
  const KINDS = HANOI_TREES, FAR = KINDS.map(k => new THREE.Color(...hanoiFar(k))), BLOB = KINDS.map(k => HANOI_BLOB[k]);
  const pool = (geo, name, mat = plantMaterial()) => { const m = new THREE.InstancedMesh(geo, mat, POOL); m.count = 0; m.visible = false; m.frustumCulled = false; m.castShadow = true; m.matrixAutoUpdate = false; m.name = name; root.add(m); return m; };
  const nearTrees = KINDS.map((k, i) => pool(treeUnit(k, 3 + i * 4), 'near trees ' + k));
  const nearAt = { x: 1e9, z: 1e9, dirty: false, n: 0 }, tint = new THREE.Color();
  const treeKind = (t, k) => Math.max(0, Math.min(KINDS.length - 1, t[4 * k + 3] | 0));
  /** near: the kind's own tree, one unit its crown's radius; far: the blob, stretched to the kind's shape */
  const placeTree = (t, k, ox, oz, far) => {
    const s = Math.max(1.2, t[4 * k + 2]), kind = treeKind(t, k), B = far ? BLOB[kind] : [1, 1, 1];
    dummy.position.set(ox + t[4 * k], 0, oz + t[4 * k + 1]); dummy.rotation.set(0, (t[4 * k] * 13.7 + t[4 * k + 1]) % 6.283, 0);
    dummy.scale.set(s * B[0], s * B[1], s * B[2]);
  };
  function refreshNear(x, z) {
    nearAt.x = x; nearAt.z = z; nearAt.dirty = false; const n = KINDS.map(() => 0);
    // every tree within NEAR, nearest first: when a kind's pool is full, what is left as a blob is the farthest of them
    const cand = [];
    for (const t of tiles.values()) {
      if (t.state !== 'live' || !t.trees) continue;
      const ox = t.i * T, oz = t.j * T, close = Math.hypot(Math.max(ox - x, 0, x - ox - T), Math.max(oz - z, 0, z - oz - T)) < NEAR;
      t.close = close; if (!close && !t.hid) continue;
      const tr = t.treeData, nt = tr.length / 4;
      for (let k = 0; k < nt; k++) {
        placeTree(tr, k, 0, 0, true); dummy.updateMatrix(); t.trees.setMatrixAt(k, dummy.matrix);
        if (!close) continue;
        const d2 = (ox + tr[4 * k] - x) ** 2 + (oz + tr[4 * k + 1] - z) ** 2;
        if (d2 < NEAR * NEAR) cand.push([d2, t, k]);
      }
      t.trees.instanceMatrix.needsUpdate = true; t.hid = false;
    }
    cand.sort((a, b) => a[0] - b[0]);
    for (const [, t, k] of cand) {
      const tr = t.treeData, kind = treeKind(tr, k); if (n[kind] >= POOL) continue;
      placeTree(tr, k, 0, 0, false); dummy.position.set(t.i * T + tr[4 * k], 0, t.j * T + tr[4 * k + 1]); dummy.updateMatrix();
      nearTrees[kind].setMatrixAt(n[kind]++, dummy.matrix); t.trees.setMatrixAt(k, ZERO); t.hid = true;
    }
    nearTrees.forEach((m, i) => { m.count = n[i]; m.visible = n[i] > 0; m.instanceMatrix.needsUpdate = true; });
    nearAt.n = n.reduce((a, b) => a + b, 0);
  }

  function raise(t) {
    const d = t.data, grp = new THREE.Group(); grp.position.set(t.i * T, 0, t.j * T); grp.name = `tile ${t.i} ${t.j}`; grp.matrixAutoUpdate = false; grp.updateMatrix();
    t.bytes = 0; t.tris = 0;
    const add = (b, mat, name, cell, cast = true) => { if (!b || !b.idx.length) return null; const m = new THREE.Mesh(geoOf(b, cell), mat); m.castShadow = cast; m.receiveShadow = true; m.matrixAutoUpdate = false; m.name = name; grp.add(m); t.bytes += bytesOf(b); t.tris += b.idx.length / 3; return m; };
    add(d.atlas, M.ground, 'ground and walls', true); add(d.facade, M.facade, 'fronts'); t.marks = add(d.mark, M.mark, 'paint', false, false);
    const inst = (geo, mat, n, each, name, cast = true) => { if (!n) return null; const m = new THREE.InstancedMesh(geo, mat, n); for (let k = 0; k < n; k++) { each(k); dummy.updateMatrix(); m.setMatrixAt(k, dummy.matrix); } m.castShadow = cast; m.matrixAutoUpdate = false; m.computeBoundingSphere(); m.name = name; grp.add(m); return m; };
    const tr = d.trees, nt = tr.length / 4;
    t.trees = inst(G.treeLo, plantMaterial(), nt, k => placeTree(tr, k, 0, 0, true), 'trees');
    if (t.trees) { for (let k = 0; k < nt; k++) t.trees.setColorAt(k, FAR[treeKind(tr, k)]); t.treeData = tr; }
    // poles along the streets, and the wires slung from each to the next (four, sagging, and a looser bundle)
    const P = []; for (const row of d.poles) for (let k = 0; k < row.length; k += 2) P.push([row[k], row[k + 1], row, k]);
    const lit = [];
    t.poles = inst(G.pole, M.pole, P.length, q => { const [x, z, row, k] = P[q]; const nx = row[k + 2] ?? row[k - 2], nz = row[k + 3] ?? row[k - 1]; const a = Math.atan2(nz - z, nx - x); dummy.position.set(x, 0, z); dummy.rotation.set(0, -a - Math.PI / 2, 0); dummy.scale.set(1, 1, 1); if (q % 2 === 0) lit.push(dummy.matrix.clone().compose(dummy.position, dummy.quaternion.setFromEuler(dummy.rotation), dummy.scale)); }, 'poles');
    t.glow = inst(G.lampGlow, glowMat, lit.length, q => { lit[q].decompose(dummy.position, dummy.quaternion, dummy.scale); dummy.rotation.setFromQuaternion(dummy.quaternion); }, 'lamps', false);
    if (t.glow) t.glow.visible = night;
    const W = [];
    for (const row of d.poles) for (let k = 0; k + 3 < row.length; k += 2) {
      const ax = row[k], az = row[k + 1], bx = row[k + 2], bz = row[k + 3], L = Math.hypot(bx - ax, bz - az); if (L > 60 || L < 2) continue;
      for (let w = 0; w < 5; w++) {
        const h = 6.1 + w * 0.32, sag = (w === 4 ? 1.3 : 0.45) + ((k * 7 + w * 3) % 5) * 0.08, off = (w - 2) * 0.09;
        let px = ax, py = h, pz = az;
        for (let s = 1; s <= 8; s++) { const f = s / 8, x = ax + (bx - ax) * f, z = az + (bz - az) * f, y = h - sag * 4 * f * (1 - f); W.push(px + off, py, pz, x + off, y, z); px = x; py = y; pz = z; }
      }
    }
    if (W.length) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(W), 3)); g.computeBoundingSphere(); const l = new THREE.LineSegments(g, M.wire); l.matrixAutoUpdate = false; l.name = 'wires'; grp.add(l); t.wires = l; }
    const tk = d.tanks, nk = tk.length / 5;
    inst(G.tank, M.tank, nk, k => { dummy.position.set(tk[5 * k], tk[5 * k + 1], tk[5 * k + 2]); dummy.rotation.set(0, -tk[5 * k + 3], 0); const s = tk[5 * k + 4]; dummy.scale.set(s, s, s); }, 'water tanks');
    grp.traverse(m => { if (m.isMesh || m.isLine) m.updateMatrixWorld(true); });
    t.mask = d.walk; t.group = grp; t.data = null; t.state = 'live'; root.add(grp);
    st.live++; st.tris += t.tris; st.bytes += t.bytes; nearAt.dirty = true;
    farDirty = true;
  }
  function drop(key, t) {
    if (t.group) { root.remove(t.group); t.group.traverse(m => { if ((m.isMesh || m.isLine) && m.geometry && !Object.values(G).includes(m.geometry)) m.geometry.dispose(); if (m.isInstancedMesh) m.dispose(); }); st.live--; st.tris -= t.tris; st.bytes -= t.bytes; st.dropped++; }
    t.state = 'gone'; tiles.delete(key); nearAt.dirty = true; farDirty = true;
  }
  const built = (t, data) => { t.data = data; t.state = 'built'; ready.push(t); st.built++; st.msSum += data.ms; st.msMax = Math.max(st.msMax, data.ms); };
  function want(i, j) {
    const key = i + '_' + j; if (!have.has(key) || tiles.has(key)) return;
    const t = { state: 'loading', i, j }; tiles.set(key, t);
    fetch(o.base + 'tiles/' + key + '.json').then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); })
      .then(text => { st.fetched++; if (t.state !== 'loading') return null; return buildOff(text, [i, j]); })
      .then(data => { if (data && t.state === 'loading') built(t, data); })
      .catch(e => { t.state = 'failed'; st.failed++; if (o.onError) o.onError(key, e); });
  }

  /* the far skyline: one instanced box per tall building, hidden while its square is loaded; and the tower that rose
     after 2009 (Lotte Center, era 2), drawn as far as the year has built it */
  const farList = (o.far || []).filter(f => f[7] !== 2), lotte = (o.far || []).find(f => f[7] === 2);
  const farMesh = new THREE.InstancedMesh(G.box, M.far, Math.max(1, farList.length)); farMesh.name = 'far skyline'; farMesh.castShadow = false; farMesh.matrixAutoUpdate = false; farMesh.frustumCulled = false; root.add(farMesh);
  let farDirty = true;
  function refreshFar() {
    farDirty = false;
    farList.forEach((f, k) => {
      const live = tiles.get(f[8] + '_' + f[9]); const hide = live && live.state === 'live';
      if (hide) { farMesh.setMatrixAt(k, ZERO); return; }
      dummy.position.set(f[0], 0, f[1]); dummy.rotation.set(0, -f[4], 0); dummy.scale.set(f[2], f[5], f[3]); dummy.updateMatrix(); farMesh.setMatrixAt(k, dummy.matrix);
    });
    farMesh.count = farList.length; farMesh.instanceMatrix.needsUpdate = true;
  }
  const tower = new THREE.Group(); tower.name = 'Lotte Center (đang xây)'; root.add(tower);
  /* How far the tower had risen by mid-June of each year (the moment the page shows): work began on the site in
     October 2009 (VIR, July 2013); five basements first; "completed its 19th storey" in the first week of June 2012
     (VIR, 13 June 2012); the 30th floor by early September 2012 (VIR, 4 September 2012); topped out at 65 floors in
     July 2013; opened 2 September 2014. So: 2010 and 2011 a fenced pit with its cranes, nothing above the fence;
     June 2012 nineteen floors over the podium; June 2013 about sixty. */
  const LOTTE = { 2010: { pit: 1, cranes: 2, floors: 0 }, 2011: { pit: 1, cranes: 3, floors: 0 }, 2012: { podium: 4, cranes: 3, floors: 19 }, 2013: { podium: 6, cranes: 2, floors: 60 } };
  function buildTower() {
    tower.traverse(m => { if (m.isMesh && m.geometry !== G.box) m.geometry.dispose(); }); tower.clear();
    if (!lotte || year < 2010) return;
    const st = LOTTE[Math.min(2013, year)], [cx, cz, w, d, a] = lotte, grp = new THREE.Group(); grp.position.set(cx, 0, cz); grp.rotation.y = -a; tower.add(grp);
    const box = (mat, x0, y0, z0, x1, y1, z1) => { const m = new THREE.Mesh(G.box, mat); m.position.set((x0 + x1) / 2, y0, (z0 + z1) / 2); m.scale.set(x1 - x0, y1 - y0, z1 - z0); m.castShadow = true; grp.add(m); };
    const W2 = w / 2 + 26, D2 = d / 2 + 22;                                                     // the site round the tower (the podium's lot)
    for (const [x0, z0, x1, z1] of [[-W2, -D2, W2, -D2 + 0.2], [-W2, D2 - 0.2, W2, D2], [-W2, -D2, -W2 + 0.2, D2], [W2 - 0.2, -D2, W2, D2]]) box(M.site, x0, 0, z0, x1, 2.6, z1);
    if (st.pit) box(M.pit, -W2 + 3, -0.02, -D2 + 3, W2 - 3, 0.02, D2 - 3);                       // the dug lot, seen as bare earth
    const crane = (x, z, h) => { box(M.pole, x - 0.8, 0, z - 0.8, x + 0.8, h, z + 0.8); box(M.pole, x - 12, h - 1.2, z - 0.5, x + 42, h, z + 0.5); box(M.pole, x - 0.4, h, z - 0.4, x + 0.4, h + 7, z + 0.4); };
    const pod = (st.podium || 0) * 5.2, top = pod + st.floors * 4.0;
    for (let k = 0; k < st.cranes; k++) crane(k === 0 ? 0 : k === 1 ? -W2 + 14 : W2 - 14, k === 0 ? 0 : (k === 1 ? 1 : -1) * (D2 - 12), Math.max(55, top + 22));
    if (pod) box(M.far, -W2 + 4, 0, -D2 + 4, W2 - 4, pod, D2 - 4);
    if (st.floors) {
      box(M.site, -w * 0.12, pod, -d * 0.12, w * 0.12, top + 8, d * 0.12);                       // the core, a little ahead of the floors
      for (let y = pod + 4; y <= top; y += 4) box(M.site, -w / 2, y - 0.4, -d / 2, w / 2, y, d / 2);   // the slabs, still open
      for (const [x, z] of [[-w / 2, -d / 2], [w / 2, -d / 2], [-w / 2, d / 2], [w / 2, d / 2]]) box(M.site, x - 0.6, pod, z - 0.6, x + 0.6, top, z + 0.6);
    }
  }

  const floor = (x, z) => {
    const i = Math.floor(x / T), j = Math.floor(z / T), b = index.bounds;
    if (x < b[0] || x > b[1] || z < b[2] || z > b[3]) return 99;
    const t = tiles.get(i + '_' + j); if (!t || t.state !== 'live') return 0;
    const ci = Math.floor((x - i * T) / MC), cj = Math.floor((z - j * T) / MC), v = t.mask[cj * MN + ci];
    return v === 1 ? 99 : v === 2 ? 0.15 : v === 3 ? 0.2 : 0;
  };

  return {
    root, materials: M,
    /** every frame: where the walker is in the world, and the clock */
    update(x, z, now) {
      plantTime.value = now;
      const ci = Math.floor(x / T), cj = Math.floor(z / T);
      const order = []; for (let di = -KEEP; di <= KEEP; di++) for (let dj = -KEEP; dj <= KEEP; dj++) order.push([Math.max(Math.abs(di), Math.abs(dj)) * 10 + Math.abs(di) + Math.abs(dj), ci + di, cj + dj]);
      order.sort((a, b) => a[0] - b[0]); let asked = 0;
      for (const [, i, j] of order) { if (asked >= 2) break; const key = i + '_' + j; if (have.has(key) && !tiles.has(key)) { want(i, j); asked++; } }
      for (const [key, t] of tiles) if (Math.abs(t.i - ci) > KEEP + 1 || Math.abs(t.j - cj) > KEEP + 1) { if (t.state === 'built') { const k = ready.indexOf(t); if (k >= 0) ready.splice(k, 1); } drop(key, t); }
      if (ready.length) { ready.sort((a, b) => Math.hypot(a.i * T + 80 - x, a.j * T + 80 - z) - Math.hypot(b.i * T + 80 - x, b.j * T + 80 - z)); raise(ready.shift()); }
      for (const t of tiles.values()) {
        if (t.state !== 'live') continue;
        const d = Math.hypot(Math.max(t.i * T - x, 0, x - (t.i + 1) * T), Math.max(t.j * T - z, 0, z - (t.j + 1) * T));
        if (t.marks) t.marks.visible = d < 200;
        if (t.wires) t.wires.visible = d < 240;
        if (t.trees) { const g = d < 120 ? G.treeHi : G.treeLo; if (t.trees.geometry !== g) t.trees.geometry = g; }
      }
      if (nearAt.dirty || Math.hypot(x - nearAt.x, z - nearAt.z) > 6) refreshNear(x, z);
      if (farDirty) refreshFar();
    },
    /** are the squares round this point in place (a scene waits for them behind its fade) */
    settled(x, z, reach = 1) {
      const ci = Math.floor(x / T), cj = Math.floor(z / T);
      for (let di = -reach; di <= reach; di++) for (let dj = -reach; dj <= reach; dj++) { const key = (ci + di) + '_' + (cj + dj); if (have.has(key) && (!tiles.has(key) || (tiles.get(key).state !== 'live' && tiles.get(key).state !== 'failed'))) return false; }
      return true;
    },
    /** how many squares are kept round the walker: one from a window, two in the street */
    setKeep(k) { KEEP = k; },
    get keep() { return KEEP; },
    floor,
    setNight(v) { night = v; M.facade.emissiveIntensity = v ? 0.55 : 0; M.far.emissiveIntensity = v ? 0.6 : 0; for (const t of tiles.values()) if (t.glow) t.glow.visible = v; },
    setYear(y) { if (y === year && tower.children.length) return; year = y; buildTower(); },
    stats: () => ({ ...st, msAvg: st.built ? +(st.msSum / st.built).toFixed(1) : 0, waiting: ready.length, held: tiles.size, mb: +(st.bytes / 1048576).toFixed(1), worker: !!worker, near: nearAt.n }),
    textures: [sheet, sheetLit, ground],
  };
}
