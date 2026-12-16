/* Colours as the eye has them: the distance between two (CIEDE2000), the way between two (OKLCH), and how one would
   be told from the other in words. */
const Colour = (() => {
  const rgb = hex => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255), lin = v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4, enc = v => v <= 0.0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - 0.055, clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const toHex = c => '#' + c.map(v => Math.round(clamp(v) * 255).toString(16).padStart(2, '0')).join('');
  function lab(hex) { const [r, g, b] = rgb(hex).map(lin), f = t => t > 216 / 24389 ? Math.cbrt(t) : (24389 / 27 * t + 16) / 116, x = f((0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047), y = f(0.2126729 * r + 0.7151522 * g + 0.072175 * b), z = f((0.0193339 * r + 0.119192 * g + 0.9503041 * b) / 1.08883); return [116 * y - 16, 500 * (x - y), 200 * (y - z)]; }
  /** CIEDE2000 between two Lab colours */
  function apart(p, q) {
    const rad = Math.PI / 180, [L1, a1, b1] = p, [L2, a2, b2] = q, C = (Math.hypot(a1, b1) + Math.hypot(a2, b2)) / 2, G = 0.5 * (1 - Math.sqrt(C ** 7 / (C ** 7 + 25 ** 7))), A1 = a1 * (1 + G), A2 = a2 * (1 + G), C1 = Math.hypot(A1, b1), C2 = Math.hypot(A2, b2), h = (a, b) => a || b ? (Math.atan2(b, a) / rad + 360) % 360 : 0, h1 = h(A1, b1), h2 = h(A2, b2);
    let dh = h2 - h1; if (C1 * C2 === 0) dh = 0; else if (dh > 180) dh -= 360; else if (dh < -180) dh += 360;
    const dL = L2 - L1, dC = C2 - C1, dH = 2 * Math.sqrt(C1 * C2) * Math.sin(dh / 2 * rad), Lm = (L1 + L2) / 2, Cm = (C1 + C2) / 2; let hm = h1 + h2; if (C1 * C2) hm = Math.abs(h1 - h2) <= 180 ? hm / 2 : hm < 360 ? (hm + 360) / 2 : (hm - 360) / 2;
    const T = 1 - 0.17 * Math.cos((hm - 30) * rad) + 0.24 * Math.cos(2 * hm * rad) + 0.32 * Math.cos((3 * hm + 6) * rad) - 0.2 * Math.cos((4 * hm - 63) * rad), SL = 1 + 0.015 * (Lm - 50) ** 2 / Math.sqrt(20 + (Lm - 50) ** 2), SC = 1 + 0.045 * Cm, SH = 1 + 0.015 * Cm * T, RT = -Math.sin(2 * 30 * Math.exp(-(((hm - 275) / 25) ** 2)) * rad) * 2 * Math.sqrt(Cm ** 7 / (Cm ** 7 + 25 ** 7));
    return Math.sqrt((dL / SL) ** 2 + (dC / SC) ** 2 + (dH / SH) ** 2 + RT * (dC / SC) * (dH / SH));
  }
  /** OKLCH: lightness 0–1, strength 0–0.37, hue in degrees */
  function lch(hex) { const [r, g, b] = rgb(hex).map(lin), l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459945 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b), L = 0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s, A = 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s, B = 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s; return [L, Math.hypot(A, B), (Math.atan2(B, A) * 180 / Math.PI + 360) % 360]; }
  function raw([L, C, h]) { const a = C * Math.cos(h * Math.PI / 180), b = C * Math.sin(h * Math.PI / 180), l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3, m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3, s = (L - 0.0894841775 * a - 1.291485548 * b) ** 3; return [4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s, -0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s]; }
  const inside = c => raw(c).every(v => v > -0.0005 && v < 1.0005);
  /** the nearest colour a screen has with the same lightness and hue */
  function fit([L, C, h]) { L = clamp(L); if (inside([L, C, h])) return [L, C, h]; let a = 0, b = C; for (let i = 0; i < 18; i++) { const m = (a + b) / 2; if (inside([L, m, h])) a = m; else b = m; } return [L, a, h]; }
  const hex = c => toHex(raw(fit(c)).map(v => enc(clamp(v))));
  /** from one colour to another, t from 0 to 1, straight through OKLab */
  function between(p, q, t) { const A = lch(p), B = lch(q), xy = ([, C, h]) => [C * Math.cos(h * Math.PI / 180), C * Math.sin(h * Math.PI / 180)], [a1, b1] = xy(A), [a2, b2] = xy(B), a = a1 + (a2 - a1) * t, b = b1 + (b2 - b1) * t; return hex([A[0] + (B[0] - A[0]) * t, Math.hypot(a, b), (Math.atan2(b, a) * 180 / Math.PI + 360) % 360]); }
  const far = (p, q) => apart(lab(p), lab(q));
  /** How q is told from p: up to two of lighter, darker, stronger, greyer, redder, yellower, greener, bluer, pinker,
      purpler, most telling first. */
  function told(p, q) {
    const a = lch(p), b = lch(q), out = [], dL = b[0] - a[0], dC = b[1] - a[1], cm = Math.min(a[1], b[1]); let dh = ((b[2] - a[2] + 540) % 360) - 180; out.push([Math.abs(dL) * 100 / 5, dL > 0 ? 'lighter' : 'darker']); out.push([Math.abs(dC) * 100 / 3.2, dC > 0 ? 'stronger' : 'greyer']);
    if (cm > 0.018) { const to = b[2], way = [[25, 'redder'], [65, 'oranger'], [108, 'yellower'], [145, 'greener'], [255, 'bluer'], [312, 'purpler'], [352, 'pinker']]; let w = null, best = 1e9; for (const [h, n] of way) { const ahead = dh > 0 ? (h - a[2] + 360) % 360 : (a[2] - h + 360) % 360; if (ahead < best && ahead > Math.max(4, Math.abs(dh) * 0.8)) { best = ahead; w = n; } } out.push([2 * Math.sqrt(a[1] * b[1]) * Math.sin(Math.abs(dh) / 2 * Math.PI / 180) * 100 / 2.1, w]); }
    const say = out.filter(o => o[1]).sort((x, y) => y[0] - x[0]); return say.filter((o, i) => !i || o[0] > 0.9 && o[0] > say[0][0] * 0.42).slice(0, 2).map(o => o[1]);
  }
  return { lab, apart, far, lch, hex, fit, between, told, rgb };
})();
if (typeof module !== 'undefined') module.exports = { Colour };
