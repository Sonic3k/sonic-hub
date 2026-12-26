/* The shade of the trees, for city.js: which of the ground (and of the walls, and of who goes by) the sun reaches between their leaves, and how much of the sky the crowns take.

   The sun's part is the trees' own shadow, as a shadow map gives it. Every leaf, bough and trunk is drawn once more as the sun sees it, laid down along the sunbeams onto level ground: what is covered there lies in shade. A
   spot higher up, on a wall or a rider's back, looks along its own beam to the same picture, and what covers it there counts only if it is higher than the spot (the picture keeps how high it is). The sun is no point but a
   round half a degree wide, so a leaf ten metres up has an edge a hand's breadth soft and a small hole between leaves throws a round spot, while a trunk's edge is sharp at its foot: the trees are drawn as each of a dozen
   points of that round sees them, and these are laid over each other. Two pictures of it: a fine one round the walker (NEAR), a coarse one of all that stands farther off (FAR; of a sun as low as the evening's there is none:
   everything far off is blurred then, and the crowns' outlines do). The trees stand still and the sun too, so a picture is made anew only when he has gone some way, when other trees have come, or the hour is another; a
   part of it in each frame, while the one before still shows.

   The sky's part is soft and slow, and is reckoned here from the crowns' outlines alone: one map, SPAN metres wide. It also says roughly how much sun there is, for whoever asks before the pictures are there, and for the eye (`at`).

   Shaders that know where in the world they stand call underLeaves(w, n) first; lightOf() then takes off what it found (`leafSun`) and adds what comes through the leaves (`leafGlow`). (These names are in every shader that asks for the city's light, those of other buildings too: nothing there may be called the same.) */
import * as THREE from 'three';
import { LEAVES, TALL } from '../ground.js';

const COARSE = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches, SIZE = 512, SPAN = 256, PX = SIZE / SPAN, STEP = 24;
/* a picture: so many dots for so many metres; the fine one as so many points of the sun see it, one a frame (the coarse one is one point's, a part of the trees a frame); how far before him its middle lies, and how far off from there it may be */
const NEAR = COARSE ? { size: 1024, span: 41, turns: 8, ahead: 6, slack: 6 } : { size: 1536, span: 52, turns: 12, ahead: 8, slack: 7 }, FAR = COARSE ? { size: 1024, span: 208, turns: 1, ahead: 0, slack: 26 } : { size: 1536, span: 240, turns: 1, ahead: 0, slack: 26 };
const ROUND = 0.0053, LOW = 4, GAPS = 6.4, MOST = COARSE ? 1.4e5 : 3e5;         // half the sun's width as an angle, with a little of the bright haze round it; a sun that throws a shadow over so many times a thing's height is low; how many metres the picture of the gaps between leaves is wide; how many triangles a frame may have to do with it
/* how close a crown is (what it takes of the light that goes through it), and from which share of the height it begins, by kind (data/city/make/trees/trees.py) */
const CLOSE = [0.84, 0.90, 0.82, 0.74, 0.60, 0.82, 0.78, 0.58, 0.80, 0.36, 0.62, 0.92, 0.45, 0.60, 0.55, 0.90, 0.80, 0.45, 0.30, 0.80, 0.80], BARE = [0.36, 0.34, 0.34, 0.34, 0.50, 0.28, 0.45, 0.25, 0.30, 0.72, 0.50, 0.28, 0.40, 0.55, 0.16, 0.26, 0.40, 0.45, 0.80, 0.42, 0.42];

