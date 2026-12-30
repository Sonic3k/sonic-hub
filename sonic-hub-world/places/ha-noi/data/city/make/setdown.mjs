// What stands beside the streets that are written down, set where there is room for it: node setdown.mjs [drawn.json]      (drawn.py runs it at its end; by itself after a change to the houses of a square, some three minutes)
// The rows of motorbikes and cars left standing, the trees, poles and small things were read off pictures, each so many metres along a street and across it; the kerbs and fronts beside them were measured later, and better, and some rows came to
// stand out on the roadway, astride a kerb or in a house. Here each is looked at on the ground as the page has it, in every year it is there (tools/city-ground.mjs: standing): what stands badly goes to the nearest spot, three metres off at most (four and a half: out of an alley's way, up to a kerb), where it
// stands well in all its years and clear of its neighbours (a motorbike may turn along the kerb for it); one of the parked that finds none is left out, a pole or a tree stays and is named. And each parked one is told what it stands on: a walk, or a kerb's
// height lower (2000 more in its throw of the dice: engine/city/traffic.js, rows). Trees deep within a house stay: a crown over the roofs of a block is what one sees there.
// So with whatever stands one in the other (a pole in a trunk; one tree told twice: the lower one goes), or in the way of an alley where it crosses the walk; and a steel lamp whose arm hangs over the walk, where a kerb rounds its corner, goes up to that
// kerb, its arm square to it. The city's own trees and poles among them, too: such a one is left out by its number (tout, sout) and written down anew where it goes.
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const HERE = path.dirname(fileURLToPath(import.meta.url)), FILE = path.resolve(process.argv[2] || path.join(HERE, '../../../world/city/drawn.json')); process.env.DRAWN = FILE;
const { cityOf, housesIn, standing, groundAt, signsOf, mouths, inMouth, blocks, crowd, foot, unlit, REACH, inWay, HUNG, YARD, TRUNK, overKerb } = await import('../../../../../tools/city-ground.mjs');
const t0 = Date.now(), C = await cityOf(), D = JSON.parse(fs.readFileSync(FILE)), [Y0, Y1] = D.years, KINDS = { cars: { at: 0, yrs: 4 }, trees: { at: 0, yrs: 4 }, poles: { at: 0, yrs: 5 }, things: { at: 1, yrs: 4 } }, SQ = Object.keys(D.sq).filter(k => Object.keys(KINDS).some(w => (D.sq[k][w] || []).length)).map(k => [...k.split('_').map(Number), k]);
const BASE = { '~trees': 'tout', '~poles': 'sout' }; for (const w in BASE) KINDS[w] = KINDS[w.slice(1)]; const known = new Map(), signs = signsOf(C.base), others = new Map(), cm = v => Math.round(v * 100);      // (known: the city's own among them, as they would be written down here)
const itemOf = id => { const [k, w, m] = id.split('|'); return w in BASE ? known.get(id) : D.sq[k][w][m]; }, RANK = w => (!w ? 0 : w.endsWith('trees') ? 1 : w.endsWith('poles') ? 2 : 3);
/** everything that stands on a square that day: [what, x, z, foot, whose (the row here it comes from, or none)] */
async function everything(i, j, k, r, y) {
  const d = D.sq[k], t = await C.W.numbers(i, j), by = new Map(), L = [], q8 = (a, f) => { for (let n = 0; n < a.length; n += 8) f(a, n); };
  for (const w of ['trees', 'poles', 'things']) (d[w] || []).forEach((q, m) => { if (alive(q, KINDS[w].yrs, y)) by.set(`${w} ${q[KINDS[w].at]} ${q[KINDS[w].at + 1]}`, `${k}|${w}|${m}`); });
  for (const [w, l, p, of] of [['trees', 'tout', t.tp, n => [t.tk[3 * n], t.tk[3 * n + 1], Y0, Y1]], ['poles', 'sout', t.sp, n => [t.sk[3 * n], t.sk[3 * n + 1], t.sk[3 * n + 2]]]]) { const no = new Set(d[l]); let n = 0; for (let b = 0; b < d.n[w === 'trees' ? 2 : 3]; b++) if (!no.has(b)) { const id = `${k}|~${w}|${b}`, at = `${w} ${p[2 * n]} ${p[2 * n + 1]}`; if (!by.has(at)) by.set(at, id); known.set(id, [p[2 * n], p[2 * n + 1], ...of(n)]); n++; } }
  q8(r.items.trees, (a, n) => L.push(['tree', a[n], a[n + 1], foot('tree', a[n + 3]), by.get(`trees ${cm(a[n])} ${cm(a[n + 1])}`)])); q8(r.items.poles, (a, n) => L.push(['pole', a[n], a[n + 1], foot('pole'), by.get(`poles ${cm(a[n])} ${cm(a[n + 1])}`), Math.round(a[n + 2]), a[n + 3]]));
  for (const [n, x, z] of r.things || []) if (!HUNG.has(n)) L.push([n, x, z, foot(n), by.get(`things ${cm(x)} ${cm(z)}`)]); for (const q of r.lights || []) L.push(['light', q[7], q[8], foot('light')]); for (const [n, x, z] of r.stops || []) L.push([n, x, z, foot(n)]); for (const [x, z] of r.posts || []) L.push(['post', x, z, foot('post')]); for (const [n, x, z] of signs(i, j, r)) if (n !== 'hedge') L.push([n, x, z, foot(n)]);
  return L;
}
const alive = (q, k, y) => q.length <= k + 1 || (q[k] <= y && y <= q[k + 1]), isCar = q => Math.floor(q[3] / 1000) % 2 === 1;
const bad = new Map(), when = new Map(), low = new Map(), told = {}, ill = (id, what, y) => { if (!bad.has(id)) { bad.set(id, new Set()); when.set(id, new Set()); } bad.get(id).add(what); when.get(id).add(y); }; let n = 0;

