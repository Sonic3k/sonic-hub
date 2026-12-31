/* Trees, palms, shrubs and hedges, built the way real-time worlds build them (claude/chuan-dung-the-gioi-3d.md, "Cây
   cối"). What a plant is here:
     · a crown is not a ball. It is a dark opaque core with CARDS round it: flat pieces that carry a picture of a spray
       of leaves, cut out by the picture's alpha (alpha test; where the screen is multisampled, alpha to coverage) — so
       the crown's outline is leaves and there are gaps to see through;
     · the cards are lit as one rounded mass, not card by card: their normals are the crown's dome's; they are darker
       inside and underneath (occlusion painted on the vertices); a little light comes through the leaves (an emissive
       share of their own colour);
     · one sheet of pictures (an atlas) for every plant, drawn here on a canvas — no photograph is used. Its smaller
       copies (mip levels) are made here too, cell by cell, so that no cell bleeds into its neighbour and a spray keeps
       its cover (the share of it that passes the alpha test) when it is seen from far, instead of thinning out;
     · everything sways a little in the wind (in the vertex shader, by each vertex's `sway`; plantTime is the clock);
     · a kind is a shape and a tint: an Indian laurel fig (a dense dome wider than tall on a short grey trunk), a
       round-headed street tree, a gum (tall, open, its leaves hanging in clumps), a Mexican fan palm.
   One material for all of it — plantMaterial() — so that a place's plants are one draw call, or one per kind where
   they are instanced. */
import * as THREE from 'three';
import { rng } from './tex.js';

/** the wind's clock, in seconds: whoever animates the scene sets its value */
export const plantTime = { value: 0 };

/* ── the atlas: 4 × 2 cells of 512 px (a spray a metre or two across is still leaves from a few steps away) ── */
const CELL = 512, PX = CELL / 256, COLS = 4, ROWS = 2, LEVELS = 7, CUT = 0.5;
const CELLS = { fig: 0, round: 1, gum: 2, frond: 3, ring: 4, mass: 5, bark: 6, dead: 7 }, SPRAYS = ['fig', 'round', 'gum', 'frond', 'dead'];
/** where (u, v) of a cell is on the sheet (v up); inset: pixels kept clear of the cell's edge */
const uvOf = (cell, u, v, inset = 0) => { const k = CELLS[cell], m = inset / CELL; return [((k % COLS) + m + u * (1 - 2 * m)) / COLS, (((k / COLS) | 0) + m + (1 - v) * (1 - 2 * m)) / ROWS]; };

function drawAtlas() {
  const W = CELL * COLS, H = CELL * ROWS, mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c.getContext('2d', { willReadFrequently: true }); };
  const gc = mk(), gm = mk(), R = rng(11);                                          // the colours (nowhere empty: no dark fringe round a leaf), and what is leaf (white) or air
  gm.fillStyle = '#000'; gm.fillRect(0, 0, W, H);
  const origin = name => [(CELLS[name] % COLS) * CELL, ((CELLS[name] / COLS) | 0) * CELL];
  /* the pictures are near white (each plant's tint is on its vertices): l how light, warm −1…1 towards blue or yellow */
  const tone = (l, warm = 0) => { const v = 255 * l; return `rgb(${Math.round(Math.max(0, Math.min(255, v + warm * 12)))},${Math.round(Math.min(255, v + 5))},${Math.round(Math.max(0, Math.min(255, v - 16 - warm * 14)))})`; };
  const grey = (l, k = 1) => { const v = Math.round(255 * l); return `rgba(${v},${v},${v},${k})`; };   // (bark is tinted too, and has no green of its own)
  const both = draw => { draw(gc, false); draw(gm, true); };
  const leaf = (x, y, len, wid, ang, fill) => both((g, mask) => {
    g.save(); g.translate(x, y); g.rotate(ang); g.fillStyle = mask ? '#fff' : fill;
    g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(len * 0.3, -wid, len * 0.8, -wid * 0.7, len, 0); g.bezierCurveTo(len * 0.8, wid * 0.7, len * 0.3, wid, 0, 0); g.fill(); g.restore();
  });
  /* a spray of leaves: a few clumps, the leaves at the back dark and the ones in front light */
  const spray = (name, o) => {
    const [x0, y0] = origin(name); gc.fillStyle = tone(0.5); gc.fillRect(x0, y0, CELL, CELL);
    const subs = []; for (let i = 0; i < o.subs; i++) subs.push([x0 + CELL * (0.5 + (R() - 0.5) * o.spread), y0 + CELL * (0.5 + (R() - 0.5) * o.spread), CELL * (o.r0 + R() * o.r1)]);
    for (let layer = 0; layer < 3; layer++) {
      const n = (o.n * [0.5, 0.32, 0.18][layer]) | 0, lum = [0.42, 0.68, 0.94][layer];
      for (let i = 0; i < n; i++) {
        const s = subs[(R() * subs.length) | 0], a = R() * 6.2832, d = Math.sqrt(R()) * s[2] * [1, 0.9, 0.78][layer];
        const ang = o.droop != null ? Math.PI / 2 + (R() - 0.5) * o.droop : R() * 6.2832, L = o.len * PX * (0.7 + R() * 0.6);
        leaf(s[0] + Math.cos(a) * d - Math.cos(ang) * L / 2, s[1] + Math.sin(a) * d - Math.sin(ang) * L / 2, L, o.wid * PX * (0.7 + R() * 0.6), ang, tone(lum * (0.86 + R() * 0.2), R() - 0.5));
      }
    }
  };
  spray('fig', { subs: 7, spread: 0.34, r0: 0.2, r1: 0.1, n: 2600, len: 11.5, wid: 4.4 });
  spray('round', { subs: 6, spread: 0.32, r0: 0.2, r1: 0.1, n: 1000, len: 19, wid: 7 });
  spray('gum', { subs: 6, spread: 0.28, r0: 0.18, r1: 0.1, n: 1000, len: 30, wid: 4.2, droop: 1.2 });
  /* a fan palm's leaf: a stalk from the cell's foot, the fan's blades from its root */
  const fan = (name, o) => {
    const [x0, y0] = origin(name), cx = x0 + CELL / 2, cy = y0 + CELL * 0.56; gc.fillStyle = tone(o.base, o.warm); gc.fillRect(x0, y0, CELL, CELL);
    both((g, mask) => { g.strokeStyle = mask ? '#fff' : tone(o.base + 0.12, 1); g.lineWidth = 7 * PX; g.lineCap = 'round'; g.beginPath(); g.moveTo(cx, y0 + CELL - 4 * PX); g.lineTo(cx, cy); g.stroke(); });
    for (let i = 0; i < 46; i++) {
      const t = i / 45 - 0.5, a = -Math.PI / 2 + t * o.arc + (R() - 0.5) * 0.05, len = CELL * (0.39 + 0.06 * Math.cos(t * 3) + (R() - 0.5) * o.rag), w = 7.5 * PX;
      const ex = Math.cos(a), ey = Math.sin(a), px = -ey, py = ex, sag = o.sag ? len * 0.24 * Math.abs(t) : 0, fill = tone(o.base + (R() - 0.3) * 0.34, o.warm + R() - 0.5);
      both((g, mask) => {
        g.fillStyle = mask ? '#fff' : fill; g.beginPath(); g.moveTo(cx + px * 1.6 * PX, cy + py * 1.6 * PX);
        g.lineTo(cx + ex * len * 0.6 + px * w / 2, cy + ey * len * 0.6 + py * w / 2 + sag * 0.4); g.lineTo(cx + ex * len, cy + ey * len + sag);
        g.lineTo(cx + ex * len * 0.6 - px * w / 2, cy + ey * len * 0.6 - py * w / 2 + sag * 0.4); g.lineTo(cx - px * 1.6 * PX, cy - py * 1.6 * PX); g.fill();
      });
    }
  };
  fan('frond', { arc: 3.5, rag: 0.05, base: 0.72, warm: 0 });
  fan('dead', { arc: 2.7, rag: 0.15, base: 0.6, warm: 1, sag: true });
  /* the cells with no air in them: a mass of leaves (a crown's core, a hedge's face), bark, a palm's ringed trunk */
  const solid = (name, draw) => { const [x0, y0] = origin(name); gm.fillStyle = '#fff'; gm.fillRect(x0, y0, CELL, CELL); gc.save(); gc.beginPath(); gc.rect(x0, y0, CELL, CELL); gc.clip(); draw(x0, y0); gc.restore(); };
  solid('mass', (x0, y0) => {
    gc.fillStyle = tone(0.3); gc.fillRect(x0, y0, CELL, CELL);
    for (let i = 0; i < 1500; i++) { const l = i < 800 ? 0.42 : i < 1250 ? 0.64 : 0.9, ang = R() * 6.2832; gc.save(); gc.translate(x0 + R() * CELL, y0 + R() * CELL); gc.rotate(ang); gc.fillStyle = tone(l * (0.85 + R() * 0.22), R() - 0.5); gc.beginPath(); gc.ellipse(0, 0, (7 + R() * 5) * PX, (2.6 + R() * 2) * PX, 0, 0, 7); gc.fill(); gc.restore(); }
  });
  solid('bark', (x0, y0) => {
    gc.fillStyle = grey(0.78); gc.fillRect(x0, y0, CELL, CELL);
    for (let i = 0; i < 230; i++) { const x = x0 + R() * CELL, y = y0 + R() * CELL, len = (20 + R() * 90) * PX; gc.strokeStyle = R() < 0.6 ? `rgba(40,30,20,${0.1 + R() * 0.22})` : `rgba(255,250,235,${0.08 + R() * 0.16})`; gc.lineWidth = (1 + R() * 2.2) * PX; gc.beginPath(); gc.moveTo(x, y); gc.lineTo(x + (R() - 0.5) * 5 * PX, y + len); gc.stroke(); }
  });
  solid('ring', (x0, y0) => {
    gc.fillStyle = grey(0.8); gc.fillRect(x0, y0, CELL, CELL);
    for (let y = 6 * PX; y < CELL; y += 21 * PX) { gc.fillStyle = 'rgba(45,32,20,0.42)'; gc.fillRect(x0, y0 + y + (R() - 0.5) * 3 * PX, CELL, 3.5 * PX); gc.fillStyle = 'rgba(255,245,225,0.2)'; gc.fillRect(x0, y0 + y + 4 * PX, CELL, 2.5 * PX); }
    for (let i = 0; i < 300; i++) { gc.strokeStyle = `rgba(50,36,22,${0.07 + R() * 0.16})`; gc.lineWidth = PX; const x = x0 + R() * CELL, y = y0 + R() * CELL; gc.beginPath(); gc.moveTo(x, y); gc.lineTo(x + (R() - 0.5) * 3 * PX, y + (6 + R() * 12) * PX); gc.stroke(); }
  });
  const c = gc.getImageData(0, 0, W, H).data, m = gm.getImageData(0, 0, W, H).data, out = new Uint8Array(W * H * 4);
  for (let i = 0; i < W * H * 4; i += 4) { out[i] = c[i]; out[i + 1] = c[i + 1]; out[i + 2] = c[i + 2]; out[i + 3] = m[i]; }
  return { data: out, width: W, height: H };
}

/* The smaller copies. Each texel of a level is the mean of the four under it (their colours weighted by how much leaf
   each is; a box of four never straddles two cells). Then, in every cell that has air in it, the alpha is scaled until
   as much of the cell passes the cut as does in the full picture: the spray keeps its cover. */
const cover = (d, w, cs, k, scale = 1, cols = COLS) => { const x0 = (k % cols) * cs, y0 = ((k / cols) | 0) * cs; let n = 0; for (let y = 0; y < cs; y++) for (let x = 0; x < cs; x++) if (d[((y0 + y) * w + x0 + x) * 4 + 3] * scale >= CUT * 255) n++; return n / (cs * cs); };
function mipChain(top, airy = SPRAYS.map(name => CELLS[name]), cols = COLS, cell = CELL) {
  const chain = [top];
  const want = airy.map(k => cover(top.data, top.width, cell, k, 1, cols));
  let src = top.data, w = top.width, h = top.height, cs = cell;
  for (let l = 1; l < LEVELS - (cell < CELL ? 1 : 0); l++) {
    const nw = w >> 1, nh = h >> 1, dst = new Uint8Array(nw * nh * 4);
    for (let y = 0; y < nh; y++) for (let x = 0; x < nw; x++) {
      let r = 0, g = 0, b = 0, a = 0, ws = 0;
      for (let k = 0; k < 4; k++) { const i = ((2 * y + (k >> 1)) * w + 2 * x + (k & 1)) * 4, wt = src[i + 3] + 1; r += src[i] * wt; g += src[i + 1] * wt; b += src[i + 2] * wt; a += src[i + 3]; ws += wt; }
      const o = (y * nw + x) * 4; dst[o] = r / ws; dst[o + 1] = g / ws; dst[o + 2] = b / ws; dst[o + 3] = a / 4;
    }
    cs >>= 1;
    airy.forEach((k, j) => {
      let lo = 0.4, hi = 8;
      for (let it = 0; it < 14; it++) { const mid = (lo + hi) / 2; if (cover(dst, nw, cs, k, mid, cols) < want[j]) lo = mid; else hi = mid; }
      const s = (lo + hi) / 2, x0 = (k % cols) * cs, y0 = ((k / cols) | 0) * cs;
      for (let y = 0; y < cs; y++) for (let x = 0; x < cs; x++) { const i = ((y0 + y) * nw + x0 + x) * 4 + 3; dst[i] = Math.min(255, dst[i] * s); }
    });
    chain.push({ data: dst, width: nw, height: nh }); src = dst; w = nw; h = nh;
  }
  return chain;
}

