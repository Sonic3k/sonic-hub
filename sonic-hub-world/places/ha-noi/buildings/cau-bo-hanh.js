/* The two footbridges of steel over Phố Giảng Võ: one by Ngọc Khánh lake, one near Cát Linh. A deck three metres wide on two girders, from walk to walk with nothing under its middle, round columns by the kerbs, a flight of stairs
   down along either walk, both toward the south, a railing of upright flat bars.
   Seen: from the air on 13/6/2013 (where they lie and how wide they are, the western stairs); all-round pictures of 1/10/2014 from the road, of 7/2017, 3/2021 and 2022 from the deck and from below. In 2016 a third flight came down to the
   fast buses' station in the middle of the street: it is not built here. Guessed: that they stand since the beginning of 2011 (the pictures from the air of the year before were not to be had), how steep the stairs are, where the eastern flight of
   the one by Ngọc Khánh comes down. Heights over his home's ground; one can walk over. */
import { kit, sheet, ground, kept, shade, lit, both } from '../song-hong/kit.js';

/* middle: where the way over crosses the street's middle; u: along the deck, from the western walk to the eastern; from, to: where it begins and ends; stairs: the inner and the outer edge of either flight; posts: the columns by the kerbs */
const TWO = [
  { id: 'cau-bo-hanh-ngoc-khanh', at: [821.5, 881], u: [0.951, 0.308], from: -17.2, to: 22.2, west: [-17.1, -15.2], east: [20.2, 22.1], posts: [-11, 19.5] },
  { id: 'cau-bo-hanh-cat-linh', at: [1157, 56.8], u: [0.898, 0.44], from: -15.2, to: 18.7, west: [-15.1, -13.2], east: [16.7, 18.6], posts: [-13.1, 16.6] }];
const HALF = 1.5, CLEAR = 4.8, DEEP = 0.95, RISE = 0.16, TREAD = 0.3, REST = 1.3, PALE = '#ccd1ce', G = -13.4;

