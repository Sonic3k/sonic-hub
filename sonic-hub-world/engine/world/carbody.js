/* His car seen from outside: a black 2014 Toyota Camry SE. Its body is measured: six of the photographs in his album
   (usa/camry-2014: front, back, one side, three corners) solved together, thirty points of the body seen in two to four
   of them each, misses of two dots in 1200; the scale is the maker's 2.775 m between the axles, the height its 1.471 m.
   What is drawn on it (seams, lamps, grilles, windows) goes by the same points. No badge, no names, blank plates.

   The skin is three nets: the side with nose and tail round their corners, the top (hood, lid), the house of glass; one
   picture lies on them, drawn here (`picture`): colour, and beside it how glossy and how metallic each dot is.

   buildCarBody() → a group, its local x the way the nose points, y up, its middle on the ground at the origin; `pick`
   lists what a tap may hit. */
import * as THREE from 'three';
import { mergeGeoms } from '../kit.js';
import { line } from './carloft.js';

const lerp = (a, b, t) => a + (b - a) * t, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), smooth = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
const AXF = 1.455, AXR = -1.32, TYRE = 0.325, ARCH = 0.392;

/* ── the lines of the body (metres) ── */
/** the nose and the tail on the car's middle, by height */
const NOSE = line([[0.16, 2.31], [0.22, 2.365], [0.30, 2.395], [0.365, 2.4025], [0.44, 2.395], [0.51, 2.375], [0.573, 2.345], [0.673, 2.305], [0.744, 2.285], [0.775, 2.262], [0.82, 2.21]]);
const TAIL = line([[0.20, -2.22], [0.25, -2.28], [0.333, -2.345], [0.45, -2.395], [0.55, -2.4025], [0.64, -2.40], [0.70, -2.388], [0.722, -2.372], [0.75, -2.352], [0.895, -2.318], [0.935, -2.338], [0.975, -2.345], [1.05, -2.33], [1.085, -2.322], [1.12, -2.30]]);
/** half its width by height, between the wheels */
const WIDE = line([[0.18, 0.862], [0.30, 0.886], [0.45, 0.899], [0.58, 0.906], [0.70, 0.905], [0.80, 0.893], [0.875, 0.872], [0.935, 0.845], [1.0, 0.80], [1.08, 0.745], [1.13, 0.70]]);
/** how far behind the nose (ahead of the tail) the skin lies where it is t of its half width out: low down, and at the lamps */
const FRONT = [line([[0, 0], [0.09, 0.007], [0.18, 0.040], [0.272, 0.090], [0.47, 0.165], [0.663, 0.240], [0.79, 0.285], [0.88, 0.34], [0.95, 0.43], [0.985, 0.54], [1, 0.74]]), line([[0, 0], [0.09, 0.006], [0.18, 0.022], [0.30, 0.055], [0.427, 0.096], [0.56, 0.135], [0.697, 0.172], [0.80, 0.235], [0.88, 0.34], [0.93, 0.45], [0.97, 0.60], [1, 0.90]])];
const BACK = [line([[0, 0], [0.15, 0.006], [0.4, 0.040], [0.68, 0.120], [0.84, 0.19], [0.92, 0.27], [0.97, 0.40], [1, 0.62]]), line([[0, 0], [0.2, 0.004], [0.41, 0.018], [0.59, 0.065], [0.81, 0.13], [0.88, 0.205], [0.965, 0.314], [1, 0.60]])];
/** the shoulder: along the sides by x; round the corners by t */
const SHOULDER = line([[-1.86, 1.078], [-1.79, 1.086], [-1.5, 1.086], [-1.26, 1.077], [-0.9, 1.066], [-0.535, 1.038], [-0.145, 1.01], [0.52, 0.968], [0.87, 0.95], [1.08, 0.946], [1.3, 0.915], [1.5, 0.878], [1.7, 0.842], [1.87, 0.812]]), SF = line([[0, 0.768], [0.56, 0.766], [0.8, 0.782], [0.92, 0.798], [1, 0.812]]), SB = line([[0, 1.092], [0.41, 1.092], [0.81, 1.085], [0.93, 1.072], [1, 1.078]]);
/** the middle of the hood, of the glass and the roof, of the lid; and the edges of the glass and the roof: [x, y], [x, half their width] */
const HOOD = line([[1.08, 1.04], [1.3, 1.01], [1.48, 0.985], [1.63, 0.96], [1.78, 0.925], [1.93, 0.88], [2.08, 0.828], [2.2, 0.785], [2.27, 0.768]]), LID = line([[-2.33, 1.092], [-2.30, 1.104], [-2.24, 1.112], [-2.16, 1.122], [-2.0, 1.142], [-1.80, 1.166]]);
const TOP = line([[-1.86, 1.155], [-1.68, 1.262], [-1.525, 1.332], [-1.37, 1.388], [-1.22, 1.425], [-1.06, 1.452], [-0.91, 1.465], [-0.6, 1.471], [-0.3, 1.471], [0, 1.462], [0.15, 1.441], [0.30, 1.406], [0.46, 1.355], [0.61, 1.285], [0.76, 1.205], [0.92, 1.115], [1.08, 1.03], [1.13, 1.0]]);
const EDGE = line([[-1.86, 1.10], [-1.79, 1.124], [-1.4, 1.292], [-1.047, 1.404], [-0.6, 1.43], [-0.2, 1.428], [0.1, 1.39], [0.294, 1.344], [0.6, 1.208], [0.85, 1.09], [1.08, 0.984], [1.13, 0.96]]), EDGEW = line([[-1.86, 0.66], [-1.79, 0.651], [-1.4, 0.59], [-1.047, 0.519], [-0.6, 0.522], [-0.2, 0.53], [0.1, 0.535], [0.294, 0.54], [0.6, 0.605], [0.85, 0.66], [1.08, 0.706], [1.13, 0.715]]);
const low = y => 1 - smooth((y - 0.45) / 0.18), lowB = y => 1 - smooth((y - 0.58) / 0.2);