let sheet = null, material = null;
export function plantAtlas() {
  if (sheet) return sheet;
  return (sheet = sheetOf(mipChain(drawAtlas())));
}
function sheetOf(chain) {
  const t = new THREE.DataTexture(chain[0].data, chain[0].width, chain[0].height, THREE.RGBAFormat, THREE.UnsignedByteType);
  t.mipmaps = chain; t.generateMipmaps = false; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter;
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.needsUpdate = true;
  return t;
}
/** how much of each spray passes the cut at each of the sheet's levels (for the checks: it must hold from far) */
export function plantCover() { const chain = plantAtlas().mipmaps; return Object.fromEntries(SPRAYS.map(name => [name, chain.map((m, l) => +cover(m.data, m.width, CELL >> l, CELLS[name]).toFixed(3))])); }
/** the one material every plant wears */
export function plantMaterial() { return material || (material = leavesOf(plantAtlas())); }
/** a material of cards cut out by a sheet's alpha and lit as one crown. through: what light comes through them; back: how the crown's far side looks (its light × this) */
/** (in a drawn look, engine/look.js, leaves are as green as one draws them: k times as far from grey as a photograph has them) */
export const DRAWN = k => `\n#ifdef TOON\n\tdiffuseColor.rgb = max( mix( vec3( dot( diffuseColor.rgb, vec3( 0.2126, 0.7152, 0.0722 ) ) ), diffuseColor.rgb, ${k.toFixed(2)} ), 0.0 );\n#endif`;
function leavesOf(map, o = {}) {
  const material = new THREE.MeshStandardMaterial({ map, vertexColors: true, alphaTest: CUT, alphaToCoverage: true, side: THREE.DoubleSide, roughness: 0.86, emissive: o.through || '#e6ecc0', emissiveIntensity: o.glow ?? 0.1 }), back = (o.back || [0.4, 0.5, 0.27]).map(v => v.toFixed(3)).join(', ');
  material.onBeforeCompile = s => {
    s.uniforms.uPlantTime = plantTime;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float sway;\nuniform float uPlantTime;')
      // (a far tree is one shape for every kind, tinted by its leaves (TREE_FAR): its trunk — sway −1 — takes how light that tint is, not its hue: a gum's stood violet)
      .replace('#include <color_vertex>', `#include <color_vertex>
	#if defined( USE_COLOR ) && defined( USE_INSTANCING_COLOR )
		if ( sway < -0.5 ) vColor.xyz = color.xyz * clamp( dot( instanceColor.xyz, vec3( 0.3333 ) ), 0.5, 2.2 );
	#endif`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
	#ifdef USE_INSTANCING
		float plantPhase = instanceMatrix[3].x * 0.31 + instanceMatrix[3].z * 0.17 + position.y * 0.9;
	#else
		float plantPhase = position.x * 0.31 + position.z * 0.17 + position.y * 0.5;
	#endif
	transformed.xz += max( sway, 0.0 ) * ( vec2( sin( uPlantTime * 1.1 + plantPhase ), cos( uPlantTime * 0.83 + plantPhase * 1.3 ) ) * 0.035 + sin( uPlantTime * 2.7 + plantPhase * 2.1 + position.x * 3.0 ) * 0.012 );`);
    s.fragmentShader = s.fragmentShader
      // both sides of a card are lit by the crown's dome. And the leaves on the crown's far side — the dome there turns
      // away from the eye — are seen through the crown: what comes through is less, and yellower (with no lump inside to
      // hide them they would stand round a tree as a pale rim against the sun)
      .replace('#include <normal_fragment_begin>', 'float faceDirection = 1.0;\n\tvec3 normal = normalize( vNormal );\n\tvec3 nonPerturbedNormal = normal;\n\tdiffuseColor.rgb *= mix( vec3( 1.0 ), vec3( ' + back + ' ), smoothstep( 0.2, -0.6, dot( normal, normalize( vViewPosition ) ) ) );' + (o.drawn ? DRAWN(o.drawn) : ''))
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n\ttotalEmissiveRadiance *= diffuseColor.rgb;')   // the light that comes through a leaf has the leaf's colour
      // no mirror of the sky in the leaves: a card whose dome normal turns from the eye is "seen at a glancing angle" to
      // the shader, and would wear the sky's sheen — pale grey sprays at the back of every crown, against the light
      .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n\treflectedLight.indirectSpecular = vec3( 0.0 );\n\treflectedLight.directSpecular *= 0.3;');
  };
  material.userData.plants = true; material.customProgramCacheKey = () => 'leaves ' + back + (o.drawn || '');
  return material;
}

/* ── flowers: a jacaranda's, two pictures of its heads side by side (each a few loose clumps of small bells on thin dark twigs), and one of bells fallen on the ground ── */
let bells = null, bellsMat = null;
function drawBells() {
  const N = 3, W = CELL * 4, H = CELL, mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c.getContext('2d', { willReadFrequently: true }); }, gc = mk(), gm = mk(), R = rng(29);
  gm.fillStyle = '#000'; gm.fillRect(0, 0, W, H); gc.fillStyle = 'rgb(150,150,158)'; gc.fillRect(0, 0, W, H);
  const both = draw => { draw(gc, false); draw(gm, true); }, tone = (l, w) => `rgb(${Math.round(255 * Math.min(1, l * (1 + 0.1 * w)))},${Math.round(255 * Math.min(1, l * 0.97))},${Math.round(255 * Math.min(1, l * (1 - 0.05 * w)))})`;
  /** a bell seen from the side or from its mouth: a tube that opens to a rim of lobes, its throat paler */
  const bell = (x, y, s, a, l, w) => both((g, mask) => {
    g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = mask ? '#fff' : tone(l * 0.86, w); g.beginPath(); g.moveTo(-s * 0.95, -s * 0.14); g.quadraticCurveTo(-s * 0.2, -s * 0.34, s * 0.35, -s * 0.42); g.lineTo(s * 0.35, s * 0.42); g.quadraticCurveTo(-s * 0.2, s * 0.34, -s * 0.95, s * 0.14); g.fill();
    g.fillStyle = mask ? '#fff' : tone(l, w); for (let k = 0; k < 5; k++) { const b = k / 5 * 6.2832; g.beginPath(); g.ellipse(s * 0.42 + Math.cos(b) * s * 0.17, Math.sin(b) * s * 0.36, s * 0.26, s * 0.24, 0, 0, 7); g.fill(); }
    if (!mask) { g.fillStyle = tone(Math.min(1, l * 1.22), w); g.beginPath(); g.ellipse(s * 0.44, 0, s * 0.13, s * 0.2, 0, 0, 7); g.fill(); } g.restore(); });
  for (let c = 0; c < N; c++) {
    const x0 = c * CELL, heads = []; const n = 9 + c * 2; for (let i = 0; i < n; i++) { const a = i * 2.39996 + R() * 0.8, d = CELL * 0.36 * Math.sqrt((i + 0.4) / n); heads.push([x0 + CELL / 2 + Math.cos(a) * d, CELL / 2 + Math.sin(a) * d * 0.94, CELL * (0.075 + R() * 0.045)]); }
    both((g, mask) => { g.strokeStyle = mask ? '#fff' : 'rgb(92,80,84)'; g.lineCap = 'round'; for (const [x, y] of heads) { g.lineWidth = 2.6 * PX; g.beginPath(); g.moveTo(x0 + CELL / 2, CELL / 2 + CELL * 0.1); g.quadraticCurveTo((x0 + CELL / 2 + x) / 2 + (x - x0 - CELL / 2) * 0.1, (CELL / 2 + y) / 2 + 14 * PX, x, y); g.stroke(); } });
    for (let layer = 0; layer < 3; layer++) for (const [x, y, r] of heads) for (let i = 0, m = [17, 13, 9][layer]; i < m; i++) { const a = R() * 6.2832, d = r * Math.sqrt(R()) * [1.15, 0.95, 0.75][layer]; bell(x + Math.cos(a) * d, y + Math.sin(a) * d - layer * 1.5 * PX, (6.2 + R() * 2.6) * PX, R() * 6.2832, [0.5, 0.74, 0.96][layer] * (0.88 + R() * 0.2), R() * 2 - 1); }
  }
  for (let i = 0; i < 230; i++) bell(N * CELL + 12 + R() * (CELL - 24), 12 + R() * (CELL - 24), (3.6 + R() * 2.2) * PX, R() * 6.2832, 0.72 + R() * 0.3, R() * 2 - 1);   // on the ground: strewn, one by one
  const c = gc.getImageData(0, 0, W, H).data, m = gm.getImageData(0, 0, W, H).data, out = new Uint8Array(W * H * 4);
  for (let i = 0; i < W * H * 4; i += 4) { out[i] = c[i]; out[i + 1] = c[i + 1]; out[i + 2] = c[i + 2]; out[i + 3] = m[i]; }
  return { data: out, width: W, height: H };
}
export const bellSheet = () => bells || (bells = sheetOf(mipChain(drawBells(), [0, 1, 2, 3], 4)));
export const bellMaterial = () => bellsMat || (bellsMat = leavesOf(bellSheet(), { through: '#d9ccff', glow: 0.16, back: [0.62, 0.55, 0.66] }));

/* ── an olive's leaves: four sprigs side by side, each a thin twig that parts, small narrow leaves in pairs along it, grey-green above and silver beneath — more air than leaf ── */
let olives = null, olivesMat = null;
function drawOlives() {
  const S = 256, N = 4, W = S * N, H = S, mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c.getContext('2d', { willReadFrequently: true }); }, gc = mk(), gm = mk(), R = rng(43);
  gm.fillStyle = '#000'; gm.fillRect(0, 0, W, H); gc.fillStyle = 'rgb(170,176,158)'; gc.fillRect(0, 0, W, H);
  const both = draw => { draw(gc, false); draw(gm, true); };
  const leaf = (x, y, a, l, w) => { const under = R() < 0.3, v = under ? 0.92 + R() * 0.08 : 0.6 + R() * 0.24; both((g, mask) => { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = mask ? '#fff' : under ? `rgb(${238 * v | 0},${246 * v | 0},${232 * v | 0})` : `rgb(${240 * v | 0},${252 * v | 0},${220 * v | 0})`; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(l * 0.45, -w, l, 0); g.quadraticCurveTo(l * 0.45, w, 0, 0); g.fill(); g.restore(); }); };
  for (let c = 0; c < N; c++) {
    const x0 = c * S, keep = (x, m = 5) => Math.min(x0 + S - m, Math.max(x0 + m, x));
    const twig = (x, y, a, len, wd, depth) => {
      const n = Math.max(3, Math.round(len / 7)), P = [[x, y]]; let b = a; for (let i = 0; i < n; i++) { b += (R() - 0.5) * 0.24 + (depth ? 0.02 : 0); x = keep(x + Math.cos(b) * len / n); y = Math.min(S - 5, Math.max(5, y + Math.sin(b) * len / n)); P.push([x, y, b]); }
      both((g, mask) => { g.strokeStyle = mask ? '#fff' : 'rgb(118,104,88)'; g.lineWidth = wd; g.lineCap = 'round'; g.beginPath(); P.forEach((p, i) => (i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.stroke(); });
      for (let i = 1; i < P.length; i++) { const [px, py, pb] = P[i], t = i / n; if (depth < 1 && i > 1 && i % 3 === 0 && i < n - 1) for (const s of [-1, 1]) if (R() < 0.86) twig(px, py, pb + s * (0.62 + R() * 0.5), len * (0.52 - 0.26 * t) * (0.8 + R() * 0.4), 1.3, depth + 1); for (const s of [-1, 1]) if (R() < 0.94) leaf(px, py, pb + s * (0.55 + R() * 0.5), 15 + R() * 9, 2.5 + R() * 1.3); }
      const e = P[P.length - 1]; leaf(e[0], e[1], e[2] ?? b, 18, 3);
    };
    twig(x0 + S * (0.42 + R() * 0.16), S - 6, -Math.PI / 2 + (R() - 0.5) * 0.3, S * 0.84, 2.4, 0); twig(x0 + S * 0.5, S * 0.8, -Math.PI / 2 - 0.75, S * 0.5, 1.6, 0.5); twig(x0 + S * 0.5, S * 0.78, -Math.PI / 2 + 0.75, S * 0.5, 1.6, 0.5);
  }
  const c = gc.getImageData(0, 0, W, H).data, m = gm.getImageData(0, 0, W, H).data, out = new Uint8Array(W * H * 4);
  for (let i = 0; i < W * H * 4; i += 4) { out[i] = c[i]; out[i + 1] = c[i + 1]; out[i + 2] = c[i + 2]; out[i + 3] = m[i]; }
  return { data: out, width: W, height: H };
}
export const oliveSheet = () => olives || (olives = sheetOf(mipChain(drawOlives(), [0, 1, 2, 3], 4, 256)));
export const oliveMaterial = () => olivesMat || (olivesMat = leavesOf(oliveSheet(), { through: '#e4e8cc', glow: 0.1, back: [0.5, 0.56, 0.4] }));

/* ── a date palm's: one feather leaf whole, its foot below (a pale rib, narrow stiff leaflets to both sides of it, turned towards the tip); and the skin of its trunk, the feet of old leaves one diamond over the next ── */
let dates = null, datesMat = null;
function drawDates() {
  const S = CELL, W = S * 2, H = S, mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c.getContext('2d', { willReadFrequently: true }); }, gc = mk(), gm = mk(), R = rng(61);
  gm.fillStyle = '#000'; gm.fillRect(0, 0, W, H); gc.fillStyle = 'rgb(176,184,160)'; gc.fillRect(0, 0, W, H);
  const both = draw => { draw(gc, false); draw(gm, true); }, N = 66, X = S / 2;
  for (const back of [1, 0]) for (const side of [-1, 1]) for (let i = 0; i < N; i++) {
    const t = (i + 0.5 * back + R() * 0.3) / N, y = S - 8 - t * (S - 40), len = S * 0.485 * Math.min(1, (t + 0.05) / 0.24) * (1 - 0.66 * Math.max(0, (t - 0.5) / 0.5) ** 1.5) * (0.9 + R() * 0.14), a = (74 - 50 * t + (R() - 0.5) * 9) * Math.PI / 180, dx = side * Math.sin(a), dy = -Math.cos(a), w = (back ? 5.4 : 6.2) * (0.8 + R() * 0.3);
    const l = (back ? 0.6 : 0.86) * (0.86 + R() * 0.22), ex = X + dx * len, ey = Math.max(3, y + dy * len), nx = -dy * w / 2, ny = dx * w / 2, mx = X + dx * len * 0.42, my = y + dy * len * 0.42;
    both((g, mask) => { g.fillStyle = mask ? '#fff' : `rgb(${246 * l | 0},${252 * l | 0},${228 * l | 0})`; g.beginPath(); g.moveTo(X - nx * 0.5, y - ny * 0.5); g.lineTo(mx - nx, my - ny); g.lineTo(ex, ey); g.lineTo(mx + nx, my + ny); g.lineTo(X + nx * 0.5, y + ny * 0.5); g.fill(); });
  }
  both((g, mask) => { g.fillStyle = mask ? '#fff' : 'rgb(236,226,176)'; g.beginPath(); g.moveTo(X - 6, S - 2); g.lineTo(X - 1.2, 20); g.lineTo(X + 1.2, 20); g.lineTo(X + 6, S - 2); g.fill(); });
  gm.fillStyle = '#fff'; gm.fillRect(S, 0, S, S); gc.fillStyle = 'rgb(132,120,104)'; gc.fillRect(S, 0, S, S);
  const C = 8, Q = 11, dw = S / C, dh = S / Q; gc.save(); gc.beginPath(); gc.rect(S, 0, S, S); gc.clip();
  for (let r = Q + 1; r >= -1; r--) for (let c = -1; c <= C; c++) {
    const x = S + (c + (((r % 2) + 2) % 2) / 2 + 0.5) * dw, y = r * dh, l = 0.7 + (((c + C) % C) * 7 + r * 5) % 9 / 9 * 0.26;                          // (each a cut foot: pale at its rim, its lower half in the shade of the next)
    gc.fillStyle = `rgb(${226 * l | 0},${212 * l | 0},${194 * l | 0})`; gc.beginPath(); gc.moveTo(x - dw * 0.47, y); gc.quadraticCurveTo(x - dw * 0.2, y - dh * 0.72, x, y - dh * 0.86); gc.quadraticCurveTo(x + dw * 0.2, y - dh * 0.72, x + dw * 0.47, y); gc.quadraticCurveTo(x + dw * 0.18, y + dh * 0.5, x, y + dh * 0.72); gc.quadraticCurveTo(x - dw * 0.18, y + dh * 0.5, x - dw * 0.47, y); gc.fill();
    gc.fillStyle = 'rgba(52,42,32,0.34)'; gc.beginPath(); gc.moveTo(x - dw * 0.4, y + dh * 0.04); gc.quadraticCurveTo(x, y + dh * 0.34, x + dw * 0.4, y + dh * 0.04); gc.quadraticCurveTo(x + dw * 0.16, y + dh * 0.5, x, y + dh * 0.7); gc.quadraticCurveTo(x - dw * 0.16, y + dh * 0.5, x - dw * 0.4, y + dh * 0.04); gc.fill();
  }
  gc.restore();
  const c = gc.getImageData(0, 0, W, H).data, m = gm.getImageData(0, 0, W, H).data, out = new Uint8Array(W * H * 4);
  for (let i = 0; i < W * H * 4; i += 4) { out[i] = c[i]; out[i + 1] = c[i + 1]; out[i + 2] = c[i + 2]; out[i + 3] = m[i]; }
  return { data: out, width: W, height: H };
}
export const dateSheet = () => dates || (dates = sheetOf(mipChain(drawDates(), [0], 2)));
export const dateMaterial = () => datesMat || (datesMat = leavesOf(dateSheet(), { through: '#e6ecc4', glow: 0.1, back: [0.5, 0.57, 0.36] }));

/* ── building: vertices with a colour and a sway each ── */
const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], mul = (a, k) => [a[0] * k, a[1] * k, a[2] * k];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const unit = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
/** a colour as the vertices keep it */
export const lin = hex => { const c = new THREE.Color(hex); return [c.r, c.g, c.b]; };

function Acc() {
  const pos = [], nor = [], uv = [], col = [], sw = [], idx = [];
  return {
    v(p, n, t, c, s) { pos.push(p[0], p[1], p[2]); nor.push(n[0], n[1], n[2]); uv.push(t[0], t[1]); col.push(c[0], c[1], c[2]); sw.push(s); return pos.length / 3 - 1; },
    quad(a, b, c, d) { idx.push(a, b, c, a, c, d); }, tri(a, b, c) { idx.push(a, b, c); },
    /** a round limb from p0 to p1 */
    tube(p0, p1, r0, r1, seg, cell, c0, c1, s0, s1) {
      const d = unit(sub(p1, p0)), u = unit(cross(d, Math.abs(d[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0])), w = cross(d, u), ring = [];
      for (const [p, r, c, s, v] of [[p0, r0, c0, s0, 0], [p1, r1, c1, s1, 1]]) for (let i = 0; i <= seg; i++) { const a = i / seg * 6.2832, n = add(mul(u, Math.cos(a)), mul(w, Math.sin(a))); ring.push(this.v(add(p, mul(n, r)), n, uvOf(cell, i / seg, v, 2), c, s)); }
      for (let i = 0; i < seg; i++) this.quad(ring[i], ring[i + 1], ring[seg + 2 + i], ring[seg + 1 + i]);
    },
    /** a limb through many points, its skin unbroken at the joints (one ring of corners at each) */
    pipe(P, rad, seg, cell, colour, sway) {
      let u = null, was = null, run = 0; const m = P.length;
      for (let k = 0; k < m; k++) {
        const d = unit(sub(P[Math.min(m - 1, k + 1)], P[Math.max(0, k - 1)])); if (!u) u = unit(cross(d, Math.abs(d[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0])); u = unit(sub(u, mul(d, u[0] * d[0] + u[1] * d[1] + u[2] * d[2]))); const w = cross(d, u), ring = []; if (k) run += Math.hypot(...sub(P[k], P[k - 1]));
        for (let i = 0; i <= seg; i++) { const a = i / seg * 6.2832, n = add(mul(u, Math.cos(a)), mul(w, Math.sin(a))); ring.push(this.v(add(P[k], mul(n, rad(k / (m - 1)))), n, uvOf(cell, i / seg, 0.06 + 0.88 * (k % 2), 6), colour(k / (m - 1)), sway(P[k]))); }
        if (was) for (let i = 0; i < seg; i++) this.quad(was[i], was[i + 1], ring[i + 1], ring[i]);
        was = ring;
      }
    },
    /** a lump of leaves with no air in it: an ellipsoid a little out of true. flat: nothing of it hangs below that height */
    blob(C, R, detail, colour, s, seed, flat = null) {
      const g = new THREE.IcosahedronGeometry(1, detail), p = g.attributes.position;
      for (let i = 0; i < p.count; i += 3) {
        const ids = [];
        for (let k = 0; k < 3; k++) {
          const v = [p.getX(i + k), p.getY(i + k), p.getZ(i + k)], f = 1 + 0.17 * Math.sin(v[0] * 7.3 + seed) * Math.cos(v[1] * 5.1 + seed * 1.7) + 0.1 * Math.sin(v[2] * 6.7 + seed * 0.3);
          const q = [C[0] + v[0] * R[0] * f, C[1] + v[1] * R[1] * f, C[2] + v[2] * R[2] * f]; if (flat != null && q[1] < flat) q[1] = flat + (q[1] - flat) * 0.12;
          ids.push(this.v(q, unit([v[0] / R[0], v[1] / R[1] + 0.3 / R[1], v[2] / R[2]]), uvOf('mass', 0.5 + v[0] * 0.42 + v[2] * 0.05, 0.5 + v[1] * 0.42 + v[2] * 0.05, 3), colour(q, v), s));
        }
        this.tri(ids[0], ids[1], ids[2]);
      }
      g.dispose();
    },
    /** a card: centre c, half-sizes hw × hh along ex and ey; colour, normal and sway asked of each corner */
    card(c, ex, ey, hw, hh, cell, flip, colour, normal, sway) {
      const ids = [], uvAt = typeof cell === 'number' ? (u, v) => [(cell + u) / 4, 1 - v] : (u, v) => uvOf(cell, u, v);   // (a number: a cell of the bells' sheet)
      for (const [i, j] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const p = add(c, add(mul(ex, hw * i), mul(ey, hh * j))); ids.push(this.v(p, normal(p), uvAt(flip ? (1 - i) / 2 : (i + 1) / 2, (j + 1) / 2), colour(p, j), sway(p))); }
      this.quad(ids[0], ids[1], ids[2], ids[3]);
    },
    geometry() {
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
      g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('sway', new THREE.Float32BufferAttribute(sw, 1)); g.setIndex(idx); return g;
    },
    get triangles() { return idx.length / 3; },
  };
}

/* ── the kinds ── */
const TINT = { pollard: lin('#6a8f44'), weeping: lin('#8fae5c'), glossy: lin('#3d5f30'), pine: lin('#46593a'), umbrella: lin('#46613a'), lollipop: lin('#55803a'), queen: lin('#7a9a48'), upright: lin('#5f8a3e'), cypress: lin('#3d5a2f'), flowering: lin('#5a2630'), fig: lin('#4f7433'), round: lin('#6d9247'), gum: lin('#8b9f7a'), frond: lin('#74953f'), dead: lin('#a08c64'), shrub: lin('#5d853b'), hedge: lin('#4c7334') };
const BARK = { glossy: lin('#b4aea4'), pine: lin('#765440'), queen: lin('#a7a39b'), fig: lin('#98959b'), round: lin('#7f6f64'), gum: lin('#c4bdb4'), palm: lin('#84735d') };

/** a tree with one crown: a trunk, limbs into the leaves, and leaves all the way in — sprays on the crown's skin, sprays
    in its shade behind them (fewer, bigger, darker), under a fig a ceiling of them. Nothing solid stands inside: a lump
    there shows through the leaves as a green ball (it did, in the first build), and a crown is not built so — between
    the leaves one sees more leaves, the limbs, and here and there the sky.
    o: h the crown's top · r its radius · rv its half height · flat: an underside cut level (a fig's ceiling) · cards, half
       (a card's half-size) · limbs · trunk (its radius at the foot) · tint, bark · cell · sway (metres a unit of sway is) */
function broadleaf(A, o) {
  const R = rng(o.seed), C = [0, o.h - o.rv, 0], under = C[1] - o.rv * (o.flat ? 0.5 : 0.82), th = under * (o.flat ? 0.5 : 0.85), K = o.sway;
  const q = p => [(p[0] - C[0]) / o.r, (p[1] - C[1]) / o.rv, (p[2] - C[2]) / o.r];
  const shade = p => { const v = q(p), out = Math.hypot(v[0], v[1], v[2]); return 0.36 + 0.64 * clamp(0.22 + 0.5 * out + 0.32 * v[1]); };   // dark inside and underneath
  const normal = p => { const v = q(p); return unit([v[0], v[1] + 0.45, v[2]]); }, swayOf = p => { const v = q(p); return K * (0.35 + 0.65 * clamp(Math.hypot(v[0], v[1], v[2]))); };
  const dark = mul(o.bark, 0.72);
  A.tube([0, 0, 0], [0, th, 0], o.trunk * 1.25, o.trunk, 7, 'bark', dark, o.bark, 0, K * 0.05);
  for (let i = 0; i < o.limbs; i++) {
    const a = i / o.limbs * 6.2832 + R() * 0.6, l1 = [Math.cos(a) * o.r * 0.36, under + o.rv * 0.12, Math.sin(a) * o.r * 0.36], l2 = [Math.cos(a + 0.35) * o.r * 0.64, C[1] + o.rv * 0.1, Math.sin(a + 0.35) * o.r * 0.64];
    A.tube([0, th * 0.96, 0], l1, o.trunk * 0.62, o.trunk * 0.38, 5, 'bark', o.bark, o.bark, K * 0.05, K * 0.2); A.tube(l1, l2, o.trunk * 0.38, o.trunk * 0.14, 4, 'bark', o.bark, mul(o.bark, 0.8), K * 0.2, K * 0.4);
  }
  const ymin = o.flat ? -0.25 : -0.82, inner = Math.round(o.cards * (o.inner ?? 0.5));
  for (let i = 0; i < inner; i++) {                                                 // in the crown's shade: turned every way, a third to two thirds of the way out
    const y = 1 - (i + 0.5) / inner * (1 - ymin), rr = Math.sqrt(Math.max(0, 1 - y * y)), ph = i * 2.39996 + 1.3 + R() * 0.8, deep = 0.3 + R() * 0.34;
    const c = [C[0] + Math.cos(ph) * rr * o.r * deep, C[1] + y * o.rv * deep, C[2] + Math.sin(ph) * rr * o.r * deep], n = unit([R() - 0.5, (R() - 0.5) * 0.8, R() - 0.5]);
    const ex = unit(cross(Math.abs(n[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], n)), size = o.half * (1.2 + R() * 0.4), light = 0.56 + R() * 0.16;
    A.card(c, ex, cross(n, ex), size, size, o.cell, R() < 0.5, p => mul(o.tint, light * shade(p)), normal, swayOf);
  }
  if (o.flat) for (let i = 0; i < Math.round(o.cards / 4); i++) {                   // a fig's ceiling: leaves lying level over one's head, the limbs going up through them
    const a = i * 2.39996 + R(), d = o.r * 0.74 * Math.sqrt((i + 0.5) / Math.round(o.cards / 4)), c = [Math.cos(a) * d, under + o.rv * (0.1 + R() * 0.22), Math.sin(a) * d], t = R() * 6.2832;
    const size = o.half * (1.25 + R() * 0.4), light = 0.5 + R() * 0.16;
    A.card(c, [Math.cos(t), (R() - 0.5) * 0.3, Math.sin(t)], unit([-Math.sin(t), (R() - 0.5) * 0.3, Math.cos(t)]), size, size, o.cell, R() < 0.5, p => mul(o.tint, light * shade(p)), normal, swayOf);
  }
  for (let i = 0; i < o.cards; i++) {
    const y = 1 - (i + 0.5) / o.cards * (1 - ymin), rr = Math.sqrt(Math.max(0, 1 - y * y)), ph = i * 2.39996 + R() * 0.5, dir = [Math.cos(ph) * rr, y, Math.sin(ph) * rr], deep = 0.76 + R() * 0.26;
    const c = [C[0] + dir[0] * o.r * deep, C[1] + dir[1] * o.rv * deep, C[2] + dir[2] * o.r * deep], rnd = unit([R() - 0.5, R() - 0.5, R() - 0.5]);
    let ex, ey;
    if (i % 3 !== 2) { const n = unit(add(dir, mul(rnd, 0.75))); ex = unit(cross(Math.abs(n[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], n)); ey = cross(n, ex); }   // lying on the crown, more or less
    else { ey = unit(add(dir, mul(rnd, 0.3))); ex = unit(cross(ey, rnd)); }                                                                                  // standing out of it: the outline's leaves
    const size = o.half * (0.85 + R() * 0.4), light = 0.88 + R() * 0.22, warm = (R() - 0.5) * 0.12, tint = [o.tint[0] * (light + warm), o.tint[1] * light, o.tint[2] * (light - warm)];
    A.card(c, ex, ey, size, size, o.cell, R() < 0.5, p => mul(tint, shade(p)), normal, swayOf);
  }
  if (o.flat) for (let i = 0; i < Math.round(o.cards / 5); i++) {                   // a fig's rim: leaves hanging round the edge of its ceiling
    const a = i * 2.39996 + R(), d = o.r * (0.78 + R() * 0.16), c = [Math.cos(a) * d, under + o.rv * (0.12 + R() * 0.2), Math.sin(a) * d], size = o.half * (0.8 + R() * 0.3), light = 0.8 + R() * 0.2;
    A.card(c, [-Math.sin(a + (R() - 0.5)), 0, Math.cos(a + (R() - 0.5))], unit([Math.cos(a) * 0.25, 1, Math.sin(a) * 0.25]), size, size, o.cell, R() < 0.5, p => mul(o.tint, light * shade(p)), normal, swayOf);
  }
}
/** a gum: a tall pale trunk, a few limbs going up, the leaves hanging in clumps at their ends with air between.
    o: h its top · r how far the clumps reach · tint, bark · sway */
function gum(A, o) {
  const R = rng(o.seed), K = o.sway, h = o.h, r = o.r, lean = [(R() - 0.5) * r * 0.4, 0, (R() - 0.5) * r * 0.4], fork = [lean[0], h * 0.4, lean[2]], tr = r * 0.115, clumps = [];
  A.tube([0, 0, 0], fork, tr * 1.2, tr * 0.8, 7, 'bark', mul(o.bark, 0.82), o.bark, 0, K * 0.08);
  for (let i = 0; i < 4; i++) {
    const a = i / 4 * 6.2832 + R() * 0.8, d = r * (0.5 + R() * 0.3), end = [fork[0] + Math.cos(a) * d, h * (0.66 + 0.075 * i + R() * 0.05), fork[2] + Math.sin(a) * d], mid = [fork[0] + Math.cos(a) * d * 0.6, (fork[1] + end[1]) / 2 - h * 0.015, fork[2] + Math.sin(a) * d * 0.6];
    A.tube(fork, mid, tr * 0.62, tr * 0.42, 5, 'bark', o.bark, o.bark, K * 0.08, K * 0.25); A.tube(mid, end, tr * 0.42, tr * 0.16, 4, 'bark', o.bark, o.bark, K * 0.25, K * 0.5);
    const side = [mid[0] + Math.cos(a + 1.3) * r * 0.42, mid[1] + h * 0.05, mid[2] + Math.sin(a + 1.3) * r * 0.42], over = [end[0] * 0.55 + fork[0] * 0.45, end[1] + h * 0.09, end[2] * 0.55 + fork[2] * 0.45];
    A.tube(mid, side, tr * 0.2, tr * 0.08, 3, 'bark', o.bark, o.bark, K * 0.25, K * 0.5);
    clumps.push(end, side, over);
  }
  clumps.push([fork[0] * 1.3, h * 0.94, fork[2] * 1.3]);
  clumps.forEach((Cc, k) => {
    const rc = r * (0.5 + R() * 0.2), rv = rc * 1.25, lift = clamp((Cc[1] - h * 0.5) / (h * 0.5));
    const shade = p => 0.46 + 0.54 * clamp(0.3 + 0.45 * (p[1] - Cc[1]) / rv + 0.35 * lift + 0.2 * Math.hypot(p[0] - Cc[0], p[2] - Cc[2]) / rc);
    const normal = p => unit([(p[0] - Cc[0]) / rc, (p[1] - Cc[1]) / rv + 0.5, (p[2] - Cc[2]) / rc]), swayOf = p => K * (0.55 + 0.45 * clamp((Cc[1] + rv - p[1]) / (2 * rv)));   // the hanging ends swing most
    for (let i = 0; i < 3; i++) {                                                   // through its middle: three sprays hanging crosswise, in the clump's own shade
      const t = i * 1.0472 + R() * 0.5, light = 0.6 + R() * 0.14;
      A.card([Cc[0], Cc[1] - rv * 0.08, Cc[2]], [Math.cos(t), 0, Math.sin(t)], [0, 1, 0], rc * 0.72, rv * 0.86, 'gum', R() < 0.5, p => mul(o.tint, light * shade(p)), normal, swayOf);
    }
    for (let i = 0; i < 9; i++) {
      const b = i * 2.39996 + R(), light = 0.86 + R() * 0.24;
      if (i % 3) {                                                                  // a spray hanging
        const d = rc * (0.1 + R() * 0.5), c = [Cc[0] + Math.cos(b) * d, Cc[1] + (R() - 0.6) * rv * 0.6, Cc[2] + Math.sin(b) * d], t = b + 1.5708 + (R() - 0.5) * 1.6;
        A.card(c, [Math.cos(t), 0, Math.sin(t)], unit([(R() - 0.5) * 0.3, 1, (R() - 0.5) * 0.3]), rc * 0.8, rv * 0.9, 'gum', R() < 0.5, p => mul(o.tint, light * shade(p)), normal, swayOf);
      } else {                                                                      // one lying on the clump's shoulder
        const dir = unit([Math.cos(b), 0.5 + R() * 0.5, Math.sin(b)]), c = [Cc[0] + dir[0] * rc * 0.6, Cc[1] + dir[1] * rv * 0.6, Cc[2] + dir[2] * rc * 0.6], ex = unit(cross([0, 1, 0], dir));
        A.card(c, ex, unit(add(cross(dir, ex), [0, 0.5, 0])), rc * 0.75, rv * 0.75, 'gum', R() < 0.5, p => mul(o.tint, light * shade(p)), normal, swayOf);
      }
    }
  });
}
/** a fan palm's head, at the top of its trunk (the origin): green leaves standing, spreading and hanging, the dead ones
    down against the trunk. Metres. o: s its size (1: leaves 2.3 m long) · seed · tint, dead · sway */
function fanHead(A, o) {
  const R = rng(o.seed), s = o.s || 1, K = o.sway, up = [0, 1, 0];
  A.blob([0, 0.05 * s, 0], [0.3 * s, 0.4 * s, 0.3 * s], 0, () => mul(o.tint, 0.3), K * 0.1, o.seed);
  const frond = (el, az, L, hw, cell, tint, base, droop, light) => {
    const d = [Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az)], e0 = [-Math.sin(az), 0, Math.cos(az)], roll = (R() - 0.5) * 0.8, e1 = cross(d, e0);
    const ex = add(mul(e0, Math.cos(roll)), mul(e1, Math.sin(roll))); let n = cross(ex, d); if (n[1] < 0) n = mul(n, -1);
    const p0 = add(base, mul(d, 0.12 * s)), p1 = add(add(base, mul(d, L)), [0, -droop, 0]), nn = unit(add(add(mul(n, 0.6), mul(up, 0.6)), mul(d, 0.4))), ids = [];
    for (const [p, v, k] of [[p0, 0, 0.72], [p1, 1, 1]]) for (const [u, side] of [[0, -1], [0.5, 0], [1, 1]]) ids.push(A.v(add(add(p, mul(ex, hw * side)), mul(n, Math.abs(side) * hw * 0.34)), nn, uvOf(cell, u, v), mul(tint, light * k), K * (0.15 + 0.85 * v)));   // folded along its rib
    A.quad(ids[0], ids[1], ids[4], ids[3]); A.quad(ids[1], ids[2], ids[5], ids[4]);
  };
  const n = 32;
  for (let i = 0; i < n; i++) {
    const t = i / (n - 1), el = Math.asin(0.985 - t * 1.78), low = clamp((-el - 0.3) * 1.3, 0, 0.55);                       // from the spear at the top to the ones that hang
    frond(el, i * 2.39996 + R() * 0.4, (2.3 + R() * 0.6) * s, 0.72 * s, 'frond', mix(o.tint, o.dead, low), [0, 0.1 * s, 0], el < 0 ? -el * 0.5 * s : 0, 0.72 + 0.3 * (1 - t) + R() * 0.08);
  }
  for (let i = 0; i < 12; i++) frond(-1.18 - R() * 0.3, i * 2.39996 + R() * 0.6, (1.45 + R() * 0.5) * s, 0.55 * s, 'dead', o.dead, [0, -(0.15 + R() * 0.6) * s, 0], 0, 0.6 + R() * 0.3);   // the skirt
}

/** (w18) a tall pine: one straight trunk to the top, short boughs going out and a little up from it all the way round, a
    tuft of needles at the end of each — lit on top, dark below — wide low down and drawing in to the point, air between
    the tufts. (An oval of leaves on four limbs stood here: a row of them was a row of broadleaf trees on red legs.)
    o: h, r, tint, bark, seed, sway */
function pine(A, o) {
  const R = rng(o.seed), K = o.sway, { h, r } = o, tr = r * 0.075, y0 = h * 0.19, N = 52, bend = [(R() - 0.5) * r * 0.16, (R() - 0.5) * r * 0.16], at = y => [bend[0] * y / h, y, bend[1] * y / h];
  A.tube([0, 0, 0], at(h * 0.5), tr * 1.25, tr * 0.8, 7, 'bark', mul(o.bark, 0.72), o.bark, 0, K * 0.1); A.tube(at(h * 0.5), at(h * 0.95), tr * 0.8, tr * 0.18, 5, 'bark', o.bark, o.bark, K * 0.1, K * 0.5);
  for (let i = 0; i < N; i++) {
    const t = i / (N - 1), y = y0 + (h * 0.955 - y0) * Math.pow(t, 1.12), w = r * (1 - 0.74 * Math.pow(t, 1.35)) * (t < 0.1 ? 0.74 + 2.6 * t : 1), a = i * 2.39996 + (R() - 0.5) * 0.7, c = Math.cos(a), z = Math.sin(a);
    const d = i > N - 3 ? 0 : w * (i % 4 === 3 ? 0.3 + R() * 0.1 : 0.6 + R() * 0.22), rc = r * (0.5 - 0.18 * t) * (0.85 + R() * 0.35), rv = rc * 0.74, p0 = at(y), C = [p0[0] + c * d, y + (R() - 0.5) * h * 0.02, p0[2] + z * d];
    if (i % 2 === 0 && t < 0.7) A.tube(at(y - d * 0.34), [C[0] * 0.94, C[1] - rv * 0.2, C[2] * 0.94], tr * 0.34, tr * 0.12, 3, 'bark', mul(o.bark, 0.7), mul(o.bark, 0.7), K * 0.1, K * 0.4);
    const own = 0.82 + R() * 0.34, warm = (R() - 0.35) * 0.16, tint = [o.tint[0] * (own + warm), o.tint[1] * own, o.tint[2] * (own - warm * 0.6)], swayOf = p => K * (0.25 + 0.6 * t) * clamp(Math.hypot(p[0], p[2]) / r + 0.25);
    const shade = p => 0.3 + 0.7 * clamp(0.36 + 0.55 * (p[1] - C[1]) / rv + 0.34 * Math.hypot(p[0], p[2]) / w), normal = p => unit([(p[0] - C[0]) / rc + c * 0.7, (p[1] - C[1]) / rv + 0.55, (p[2] - C[2]) / rc + z * 0.7]);
    for (let k = 0; k < 2; k++) { const q = a + 0.785 + k * 1.5708 + (R() - 0.5) * 0.5, light = 0.88 + R() * 0.2; A.card(C, [Math.cos(q), (R() - 0.5) * 0.4, Math.sin(q)], unit([c * 0.35 + (R() - 0.5) * 0.4, 1, z * 0.35 + (R() - 0.5) * 0.4]), rc, rv * 1.05, 'fig', R() < 0.5, p => mul(tint, light * shade(p)), normal, swayOf); }   // standing crosswise
    A.card([C[0], C[1] + rv * 0.1, C[2]], [-z, (R() - 0.5) * 0.3, c], unit([c, 0.25 + R() * 0.35, z]), rc, rc * 0.92, 'fig', R() < 0.5, p => mul(tint, shade(p)), normal, swayOf);                                            // and one lying on the bough
  }
}
/** (run 4, sides) an umbrella pine: a short trunk that forks, the crown a broad flat-topped canopy of tufts; o as pine's */
function umbrella(A, o) {
  const R = rng(o.seed), K = o.sway, h = o.h, r = o.r, tr = r * 0.07, fork = h * 0.48;
  A.tube([0, 0, 0], [0, fork, 0], tr * 1.25, tr, 7, 'bark', mul(o.bark, 0.8), o.bark, 0, K * 0.05);
  for (let i = 0; i < 4; i++) { const a = i * 1.5708 + R() * 0.6, e = [Math.cos(a) * r * 0.5, h * 0.74, Math.sin(a) * r * 0.5]; A.tube([0, fork, 0], e, tr * 0.7, tr * 0.3, 5, 'bark', o.bark, o.bark, K * 0.05, K * 0.3); }
  const n = 15, top = h * 0.86;
  for (let i = 0; i < n; i++) {
    const d = r * 0.78 * Math.sqrt((i + 0.5) / n), a = i * 2.39996 + R() * 0.4, C = [Math.cos(a) * d, top - (d / r) * h * 0.08 + (R() - 0.5) * h * 0.04, Math.sin(a) * d], rc = r * 0.34, rv = h * 0.07;
    const shade = p => 0.45 + 0.55 * clamp(0.4 + 0.6 * (p[1] - C[1]) / (rv * 2)), normal = p => unit([(p[0]) / r * 0.6, 1, (p[2]) / r * 0.6]), swayOf = () => K * 0.5;
    for (let k = 0; k < 4; k++) { const t = k * 0.785 + R(), light = 0.82 + R() * 0.22; A.card(C, [Math.cos(t), (R() - 0.5) * 0.25, Math.sin(t)], unit([-Math.sin(t), 0.35 + R() * 0.3, Math.cos(t)]), rc, rc * 0.8, 'fig', R() < 0.5, p => mul(o.tint, light * shade(p)), normal, swayOf); }
  }
}
/** (run 4, sides) a clipped "lollipop" tree: a bare stem and one dense ball of leaves, clipped round; o: h its top, r the ball's radius */
function lollipop(A, o) {
  const R = rng(o.seed), r = o.r, C = [0, o.h - r, 0];
  A.tube([0, 0, 0], [0, C[1], 0], r * 0.08, r * 0.06, 6, 'bark', mul(o.bark, 0.8), o.bark, 0, 0);
  for (let i = 0; i < 30; i++) {                                                     // (no solid core — a crown is leaves all the way in: a shell of sprays half-way in, darker, turned every way)
    const y = 1 - (i + 0.5) / 30 * 2, rr = Math.sqrt(Math.max(0, 1 - y * y)), ph = i * 2.39996 + 0.7, d = [Math.cos(ph) * rr, y, Math.sin(ph) * rr], c = add(C, mul(d, r * 0.5)), n = unit([R() - 0.5, R() - 0.5, R() - 0.5]), ex = unit(cross(Math.abs(n[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], n));
    A.card(c, ex, cross(n, ex), r * 0.42, r * 0.42, 'round', R() < 0.5, () => mul(o.tint, 0.55 + R() * 0.1), () => d, () => r * 0.03);
  }
  for (let i = 0; i < 40; i++) {
    const y = 1 - (i + 0.5) / 40 * 2, rr = Math.sqrt(Math.max(0, 1 - y * y)), ph = i * 2.39996 + R() * 0.3, dir = [Math.cos(ph) * rr, y, Math.sin(ph) * rr], c = add(C, mul(dir, r * 0.9));
    const ex = unit(cross(Math.abs(dir[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], dir)), light = 0.85 + R() * 0.2;
    A.card(c, ex, cross(dir, ex), r * 0.34, r * 0.34, 'round', R() < 0.5, p => mul(o.tint, light * (0.55 + 0.45 * clamp((p[1] - C[1]) / r + 0.6))), () => dir, () => r * 0.05);
  }
}
/** (run 6, sides) a POLLARDED tree (SEEN-9 B4 "knobby, 5 m"): a short thick trunk, a few stout limbs cut back to knobs,
    small tufts of shoots on each knob. In units of its crown's radius (r 1), h its height. */
function pollard(A, o) {
  const R = rng(o.seed), r = o.r, top = [0, o.h * 0.42, 0], n = 5;
  A.tube([0, 0, 0], top, r * 0.11, r * 0.09, 7, 'bark', mul(o.bark, 0.75), o.bark, 0, 0);   // (a 5 m pollard: a trunk of about 0.5 m)
  for (let i = 0; i < n; i++) {
    const az = i * 2.39996 + R() * 0.5, out = 0.42 + R() * 0.2, k = [Math.cos(az) * r * out, o.h * (0.72 + R() * 0.12), Math.sin(az) * r * out];
    A.tube(top, k, r * 0.055, r * 0.045, 5, 'bark', o.bark, mul(o.bark, 0.9), 0, 0);
    A.tube(k, add(k, [0, r * 0.09, 0]), r * 0.08, r * 0.065, 5, 'bark', mul(o.bark, 0.85), mul(o.bark, 0.7), 0, 0);   // (the knob: where it is cut back each year)
    for (let j = 0; j < 7; j++) {
      const ph = j * 2.39996 + R(), y = 0.2 + R() * 0.8, rr = Math.sqrt(1 - y * y * 0.6), d = unit([Math.cos(ph) * rr, y, Math.sin(ph) * rr]), c = add(k, mul(d, r * (0.2 + R() * 0.12)));
      const ex = unit(cross(Math.abs(d[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], d)), light = 0.8 + R() * 0.25;
      A.card(c, ex, cross(d, ex), r * 0.2, r * 0.2, 'round', R() < 0.5, () => mul(o.tint, light), () => d, () => r * 0.04);
    }
  }
}
/** (run 9, sides) a clipped round SHRUB sitting on the ground: a ball of leaf cards, no stem. Unit: its radius (r 1), h 2. */
function shrub(A, o) {
  const R = rng(o.seed), r = o.r, H = 1.86 * r, N = 42, shade = p => 0.5 + 0.5 * clamp(0.1 + 0.9 * p[1] / H), normal = p => unit([p[0] / r, (p[1] - 0.8 * r) / r + 0.35, p[2] / r]);
  // (w28: it was a hollow ball of sprays — one saw through it, and it balanced on a point. Now a mound as wide at its foot as at its middle: inside it a body that wears the leaves' solid picture and lets no light through, the sprays close together over it)
  const rings = [[0, 0.74], [0.42, 0.84], [0.76, 0.66], [0.94, 0.26]].map(([y, w], k) => Array.from({ length: 8 }, (_, a) => { const f = a * 0.7854 + k * 0.3, q = w * (0.94 + R() * 0.12) * r, p = [Math.cos(f) * q, y * H, Math.sin(f) * q]; return A.v(p, normal(p), uvOf('mass', a % 2, k % 2, 3), mul(o.tint, 0.84 * shade(p)), 0); }));
  for (let k = 0; k < 3; k++) for (let a = 0; a < 8; a++) A.quad(rings[k][a], rings[k + 1][a], rings[k + 1][(a + 1) % 8], rings[k][(a + 1) % 8]);
  { const p = [0, H * 0.97, 0], c = A.v(p, [0, 1, 0], uvOf('mass', 0.5, 0.5, 3), mul(o.tint, 0.84), 0); for (let a = 0; a < 8; a++) A.tri(rings[3][a], c, rings[3][(a + 1) % 8]); }
  for (let i = 0; i < N; i++) {
    const y = 1 - (i + 0.5) / N * 1.86, rr = y > 0 ? Math.sqrt(1 - y * y) : 1 - 0.1 * y * y, ph = i * 2.39996 + R() * 0.3, c = [Math.cos(ph) * rr * r * 0.8, r * (0.98 + 0.78 * y), Math.sin(ph) * rr * r * 0.8];
    const m = unit(add(unit([Math.cos(ph) * rr, Math.max(y, -0.1), Math.sin(ph) * rr]), mul([R() - 0.5, R() - 0.5, R() - 0.5], 0.85))), ex = unit(cross(Math.abs(m[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], m)), light = 0.86 + R() * 0.24, z = r * (0.4 + R() * 0.14);
    A.card(c, ex, cross(m, ex), z, z, 'round', R() < 0.5, p => mul(o.tint, light * shade(p)), normal, () => r * 0.02);
  }
}
/** (run 4, sides) a queen palm's head, at the top of its trunk (the origin), metres: feather fronds — a long rachis arching
    out and down, leaflets along the whole of it: three lengths of the fan's blades drawn out along the arc, one over the next, each folded
    down along its rib so that a frond seen from the side is still leaves (w18: four flat cards of the gum's spray stood here, and from
    the street a head was a few leaves floating round a stub) — the young ones up, the old ones hanging. o: s its size (1: fronds about
    3.6 m), seed, tint, sway */
function featherHead(A, o) {
  const R = rng(o.seed), s = o.s || 1, K = o.sway, BEND = 1.25;
  A.blob([0, -0.1 * s, 0], [0.28 * s, 0.45 * s, 0.28 * s], 0, () => mul(o.tint, 0.35), K * 0.1, o.seed);
  const n = 18;
  for (let i = 0; i < n; i++) {
    const t = i / (n - 1), el = 1.15 - t * 1.75, az = i * 2.39996 + R() * 0.3, L = (3.2 + R() * 0.8) * s * (t > 0.85 ? 0.8 : 1), d = [Math.cos(az), 0, Math.sin(az)], side = [-Math.sin(az), 0, Math.cos(az)];
    const at = f => add([0, 0.05 * s + L / BEND * (Math.cos(el - BEND * f) - Math.cos(el)), 0], mul(d, L / BEND * (Math.sin(el) - Math.sin(el - BEND * f)))), tint = mix(o.tint, o.dead, clamp((t - 0.82) * 2.5, 0, 0.6)), light = 0.8 + 0.25 * (1 - t) + R() * 0.08;
    for (const [f0, f1, hw, k0] of [[0, 0.62, 0.5, 0.62], [0.16, 0.84, 0.62, 0.8], [0.4, 1.06, 0.5, 0.95]]) {
      const p0 = at(f0), p1 = at(f1), al = unit(sub(p1, p0)); let up = unit(cross(side, al)); if (up[1] < 0) up = mul(up, -1);
      const nn = unit(add(up, [0, 0.6, 0])), ids = [];
      for (const [p, v, f, k] of [[p0, 0, f0, k0], [p1, 1, f1, 1]]) for (const [u, e] of [[0, -1], [0.5, 0], [1, 1]]) ids.push(A.v(add(add(p, mul(side, hw * s * e)), mul(up, -Math.abs(e) * hw * s * 0.6)), nn, uvOf('frond', u, v), mul(tint, light * k), K * (0.15 + 0.85 * f)));
      A.quad(ids[0], ids[1], ids[4], ids[3]); A.quad(ids[1], ids[2], ids[5], ids[4]);
    }
  }
}

/* ── what places ask for ── */
/** the trees of the streets, each in units of its crown's radius as the tiles give it (so one instance matrix places
    any of them), and how the far blob is stretched to stand for each */
// (round 9, sides) forms a row may name (frontage_seen.json street_trees `kind`): 0 fig (a wide spreading broadleaf), 1 round (a round-headed
// broadleaf), 2 gum (a tall eucalyptus), 3 upright (a narrow upright broadleaf), 4 cypress (a dark column), 5 flowering (a small spreading tree in
// bloom, purple). Palms: one form (palmAt: a fan head, tall and thin by its height). NOT yet: a feather palm, a thick date palm, a pine.
export const TREE_KINDS = ['fig', 'round', 'gum', 'upright', 'cypress', 'flowering', 'pine', 'umbrella', 'lollipop', 'glossy', 'weeping', 'pollard', 'shrub'];   // (run 9: 12 a clipped round shrub on the ground)   // (run 6: 11 a pollarded tree — knobs and tufts)   // (run 5: 9 a large dense glossy broadleaf on a slim pale trunk — the conductor 18:08)   // (run 4: 6 a tall pine, 7 an umbrella pine, 8 a clipped ball on a stem; the bake's world.py TREE_KINDS and TREE_UNIT_H the same)
export const TREE_BLOB = { fig: [1, 1, 1], round: [0.85, 1.35, 0.85], gum: [0.72, 2.4, 0.72], upright: [0.6, 1.8, 0.6], cypress: [0.38, 2.9, 0.38], flowering: [0.95, 0.9, 0.95], pine: [1.0, 2.34, 1.0], umbrella: [1.0, 0.95, 1.0], lollipop: [0.9, 1.55, 0.9], glossy: [1.0, 1.15, 1.0], weeping: [1.05, 1.2, 1.05] , pollard: [0.8, 0.85, 0.8] , shrub: [0.9, 0.9, 0.9] };
/** what the far blob (painted as a fig) is tinted by to stand for each kind */
export const TREE_FAR = Object.fromEntries(TREE_KINDS.map(k => [k, TINT[k].map((v, i) => v / TINT.fig[i])]));
const UNIT = {
  fig: (A, seed) => broadleaf(A, { h: 2.14, r: 1, rv: 0.72, flat: true, cards: 84, half: 0.33, limbs: 5, trunk: 0.1, tint: TINT.fig, bark: BARK.fig, cell: 'fig', seed, sway: 1 }),
  round: (A, seed) => broadleaf(A, { h: 2.9, r: 0.86, rv: 0.98, cards: 66, half: 0.31, limbs: 3, trunk: 0.062, tint: TINT.round, bark: BARK.round, cell: 'round', seed, sway: 1 }),
  gum: (A, seed) => gum(A, { h: 5.1, r: 0.8, tint: TINT.gum, bark: BARK.gum, seed, sway: 1 }),
  upright: (A, seed) => broadleaf(A, { h: 3.4, r: 0.55, rv: 1.35, cards: 52, half: 0.29, limbs: 2, trunk: 0.05, tint: TINT.upright, bark: BARK.round, cell: 'round', seed, sway: 1 }),
  cypress: (A, seed) => broadleaf(A, { h: 4.4, r: 0.34, rv: 1.95, cards: 50, half: 0.22, limbs: 1, trunk: 0.04, tint: TINT.cypress, bark: BARK.round, cell: 'round', seed, sway: 0.5 }),
  flowering: (A, seed) => broadleaf(A, { h: 1.9, r: 0.95, rv: 0.66, flat: true, cards: 60, half: 0.36, limbs: 4, trunk: 0.055, tint: TINT.flowering, bark: BARK.round, cell: 'round', seed, sway: 1 }),
  pine: (A, seed) => pine(A, { h: 5.0, r: 1, tint: TINT.pine, bark: BARK.pine, seed, sway: 0.5 }),
  umbrella: (A, seed) => umbrella(A, { h: 2.2, r: 1, tint: TINT.umbrella, bark: BARK.pine, seed, sway: 0.7 }),
  lollipop: (A, seed) => lollipop(A, { h: 3.33, r: 1, tint: TINT.lollipop, bark: BARK.round, seed }),
  shrub: (A, seed) => shrub(A, { r: 1, tint: TINT.shrub, seed }),
  pollard: (A, seed) => pollard(A, { h: 2.0, r: 1, tint: TINT.round, bark: BARK.round, seed }),   // (run 6: a 5 m pollard: crown radius 2.5 m)
  weeping: (A, seed) => gum(A, { h: 2.6, r: 1.0, tint: TINT.weeping, bark: BARK.round, seed, sway: 1.2 }),   // (run 5: a weeping light-green pepper tree — long hanging sprays round a wide crown)
  glossy: (A, seed) => broadleaf(A, { h: 2.4, r: 1, rv: 0.78, cards: 92, half: 0.33, limbs: 4, trunk: 0.05, tint: TINT.glossy, bark: BARK.glossy, cell: 'fig', seed, sway: 1 }),   // (a 12 m tree: a trunk of ~0.6 m)
};
/** a street tree from far, one unit being its crown's radius: a fig's dome of a few big sprays on a short trunk — the
    same leaves as from near, so that a tree does not turn from a ball into a tree as one drives up to it. Stretched
    (TREE_BLOB) and tinted (TREE_FAR) it stands for the other kinds. `cards`: 26 for the nearer far, 14 beyond. */
export function treeFarUnit(cards = 26, seed = 5) {
  const A = Acc(), R = rng(seed), C = [0, 1.42, 0], rv = 0.72, half = cards > 20 ? 0.5 : cards > 10 ? 0.64 : 0.86, shade = p => 0.5 + 0.5 * clamp(0.3 + 0.7 * (p[1] - 0.8) / 1.3);
  const normal = p => unit([p[0], (p[1] - C[1]) / rv + 0.45, p[2]]);
  A.tube([0, 0, 0], [0, 1.05, 0], 0.105, 0.075, 4, 'bark', mul(BARK.fig, 0.7), mul(BARK.fig, 0.7), -1, -1);
  for (let i = 0; i < cards; i++) {
    const y = 1 - (i + 0.5) / cards * 1.3, rr = Math.sqrt(Math.max(0, 1 - y * y)), ph = i * 2.39996 + R() * 0.4, dir = [Math.cos(ph) * rr, y, Math.sin(ph) * rr], deep = 0.62 + R() * 0.2;
    const c = [dir[0] * deep, C[1] + dir[1] * rv * deep, dir[2] * deep], n = unit(add(dir, mul([R() - 0.5, R() - 0.5, R() - 0.5], 0.7))), ex = unit(cross(Math.abs(n[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], n));
    const light = 0.8 + R() * 0.2; A.card(c, ex, cross(n, ex), half, half, 'fig', R() < 0.5, p => mul(TINT.fig, light * shade(p)), normal, () => 0);
  }
  return A.geometry();
}
/** a street tree of a kind, one unit being its crown's radius (for instancing) */
export function treeUnit(kind, seed = 1) { const A = Acc(); UNIT[kind](A, seed); return A.geometry(); }
/** a fan palm's head in metres, at the origin (for instancing at the tops of trunks) */
export function palmHead(seed = 1, kind = 0) { const A = Acc(); (kind === 1 ? featherHead : fanHead)(A, { seed, tint: kind === 1 ? TINT.queen : TINT.frond, dead: TINT.dead, sway: 2.4 }); return A.geometry(); }
/** (run 4, sides) the palms' kinds (the tiles' palm `kind`): 0 a Mexican fan palm, 1 a queen palm (feather fronds) */
export const PALM_KINDS = ['fan', 'queen'];

const placed = (A, o) => { const g = A.geometry(); if (o.ry) g.rotateY(o.ry); if (o.at) g.translate(o.at[0], o.at[1] || 0, o.at[2]); return g; };
const tintOf = (o, base) => (o.tint ? mul(lin(o.tint), o.gain ?? 1.45) : base);
/** a tree standing at o.at ([x, y, z]), in metres. kind 'round' | 'fig' | 'gum'; h its height, r its crown's radius;
    tint: the colour of its leaves (as the old plain crowns had it: made lighter here, the leaves' own shade does the rest) */
/** a world whose trees are grown beforehand (engine/world/woods.js) sets them here: then a tree or a fan palm set by hand is one of those too. Its shape wears another sheet, so mergePlants keeps these apart (userData.grown of what it returns) and `dressed` hangs them beside the rest */
export const GROWN = { woods: null };
export function treeAt(kind, o) {
  if (GROWN.woods) return GROWN.woods.tree(kind, o, o.tint ? lin(o.tint).map((v, i) => v * (o.gain ?? 1.45) / (TINT[kind] || TINT.round)[i]) : null);
  const A = Acc(), seed = o.seed ?? 1, r = o.r, h = o.h;
  if (kind === 'gum') gum(A, { h, r, tint: tintOf(o, TINT.gum), bark: o.bark ? lin(o.bark) : BARK.gum, seed, sway: r * 1.2 });
  else if (kind === 'weeping') gum(A, { h, r, tint: tintOf(o, TINT.weeping), bark: o.bark ? lin(o.bark) : BARK.round, seed, sway: r * 1.2 });   // (run 5)
  else if (kind === 'pine') pine(A, { h, r, tint: tintOf(o, TINT.pine), bark: o.bark ? lin(o.bark) : BARK.pine, seed, sway: r * 0.4 });
  else if (kind === 'umbrella') umbrella(A, { h, r, tint: tintOf(o, TINT.umbrella), bark: o.bark ? lin(o.bark) : BARK.pine, seed, sway: r * 0.5 });
  else if (kind === 'fig') broadleaf(A, { h, r, rv: Math.min(h * 0.36, r * 0.74), flat: true, cards: o.cards ?? 84, half: r * 0.33, limbs: 5, trunk: r * 0.085, tint: tintOf(o, TINT.fig), bark: o.bark ? lin(o.bark) : BARK.fig, cell: 'fig', seed, sway: r });
  else broadleaf(A, { h, r, rv: clamp(h * 0.33, r * 0.8, r * 1.2), cards: o.cards ?? (r < 1.3 ? 44 : 62), half: r * (r < 1.3 ? 0.46 : 0.37), limbs: 3, trunk: 0.06 + h * 0.014, tint: tintOf(o, TINT.round), bark: o.bark ? lin(o.bark) : BARK.round, cell: 'round', seed, sway: r });
  return placed(A, { ry: (seed * 2.1) % 6.2832, at: o.at });
}
/** a jacaranda, grown limb by limb (a street of them stood in flower by his home in Gardena, 4–5/2022): a leaning trunk that forks low into three to
    five crooked limbs, each parting again and again into thin twigs, and at the twigs' ends the flowers — an airy dome of them, the dark limbs and the
    sky seen through it. → { wood, bloom }: two shapes, the first in plantMaterial, the second in bellMaterial. o: at, h the dome's top, r its radius,
    lean [x, z] how far the dome's middle lies from the trunk's foot, fork (m, where it parts), trunk (its radius), limbs, seed, tint / tint2 (the
    flowers', from one to the other), bark, full 0…1 (how much of the dome is in flower), leaf (true: green leaves, in the plants' own sheet, where the flowers would be), far (true: the few big heads that stand for it from far) */
export function jacarandaAt(o) {
  const A = Acc(), B = Acc(), R = rng(o.seed ?? 1), h = o.h, r = o.r, L = o.lean || [0, 0], hf = o.fork ?? 2, tr = o.trunk ?? 0.28, n = o.limbs ?? 4, BK = o.bark ? lin(o.bark) : lin('#8a7f76'), T1 = lin(o.tint || (o.leaf ? '#5d7f3c' : '#7f6fbd')), T2 = lin(o.tint2 || (o.leaf ? '#8aa85a' : '#ab9bd8')), K = 1.6, full = o.full ?? 1;
  const y0 = Math.max(hf + 0.9, h - r * 0.72), dome = rho => y0 + (h - y0) * Math.sqrt(Math.max(0, 1 - rho * rho)), C = [L[0], y0, L[1]], J = k => (R() - 0.5) * k, sw = p => K * clamp((p[1] - hf) / (h - hf)) * 0.7;
  /** a crooked limb through the points */
  const limb = (P, ra, rb, seg) => { if (o.far && seg < 5) return; A.pipe(P, t => ra + (rb - ra) * t, o.far ? 4 : seg, 'bark', t => mul(BK, 0.74 + 0.26 * t), sw); };
  /** from p to q in m steps, rising first and bending over, each joint thrown off the line by k metres */
  const way = (p, q, m, k, up) => { const P = [p]; for (let i = 1; i < m; i++) { const t = i / m, e = Math.sin(t * Math.PI); P.push([p[0] + (q[0] - p[0]) * t + J(k), p[1] + (q[1] - p[1]) * t + e * up + J(k * 0.7), p[2] + (q[2] - p[2]) * t + J(k)]); } P.push(q); return P; };
  const F = [L[0] * 0.3, hf, L[1] * 0.3]; limb([[0, -0.12, 0], [L[0] * 0.04 + J(0.1), 0.35, L[1] * 0.04 + J(0.1)], [L[0] * 0.13 + J(0.14), hf * 0.55, L[1] * 0.13 + J(0.14)], F], tr * 1.35, tr * 0.88, 9);
  /** a head of flowers at p, s its half size: k cards through it, crosswise; it hangs together as the dome does */
  const head = (p, s, k) => {
    const d = [(p[0] - C[0]) / r, (p[1] - y0) / Math.max(1, h - y0), (p[2] - C[2]) / r], out = Math.min(1.2, Math.hypot(d[0], d[2])), own = 0.82 + R() * 0.36, tint = mul(mix(T1, T2, R() * R() * 0.6 + R() * 0.4), own), nr = unit([d[0] * 1.1, 0.5 + 0.8 * Math.max(0, d[1]), d[2] * 1.1]);
    const shade = q => 0.56 + 0.44 * clamp(0.42 + 0.5 * (q[1] - p[1]) / s + 0.3 * d[1] + 0.12 * out);
    for (let i = 0; i < k; i++) { const a = R() * 3.1416, e = unit([Math.cos(a), J(0.7), Math.sin(a)]), f = unit([J(0.9), 1, J(0.9)]), up = unit(sub(f, mul(e, f[0] * e[0] + f[1] * e[1] + f[2] * e[2]))), z = s * (0.86 + R() * 0.32); B.card(add(p, [J(s * 0.5), J(s * 0.35), J(s * 0.5)]), e, up, z, z, o.leaf ? 'fig' : (R() * 3) | 0, R() < 0.5, q => mul(tint, shade(q)), () => nr, sw); }
  };
  for (let i = 0; i < n; i++) {
    const a = (i + J(0.5)) / n * 6.2832 + (o.turn || 0), rho = 0.4 + R() * 0.2, q = [C[0] + Math.cos(a) * r * rho, dome(rho) - r * (0.16 + R() * 0.08), C[2] + Math.sin(a) * r * rho], P = way(F, q, 5, r * 0.13, r * 0.07); limb(P, tr * 0.62, tr * 0.24, 6);
    for (const [p, m] of [[P[2], 2], [P[3], 3], [P[4], 2], [q, 3]]) for (let k = 0; k < m; k++) {
      const b = a + (k - (m - 1) / 2) * (0.95 + R() * 0.3) + J(0.5), ro = clamp((p === q ? 0.8 : 0.55 + R() * 0.35) + J(0.3), 0.12, 1), e = [C[0] + Math.cos(b) * r * ro, dome(ro) - r * 0.08, C[2] + Math.sin(b) * r * ro], Q = way(p, e, 3, r * 0.07, r * 0.04); limb(Q, tr * 0.22, tr * 0.075, 4);
      if (o.far) { if (R() < full + 0.1) head(e, r * 0.27, 2); continue; }
      for (const [g, m2] of [[Q[1], 1], [Q[2], 2], [e, 3]]) for (let j = 0; j < m2; j++) {
        const c = b + (j - (m2 - 1) / 2) * 1.1 + J(0.9), l = r * (0.12 + R() * 0.11), gx = [g[0] + Math.cos(c) * l, 0, g[2] + Math.sin(c) * l], rg = Math.hypot(gx[0] - C[0], gx[2] - C[2]) / r; gx[1] = Math.min(g[1] + l * 1.2, Math.max(g[1] - l * 0.75, rg > 0.92 ? y0 - r * 1.3 * (rg - 0.92) + J(r * 0.1) : dome(rg) + J(r * 0.07))); limb([g, gx], tr * 0.07, tr * 0.026, 3);
        if (R() < full) head(gx, r * (0.095 + R() * 0.03), 2); if (R() < full * 0.75) head(add(mix(g, gx, 0.4), [J(r * 0.08), r * 0.03, J(r * 0.08)]), r * 0.085, 2);
      }
    }
  }
  return { wood: placed(A, { at: o.at }), bloom: placed(B, { at: o.at }) };
}
/** an old olive (two stand in the court he ate in on N Douglas St, 29/4/2021): a short thick trunk, flared and ridged at its foot, that parts low into a few
    crooked limbs; they climb outwards and part again into twigs, and the twigs end in sprigs of small grey-green leaves, all growing outwards from the crown's middle:
    a loose head from a man's height at its rim to its top, the dark limbs and the sky seen through it. → { wood, leaves }: two shapes, the first in plantMaterial, the
    second in oliveMaterial. o: at, h the crown's top (its highest leaf), r its radius, low where its leaves begin, fork (m, where it parts), trunk (its radius), limbs, lean [x, z] how far
    the crown's middle lies from the foot, turn, seed, tint / tint2 (from one to the other), bark */
export function oliveAt(o) {
  const A = Acc(), B = Acc(), R = rng(o.seed ?? 1), J = k => (R() - 0.5) * k, r = o.r * 0.93, h = o.h - r * 0.17, low = o.low ?? o.h * 0.36, hf = o.fork ?? 1.2, tr = o.trunk ?? 0.25, n = o.limbs ?? 4, L = o.lean || [0, 0], K = 1.2;
  const BK = lin(o.bark || '#a09482'), T1 = lin(o.tint || '#83876c'), T2 = lin(o.tint2 || '#aeb097'), C = [L[0], (h + low) / 2, L[1]], rv = (h - low) / 2;
  const q = p => [(p[0] - C[0]) / r, (p[1] - C[1]) / rv, (p[2] - C[2]) / r], sw = p => K * clamp((p[1] - hf) / (h - hf)) * 0.6;
  const shade = p => { const v = q(p); return 0.4 + 0.6 * clamp(0.14 + 0.5 * Math.hypot(v[0], v[1], v[2]) + 0.38 * v[1]); }, normal = p => { const v = q(p); return unit([v[0], v[1] + 0.5, v[2]]); };
  const limb = (P, ra, rb, seg) => A.pipe(P, t => ra + (rb - ra) * Math.pow(t, 0.75), seg, 'bark', t => mul(BK, 0.78 + 0.22 * t), sw);
  /** from p to e in m steps, out first and then up, each joint thrown off the line by k metres */
  const way = (p, e, m, k, out) => { const P = [p]; for (let i = 1; i < m; i++) { const t = i / m, b = Math.sin(t * Math.PI) * out; P.push([p[0] + (e[0] - p[0]) * (t + b) + J(k), p[1] + (e[1] - p[1]) * (t - b * 0.4) + J(k * 0.7), p[2] + (e[2] - p[2]) * (t + b) + J(k)]); } P.push(e); return P; };
  const F = [L[0] * 0.2 + J(0.14), hf, L[1] * 0.2 + J(0.14)];
  { const P = Array.from({ length: 7 }, (_, i) => { const t = i / 6; return [F[0] * t + (i && i < 6 ? J(0.05) : 0), -0.2 + (hf + 0.2) * t, F[2] * t + (i && i < 6 ? J(0.05) : 0)]; }), g = R() * 6; A.pipe(P, t => tr * (1.08 - 0.16 * t + 0.1 * Math.sin(t * 11 + g)), 10, 'bark', t => mul(BK, 0.66 + 0.2 * t), sw);
    for (let i = 0, m = 6, tw = (R() - 0.5) * 1.6; i < m; i++) { const a0 = i / m * 6.2832 + J(0.5), k = 0.8 + R() * 0.5, w = tr * (0.42 + R() * 0.2), Q = []; for (let j = 0; j < 7; j++) { const t = j / 6, a = a0 + tw * t + J(0.12), d = tr * (0.72 + 1.25 * k * Math.pow(1 - t, 5) + J(0.1)); Q.push([F[0] * t + Math.cos(a) * d, -0.16 + (hf * (0.86 + 0.18 * (i % 2)) + 0.16) * t, F[2] * t + Math.sin(a) * d]); } A.pipe(Q, t => w * (1.12 - 0.3 * t + 0.12 * Math.sin(t * 9 + i * 2)), 6, 'bark', t => mul(BK, 0.8 + 0.2 * t + J(0.06)), sw); } }   // (a trunk of ridges grown together, turning a little as they climb, each run out into the ground)
  /** k sprigs about p, within s of it, each growing outwards */
  const sprigs = (p, s, k) => { const own = 0.86 + R() * 0.28, tint = mul(mix(T1, T2, R()), own * 1.3); for (let i = 0; i < k; i++) {
    const c = add(p, [J(2 * s), J(1.7 * s), J(2 * s)]), v = q(c), z = r * (0.105 + R() * 0.05), ey = unit([v[0] * 0.9 + J(1.3), v[1] * 0.75 + 0.3 + J(1.1), v[2] * 0.9 + J(1.3)]), ex = unit(cross(ey, unit([J(1), J(1), J(1)])));
    B.card(add(c, mul(ey, z * 0.5)), ex, ey, z * 0.95, z, (R() * 4) | 0, R() < 0.5, u => mul(tint, shade(u)), normal, sw); } };
  for (let i = 0; i < n; i++) {
    const a = (i + J(0.35)) / n * 6.2832 + (o.turn || 0), e = [C[0] + Math.cos(a) * r * 0.52, C[1] + rv * (0.05 + R() * 0.35), C[2] + Math.sin(a) * r * 0.52], P = way(F, e, 5, r * 0.13, 0.12); limb(P, tr * 0.68, tr * 0.26, 7);
    for (const [p, m, y0, y1] of [[P[2], 2, -0.78, -0.25], [P[3], 3, -0.55, 0.3], [P[4], 3, 0.0, 0.75], [e, 3, 0.3, 0.98]]) for (let k = 0; k < m; k++) {
      const b = a + (k - (m - 1) / 2) * (0.85 + R() * 0.35) + J(0.4), y = y0 + (y1 - y0) * (m > 1 ? (k + R()) / m : R()), ro = Math.sqrt(Math.max(0.05, 1 - y * y)) * (0.76 + R() * 0.16), g = [C[0] + Math.cos(b) * r * ro, C[1] + rv * y * 0.9, C[2] + Math.sin(b) * r * ro], Q = way(p, g, 3, r * 0.09, 0.05); limb(Q, tr * 0.24, tr * 0.075, 4);
      sprigs(mix(Q[1], Q[2], 0.4), r * 0.13, 4); sprigs(Q[2], r * 0.17, 8); sprigs(g, r * 0.2, 13);
      for (let j = 0; j < 3; j++) { const t = add(g, [J(r * 0.55), J(r * 0.45), J(r * 0.55)]); limb([mix(Q[2], g, 0.5), mix(g, t, 0.5), t], tr * 0.075, tr * 0.03, 3); sprigs(t, r * 0.11, 4); }
    }
  }
  for (let i = 0; i < 90; i++) { const y = 0.99 - (i + 0.5) / 90 * 1.66, rr = Math.sqrt(Math.max(0, 1 - y * y)), ph = i * 2.39996 + J(0.6), d = 0.76 + R() * 0.22; sprigs([C[0] + Math.cos(ph) * rr * r * d, C[1] + y * rv * d, C[2] + Math.sin(ph) * rr * r * d], r * 0.13, 5); }   // (the crown's skin, thin and uneven)
  return { wood: placed(A, { at: o.at }), leaves: placed(B, { at: o.at }) };
}
/** a Mexican fan palm standing at o.at: h tall, leaning `lean` radians towards +x before it is turned */
export function palmAt(o) {
  if (GROWN.woods) return GROWN.woods.fan(o);
  const A = Acc(), seed = o.seed ?? 1, h = o.h, n = Math.max(3, Math.round(h / 1.4)), lean = o.lean || 0, top = [Math.sin(lean) * h, Math.cos(lean) * h, 0];
  for (let i = 0; i < n; i++) { const a = i / n, b = (i + 1) / n, ra = 0.25 - 0.08 * a, rb = 0.25 - 0.08 * b; A.tube(mul(top, a), mul(top, b), ra, rb, 8, 'ring', mul(BARK.palm, 0.8 + 0.2 * a), mul(BARK.palm, 0.8 + 0.2 * b), a * 0.3, b * 0.3); }
  const head = Acc(); fanHead(head, { seed, tint: tintOf(o, TINT.frond), dead: TINT.dead, sway: 2.4, s: o.s || 1 });
  const g = placed(A, {}), hg = head.geometry().translate(top[0], top[1], top[2]), out = mergePlants([g, hg]);
  return placed({ geometry: () => out }, { ry: o.ry ?? (seed * 1.7) % 6.2832, at: o.at });
}
/** a date palm at o.at, for `dateMaterial`: h the height of its trunk, r how far its leaves reach (4.4), seed. The trunk thick, in the diamonds of its old leaves' feet, swelling under the crown; the
    leaves whole feathers, each folded a little along its rib and bent by its own weight: the young ones up, the old ones hanging under them */
export function datePalmAt(o) {
  const A = Acc(), seed = o.seed ?? 1, R = rng(seed * 7 + 3), h = o.h, r = o.r ?? 4.4, seg = 10, uvD = (c, u, v) => [(c + 0.006 + u * 0.988) / 2, 1 - (0.006 + v * 0.988)], wood = lin('#8f8375'), n = o.n ?? 58;
  const stations = [[0, 0.40], [0.35, 0.33], ...Array.from({ length: Math.max(1, Math.round((h - 1.6) / 1.5)) }, (_, k, q = Math.max(1, Math.round((h - 1.6) / 1.5))) => [0.35 + (h - 1.75) * (k + 1) / q, 0.29]), [h - 0.75, 0.36], [h + 0.05, 0.42], [h + 0.35, 0.22]]; let was = null;
  stations.forEach(([y, w], k) => {
    const put_ = vv => { const q = []; for (let i = 0; i <= seg; i++) { const a = i / seg * 6.2832; q.push(A.v([Math.cos(a) * w, y, Math.sin(a) * w], [Math.cos(a), 0.1, Math.sin(a)], uvD(1, i / seg, vv), mul(wood, k > stations.length - 4 ? 0.86 : 0.96 + (R() - 0.5) * 0.05), 0)); } return q; };
    const top = put_(k ? Math.min(1, (y - stations[k - 1][0]) / 1.5) : 0), foot = put_(0); if (was) for (let i = 0; i < seg; i++) A.quad(was[i + 1], was[i], top[i], top[i + 1]); was = foot;                 // (each length wears the picture from its foot)
  });
  const leaf = lin(o.tint || '#aab48c'), old = lin('#a89a68'), K = 6;
  A.blob([0, h + 0.3, 0], [0.5, 0.55, 0.5], 0, () => mul(lin('#6d7350'), 0.5), 0.1, seed);
  for (let i = 0; i < n; i++) {
    const t = i / (n - 1), el0 = 1.40 - 1.98 * t ** 0.92, az = i * 2.39996 + (R() - 0.5) * 0.35, L = r * (t < 0.12 ? 0.74 + t * 2 : 1.02 + (R() - 0.5) * 0.14) * (t > 0.86 ? 0.9 : 1), bend = 0.62 + 0.45 * (1 - Math.abs(t - 0.45) * 1.4) + R() * 0.2, roll = (R() - 0.5) * 0.7, side = [-Math.sin(az), 0, Math.cos(az)], out = [Math.cos(az), 0, Math.sin(az)];
    const tint = mul(mix(leaf, old, clamp((t - 0.84) * 3.2, 0, 0.75)), 0.84 + 0.26 * (1 - t) + R() * 0.1), wide = 0.46 * (r / 4.4) * (0.92 + R() * 0.16); let p = [out[0] * 0.18, h + 0.28 - t * 0.55, out[2] * 0.18], rows = [];
    for (let k = 0; k <= K; k++) {
      const f = k / K, el = el0 - bend * f ** 1.35 * 1.5, d = add(mul(out, Math.cos(el)), [0, Math.sin(el), 0]), up = unit(add(mul(out, -Math.sin(el)), [0, Math.cos(el), 0])), a = roll * f, s = unit(add(mul(side, Math.cos(a)), mul(up, Math.sin(a)))), m = unit(cross(d, s)), lift = (m[1] < 0 ? mul(m, -1) : m), nn = unit(add(mul(out, 0.45 + 0.4 * t), [0, 0.95 - 0.35 * t, 0]));
      const sw = r * (0.05 + 0.62 * f * f); rows.push([-1, 0, 1].map(u => A.v(add(add(p, mul(s, u * wide)), mul(lift, Math.abs(u) * wide * 0.34)), nn, uvD(0, (u + 1) / 2, f), mul(tint, 0.6 + 0.4 * Math.min(1, f * 2.2)), sw))); p = add(p, mul(d, L / K));
    }
    for (let k = 0; k < K; k++) for (let u = 0; u < 2; u++) A.quad(rows[k][u], rows[k][u + 1], rows[k + 1][u + 1], rows[k + 1][u]);
  }
  return placed(A, { ry: o.ry ?? (seed * 1.3) % 6.2832, at: o.at });
}
/** a shrub at o.at, r its radius (leaf: its sprays that much smaller, for one of small leaves: give it the more of them): a mound of leaves — sprays all over it, close together, lying on it and standing out of
    it. (Inside, a small body keeps the light from shining through; it wears the leaves' own picture and colour and is
    half the mound's size: glimpses of it between the sprays are more leaves, not a ball.) */
export function shrubAt(o) {
  const A = Acc(), R = rng(o.seed ?? 3), r = o.r, tint = tintOf(o, TINT.shrub), C = [0, r * 0.6, 0], Rr = [r, r * 0.8, r], n = o.cards ?? 30;
  const shade = p => 0.42 + 0.58 * clamp(0.12 + 0.88 * p[1] / (r * 1.4)), normal = p => unit([(p[0]) / r, (p[1] - C[1]) / Rr[1] + 0.4, p[2] / r]), sway = p => r * 0.5 * clamp(p[1] / (r * 1.4));
  A.blob(C, mul(Rr, 0.56), 0, p => mul(tint, 0.74 * shade(p)), r * 0.2, o.seed ?? 3, 0.02);
  for (let i = 0; i < n; i++) {
    const y = 1 - (i + 0.5) / n * 1.3, rr = Math.sqrt(Math.max(0, 1 - y * y)), ph = i * 2.39996 + R(), dir = [Math.cos(ph) * rr, y, Math.sin(ph) * rr], deep = 0.66 + R() * 0.26;
    const c = [dir[0] * Rr[0] * deep, Math.max(r * 0.16, C[1] + dir[1] * Rr[1] * deep), dir[2] * Rr[2] * deep], rnd = unit([R() - 0.5, R() - 0.5, R() - 0.5]);
    let ex, ey;
    if (i % 3 !== 2) { const m = unit(add(dir, mul(rnd, 0.7))); ex = unit(cross(Math.abs(m[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], m)); ey = cross(m, ex); }
    else { ey = unit(add([dir[0], Math.max(0.2, dir[1]), dir[2]], mul(rnd, 0.35))); ex = unit(cross(ey, rnd)); }
    const size = r * (o.leaf ?? 1) * (0.46 + R() * 0.2), light = 0.84 + R() * 0.26;
    A.card(c, ex, ey, size, size, 'round', R() < 0.5, p => mul(tint, light * shade(p)), normal, sway);
  }
  return placed(A, { ry: R() * 6.2832, at: o.at });
}
/** a tuft of long grass at o.at: r how far it leans out, h how high; thin blades that rise from one place and bend outwards, pale at their tips */
export function tuftAt(o) {
  const A = Acc(), R = rng(o.seed ?? 5), r = o.r, h = o.h, tint = tintOf(o, TINT.shrub), n = o.cards ?? 9;
  for (let i = 0; i < n; i++) {
    const a = i / n * 6.2832 + R() * 0.7, out = [Math.cos(a), 0, Math.sin(a)], side = [-out[2], 0, out[0]], lean = (i % 3 ? 0.42 : 0.12) + R() * 0.3, hw = r * (0.62 + R() * 0.3), H = h * (0.82 + R() * 0.3), up = unit(add([0, 1, 0], mul(out, lean))), l = 0.82 + R() * 0.3, foot = mul(out, r * 0.08), ids = [];
    for (const [v, bend] of [[0, 0], [0.55, 0.06], [1, 0.3]]) for (const u of [-1, 1]) { const p = add(add(foot, mul(up, H * v)), add(mul(side, u * hw * (0.55 + 0.45 * v)), mul(out, r * bend))); p[1] -= h * bend * 0.35; ids.push(A.v(p, unit(add(mul(out, 0.5), [0, 0.8, 0])), uvOf('gum', (u + 1) / 2, 1 - v * 0.96, 4), mul(tint, l * (0.42 + 0.62 * v)), h * 0.6 * v * v)); }
    for (const k of [0, 2]) A.quad(ids[k], ids[k + 1], ids[k + 3], ids[k + 2]);
  }
  return placed(A, { ry: R() * 6.2832, at: o.at });
}
/** a clipped hedge along the box from (x0, y0, z0) to (x1, y1, z1) — not the box: a body with its shoulders rounded and
    its line a little uneven from one arm's length to the next (shears do not cut by a ruler), wearing the mass of
    leaves, and sprays all over it: up both sides, over the shoulders, along the top, at the ends. From no side is a flat
    face or a straight edge to be seen. One call lays a whole run (the body's stations are 0.8 m apart). */
export function hedgeBox(o) {
  const A = Acc(), R = rng(o.seed ?? 5), tint = tintOf(o, TINT.hedge), { x0, y0, z0, x1, y1, z1 } = o, H = y1 - y0;
  const long = x1 - x0 >= z1 - z0, L = long ? x1 - x0 : z1 - z0, hw = (long ? z1 - z0 : x1 - x0) / 2;
  const P = (t, w, y) => (long ? [x0 + t, y0 + y, z0 + hw + w] : [x0 + hw + w, y0 + y, z0 + t]), V = (t, w, y) => (long ? [t, y, w] : [w, y, t]);   // t along, w across from the middle, y up from the foot
  const shade = p => 0.5 + 0.5 * clamp((p[1] - y0) / H), patch = t => 0.9 + 0.2 * (0.5 + 0.5 * Math.sin(t * 0.83 + (o.seed ?? 5)) * Math.cos(t * 0.31 + 1.7));   // (a run is not one green from end to end)
  const SEC = [[1.0, 0.0, 1, 0.15], [1.05, 0.5, 1, 0.3], [0.9, 0.85, 0.7, 0.75], [0.46, 1.0, 0.25, 1]];      // the section's half: half-width, height (of hw, H), the normal's out and up
  const n = Math.max(1, Math.round(L / 0.8)), rings = [];
  for (let i = 0; i <= n; i++) {
    const end = i === 0 || i === n, t = L * i / n + (end ? 0 : (R() - 0.5) * 0.2), kw = (end ? 0.82 : 0.95 + R() * 0.12), kh = (end ? 0.9 : 0.95 + R() * 0.1), ring = [];
    for (let k = 0; k < 8; k++) {
      const s = k < 4 ? 1 : -1, [w, y, no, nu] = SEC[k < 4 ? k : 7 - k], q = P(t, s * w * hw * kw, y * H * kh);
      ring.push(A.v(q, unit(V(0, s * no, nu)), uvOf('mass', i % 2, k % 2, 3), mul(tint, 0.86 * patch(t) * shade(q)), 0));   // (the leaves' picture laid to and fro: about a square of it to each face of the body)
    }
    rings.push(ring);
  }
  for (let i = 0; i < n; i++) for (let k = 0; k < 7; k++) A.quad(rings[i][k], rings[i + 1][k], rings[i + 1][k + 1], rings[i][k + 1]);
  for (const [i, d] of [[0, -1], [n, 1]]) {                                         // its two ends
    const q = P(i ? L : 0, 0, H * 0.45), c = A.v(q, V(d, 0, 0.2), uvOf('mass', 0.5, 0.5, 3), mul(tint, 0.8 * patch(i ? L : 0) * shade(q)), 0);
    for (let k = 0; k < 7; k++) A.tri(c, rings[i][k], rings[i][k + 1]);
  }
  const spray = (c, ex, ey, size, out) => { const light = (0.86 + R() * 0.26) * patch(long ? c[0] - x0 : c[2] - z0); A.card(c, ex, ey, size, size, 'round', R() < 0.5, p => mul(tint, light * shade(p)), () => unit(add(out, [0, 0.7, 0])), p => 0.22 * clamp((p[1] - y0) / H)); };
  const LANES = [[1, 0.42], [1, 0.8], [0, 1.0], [-1, 0.8], [-1, 0.42]];             // up a side, on a shoulder, on top
  let lane = (R() * 5) | 0;
  for (let t = 0.08; t < L - 0.05; t += 0.1 + R() * 0.07, lane = (lane + 2) % 5) {
    const [s, y] = LANES[lane], size = Math.min(0.46, Math.max(0.22, H * 0.4)) * (0.85 + R() * 0.45), yaw = (R() - 0.5) * 0.9, al = V(Math.cos(yaw), Math.sin(yaw) * (s || 1), 0);
    if (s) { const w = s * hw * (y > 0.6 ? 0.86 : 1.02), lean = y > 0.6 ? 0.55 + R() * 0.4 : 0.15 + R() * 0.3; spray(P(t, w, y * H), unit(al), unit(V(0, s * lean, 1)), size, V(0, s, 0)); }
    else { const a = R() * 6.2832; spray(P(t, (R() - 0.5) * hw * 0.8, H * (0.98 + R() * 0.06)), unit(V(Math.cos(a), Math.sin(a), 0)), unit(V(-Math.sin(a) * 0.9, Math.cos(a) * 0.9, 0.42)), size, [0, 1, 0]); }
  }
  for (const [t, d] of [[0.02, -1], [L - 0.02, 1]]) for (let k = 0; k < 3; k++) {    // at each end, leaning out along the run
    const size = Math.min(0.4, Math.max(0.2, H * 0.36)), w = (k - 1) * hw * 0.6;
    spray(P(t, w, H * (0.5 + 0.2 * (k % 2))), unit(V(0, 1, 0)), unit(V(d * (0.3 + R() * 0.3), (R() - 0.5) * 0.3, 1)), size, V(d, 0, 0));
  }
  return placed(A, { at: o.at });
}
/** several plants' geometries as one */
export function mergePlants(all) {
  const list = [], own = []; for (const g of all) { if (g.userData.woods) own.push(g); else { list.push(g); if (g.userData.grown) own.push(g.userData.grown); } }
  let nv = 0, ni = 0; for (const g of list) { nv += g.attributes.position.count; ni += g.index.count; }
  const pos = new Float32Array(nv * 3), nor = new Float32Array(nv * 3), uv = new Float32Array(nv * 2), col = new Float32Array(nv * 3), sw = new Float32Array(nv), idx = new Uint32Array(ni); let vo = 0, io = 0;
  for (const g of list) {
    pos.set(g.attributes.position.array, vo * 3); nor.set(g.attributes.normal.array, vo * 3); uv.set(g.attributes.uv.array, vo * 2); col.set(g.attributes.color.array, vo * 3); sw.set(g.attributes.sway.array, vo);
    const a = g.index.array; for (let i = 0; i < a.length; i++) idx[io + i] = a[i] + vo; io += a.length; vo += g.attributes.position.count; g.dispose();
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.BufferAttribute(pos, 3)); out.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); out.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  out.setAttribute('color', new THREE.BufferAttribute(col, 3)); out.setAttribute('sway', new THREE.BufferAttribute(sw, 1)); out.setIndex(new THREE.BufferAttribute(idx, 1));
  if (own.length) { for (const g of own) g.userData.woods = false; out.userData.grown = mergePlants(own); out.userData.grown.userData.woods = true; } return out;
}
/** what a plant's shape is drawn with: its own sheet when it was grown beforehand */
export const wears = g => (g.userData.woods ? GROWN.woods.material : plantMaterial());
/** the trees grown beforehand among what a site has built, each lot hung on the mesh it was merged with (seen when that is seen) */
export function dressed(group) {
  if (!GROWN.woods) return; const L = []; group.traverse(m => { if (m.isMesh && m.geometry.userData.grown) L.push(m); });
  for (const m of L) { const t = new THREE.Mesh(m.geometry.userData.grown, GROWN.woods.material); m.geometry.userData.grown = null; t.name = (m.name || 'plants') + ' grown'; t.castShadow = m.castShadow; t.receiveShadow = false; t.matrixAutoUpdate = false; t.updateMatrix(); t.matrixWorldNeedsUpdate = true; m.add(t); }
}
/* (columbia-park) the pieces a place takes to grow its own trees of the same leaves and light: the builder, where it is set down, a sheet of sprays that keeps its cover from far, the material */
export { Acc, placed, sheetOf, mipChain, leavesOf };