for (let y = Y0; y <= Y1; y++) {                                                                    // ── which stand badly, and in which year ──
  await C.when(y + '-06-09');
  for (const [i, j, k] of SQ) {
    const r = await C.square(i, j), d = D.sq[k]; if (!r) continue; const S = standing(r, await housesIn(C.W, i, j)), g = groundAt(r.ground), M = mouths(r, g), L = await everything(i, j, k, r, y);
    for (const [w, o] of Object.entries(KINDS)) (d[w] || []).forEach((q, m) => {
      if (!alive(q, o.yrs, y) || (w === 'things' && HUNG.has(q[0]))) return; const x = q[o.at] / 100, z = q[o.at + 1] / 100, id = `${k}|${w}|${m}`; n++;
      if (w === 'cars') { const l = low.get(id) || [0, 0]; low.set(id, l); l[S.level(x, z) === 0 ? 0 : 1]++; const what = S.parked(x, z, q[2] * Math.PI / 180, isCar(q)); if (what) ill(id, what, y); if (blocks(M, x, z)) ill(id, 'in the way of an alley', y); }
      else if (S.indoors(x, z, 2.6, 0.4)) ill(id, 'in a house', y); else if (S.aside(x, z, 1.15, 0.3)) ill(id, 'in an alley beside a walk', y);
    });
    { const t = r.items.trees; for (const [what, x, z, , id] of L) if (what === 'tree' && id) for (let n = 0; n < t.length; n += 8) if (t[n] === x && t[n + 1] === z) { if (overKerb(g, x, z, t[n + 2], t[n + 3]) > 0.09) ill(id, 'over the kerb', y); break; } }
    for (const [what, x, z, , id, sort, a] of L) { if (!id) continue; if (blocks(M, x, z)) ill(id, 'in the way of an alley', y); if (what === 'pole' && unlit(g, sort, x, z, a)) ill(id, 'its arm over no roadway', y); }
    for (const [a, b, far] of crowd(L)) { const [p, q] = [L[a], L[b]], u = RANK(p[4] && p[4].split('|')[1]), v = RANK(q[4] && q[4].split('|')[1]); if (!u && !v) continue; const go = u > v ? p : v > u ? q : p[0] === 'tree' && p[3] < q[3] ? p : q; ill(go[4], (p[0] === 'tree' && q[0] === 'tree') || (p[0] === q[0] && p[5] === q[5] && far < 0.3) ? 'told twice' : 'in another', y); }
    for (const [what, x, z, f, id] of L) { const n = id || `${k}|${what} ${cm(x)} ${cm(z)}`; if (!others.has(k)) others.set(k, new Map()); const O = others.get(k); if (!O.has(n)) O.set(n, { what, x, z, f, y: new Set() }); O.get(n).y.add(y); }
  }
}
for (const [id, s] of bad) for (const what of s) { const k = `${id.split('|')[1]} ${what}`; told[k] = (told[k] || 0) + 1; }
console.log(`${n} looked at over the years, ${bad.size} stand badly:`, told, Math.round((Date.now() - t0) / 1000) + ' s');

