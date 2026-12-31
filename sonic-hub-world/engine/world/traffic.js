/* The other cars (A3): who they are, where they are, what each does next. No three.js here: the page draws what this says (fleet.js),
   and the checks run it off the page over the world's files (tools/traffic-bench.mjs).

   THE ROADS are the bake's own lanes (a tile's `tr`, written by the place's data/traffic.py from the same lane plan the streets are
   painted by): each lane from one crossing to the next, its line down the middle of what is painted, its speed, what stands at
   its end (nothing, a signal, a stop sign, a road that has the way), and the lanes it leads on into. Between a lane and the next a
   car drives a curve from the one's end to the other's beginning (`join`).

   A CAR follows the car in front (the Intelligent Driver Model, Treiber/Hennecke/Helbing 2000: it leaves GAP metres standing and
   HEADWAY seconds moving), slows for what comes (a bend, a slower road), stops at a line: at red, at a yellow it can stop for, at
   a stop sign; and at a crossing goes when no one who has the way is coming and no one is in its way: `mayGo`. HE — his car, or he
   on foot or on the scooter — is to it like a car: what lies in its way it stops for; where their ways cross, the one who is there
   first goes, and the other lets him (`meets`; his own car is driven by the same rule: `aheadOf`).

   They come and go OUT OF HIS SIGHT: further than FAR metres, or behind him. How many: by the road's class and the hour (PER_KM,
   HOUR: GUESSED — nobody counted his streets). */
import { signalState, untilStop } from './signals.js';
import { CAR_SHAPES, kindOf } from './carsizes.js';
import { behind, needs } from './drive.js';

const GAP = 2.0, HEADWAY = 1.35, PULL = 1.6, BRAKE = 2.2, HARD = 5.0, LINE = 0.7, SIDE = 2.0;      // m, s, m/s² …: standing gap, time gap, pulling away, easy braking, the most, short of the line, sideways in a bend
/** a way from one lane into the next longer than that is no turn on the spot: its bend is a part of it, and only there is it slow (m) */
const LONG_WAY = 45;
/** the most a piece allows at s metres along it: a lane its speed; a way its bend's, and before the bend what still slows down to that at its ease */
const mostAt = (q, s) => (q.lane || !(q.len > LONG_WAY) ? q.v : s < q.b0 ? Math.min(Math.max(q.v, q.from.v), Math.sqrt(q.v * q.v + 2.6 * (q.b0 - s))) : s > q.b1 ? Math.max(q.v, q.to.v) : q.v);
/** two pieces lie on one another where their lines are nearer than that (m², some 2.6 m: a car's width and what its corners swing out in a bend) */
export const NEAR2 = 6.8;
/** … and two lines that run side by side, the one way or against one another: nobody's corners swing there (some 2.3 m; the widest car is 1.9) */
export const nearOf = (a, b) => (Math.abs(Math.cos(a - b)) > 0.9994 ? 5.3 : NEAR2);
const NOW = [0], AHEAD = [0, 0.7, 1.4, 2.1], BODY = [-0.62, 0, 0.62];
export const FAR = 470, OUT = 640, BACK = 90;                                       // metres: beyond FAR a car is some three pixels high; OUT: where they end; BACK: behind him
/** cars to a kilometre of lane, by class (traffic.py CLS): 0 a home street 1 a collector 2 an arterial 3 a ramp 4 a freeway. GUESSED */
export const PER_KM = [0.8, 3.5, 7.5, 6, 11];
export const HOUR = { sang: 1, chieu: 1.1, toi: 0.55 };                             // GUESSED: a working day's morning, afternoon, evening
export const MOST = 230;
/** how far ahead on his way his own car looks for others, m: at 105 km/h it needs some 170 to stop at its ease for a queue it is about to come into (it looked 120, saw one standing in the lane it was going over to at 85, and touched it) */
export const sightOf = v => Math.min(240, 24 + v * 3 + v * v / 3);

/** (A3e) two lanes side by side, and one comes from behind, `closing` m/s the faster, `back` m free between them, in the lane the other means to go over into: can it slow down at its
    ease to the other's speed? Then it lets the other in; else it goes by and the other waits for it. Both ask this, so that they never wait for one another: he had stood forty seconds
    in the middle of I-405, letting by one after another */
export const letsIn = (back, closing) => closing <= 0.5 || back >= closing * 0.6 + closing * closing / 5.2;

const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
function line(P, Y) { const n = P.length >> 1, cum = new Float32Array(n); for (let i = 1; i < n; i++) cum[i] = cum[i - 1] + Math.hypot(P[2 * i] - P[2 * i - 2], P[2 * i + 1] - P[2 * i - 1]); return { P, Y, n, cum, len: cum[n - 1] }; }
/** the point s metres along a piece (before its beginning and past its end: run on straight) → o { x, z, y, a } */
function at(q, s, o) {
  const { P, Y, cum, n } = q; let lo = 0, hi = n - 2; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (cum[m] <= s) lo = m; else hi = m - 1; }
  const i = lo, L = cum[i + 1] - cum[i] || 1e-6, t = (s - cum[i]) / L, dx = P[2 * i + 2] - P[2 * i], dz = P[2 * i + 3] - P[2 * i + 1];
  o.x = P[2 * i] + dx * t; o.z = P[2 * i + 1] + dz * t; o.a = Math.atan2(dz, dx); o.y = Y ? Y[i] + (Y[i + 1] - Y[i]) * Math.max(0, Math.min(1, t)) : 0; return o;
}

