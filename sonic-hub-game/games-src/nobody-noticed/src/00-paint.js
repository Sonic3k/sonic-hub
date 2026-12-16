/* Paint: what a tube holds, what a mixture looks like, how far one colour is from another, and which tube would
   bring a mixture nearer to a colour. Nothing here knows of a screen; the page, the tests and the picture tools all
   run this file.

   A pigment is two curves over the visible light (sixteen bands, 400 to 700 nm): how much it absorbs and how much
   it scatters. Mixing paints adds both up by amount, and the colour of the heap follows from their ratio (Kubelka and
   Munk, 1931). That is why blue and yellow give a green here, and why a little black goes a long way in white. */
const Paint = (() => {
  const BANDS = 16, nm = i => 400 + 20 * i;
  const step = (l, at, w) => 1 / (1 + Math.exp(-(l - at) / w)), hump = (l, at, w) => Math.exp(-((l - at) ** 2) / (2 * w * w));

  /* name · reflectance of the paint laid on thick · how strongly it scatters (a low number is a clear, staining paint).
     White is made strong, so that a pale colour takes a good heap of it and a real dab of the rest, not a speck. */
  const TUBES = {
    white:    { name: 'White',        of: 'Titanium White',    r: l => 0.95 - 0.42 * Math.exp(-(l - 400) / 13), s: () => 2.6 },
    black:    { name: 'Black',        of: 'Ivory Black',       r: () => 0.026, s: () => 0.12 },
    yellow:   { name: 'Yellow',       of: 'Cadmium Yellow',    r: l => 0.045 + 0.84 * step(l, 511, 9), s: () => 0.72 },
    ochre:    { name: 'Ochre',        of: 'Yellow Ochre',      r: l => 0.06 + 0.47 * step(l, 552, 19), s: () => 0.55 },
    red:      { name: 'Red',          of: 'Cadmium Red',       r: l => 0.035 + 0.74 * step(l, 603, 8), s: () => 0.5 },
    rose:     { name: 'Rose',         of: 'Rose Madder',       r: l => 0.03 + 0.56 * step(l, 618, 9) + 0.09 * hump(l, 425, 26), s: () => 0.2 },
    ultra:    { name: 'Ultramarine',  of: 'Ultramarine',       r: l => 0.022 + 0.36 * hump(l, 446, 27) + 0.10 * step(l, 705, 12), s: () => 0.2 },
    cerulean: { name: 'Cerulean',     of: 'Cerulean Blue',     r: l => 0.045 + 0.43 * hump(l, 481, 31) + 0.06 * step(l, 700, 12), s: () => 0.42 },
    viridian: { name: 'Viridian',     of: 'Viridian',          r: l => 0.022 + 0.24 * hump(l, 507, 25) + 0.03 * step(l, 705, 12), s: () => 0.2 },
    sienna:   { name: 'Sienna',       of: 'Burnt Sienna',      r: l => 0.04 + 0.30 * step(l, 601, 19), s: () => 0.28 },
    umber:    { name: 'Umber',        of: 'Raw Umber',         r: l => 0.045 + 0.12 * step(l, 578, 30), s: () => 0.26 },
  };

  // the eye (Wyman, Sloan and Shirley's fits to the CIE 1931 observer) and daylight (D65), then straight to linear sRGB
  const lobe = (l, m, a, b) => Math.exp(-0.5 * ((l - m) / (l < m ? a : b)) ** 2);
  const D65 = [82.75, 93.43, 104.86, 117.81, 115.92, 109.35, 104.79, 104.41, 100, 95.79, 90.01, 87.7, 83.7, 80.21, 78.28, 71.61];
  const EYE = [new Float64Array(BANDS), new Float64Array(BANDS), new Float64Array(BANDS)];
  for (let i = 0; i < BANDS; i++) {
    const l = nm(i);
    const x = 1.056 * lobe(l, 599.8, 37.9, 31) + 0.362 * lobe(l, 442, 16, 26.7) - 0.065 * lobe(l, 501.1, 20.4, 26.2);
    const y = 0.821 * lobe(l, 568.8, 46.9, 40.5) + 0.286 * lobe(l, 530.9, 16.3, 31.1);
    const z = 1.217 * lobe(l, 437, 11.8, 36) + 0.681 * lobe(l, 459, 26, 13.8);
    EYE[0][i] = D65[i] * (3.2406 * x - 1.5372 * y - 0.4986 * z);
    EYE[1][i] = D65[i] * (-0.9689 * x + 1.8758 * y + 0.0415 * z);
    EYE[2][i] = D65[i] * (0.0557 * x - 0.204 * y + 1.057 * z);
  }
  for (const c of EYE) { const sum = c.reduce((a, b) => a + b, 0); for (let i = 0; i < BANDS; i++) c[i] /= sum; }   // a perfect white is exactly white

  /** The curves of a set of tubes, ready to be added up: K and S, band after band, tube after tube. */
  function rack(keys) {
    const n = keys.length, K = new Float32Array(n * BANDS), S = new Float32Array(n * BANDS);
    keys.forEach((key, t) => {
      const tube = TUBES[key];
      for (let i = 0; i < BANDS; i++) { const r = tube.r(nm(i)), s = tube.s(nm(i)); S[t * BANDS + i] = s; K[t * BANDS + i] = s * (1 - r) * (1 - r) / (2 * r); }
    });
    return { keys: keys.slice(), n, K, S };
  }

  const E0 = EYE[0], E1 = EYE[1], E2 = EYE[2], V = new Float64Array(16), J = new Int32Array(16);
  /** The colour of a mixture as linear light, written into out[at…at+2]. amounts[from + t * gap] is how much of tube t.
   *  Done for every cell the knife has touched, at every frame: the amounts are gathered first, and then each band is added up. */
  function light(rk, amounts, from, gap, out, at) {
    const K = rk.K, S = rk.S; let m = 0, r = 0, g = 0, b = 0;
    for (let t = 0, a = from, n = rk.n; t < n; t++, a += gap) { const v = amounts[a]; if (v > 0) { V[m] = v; J[m++] = t * BANDS; } }
    for (let i = 0; i < BANDS; i++) {
      let k = 0, s = 0; for (let q = 0; q < m; q++) { const v = V[q], j = J[q] + i; k += v * K[j]; s += v * S[j]; }
      const q = s > 0 ? k / s : 0, R = 1 + q - Math.sqrt(q * (q + 2)); r += R * E0[i]; g += R * E1[i]; b += R * E2[i];
    }
    out[at] = r < 0 ? 0 : r > 1 ? 1 : r; out[at + 1] = g < 0 ? 0 : g > 1 ? 1 : g; out[at + 2] = b < 0 ? 0 : b > 1 ? 1 : b;
    return out;
  }
  const mix = (rk, amounts) => light(rk, amounts, 0, 1, [0, 0, 0], 0);

  /* ── colours as numbers: linear light ⇄ sRGB bytes ⇄ CIE Lab (what is compared) ⇄ OKLab (what a patch is tinted in) ── */
  const enc = v => v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - 0.055, dec = v => v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
  const bytes = c => [0, 1, 2].map(i => Math.round(255 * enc(Math.min(1, Math.max(0, c[i])))));
  const hex = c => '#' + bytes(c).map(v => v.toString(16).padStart(2, '0')).join('');
  const fromHex = h => [1, 3, 5].map(i => dec(parseInt(h.slice(i, i + 2), 16) / 255));
  const cbrt = Math.cbrt, f = t => t > 0.008856 ? cbrt(t) : 7.787 * t + 16 / 116;
  function lab(c) {
    const X = (0.4124 * c[0] + 0.3576 * c[1] + 0.1805 * c[2]) / 0.95047, Y = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2], Z = (0.0193 * c[0] + 0.1192 * c[1] + 0.9505 * c[2]) / 1.08883;
    const fx = f(X), fy = f(Y), fz = f(Z); return [116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)];
  }
  function ok(c) {
    const l = cbrt(0.4122214708 * c[0] + 0.5363325363 * c[1] + 0.0514459929 * c[2]), m = cbrt(0.2119034982 * c[0] + 0.6806995451 * c[1] + 0.1073969566 * c[2]), s = cbrt(0.0883024619 * c[0] + 0.2817188376 * c[1] + 0.6299787005 * c[2]);
    return [0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s, 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s];
  }
  function fromOk(L, a, b) {
    const l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3, m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3, s = (L - 0.0894841775 * a - 1.291485548 * b) ** 3;
    return [4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s, -0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s];
  }

  /** How different two colours look (CIEDE2000, of two Lab colours): about 1 is the least a trained eye sees. */
  function apart(p, q) {
    const rad = Math.PI / 180, [L1, a1, b1] = p, [L2, a2, b2] = q, C1 = Math.hypot(a1, b1), C2 = Math.hypot(a2, b2), Cm = (C1 + C2) / 2;
    const G = 0.5 * (1 - Math.sqrt(Cm ** 7 / (Cm ** 7 + 25 ** 7))), x1 = (1 + G) * a1, x2 = (1 + G) * a2, c1 = Math.hypot(x1, b1), c2 = Math.hypot(x2, b2);
    const ang = (y, x) => { if (!x && !y) return 0; const h = Math.atan2(y, x) / rad; return h < 0 ? h + 360 : h; }, h1 = ang(b1, x1), h2 = ang(b2, x2);
    const dL = L2 - L1, dC = c2 - c1; let dh = 0, hm = h1 + h2;
    if (c1 * c2) { dh = h2 - h1; if (dh > 180) dh -= 360; else if (dh < -180) dh += 360; hm = Math.abs(h1 - h2) <= 180 ? hm / 2 : hm < 360 ? (hm + 360) / 2 : (hm - 360) / 2; }
    const dH = 2 * Math.sqrt(c1 * c2) * Math.sin(dh / 2 * rad), Lm = (L1 + L2) / 2, cm = (c1 + c2) / 2;
    const T = 1 - 0.17 * Math.cos((hm - 30) * rad) + 0.24 * Math.cos(2 * hm * rad) + 0.32 * Math.cos((3 * hm + 6) * rad) - 0.2 * Math.cos((4 * hm - 63) * rad);
    const SL = 1 + 0.015 * (Lm - 50) ** 2 / Math.sqrt(20 + (Lm - 50) ** 2), SC = 1 + 0.045 * cm, SH = 1 + 0.015 * cm * T;
    const RT = -2 * Math.sqrt(cm ** 7 / (cm ** 7 + 25 ** 7)) * Math.sin(60 * Math.exp(-(((hm - 275) / 25) ** 2)) * rad);
    return Math.sqrt((dL / SL) ** 2 + (dC / SC) ** 2 + (dH / SH) ** 2 + RT * (dC / SC) * (dH / SH));
  }
  /** The same difference as a match out of 100: 98 is a difference of one, 95 is where most eyes stop seeing it, 50 is plain from the door. */
  const score = d => 100 / (1 + Math.pow(d / 20, 1.35));
  /** Two colours given as linear light → the match, one decimal, 100 only when there is nothing left to see. */
  const match = (a, b) => { const d = apart(lab(a), lab(b)); return d < 0.35 ? 100 : Math.min(99.9, Math.round(score(d) * 10) / 10); };

  /* ── which tubes ── */
  /** The best mixture of these tubes for a colour: { parts (adding up to 1), got, match }. A search, not a formula:
   *  from several beginnings, each tube's share is moved up and down by ever smaller steps while that helps. */
  function recipe(rk, want) {
    const L = lab(want), n = rk.n, miss = a => apart(lab(mix(rk, a)), L);
    let best = null;
    const starts = [new Array(n).fill(1)];
    for (let t = 0; t < n; t++) { const a = new Array(n).fill(0.06); a[t] = 1; starts.push(a); }
    for (const from of starts) {
      let a = from.slice(), d = miss(a);
      for (let size = 1; size > 0.004; size *= 0.62) for (let turn = 0, moved = true; moved && turn < 12; turn++) {
        moved = false;
        for (let t = 0; t < n; t++) for (const by of [1 + size, 1 / (1 + size), 0]) {
          const keep = a[t], sum = a.reduce((x, y) => x + y, 0);
          a[t] = by ? Math.max(keep * by, by > 1 ? sum * 0.004 * size : 0) : 0;
          if (a.every(v => v < 1e-6)) { a[t] = keep; continue; }
          const e = miss(a); if (e < d - 1e-6) { d = e; moved = true; } else a[t] = keep;
        }
      }
      if (!best || d < best.d) best = { d, a: a.slice() };
      if (best.d < 0.25) break;
    }
    const sum = best.a.reduce((x, y) => x + y, 0), parts = best.a.map(v => v / sum), got = mix(rk, parts);
    return { parts, got, match: match(got, want), off: best.d };
  }
  /** What would bring this mixture (amounts) nearer to a colour: { tube, by (share of the heap to add), gain, now, then } or null when nothing added does. */
  function advice(rk, amounts, want) {
    const L = lab(want), sum = amounts.reduce((x, y) => x + y, 0); if (!(sum > 0)) return null;
    const now = apart(lab(mix(rk, amounts)), L); let best = null;
    for (let t = 0; t < rk.n; t++) for (const by of [0.02, 0.04, 0.07, 0.11, 0.17, 0.26, 0.4, 0.6, 0.9, 1.4, 2.2, 3.5, 6]) {
      const a = Array.from(amounts); a[t] += by * sum; const d = apart(lab(mix(rk, a)), L);
      if (!best || d < best.then - 1e-4) best = { tube: t, by, now, then: d };
    }
    return best && best.then < now - 0.12 ? { ...best, gain: score(best.then) - score(now) } : null;
  }

  /** In words, how a colour is off from the one wanted: the one or two things an eye would say first. [] when it is not. */
  function saidOf(got, want) {
    const p = lab(got), q = lab(want), dL = p[0] - q[0], da = p[1] - q[1], db = p[2] - q[2], cq = Math.hypot(q[1], q[2]), dC = Math.hypot(p[1], p[2]) - cq, out = [];
    if (Math.abs(dL) > 1.1) out.push([Math.abs(dL) * 1.0, dL > 0 ? 'pale' : 'dark']);
    const side = Math.hypot(da, db);
    if (side > 1.4) {
      if (cq > 14 && Math.abs(dC) > 0.8 * side) out.push([Math.abs(dC) * 0.62, dC > 0 ? 'bright' : 'dull']);
      else out.push([side * 0.75, Math.abs(da) > Math.abs(db) ? (da > 0 ? 'red' : 'green') : (db > 0 ? 'yellow' : 'blue')]);
    }
    return out.sort((x, y) => y[0] - x[0]).map(x => x[1]);
  }

  return { BANDS, TUBES, rack, light, mix, enc, dec, bytes, hex, fromHex, lab, ok, fromOk, apart, score, match, recipe, advice, saidOf };
})();
if (typeof module !== 'undefined') module.exports = Paint;