const STEP = 0.2, NET = 1000, HOUSE = 4, DRIVEN = 8, MID = 16, MOUTH = 32, TAR = 64, LANE = 128, patches = new Map(), of = new Map(); for (const id of bad.keys()) { const k = id.split('|')[0]; if (!of.has(k)) of.set(k, []); of.get(k).push(id); }
for (let y = Y0; y <= Y1; y++) {                                                                    // ── what lies round each of them, five metres every way, in each of its years ──
  await C.when(y + '-06-09');
  for (const [i, j, k] of SQ) {
    if (!of.has(k)) continue; const r = await C.square(i, j); if (!r) continue; const S = standing(r, await housesIn(C.W, i, j)), M = mouths(r), net = new Uint8Array(NET * NET).fill(255);
    const cell = (a, b) => { if (a < 0 || b < 0 || a >= NET || b >= NET) return 3; const n = b * NET + a; if (net[n] < 255) return net[n]; const x = (a + 0.5) * STEP, z = (b + 0.5) * STEP, s = S.sort(x, z), e = s === 'road' || s === 'lane' ? inWay(r, x, z) : -9, by = s === 'road' ? inWay(r, x, z, true) : -9; return (net[n] = S.level(x, z, s) | (S.house(x, z) ? HOUSE : 0) | (by >= YARD ? DRIVEN : 0) | (e > 0.35 ? MID : 0) | (inMouth(M, x, z) > -0.3 ? MOUTH : 0) | (s === 'road' ? TAR : s === 'lane' ? LANE : 0)); };
    for (const id of of.get(k)) {
      const [, w] = id.split('|'), o = KINDS[w], q = itemOf(id); if (!alive(q, o.yrs, y) || S.level(q[o.at] / 100, q[o.at + 1] / 100) === 2) continue; const A = Math.floor(q[o.at] / 100 / STEP), B = Math.floor(q[o.at + 1] / 100 / STEP), H = w !== 'cars' ? 34 : isCar(q) ? 27 : 22, N = 2 * H + 1, P = new Uint8Array(N * N); P.half = H; P.x = (A + 0.5) * STEP - q[o.at] / 100; P.z = (B + 0.5) * STEP - q[o.at + 1] / 100;
      for (let b = 0; b < N; b++) for (let a = 0; a < N; a++) P[b * N + a] = cell(A + a - H, B + b - H);
      if (!patches.has(id)) patches.set(id, []); const L = patches.get(id), u = L[L.length - 1]; if (!u || u.some((v, c) => v !== P[c])) L.push(P);
    }
  }
}
console.log('round them:', Math.round((Date.now() - t0) / 1000) + ' s');

