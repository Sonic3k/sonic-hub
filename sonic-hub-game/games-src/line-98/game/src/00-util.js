/* Small things everything else uses: numbers, easing, elements, and what the browser keeps for this page. */
const N = Lines.N, CELLS = Lines.CELLS;
const clamp = (v, a = 0, b = 1) => (v < a ? a : v > b ? b : v), lerp = (a, b, t) => a + (b - a) * t, TAU = Math.PI * 2;
const smooth = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
/** a whole number from 0 to n - 1, each as likely as the others */
const anyOf = n => { const m = new Uint32Array(1), top = Math.floor(4294967296 / n) * n; do crypto.getRandomValues(m); while (m[0] >= top); return m[0] % n; };
const ease = {
  line: t => t,
  in: t => t * t,
  out: t => 1 - (1 - t) * (1 - t),
  out3: t => 1 - Math.pow(1 - t, 3),
  both: t => (t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2),
  both3: t => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  /** past the end and back to it */
  back: t => 1 + 2.4 * Math.pow(t - 1, 3) + 1.4 * Math.pow(t - 1, 2),
  /** a spring let go: swings about the end and settles there */
  spring: t => 1 - Math.exp(-6 * t) * Math.cos(t * 11),
};
const $ = (q, el = document) => el.querySelector(q);
function make(tag, cls = '', text = '') { const el = document.createElement(tag); if (cls) el.className = cls; if (text) el.textContent = text; return el; }
/** a name with a sign that the letters of the looks do not have is written in the browser's own letters, all of it */
const letters = t => (/[^\x20-\x7e×’]/.test(t) ? 'other' : '');
/** '#rrggbb' as three numbers of light, from 0 to 1 (not of screen brightness) */
const rgb = hex => [1, 3, 5].map(i => { const v = parseInt(hex.slice(i, i + 2), 16) / 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); });
const mix3 = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

/** the browser's own storage; a page that may not use it plays on and keeps nothing */
const Local = {
  get(key, or = null) { try { const v = localStorage.getItem(key); return v === null ? or : JSON.parse(v); } catch (e) { return or; } },
  set(key, v) { try { localStorage.setItem(key, JSON.stringify(v)); } catch (e) { /* full, or not allowed */ } },
};
const QUERY = new URLSearchParams(location.search);
/** ?lab: the page keeps still until told how much time has passed (tools/still.py), and says what it holds; ?lab=live says
 *  it too but runs as ever (tools/play.py). Neither talks to the save service. */
const OPEN = QUERY.has('lab'), LAB = OPEN && QUERY.get('lab') !== 'live';
const CALM = matchMedia('(prefers-reduced-motion: reduce)'), calm = () => CALM.matches;

/* Turning a ball: a quaternion [x, y, z, w]. */
const Turn = {
  none: () => [0, 0, 0, 1],
  about(x, y, z, a) { const s = Math.sin(a / 2), l = Math.hypot(x, y, z) || 1; return [x / l * s, y / l * s, z / l * s, Math.cos(a / 2)]; },
  /** first b, then a */
  then(a, b) { return [a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1], a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0], a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3], a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]]; },
  unit(q) { const l = Math.hypot(q[0], q[1], q[2], q[3]) || 1; return [q[0] / l, q[1] / l, q[2] / l, q[3] / l]; },
  between(a, b, t) {
    let d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]; const s = d < 0 ? -1 : 1; d *= s;
    if (d > .9995) return Turn.unit([0, 1, 2, 3].map(i => a[i] + (s * b[i] - a[i]) * t));
    const o = Math.acos(d), k = Math.sin(o), p = Math.sin((1 - t) * o) / k, q = Math.sin(t * o) / k * s;
    return [0, 1, 2, 3].map(i => a[i] * p + b[i] * q);
  },
  /** any way round, from three numbers between 0 and 1 */
  any(a, b, c) { const p = Math.sqrt(1 - a), q = Math.sqrt(a); return [p * Math.sin(TAU * b), p * Math.cos(TAU * b), q * Math.sin(TAU * c), q * Math.cos(TAU * c)]; },
};