export const SHADE = /* glsl */`
${LEAVES}
uniform sampler2D tLeafMap; uniform vec4 uLeafAt; vec3 leafSun = vec3(1.0), leafGlow = vec3(0.0); float leafRough = 0.0;                  // (leafRough: how much of the morning's sun is known to be kept off here, by whoever knows it by the metre)
vec4 leafShare(vec2 g) { vec2 u = (g - uLeafAt.xy) * uLeafAt.z, e = smoothstep(vec2(0.0), vec2(0.05), u) * smoothstep(vec2(1.0), vec2(0.95), u); return texture(tLeafMap, u) * (e.x * e.y); }
void underLeaves(vec3 w, vec3 n) {
  if (uLeafAt.w < 0.5) return; float a = 1.0, b = 1.0, y = w.y + 13.4, up = smoothstep(13.0, 6.0, y), k = leafShare(w.xz + n.xz * 1.6).b * smoothstep(9.0, 4.0, y);      // (up: the outlines know no heights; what stands as high as the crowns has fewer and fewer of their leaves before it)
  if (uSunA.r > 0.0) { vec3 g = leafSpot(w, uLeafWayA); a = 1.0 - 0.97 * leafDark(g, up * max(leafRough, leafShare(g.xy).r), 0.0); } else if (uSunB.r > 0.0) { vec3 g = leafSpot(w, uLeafWayB); b = 1.0 - 0.97 * leafDark(g, up * leafShare(g.xy).g, 0.0); }
  leafSun = vec3(a, b, 1.0 - k * (n.y > 0.5 ? 0.52 : 0.36));
  leafGlow = (uSunA * (1.0 - a) + uSunB * (1.0 - b)) * vec3(1.00, 0.97, 0.70) * 0.100;                             // (what the leaves let through and the sunlit ground round about throws back: shade under trees is not blue)
}
`;

/* ── a tree as the sun sees it: red that it covers, green how high (the highest wins) ── */
const CAST = (roomy, cards) => ({ glslVersion: THREE.GLSL3, side: THREE.DoubleSide, blending: THREE.NoBlending, depthFunc: THREE.LessDepth, toneMapped: false, vertexShader: /* glsl */`
    in vec4 p, nor; in vec2 pic; in vec4 iA, iB; uniform vec3 uMap; uniform vec4 uTip; out vec2 vUv, vGap; out float vUp; flat out float vOpen;
    ${roomy}
    void main() {
      int more = int(iA.w + 0.5); float a = iB.x * 6.2832, c = cos(a), s = sin(a); vec3 q = p.xyz / 1000.0 * iA.z; q = vec3(q.x * c + q.z * s, q.y, q.z * c - q.x * s); if (more > 0) q.xz *= mix(1.0, roomy(q.xz / max(length(q.xz), 0.001), more), smoothstep(1.0, 5.0, q.y));
      float y = max(q.y, 0.0) + iB.y; vUp = y / ${TALL.toFixed(1)}; vUv = pic / 2048.0; vOpen = ${cards ? 'iB.w * 0.8' : 'floor(nor.w * 127.0 + 0.5) > 3.5 ? iB.w : 0.0'}; vGap = (q.xz + uTip.xy * (q.y - iB.z)) / ${GAPS.toFixed(1)} + iB.x * vec2(17.3, 41.7);      // (a crown of a few hundred sprays and some dark lumps would be closed like a roof: a ray passes where there is a gap between leaves halfway up it)
      gl_Position = vec4((iA.xy + q.xz + uTip.xy * y + uTip.zw - uMap.xy) * uMap.z * 2.0 - 1.0, 0.98 - 1.96 * min(vUp, 1.0), 1.0);
    }`, fragmentShader: /* glsl */`
    uniform sampler2D tLeaf, tGaps; in vec2 vUv, vGap; in float vUp; flat in float vOpen; layout(location = 0) out highp vec4 to;
    void main() { if (vOpen > 0.0 && texture(tGaps, vGap).r < vOpen${cards ? ' || texture(tLeaf, vUv, -2.0).a < 0.42' : ''}) discard; to = vec4(1.0, vUp, 0.0, 1.0); }` });