/* ── the columns of the side's net: from the middle of the nose round to the middle of the tail. A flank's column stands at one x; round a corner one is so much of the way (`e`) from the middle to where the flank begins ── */
const XF = 1.87, XB = -1.86, COLS = [];
for (const e of [0, 0.09, 0.18, 0.27, 0.36, 0.45, 0.54, 0.62, 0.70, 0.77, 0.83, 0.88, 0.925, 0.965]) COLS.push({ e, end: 1 });
{ const X = new Set([XF, 1.05, 1.0, -0.88, -1.76, -1.80, XB]); for (const a of [AXF, AXR]) for (let i = 0; i <= 14; i++) X.add(+(a - Math.cos(i / 14 * Math.PI) * ARCH).toFixed(4)); for (let x = 0.8; x > -0.85; x -= 0.25) X.add(+x.toFixed(3)); for (const x of [...X].sort((a, b) => b - a)) COLS.push({ x }); }
for (const e of [0.965, 0.92, 0.87, 0.81, 0.74, 0.66, 0.57, 0.47, 0.37, 0.27, 0.18, 0.09, 0]) COLS.push({ e, end: -1 });
/** how far out of its half width the skin is, d behind the nose (ahead of the tail) at height y; and back */
const deep = (front, t, y) => (front ? lerp(FRONT[1](t), FRONT[0](t), low(y)) : lerp(BACK[1](t), BACK[0](t), lowB(y)));
const out = (front, d, y) => { let a = 0, b = 1; if (d >= deep(front, 1, y)) return 1; for (let i = 0; i < 22; i++) { const m = (a + b) / 2; if (deep(front, m, y) < d) a = m; else b = m; } return a; };
/** a point of the side, column c, at height y */
function side(c, y) {
  const w = WIDE(y); if (!c.end) return [c.x, y, w * (c.x > 0 ? out(true, NOSE(y) - c.x, y) : out(false, c.x - TAIL(y), y))];
  const f = c.end > 0, t = c.e * out(f, f ? NOSE(y) - XF : XB - TAIL(y), y), d = deep(f, t, y); return [f ? NOSE(y) - d : TAIL(y) + d, y, w * t];
}
const top = c => (!c.end ? SHOULDER(c.x) : c.end > 0 ? SF(c.e) : SB(c.e));
/** its underside: the lip, the sill, an arch over each wheel */
const under = (c, x) => { let y = !c.end ? 0.222 : c.end > 0 ? lerp(0.165, 0.2, smooth((c.e - 0.6) / 0.4)) : lerp(0.325, 0.245, smooth(c.e / 0.8)); for (const a of [AXF, AXR]) { const d = Math.abs(x - a); if (d < ARCH) y = Math.max(y, TYRE + Math.sqrt(ARCH * ARCH - d * d)); } return y; };
/* how far along the skin each column lies (at 0.6 m): the picture's across */
{ let s = 0, was = null; for (const c of COLS) { const p = side(c, 0.6); if (was) s += Math.hypot(p[0] - was[0], p[2] - was[2]); c.s = s; was = p; } }
const LONG = COLS[COLS.length - 1].s, flanks = COLS.filter(c => !c.end); const fronts = [...COLS.filter(c => c.end > 0), { ...flanks[0], e: 1 }], backs = [{ ...flanks[flanks.length - 1], e: 1 }, ...COLS.filter(c => c.end < 0)];
const between = (L, key, v) => { let i = 0; const up = L[1][key] > L[0][key]; while (i < L.length - 2 && (up ? L[i + 1][key] < v : L[i + 1][key] > v)) i++; const a = L[i], b = L[i + 1]; return lerp(a.s, b.s, (v - a[key]) / (b[key] - a[key])); };
const sx = x => between(flanks, 'x', x), round_ = (L, front, z, y) => { const t = z / WIDE(y), m = out(front, front ? NOSE(y) - XF : XB - TAIL(y), y); return t <= m ? between(L, 'e', t / m) : sx(front ? NOSE(y) - deep(true, t, y) : TAIL(y) + deep(false, t, y)); }, sf = (z, y) => round_(fronts, true, z, y), sb = (z, y) => round_(backs, false, z, y);