function reckon(B) {
  const [ux, uz] = B.u, P = (v, s) => [B.at[0] + ux * v - uz * s, B.at[1] + uz * v + ux * s], high = (v, s) => ground(...P(v, s)), Y = Math.max(...[-7, -4, 4, 8, 12, 16].map(v => high(v, 0))) + CLEAR + DEEP;
  // a flight: from the deck's southern edge down along the walk, a rest halfway
  const flight = ([a, b]) => { const m = (a + b) / 2; let n = 30, foot; for (let k = 0; k < 6; k++) { const s1 = HALF + n * TREAD + REST; foot = high(m, s1) + 0.16; n = Math.max(12, Math.round((Y - foot) / RISE)); } const r = (Y - foot) / n, half = Math.round(n / 2), S = []; let s = HALF, y = Y; for (let k = 0; k < n; k++) { if (k === half) s += REST; S.push([s, y - r]); y -= r; s += TREAD; } return { a, b, m, r, half, steps: S, end: s, foot, mid: [S[half - 1][0] + TREAD, S[half - 1][1]] }; };
  /** how high a flight's treads lie, s metres south of the deck's middle */
  const tread = (f, s) => { if (s <= HALF) return Y; let y = Y; for (const [q, h] of f.steps) if (s >= q) y = h; else break; return y; };
  const o = { P, Y, high, tread, west: flight(B.west), east: flight(B.east) }; return o;
}
const shape = kept(reckon);
/** what of it hangs over the ground: outlines and how high their undersides lie */
const hangs = B => { const { P, Y, west, east } = shape(B), o = [{ r: [P(B.from, -HALF), P(B.to, -HALF), P(B.to, HALF), P(B.from, HALF)], y: Y - DEEP }]; for (const f of [west, east]) for (let i = 0; i + 3 < f.steps.length; i += 6) { const [s, y] = f.steps[i], e = f.steps[Math.min(f.steps.length - 1, i + 6)][0]; o.push({ r: [P(f.a, s), P(f.b, s), P(f.b, e), P(f.a, e)], y: y - 0.6 }); } return o; };
/** where its columns stand along it: by either kerb, and one at either end where that is not close by */
const columns = B => [...B.posts, B.from + 0.7, B.to - 0.7].filter(v => !(v < B.posts[0] - 0.1 && B.posts[0] - v < 2.6 || v > B.posts[1] + 0.1 && v - B.posts[1] < 2));
async function make(B, city) {
  const S = await sheet(city), K = kit(S), p = K.p, H = shape(B), { P, Y } = H, at = (v, s, y) => { const q = P(v, s); return [q[0], y, q[1]]; }, steel = t => p.wear('steel', t), v0 = B.from, v1 = B.to, n = Math.round((v1 - v0) / 2), V = Array.from({ length: n + 1 }, (_, i) => v0 + (v1 - v0) * i / n);
  K.strip([v0, v1].map(v => ({ l: P(v, -HALF), r: P(v, HALF), y: Y })), 0.08, { top: ['washed', '#7b7a79', { wide: 1.5 }], side: ['steel', PALE], under: ['steel', '#a9afac', { room: 0.24 }], ends: true });
  steel(PALE); for (const s of [-HALF + 0.14, HALF - 0.14]) K.bar(at(v0, s, Y - DEEP / 2 - 0.05), at(v1, s, Y - DEEP / 2 - 0.05), 0.28, DEEP - 0.1); steel('#a4aaa7'); for (const v of V) K.bar(at(v, -HALF + 0.2, Y - 0.42), at(v, HALF - 0.2, Y - 0.42), 0.12, 0.3, 'e');
  // the kerb of the deck and its railing, open where the stairs begin
  const rail = pts => { K.railing(pts, 1.08, { pic: 'rails', tone: '#dfe2df', cut: [0.2, 1.3], pipe: 0.055, post: 1.9, posts: '#d3d7d4' }); }, edge = (a, b, s) => { steel(PALE); K.bar(at(a, s, Y + 0.06), at(b, s, Y + 0.06), 0.1, 0.12, 'e'); rail([at(a, s, Y + 0.08), at(b, s, Y + 0.08)]); };
  edge(v0, v1, -HALF + 0.05); edge(H.west.b, H.east.a, HALF - 0.05); rail([at(v0 + 0.05, -HALF, Y + 0.08), at(v0 + 0.05, HALF, Y + 0.08)]); rail([at(v1 - 0.05, HALF, Y + 0.08), at(v1 - 0.05, -HALF, Y + 0.08)]);
  for (const f of [H.west, H.east]) {
    const { a, b, steps, end, foot } = f; steps.forEach(([s, y], k) => { const w = k === f.half - 1 ? TREAD + REST : TREAD; p.wear('washed', '#8d8c8a').quad(at(a, s + w, y), at(b, s + w, y), at(b, s, y), at(a, s, y), [[0, 0], [b - a, 0], [b - a, w], [0, w]]); p.wear('steel', '#b3b9b6').quad(at(a, s, y), at(b, s, y), at(b, s, y + f.r), at(a, s, y + f.r), [[0, 0], [b - a, 0], [b - a, f.r], [0, f.r]]); p.wear('steel', '#9aa09d', { room: 0.24 }).quad(at(b, s + w, y - 0.05), at(a, s + w, y - 0.05), at(a, s, y - 0.05), at(b, s, y - 0.05)); });
    const line = v => [at(v, HALF, Y - 0.1), at(v, f.mid[0], f.mid[1] - 0.05), at(v, f.mid[0] + REST, f.mid[1] - 0.05), at(v, end, foot)], up = l => l.map(q => [q[0], q[1] + 0.2, q[2]]); for (const v of [a, b]) { const L = line(v); steel(PALE); for (let i = 0; i < 3; i++) K.bar(L[i], L[i + 1], 0.09, 0.42); rail(up(L)); }
    // the post under its rest, on a foot of concrete
    const q = P(f.m, f.mid[0] + REST / 2); K.column(q[0], q[1], f.mid[1] - 0.2, 0.17, null, ['steel', '#b9c1c2'], 12); steel('#b0b6b3'); K.bar(at(a, f.mid[0] + REST / 2, f.mid[1] - 0.26), at(b, f.mid[0] + REST / 2, f.mid[1] - 0.26), 0.2, 0.22);
  }
  // what holds it: a round column by either kerb and one at either end, a head across under the girders
  for (const v of columns(B)) { const q = P(v, 0), g = ground(...q); K.column(q[0], q[1], Y - DEEP - 0.05, 0.26, null, ['steel', '#b9c1c2'], 16); K.column(q[0], q[1], g + 0.42, 0.45, null, ['concrete', '#b8b3a6'], 16); p.wear('concrete', '#c4bfb2').turn(q[0], q[1], [[0.45, g + 0.42], [0.26, g + 0.46]], 16); steel('#c2c8c5'); K.bar(at(v, -HALF + 0.1, Y - DEEP - 0.12), at(v, HALF - 0.1, Y - DEEP - 0.12), 0.42, 0.24); }
  return both(await K.done('footbridge'), shade(city, hangs(B), 0.7));
}
const box = (q, r, y0, y1) => ({ x0: q[0] - r, y0: G + y0, z0: q[1] - r, x1: q[0] + r, y1: G + y1, z1: q[1] + r });
const stops = kept(B => {
  const { P, Y, west, east, tread, high } = shape(B), o = [], row = (a, b, d, f) => { const n = Math.max(1, Math.round((b - a) / d)); for (let i = 0; i <= n; i++) f(a + (b - a) * i / n); };
  row(B.from, B.to, 0.55, v => o.push(box(P(v, -HALF - 0.16), 0.24, Y - 0.6, Y + 1.2))); row(west.b + 0.1, east.a - 0.1, 0.55, v => o.push(box(P(v, HALF + 0.16), 0.24, Y - 0.6, Y + 1.2))); for (const v of [B.from - 0.16, B.to + 0.16]) row(-HALF, HALF, 0.5, s => o.push(box(P(v, s), 0.24, Y - 0.6, Y + 1.2)));
  // beside the flights, and under them where one would knock one's head
  for (const f of [west, east]) { for (const v of [f.a - 0.2, f.b + 0.2]) row(HALF + 0.2, f.end - 0.2, 0.45, s => { const y = tread(f, s), g = high(v, s); o.push(box(P(v, s), 0.22, y - g < 2.3 ? g - 0.4 : y - 0.5, y + 1.2)); }); let s0 = f.end; for (let s = HALF; s < f.end; s += 0.1) if (tread(f, s) - high(f.m, s) < 2.3) { s0 = s; break; } row(f.a, f.b, 0.45, v => o.push(box(P(v, s0), 0.22, high(v, s0) - 0.4, tread(f, s0) - 0.35))); o.push(box(P(f.m, f.mid[0] + REST / 2), 0.2, high(f.m, f.mid[0]) - 0.4, f.mid[1] - 0.4)); }
  for (const v of B.posts) o.push(box(P(v, 0), 0.4, high(v, 0) - 0.4, Y - DEEP)); return o;
}), solids = B => () => stops(B);
/** the deck where his feet are that high already; else the treads of a flight, from its foot on */
const floor = B => (x, z, y) => { const H = shape(B), feet = y === undefined || y === null ? 1e9 : y - G + 0.55, dx = x - B.at[0], dz = z - B.at[1], v = dx * B.u[0] + dz * B.u[1], s = -dx * B.u[1] + dz * B.u[0]; let h = null; if (Math.abs(s) <= HALF && v >= B.from && v <= B.to) h = H.Y; else for (const f of [H.west, H.east]) if (v >= f.a && v <= f.b && s > HALF - 0.05 && s < f.end) h = H.tread(f, s); return h !== null && h <= feet ? h + G : null; };
const piece = pts => ({ rings: [pts.flat()], box: [Math.min(...pts.map(q => q[0])), Math.min(...pts.map(q => q[1])), Math.max(...pts.map(q => q[0])), Math.max(...pts.map(q => q[1]))] });
const plain = (B, v, s) => [B.at[0] + B.u[0] * v - B.u[1] * s, B.at[1] + B.u[1] * v + B.u[0] * s], RUN = 14.6;      // (the flights' ground as far as the longest reaches: heights are not known yet when this is asked)
/* what of it stands on the walks: the columns, the lower two thirds of either flight */
const feet = B => () => [...columns(B).map(v => [[v - 0.45, -0.45], [v + 0.45, -0.45], [v + 0.45, 0.45], [v - 0.45, 0.45]]), ...[B.west, B.east].map(([a, b]) => [[a - 0.1, 7], [b + 0.1, 7], [b + 0.1, 14], [a - 0.1, 14]])].map(p => p.flatMap(([v, s]) => plain(B, v, s)));
export const CAU_BO_HANH = TWO.map(B => [B, floor(B)]).map(([B, on_]) => ({ id: B.id, along: B.u, flights: [B.west, B.east], name: 'Cầu đi bộ', at: B.at, reach: 460, level: 0, from: '2011-01-01', make: ({ city }) => make(B, city), setHour: lit, solids: solids(B), feet: feet(B), hangs: () => hangs(B), walk: { area: [piece([plain(B, B.from, -HALF), plain(B, B.to, -HALF), plain(B, B.to, HALF), plain(B, B.from, HALF)]), ...[B.west, B.east].map(([a, b]) => ({ box: piece([plain(B, a, HALF), plain(B, b, HALF), plain(B, b, RUN), plain(B, a, RUN)]).box, has: (x, z) => on_(x, z) !== null }))], over: true, floor: on_, speed: 1.4, tapRange: 20 } }));