/* one such picture laid upon what has come together so far, a hair softened */
const LAY = { glslVersion: THREE.GLSL3, depthTest: false, depthWrite: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, toneMapped: false, vertexShader: 'void main() { gl_Position = vec4(position.xy, 0.0, 1.0); }', fragmentShader: /* glsl */`
    uniform sampler2D tOne; uniform float uShare; layout(location = 0) out highp vec4 to;
    void main() { vec2 d = 1.0 / vec2(textureSize(tOne, 0)), u = gl_FragCoord.xy * d; to = (texture(tOne, u + d * vec2(0.6, 0.6)) + texture(tOne, u + d * vec2(-0.6, 0.6)) + texture(tOne, u + d * vec2(0.6, -0.6)) + texture(tOne, u + d * vec2(-0.6, -0.6))) * 0.25 * uShare; }` };
/** so many points spread evenly over a round of one */
const rounds = n => Array.from({ length: n }, (_, i) => { const r = Math.sqrt((i + 0.5) / n), a = i * 2.399963; return [r * Math.cos(a), r * Math.sin(a)]; }), QUICK = 4;      // (QUICK: so many points do for the first picture of a place, which has to be there at once; the next is made of all)
/** the gaps between the leaves of a crown: sprays thrown down one over the other, and the number at each spot says which share of all spots has fewer over it. (They lie closer here and thinner there: gaps come in clusters) */
function gaps() {
  const N = 512, k = N / GAPS, F = new Float32Array(N * N); let s = 7, lo = 1e9, hi = -1e9; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 9000; i++) { const X = Math.floor(r() * N), Y = Math.floor(r() * N), a = r() * 6.2832, L = (0.07 + 0.06 * r()) * k, W = L * (0.4 + 0.2 * r()), c = Math.cos(a), d = Math.sin(a), R = Math.ceil(L); for (let v = -R; v <= R; v++) for (let u = -R; u <= R; u++) { const e = ((u * c + v * d) / L) ** 2 + ((v * c - u * d) / W) ** 2; if (e < 1) F[((Y + v) & (N - 1)) * N + ((X + u) & (N - 1))] += Math.min(1, 1.6 * (1 - e)); } }
  for (const [n, by] of [[8, 0.9], [18, 0.7]]) { const G = Float32Array.from({ length: n * n }, () => r() * 2 - 1), f = v => v * v * (3 - 2 * v); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const u = x / N * n, v = y / N * n, a = Math.floor(u), b = Math.floor(v), p = f(u - a), q = f(v - b), a1 = (a + 1) % n, b1 = (b + 1) % n; F[y * N + x] += by * ((G[b * n + a] * (1 - p) + G[b * n + a1] * p) * (1 - q) + (G[b1 * n + a] * (1 - p) + G[b1 * n + a1] * p) * q); } }
  for (const v of F) { if (v < lo) lo = v; if (v > hi) hi = v; } const H = new Float64Array(4097), at = v => Math.floor((v - lo) / (hi - lo) * 4095.9); for (const v of F) H[at(v) + 1]++; for (let i = 1; i < 4097; i++) H[i] += H[i - 1];
  const t = new THREE.DataTexture(Uint8Array.from(F, v => 255 * H[at(v)] / F.length), N, N, THREE.RedFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
}

/** suns: where the morning's and the evening's sun stands, seen from here. crowns(x, z, r, put): calls put(x, z, kind, height, radius) for every tree within r (trees.js); woods(): whoever draws the trees, with `casters` (their shapes) and `cast` (where they stand), or null; which(): the hour's sun, 0 or 1, or -1;
    rise(x, z): how much higher than the flat the ground lies. Gives { U: uniforms for whoever shades, beat: a thing without a shape that has to hang in the scene (when it is its turn to be drawn the pictures are made), tick(dt, x, z), stale(box): the trees are others now, at(x, z): the three shares there (0..1) or null } */
