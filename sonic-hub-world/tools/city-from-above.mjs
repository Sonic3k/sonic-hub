// The page itself, looked at from straight above: what it REALLY draws, whoever drew it (the squares, the streets that are written down, what street.js sets out, the houses' near shapes, a building's own set), against the roadways, walks and dividers of that day.
// Nothing higher than TOP is let in, so crowns, wires and roofs are gone, and the lens is sheared a little sideways, so that a post shows its side and not only its top. From every point of the picture: how high it lies over the ground there (the city's relief taken off),
// and what the ground is (tools/city-ground.mjs). It exists because a check of the numbers said that nothing stood in a roadway while benches, stools, railings, trunks and a hoarding did: they were in none of the lists it read.
import { launch, open } from './lib.mjs';
import { cityOf, housesIn, cells, SORT as S } from './city-ground.mjs';
const SPAN = 84, N = 1400, K = 0.4, TOP = 1.3, FAR = 11, TS = 200, M = 2000, px = SPAN / N;
export const WHAT = ['', 'stands on a roadway', 'raised ground on a roadway', 'asphalt level on a walk', 'no ground at all'];
/** all that moves or is laid out for a moment, by the names its meshes have */
const MOVES = '^(traffic|folk|people|street folk|street walkers|walkers|leaf shade|my car|foot dots|foot mark|part tau)';
/** put in the page: window.__above([x, z]) → the heights over a flat floor, a square of N by N, and the relief */
const lens = ({ SPAN, N, K, TOP, FAR, MOVES }) => {
  const W = window.__world, { THREE, renderer, scene } = W.stage(), H = 40, dt = new THREE.DepthTexture(N, N, THREE.UnsignedIntType), rt = new THREE.WebGLRenderTarget(N, N, { depthTexture: dt, stencilBuffer: false }), o8 = new THREE.WebGLRenderTarget(N, N, { depthBuffer: false }), cam = new THREE.OrthographicCamera(-SPAN / 2, SPAN / 2, SPAN / 2, -SPAN / 2, H - TOP, H + FAR), moves = new RegExp(MOVES);
  cam.updateProjectionMatrix(); const e = cam.projectionMatrix.elements, sx = e[0]; e[8] += sx * K; e[12] += sx * K * H; cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert(); cam.up.set(0, 0, -1);
  const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { d: { value: dt } }, vertexShader: 'varying vec2 v; void main() { v = uv; gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader: 'uniform sampler2D d; varying vec2 v; void main() { float q = floor(texture2D(d, v).r * 65535. + .5); gl_FragColor = vec4(floor(q / 256.) / 255., mod(q, 256.) / 255., 0., 1.); }' })), qs = new THREE.Scene(), qc = new THREE.Camera(); q.frustumCulled = false; qs.add(q);
  const b64 = u8 => { let s = ''; for (let k = 0; k < u8.length; k += 32768) s += String.fromCharCode.apply(null, u8.subarray(k, k + 32768)); return btoa(s); };
  window.__above = async s => {
    const S = W.site('pho'); W.footTo(s[0], s[1], 0, 2); const t = performance.now(); for (let n = 0; n < 4000; n++) { W.step(0.03); const C = S.city; if (C && n > 8 && C.settled(s[0], s[1], 200) && C.things.length > 1 && ![...C.tiles.values()].some(T => [...T.cells.values()].some(c => !c.mesh && !c.none))) break; await new Promise(q => setTimeout(q, 8)); if (performance.now() - t > 60000) break; }
    for (let i = 0; i < 40; i++) { W.step(0.05); if (i % 8 === 0) await new Promise(q => setTimeout(q, 30)); }
    const off = []; scene.traverse(o => { if (o.visible && moves.test(o.name) && !/lights/.test(o.name)) { o.visible = false; off.push(o); } }); const lv = S.city.rise(s[0], s[1]); cam.position.set(s[0], H - 13.4 + lv, s[1]); cam.lookAt(s[0], -100, s[1]); cam.updateMatrixWorld();      // (the street lies 13.4 m under the world's nought)
    const fog = scene.fog, was = renderer.getRenderTarget(); scene.fog = null; renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene, cam); renderer.setRenderTarget(o8); renderer.clear(); renderer.render(qs, qc); const p = new Uint8Array(N * N * 4); renderer.readRenderTargetPixels(o8, 0, 0, N, N, p); renderer.setRenderTarget(was); scene.fog = fog; for (const o of off) o.visible = true;
    const z = new Uint8Array(N * N * 2); for (let k = 0; k < N * N; k++) { z[2 * k] = p[4 * k]; z[2 * k + 1] = p[4 * k + 1]; } const h = new Int16Array(200 * 200); for (let j = 0; j < 200; j++) for (let i = 0; i < 200; i++) h[j * 200 + i] = Math.round(S.city.rise(s[0] - 50 + i / 2, s[1] - 50 + j / 2) * 1000);
    return { lv, z: b64(z), rise: b64(new Uint8Array(h.buffer)) };
  };
};
/** day; stations: [[x, z, label], …]; seen(label, heights, sorts): what to do with a station's picture → { found: [{ s: WHAT, x, z, y: [from, to], size: [m, m], n: points, label }], road: m² looked at, logs } */
export async function fromAbove(day, stations, seen = null, say = null) {
  const C = await cityOf(); await C.when(day); const sq = new Map(), get = async (i, j) => { const k = i + '_' + j; if (!sq.has(k)) { const r = await C.square(i, j); sq.set(k, r ? cells(r.ground, await housesIn(C.W, i, j), M) : null); if (sq.size > 30) sq.delete(sq.keys().next().value); } return sq.get(k); };
  const b = await launch(), { page, logs } = await open(b, { width: 480, height: 300, mobile: false, place: 'ha-noi', query: `?at=${day}T08:00` }), found = []; let road = 0; await page.evaluate(lens, { SPAN, N, K, TOP, FAR, MOVES });
  /** one look: what of the picture is amiss, thing by thing, and how many points of roadway it shows */
  const look = async (x, z, label) => {
    const { z: z64, lv, rise: r64 } = await page.evaluate(s => window.__above(s), [x, z]), D = Buffer.from(z64, 'base64'), HB = Buffer.from(r64, 'base64'), HG = new Int16Array(HB.buffer.slice(HB.byteOffset, HB.byteOffset + HB.length)), rise = (X, Z) => { const a = (X - x + 50) * 2, b = (Z - z + 50) * 2, i = Math.floor(a), j = Math.floor(b), u = a - i, v = b - j, k = j * 200 + i; if (i < 0 || j < 0 || i > 198 || j > 198) return 0; const p = HG[k], q = HG[k + 1], r = HG[k + 200], s = HG[k + 201]; return (Math.max(p, q, r, s) - Math.min(p, q, r, s) > 300 ? HG[Math.round(b) * 200 + Math.round(a)] : (p * (1 - u) + q * u) * (1 - v) + (r * (1 - u) + s * u) * v) / 1000; },      // (over a wall there is nothing between its two grounds)
      bank = (X, Z) => { const k = Math.round((Z - z + 50) * 2) * 200 + Math.round((X - x + 50) * 2); return !(k > 400 && k < 39600) || Math.hypot(HG[k + 2] - HG[k - 2], HG[k + 400] - HG[k - 400]) > 700 || Math.abs(HG[k + 1] - 2 * HG[k] + HG[k - 1]) > 80 || Math.abs(HG[k + 200] - 2 * HG[k] + HG[k - 200]) > 80; },
      brink = (X, Z) => { const i = Math.round((X - x + 50) * 2), j = Math.round((Z - z + 50) * 2); let h = -1e9; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) h = Math.max(h, HG[Math.max(0, Math.min(199, j + b)) * 200 + Math.max(0, Math.min(199, i + a))]); return h / 1000; };      // (a bank, steeper than one in three, or where a wall runs out and the ground comes from two levels to one: how high a thing lies over it cannot be told to a hand's breadth. brink: the highest ground a stride round a spot: a wall that the lens cuts open shows nothing in its middle)
    const near = []; for (let i = Math.floor((x - 44) / TS); i <= Math.floor((x + 44) / TS); i++) for (let j = Math.floor((z - 44) / TS); j <= Math.floor((z + 44) / TS); j++) near.push([i, j, await get(i, j)]);
    const cell = (X, Z) => { for (const [i, j, q] of near) { const u = X - i * TS, v = Z - j * TS; if (u >= 0 && v >= 0 && u < TS && v < TS) return q ? q[Math.floor(v * 10) * M + Math.floor(u * 10)] : -1; } return -1; }, all = (X, Z, r, f) => f(cell(X, Z)) && f(cell(X + r, Z)) && f(cell(X - r, Z)) && f(cell(X, Z + r)) && f(cell(X, Z - r)), isRoad = v => v === S.road, isWalk = v => v === S.walk || v === S.belt || v === S.green;
    const F = new Uint8Array(N * N), pts = new Map(), Y = seen ? new Float32Array(N * N).fill(-9) : null, Q = seen ? new Int8Array(N * N).fill(-1) : null, L = []; let nr = 0;
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const k = j * N + i, d = (D[2 * k] * 256 + D[2 * k + 1]) / 65535; if (d >= 0.9999) { const X = x + (i + 0.5) * px - SPAN / 2, Z = z - ((j + 0.5) * px - SPAN / 2); if (brink(X, Z) + 0.4 <= lv + TOP) { F[k] = 4; pts.set(k, [X, 0, Z]); } continue; }      // (ground higher than the lens lets in is cut away with the roofs)
      const yl = TOP - d * (TOP + FAR), X = x + (i + 0.5) * px - SPAN / 2 - K * yl, Z = z - ((j + 0.5) * px - SPAN / 2), up = rise(X, Z), y = yl + lv - up; if (Y) { Y[k] = y; Q[k] = cell(X, Z); } let s = 0; if (y > 1.6 || up + 0.4 > lv + TOP) continue;      // (ground that lies higher than the lens lets in: seen from another station)
      if (y > 0.2) { if (all(X, Z, 0.13, isRoad)) s = 1; } else if (y > 0.06) { if (all(X, Z, 0.35, isRoad)) s = 2; } else if (y < 0.04 && y > -0.12) { nr++; if (all(X, Z, 0.35, isWalk)) s = 3; } if (s > 1 && bank(X, Z)) s = 0; if (s) { F[k] = s; pts.set(k, [X, y, Z]); }
    }
    if (seen) seen(label, Y, Q, F);
    const had = new Uint8Array(N * N); for (const k0 of pts.keys()) {                              // (points that hang together are one thing)
      if (had[k0]) continue; const s = F[k0], st = [k0]; had[k0] = 1; let n = 0, X = 0, Z = 0, y0 = 9, y1 = -9, x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9;
      while (st.length) { const k = st.pop(), [a, y, c] = pts.get(k), i = k % N, j = (k - i) / N; n++; X += a; Z += c; y0 = Math.min(y0, y); y1 = Math.max(y1, y); x0 = Math.min(x0, a); x1 = Math.max(x1, a); z0 = Math.min(z0, c); z1 = Math.max(z1, c); for (let b = -2; b < 3; b++) for (let a = -2; a < 3; a++) { const p = i + a, q = j + b; if (p < 0 || q < 0 || p >= N || q >= N) continue; const m = q * N + p; if (F[m] === s && !had[m]) { had[m] = 1; st.push(m); } } }
      if (s === 1 ? n >= 4 : n * px * px >= 0.25 && (s < 4 || n * px * px / Math.hypot(x1 - x0, z1 - z0) > 0.08)) L.push({ s: WHAT[s], x: +(X / n).toFixed(1), z: +(Z / n).toFixed(1), y: [+y0.toFixed(2), +y1.toFixed(2)], size: [+(x1 - x0).toFixed(1), +(z1 - z0).toFixed(1)], n, label });
    } return { L, nr };
  };
  for (const [x, z, label] of stations) {
    let { L, nr } = await look(x, z, label); if (L.some(o => o.s !== WHAT[1])) ({ L, nr } = await look(x, z, label));      // (ground at another height than it should be: looked at twice, for in a long run a square was once read before it lay on its relief)
    road += nr * px * px; for (const o of L) if (!found.some(q => q.s === o.s && Math.hypot(q.x - o.x, q.z - o.z) < 0.8)) found.push(o); if (say) say(label, found.length);
  }
  await b.close(); return { found, road, logs };
}