/* ── the picture: 2048 by 1024; the side and the glass beside it above, the top below ── */
const PW = 2048, PH = 1024, K = (PW - 12) / LONG, AT = [6, 6], TOPAT = [10, 506], KT = 430;
const pa = (s, y) => [AT[0] + s * K, AT[1] + (1.49 - y) * K], pt = (x, z) => [TOPAT[0] + (2.30 - x) * KT, TOPAT[1] + Math.abs(z) * KT];
const uvOf = p => [p[0] / PW, 1 - p[1] / PH];
function picture() {
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c.getContext('2d'); }, C = mk(PW, PH), M = mk(PW, PH);
  /* a stuff: its colour; its clear coat, roughness, metal (0…1) */
  const S = {
    paint: ['#13232c', 1, 0.30, 0.6], black: ['#0c0d0f', 0.1, 0.62, 0], gloss: ['#0a0b0d', 0.9, 0.22, 0], seam: ['#030405', 0, 0.9, 0], chrome: ['#c3c8cd', 0.6, 0.16, 1], glass: ['#0d1317', 1, 0.05, 0.05], tint: ['#07090b', 0.5, 0.08, 0],
    lamp: ['#353c43', 1, 0.16, 0.5], bowl: ['#b9c0c6', 1, 0.12, 0.9], lens: ['#10151a', 1, 0.05, 0.2], amber: ['#d2611a', 1, 0.2, 0.05], red: ['#b10d14', 1, 0.16, 0], deep: ['#75070c', 1, 0.16, 0], white: ['#aeb4b6', 1, 0.16, 0.5], plate: ['#ecebe4', 0.2, 0.5, 0],
  }, orm = s => `rgb(${s.slice(1).map(v => Math.round(255 * v)).join(',')})`, both = fn => { fn(C, s => s[0]); fn(M, orm); };
  const trace = (g, P, shut) => { g.beginPath(); P.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](p[0], p[1])); if (shut) g.closePath(); };
  const round = (P, n = 6) => { const O = []; for (let i = 0; i < P.length - 1; i++) { const p0 = P[Math.max(0, i - 1)], p1 = P[i], p2 = P[i + 1], p3 = P[Math.min(P.length - 1, i + 2)]; for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t; O.push([0, 1].map(q => 0.5 * (2 * p1[q] + (p2[q] - p0[q]) * t + (2 * p0[q] - 5 * p1[q] + 4 * p2[q] - p3[q]) * t2 + (3 * p1[q] - p0[q] - 3 * p2[q] + p3[q]) * t3))); } } O.push(P[P.length - 1]); return O; };
  const fill = (P, s) => both((g, c) => { trace(g, P, true); g.fillStyle = c(S[s]); g.fill(); }), stroke = (P, w, s, shut = false, a = 1) => both((g, c) => { trace(g, P, shut); g.globalAlpha = a; g.lineWidth = w; g.lineJoin = g.lineCap = 'round'; g.strokeStyle = c(S[s]); g.stroke(); g.globalAlpha = 1; });
  const disc = (p, r, s, rx = 1) => both((g, c) => { g.beginPath(); g.ellipse(p[0], p[1], r * rx, r, 0, 0, 7); g.fillStyle = c(S[s]); g.fill(); });
  const clip = (P, fn) => { for (const g of [C, M]) { g.save(); trace(g, P, true); g.clip(); } fn(); for (const g of [C, M]) g.restore(); };
  both((g, c) => { g.fillStyle = c(S.paint); g.fillRect(0, 0, PW, PH); });
  const X = (x, y) => pa(sx(x), y), F = (z, y) => (z ? pa(sf(z, y), y) : [-10, pa(0, y)[1]]), B = (z, y) => (z ? pa(sb(z, y), y) : [PW + 10, pa(0, y)[1]]), T = (x, z) => (z ? pt(x, z) : [pt(x, 0)[0], TOPAT[1] - 14]), cm = K / 100;   // (what lies on the middle is drawn on past it: the two sides meet there)
  /* a shut line: dark, its lower lip catching the light */
  const shut = (P, w = 0.55) => { const R = round(P); C.save(); C.globalAlpha = 0.35; C.lineWidth = 0.5 * cm; C.strokeStyle = '#5c7480'; trace(C, R.map(p => [p[0] + 0.45 * cm, p[1] + 0.45 * cm]), false); C.stroke(); C.restore(); stroke(R, w * cm, 'seam'); };
  // the doors, the filler's side left out (it is on one side only)
  shut([X(1.022, 0.962), X(1.034, 0.815), X(1.03, 0.552), X(1.005, 0.394), X(0.953, 0.312), X(0.86, 0.298), X(0.4, 0.297), X(-0.125, 0.301)]); shut([X(-0.142, 1.005), X(-0.119, 0.828), X(-0.112, 0.566), X(-0.125, 0.301)]);
  shut([X(-0.125, 0.301), X(-0.55, 0.303), X(-0.786, 0.317), X(-0.902, 0.39), X(-1.053, 0.577), X(-1.202, 0.789), X(-1.258, 1.036), X(-1.262, 1.07)]);
  stroke(round([X(0.95, 0.262), X(0, 0.262), X(-0.85, 0.262)]), 0.35 * cm, 'seam', false, 0.6);
  // where the bumpers meet the wings
  shut([F(0.80, 0.712), X(1.735, 0.63)], 0.4); shut([X(-1.62, 0.668), X(-1.80, 0.69), B(0.86, 0.74), B(0.775, 0.862)], 0.4);
  // behind the handles
  for (const [x, y] of [[-1.08, 0.929], [0.017, 0.870]]) both((g, c) => { const p = X(x, y); g.beginPath(); g.ellipse(p[0], p[1] + 0.4 * cm, 5.4 * cm, 3.0 * cm, 0, 0, 7); g.fillStyle = c(S.gloss); g.globalAlpha = 0.75; g.fill(); g.globalAlpha = 1; });
  // the windows: one opening, a bright line round it, a black pillar and a divider
  const sill = [[-1.262, 1.077], [-0.904, 1.066], [-0.535, 1.038], [-0.145, 1.01], [0.2, 0.99], [0.522, 0.968], [0.866, 0.950], [1.02, 0.951]], head = [[1.02, 0.951], [0.945, 1.012], [0.809, 1.084], [0.646, 1.173], [0.483, 1.262], [0.321, 1.32], [0.132, 1.363], [-0.111, 1.392], [-0.407, 1.404], [-0.704, 1.399], [-0.812, 1.37], [-0.976, 1.286], [-1.142, 1.171], [-1.262, 1.077]].map(q => X(q[0], q[1]));
  const loop = [...round(sill.map(q => X(q[0], q[1]))), ...round(head)]; fill(loop, 'tint');
  clip(loop, () => {
    const g = C.createLinearGradient(0, X(0, 1.4)[1], 0, X(0, 0.98)[1]); g.addColorStop(0, 'rgba(70,88,98,.16)'); g.addColorStop(1, 'rgba(70,88,98,0)'); C.fillStyle = g; C.fillRect(0, 0, PW, 500);
    fill([[-0.258, 1.41], [-0.15, 1.41], [-0.063, 0.99], [-0.221, 1.0]].map(q => X(...q)), 'gloss'); stroke([X(-0.929, 1.37), X(-0.892, 1.05)], 2.4 * cm, 'gloss'); fill([[1.04, 0.94], [0.79, 0.94], [0.815, 1.09]].map(q => X(...q)), 'black');
  });
  stroke(loop, 1.1 * cm, 'chrome', true); stroke(loop.map(p => [p[0], p[1] + 0.9 * cm]), 0.4 * cm, 'seam', true, 0.5);
  // ── the nose: the grille, black honeycomb under the painted bar
  const comb = (P, r) => { fill(P, 'black'); clip(P, () => { const xs = P.map(p => p[0]), ys = P.map(p => p[1]), w = r * Math.sqrt(3); let j = 0; for (let y = Math.min(...ys) - r; y < Math.max(...ys) + r; y += r * 1.5, j++) for (let x = Math.min(...xs) - w + (j % 2) * w / 2; x < Math.max(...xs) + w; x += w) both((g, c) => { g.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI / 6 + k * Math.PI / 3; g[k ? 'lineTo' : 'moveTo'](x + r * 0.96 * Math.cos(a), y + r * 0.96 * Math.sin(a)); } g.closePath(); g.lineWidth = 0.34 * cm; g.strokeStyle = g === C ? '#1b1f22' : c(S.gloss); g.stroke(); }); }); };
  const grille = [...round([F(0, 0.642), F(0.1, 0.655), F(0.2, 0.679), F(0.30, 0.70), F(0.392, 0.708)]), F(0.402, 0.678), ...round([F(0.385, 0.645), F(0.33, 0.622), F(0.221, 0.592), F(0.12, 0.578), F(0, 0.573)])]; comb(grille, 1.45 * cm); stroke(grille.slice(24), 0.7 * cm, 'gloss');
  shut([F(0, 0.752), F(0.2, 0.75), F(0.344, 0.748), F(0.45, 0.752)], 0.6);
  // the lower grille, its ducts with the bright strip, the fog lamps in their black corners
  fill([F(0, 0.36), F(0.164, 0.357), F(0.192, 0.225), F(0, 0.215)], 'black'); for (let k = 0; k < 4; k++) stroke([F(0, 0.34 - k * 0.032), F(0.17 + k * 0.005, 0.338 - k * 0.032)], 0.5 * cm, 'gloss');
  const duct = [F(0.225, 0.378), F(0.45, 0.386), F(0.60, 0.388), F(0.585, 0.262), F(0.40, 0.252), F(0.235, 0.262)]; fill(duct, 'black'); clip(duct, () => { for (let k = 0; k < 4; k++) stroke([F(0.22, 0.358 - k * 0.028), F(0.61, 0.366 - k * 0.028)], 0.45 * cm, 'gloss'); });
  fill([F(0.60, 0.392), F(0.70, 0.436), F(0.80, 0.452), F(0.785, 0.29), F(0.64, 0.262), F(0.592, 0.285)], 'black'); stroke(round([F(0.597, 0.338), F(0.42, 0.330), F(0.245, 0.327)]), 1.1 * cm, 'chrome');
  { const p = F(0.705, 0.366); disc(p, 5.4 * cm, 'chrome', 1.08); disc(p, 4.5 * cm, 'gloss', 1.08); disc([p[0] + 0.3 * cm, p[1]], 3.5 * cm, 'lamp', 1.08); disc([p[0] + 0.5 * cm, p[1] - 0.5 * cm], 2.2 * cm, 'bowl', 1.08); }
  { const P = [F(0, 0.515), F(0.155, 0.515), F(0.155, 0.362), F(0, 0.362)]; fill(P, 'black'); fill([F(0, 0.509), F(0.149, 0.509), F(0.149, 0.368), F(0, 0.368)], 'plate'); }
  // the headlamps
  { const P = round([[0.807, 0.808], [0.76, 0.806], [0.68, 0.797], [0.58, 0.784], [0.487, 0.766], [0.438, 0.715], [0.382, 0.632], [0.46, 0.630], [0.55, 0.626], [0.624, 0.628], [0.69, 0.645], [0.74, 0.675], [0.795, 0.713], [0.812, 0.76], [0.807, 0.808]].map(q => F(...q)), 3); fill(P, 'lamp');
    clip(P, () => {
      { const g = C.createLinearGradient(0, F(0.6, 0.80)[1], 0, F(0.6, 0.63)[1]); g.addColorStop(0, '#8b959c'); g.addColorStop(0.45, '#59636a'); g.addColorStop(1, '#23282c'); C.fillStyle = g; C.fillRect(0, 0, PW, 500); }
      fill([F(0.83, 0.695), F(0.62, 0.655), F(0.36, 0.645), F(0.36, 0.60), F(0.83, 0.60)], 'gloss');                                       // (its floor lies in the dark)
      fill([F(0.83, 0.82), F(0.782, 0.82), F(0.772, 0.70), F(0.83, 0.70)], 'amber'); stroke([F(0.795, 0.80), F(0.79, 0.71)], 0.4 * cm, 'deep', false, 0.4);
      fill([F(0.778, 0.79), F(0.735, 0.79), F(0.728, 0.69), F(0.768, 0.70)], 'white'); for (let k = 0; k < 5; k++) stroke([F(0.774 - k * 0.008, 0.79), F(0.766 - k * 0.008, 0.695)], 0.2 * cm, 'lamp', false, 0.8);
      const p = F(0.658, 0.716); disc(p, 4.6 * cm, 'gloss'); disc(p, 4.0 * cm, 'bowl'); disc(p, 3.3 * cm, 'gloss'); disc(p, 2.8 * cm, 'lens'); disc([p[0] - 0.7 * cm, p[1] - 0.8 * cm], 0.8 * cm, 'bowl');
      fill(round([F(0.606, 0.785), F(0.584, 0.72), F(0.540, 0.650), F(0.528, 0.650), F(0.572, 0.725), F(0.594, 0.782)]), 'bowl');
      fill([F(0.565, 0.765), F(0.492, 0.752), F(0.425, 0.672), F(0.505, 0.668)], 'white'); for (let k = 0; k < 7; k++) stroke([F(0.556 - k * 0.017, 0.764 - k * 0.010), F(0.502 - k * 0.013, 0.669)], 0.25 * cm, k % 2 ? 'lens' : 'lamp', false, 0.8); stroke([F(0.55, 0.735), F(0.46, 0.715)], 0.25 * cm, 'lamp', false, 0.7);
      stroke(round([F(0.79, 0.803), F(0.7, 0.797), F(0.6, 0.783), F(0.49, 0.762), F(0.435, 0.705), F(0.39, 0.64)]), 0.6 * cm, 'bowl', false, 0.7);
    }); stroke(P, 0.5 * cm, 'seam', true, 0.8); }
  // ── the tail: the lid, the plate's place, the lamps, the black below
  fill([B(0, 0.905), B(0.263, 0.90), B(0.252, 0.743), B(0, 0.735)], 'gloss'); fill([B(0, 0.891), B(0.152, 0.891), B(0.152, 0.749), B(0, 0.749)], 'plate');
  shut([B(0.615, 1.083), B(0.612, 1.02)]); shut([B(0.51, 0.80), B(0.485, 0.75), B(0.42, 0.727), B(0.2, 0.72), B(0, 0.718)], 0.7); stroke(round([B(0.58, 0.955), B(0.3, 0.972), B(0, 0.978)]), 0.35 * cm, 'seam', false, 0.5);
  { const P = round([[0.772, 1.012], [0.729, 1.021], [0.62, 1.016], [0.50, 1.013], [0.399, 1.006], [0.365, 0.965], [0.336, 0.912], [0.46, 0.905], [0.588, 0.893], [0.555, 0.85], [0.508, 0.797], [0.62, 0.815], [0.72, 0.835], [0.758, 0.87], [0.79, 0.95], [0.772, 1.012]].map(q => B(...q)), 3); fill(P, 'red');
    clip(P, () => { fill([B(0.408, 0.99), B(0.60, 0.998), B(0.60, 0.925), B(0.362, 0.925)], 'white'); fill([B(0.626, 0.998), B(0.735, 1.0), B(0.735, 0.932), B(0.626, 0.925)], 'white'); for (let k = 0; k < 9; k++) stroke([B(0.39 + k * 0.024, 0.99), B(0.385 + k * 0.024, 0.925)], 0.35 * cm, k % 2 ? 'lamp' : 'bowl', false, 0.6); for (let k = 0; k < 5; k++) stroke([B(0.64 + k * 0.022, 0.997), B(0.64 + k * 0.022, 0.928)], 0.35 * cm, 'lamp', false, 0.6);
      stroke([B(0.612, 1.02), B(0.606, 0.89)], 0.6 * cm, 'seam'); stroke([B(0.743, 1.0), B(0.735, 0.85)], 0.9 * cm, 'white', false, 0.85); fill([B(0.61, 0.915), B(0.73, 0.922), B(0.725, 0.85), B(0.55, 0.82)], 'deep'); }); stroke(P, 0.5 * cm, 'seam', true, 0.8); }
  fill([B(0.19, 0.335), B(0.40, 0.352), B(0.60, 0.347), B(0.56, 0.30), B(0.22, 0.285)], 'black');
  // ── the top: the hood's shut line, the black strip under the windscreen with its two wipers, the glass, the lid
  shut([T(1.12, 0.735), T(1.4, 0.742), T(1.72, 0.735), T(1.93, 0.665), T(2.06, 0.55)], 0.6); fill([T(1.10, 0), T(1.10, 0.715), T(1.165, 0.71), T(1.215, 0.4), T(1.23, 0)], 'black');
  const screen = [T(1.12, 0), T(1.105, 0.35), T(1.07, 0.69), T(0.60, 0.592), T(0.305, 0.528), T(0.33, 0.25), T(0.335, 0)], rear = [T(-1.03, 0), T(-1.035, 0.3), T(-1.06, 0.505), T(-1.40, 0.575), T(-1.785, 0.636), T(-1.835, 0.35), T(-1.845, 0)];
  for (const P of [screen, rear]) { fill(P, 'gloss'); const c = P.reduce((a, p) => [a[0] + p[0] / P.length, a[1] + p[1] / P.length], [0, 0]); fill(P.map(p => [p[0] + (c[0] - p[0]) * 0.055, p[1] < T(0, 0.02)[1] ? p[1] : p[1] + (c[1] - p[1]) * 0.09]), 'glass'); }
  for (const [a, b] of [[[1.15, 0.05], [1.06, 0.55]], [[1.15, 0.62], [1.08, 0.12]]]) stroke([T(...a), T(...b)], 1.3 * KT / 100, 'black');
  shut([T(-1.83, 0.655), T(-2.0, 0.64), T(-2.2, 0.625)], 0.6); stroke([T(-1.86, 0), T(-1.855, 0.35), T(-1.83, 0.655)], 0.5 * KT / 100, 'seam');
  const tex = (g, srgb) => { const t = new THREE.CanvasTexture(g.canvas); t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = 4; return t; };
  const half = mk(PW / 2, PH / 2); half.drawImage(M.canvas, 0, 0, PW / 2, PH / 2); return { map: tex(C, true), orm: tex(half, false) };
}