const at = (P, x, z) => { const N = 2 * P.half + 1, a = Math.round((x - P.x) / STEP) + P.half, b = Math.round((z - P.z) / STEP) + P.half; return a < 0 || b < 0 || a >= N || b >= N ? 3 : P[b * N + a]; };
const FAR = 3.2, OFF = []; for (let b = -22; b <= 22; b++) for (let a = -22; a <= 22; a++) if (a * a + b * b <= 484) OFF.push([a * STEP, b * STEP, Math.hypot(a, b) * STEP]); OFF.sort((p, q) => p[2] - q[2]);
/** how far off the nearest roadway is there, and which way: [metres, x, z], or nothing within two metres */
const kerbAt = (P, x, z, of = TAR) => { let m = 9, u = 0, v = 0; for (const [a, b, e] of OFF) { if (e > 2) break; if (at(P, x + a, z + b) & of) { m = Math.min(m, e); if (e < m + 0.9 && e) { u += a / e; v += b / e; } } } return m > 8 ? null : [m, u / (Math.hypot(u, v) || 1), v / (Math.hypot(u, v) || 1)]; };
const turned = ([, u, v]) => Math.round((Math.atan2(u, -v) / (2 * Math.PI) * 255 + 255) % 255) % 255;                 // (a lamp's turn, by which its arm points that way)
/** which way a lamp's arm of the length l points best from there: out over a roadway in the most of its years, and of those ways the one nearest to square with the kerb (e: kerbAt) */
const aimed = (L, x, z, l, [m, u, v]) => { let best = null; for (let k = 0; k < 48; k++) { const a = k / 24 * Math.PI, c = Math.cos(a), s = Math.sin(a), n = L.filter(P => [0.7, 1].some(f => { const q = at(P, x + c * l * f, z + s * l * f); return q & (TAR | LANE) || (q & 3) === 2; })).length + (c * u + s * v) / 4; if (!best || n > best[0]) best = [n, c, s]; } return turned([m, best[1], best[2]]); };
/** by what lies round it: does it stand well there? (the same as tools/city-ground.mjs: standing.parked, on a net of 20 cm) */
const well = (P, x, z, a, car) => {
  const c = Math.cos(a), s = Math.sin(a), v = (u, w) => at(P, x + c * u - s * w, z + s * u + c * w), [L, B] = car ? [2.05, 0.84] : [0.92, 0.3], on = (car ? [[-1.3, -0.72], [-1.3, 0.72], [1.3, -0.72], [1.3, 0.72], [0, 0]] : [[-0.62, 0], [0, 0], [0.62, 0]]).map(q => v(...q)); if (on.some(l => (l & 3) !== (on[0] & 3) || (l & 3) > 1 || l & (MID | MOUTH))) return false;
  for (const q of car ? [[-1.3, -0.72], [-1.3, 0.72], [1.3, -0.72], [1.3, 0.72]] : [[-0.62, 0], [0.62, 0]]) for (const [a, b] of [[0.16, 0], [-0.16, 0], [0, 0.16], [0, -0.16]]) if ((v(q[0] + a, q[1] + b) & 3) !== (on[0] & 3)) return false;      // (not a hand from the kerb's edge)
  for (const u of [-1, -0.5, 0, 0.5, 1]) for (const w of [-1, -0.4, 0, 0.4, 1]) if (v(u * (L + 0.22), w * (B + 0.22)) & HOUSE) return false; if (on[0] & 3 || !on.some(l => l & DRIVEN)) return true; if (!car) return false;
  for (const e of [0.15, 0.4]) { for (const w of [-B - e, B + e]) if ([-1, 0, 1].every(u => (v(u * L, w) & 3) === 1)) return true; } return false;      // (along a kerb, close by it)
};
/** two that stand, one in the other? [x, z, a, half its length, half its breadth] */
const clash = (p, q) => { const d = [q[0] - p[0], q[1] - p[1]]; for (const t of [p[2], p[2] + Math.PI / 2, q[2], q[2] + Math.PI / 2]) { const c = Math.cos(t), s = Math.sin(t), r = o => Math.abs((Math.cos(o[2]) * c + Math.sin(o[2]) * s) * o[3]) + Math.abs((-Math.sin(o[2]) * c + Math.cos(o[2]) * s) * o[4]); if (Math.abs(d[0] * c + d[1] * s) > r(p) + r(q)) return false; } return true; };
const years = (q, k) => (q.length <= k + 1 ? [Y0, Y1] : [q[k], q[k + 1]]), meet = (a, b) => a[0] <= b[1] && b[0] <= a[1], done = {}, out = new Map(), gone = new Map(), stay = []; const plus = w => { done[w] = (done[w] || 0) + 1; };
for (const [k, ids] of of) {                                                                        // ── where each goes ──
  const d = D.sq[k], left = new Set(ids), boxOf = q => [q[0] / 100, q[1] / 100, q[2] * Math.PI / 180, isCar(q) ? 2.1 : 0.94, isCar(q) ? 0.9 : 0.29], posts = ['trees', 'poles', 'things'].flatMap(w => (d[w] || []).filter(q => w !== 'things' || !HUNG.has(q[0])).map(q => [q[KINDS[w].at] / 100, q[KINDS[w].at + 1] / 100, 0, 0.2, 0.2, years(q, KINDS[w].yrs)]));
  for (const id of ids) {
    const [, w, m] = id.split('|'), o = KINDS[w], q = itemOf(id), L = patches.get(id) || [], Y = years(q, o.yrs), X = q[o.at] / 100, Z = q[o.at + 1] / 100; left.delete(id); let to = null;
    if (w === 'cars') {
      const car = isCar(q), a0 = q[2] * Math.PI / 180, near = (d.cars || []).map((p, i) => [p, i]).filter(([p, i]) => i !== +m && !left.has(`${k}|cars|${i}`) && !(out.get(k) || new Set()).has(i) && meet(Y, years(p, 4)) && Math.hypot(p[0] / 100 - X, p[1] / 100 - Z) < 8).map(([p]) => boxOf(p)).concat(posts.filter(p => meet(Y, p[5]) && Math.hypot(p[0] - X, p[1] - Z) < 6));
      let best = 99; for (const [turn, dear] of car ? [[0, 0]] : [[0, 0], [Math.PI / 2, 1.3], [0.7, 0.7], [-0.7, 0.7]]) for (const [dx, dz, e] of OFF) { if (e + dear >= best || e > FAR) break; if (!L.every(P => well(P, dx, dz, a0 + turn, car))) continue; const b = [X + dx, Z + dz, a0 + turn, car ? 2.1 : 0.94, car ? 0.9 : 0.29]; if (near.some(p => clash(b, p))) continue; best = e + dear; to = b; break; }
      if (!to) { if (!out.has(k)) out.set(k, new Set()); out.get(k).add(+m); plus('left out'); continue; }
      q[0] = Math.round(to[0] * 100); q[1] = Math.round(to[1] * 100); q[2] = Math.round(to[2] * 180 / Math.PI + 720) % 360; plus('parked, moved'); const l = [0, 0]; for (const P of L) l[at(P, to[0] - X, to[1] - Z) & 3 ? 1 : 0]++; low.set(id, l); continue;
    }
    const why = bad.get(id), own = !(w in BASE), kind = w.replace('~', ''), all = others.get(k) || new Map(), f = kind === 'things' ? foot(q[0]) : foot(kind === 'trees' ? 'tree' : 'pole', q[3] / 10), lamp = kind === 'poles' && REACH[q[2]], was = [q[o.at], q[o.at + 1]], cables = to => { if (kind === 'poles' && d.drops) d.drops = d.drops.filter(c => { if (c[0] !== was[0] || c[1] !== was[1]) return true; if (to) { c[0] = to[0]; c[1] = to[1]; } return !!to; }); };
    const fell = () => { if (own) { if (!gone.has(k)) gone.set(k, {}); (gone.get(k)[w] ||= new Set()).add(+m); } else (d[BASE[w]] ||= []).push(+m); all.delete(id); cables(null); };
    if (why.has('told twice')) { fell(); plus(kind + ', told twice'); continue; }
    const about = [...all].filter(([n, p]) => n !== id && Math.hypot(p.x - X, p.z - Z) < 5.4 && [...p.y].some(y => y >= Y[0] && y <= Y[1])).map(([, p]) => p), apart = (dx, dz) => about.every(p => Math.hypot(X + dx - p.x, Z + dz - p.z) >= (kind === 'trees' && p.what === 'tree' ? 2 : p.f + f + 0.35));
    const edge = lamp && L[0] ? kerbAt(L[0], 0, 0) : null, most = lamp && !why.has('its arm over no roadway') ? Math.max(1, edge ? edge[0] + 0.2 : 1) : 1, byKerb = (dx, dz) => { if (!lamp) return true; const e = kerbAt(L[0], dx, dz); return !!e && e[0] >= 0.5 && e[0] <= most; };      // (a lamp of steel stands by the kerb, or its arm would light the walk)
    const wide = !!lamp || why.has('in the way of an alley'), big = kind === 'trees' ? TRUNK[q[2] & 31] * q[3] / 10 + 0.1 : 0, clear = why.has('over the kerb') ? Math.max(0.4, big) : 0.4, up = why.has('in an alley beside a walk') || wide, spot = (dry, room = apart) => OFF.find(([dx, dz, e]) => (wide || e <= FAR) && L.every(P => { const c = at(P, dx, dz); return !(dry && (c & 3) !== 1) && !(c & (HOUSE | DRIVEN | MID | MOUTH | TAR)) && !(up && c & LANE) && (c & 3) < 2 && [0, 1, 2, 3, 4, 5, 6, 7].every(t => { const q = at(P, dx + clear * Math.cos(t * Math.PI / 4), dz + clear * Math.sin(t * Math.PI / 4)); return !(q & (HOUSE | DRIVEN | MID | (why.has('over the kerb') ? TAR : 0))) && (!dry || (q & 3) === 1); }); }) && room(dx, dz) && byKerb(dx, dz));
    const walk = spot(true), any = why.has('in an alley beside a walk') ? null : spot(false); to = walk && (!any || walk[2] < any[2] + 1) ? walk : any; if (!to && !why.has('in another')) to = spot(true, () => true) || (why.has('in an alley beside a walk') ? null : spot(false, () => true));      // (on a walk rather than in the alley beside it)
    if (!to && why.has('over the kerb') && L[0]) { const now = kerbAt(L[0], 0, 0), far = OFF.filter(([dx, dz, e]) => e < 1.2 && L.every(P => { const c = at(P, dx, dz); return !(c & (HOUSE | DRIVEN | MID | MOUTH | TAR | LANE)) && (c & 3) === 1; }) && apart(dx, dz)).map(p => [p, Math.min(...L.map(P => { const e = kerbAt(P, p[0], p[1]); return e ? e[0] : 2; }))]).sort((a, b) => b[1] - a[1] || a[0][2] - b[0][2])[0]; if (far && far[1] > (now ? now[0] : 0) + 0.05) to = far[0]; else if (why.size === 1) { plus('trees, on a strip as narrow as their foot'); continue; } }      // (no room for all of its foot: as far from the roadway as the walk lets it)
    if (!to && kind === 'things') { const Y_ = []; for (let y = Y[0]; y <= Y[1]; y++) if (!when.get(id).has(y)) Y_.push(y); if (Y_.length && Y_.at(-1) - Y_[0] === Y_.length - 1) { q[4] = Y_[0]; q[5] = Y_.at(-1); plus('things, there only in the years in which no house stands on their spot'); continue; } }
    if (!to && why.has('its arm over no roadway')) { const e = L[0] && kerbAt(L[0], 0, 0, TAR | LANE); if (e) { q[3] = aimed(L, 0, 0, lamp, e); if (!own) { (d[BASE[w]] ||= []).push(+m); (d[kind] ||= []).push(q); } plus('lamps, turned where they stand'); continue; } }
    if (!to) { if (!own && kind === 'trees' && (why.has('in the way of an alley') || why.has('in another'))) { fell(); plus('trees, felled'); continue; } stay.push(`${kind} ${(X + +k.split('_')[0] * 200).toFixed(1)}, ${(Z + +k.split('_')[1] * 200).toFixed(1)} (${[...why].join(', ')})`); plus(kind + ', no room'); continue; }
    q[o.at] = Math.round((X + to[0]) * 100); q[o.at + 1] = Math.round((Z + to[1]) * 100); if (lamp && why.has('its arm over no roadway')) { q[3] = aimed(L, to[0], to[1], lamp, kerbAt(L[0], to[0], to[1])); plus('lamps, brought up to their kerb'); } else plus(kind + ', moved');
    if (!own) { (d[BASE[w]] ||= []).push(+m); (d[kind] ||= []).push(q); } cables([q[o.at], q[o.at + 1]]); const e = all.get(id); if (e) { e.x = q[o.at] / 100; e.z = q[o.at + 1] / 100; }
  }
}
let flat = 0; for (const [id, l] of low) { const [k, , m] = id.split('|'), q = D.sq[k].cars[m]; q[3] = q[3] % 2000 + (l[0] > l[1] ? 2000 : 0); if (l[0] > l[1]) flat++; }
for (const [k, s] of out) D.sq[k].cars = D.sq[k].cars.filter((_, i) => !s.has(i)); for (const [k, g] of gone) for (const w in g) D.sq[k][w] = D.sq[k][w].filter((_, i) => !g[w].has(i));
fs.writeFileSync(FILE, JSON.stringify(D)); console.log(done, `${flat} of ${low.size} parked ones stand on a roadway, a lane or bare ground`, stay.length ? `no room for: ${stay.join('; ')}` : '', Math.round((Date.now() - t0) / 1000) + ' s');