export function makeTraffic(o = {}) {
  let seed = o.seed ?? 20150910; const R = () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const lanes = new Map(), tiles = new Map(), cross = new Map(), at_ = new Map(), cars = []; let time = 0, serial = 0, stamp = 0;
  const T = o.tile ?? 500, p0 = {}, p1 = {}, p2 = {}, p3 = {};

  /* ── the roads ── */
  /** a tile's lanes: rows [id, class, v (dm/s), left id, right id, crossing, end's kind, signal, group, how many on, (id, turn) …, has heights, x, z, dx, dz … (cm), (y, dy … cm)] */
  function addTile(key, i, j, rows) {
    if (tiles.has(key)) return; const ids = []; stamp++;
    for (const r of rows) {
      let k = 0; const id = r[k++], cls = r[k++], v = r[k++] / 10, left = r[k++], right = r[k++], J = r[k++], kind = r[k++], sig = r[k++], group = r[k++], nn = r[k++], next = []; for (let q = 0; q < nn; q++) next.push([r[k++], r[k++]]);
      const up = r[k++], n = (r.length - k) / (up ? 3 : 2), P = new Float32Array(2 * n), Y = up ? new Float32Array(n) : null; let x = 0, z = 0, y = 0;
      for (let q = 0; q < n; q++) { x += r[k++]; z += r[k++]; P[2 * q] = i * T + x / 100; P[2 * q + 1] = j * T + z / 100; } if (up) for (let q = 0; q < n; q++) { y += r[k++]; Y[q] = y / 100; }
      const l = Object.assign(line(P, Y), { id, cls, v, left, right, J, kind, sig, group, next, joins: null, into: [], cars: [], lane: true, key }); lanes.set(id, l); ids.push(id); if (J) { if (!at_.has(J)) at_.set(J, new Set()); at_.get(J).add(l); cross.delete(J); }
    }
    tiles.set(key, ids);
  }
  /* (A3e) which pieces — a lane, or a way from one into the next — lie on one another, and where: each piece's `laps` [{ way, a0, a1: along mine, b0, b1:
     along its, same: the one way }]. Those of one crossing are found here (meets), a lane's own forks too; all others the bake has found
     (tools/traffic-clear.mjs) and the tiles carry: [lane, lane it goes into or 0, a0, a1, lane, into, b0, b1, same] (dm) */
  const far = new Map(), pieceOf = (a, b) => { const l = lanes.get(a); return !l ? null : !b ? l : joins(l).find(q => q.to.id === b) || null; };
  function addLaps(key, rows) { far.set(key, rows || []); for (const l of lanes.values()) { l.laps = null; if (l.joins) for (const q of l.joins) q.laps = null; } lapped = -1; }
  let lapped = -1;
  function lay() {
    if (lapped === stamp) return; lapped = stamp; for (const l of lanes.values()) { l.far_ = null; if (l.joins) for (const q of l.joins) q.far_ = null; }
    for (const rows of far.values()) for (const [a, b, a0, a1, c, d, b0, b1, same] of rows) { const A = pieceOf(a, b), B = A && pieceOf(c, d); if (!B) continue; (A.far_ || (A.far_ = [])).push({ way: B, a0: a0 / 10, a1: a1 / 10, b0: b0 / 10, b1: b1 / 10, same: !!same }); (B.far_ || (B.far_ = [])).push({ way: A, a0: b0 / 10, a1: b1 / 10, b0: a0 / 10, b1: a1 / 10, same: !!same }); }
  }
  /** all that lies on a piece */
  function laps(q) {
    if (q.laps && q.lapsAt === stamp) return q.laps; const o = q.far_ ? q.far_.slice() : []; q.lapsAt = stamp;
    if (!q.lane) {
      if (q.J) { meets(q.J); for (const m of q.meet || []) if (m.a1 >= 0 && m.b1 >= 0) o.push({ way: m.way, a0: Math.max(0, m.a0) - 0.5, a1: m.a1 + 0.5, b0: Math.max(0, m.b0) - 0.5, b1: m.b1 + 0.5, same: m.same }); }
      for (const w of joins(q.from)) if (w !== q) { let e = 0; const most = Math.min(q.len, w.len); for (; e <= most; e += 1) { at(q, e, p0); at(w, e, p1); if ((p0.x - p1.x) ** 2 + (p0.z - p1.z) ** 2 > 6.2) break; } o.push({ way: w, a0: 0, a1: e, b0: 0, b1: e, same: true });
        let f0 = null, f1 = 0, g0 = 0, g1 = 0, one = true; for (let s = e + 2; s <= q.len; s += 1) { at(q, s, p0); for (let u = e + 2; u <= w.len; u += 1) { at(w, u, p1); const d2 = (p0.x - p1.x) ** 2 + (p0.z - p1.z) ** 2; if (d2 < NEAR2 && d2 < nearOf(p0.a, p1.a)) { if (f0 === null) { f0 = s; g0 = g1 = u; one = Math.cos(p0.a - p1.a) > 0.8; } f1 = s; g0 = Math.min(g0, u); g1 = Math.max(g1, u); } } }
        if (f0 !== null) o.push({ way: w, a0: f0 - 0.5, a1: f1 + 0.5, b0: g0 - 0.5, b1: g1 + 0.5, same: one }); }   // (two ways off one lane, as far as they lie together)
    }
    return (q.laps = o);
  }
  /* (28/12) A lane lies in the square it begins in, and a freeway's is over a kilometre long: with a square 1.5 km off went the cars on such a lane that he saw, one of them 60 m behind him. So a car
     first lets go of the lanes it has left, and a square with a car in his sight on one of its lanes, or bound for one, stays till that has passed (whoever drops it asks again at its next look). */
  function dropTile(key) {
    const ids = tiles.get(key); if (!ids) { far.delete(key); return; } const gone = new Set(ids), lost = q => (q.lane ? gone.has(q.id) : gone.has(q.to.id) || gone.has(q.from.id));
    for (const c of cars) { let i = c.k - 1; while (i >= 0 && !lost(c.way[i])) i--; if (i >= 0) { c.way.splice(0, i + 1); c.k -= i + 1; } }
    if (cars.some(c => c.way.some(lost) && seen(c.x, c.z))) return;
    far.delete(key); stamp++; tiles.delete(key); for (const id of ids) { const l = lanes.get(id); if (l.J) { const q = at_.get(l.J); q.delete(l); if (!q.size) at_.delete(l.J); cross.delete(l.J); } lanes.delete(id); } for (let k = cars.length - 1; k >= 0; k--) if (cars[k].way.some(lost)) { unclaim(cars[k]); cars.splice(k, 1); } for (const l of lanes.values()) if (l.joins && l.joins.some(q => gone.has(q.to.id))) { l.joins = l.joins.filter(q => !gone.has(q.to.id)); if (l.J) cross.delete(l.J); } }
  /** the curves a lane leads on by, made when they are first wanted: [{ from, to, turn, … }] */
  function joins(l) {
    if (l.joins && (l.stamp === stamp || l.joins.length === l.next.length)) return l.joins; const had = l.joins || []; l.stamp = stamp; l.joins = [];
    for (const [id, turn] of l.next) {
      const to = lanes.get(id); if (!to) continue; const old = had.find(q => q.to === to); if (old) { l.joins.push(old); continue; }
      const a = at(l, l.len, {}), b = at(to, 0, {}), ax = Math.cos(a.a), az = Math.sin(a.a), bx = Math.cos(b.a), bz = Math.sin(b.a), dx = b.x - a.x, dz = b.z - a.z, d = Math.hypot(dx, dz), P = [], Y = l.Y || to.Y ? [] : null;
      const X = ax * bz - az * bx; let h0 = d / 3, h1 = d / 3; if (Math.abs(X) > 0.2) { const t = (dx * bz - dz * bx) / X, u = (dx * az - dz * ax) / X; if (t > 0 && u < 0) { h0 = 0.56 * t; h1 = -0.56 * u; } else { h0 = h1 = d * 0.45; } }   // (a turn: a quarter's arc, near enough)
      if (Math.abs(X) > 0.2) { const t = (dx * bz - dz * bx) / X, u = -(dx * az - dz * ax) / X, th = Math.abs(wrap(b.a - a.a)); if (t > 0.5 && u > 0.5) {   // straight on to the turn, round it on a circle (a right turn's follows the kerb's, a car's width out), straight out of it
        const tau = Math.min(t * 0.97, u * 0.97, (th < 0.9 || (l.cls > 2 && to.cls > 2) ? 1e9 : X > 0 ? 8.5 : 15) * Math.tan(th / 2)), r = tau / Math.tan(th / 2), cx = a.x + ax * t, cz = a.z + az * t, sg = X > 0 ? 1 : -1, tx = cx - ax * tau, tz = cz - az * tau, ox = tx - az * r * sg, oz = tz + ax * r * sg, m = Math.max(4, Math.ceil(r * th / 1.2)), w0 = Math.hypot(tx - a.x, tz - a.z); for (let e = 0, q = Math.ceil(w0 / 4); e < q; e++) P.push(a.x + (tx - a.x) * e / q, a.z + (tz - a.z) * e / q);
        const f0 = Math.atan2(tz - oz, tx - ox); for (let e = 0; e <= m; e++) P.push(ox + r * Math.cos(f0 + sg * th * e / m), oz + r * Math.sin(f0 + sg * th * e / m)); const ex = P[P.length - 2], ez = P[P.length - 1]; for (let e = 1, q = Math.max(1, Math.ceil(Math.hypot(b.x - ex, b.z - ez) / 4)); e <= q; e++) P.push(ex + (b.x - ex) * e / q, ez + (b.z - ez) * e / q); if (Y) for (let e = 0; e < P.length / 2; e++) Y.push(a.y + (b.y - a.y) * e / (P.length / 2 - 1)); } }
      const n = P.length ? P.length / 2 - 1 : Math.max(2, Math.min(24, Math.ceil(d / 1.2)));
      if (!P.length) for (let k = 0; k <= n; k++) { const t = k / n, w = 1 - t, c0 = w * w * w, c1 = 3 * w * w * t, c2 = 3 * w * t * t, c3 = t * t * t; P.push(a.x * c0 + (a.x + ax * h0) * c1 + (b.x - bx * h1) * c2 + b.x * c3, a.z * c0 + (a.z + az * h0) * c1 + (b.z - bz * h1) * c2 + b.z * c3); if (Y) Y.push(a.y + (b.y - a.y) * t); }
      const q = line(Float32Array.from(P), Y && Float32Array.from(Y)); let bend = 0; for (let k = 1; k < n; k++) { const e = wrap(Math.atan2(P[2 * k + 3] - P[2 * k + 1], P[2 * k + 2] - P[2 * k]) - Math.atan2(P[2 * k + 1] - P[2 * k - 1], P[2 * k] - P[2 * k - 2])), L = (q.cum[k + 1] - q.cum[k - 1]) / 2; bend = Math.max(bend, Math.abs(e) / Math.max(0.3, L)); q.kap = q.kap || []; q.kap.push([q.cum[k], Math.abs(e) / Math.max(0.3, L)]); }
      const top = Math.min(l.v, to.v), B = q.len > LONG_WAY ? (q.kap || []).filter(([, e]) => SIDE / Math.max(1e-6, e) < (top * 0.98) ** 2).map(([s]) => s) : []; q.b0 = B.length ? Math.max(0, B[0] - 3) : 0; q.b1 = B.length ? Math.min(q.len, B[B.length - 1] + 3) : q.len; delete q.kap;   // (a long way: where on it the bend is; before that it is a road like any other)
      l.joins.push(Object.assign(q, { from: l, to, turn, J: l.J, v: d < 4 && Math.abs(wrap(b.a - a.a)) < 0.35 ? Math.min(l.v, to.v) : Math.max(2.5, Math.min(l.v, to.v, Math.sqrt(SIDE / Math.max(1e-3, bend)))), cars: [], held: new Set(), near: [], lane: false, meet: null }));
    }
    return l.joins;
  }
  /** at a crossing: every pair of ways that come within a car's width of one another → each way's list [{ way, at: how far along mine, there: along its }] */
  function meets(J) {
    let c = cross.get(J); if (c && (c.stamp === stamp || c.whole)) return c; const ways = []; let whole = true; for (const l of at_.get(J) || []) { if (joins(l).length < l.next.length) whole = false; } for (const l of at_.get(J) || []) for (const q of joins(l)) { ways.push(q); q.meet = []; }
    for (let a = 0; a < ways.length; a++) for (let b = a + 1; b < ways.length; b++) {
      const A = ways[a], B = ways[b]; if (A.from === B.from) continue; let f0 = null, f1 = null, g0 = null, g1 = null;
      const both = zips(A.from, A) && zips(B.from, B), step = both ? 2 : 1, back = (W, s, o) => (s >= 0 ? at(W, s, o) : at(W.from, W.from.len + s, o)), a_ = both ? -Math.min(70, Math.floor(A.from.len)) : 0, b_ = both ? -Math.min(70, Math.floor(B.from.len)) : 0;   // (at speed: also where the lanes themselves lie on one another before their ends)
      for (let s = a_; s <= A.len; s += step) { back(A, s, p0); for (let u = b_; u <= B.len; u += step) { back(B, u, p1); const e2 = (p0.x - p1.x) ** 2 + (p0.z - p1.z) ** 2; if (e2 < NEAR2 && e2 < nearOf(p0.a, p1.a) && Math.abs(p0.y - p1.y) < 2.5) { if (f0 === null) f0 = s; f1 = s; g0 = g0 === null ? u : Math.min(g0, u); g1 = g1 === null ? u : Math.max(g1, u); } } }
      if (f0 !== null) { const one = (at(A, Math.max(0, (f0 + f1) / 2), p0), at(B, Math.max(0, (g0 + g1) / 2), p1), Math.cos(p0.a - p1.a) > 0.8), merge = A.to === B.to, x = at(A.from, A.from.len, {}), y = at(B.from, B.from.len, {}), beside = A.from.kind === 1 && B.from.kind === 1 && A.from.group === B.from.group && Math.cos(x.a - y.a) > 0.77 && Math.hypot(x.x - y.x, x.z - y.z) < 25; A.meet.push({ way: B, a0: f0, a1: f1, b0: g0, b1: g1, merge, beside, same: one }); B.meet.push({ way: A, a0: g0, a1: g1, b0: f0, b1: f1, merge, beside, same: one }); }
    }
    /* where a lane's line leaves who waits at it in another's way (a ramp's end beside a street's): he waits further back */
    for (const l of at_.get(J) || []) { l.hold = 0; if (!l.kind || (l.cls > 2 && l.kind === 3)) continue; for (let s = 0, free = 0; s < Math.min(70, l.len - 6) && free < 6; s += 1) { at(l, l.len - s, p0); let clear = true; for (const B of ways) { if (B.from === l || Math.abs((B.Y ? B.Y[0] : 0) - p0.y) > 3) continue; for (let u = 0; u <= B.len + 8 && clear; u += 1) { if (u <= B.len) at(B, u, p1); else at(B.to, u - B.len, p1); if ((p0.x - p1.x) ** 2 + (p0.z - p1.z) ** 2 < NEAR2) clear = false; } if (!clear) break; } if (clear) free++; else { free = 0; l.hold = s ? s + 1.5 : 1 - LINE; } } }   // (all of him: a car's length behind his line)
    c = { stamp, ways, whole }; cross.set(J, c); return c;
  }
  const rank = q => (q.from.kind === 0 ? (q.turn < 0 ? 2.5 : 3) : q.from.kind === 1 ? (q.turn < 0 ? 1 : 2) : q.from.kind === 3 ? 1 : 0);   // who has the way: the road that runs on; at a signal straight on and right before left; one that must give way; a stop sign

  /* ── the cars ── */
  function onward(c, room) {                                                         // its way chosen at least so far ahead
    let d = c.way[c.k].len - c.s; for (let k = c.k + 1; k < c.way.length; k++) d += c.way[k].len;
    while (d < room) {
      const l = c.way[c.way.length - 1]; let q; if (!l.lane) { q = l.to; } else { const js = joins(l).filter(j => !c.shun || !c.shun.has(j.to.id)); if (!js.length) return false; const w = js.map(j => liking(j.to, j.turn) * takes_(l, j.to)); let r = R() * w.reduce((a, b) => a + b, 0); q = js.find((_, i) => (r -= w[i]) <= 0) || js[0]; }
      c.way.push(q); d += q.len;
    }
    return true;
  }
  function pose(c) {
    const q = c.way[c.k], h = c.half * 0.58, f = c.s + h, r = c.s - h;
    if (f <= q.len || c.k + 1 >= c.way.length) at(q, f, p0); else at(c.way[c.k + 1], f - q.len, p0);
    if (r >= 0 || !c.k) at(q, r, p1); else { const w = c.way[c.k - 1]; at(w, w.len + r, p1); }
    c.x = (p0.x + p1.x) / 2; c.z = (p0.z + p1.z) / 2; c.y = (p0.y + p1.y) / 2; c.a = Math.atan2(p0.z - p1.z, p0.x - p1.x); c.pitch = Math.atan2(p0.y - p1.y, 2 * h);
    if (c.lat) { c.x -= Math.sin(c.a) * c.lat; c.z += Math.cos(c.a) * c.lat; }
  }
  /** do the bodies of a and b lie within m of one another (seen from above)? */
  function touch(a, b, m) {
    const dx = b.x - a.x, dz = b.z - a.z; if (Math.abs(b.y - a.y) > 2.5 || dx * dx + dz * dz > (a.half + b.half + m + 1) ** 2 + 4) return false; const ca = Math.cos(a.a), sa = Math.sin(a.a), cb = Math.cos(b.a), sb = Math.sin(b.a), c = Math.abs(ca * cb + sa * sb), s = Math.abs(ca * sb - sa * cb), A = [a.half, a.wide / 2], B = [b.half, b.wide / 2];
    return Math.abs(dx * ca + dz * sa) < A[0] + m + B[0] * c + B[1] * s && Math.abs(-dx * sa + dz * ca) < A[1] + m + B[0] * s + B[1] * c && Math.abs(dx * cb + dz * sb) < B[0] + m + A[0] * c + A[1] * s && Math.abs(-dx * sb + dz * cb) < B[1] + m + A[0] * s + A[1] * c;
  }
  function put(l, s, v) {
    const u = R(), kind = kindOf(u * 100), S = CAR_SHAPES[kind], c = { id: ++serial, way: [l], k: 0, s, v, acc: 0, kind, colour: Math.floor(R() * 10), half: S[0] / 2, wide: S[1], style: 0.9 + R() * 0.2, x: 0, z: 0, y: 0, a: 0, pitch: 0, lat: 0, brake: false, turn: 0, go: null, yes: null, since: 0, stood: 0, slow: 0, halted: false, born: time, lets: new Set() };
    if (!onward(c, 30 + v * v / 4)) return null;
    let d = -s; for (const q of c.way) { if (q.lane && q.kind && d + q.len < v * v / 3 + 12) { if (q.J && q.hold === undefined) meets(q.J); const most = Math.sqrt(3.2 * Math.max(0, d + q.len - c.half - 3 - (q.hold || 0))); if (v > most) c.v = v = most; } for (const h of q.cars) if (d + h.s > 0 && d + h.s < 9 + 1.8 * v + Math.max(0, v * v - h.v * h.v) / 3.6) return null; d += q.len; }   // (one that stands or crawls ahead: none comes that could not stop for it)
    pose(c); if (!clear(c, s, v, true) || cars.some(h => touch(c, h, 0.4))) return null;
    if (hims.some(h => (h.ahead || []).some(([x, z, t]) => t < 2.2 && (x - c.x) ** 2 + (z - c.z) ** 2 < 12))) return null; const m = meetsHim(c); if (m && m.g < 3 + v * 0.6 + Math.max(0, v * v - m.u * m.u) / (2 * BRAKE)) return null;   // (nobody comes right before him, nor behind him so near and so fast that it could not stop for him at its ease)
    cars.push(c); claim(c); return c;
  }
  /** is car h, on the way j, still in the way of who takes the way q off the same lane? */
  function beside(h, j, q) { if (h.s - h.half < 3.5) return true; if (!q || q.lane || h.s - h.half > q.len) return false; at(j, h.s - h.half, p0); at(q, h.s - h.half, p1); return (p0.x - p1.x) ** 2 + (p0.z - p1.z) ** 2 < 5; }
  /** Intelligent Driver Model: the push for a gap g (m) to one ahead at speed u */
  const idm = (v, g, u) => { const want = GAP + Math.max(0, v * HEADWAY + v * (v - u) / (2 * Math.sqrt(PULL * BRAKE))); return -PULL * (want / Math.max(0.1, g)) ** 2; };
  /** (w55) … behind one that is there (e: the push the model gives in all): no harder a brake than the metres between ask for (drive.js needs: it goes at u, brakes at b), and a metre a second squared to have its distance again. The model
      alone is out of all measure where the gap is short all at once, a car come in before it or a light turned: 5 m/s² where 2 does, and whoever drives behind that one stands on his brake too */
  const follow = (e, v, g, u, b = 0) => Math.max(e + idm(v, g, u), -(1 + 1.15 * needs({ g, v: u, b }, v)));

  function zips(l, q) { return l.cls > 2 && q.to.cls > 2 && l.kind !== 1 && l.kind !== 2; }
  /** is there another behind c on its own road, nearer than m? (then c does not wait for one further back than that: the ring would never open) */
  const tailed = (c, m) => c.way[c.k].cars.some(g => g !== c && g.s < c.s && c.s - g.s < m);
  /** … or one before h on h's own road, nearer than m: then the place is not h's to take */
  const led = (h, m) => h.way[h.k].cars.some(g => g !== h && g.s > h.s && g.s - h.s < m);
  /** how long a car has been at the line it is at (it may creep there: that is still waiting) */
  const waited = c => (c.came ? time - c.came : 0);
  /** whose turn it is at a crossing: of those who have waited too long at a line that is open to them, with room beyond, the one that has waited longest */
  const turns = new Map(), LONG = [0, 32, 18, 18];
  const places = new Map();
  function whoseTurn() {
    turns.clear(); places.clear(); for (const c of cars) { const g = c.gate; if (!g || c.k !== g.k || waited(c) < 15 || g.w.kind === 1 || zips(g.w, g.nx)) continue; const o = places.get(g.nx.to); if (!o || c.came < o.came || (c.came === o.came && c.id < o.id)) places.set(g.nx.to, c); }   // (a full road beyond: when a place opens in the queue it is his who has stood longest at a line that leads into it)
    for (const c of cars) { const g = c.gate; if (!g || !c.came || !g.w.J || c.k !== g.k || waited(c) < LONG[g.w.kind || 3] || (g.w.kind === 1 && signalState(g.w.sig, g.w.group, time) !== 2)) continue; const f = g.nx.to.cars[0]; if (f && f.v < 3 && f.s - f.half < 2 * c.half + 2.5) continue; if (c.had && time - c.had > 45) c.had = 0; if (c.had && time - c.had > 35) continue; /* (it had its turn and did not get away: another's, for a while) */ const o = turns.get(g.w.J); if (!o || c.came < o.came || (c.came === o.came && c.id < o.id)) turns.set(g.w.J, c); } for (const c of turns.values()) if (!c.had) c.had = time;
  }
  /** seconds from d metres short of a way to s metres along it, at the speed v now */
  const reach_ = (q, d, s, v) => { if (!(q.len > LONG_WAY) || s <= 0) return takes(d + s, v, q.v); const a = takes(d + Math.min(s, q.b0), v, Math.max(q.v, q.from.v)); return s <= q.b0 ? a : a + (Math.min(s, q.b1) - q.b0) / q.v + (s > q.b1 ? takes(s - q.b1, q.v, Math.max(q.v, q.to.v)) : 0); };
  /** seconds for d metres, from the speed v, pulling away up to w */
  const takes = (d, v, w) => { if (d <= 0) return 0; if (v >= w) return d / v; const t = (w - v) / 1.4, e = (v + w) / 2 * t; return e < d ? t + (d - e) / w : (Math.sqrt(v * v + 2.8 * d) - v) / 1.4; };
  /** may car c, `to` metres short of the line its lane ends at, go on over it by the way q? */
  function mayGo(c, l, q, to) {
    const zip = zips(l, q);
    if (zip) { /* two lanes into one at speed: nobody waits at a line there, they fall in one behind the other (step) */ } else if (l.kind === 1) {
      const s = signalState(l.sig, l.group, time); if (s === 0) { c.no = 'red'; return false; }
      if (s === 1) { if (c.yellow === undefined) c.yellow = c.v * c.v / (2 * Math.max(0.1, to - LINE)) > 2.9 && to + (l.hold || 0) <= (() => { const h = l.cars.find(h => h.s > c.s), u = Math.min(c.v, h ? h.v : c.v); return (u + Math.min(u, mostAt(q, 0))) / 2; })() * (untilStop(l.sig, l.group, time) - 0.3);   /* (at the speed it will have there: a turn's, or that of the one before it) */ if (!c.yellow) { c.no = 'yellow'; return false; } } else c.yellow = undefined;
      if (l.hold > 2 && ((c.v > 2 ? 2 * (to + l.hold) / (c.v + Math.min(c.v, mostAt(q, 0))) : takes(to + l.hold, c.v, Math.min(l.v, mostAt(q, 0) + 1.5))) > untilStop(l.sig, l.group, time) - 0.5 || l.cars.some(h => h.s > c.s && h.v < 6))) { c.no = 'far line'; return false; }   // (it waits well short of the painted line: only if it is over that in time)
    } else if (l.kind === 2 && !c.halted) { c.no = 'sign'; return false; }
    // is there room for it beyond: it does not stand in the crossing
    if (l.kind > 1 && q.to.kind === 1 && q.to.len < 2 * c.half + 1 && (signalState(q.to.sig, q.to.group, time) !== 2 || takes(to + q.len + q.to.len, c.v, q.v) > untilStop(q.to.sig, q.to.group, time) - 1)) { c.no = 'short'; return false; }   // (a light just beyond, and no place to stand before it but in the crossing: it goes when that light lets it over too)
    const first = zip ? undefined : q.to.cars[0]; if (first && first !== c && first.v < 3) { if (first.s - first.half < 2 * c.half + 2.5) { c.no = 'full'; return false; } }
    if (!zip) for (const h of q.held) if (h !== c && h.way[h.k] !== q.to) { if (first === undefined || first.v < 3) { const room = (first ? first.s - first.half : q.to.len) - 2 * c.half - 2.5 - q.held.size * 7; if (room < 0) { c.no = 'filling'; return false; } } }
    { const p = zip ? null : places.get(q.to); if (p && p !== c && p.gate.w !== l && c.v < 3 && first && first.v < 5 && first.s - first.half < 4 * c.half + 6 && waited(c) < waited(p)) { c.no = 'its place ' + p.id; return false; } }
    if (!l.J) return true; meets(l.J); const turn = turns.get(l.J), his = turn === c;
    if (turn && !his && !c.blocks && turn.on !== c && turn.gate.w !== l && (q.meet || []).some(m => m.way === turn.gate.nx && !(m.beside && turn.on))) { c.no = 'its turn ' + turn.id; return false; }   // (from beside him at the same light he may go while that one still waits for somebody to be out of its way · A3e: one has stood at its line a round and more: it goes first, and whose way it must cross holds at his own line till it is over)
    const mine = rank(q), v = Math.max(c.v, 3.5);
    for (const m of q.meet) {
      const O = m.way; if (zip && zips(O.from, O)) continue; const other = rank(O), t0 = reach_(q, to, m.a0, c.v), t1 = reach_(q, to, m.a1 + 2 * c.half + 1, c.v);
      for (const h of O.held) { if (h === c || (m.merge && mine > other) || (h.stood > 12 && c.stood > 6) || (h.root === c && c.blocks) || gives(h, c) || (h.root && h.stood > 2 && gives(h.root, c))) continue;   /* (one that stands there and cannot get away does not keep others from going: what is bodily in the way stops them, bodily(); nor does one that stands there because of HIM, whose nose is out over a line too near the crossing: he goes, and then it) */ const s = h.way[h.k] === O ? h.s : h.way[h.k] === O.from ? h.s - O.from.len : O.len + h.s; if (c.v < 1 && h.v < 3 && m.b0 - s - h.half > Math.max(2, to + m.a0)) continue;   /* (it creeps, and is further from where their ways meet than he) */ if (s + h.half < m.b0 && (waited(c) > 38 ? takes(m.b0 - s - h.half, h.v, O.v) > t1 + 1.2 : m.b0 - s - h.half > 25 && takes(m.b0 - s - h.half, h.v, Math.max(O.v, O.from.v)) > t1 + 1.6)) continue;   /* (it is on that way, but far: a long way is a road, and he goes before it as before one that comes along a road) */ if (s - h.half < m.b1 + 1 && !(m.merge && s > m.b0 && h.v > 2 && s - h.half > 4)) { c.no = 'on it ' + h.id; c.on = h; return false; } }   // (someone is on it, or bound to be)
      if (O.from.kind === 1 && signalState(O.from.sig, O.from.group, time) === 0) continue;
      if (!his) for (const { c: h, to: d } of O.near) {
        if (h === c || (h.on && h.v < 0.3 && c.stood > 2 && (h.on === c || (c.blocks && h.on.root === c)))) continue;   /* (it waits for him to be off it, or for one who stands there because of him) */ if (m.beside) { if (waited(h) > 38 && d < 3 && waited(c) <= 38) { c.no = 'its turn ' + h.id; return false; } if (waited(c) > 38 && waited(h) <= 38) continue; }   // (two lanes side by side whose ways cross: the one that has waited a round goes before those just come)
        if (other < mine || (other === mine && !(h.since && (!c.since || h.since < c.since || (h.since === c.since && h.id < c.id))) )) { if (other !== mine || mine !== 3) continue; if (d > to) continue; }
        if (other === mine && mine < 3 && !h.since) continue;
        if (O.from.kind === 2 && !h.halted && other <= mine) continue;
        const a = O.len > LONG_WAY ? reach_(O, d, m.b0, h.v) : takes(d + m.b0, h.v, Math.max(O.v, h.v)), b = O.len > LONG_WAY ? reach_(O, d, m.b1 + 2 * h.half, h.v) : takes(d + m.b1 + 2 * h.half, h.v, Math.max(O.v, h.v)); if (h.v < 0.5 && d > 3 && other > mine) continue; if (a < t1 + (waited(c) > 60 ? 0.6 : 1.6) && b > t0 - 1.0) { c.no = 'coming ' + h.id; return false; }
      }
    }
    return true;
  }

  /* ── whoever is bodily in the way, or will be there first, whatever the roads say of it (a ramp laid on a street's lane, one turning beside another) ── */
  const CELL = 24, grid = new Map(); let tick = 0;
  function file() { grid.clear(); for (const c of cars) { const k = Math.floor(c.x / CELL) * 65536 + Math.floor(c.z / CELL); let g = grid.get(k); if (!g) grid.set(k, g = []); g.push(c); } }
  /** → { h, g: metres free before c's bumper, u: h's speed along c's way } or null */
  function bodily(c) {
    if (c.stood > 5) c.thin = time + 3;                                              // (five seconds stood: it keeps less room, and goes on with that — it moved 5 cm at a time, five seconds between, while its room was measured wide again at each)
    const reach = Math.min(96, c.v * c.v / 7 + c.v * 1.2 + 9), n = Math.ceil(reach / CELL), gx = Math.floor(c.x / CELL), gz = Math.floor(c.z / CELL), ca = Math.cos(c.a), sa = Math.sin(c.a), q = c.way[c.k]; let best = null;
    for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) for (const h of grid.get((gx + i) * 65536 + gz + j) || []) {
      if (h === c || c.way.indexOf(h.way[h.k], c.k) >= 0 || Math.abs(h.y - c.y) > 2.5) continue;   // (w55: one further on along its own way it follows (next, below): taken for a body in its way it had the speed it makes ALONG the piece it is on, and on a short piece that leads from one lane over to the next that is next to none: four cars one after another braked at 5 m/s² for one 35 m ahead that went as fast as they)
      const dx = h.x - c.x, dz = h.z - c.z, f = dx * ca + dz * sa, l = -dx * sa + dz * ca; if (f < -2 || f > reach + 4 || Math.abs(l) > 5 + f * 0.75) continue;
      const ha = Math.cos(h.a), hs = Math.sin(h.a), near = (c.wide + h.wide) / 2 + (c.thin > time ? 0.02 : 0.12 + 0.6 * Math.abs(ha * sa - hs * ca)); let hit = null;
      for (const t of h.v > 0.6 && !h.lets.has(c.id) ? AHEAD : NOW) {                                      // where it is, and where it will be
        let X = h.x, Z = h.z, A = ha, S = hs; if (t) { let k = h.k, e = h.s + h.v * t; while (k + 1 < h.way.length && e > h.way[k].len) { e -= h.way[k].len; k++; } if (!h.way[k].lane && h.way[k].from.kind && h.go !== h.way[k] && k > h.k) break; at(h.way[k], e, p2); X = p2.x; Z = p2.z; A = Math.cos(p2.a); S = Math.sin(p2.a); }
        for (const o of BODY) { const x = X + A * o * h.half, z = Z + S * o * h.half; let d = Math.hypot(x - c.x, z - c.z), k = c.k, e = c.s + d; if (d < c.half * 0.8 && (x - c.x) * ca + (z - c.z) * sa < c.half * 0.4) continue; while (k + 1 < c.way.length && e > c.way[k].len) { e -= c.way[k].len; k++; } at(c.way[k], e, p2); const vx = x - p2.x, vz = z - p2.z, cx = Math.cos(p2.a), cz = Math.sin(p2.a); if (Math.abs(-vx * cz + vz * cx) > near || Math.abs(vx * cx + vz * cz) > 2.5) continue;
          const g = d - c.half - 0.95; if (t) { const mine = g / Math.max(1, c.v); if (mine < t - 0.25 || mine > t + 2.4) continue; } if (!hit || g < hit.g) hit = { h, t, g, u: h.v * Math.max(0, A * cx + S * cz) }; }
        if (hit) break;
      }
      if (hit && (!best || hit.g < best.g)) best = hit;
    }
    if (best && best.t && best.g < 25) c.lets.add(best.h.id); return best;                // (decided once: the other goes)
  }

  /* ── (A3e) no body in another's, ever ──
     Each car CLAIMS the road from its tail to where it would stand if it braked now as hard as it may (STOP). It goes on — keeps its speed,
     gains any — only if the claim that makes lies on nobody else's; else it brakes, and braking never makes a claim longer: so whoever's
     claims are clear of one another now stay so. Two that go the one way may both claim a stretch, one behind the other, if the
     hinder would stand behind the fore were both to brake. What comes before this (the lines, who goes first, room made at a join) is there so that it
     is seldom needed. */
  const STOP = 5.2, ROOM = 0.35;
  /** two lanes into one at speed: how much of the room it will want behind the other a car may still lack, for each metre before the join */
  const OPENS = 0.22;
  /** the pieces a claim lies on: each(piece, the car's middle along it, how far the claim's front reaches along it) */
  function reaches(c, s, v, each) {
    const run = v * v / (2 * STOP), tail = s - c.half - ROOM; let off = s; if (tail < 0 && c.k) { const w = c.way[c.k - 1]; if (each(w, s + w.len, s + w.len + run + c.half + ROOM) === false) return false; if (tail + w.len < 0 && c.k > 1) { const u = c.way[c.k - 2]; if (each(u, s + w.len + u.len, s + w.len + u.len + run + c.half + ROOM) === false) return false; } }
    for (let k = c.k; k < c.way.length; k++) { const w = c.way[k], front = off + run + c.half + ROOM; if (each(w, off, front) === false) return false; if (front <= w.len) break; off -= w.len; } return true;
  }
  /** c stands and cannot go on for the road h has claimed: then h goes, whoever of the two is nearer to where they join */
  const gives = (c, h) => !!c.give && c.give[0] === h.id && c.give[1] > time;
  function claim(c) { if (c.claims) for (const [w, e] of c.claims) { const i = w.claims.indexOf(e); if (i >= 0) w.claims.splice(i, 1); } c.claims = []; c.run = c.v * c.v / (2 * STOP); reaches(c, c.s, c.v, (w, pos, front) => { const e = { c, pos, front }; (w.claims || (w.claims = [])).push(e); c.claims.push([w, e]); }); }
  function unclaim(c) { if (c.claims) for (const [w, e] of c.claims) { const i = w.claims.indexOf(e); if (i >= 0) w.claims.splice(i, 1); } c.claims = null; }
  /** c's body once it is at s (its lane's metres, they may run over into the next piece) */
  function bodyAt(c, s, o) {
    let k = c.k; while (k + 1 < c.way.length && s > c.way[k].len) s -= c.way[k++].len; const q = c.way[k], h = c.half * 0.58, f = s + h, r = s - h; if (f <= q.len || k + 1 >= c.way.length) at(q, f, p0); else at(c.way[k + 1], f - q.len, p0); if (r >= 0 || !k) at(q, r, p1); else { const w = c.way[k - 1]; at(w, w.len + r, p1); }
    o.x = (p0.x + p1.x) / 2; o.z = (p0.z + p1.z) / 2; o.y = (p0.y + p1.y) / 2; o.a = Math.atan2(p0.z - p1.z, p0.x - p1.x); o.half = c.half; o.wide = c.wide; return o;
  }
  const ghost = {};
  /** two hold each other fast, each with its nose in what the other must cross: h stands and has given way — may c pass it, at a walk, body by body? h stays where it is while c does */
  function past(c, h, s, v) {
    if (h.v > 0 || v > 1.8 || h.stood < 3 || !(gives(h, c) || (h.why === 'line' && h.no && h.gate && h.gate.k === h.k && h.gate.to < 2.5 && !gives(c, h)))) return false;   /* (it lets c go first, or stands AT its line and may not go: whose nose is near the way there is no reason to stand in the crossing for as long as that one's light is red, if there is room past it) */
    const m = c.stood > 6 || c.tight > time ? 0.05 : 0.12; for (let d = 0; d <= 10; d += 0.2) if (touch(bodyAt(c, s + d, ghost), h, m)) { h.give = null; c.give = [h.id, time + 10]; return false; }   // (the whole way past it, not a part; if it cannot, the other tries. Two that stood six seconds side by side where two lanes become one take less room: 12 cm there were, and neither went)
    if (m < 0.1) c.tight = time + 4;
    h.hush = c.walk = time + 0.3; return true;
  }
  /** may c be at s going at v? */
  function clear(c, s, v, born) {                                                    // (born: it is not there yet — nor may who comes behind it be too near and too fast to stop for it)
    const run = v * v / (2 * STOP); c.by = null; if (c.through > time) return true;
    return reaches(c, s, v, (w, pos, front) => {
      for (const e of w.claims || []) { const h = e.c; if (h === c) continue; if (born && e.pos <= pos && e.front > pos + run - c.half - ROOM) { c.by = h; return false; } if (e.pos <= pos || h.way[h.k] !== w && !(e.pos > w.len)) continue; if (front > e.pos + h.run - h.half) { c.by = h; return false; } }          // (one before it on its own way)
      const tail = pos - c.half - ROOM;
      for (const m of laps(w)) {
        if (front < m.a0 || tail > m.a1 || !m.way.claims) continue;
        for (const e of m.way.claims) {
          const h = e.c; if (h === c || e.front < m.b0 || e.pos - h.half - ROOM > m.b1) continue;
          if (m.same) {                                                              // (how far it is before c, along the way both go: from where they are, for two lines that run into one are not metre for metre alike)
            const ax = Math.cos(c.a) + Math.cos(h.a), az = Math.sin(c.a) + Math.sin(h.a), n = Math.hypot(ax, az) || 1, ahead = ((h.x - c.x) * ax + (h.z - c.z) * az) / n - (s - c.s);
            const now = ahead + (s - c.s), apart = c.half + h.half + ROOM; if ((now >= apart && run + apart + ROOM <= ahead + h.run) || (-now >= apart && h.run + apart + ROOM <= run - ahead)) continue; }   // (one behind the other now, and where they would stand: side by side neither goes on into it but who claimed it first)
          if (past(c, h, s, v)) continue; c.by = h; return false;
        }
      }
      return true;
    });
  }

  /* ── he ── */
  const KNOT = 35, knot = { at: null, since: 0, n: 0 }; let knots = 0;
  let hims = [];                                                                     // his car, he on foot: each { x, z, y, a, v, half, wide, foot, ahead: [[x, z, seconds], …] }
  const circles = h => (h.foot ? [[h.x, h.z, 0.3]] : [-1.5, 0, 1.5].map(d => [h.x + Math.cos(h.a) * d, h.z + Math.sin(h.a) * d, h.wide / 2]));
  /** a box round points [[x, z, …], …]; how far a point is from it */
  function box(P, b = [1e9, 1e9, -1e9, -1e9]) { for (const p of P) { if (p[0] < b[0]) b[0] = p[0]; if (p[0] > b[2]) b[2] = p[0]; if (p[1] < b[1]) b[1] = p[1]; if (p[1] > b[3]) b[3] = p[1]; } return b; }
  const off_ = (b, x, z) => Math.hypot(Math.max(b[0] - x, 0, x - b[2]), Math.max(b[1] - z, 0, z - b[3]));
  /** a car that turns swings its front corner out past the line its sides keep on the straight: along its way P [[x, z, …], …] how far, m, at each point — to the left of the way in a turn to the right (more than 0), to the right in one to the left (less) */
  function swings(P, half) {
    const n = P.length, out = new Array(n).fill(0); if (n < 5) return out;
    for (let i = 2; i < n - 2; i++) { const ux = P[i][0] - P[i - 2][0], uz = P[i][1] - P[i - 2][1], wx = P[i + 2][0] - P[i][0], wz = P[i + 2][1] - P[i][1], L = (Math.hypot(ux, uz) + Math.hypot(wx, wz)) / 2; if (L > 0.5) out[i] = Math.max(-0.8, Math.min(0.8, wrap(Math.atan2(wz, wx) - Math.atan2(uz, ux)) / L * half * half / 2)); }
    out[0] = out[1] = out[2]; out[n - 1] = out[n - 2] = out[n - 3]; return out;
  }
  /* his car parked at a kerb may stand a hand's breadth or half a metre into a lane (a street with a red kerb has no room for it beside the lanes):
     whoever comes by leans over to the lane's other side by what is wanting, LEAN at the most — it stays in its lane —, and does not stand behind it for ever */
  const LEAN = 0.85, asideOf = (h, side, r, l) => Math.max(0, side + r - Math.abs(l));
  function lean(c, dt) {
    let lat = 0; for (const h of hims) {
      if (!h.parked || (h.x - c.x) ** 2 + (h.z - c.z) ** 2 > 520 || Math.abs((h.y || 0) - c.y) > 3) continue; const q = c.way[c.k]; at(q, c.s, p2); const along = (h.x - p2.x) * Math.cos(p2.a) + (h.z - p2.z) * Math.sin(p2.a);
      let k = c.k, s = c.s + along; while (s > c.way[k].len && k + 1 < c.way.length) s -= c.way[k++].len; while (s < 0 && k > 0) s += c.way[--k].len; at(c.way[k], s, p2); const l = -(h.x - p2.x) * Math.sin(p2.a) + (h.z - p2.z) * Math.cos(p2.a), need = asideOf(h, c.wide / 2 + 0.12, h.wide / 2, l);
      if (!need || need > LEAN || Math.abs(Math.cos(h.a - p2.a)) < 0.9) continue; const t = Math.max(0, Math.min(1, (21 - Math.abs(along)) / 14)); lat = (l > 0 ? -1 : 1) * Math.min(LEAN, need + 0.2) * t * t * (3 - 2 * t);
    }
    const most = 0.25 * c.v * dt; c.lat += Math.max(-most, Math.min(most, lat - c.lat));   // (as it drives on, never on the spot)
  }
  /* … and where it stands in a lane outright (more than LEAN) that lane is SHUT for as long as it is parked there: nobody is put on it, and at the crossing before it whoever
     would have gone into it goes into the one beside it. (A street's kerb is where the bake parks him; an arterial has no room at its kerb but its last lane.) */
  let shutKey = null; const turned = new Map(), shut = new Set();
  function shutLanes() {
    const own = hims.filter(h => h.parked), key = own.length ? own.map(h => Math.round(h.x) + ',' + Math.round(h.z)).join('|') + '|' + stamp : ''; if (key === shutKey) return; shutKey = key;
    const anew = l => { l.joins = null; l.laps = null; if (l.J) cross.delete(l.J); lapped = -1; nearStamp = -1; };
    for (const [l, was] of turned) if (lanes.get(l.id) === l) { l.next = was; anew(l); } turned.clear(); shut.clear(); if (!own.length) { nearStamp = -1; return; }
    for (const h of own) for (const l of lanes.values()) {
      if (l.cls > 2) continue; let best = null; for (let i = 0; i + 1 < l.n; i++) { const ax = l.P[2 * i], az = l.P[2 * i + 1], dx = l.P[2 * i + 2] - ax, dz = l.P[2 * i + 3] - az, L2 = dx * dx + dz * dz || 1e-9, t = Math.max(0, Math.min(1, ((h.x - ax) * dx + (h.z - az) * dz) / L2)), d = Math.hypot(ax + dx * t - h.x, az + dz * t - h.z); if (!best || d < best[0]) best = [d, Math.atan2(dz, dx)]; }
      if (best && best[0] < 0.95 + 0.12 + h.wide / 2 - LEAN && Math.abs(Math.cos(best[1] - h.a)) > 0.9) shut.add(l);
    }
    const into = new Map(); for (const l of lanes.values()) for (const [id] of l.next) { if (!into.has(id)) into.set(id, []); into.get(id).push(l); }
    const todo = [...shut]; for (let k = 0; k < todo.length && k < 40; k++) for (let q = todo[k], n = 0; q && n < 6; n++) {                 // (a street is many of the map's pieces: back to the crossing they come from)
      const F = into.get(q.id) || []; at(q, 0, p0); const x = p0.x, z = p0.z, a = p0.a; let N = null;
      for (const m of lanes.values()) { if (shut.has(m) || m.cls !== q.cls) continue; at(m, 0, p1); const dx = p1.x - x, dz = p1.z - z, on = dx * Math.cos(a) + dz * Math.sin(a), off = Math.abs(-dx * Math.sin(a) + dz * Math.cos(a)); if (Math.abs(on) < 5 && off > 2.3 && off < 5 && Math.cos(p1.a - a) > 0.98 && (!N || off < N[0])) N = [off, m]; }
      if (F.length && F.every(f => !f.J || f.J > 199999)) { const f = F.find(f => Math.cos(at(f, f.len, p1).a - a) > 0.98); if (!f || shut.has(f)) break; shut.add(f); q = f; continue; }
      if (N) for (const f of F) { if (!turned.has(f)) turned.set(f, f.next); f.next = f.next.some(([id]) => id === N[1].id) ? f.next.filter(([id]) => id !== q.id) : f.next.map(([id, t]) => (id === q.id ? [N[1].id, t] : [id, t])); anew(f); }
      else for (const f of F) { const on = f.next.filter(([id]) => id !== q.id); if (on.length) { if (!turned.has(f)) turned.set(f, f.next); f.next = on; anew(f); } else if (!shut.has(f)) { shut.add(f); todo.push(f); } }      // (the street's one lane that way: whoever comes to the crossing goes another way, and what leads into it alone is shut with it. S Normandie Ave south of W Redondo Beach Blvd: a car stood behind his for ten minutes, and all the crossing with it)
      break;
    }
    nearStamp = -1;
  }
  /** how far ahead on its way car c first meets him → { g: metres free, u: his speed along it } or null */
  function meetsHim(c) { let b = null; for (const h of hims) { const m = meetsOne(c, h); if (m && (!b || m.g < b.g)) b = m; } return b; }
  /** he stands at c's side, and the room there is less than one keeps driving by: can c's body, as it turns, go on past him? (side by side at a line, he half in the lane he was going over to: c waited for him and he for c, for ever) */
  function slips(c, him) { for (let d = 0; d < 2 * (c.half + him.half) + 5; d += 0.25) if (touch(bodyAt(c, c.s + d, ghost), him, 0.06)) return false; return true; }
  const fits_ = (sooner, v, his) => sooner * his > 4 + 0.6 * his + Math.max(0, his - v) ** 2 / 6;      // (… one that comes there so much sooner, at v, need he not brake for at more than 3 m/s²)
  const joins_ = w => (w.lane ? w.cls === 3 && w.kind === 3 && w.J > 199999 || w.cls === 3 && w.next.length === 1 && (lanes.get(w.next[0][0]) || {}).cls === 4 : w.from.cls === 3 && w.to.cls === 4);      // (a ramp's last lane, or its way onto the freeway)
  function meetsOne(c, him) {
    const joins = joins_(c.way[c.k]), most = joins ? 140 : Math.min(90, c.v * c.v / 4 + c.v * 2.5 + 12), far = most + 6 + (him.ahead && him.ahead.length ? Math.hypot(him.ahead[him.ahead.length - 1][0] - him.x, him.ahead[him.ahead.length - 1][1] - him.z) : 0); if ((him.x - c.x) ** 2 + (him.z - c.z) ** 2 > far * far || Math.abs((him.y || 0) - c.y) > 3) return null;
    if (!him.foot && him.v < 0.3 && (c.stood > 3 || c.slip > time) && slips(c, him)) { c.slip = time + 2; return null; }
    const C = circles(him), still = him.v < 0.3 && !him.foot; let k = c.k, s = c.s, d = 0, best = null;
    const along0 = (him.x - c.x) * Math.cos(c.a) + (him.z - c.z) * Math.sin(c.a), with_ = Math.cos(him.a - c.a) > 0.85 && !him.foot;   // (side by side, the one way: who is in front has the way, the other falls in behind — he the same, aheadOf)
    const far_ = with_ && along0 > 0 ? Math.max(most, 140) : most; let by = false, behind_ = with_ && !joins && along0 < 0 && him.v > 3 && !!him.ahead && !him.ahead.some(([x, z]) => (x - c.x) ** 2 + (z - c.z) ** 2 < 2.6);   // (behind_: he comes from behind, one way with it, and it is not in his lane yet)
    const bb = him.bb || (him.bb = box(him.ahead || [], box(C)));
    const sw = him.foot || !him.ahead ? null : him.sw || (him.sw = swings(him.ahead, him.half));
    for (; d < far_; d += 1, s += 1) {
      while (s > c.way[k].len) { s -= c.way[k].len; if (++k >= c.way.length) return best; } at(c.way[k], s, p2); const away = off_(bb, p2.x, p2.z); if (away > 5) { const j = Math.floor(away) - 4; d += j; s += j; continue; }   // (nowhere near him: on by so much at once)
      const ax = Math.cos(p2.a), az = Math.sin(p2.a), side = c.wide / 2 + (him.foot ? 0.55 : still ? (him.parked || c.way[k].lane ? 0.12 : 0.4) : 0.3);
      for (const [x, z, r] of C) { const along = (x - p2.x) * ax + (z - p2.z) * az, l = -(x - p2.x) * az + (z - p2.z) * ax, off = Math.abs(l); if (Math.abs(along) < 0.8 && off < side + r) { if (him.parked && Math.abs(Math.cos(him.a - p2.a)) >= 0.9 && asideOf(him, side, r, l) <= LEAN) continue; if (d < c.half - 1 && along < 0) continue; const u = him.v * Math.max(0, Math.cos(him.a - p2.a)); return { g: d + along - r - c.half, u }; } }
      if (behind_ && d > c.half) for (const [x, z] of him.ahead) {                      // it will come out into his lane, he behind it on that way: only where he need not stand on the brake for it — where it would be when it is there, at the speed it can have by then
        if ((x - p2.x) ** 2 + (z - p2.z) ** 2 > (side + him.wide / 2) ** 2) continue; const u = Math.sqrt(c.v * c.v + 3 * d), T = 2 * d / (c.v + u), back = -along0 - c.half - him.half; if (letsIn(back + d - him.v * T, him.v - u)) { behind_ = false; break; } return { g: Math.max(0.3, d + 0.8), u: 0, soft: 4 };   // (one that stood at the side of his lane pulled out 64 m before him who came at 20 m/s: W Redondo Beach Blvd, tea-station-gardena-anza-spencer-earl)
      }
      if (d > c.half && !by && (joins || !(with_ && along0 < 0))) for (const [n, [x, z, t]] of ((him.v < 0.3 && (c.stood > 2 || c.first > time) ? (c.first = Math.max(c.first || 0, time + 3), null) : him.ahead) || []).entries()) {                      // where he will be: whoever is there first goes
        if ((x - p2.x) ** 2 + (z - p2.z) ** 2 > (side + him.wide / 2 + (sw ? Math.abs(sw[n]) : 0)) ** 2) continue; const mine = (d - c.half) / Math.max(1.5, c.v);
        if (joins && Math.cos(him.a - p2.a) > 0.8) { if (fits_(t - mine, c.v, him.v)) { by = true; break; } const D = d - c.half - 2 * him.half - 3, T = Math.max(0.4, t); return { g: Math.max(2.5, D), u: him.v, acc: Math.max(-4.5, 2 * (D - c.v * T) / (T * T)) }; }   // (off a ramp onto the freeway he is on: before him where he need not brake for it, else behind him — it goes no faster than has it a car's length and three metres short of where the two ways come together when he is there. That it was in front, 9 m, at 16 m/s to his 23, gave it the way: the two were in one lane side by side, at Rosecrans Ave; and one came in at 9 m/s 68 m before him who drove 29)
        if (with_) { const back = along0 - c.half - him.half, cl = c.v - him.v; if (!letsIn(back, cl) && back / cl < t + 1) { by = true; break; } return { g: Math.max(2.5, back), u: him.v, soft: t < 2.5 ? 5 : 3 }; }   // (he will come into its lane: it falls back behind him now, if it can at its ease; else it goes by, and he waits)
        if (t <= mine + 0.6 && t > mine - 3.2) { if (!best) { const u = him.v * Math.max(0, Math.cos(him.a - p2.a)); best = { g: d - 2.4 - c.half - him.half, u }; } break; }
      }
      if (best) return best;
    }
    return null;
  }
  /** c's way, from s along its piece k where it first touches his path on: does it go on along that path (a turn into his lane), or over it and away? */
  function turnsIn(c, k, s, path) {
    let n = 0; for (const far of [7, 11, 15]) { let q = k, r = s + far; while (r > c.way[q].len) { r -= c.way[q].len; if (++q >= c.way.length) return n > 0; } at(c.way[q], r, p3); if (!path.some(([x, z, a]) => (x - p3.x) ** 2 + (z - p3.z) ** 2 < 4 && Math.cos(p3.a - a) > 0.94)) return false; n++; }
    return true;
  }
  /** for his own car: along the points of its path [[x, z, a, metres from its middle], …] who is in its way → { g: metres free before his bumper, v: its speed along his way, b: how hard it is braking, id, cross: their ways only meet, most: the speed at which he lets it by, more: [the others] }, first the one
      that holds him down most, or null. (The nearest alone was not enough: one at his side in the lane he was going over to, 25 m on at his own speed, hid the queue's end 70 m before him.) */
  function aheadOf(path, v, half, wide, y = 0) {
    const all = []; if (!path.length) return null; const [x0, z0] = path[0], last = path[path.length - 1], reach = last[3] + 12, bb = box(path), sw = swings(path, half);
    for (const c of cars) {
      if ((c.x - x0) ** 2 + (c.z - z0) ** 2 > (reach + 60) ** 2 || Math.abs(c.y - y) > 3) continue;
      const ca = Math.cos(c.a), sa = Math.sin(c.a), away = off_(bb, c.x, c.z);
      if (away < 6 && c.v < 1.5) {                                                    // (one that stands or creeps: his own body is laid along his way and tried against its body — a nose out in the crossing is a corner, and he turns past it: the circles below let him touch it, 8 cm at Nash St × Mariposa Ave)
        const m = touch({ x: x0, z: z0, a: path[0][2], y: c.y, half, wide }, c, 0.2) ? 0.02 : 0.2; for (const [x, z, a, d] of path) { if (d > 40) break; if (d > 0.3 && touch({ x, z, a, y: c.y, half, wide }, c, m)) { all.push({ g: Math.max(0, d - 1.2), v: Math.max(0, c.v * Math.cos(c.a - a)), b: Math.max(0, -c.acc), id: c.id }); break; } }
      }
      if (away < 6) for (const [n, [x, z, a, d]] of path.entries()) {
        const ax = Math.cos(a), az = Math.sin(a); let hit = null;
        for (const e of [-c.half + 0.9, 0, c.half - 0.9]) { const px = c.x + ca * e, pz = c.z + sa * e, along = (px - x) * ax + (pz - z) * az, l = -(px - x) * az + (pz - z) * ax; if (Math.abs(along) < 0.8 && Math.abs(l) < (wide + c.wide) / 2 + 0.25 + (l * sw[n] < 0 ? Math.abs(sw[n]) : 0)) hit = Math.min(hit ?? 1e9, along - 0.9); }
        if (hit !== null) { if (d < half - 1 && hit < 0) continue;
          const sn = Math.sin(c.a - a), l0 = -(c.x - x) * az + (c.z - z) * ax, gone = ((wide + c.wide * Math.abs(Math.cos(c.a - a))) / 2 + c.half * Math.abs(sn) + 0.4 - l0 * Math.sign(sn)) / Math.max(0.05, Math.abs(sn));      // (gone: how far it has to go to be out of his way)
          if (c.v * Math.abs(sn) > 1.5 && (c.acc >= 0 || c.v * c.v / (-2 * c.acc) > gone + 3) && (d - half) / Math.max(1.5, v) > gone / c.v + 0.7) break;   /* (it crosses, and will be gone from his way before he is there: at Crenshaw × Redondo Beach Blvd he stood on the brake 50 m before one that turned across, which had left his lane a second and a half later) */
          all.push({ g: d + hit - half, v: Math.max(0, c.v * Math.cos(c.a - a)), b: Math.max(0, -c.acc), id: c.id }); break; }
      }
      // its way crosses his further on: whoever is there first goes
      if (c.v > 0.4) { let k = c.k, s = c.s, q = 0; const go = Math.min(Math.cos(c.a - path[0][2]) > 0.85 ? 140 : 70, Math.max(c.v * 5, c.way[c.k].lane === false ? 26 : 0)); for (let d = 0; d < go; d += 1.5, s += 1.5) { while (s > c.way[k].len) { s -= c.way[k].len; if (++k >= c.way.length) { q = 1; break; } } if (q) break; if (!c.way[k].lane || k > c.k) { const w = c.way[k]; if (w.lane === false && w.from.kind && c.go !== w && c.way[c.k] !== w) break; } at(c.way[k], s, p2); if (d < c.half) continue; const w_ = off_(bb, p2.x, p2.z); if (w_ > 5) { const j = Math.floor(w_) - 4; d += j; s += j; continue; } let met = false;
        for (const [x, z, a, e] of path) { if (e < half || (x - p2.x) ** 2 + (z - p2.z) ** 2 > ((wide + c.wide) / 2 + 0.3) ** 2) continue; met = true; const mine = (e - half) / Math.max(1.5, v), its = (d - c.half) / c.v, side = Math.cos(c.a - path[0][2]) > 0.85, front = (c.x - x0) * Math.cos(path[0][2]) + (c.z - z0) * Math.sin(path[0][2]) >= 0; if (front && its < mine - 0.6 && !joins_(c.way[c.k]) && turnsIn(c, k, s, path)) all.push({ g: Math.max(1.5, e - d - half - c.half), v: c.v, id: c.id, cross: true });   // (it comes into his lane before him and stays in it: he follows it from here on, as if it were there already. Taken for one that crosses and is gone, it was seen 47 m off, at 5 m/s to his 17: W Redondo Beach Blvd, black-angus-torrance-gardena-2112)
          else if (joins_(c.way[c.k]) ? fits_(mine - its + 0.2, c.v, v) && its > mine - 5 : side ? front && its < mine + 1.5 && its > mine - 3.2 : its < mine - 0.6 && its > mine - 3.2) { const g = side ? Math.max(1.5, (c.x - x0) * Math.cos(path[0][2]) + (c.z - z0) * Math.sin(path[0][2]) - half - c.half) : e - 1.2 - half - c.half; all.push({ g, v: Math.max(0, c.v * Math.cos(p2.a - a)), id: c.id, cross: true }); }
          else if (side && !front) { const back = -((c.x - x0) * Math.cos(path[0][2]) + (c.z - z0) * Math.sin(path[0][2])) - half - c.half, cl = c.v - v; if (!letsIn(back, cl) && back / cl < mine + 1) all.push({ g: Math.max(0.5, e - half - c.half - 1), v: c.v, id: c.id, cross: true, most: Math.max(0, e - half - 0.5) * cl / (back + 2 * c.half + 2 * half + 1.5) }); }   // (one comes from behind in the lane he means to go into, too near and too fast to slow for him: he goes no faster than has him there when it is by)
          break; }
        if (met) break; } }
    }
    if (!all.length) return null; all.sort((a, b) => behind(a, v) - behind(b, v) || a.id - b.id); const top = all[0]; if (all.length > 1) top.more = all.slice(1); return top;
  }

  /* ── coming and going ── */
  let eye = null, hour = 1, wanted = 0, near = [], nearStamp = -1, nearAt = [1e9, 1e9];
  /* a freeway's lane that runs into the one beside it, a ramp's that runs into the freeway's: each of them carries its part of what the lane beyond can take, and so do the lanes they come from
     (both full, twice as many came as it takes: a queue stood on I-405 behind every lane that ends); and one that ends in a street, at a light, what a light lets through (I-105's end at
     Sepulveda Blvd: a kilometre of cars stood there). (ZIP: two into one take turns, and a queue there gets away more slowly than a stream comes on.) lane → its part, 1: all; and who comes to a fork goes by the parts too (takes_) */
  const OUTLET = 0.35, ZIP = 0.7, part = new Map(), intoF = new Map(); let partStamp = -1;
  const liking = (q, turn) => (turn === 0 ? 5 : 1) * [0.35, 1, 2, 1.2, 4][q.cls] * (q.next.length ? 1 : 0.02), takes_ = (l, q) => (l.cls < 3 ? 1 : q.cls < 3 ? OUTLET : (part.get(q) ?? 1) * (intoF.get(q) > 1 ? ZIP / intoF.get(q) : 1));
  function parts() {
    if (partStamp === stamp) return; partStamp = stamp; part.clear(); intoF.clear(); const F = [...lanes.values()].filter(l => l.cls > 2);
    for (const l of F) for (const [id] of l.next) { const q = lanes.get(id); if (q && q.cls > 2) intoF.set(q, (intoF.get(q) || 0) + 1); }
    for (let pass = 0, moved = true; pass < 30 && moved; pass++) { moved = false; for (const l of F) { let s = 0, most = 0; for (const [id, turn] of l.next) { const q = lanes.get(id); if (!q) { s = most = 1; break; } const b = liking(q, turn); s += b * takes_(l, q); most = Math.max(most, b); } const w = Math.min(l.kind === 1 || l.kind === 2 ? OUTLET : 1, most ? s / most : 1); if (Math.abs((part.get(l) ?? 1) - w) > 0.01) { part.set(l, w); moved = true; } } }
  }
  /** can he see that point: { x, z, dx, dz (where he looks), cos (of half what he sees, a little more) } */
  function seen(x, z) { if (!eye) return true; const ux = x - eye.x, uz = z - eye.z, d = Math.hypot(ux, uz); if (d > FAR) return false; if (d < BACK) return true; return (ux * eye.dx + uz * eye.dz) / d > eye.cos; }
  function around() {
    if (nearStamp === stamp && Math.hypot(eye.x - nearAt[0], eye.z - nearAt[1]) < 25) return; nearStamp = stamp; nearAt = [eye.x, eye.z]; near = []; parts(); let sum = 0; wantedOf[0] = wantedOf[1] = 0;
    for (const l of lanes.values()) { const m = l.n >> 1, d = Math.min(Math.hypot(l.P[0] - eye.x, l.P[1] - eye.z), Math.hypot(l.P[2 * m] - eye.x, l.P[2 * m + 1] - eye.z), Math.hypot(l.P[2 * l.n - 2] - eye.x, l.P[2 * l.n - 1] - eye.z)); if (d > OUT || l.len < 14 || !l.next.length || shut.has(l)) continue; const w = l.len / 1000 * PER_KM[l.cls] * (part.get(l) ?? 1); wantedOf[l.cls > 2 ? 1 : 0] += w; near.push([l, sum += w]); }
    wanted = wantedOf[0] + wantedOf[1];
  }
  /* (the freeway's and the streets' are counted apart: on the freeway the others drive along with him and never fall behind, while a street's are left behind and new ones come in their place —
     counted together, half of those came on the freeway, ever more of them round him, till it stood) */
  const wantedOf = [0, 0], fast = q => ((q.lane ? q : q.to).cls > 2 ? 1 : 0);
  /* on a freeway a stream comes in where it would come from: at the rim of what is held, on its way in as he sees it (put anywhere along it, each new car added to all that came from further back:
     twice the stream at the far end) */
  function comesIn(v) { const h = hims[0], u = h && !h.foot && !h.parked ? h.v : 0, x = p0.x - eye.x, z = p0.z - eye.z; return Math.hypot(x, z) > OUT - 160 && (Math.cos(p0.a) * v - (u ? Math.cos(h.a) * u : 0)) * x + (Math.sin(p0.a) * v - (u ? Math.sin(h.a) * u : 0)) * z < 0; }
  function come(tries, any, only) {
    around(); const most = Math.min(MOST, wanted * hour), k_ = wanted > 0 ? most / wanted : 0; if (!near.length) return; const there = [0, 0]; for (const c of cars) there[fast(c.way[c.k])]++;
    for (let n = 0; n < tries && cars.length < most; n++) {
      const r = R() * near[near.length - 1][1]; let lo = 0, hi = near.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (near[m][1] < r) lo = m + 1; else hi = m; } const l = near[lo][0]; if (only && !only.has(l.key) || there[fast(l)] >= wantedOf[fast(l)] * k_) continue; const s = 4 + R() * (l.len - 8); at(l, s, p0);
      if (Math.hypot(p0.x - eye.x, p0.z - eye.z) > OUT || (!any && seen(p0.x, p0.z)) || (any && hims.some(h => Math.hypot(p0.x - h.x, p0.z - h.z) < 22))) continue; let v = l.v * (0.8 + R() * 0.15); if (!any && l.cls > 2 && !comesIn(v)) continue; { const on = l.J ? [] : joins(l); if (on.length) { const w = Math.min(...on.map(q => Math.min(q.v, q.to.v))); v = Math.min(v, Math.sqrt(w * w + 2 * 1.2 * Math.max(0, l.len - s - 1))); } }   /* (w55: no faster than it can go on) */ if (l.J) { if (l.hold === undefined) meets(l.J); if (l.kind && s > l.len - (l.hold || 0) - 4) continue; v = Math.min(v, Math.sqrt(2 * 1.6 * Math.max(0, l.len - s - 5 - (l.hold || 0)))); }
      if (any && hims.some(h => { if (h.foot || h.parked) return false; const dx = p0.x - h.x, dz = p0.z - h.z, u = dx * Math.cos(h.a) + dz * Math.sin(h.a), w = h.v || 0; return Math.cos(h.a - p0.a) > 0.5 && Math.abs(dz * Math.cos(h.a) - dx * Math.sin(h.a)) < 3 && Math.abs(u) < 9 + Math.max(1.8 * Math.max(v, w), (u > 0 ? w * w - v * v : v * v - w * w) / 3); })) continue;   // (put down with him on the move — a jump along the drive —: in his lane none so near before him, or behind, that the one behind would have to brake for it at more than 1.5 m/s²; att-anza-1a from 8962 m to 9462 m: 3.06)
      let free = true; for (const c of cars) if (Math.abs(c.x - p0.x) < 70 && Math.abs(c.z - p0.z) < 70 && Math.abs(c.y - p0.y) < 3 && Math.hypot(c.x - p0.x, c.z - p0.z) < 9 + 1.8 * Math.max(v, c.v) && Math.cos(c.a - p0.a) > 0.5 && Math.abs(-(c.x - p0.x) * Math.sin(p0.a) + (c.z - p0.z) * Math.cos(p0.a)) < 3) { free = false; break; } if (!free) continue; for (const c of l.cars) { const g = c.s - s; if (g > 0 ? g < 9 + 1.8 * v : -g < 9 + 1.8 * c.v) { free = false; break; } } if (!free) continue; for (const j of joins(l)) for (const c of j.cars) if (c.s + l.len - s < 9 + 1.8 * v) free = false; if (!free) continue;
      const c = put(l, s, v); if (c) { there[fast(l)]++; l.cars.push(c); used.add(l); l.cars.sort((a, b) => a.s - b.s); }
    }
  }

  const used = new Set(), hold = (q, c) => { q.held.add(c); used.add(q); };
  /** every car off the road, and what each had claimed of it: a claim left behind by a car that is gone holds the others at a crossing for good */
  function empty() { for (const c of cars) unclaim(c); cars.length = 0; for (const l of lanes.values()) l.cars.length = 0; for (const l of lanes.values()) if (l.joins) for (const q of l.joins) { q.cars.length = 0; q.held.clear(); q.near.length = 0; } used.clear(); }
  /** who: { him: [his car, he], eye, hour: 'sang' …, came: the squares whose ground has just come up round him, their cars with it } · jumped: he was put somewhere else, the page black: the streets are filled at once */
  function step(dt, now, who, jumped) {
    time = now; hims = who.him || []; eye = who.eye; hour = HOUR[who.hour] ?? 1; if (!(dt > 0) && !jumped) return; if (!lanes.size) return;
    shutLanes(); lay(); if (jumped) { empty(); around(); come(1500, true); }
    file(); tick++;
    /* who is on what */
    for (const q of used) { q.cars.length = 0; if (!q.lane) { q.held.clear(); q.near.length = 0; } } used.clear();      // (only what somebody was on: thousands of lanes lie round him)
    for (const c of cars) { const q = c.way[c.k]; used.add(q); q.cars.push(c); }
    for (const q of used) if (q.cars.length > 1) q.cars.sort((a, b) => a.s - b.s);
    for (const c of cars) { const q = c.way[c.k]; if (!q.lane) q.held.add(c); if (c.go) hold(c.go, c); if (c.k && !c.way[c.k - 1].lane && c.s < c.half + 1) hold(c.way[c.k - 1], c); }
    /* the next line each comes to that may stop it, and by which way it means to go on there */
    for (const c of cars) {
      if (c.go && c.go.from === c.way[c.k] && !zips(c.go.from, c.go)) { const to = c.go.from.len - c.s - c.half - (c.go.from.hold || 0); if (c.go.from === c.way[c.k] && (to > 0.1 && c.v * c.v / (2 * to) < 2.6 || (c.v < 0.3 && to > -0.9 && c.go.from.kind === 1 && c.go.from.len - c.s - c.half > 0 && signalState(c.go.from.sig, c.go.from.group, time) === 0))) { c.go.held.delete(c); c.go = null; } }   // (as long as it can still stop at the line it looks again)
      c.look = Math.max(25, c.v * 3 + c.v * c.v / (2 * 1.8) + 10); onward(c, c.look); c.gate = null; let d = -c.s;
      for (let k = c.k; k < c.way.length - 1 && d < Math.max(c.look, c.v * 6); k++) { const w = c.way[k], nx = c.way[k + 1]; if (w.lane && w.next.length && (w.kind || w.J) && c.go !== nx) { if (w.J && w.hold === undefined) meets(w.J); const to = d + w.len - c.half - (w.hold || 0); if (to > -1 || k > c.k) { c.gate = { c, w, nx, to, k }; nx.near.push(c.gate); used.add(nx); } break; } d += w.len; }
    }
    whoseTurn();
    /* who stands because of whom, along the row of them to its head: one whose nose is out over a line in another road's way is itself what all of them wait for — it goes, whoever's turn it is */
    for (const c of cars) c.blocks = c.freed > time;                                    // (for two seconds once it is said: said anew at each step it was so at every other one, for it had no reason left to stand at its line at the ones between — and never moved)
    for (const c of cars) { c.root = null; if (c.stood < 2) continue; let h = c, by = false; for (let n = 0; n < 12; n++) { const b = h.body && h.body.g < GAP + 1 && h.body.h.v < 0.3 ? h.body.h : h.why === 'claim' && h.by && h.by.v < 0.3 && gives(h, h.by) ? h.by : null, o = b || (h.ahead && h.ahead.v < 0.3 && h.why === 'next' ? h.ahead : null); if (!o || o === c || (h.gate && h.why === 'line')) break; by = !!b; h = o; }   /* (… whose body is in its way, or whose road it lets go first) */ if (h !== c) { c.root = h; if (by && h.stood > 2 && h.gate && h.why === 'line') { h.blocks = true; h.freed = time + 2; } } }
    for (const c of cars) if (c.stood > 3 && (c.id + tick) % 10 === 0 && !clear(c, c.s + 0.25, 0.5) && c.by.stood > 3 && !gives(c.by, c)) c.give = [c.by.id, time + 10];   // (it stands, and could not go if it would: whoever's road it is goes past it)
    /* (w46) a knot that does not come undone: one of some fifty whole drives ended with him behind others that stood for good, each in the way of the next one's road. Out of his sight such a one is taken away (below); in his sight nobody was. Two that have
       stood KNOT seconds across one another in a crossing: the one goes on at a walk through the other, and keeps to the rules again once it is in nobody. And where HE has stood so long with no light or sign holding whoever stands at the head of his row, that one does */
    const atRed = h => { const l = h.way[h.k]; return h.why === 'line' && h.v < 0.3 && l.lane && (l.kind === 1 ? signalState(l.sig, l.group, time) !== 2 : l.kind === 2 && /^sign/.test(h.no || '')); };      // (it goes when its light lets it: no knot)
    for (const c of cars) { const b = c.by; if (!c.stood) { c.across = 0; continue; } if (c.why !== 'claim' || !b || b === c || b.stood < 1 || atRed(b) || (b.root && atRed(b.root))) continue; c.across = (c.across || 0) + dt;      // (across: how long they have held one another with no light that holds either)
      if (c.across > 15 && c.stood > KNOT && b.stood > KNOT && !c.way[c.k].lane && !c.way.includes(b.way[b.k]) && !(b.through > time) && !(c.through > time)) { c.through = time + 6; knots++; } }
    { const H = hims[0], q = H && H.drives && cars.find(h => h.id === H.behind), r = q && (q.root || q), line = r && r.v < 0.3 && r.why === 'line' ? r.no || '' : '', long = /^(full|filling|short)/.test(line) ? 100 : KNOT;
      if (!H || !H.drives) knot.at = null; else if (!knot.at || Math.hypot(H.x - knot.at[0], H.z - knot.at[1]) > 2 || /^(red|yellow|far|sign)/.test(line) || (r && atRed(r))) { knot.at = [H.x, H.z]; knot.since = time; knot.n = 0; }
      else if (time - knot.since > long && q && q.stood > 20 && r.stood > 20) { knot.since = time - long + 12; (knot.n++ % 2 ? q : r).through = time + 6; knots++; } }   // (they too must have stood: he may wait a minute in one place while a queue moves past before him, and whoever has just come to rest there is no knot — on Hawthorne Blvd at Torrance's south such a one walked through three before it, over the line at red. And a road that is full beyond the line empties at its own light)
    for (const c of cars) {
      const q = c.way[c.k], look = c.look, lim = Math.max(0.5, mostAt(q, c.s) * (q.lane ? c.style : 1)); let a = PULL * (1 - (c.v / lim) ** 4), d = -c.s, lead = null;
      if (c.v > lim * 1.02) a = Math.max(-BRAKE, a); c.why = '';
      if (!q.lane && q.len > LONG_WAY && q.b0 > c.s && q.v < c.v) { const e = -(c.v * c.v - q.v * q.v) / (2 * Math.max(0.5, q.b0 - c.s - 1)); if (e < -0.9) a = Math.min(a, e); }   // (the bend further on along this way)
      for (let k = c.k; k < c.way.length && d < look; k++) {
        const w = c.way[k]; if (k > c.k && w.v < c.v) { const g = Math.max(0.5, d - 1 + (w.lane ? 0 : w.b0 || 0)); const e = -Math.min((c.v * c.v - w.v * w.v) / (2 * g), Math.max(0.9, 2.5 * (c.v - w.v))); if (e <= -0.9) a = Math.min(a, e); }   // (w55: in the last metre no harder than what it goes too fast by asks: a quarter of a metre a second too much had it stand on the brake for a step or two, and whoever drove behind it with it)
        if (!lead) { for (const h of w.cars) if (h !== c && (k > c.k || h.s > c.s || (h.s === c.s && h.id > c.id))) { lead = [d + h.s - h.half - c.half, h.v, h]; c.ahead = h; break; } }
        if (w.lane && !lead) for (const j of joins(w)) if (j !== c.way[k + 1]) for (const h of j.cars) if (h !== c && beside(h, j, c.way[k + 1])) { const g = d + w.len + h.s - h.half - c.half; if (!lead || g < lead[0]) lead = [g, h.v, h]; }   // (one turning off the same lane, its tail still in it)
        if (!w.lane && w.J) { meets(w.J); const zip = zips(w.from, w); for (const m of w.meet || []) if (m.merge || (zip && zips(m.way.from, m.way))) { const mine = d + m.a1; if (mine < 0) continue; const row = []; for (const h of m.way.held) if (h !== c) { const O = m.way, q = h.way[h.k]; row.push([m.b1 - (q === O ? h.s : q === O.from ? h.s - O.from.len : O.len + h.s), h]); } if (zip) for (const { c: h, to } of m.way.near) if (h !== c) row.push([to + h.half + (m.way.from.hold || 0) + m.b1, h]);
            row.sort((a, b) => a[0] - b[0]); for (const [its, h] of row) if (fall(mine, its, h, d + m.a0)) break; }   // (the nearest of them first: before whom he goes, before all behind that one he goes too — he had stood with the road clear for one that came fast from far behind a queue of its own)
   // (another coming into the same lane beside it: the one nearer goes first, the other falls in behind)
          function fall(mine, its, h, there) { if (its < -h.half - 2) return false;
             if (zip && c.v < 5 && h.v < 5) { const he = its < mine - 0.3 || (its <= mine + 0.3 && h.id < c.id); if (!he) { c.lets.delete(h.id); h.lets.add(c.id); return true; } h.lets.delete(c.id); c.lets.add(h.id); }   // (two of a freeway's lanes into one, creeping: the nearer first, always — what was settled between two of them at speed held a third behind the one and before the other, and a ring of them stood with the road clear before them)
             if (zip && (c.v >= 5 || h.v >= 5)) {   // (A3e: … and at speed: in the order they come to it, settled while both are far, and the one behind leaves room for the one before it little by little on the way there. Looked at only once side by side, each braked to a stand at the join with the next car a hundred metres off)
               let he = c.lets.has(h.id) ? true : h.lets.has(c.id) ? false : null; if (he === null) { const p = mine / Math.max(c.v, 4), u = its / Math.max(h.v, 4); he = Math.abs(mine - its) > 10 && Math.abs(c.v - h.v) < 0.25 * Math.max(c.v, h.v) ? its < mine : u < p || (u === p && h.id < c.id); if (Math.min(mine, its) < 240) (he ? c : h).lets.add((he ? h : c).id); }
               if (!he) return true; const D = Math.max(0, there - c.half), g = mine - its - h.half - c.half + OPENS * D; if (g > 2) { const e = Math.max(-BRAKE, idm(c.v, g, h.v) + PULL * (1 - (c.v / lim) ** 4)); if (e < a) { a = e; c.why = 'merge'; c.whom = h; } return false; } }
             if (c.v < 1.5 && h.v < 1.5 && Math.abs(mine - its) < 14 && Math.abs(c.slow - h.slow) > 10 && !((c.slow > h.slow) === (mine > its) && (tailed(mine > its ? h : c, Math.abs(mine - its)) || led(mine > its ? c : h, Math.abs(mine - its) + 2))) && !gives(c, h) && !gives(h, c) && !(c.body && c.body.h === h) && !(h.body && h.body.h === c)) { if (c.slow > h.slow) { c.lets.delete(h.id); h.lets.add(c.id); return true; } h.lets.delete(c.id); c.lets.add(h.id); }   // (in a queue: one of these, one of those — who has crept there longest)
             if (c.v < 0.6 && h.v < 0.6 && h.body && h.body.h === c && h.body.g < GAP + 1 && !(c.body && c.body.h === h) && !gives(c, h)) { c.lets.delete(h.id); h.lets.add(c.id); return true; }   // (that one stands right behind him, whatever was settled between them)
             if (c.v < 0.4 && h.v < 0.4 && c.slow > 12 && h.slow > 12 && its > mine + 3 && !gives(c, h)) { c.lets.delete(h.id); h.lets.add(c.id); return true; }   // (both have crept there a while: the nearer goes, whatever was settled when the other came at speed. A car had let one behind HIM go first, who could not, for it stood before him: Torrance Blvd × Village Ln)
             if (gives(h, c)) { c.lets.delete(h.id); h.lets.add(c.id); return true; } if (h.lets.has(c.id) && !gives(c, h)) return true; if (c.stood > 2 && h.stood > 2) { const he = gives(c, h) ? true : c.body && c.body.h === h ? true : h.body && h.body.h === c ? false : its < mine || (its === mine && h.id < c.id); if (!he) { c.lets.delete(h.id); h.lets.add(c.id); return true; } h.lets.delete(c.id); c.lets.add(h.id); }   // (both stand: the nearer goes, so that no ring of cars waits for itself)
             if (!c.lets.has(h.id)) { if (h.stood < 1 && (c.stood > 4 && its > h.v * h.v / 3.4 + 12 || Math.max(waited(c), c.stood) > 15 && its - (mine - there) > h.v * h.v / 5 + 7)) { h.lets.add(c.id); return true; } const p = mine / Math.max(c.v, 3), u = its / Math.max(h.v, 3), first = Math.abs(mine - its) > 9 && (mine > its) === (p > u - 1) ? mine - its : p - u; if (first < 0 || (first === 0 && h.id > c.id)) return true; if (Math.abs(mine - its) < 25) c.lets.add(h.id); } const g = mine - its - h.half - c.half, r = there - c.half, upTo = c.v < 4 && r > 1 ? Math.max(-4, PULL + idm(c.v, r + GAP, 0)) : -99;   /* (in a queue: each goes on up to where the two roads come together, and waits there, not wherever he was) */
             if (g > 2) { const e = Math.max(upTo, -BRAKE, idm(c.v, g, h.v) + PULL * (1 - (c.v / lim) ** 4)); if (!lead && g < 6 + c.v) { if (e < a) { a = e; c.why = 'merge'; c.whom = h; } } } else { let e = h.v < c.v + 1 ? -2 : -0.6; if (upTo > -99) e = upTo; else if (r > 0) e = Math.max(-4, Math.min(e, PULL + idm(c.v, r + GAP, Math.min(h.v, Math.max(0, c.v - 2))))); if (e < a) { a = e; c.why = 'merge'; c.whom = h; } } } }
        d += w.len;
      }
      if (c.gate) {
        const { w, nx, to } = c.gate; if (to < 3 && !c.came) c.came = time; if (w.kind >= 2 && to < 1.6 && c.v < 0.35) { if (!c.since) c.since = time; if (time - c.since > 1.1) c.halted = true; }
        if (waited(c) > 20 && c.k === c.gate.k && to > -0.5 && c.v < 0.3 && /^f/.test(c.no || '')) { const o = joins(w).find(j => j !== nx && j.to.next.length && (w.kind !== 1 || Math.abs(j.turn - nx.turn) < 2) && !(j.to.cars[0] && j.to.cars[0].s - j.to.cars[0].half < 2 * c.half + 4) && !j.held.size); if (o) { c.way.length = c.k + 1; c.way.push(o); onward(c, c.look); c.no = ''; continue; } }   // (the road it means to go into is full, another it may take is not: it takes that)
        const ok = to < Math.max(45, c.v * 5) ? mayGo(c, w, nx, Math.max(0, to)) : w.kind === 0; if (ok) c.no = ''; if (!/^on/.test(c.no || '')) c.on = null;
        if (ok && to - LINE < c.v * c.v / (2 * 2.6) + c.v * 0.2 + 0.6) { c.go = nx; hold(nx, c); }
        if (!ok) { const g = to - LINE + GAP; { const e = g < GAP && c.v < 0.3 ? -1 : Math.max(-(0.2 + 1.1 * c.v * c.v / (2 * Math.max(0.3, to - LINE))), PULL * (1 - (c.v / Math.max(0.5, w.v)) ** 4) + idm(c.v, Math.max(0.1, g), 0)); if (e < a) { a = e; c.why = 'line'; } } }   // (w55: as hard as the metres there are ask for, no harder: a light that turned yellow 48 m before one at 15 m/s had it brake at 4.5 m/s² where 2.4 stops it)
      }
      { const l = c.way[c.k], on = c.go || (c.gate && c.gate.k === c.k ? null : c.way[c.k + 1]), D = l.lane && l.kind === 1 && on ? l.len - c.s - c.half : -1; if (D > 0.3 && l.hold > 2 && (signalState(l.sig, l.group, time) === 0 || (signalState(l.sig, l.group, time) === 1 && (c.v > 1 ? 2 * D / (c.v + Math.min(c.v, on.v)) : takes(D, c.v, on.v + 1)) > untilStop(l.sig, l.group, time) - 0.3)) && c.v * c.v / (2 * Math.max(0.1, D - 0.3)) < 2.6) { const e = c.v < 0.3 && D < LINE + 0.6 ? -1 : PULL + idm(c.v, Math.max(0.1, D - LINE + GAP), 0); if (e < a) { a = e; c.why = 'line'; } } }   // (past a line it kept well back, and red before it is over the painted one: it stops at that; so does one that was put on the lane beyond that line and never came to it: where a ramp comes in beside Sepulveda Blvd the line is kept 30 m back, and four of a queue put there went over at red)
      { const z = c.way[c.way.length - 1]; if (z.lane && !joins(z).length && d < look && seen(z.P[2 * z.n - 2], z.P[2 * z.n - 1])) { const e = PULL + idm(c.v, Math.max(0.1, d - c.half), 0); if (e < a) { a = e; c.why = 'end'; } } }   // (it stops where the ground ends only if he sees that end; else it drives on and is gone: every freeway lane's cars braked to a stand at the last square loaded, a kilometre off, and stood back from there)
      if (lead) { const e = follow(PULL * (1 - (c.v / lim) ** 4), c.v, lead[0], lead[1], Math.max(0, -lead[2].acc)); if (e < a) { a = e; c.why = 'next'; } }
      if ((c.id + tick) % 4 === 0) c.body = bodily(c); else if (c.body) c.body.g -= (c.v - c.body.u) * dt; if (c.body && !gives(c.body.h, c)) { const e = follow(PULL, c.v, Math.max(0.1, c.body.g), c.body.u); if (e < a) { a = e; c.why = 'body'; } }
      const h = meetsHim(c); if (h) { const e = h.acc ?? Math.max(h.soft ? -h.soft : -99, PULL + idm(c.v, Math.max(0.1, h.g), h.u)); if (e < a) { a = e; c.why = 'he'; } } c.forHim = !!h;
      if (c.walk > time && c.v > 1.3) a = Math.min(a, 0);
      if (c.through > time) { a = c.v < 2 ? 0.8 : -0.4; c.why = 'through'; if (c.gate && c.gate.k === c.k && c.gate.to < 1.5) { c.go = c.gate.nx; hold(c.go, c); } if (c.through < time + 0.3 && (cars.some(h => h !== c && touch(c, h, 0)) || hims.some(h => !h.foot && touch(c, h, 0)))) c.through = time + 0.6; }
      a = Math.max(-HARD, Math.min(PULL, a)); const most = (a < c.acc ? 9 : 3) * dt; c.acc += Math.max(-most, Math.min(most, a - c.acc)); if (a < -3.4 && c.acc > a) c.acc = a;
    }
    for (const c of cars) {
      { const v = Math.max(0, c.v + c.acc * dt); if (v > 0 && c.hush > time && c.v < 0.05 && !(c.through > time)) { c.v = 0; c.acc = 0; c.why = 'claim'; } else if (v > 0 && !clear(c, c.s + v * dt, v)) { c.acc = c.v > 0.05 ? -STOP : 0; if (c.v <= 0.05) c.v = 0; c.why = 'claim'; if (c.stood > 2 && c.by.stood > 2 && !gives(c.by, c)) c.give = [c.by.id, time + 10]; } }
      const v = Math.max(0, c.v + c.acc * dt); if (v < (c.acc < -4 ? 0.003 : 0.02) && c.acc < 0) { c.v = 0; c.acc = Math.max(c.acc, -0.5); } else c.v = v; c.s += c.v * dt; c.brake = c.acc < -0.5 || (c.v < 0.1 && c.acc <= 0.05); c.stood = c.v < 0.1 ? c.stood + dt : 0; c.slow = c.v < 1.5 ? c.slow + dt : c.v > 4 ? 0 : c.slow;
      while (c.s > c.way[c.k].len && c.k + 1 < c.way.length) { c.s -= c.way[c.k].len; c.k++; if (c.go === c.way[c.k]) c.go = null; if (c.way[c.k].lane) c.lets.clear(); c.since = 0; c.came = 0; c.halted = false; c.yellow = undefined; if (c.k > 2) { c.way.splice(0, c.k - 1); c.k = 1; } }
      const nx = c.way[c.k].lane ? c.way[c.k + 1] : c.way[c.k], left = c.way[c.k].lane ? c.way[c.k].len - c.s : 0; c.turn = nx && !nx.lane && nx.turn && left < 45 ? nx.turn : 0; lean(c, dt); pose(c); claim(c);
    }
    for (let k = cars.length - 1; k >= 0; k--) { const c = cars[k], d = Math.hypot(c.x - eye.x, c.z - eye.z), end = c.way[c.way.length - 1], out = end.lane && !joins(end).length && c.way[c.k] === end && end.len - c.s < 8; if ((d > OUT + 60 || out || c.stood > 130 || (c.stood > 40 && c.why === 'claim')) && !seen(c.x, c.z)) { unclaim(c); cars.splice(k, 1); } }   // (out of his sight, too: one that stands in another, or will not get away)
    if (who.came && who.came.size) come(who.came.size * 160, true, who.came); come(8, false);
  }
  return { addTile, addLaps, laps, lay, clear, dropTile, step, empty, cars, lanes, part, aheadOf, joins, meets, at, has: key => tiles.has(key), keys: () => [...tiles.keys()], stats: () => ({ knots, cars: cars.length, wanted: Math.round(wanted * hour), lanes: lanes.size }) };
}