export function buildCarBody() {
  const parts = { skin: [], trim: [], chrome: [], tyre: [], rim: [], glass: [] };
  /* a net of points with their places on the picture; s −1: the other side, the same net in a glass */
  const net = (rows, uv, s, mat = 'skin', flip = false) => {
    const m = rows.length, n = rows[0].length, P = new Float32Array(3 * m * n), U = new Float32Array(2 * m * n), I = [];
    rows.forEach((r, i) => r.forEach((p, j) => { P.set([p[0], p[1], s * p[2]], 3 * (i * n + j)); if (uv) U.set(uvOf(uv(i, j, p)), 2 * (i * n + j)); }));
    for (let i = 0; i < m - 1; i++) for (let j = 0; j < n - 1; j++) { const a = i * n + j, b = a + 1, c = a + n, d = c + 1; if ((s > 0) !== flip) I.push(a, c, b, b, c, d); else I.push(a, b, c, b, d, c); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); { const N = g.attributes.normal; for (let i = 0; i < m * n; i++) if (Math.abs(P[3 * i + 2]) < 1e-6 && mat === 'skin') { const a = N.getX(i), b = N.getY(i), l = Math.hypot(a, b) || 1; N.setXYZ(i, a / l, b / l, 0); } } parts[mat].push(g);      // (on the car's middle the skin faces neither side)
  };
  const V = [0, 0.05, 0.12, 0.2, 0.29, 0.38, 0.47, 0.56, 0.65, 0.74, 0.82, 0.89, 0.945, 0.98, 1];
  const wall = COLS.map(c => { const y1 = top(c), x0 = side(c, 0.35)[0], y0 = under(c, x0); return V.map(v => side(c, lerp(y0, y1, v))); });
  const hoods = COLS.filter(c => c.end > 0 || c.x > 1.04), lids = COLS.filter(c => c.end < 0 || c.x < -1.79), W = [1, 0.985, 0.95, 0.88, 0.78, 0.65, 0.5, 0.35, 0.18, 0];
  const over = (L, mid, pow) => L.map(c => { const p = side(c, top(c)), h = Math.max(p[1], mid(p[0])); return W.map(w => [p[0], h - (h - p[1]) * Math.pow(w, pow), p[2] * w]); });
  const xs = []; for (let i = 0; i <= 34; i++) xs.push(lerp(1.13, -1.86, i / 34));
  /* the house of glass at x: from the shoulder up the side (leaning in as the panes do), round the rail, over the roof */
  const house = xs.map(x => { const y0 = SHOULDER(x) - 0.004, z0 = WIDE(y0) - 0.004, ye = Math.max(y0 + 0.004, EDGE(x)), zr = EDGEW(x), yc = Math.max(ye, TOP(x)), hr = Math.min(0.028, (ye - y0) * 0.16), yt = ye - hr, zt = Math.max(zr + 0.012, z0 - 0.5 * (yt - y0) - 0.12 * (yt - y0) ** 2), R = [];
    for (const f of [0, 0.3, 0.6, 0.85, 1]) R.push([x, lerp(y0, yt, f), lerp(z0, zt, f)]); for (const f of [0.35, 0.65, 0.88]) { const a = f * Math.PI / 2; R.push([x, yt + hr * Math.sin(a), zr + (zt - zr) * Math.cos(a)]); } R.push([x, ye, zr]); for (const w of [0.85, 0.65, 0.42, 0.2, 0]) R.push([x, ye + (yc - ye) * (1 - w * w), zr * w]); return R; });
  for (const s of [1, -1]) {
    net(wall, (i, j, p) => pa(COLS[i].s, p[1]), s, 'skin', true); net(over(hoods, HOOD, 2.3), (i, j, p) => pt(p[0], p[2]), s, 'skin', true); net(over(lids, LID, 3), (i, j, p) => pt(p[0], p[2]), s, 'skin', true);
    net(house.map(r => r.slice(0, 9)), (i, j, p) => pa(sx(clamp(xs[i], -1.84, 1.72)), p[1]), s, 'skin', true); net(house.map(r => r.slice(8)), (i, j, p) => pt(p[0], p[2]), s, 'skin', true);
    /* the mirror: a shell that narrows to its foot, its glass behind */
    { const c = [0.80, 1.045, 0.955], R = []; for (let i = 0; i <= 8; i++) { const f = i / 8, a = f * Math.PI / 2; R.push(Array.from({ length: 13 }, (_, j) => { const b = j / 12 * 2 * Math.PI, k = Math.cos(a), o = Math.cos(b), e = Math.sin(b); return [c[0] - 0.045 + 0.135 * Math.sin(a), c[1] + 0.078 * k * e * (1 + 0.12 * o), c[2] + 0.125 * k * o]; })); } net(R, () => pt(-0.4, 0.2), s, 'skin', false); net([R[0], R[0].map(() => [c[0] - 0.047, c[1], c[2]])], null, s, 'glass'); }
    net([[[0.86, 0.985, 0.80], [0.80, 1.0, 0.80]], [[0.85, 1.0, 0.90], [0.79, 1.02, 0.90]]], null, s, 'trim', true); net([[[0.86, 0.965, 0.80], [0.80, 0.98, 0.80]], [[0.85, 0.985, 0.90], [0.79, 1.0, 0.90]]], null, s, 'trim');
    /* the handles */
    for (const [x, y] of [[-1.08, 0.935], [0.017, 0.876]]) { const z = WIDE(y), R = [-1, -0.8, 0, 0.8, 1].map(f => [[x + 0.105 * f, y - 0.017 * (1 - 0.3 * f * f), z - 0.004], [x + 0.105 * f, y - 0.006, z + 0.030 * (1 - f ** 4)], [x + 0.105 * f, y + 0.010, z + 0.028 * (1 - f ** 4)], [x + 0.105 * f, y + 0.017 * (1 - 0.3 * f * f), z - 0.004]]); net(R, () => pt(-0.4, 0.2), s, 'skin', false); }
    /* the arches' insides */
    for (const a of [AXF, AXR]) { const R = Array.from({ length: 15 }, (_, i) => { const q = i / 14 * Math.PI, x = a - Math.cos(q) * ARCH, y = TYRE + Math.sin(q) * ARCH; return [[x, y, WIDE(y) * 0.985], [x, y, 0.52]]; }); net(R, null, s, 'trim', true); net(R.map(r => [r[1], [a, TYRE, 0.52]]), null, s, 'trim', true); for (const e of [-1, 1]) net([[[a + e * ARCH, TYRE + 0.01, 0.86], [a + e * ARCH, TYRE + 0.01, 0.52]], [[a + e * ARCH, 0.2, 0.845], [a + e * ARCH, 0.2, 0.52]]], null, s, 'trim', e > 0); }
    wheels(s);
  }
  /* a wheel: the tyre, a bright rim with a lip, five broad spokes with a rib along each edge, the nuts */
  function wheels(s) {
    const seg = 32, ring = (a, r, z) => Array.from({ length: seg + 1 }, (_, i) => { const t = i / seg * 2 * Math.PI; return [a + Math.cos(t) * r, TYRE + Math.sin(t) * r, z]; }), zo = 0.872;
    for (const a of [AXF, AXR]) {
      net([ring(a, 0.30, 0.655), ring(a, TYRE, 0.675), ring(a, TYRE, zo - 0.022), ring(a, TYRE * 0.985, zo - 0.005), ring(a, 0.29, zo + 0.004), ring(a, 0.247, zo - 0.004), ring(a, 0.236, zo - 0.016)], null, s, 'tyre', true);
      net([ring(a, 0.238, zo - 0.012), ring(a, 0.232, zo - 0.006), ring(a, 0.222, zo - 0.012), ring(a, 0.214, zo - 0.06), ring(a, 0.206, zo - 0.19)], null, s, 'rim', true); net([ring(a, 0.21, zo - 0.185), ring(a, 0.0, zo - 0.185)], null, s, 'trim', true);
      net([ring(a, 0.15, zo - 0.115), ring(a, 0.05, zo - 0.115)], null, s, 'rim', true);                                                                  // (the disc of the brake behind)
      for (let k = 0; k < 5; k++) {
        const t = Math.PI / 2 + k * 2 * Math.PI / 5 + (a < 0 ? Math.PI : 0), R = [math => 0]; R.length = 0;
        for (const [r, w, z] of [[0.03, 0.036, -0.022], [0.07, 0.041, -0.018], [0.13, 0.043, -0.011], [0.19, 0.047, -0.007], [0.226, 0.058, -0.008]]) R.push([[-w, -0.035], [-w, 0], [-w * 0.72, 0.003], [-w * 0.5, -0.004], [0, -0.005], [w * 0.5, -0.004], [w * 0.72, 0.003], [w, 0], [w, -0.035]].map(([u, d]) => [a + Math.cos(t) * r - Math.sin(t) * u, TYRE + Math.sin(t) * r + Math.cos(t) * u, zo + z + d]));
        net(R, null, s, 'rim'); const n = t + Math.PI / 5, c = [a + Math.cos(n) * 0.057, TYRE + Math.sin(n) * 0.057, zo - 0.020], q = Array.from({ length: 9 }, (_, i) => [c[0] + Math.cos(i / 8 * 6.2832) * 0.011, c[1] + Math.sin(i / 8 * 6.2832) * 0.011, c[2]]); net([q, q.map(p => [p[0], p[1], p[2] + 0.004]), q.map(() => [c[0], c[1], c[2] + 0.004])], null, s, 'trim', true);
      }
      net([ring(a, 0.074, zo - 0.034), ring(a, 0.070, zo - 0.022), ring(a, 0.034, zo - 0.020), ring(a, 0.030, zo - 0.012), ring(a, 0.0, zo - 0.010)], null, s, 'rim', true);
    }
  }
  /* what is under it, the exhaust */
  { const R = COLS.map(c => { const p = side(c, 0.235), a = !c.end && [AXF, AXR].some(q => Math.abs(c.x - q) < ARCH + 1e-3) ? 0.52 : p[2]; return [[p[0], 0.235, a], [p[0], 0.235, 0], [p[0], 0.235, -a]]; }); net(R, null, 1, 'trim'); }
  { const R = [0.1, 0].map(d => Array.from({ length: 17 }, (_, i) => { const t = i / 16 * 2 * Math.PI; return [-2.26 + d, 0.305 + Math.sin(t) * 0.031, 0.583 + Math.cos(t) * 0.047]; })); net(R, null, 1, 'chrome', true); net([R[1].map(p => [p[0] + 0.004, p[1], p[2]]), R[1].map(p => [p[0] + 0.004, 0.305, 0.583])], null, 1, 'trim', true); }
  const { map, orm } = picture(), M = {
    skin: new THREE.MeshPhysicalMaterial({ map, roughnessMap: orm, metalnessMap: orm, clearcoatMap: orm, roughness: 1, metalness: 1, clearcoat: 1, clearcoatRoughness: 0.03, envMapIntensity: 1.5 }),   // black with a blue-green flake, as the sun shows it in his photographs
    glass: new THREE.MeshStandardMaterial({ color: 0x59656c, metalness: 0.9, roughness: 0.06, side: THREE.DoubleSide }), trim: new THREE.MeshStandardMaterial({ color: 0x0b0c0e, roughness: 0.75, side: THREE.DoubleSide }), chrome: new THREE.MeshStandardMaterial({ color: 0xc9cdd2, metalness: 1, roughness: 0.2, side: THREE.DoubleSide }),
    tyre: new THREE.MeshStandardMaterial({ color: 0x151516, roughness: 0.9 }), rim: new THREE.MeshStandardMaterial({ color: 0xc4c8cc, metalness: 0.75, roughness: 0.32, side: THREE.DoubleSide }),
  };
  const group = new THREE.Group(); group.name = 'my car'; const pick = [];
  for (const [k, list] of Object.entries(parts)) {
    if (!list.length) continue; const m = new THREE.Mesh(mergeGeoms(list.map(q => (q.index ? q.toNonIndexed() : q))), M[k]); m.name = 'my car ' + k; m.castShadow = true; m.receiveShadow = true; group.add(m); pick.push(m);
  }
  group.userData.pick = pick; group.userData.materials = M;
  return group;
}