export function leafShade(suns, crowns, { woods = () => null, which = () => -1, rise = () => 0 } = {}) {
  const data = new Uint8Array(SIZE * SIZE * 4), tex = new THREE.DataTexture(data, SIZE, SIZE, THREE.RGBAFormat); tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.needsUpdate = true;
  const way = suns.map(d => (d[1] > 0.02 ? new THREE.Vector2(-d[0] / d[1], -d[2] / d[1]) : new THREE.Vector2()));                      // (how far to the side for every metre down)
  const none = new THREE.DataTexture(new Uint8Array(4), 1, 1, THREE.RGBAFormat); none.needsUpdate = true;
  const U = { tLeafMap: { value: tex }, uLeafAt: { value: new THREE.Vector4(0, 0, 1 / SPAN, 0) }, tLeafNear: { value: none }, tLeafFar: { value: none }, uNearAt: { value: new THREE.Vector4(0, 0, 1, 0) }, uFarAt: { value: new THREE.Vector4(0, 0, 1, 0) }, uLeafWayA: { value: way[0] }, uLeafWayB: { value: way[1] } }, left = new Float32Array(SIZE * SIZE * 3); let was = null, dirty = true, wait = 0;
  /** a soft-edged oval laid on what lies there already: what is left of the light is less by the share k */
  function oval(ch, cx, cz, dx, dz, across, along, k) {
    const ex = Math.sqrt((dx * along) ** 2 + (dz * across) ** 2), ez = Math.sqrt((dz * along) ** 2 + (dx * across) ** 2), i0 = Math.max(0, Math.floor((cx - ex) * PX)), i1 = Math.min(SIZE - 1, Math.ceil((cx + ex) * PX)), j0 = Math.max(0, Math.floor((cz - ez) * PX)), j1 = Math.min(SIZE - 1, Math.ceil((cz + ez) * PX));
    for (let j = j0; j <= j1; j++) { const z = (j + 0.5) / PX - cz; for (let i = i0; i <= i1; i++) { const x = (i + 0.5) / PX - cx, u = (x * dx + z * dz) / along, v = (z * dx - x * dz) / across, e = u * u + v * v; if (e < 1) left[3 * (j * SIZE + i) + ch] *= 1 - k * (e > 0.5 ? 2 * (1 - e) : 1); } }
  }
  function lay(x, z) {
    const x0 = Math.round(x / STEP) * STEP - SPAN / 2, z0 = Math.round(z / STEP) * STEP - SPAN / 2; left.fill(1);
    crowns(x, z, SPAN / 2 + 90, (X, Z, kind, h, r) => {
      const b = BARE[kind] ?? 0.35, k = CLOSE[kind] ?? 0.75, mid = h * (b + (1 - b) * 0.48), half = h * (1 - b) * 0.46, cx = X - x0, cz = Z - z0; r *= 0.86;
      oval(2, cx, cz, 1, 0, r, r, k); way.forEach((w, q) => { const l = Math.hypot(w.x, w.y); if (l > 0.01) oval(q, cx + w.x * mid, cz + w.y * mid, w.x / l, w.y / l, r, Math.hypot(r, half * l), k); });
    });
    for (let i = 0, n = SIZE * SIZE; i < n; i++) { data[4 * i] = 255 * (1 - left[3 * i]) + 0.5; data[4 * i + 1] = 255 * (1 - left[3 * i + 1]) + 0.5; data[4 * i + 2] = 255 * (1 - left[3 * i + 2]) + 0.5; }
    tex.needsUpdate = true; U.uLeafAt.value.set(x0, z0, 1 / SPAN, 1); was = [x0, z0];
  }

  /* ── the pictures ── */
  const eye = new THREE.OrthographicCamera(), full = new THREE.Scene(), C4 = new THREE.Color(), dir = new THREE.Vector3(), quad = new THREE.Mesh(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3)), new THREE.ShaderMaterial({ name: 'leaf shade laid', ...LAY, uniforms: { tOne: { value: null }, uShare: { value: 1 } } })); quad.frustumCulled = false; full.add(quad);
  let one = null, holes = null, due = false;                                     // (one: the trees as a single point of the sun sees them)
  function makePicture({ size, span, turns, ahead, slack }, fine) {
    const px = size / span, scene = new THREE.Scene(), rows = [], pair = [null, null], P = { at: null, old: true, sun: -1, turn: -1, turns, aim: null, back: 0 }, mats = []; let tris = 0;
    /** whose shade falls into it, by shape: a tree's lies along the beam from its foot, as wide as its crown */
    function gather(W, x0, z0, sun) {
      const w = way[sun], l = Math.hypot(w.x, w.y), ux = l > 1e-6 ? w.x / l : 1, uz = l > 1e-6 ? w.y / l : 0, mx = x0 + span / 2, mz = z0 + span / 2, half = span / 2, wide = (Math.abs(ux) + Math.abs(uz)) * half, all = []; for (const q of rows) q.n = 0;
      W.cast(mx, mz, half + 12 + 24 * l, (i, X, Z, k, more, u, h, r, kind) => {
        r += 0.5; const dx = X - mx, dz = Z - mz, s = dx * ux + dz * uz, t = dz * ux - dx * uz, b = rise(X, Z), to = (h + b) * l, ax = dx + w.x * (h + b), az = dz + w.y * (h + b); if (Math.abs(t) > wide + r || s > wide + r || s + to < -wide - r || Math.min(dx, ax) > half + r || Math.max(dx, ax) < -half - r || Math.min(dz, az) > half + r || Math.max(dz, az) < -half - r) return;
        all.push([-s - wide, rows[2 * i + (fine && !COARSE && -s - wide < 30 ? 0 : 1)], X, Z, k, more, u, b, h * 0.62, 0.65 * (1 - (CLOSE[kind] ?? 0.75))]);
      });
      if (l > LOW && all.reduce((a, t) => a + t[1].tris, 0) > MOST) { all.sort((a, b) => a[0] - b[0]); let sum = 0, n = 0; while (n < all.length && (sum += all[n][1].tris) < MOST) n++; all.length = n; }      // (by a low sun whole rows of trees stand one behind the other: the first few keep it all off)
      tris = 0; for (const t of all) { const q = t[1]; tris += q.tris; if (q.n >= q.room) q.grow(); q.a.set(t.slice(2, 6), 4 * q.n); q.b.set(t.slice(6), 4 * q.n++); }
      for (const q of rows) { q.m.visible = q.n > 0; q.g.instanceCount = q.n; if (q.n) { q.iA.needsUpdate = true; q.iB.needsUpdate = true; } }
    }
    function dress(W) {
      const { shapes, leaf, ROOMY } = W.casters, own = { uMap: { value: new THREE.Vector3() }, uTip: { value: new THREE.Vector4() } }; holes = holes || gaps(); for (const cards of [false, true]) mats.push(new THREE.ShaderMaterial({ name: 'leaf shade' + (cards ? ', leaves' : ''), ...CAST(ROOMY, cards), uniforms: { ...own, tLeaf: { value: leaf }, tGaps: { value: holes } } }));
      for (const S of shapes) for (const ix of [S.full, S.lite]) {               // (first what is whole, then the leaves: most of these are over it already)
        const g = new THREE.InstancedBufferGeometry(), I = ix.array, K = S.of.nor.array, solid = []; const cards = []; for (let i = 0; i < I.length; i += 3) (K[4 * I[i] + 3] === 1 ? cards : solid).push(I[i], I[i + 1], I[i + 2]);
        for (const k of ['p', 'nor', 'pic']) g.setAttribute(k, S.of[k]); g.setIndex(new THREE.BufferAttribute(new Uint16Array([...solid, ...cards]), 1)); if (solid.length) g.addGroup(0, solid.length, 0); if (cards.length) g.addGroup(solid.length, cards.length, 1); const m = new THREE.Mesh(g, mats); m.frustumCulled = false; m.matrixAutoUpdate = false; scene.add(m);
        const q = { g, m, n: 0, room: 0, a: null, b: null, tris: I.length / 3, grow() { const more = Math.max(8, q.room * 2), a = new Float32Array(more * 4), b = new Float32Array(more * 4); if (q.a) { a.set(q.a); b.set(q.b); } g.dispose(); q.a = a; q.b = b; q.room = more; g.setAttribute('iA', q.iA = new THREE.InstancedBufferAttribute(a, 4)); g.setAttribute('iB', q.iB = new THREE.InstancedBufferAttribute(b, 4)); } }; q.grow(); rows.push(q);
      }
    }
    const target = () => new THREE.WebGLRenderTarget(size, size, { format: THREE.RGFormat, type: THREE.UnsignedByteType, depthBuffer: false, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, anisotropy: COARSE ? 4 : 8 }), tips = { [turns]: rounds(turns), [QUICK]: rounds(QUICK) }, off = (x, z) => Math.max(Math.abs(P.at[0] + span / 2 - x), Math.abs(P.at[1] + span / 2 - z));
    const clean = R => { R.state.buffers.depth.setMask(true); R.state.buffers.color.setMask(true); R.clear(true, true, false); };
    return {
      get going() { return P.turn >= 0; },
      /** he is somewhere else altogether, or the sun is: what there is of it is of no use */
      gone(x, z, sun) { if (!P.at || (P.sun === sun && off(x, z) <= span * 0.6)) return false; P.at = null; P.turn = -1; return true; },
      again() { P.turn = -1; },
      /** other trees stand in this square now (none said: who knows where) */
      stale(b, sun) { const m = span / 2, w = sun < 0 ? 0 : way[sun].length() * 24, x = P.at && P.at[0] + m, z = P.at && P.at[1] + m, d = m + slack + 14 + w; if (!b || !P.at || (b[0] < x + d && b[2] > x - d && b[1] < z + d && b[3] > z - d)) P.old = true; },
      /** x, z: where he is; dx, dz: which way he looks. One part of it, or, where there is none that would do meanwhile, all */
      work(R, W, x, z, dx, dz, sun, name, at) {
        x += dx * ahead; z += dz * ahead; if (!mats.length) dress(W); const all = !P.at;
        if (P.turn < 0) { if (!all && !P.old && off(x, z) <= slack) return false; P.aim = [Math.round((x - span / 2) * px / 16) * 16 / px, Math.round((z - span / 2) * px / 16) * 16 / px, sun]; P.old = all && fine; gather(W, P.aim[0], P.aim[1], sun); P.turns = fine ? (P.old ? QUICK : turns) : Math.max(1, Math.ceil(tris / MOST)); P.turn = 0; }
        const [x0, z0, s] = P.aim, w = way[s], l2 = 1 + w.x * w.x + w.y * w.y, l = Math.hypot(w.x, w.y) || 1, ux = w.x / l, uz = w.y / l, to = pair[P.back] || (pair[P.back] = target()), { uMap, uTip } = mats[0].uniforms; one = one || new THREE.WebGLRenderTarget(size, size, { format: THREE.RGFormat, type: THREE.UnsignedByteType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }); uMap.value.set(x0, z0, 1 / span);
        do {
          const t = P.turn++, done = P.turn >= P.turns; R.setRenderTarget(one); if (fine || !t) clean(R);
          if (fine) { const [a, b] = tips[P.turns][t], A = a * ROUND * l2, B = b * ROUND * Math.sqrt(l2); uTip.value.set(w.x + ux * A - uz * B, w.y + uz * A + ux * B, ((t * 0.618034) % 1 - 0.5) / px, ((t * 0.754878) % 1 - 0.5) / px); }      // (and each by a part of a dot, for the edges at the trunks' feet)
          else { uTip.value.set(w.x, w.y, 0, 0); let k = 0; for (const r of rows) { r.m.visible = r.n > 0 && Math.min(P.turns - 1, Math.floor((k + 0.5 * r.n * r.tris) / Math.max(1, tris) * P.turns)) === t; k += r.n * r.tris; } }      // (shape after shape, about as many triangles in each part)
          R.render(scene, eye); if (!fine && !done) continue;
          to.texture.generateMipmaps = done; quad.material.uniforms.tOne.value = one.texture; quad.material.uniforms.uShare.value = fine ? 1.002 / P.turns : 1; R.setRenderTarget(to); if (!fine || !t) clean(R); R.render(full, eye);
        } while (all && P.turn < P.turns);
        if (P.turn >= P.turns) { P.turn = -1; P.at = [x0, z0]; P.sun = s; P.back ^= 1; U[name].value = to.texture; U[at].value.set(x0, z0, 1 / span, 1); }
        return true;
      },
      dispose() { for (const t of pair) if (t) t.dispose(); for (const q of rows) q.g.dispose(); for (const m of mats) m.dispose(); },
    };
  }
  const near = makePicture(NEAR, true), far = makePicture(FAR, false); let here = [0, 0], busy = false;
  /** a part of what there is to do, once a frame */
  function draw(R, camera) {
    if (!due || busy || !camera.isPerspectiveCamera) return; const W = woods(), sun = which(); if (!W || !W.casters) return; due = false; if (sun < 0 || way[sun].lengthSq() < 1e-6) return;
    camera.getWorldDirection(dir); const d = Math.hypot(dir.x, dir.z) || 1, back = R.getRenderTarget(), auto = R.autoClear, sh = R.shadowMap.autoUpdate, alpha = R.getClearAlpha(), low = way[sun].length() > LOW, I = R.info.render, { calls, triangles, points, lines } = I; R.getClearColor(C4); busy = true; if (far.gone(here[0], here[1], sun) || low) U.uFarAt.value.w = 0; if (near.gone(here[0], here[1], sun)) U.uNearAt.value.w = 0; if (!U.uNearAt.value.w) far.again();
    const wide = () => !low && far.work(R, W, here[0], here[1], 0, 0, sun, 'tLeafFar', 'uFarAt'), close = () => near.work(R, W, here[0], here[1], dir.x / d, dir.z / d, sun, 'tLeafNear', 'uNearAt'); R.autoClear = false; R.shadowMap.autoUpdate = false; R.setClearColor(0x000000, 0);
    try { if (far.going && !low && U.uNearAt.value.w) wide(); else if (!close() || !U.uFarAt.value.w) wide(); }      // (both use the one sheet: what is begun of the coarse one is finished first)
    finally { R.setRenderTarget(back); R.autoClear = auto; R.shadowMap.autoUpdate = sh; R.setClearColor(C4, alpha); Object.assign(I, { calls, triangles, points, lines }); busy = false; if (camera.viewport !== undefined) R.state.viewport(camera.viewport); }
  }
  const beat = new THREE.Mesh(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(9), 3)), new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false, depthTest: false })); beat.name = 'leaf shade'; beat.frustumCulled = false; beat.matrixAutoUpdate = false; beat.renderOrder = -1e6; beat.onBeforeRender = (R, s, c) => draw(R, c);
  return {
    U, beat,
    /** box: the square whose trees are others now, [x0, z0, x1, z1] */
    stale(box) { const d = SPAN / 2 + 90; if (!box || (box[0] < here[0] + d && box[2] > here[0] - d && box[1] < here[1] + d && box[3] > here[1] - d)) dirty = true; const s = which(); near.stale(box, s); far.stale(box, s); },
    tick(dt, x, z) { here = [x, z]; due = true; wait -= dt; const off = !was || Math.abs(x - was[0] - SPAN / 2) > STEP || Math.abs(z - was[1] - SPAN / 2) > STEP; if (off || (dirty && wait <= 0)) { lay(x, z); dirty = false; wait = 0.7; } },
    at(x, z) { if (!was) return null; const i = Math.floor((x - was[0]) * PX), j = Math.floor((z - was[1]) * PX); if (i < 0 || j < 0 || i >= SIZE || j >= SIZE) return null; const o = 4 * (j * SIZE + i); return [data[o] / 255, data[o + 1] / 255, data[o + 2] / 255]; },
    dispose() { tex.dispose(); none.dispose(); near.dispose(); far.dispose(); if (one) one.dispose(); if (holes) holes.dispose(); quad.geometry.dispose(); quad.material.dispose(); beat.geometry.dispose(); beat.material.dispose(); },
  };
}
