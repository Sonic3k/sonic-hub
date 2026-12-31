/* What stands and is painted on the streets, for city.js: the plates with the streets' names and the houses' numbers, crossings,
   stop lines, traffic lights, bus stops, railings and hedges, what the pavements live by (tea stalls, noodle tables, pots,
   bins, cabinets, the ward's loudspeakers), the earth and the lime round the trees, and a few people.

     const s = await street(C, base)  →  { add(T), drop(T), tick(dt, x, z), signal(x, z, heading), ahead(x, z, heading), stats }

   add() only reads where a square's lights are; tick() furnishes the squares within 290 m of him, one at a time, the nearest first.

   Where a thing stands comes from two places. What the map knows (plates, crossings, lights, stops, what divides two roadways,
   the numbers along every street) lies in street.bin (data/city/signs.py). What belongs to a house front or a pavement is
   thrown like dice here, seeded by the spot, so that a corner has the same things every time: it needs the fronts as the
   Worker chose them, the trees, and the net one walks on (T.walk), where it then closes the cells it stands on.

   How it is drawn: all shapes (street-kit.bin, data/city/st_kit.py) lie as whole numbers in one picture, a corner a texel; a
   thing is a row of lots of 24 triangles, each told where in that picture it begins. So everything solid is one draw call
   however many kinds there are; what is cut out of a picture (leaves, bars), what lies flat on the ground, the plates and
   those who walk are one each: five in all.

   signal(x, z, heading) → 'green' | 'yellow' | 'red' of the light ahead of whoever is at x, z and goes that way (degrees
   clockwise from the frame's north), or null; ahead() gives { state, d }: how far it still is to the stop line. */
import * as THREE from 'three';
import { take } from '../ahead.js';
import { footing, hooks } from './foot.js'; import { openSquares } from './handed.js';

const TS = 200, GROUND = -13.4, LOT = 24, WIDE = 2048, REACH = 250, CROWD = 18, LAYERS = 32, PW = 300, PH = 160;
const RISE = [-0.03, 0.02, 0.13, 0.12];                                                      // (how high the ground lies by the net's numbers: where there is none, roadway or alley, walk, grass)
const HOUR = { sang: 1, chieu: 2, toi: 4 }, MORNING = 1, DAY = 3, NIGHT = 4, ALL = 7;
const RAD = Math.PI / 180, TAU = Math.PI * 2, key = (i, j) => i + '_' + j, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
/** the way a thing is turned that looks along (dx, dz): what looks to -z has 0, clockwise from above */
const facing = (dx, dz) => Math.atan2(dx, -dz);
/** does a place lie in one of these rings? (T.quiet: the city puts no railings of its own there; T.bare: no crossings; T.still: no traffic lights and no bus stops) */
const within = (rings, x, z) => !!rings && rings.some(q => { let on = false; for (let a = 0, b = q.length - 2; a < q.length; b = a, a += 2) if ((q[a + 1] > z) !== (q[b + 1] > z) && x < (q[b] - q[a]) * (z - q[a + 1]) / (q[b + 1] - q[a + 1]) + q[a]) on = !on; return on; });
async function file(url) { const r = await take(url); if (!r.ok) throw new Error(url + ' ' + r.status); return r; }
const json = url => file(url).then(r => r.json());
/** a file of numbers: gzip of four letters, the head's length, a JSON head, the numbers → { h, b, n } */
async function unzip(url) { const r = await file(url), b = await new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), n = new DataView(b).getUint32(4, true); return { h: JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, n))), b, n: 8 + n }; }
/** one kind of number out of such a file: column after column, low bytes apart from high ones, some as the step from the one before */
function row({ h, b, n: from }, k) { const [at, n, c, wide, step] = h.at[k], B = new Uint8Array(b, from + at), a = new Int32Array(n * c); for (let q = 0; q < c; q++) { const p = q * n * (wide ? 2 : 1); let v = 0; for (let i = 0; i < n; i++) { let u = B[p + i]; if (wide) u |= B[p + n + i] << 8; if (step) u = v = (v + ((u >>> 1) ^ -(u & 1))) & 65535; a[i * c + q] = u; } } return a; }
const root = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16) / 255).map(v => Math.round(Math.sqrt(v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4) * 255));      // (colours are written as the square root of the light they give back)
/** the dice for a spot: the same throws in the same order every time */
function dice(x, z, k = 0) { let s = (Math.imul(Math.round(x * 4) + 90000, 73856093) ^ Math.imul(Math.round(z * 4) + 90000, 19349663) ^ Math.imul(k + 7, 83492791)) >>> 0 || 1; const f = () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; f(); f(); f(); return f; }
const pick = (a, r) => a[Math.min(a.length - 1, Math.floor(r() * a.length))];
/** one after another in an order the dice choose, each once: no two of a round sit alike */
const bag = (a, r) => { a = a.slice(); return () => a.length && a.splice(Math.floor(r() * a.length), 1)[0]; };
const seed = s => { let h = 5381; for (let i = 0; i < s.length; i++) h = (Math.imul(h, 33) ^ s.charCodeAt(i)) >>> 0; return h / 4294967296; };

/* what people wear and things are painted in: laid behind the shapes in the same picture, a texel each */
const PAINT = {
  shirt: ['#e9ebea', '#d5dde3', '#8fa9c4', '#4f6f94', '#27324a', '#7d3b34', '#b04a3c', '#5c7a58', '#c9b27a', '#3a3c40', '#9a9fa3', '#d9c7b0', '#6a4f7a', '#2f6a6a', '#e0d6a8', '#b9786a'],
  blouse: ['#f1ece4', '#e8b9c2', '#d9768a', '#b83a4c', '#8a5a94', '#6fa3b4', '#f0dba0', '#a8c49a', '#3b3f52', '#e2a070', '#c8d4e0', '#7a2f48'],
  suit: ['#e3c9cf', '#cfd9e4', '#e6dcc0', '#c6d9c8', '#b99ac0', '#e8b6a0', '#8fb0b8', '#d6b98a'],
  legs: ['#23262d', '#2f3644', '#3d4a5e', '#54483c', '#1b1b1e', '#6a6258', '#46505a', '#8a7f6c'],
  bag: ['#b8322c', '#2f62a8', '#2b2b2d', '#d98a2b', '#c9ccd0', '#8a5a94', '#5a3a26'], hat: ['#2a3a5a', '#7a2f2a', '#3a4a3a', '#c9c2b0', '#2b2b2d'], mask: ['#8fb0c8', '#e3dcd0', '#d9a8b4', '#5a6a78'],
  stool: ['#b8281f', '#b8281f', '#2c5fae', '#2c5fae', '#2f8a4a', '#d9742b', '#c9c9c4'], parasol: ['#b8322c', '#2c5fae', '#2f8a4a', '#d98a2b', '#5a8fb4', '#8a2f5a'],
  drill: ['#2f4a35', '#34503a', '#2b4431'],
  skin: ['#b98a66', '#c89a76', '#a87650', '#b48260'], hair: ['#14100e', '#1c1613', '#221a15', '#0f0d0c'],
};
/* the walk of someone in no hurry: how far hip, knee and ankle are bent through one round of steps, a twentieth of it apart, in degrees (forward, bent, toes up): the averages known of a natural gait */
const GAIT = { hip: [22, 21, 18, 14, 9.5, 5, 1, -3, -6.5, -9.5, -11, -9, -2.5, 6, 14, 20, 24, 25.5, 25, 23], knee: [4, 9, 15, 18, 17, 13.5, 10, 7.5, 6.5, 8, 13, 23, 38, 53, 62, 62, 53, 37, 19, 6], ankle: [0, -4.5, -3, 1, 4, 6, 7.5, 8.8, 9.6, 9, 5, -4, -15, -18, -12, -5, -0.5, 1, 1, 0.5] };

/* the colours of the lights' lamps */
const LAMPS = 'const vec3 RED = vec3(1.0, 0.015, 0.004), YELLOW = vec3(1.0, 0.40, 0.004), GREEN = vec3(0.004, 1.0, 0.30);';
const FOUR = /* glsl */`vec4 four(uint q) { return vec4(float(q & 255u), float((q >> 8) & 255u), float((q >> 16) & 255u), float(q >> 24)) / 255.0; }`;
/* the light on what stands: the city's own (C.LIGHT), the sun by how a face is turned to it, and what open shops throw out */
const LIT = /* glsl */`
uniform vec3 uDirA, uDirB;
vec3 lit(vec4 l, float shop, vec3 n) { return lightOf(vec4(l.x, l.y * max(dot(n, uDirA), 0.0), l.z * max(dot(n, uDirB), 0.0), l.w * (0.34 + 0.66 * max(n.y, 0.0))), n) + vec3(1.0, 0.98, 0.92) * (shop * 1.92 * uGlow * (0.5 + 0.5 * max(n.y, 0.0))) * uWhite; }
`;
/* what a traffic light shows: its number holds when its green begins, how long that is, the whole round, and where in it the junction stands, in seconds → 0 red, 1 yellow, 2 green; left: for how long yet */
const PHASE = /* glsl */`int phase(uint p, float t, out float left) { float g = float((p >> 8) & 255u), T = float((p >> 16) & 255u), q = mod(t + float(p >> 24) - float(p & 255u), T); if (q < g) { left = g - q; return 2; } if (q < g + 3.0) { left = g + 3.0 - q; return 1; } left = T - q; return 0; }`;
function phase(p, t) { const g = p >>> 8 & 255, T = p >>> 16 & 255, q = ((t + (p >>> 24) - (p & 255)) % T + T) % T; return q < g ? 'green' : q < g + 3 ? 'yellow' : 'red'; }

export async function street(C, base) {
  const [meta, kit, all, img] = await Promise.all([json(base + 'street.json'), unzip(base + 'street-kit.bin'), unzip(base + 'street.bin'), file(base + 'street.webp').then(r => r.blob()).then(b => createImageBitmap(b, { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }))]);
  const sheet = new THREE.Texture(img), [SW, SH] = meta.sheet; sheet.colorSpace = THREE.SRGBColorSpace; sheet.flipY = false; sheet.minFilter = THREE.LinearMipmapLinearFilter; sheet.anisotropy = 8; sheet.needsUpdate = true;
  const group = new THREE.Group(); group.name = 'street'; group.matrixAutoUpdate = false; C.group.add(group);

  /* ── the shapes: a texel a corner: x, y | z, facing | colour, share of the light | what it is, its place on the sheet ── */
  const lots = [], shapes = {}, pair = (a, b) => ((a + 32768 & 65535) | (b + 32768 & 65535) << 16) >>> 0; let texel = 0;
  /** corners, three a triangle, laid in lots (what a lot has over is its last corner again: triangles of no size) → [where, how many lots] */
  function lay(corners, write) { const n = Math.ceil(corners / (LOT * 3)); if (!n) return [0, 0]; const a = new Uint32Array(n * LOT * 12), r = [texel, n]; for (let i = 0; i < n * LOT * 3; i++) write(Math.min(i, corners - 1), a, 4 * i); lots.push(a); texel += n * LOT * 3; return r; }
  {
    const [pos, nor, col, share, kind, uv, idx] = ['pos', 'nor', 'col', 'share', 'kind', 'uv', 'idx'].map(k => row(kit, k)), P = meta.paints, s16 = v => (v << 16) >> 16;
    for (const [name, s] of Object.entries(meta.shapes)) shapes[name] = { name, near: s.near * s.near, far: s.far * s.far, sets: s.at.map(([v0, , i0, solid, cut]) => {
      const from = k => (i, a, o) => { const v = v0 + idx[k + i], c = P[col[v]]; a[o] = pair(s16(pos[3 * v]), s16(pos[3 * v + 1])); a[o + 1] = (s16(pos[3 * v + 2]) + 32768 | nor[2 * v] << 16 | nor[2 * v + 1] << 24) >>> 0; a[o + 2] = (c[0] | c[1] << 8 | c[2] << 16 | share[v] << 24) >>> 0; a[o + 3] = (kind[v] | uv[2 * v] << 8 | uv[2 * v + 1] << 20) >>> 0; };
      return [...lay(solid, from(i0)), ...lay(cut, from(i0 + solid))]; }) };
  }
  const paints = texel, hue = {}; { const L = Object.entries(PAINT), a = new Uint32Array(L.reduce((s, [, v]) => s + v.length, 0) * 4); let i = 0; for (const [k, v] of L) { hue[k] = i; for (const c of v) { const q = root(c); a[4 * i++] = q[0] | q[1] << 8 | q[2] << 16; } } lots.push(a); texel += i; }
  const tall = Math.ceil(texel / WIDE), bits = new Uint32Array(WIDE * tall * 4); { let o = 0; for (const a of lots) { bits.set(a, o); o += a.length; } lots.length = 0; }
  const tKit = new THREE.DataTexture(bits, WIDE, tall, THREE.RGBAIntegerFormat, THREE.UnsignedIntType); tKit.internalFormat = 'RGBA32UI'; tKit.needsUpdate = true;
  const paint = (k, r) => hue[k] + Math.floor(r() * PAINT[k].length);

  /* ── the names: a layer each of an array of pictures, drawn as they are wanted; the first holds the figures ── */
  const face = new Uint8Array(PW * PH * LAYERS), tNames = new THREE.DataArrayTexture(face, PW, PH, LAYERS); tNames.format = THREE.RedFormat; tNames.minFilter = THREE.LinearMipmapLinearFilter; tNames.magFilter = THREE.LinearFilter; tNames.generateMipmaps = true; tNames.anisotropy = 8; tNames.needsUpdate = true;
  const pen = Object.assign(document.createElement('canvas'), { width: PW, height: PH }).getContext('2d', { willReadFrequently: true }), FONT = 'Arial, "Liberation Sans", Helvetica, Roboto, sans-serif';
  const keep = k => { const d = pen.getImageData(0, 0, PW, PH).data, o = k * PW * PH; for (let i = 0; i < PW * PH; i++) face[o + i] = d[4 * i]; tNames.addLayerUpdate(k); tNames.needsUpdate = true; }, blank = () => { pen.setTransform(1, 0, 0, 1, 0, 0); pen.fillStyle = '#000'; pen.fillRect(0, 0, PW, PH); pen.fillStyle = pen.strokeStyle = '#fff'; pen.textAlign = 'center'; pen.textBaseline = 'alphabetic'; };
  blank(); pen.font = `bold 84px ${FONT}`; '0123456789ABCD'.split('').forEach((c, i) => { pen.setTransform(0.80, 0, 0, 1, (i % 7 + 0.5) * PW / 7, (i < 7 ? 0 : PH / 2) + 70); pen.fillText(c, 0, 0); }); keep(0);
  /** what stands on a plate: [the small line, the big one, is the small one below] (data/city/st_names.py, label: the same rule) */
  function words(name) {
    let m = name.match(/^(phố|đường|đại lộ|quốc lộ|tỉnh lộ)\s+(.+)$/i); if (m) return [m[1], m[2], false].map(v => (v.toUpperCase ? v.toUpperCase() : v));
    m = name.match(/^(ngõ|ngách|hẻm)\s+(\d[\d\p{L}/]*)(?:\s+(.*))?$/iu); if (!m) { m = name.match(/^(ngõ)\s+(.+)$/i); return [m[1].toUpperCase(), m[2].toUpperCase(), false]; }
    let n = m[2], rest = m[3] || '', q; while ((q = rest.match(/^(ngõ|ngách)\s+(\d[\d\p{L}/]*)\s+(.*)$/iu))) { if (!n.includes('/')) n = q[2] + '/' + n; rest = q[3]; } if (rest && !/^(phố|đường|đê)\s/i.test(rest)) rest = 'phố ' + rest; return [rest.toUpperCase(), `${m[1]} ${n}`.toUpperCase(), true];
  }
  function write(k, name) {
    const [small, big, below] = words(name), e = 13, r = 12; blank(); pen.lineWidth = 2.6; pen.beginPath(); pen.moveTo(e + r, e); pen.lineTo(PW - e - r, e); pen.arc(PW - e, e, r, Math.PI, Math.PI / 2, true); pen.lineTo(PW - e, PH - e - r); pen.arc(PW - e, PH - e, r, -Math.PI / 2, Math.PI, true); pen.lineTo(e + r, PH - e); pen.arc(e, PH - e, r, 0, -Math.PI / 2, true); pen.lineTo(e, e + r); pen.arc(e, e, r, Math.PI / 2, 0, true); pen.closePath(); pen.stroke();
    /** a line of capitals, drawn narrower where it would not fit */
    const line = (t, y, size) => { const room = PW - 2 * (e + 13); pen.font = `bold ${size}px ${FONT}`; let w = pen.measureText(t).width, f = Math.min(1, room / w), s = 1; if (f < 0.62) { s = f / 0.62; f = 0.62; } pen.setTransform(f * s, 0, 0, s, PW / 2, y - (1 - s) * size * 0.36); pen.fillText(t, 0, 0); pen.setTransform(1, 0, 0, 1, 0, 0); };
    if (below) { line(big, 86, 58); if (small) line(small, 130, 29); } else { line(small, 53, 28); line(big, 119, 56); } keep(k);
  }
  const layer = new Map(), owner = Array(LAYERS).fill(null); let wants = [];                  // (name → its layer; which name has a layer; the names near by that have none yet, the nearest first)

  /* ── what it all wears ── */
  const MOST = Math.min(255, (C.rules && C.rules.most) || 72);                                           // (how many walk about him at the most: a phone is spared the rest)
  const crowd = new Float32Array(MOST * 5 * 4), tWalk = new THREE.DataTexture(crowd, 5, MOST, THREE.RGBAFormat, THREE.FloatType), U = { ...C.U, tKit: { value: tKit }, tSheet: { value: sheet }, tNames: { value: tNames }, uDirA: { value: new THREE.Vector3(...C.suns[0]).normalize() }, uDirB: { value: new THREE.Vector3(...C.suns[1]).normalize() }, uBeam: { value: 1 }, tWalk: { value: tWalk }, uCold: { value: 0 } };
  const cell = k => { const [x, y, w, h] = meta.cells[k]; return `vec4(${[(x + 0.75) / SW, (y + 0.75) / SH, (w - 1.5) / SW, (h - 1.5) / SH].map(v => v.toFixed(5))})`; }, TOP = C.V_TOP + `uniform float uTime; ${FOUR} ${LAMPS}`, END = C.END;
  const solidMat = (name, defines) => new THREE.ShaderMaterial({ name, glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: U, defines, vertexShader: TOP + /* glsl */`
    uniform highp usampler2D tKit; uniform float uCold; in float corner; in uvec4 iB; out vec3 vN, vC, vWd; out vec2 vUv; out vec4 vL; out float vShare; flat out int vWhat; flat out float vOn, vShop; ${PHASE}
    uvec4 texelAt(uint i) { return texelFetch(tKit, ivec2(int(i & ${WIDE - 1}u), int(i >> ${Math.log2(WIDE)})), 0); }
    vec3 paintAt(uint i) { vec3 c = four(texelAt(${paints}u + i).x).rgb; return c * c; }
    #ifdef WALK
    uniform highp sampler2D tWalk; int who; vec4 step5(int i) { return texelFetch(tWalk, ivec2(i, who), 0); }                                                        // (each of them: five numbers of four, walk())
    vec2 swing(vec2 p, vec2 j, float a) { float c = cos(a), s = sin(a); p -= j; return j + vec2(p.x * c - p.y * s, p.x * s + p.y * c); }                       // (forward, up), about a joint
    #else
    in vec4 iA; in vec2 iS;
    #endif
    void main() {
      uvec4 t = texelAt((iB.x & 0xffffffu) + uint(corner)); vec3 p = (vec3(float(t.x & 0xffffu), float(t.x >> 16), float(t.y & 0xffffu)) - 32768.0) / 1000.0; vec2 o = vec2(float(int(t.y << 8) >> 24), float(int(t.y) >> 24)) / 127.0; vec3 n = vec3(o.x, 1.0 - abs(o.x) - abs(o.y), o.y); if (n.y < 0.0) n.xz = (1.0 - abs(o.yx)) * vec2(o.x < 0.0 ? -1.0 : 1.0, o.y < 0.0 ? -1.0 : 1.0);
      vWhat = int(t.w & 15u); vec4 c = four(t.z); vC = c.rgb * c.rgb; vShare = c.a * c.a; vL = four(iB.y); vShop = float(iB.x >> 24) / 255.0; vUv = vec2(float((t.w >> 8) & 4095u) / 4095.0, float(t.w >> 20) / ${(SH * 4 - 1).toFixed(1)}); vOn = 1.0;
      if (vWhat > 13) vWhat = uCold < 0.5 ? 3 : vWhat == 15 ? 1 : 2;                                                                                                          // (bare forearms and shins: sleeves.py)
      if (vWhat == 12 && ((t.w >> 4) & 15u) == 7u) vWhat = 15;                                                                                                                       // (a picture that takes its shape's own paint: st_kit.py, TINTED)
      if (vWhat > 0 && vWhat < 6) { vC = paintAt(vWhat == 1 ? iB.z & 255u : vWhat == 2 ? (iB.z >> 8) & 255u : vWhat == 5 ? (iB.z >> 16) & 255u : vWhat == 3 ? ${hue.skin}u + ((iB.z >> 24) & 15u) : ${hue.hair}u + (iB.z >> 28)); if (vWhat < 3 && (iB.w & 256u) != 0u) { vWhat = 14; vUv = vec2(p.x + p.z, p.y) * 3.3; } else vWhat = 0; }
      else if (vWhat > 6 && vWhat < 12) { float left; int s = phase(iB.z, uTime, left); vOn = float(vWhat == 7 || vWhat == 11 ? s == 0 : vWhat == 8 ? s == 1 : vWhat == 9 ? s == 2 : s != 0); vC = vWhat == 7 || vWhat == 10 ? RED : vWhat == 8 ? YELLOW : GREEN; }
      #ifdef WALK
      int limb = int((t.w >> 4) & 15u); who = int(iB.w & 255u); vec4 A = step5(0), M = step5(3); float k = M.z, a = 0.0; vec2 q = vec2(-p.z, p.y), hip = vec2(0.0, 0.87 * k), m = vec2(-n.z, n.y);                          // (the joints: st_people.py)
      if (limb == 1 || limb == 2) { vec4 J = step5(limb); vec2 knee = vec2(0.012, 0.465 * k); float kn = smoothstep(knee.y + 0.07, knee.y - 0.05, q.y), an = smoothstep(0.125, 0.07, q.y); q = swing(q, vec2(-0.018, 0.085), J.z * an); q = swing(q, knee, -J.y * kn); q = swing(q, hip, J.x); a = J.x - J.y * kn + J.z * an; }
      else if (limb == 3 || limb == 4) { float s = step5(limb - 2).w, h = k > 0.97 ? 1.343 : 1.263; vec2 elbow = vec2(-0.03, h - 0.272 * k); a = smoothstep(elbow.y + 0.05, elbow.y - 0.05, q.y) * (0.24 + 0.6 * max(s, 0.0)); q = swing(q, elbow, a); q = swing(q, vec2(-0.004, h), s); q = swing(q, hip, -M.y); a += s - M.y; }
      else if (limb == 5) { a = -M.y * smoothstep(0.8, 1.1, q.y); q = swing(q, hip, a); }
      else if (limb == 6) q.y += M.w;
      m = vec2(m.x * cos(a) - m.y * sin(a), m.x * sin(a) + m.y * cos(a)); p = vec3(p.x, q.y, -q.x) * A.w; n = vec3(n.x, m.y, -m.x); vec4 at = vec4(A.xy, M.x, A.z); vOn = step5(4).x;
      #else
      p *= iS.x; p.x *= iS.y; n.x /= iS.y; vec4 at = iA; if ((iB.w & 512u) != 0u) { float s = float(iB.w >> 16) * 0.37; p.xz += vec2(sin(uTime * 0.62 + s), 0.7 * sin(uTime * 0.47 + s * 1.7)) * 0.009 * p.y; }                       // (nobody holds as still as a post)
      #endif
      float ch = cos(at.w), sh = sin(at.w); vN = vec3(n.x * ch - n.z * sh, n.y, n.x * sh + n.z * ch); vec3 stands = onGround(vec3(at.x, at.z + ${GROUND.toFixed(1)}, at.y)); vWd = vec3(p.x * ch - p.z * sh + at.x, p.y + stands.y, p.x * sh + p.z * ch + at.y); vec4 mvPosition = modelViewMatrix * vec4(vWd, 1.0); gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2D tSheet; uniform float uBeam; in vec3 vN, vC, vWd; in vec2 vUv; in vec4 vL; in float vShare; flat in int vWhat; flat in float vOn, vShop; ${C.LIGHT} ${LIT}
    void main() {
      vec3 n = normalize(vN), c = vC, e = vec3(0.0); if (!gl_FrontFacing) n = -n; underLeaves(vWd, n);
      #ifdef WALK
      if (vOn < 0.999 && fract(sin(dot(floor(gl_FragCoord.xy), vec2(12.9898, 78.233))) * 43758.5453) > vOn) discard;                                                     // (one who comes or goes, far off)
      #endif
      #ifdef CUT
      vec4 t = texture(tSheet, vUv); if (t.a < 0.45) discard; c *= t.rgb;
      #else
      if (vWhat == 12) c = texture(tSheet, vUv).rgb; else if (vWhat == 15) c *= texture(tSheet, vUv).rgb; else if (vWhat == 14) { vec4 q = ${cell('print')}; c *= textureGrad(tSheet, q.xy + fract(vUv) * q.zw, dFdx(vUv) * q.zw, dFdy(vUv) * q.zw).rgb; }
      else if (vWhat == 6) e = vec3(1.0, 0.80, 0.50) * uGlow * 5.0; else if (vWhat > 6 && vWhat < 12) { e = c * vOn * uBeam; c = c * 0.05 + 0.01; }
      #endif
      gl_FragColor = vec4(c * lit(vL, vShop, n) * vShare + e, 1.0); ${END}
    }` });
  const flatMat = new THREE.ShaderMaterial({ name: 'street flat', glslVersion: THREE.GLSL3, fog: true, transparent: true, depthWrite: false, premultipliedAlpha: true, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -4, uniforms: U, vertexShader: TOP + /* glsl */`
    in vec2 corner; in vec4 iA; in vec2 iS; in uvec4 iB; out vec2 vP, vW; out vec4 vL; out float vHigh; flat out vec4 vCell; flat out uint vKind; flat out float vK, vShop; ${PHASE} const vec4 CELLS[8] = vec4[8](${['manhole', 'grate', 'cover', 'ahead', 'left', 'right', 'both', 'man'].map(cell)});
    void main() { vKind = iB.x & 15u; vCell = CELLS[int((iB.x >> 4) & 7u)]; vK = float((iB.x >> 8) & 255u) / 255.0; vShop = float(iB.x >> 24) / 255.0; vL = four(iB.y); vP = corner * iS; float c = cos(iA.w), s = sin(iA.w); vec2 p = vec2(vP.x * c + vP.y * s, vP.x * s - vP.y * c) + iA.xy; vW = p; vHigh = rise(p); if (vKind > 1u) vP = corner; vec4 mvPosition = modelViewMatrix * vec4(p.x, iA.z + ${GROUND.toFixed(1)} + vHigh, p.y, 1.0);
      if (vKind == 6u) { float left; int s = phase(iB.z, uTime, left); vL = vec4(s == 0 ? RED : s == 1 ? YELLOW : GREEN, 0.0); mvPosition = modelViewMatrix * vec4(onGround(vec3(iA.x - sin(iA.w) * 0.09, iA.z + ${GROUND.toFixed(1)} + (s == 0 ? iS.y : s == 1 ? 0.0 : -iS.y), iA.y + cos(iA.w) * 0.09)), 1.0); float d = length(mvPosition.xyz), before = dot(normalize(vec2(cameraPosition.x - iA.x, cameraPosition.z - iA.y)), vec2(-sin(iA.w), cos(iA.w))); vK = smoothstep(0.1, 0.6, before); mvPosition.xy += corner * iS.x * max(1.0, d / 55.0); mvPosition.z += 0.05; }                       // (turned to whoever looks, no smaller than a few points of the picture)
      gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2D tSheet; uniform sampler2DArray tGround; uniform float uBeam; in vec2 vP, vW; in vec4 vL; in float vHigh; flat in vec4 vCell; flat in uint vKind; flat in float vK, vShop; ${C.LIGHT} ${LIT}
    float bars(float x, float on) { float f = max(fwidth(x), 1e-4), a = x - f * 0.5, b = x + f * 0.5; return ((floor(b) * on + min(fract(b), on)) - (floor(a) * on + min(fract(a), on))) / f; }                                // (stripes a metre apart, evened out where a pixel holds several)
    /** light laid over what is there: what it adds to black, as the film and the haze leave it */
    void more(vec3 c) { gl_FragColor = vec4(c, 1.0); { ${END} } c = gl_FragColor.rgb; gl_FragColor = vec4(0.0, 0.0, 0.0, 1.0); { ${END} } gl_FragColor = vec4(max(c - gl_FragColor.rgb, 0.0), 0.0); }
    void main() {
      vec3 up = vec3(0.0, 1.0, 0.0), c; float a; underLeaves(vec3(vW.x, ${GROUND.toFixed(1)} + vHigh, vW.y), up); if (vKind == 6u) { float r = length(vP) * 2.0; more(vL.rgb * uBeam * vK * (exp(-r * r * 26.0) * 0.8 + exp(-r * r * 5.0) * (uGlow > 0.0 ? 0.10 : 0.02)) * smoothstep(1.0, 0.7, r)); return; }
      if (vKind == 7u) { float r = length(vP) * 2.0; more(vec3(0.24, 0.20, 0.145) * uGlow * 0.42 * pow(1.0 / (1.0 + r * r * 4.0), 1.5) * smoothstep(1.0, 0.6, r)); return; }
      if (vKind < 2u) {                                                        // white paint, worn by wheels: thin where they run, gone here and there
        a = vKind == 0u ? bars(vP.x + 0.21, 0.42) : 1.0; float m = texture(tGround, vec3(vW / 2.3, 11.0)).r * 0.55 + texture(tGround, vec3(vW.yx / 0.61, 11.0)).r * 0.45; a *= mix(0.95, 0.30 + 0.62 * smoothstep(0.07, 0.17, m), vK); c = vec3(0.60, 0.59, 0.55) * lit(vL, vShop, up);
      } else if (vKind == 2u) { vec4 t = texture(tSheet, vCell.xy + vec2(vP.x + 0.5, 0.5 - vP.y) * vCell.zw); a = t.a * vK; c = t.rgb * lit(vL, vShop, up); }
      else {                                                                   // shade: under a thing (3), or thrown by the morning's sun: a figure's (4), a parasol's (5)
        float r = length(vP) * 2.0, sun = dot(uSunA, vec3(0.3, 0.6, 0.1)) * vL.y * uDirA.y * leafSun.x, sky = dot(uUp, vec3(0.3, 0.6, 0.1)) * openTo(vL.x, 1.0); c = vec3(0.0);
        a = vKind == 3u ? vK * smoothstep(1.0, 0.25, r) : sun / (sun + sky) * (vKind == 4u ? texture(tSheet, vCell.xy + vec2(vP.x + 0.5, 0.5 - vP.y) * vCell.zw).a : smoothstep(1.0, 0.86, r)); if (vKind != 3u) a = 1.0 - pow(1.0 - min(a, 0.98), 0.45);      // (laid over what the screen shows, not over light)
      }
      gl_FragColor = vec4(c, 1.0); if (vKind < 3u) { ${END} }
#ifdef USE_FOG
      else a *= 1.0 - inHaze(vFogDepth);
#endif
      gl_FragColor *= a;
    }` });
  const plateMat = new THREE.ShaderMaterial({ name: 'street plates', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: U, vertexShader: TOP + /* glsl */`
    in vec2 corner; in vec4 iA; in vec2 iS; in uvec4 iB; out vec2 vP; out vec3 vN; out vec4 vL; flat out vec2 vS; flat out uint vKind, vCode; flat out float vShop, vRed; flat out int vCount; ${PHASE}
    void main() { vKind = iB.x & 15u; vCode = iB.z; vCount = int((iB.x >> 4) & 7u); vShop = float(iB.x >> 24) / 255.0; vL = four(iB.y); vP = corner; vS = iS; vRed = 0.0; vec2 r = vec2(cos(iA.w), sin(iA.w)); vN = vec3(-r.y, 0.0, r.x); vec3 p = vec3(iA.x + r.x * corner.x * iS.x, onGround(vec3(iA.x, iA.z + corner.y * iS.y + ${GROUND.toFixed(1)}, iA.y)).y, iA.y + r.y * corner.x * iS.x);
      if (vKind == 2u) { float left; int s = phase(iB.z, uTime, left); int d = int(ceil(left)); vRed = s == 0 ? 0.0 : s == 1 ? 1.0 : 2.0; vCode = uint(d / 10 % 10) | uint(d % 10) << 4; vCount = 2; if (d > 99) vCount = 0; }
      vec4 mvPosition = modelViewMatrix * vec4(p, 1.0); gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    ${LAMPS} uniform sampler2DArray tNames; uniform float uBeam; in vec2 vP; in vec3 vN; in vec4 vL; flat in vec2 vS; flat in uint vKind, vCode; flat in float vShop, vRed; flat in int vCount; ${C.LIGHT} ${LIT}
    /** figures side by side in the middle: p in metres from it, each so wide and high */
    float figures(vec2 p, vec2 s) { float x = p.x / s.x + float(vCount) * 0.5; vec2 dx = vec2(dFdx(x), dFdx(p.y / s.y)), dy = vec2(dFdy(x), dFdy(p.y / s.y)); int i = int(floor(x)); float v = p.y / s.y + 0.5; if (i < 0 || i >= vCount || v < 0.0 || v > 1.0) return 0.0; int g = int((vCode >> (4 * i)) & 15u); vec2 q = vec2(1.0 / 7.0, 0.5); return textureGrad(tNames, vec3((vec2(float(g % 7), float(g / 7)) + vec2(0.06 + 0.88 * fract(x), 1.0 - v)) * q, 0.0), dx * q, dy * q).r; }
    void main() {
      vec3 n = normalize(vN); vec2 p = vP; if (!gl_FrontFacing) { n = -n; p.x = -p.x; } float a; vec3 c = vec3(0.012, 0.036, 0.235), e = vec3(0.0);
      if (vKind == 2u) { a = figures(p * vS, vec2(0.135, 0.27)); e = (vRed < 0.5 ? RED : vRed < 1.5 ? YELLOW : GREEN) * a * uBeam; c = vec3(0.012); }
      else {
        if (vKind == 1u) { vec2 q = abs(p) * vS, h = vS * 0.5 - 0.0085; float d = min(h.x - q.x, h.y - q.y), f = fwidth(d); a = max(figures(p * vS - vec2(0.0, 0.002), vec2(min(0.066, (vS.x - 0.036) / float(vCount)), 0.128)), smoothstep(0.0025 + f, 0.0015, abs(d))); }
        else a = vCode > 0u ? texture(tNames, vec3(p.x + 0.5, 0.5 - p.y, float(vCode))).r : 0.16 * step(abs(p.y - 0.02), 0.34);                                           // (a name that is not drawn yet, far off: a greyer blue)
        vec2 w = (vP + vN.xz) * vS * 9.0; float r = fract(sin(dot(floor(w * 3.0), vec2(12.9898, 78.233))) * 43758.5453), edge = max(abs(p.x), abs(p.y)); c = mix(c, vec3(0.70, 0.71, 0.70), a); if (r > 0.985) c = mix(c, vec3(0.16, 0.07, 0.03), 0.7 * smoothstep(0.2, 0.5, edge));      // (enamel, a little rust where it has sprung)
      }
      gl_FragColor = vec4(c * lit(vL, vShop, n) + e, 1.0); ${END}
    }` });

  /* ── the lists they are drawn from: filled anew as he goes ── */
  function list(max, mat, corner, size, order) {
    const g = new THREE.InstancedBufferGeometry(), A = new Float32Array(max * 4), S = new Float32Array(max * 2), B = new Uint32Array(max * 4), at = (n, a, s) => { const t = new THREE.InstancedBufferAttribute(a, s); t.setUsage(THREE.DynamicDrawUsage); g.setAttribute(n, t); return t; }; g.setAttribute('corner', new THREE.BufferAttribute(corner, size)); const parts = [at('iA', A, 4), at('iS', S, 2), at('iB', B, 4)];
    g.setDrawRange(0, corner.length / size); g.instanceCount = 0; const m = new THREE.Mesh(g, mat); m.frustumCulled = false; m.matrixAutoUpdate = false; m.visible = false; m.renderOrder = order; m.name = mat.name; group.add(m); const L = { A, S, B, n: 0, max, over: 0, m, g };
    L.show = () => { const n = L.n; for (const t of parts) { t.clearUpdateRanges(); t.addUpdateRange(0, n * t.itemSize); t.needsUpdate = true; } g.instanceCount = n; m.visible = n > 0; }; return L;
  }
  const corners = Float32Array.from({ length: LOT * 3 }, (_, i) => i), quad = new Float32Array([-0.5, -0.5, 0.5, -0.5, 0.5, 0.5, -0.5, -0.5, 0.5, 0.5, -0.5, 0.5]);
  const solid = list(4200, solidMat('street', {}), corners, 1, 0), cut = list(1100, solidMat('street cut', { CUT: 1 }), corners, 1, 0), flat = list(1500, flatMat, quad, 2, 2), plates = list(420, plateMat, quad, 2, 0), folk = list(900 + MOST * 26, solidMat('street walkers', { WALK: 1 }), corners, 1, 0);

  /* ── a square's numbers out of street.bin ── */
  const D = Object.fromEntries(Object.keys(all.h.at).map(k => [k, row(all, k)])), where = new Map(); { const o = Array(10).fill(0); for (const [i, j, ...n] of all.h.sq) { where.set(key(i, j), { o: o.slice(), n }); n.forEach((v, q) => { o[q] += v; }); } for (const q of openSquares(C.rules)) if (!where.has(key(...q))) where.set(key(...q), { o: Array(10).fill(0), n: Array(10).fill(0) }); }      // (out on the water: nothing)
  const names = all.h.names, mods = C.kit.mods, KIND = mods.map(m => (m.n === 'g_pho' ? 'food' : m.n === 'g_cafe' ? 'cafe' : /^(g_roller|g_folding)/.test(m.n) ? 'shut' : /^(g_house|g_gate|k_door)/.test(m.n) ? 'door' : /^(g_|k_kiosk)/.test(m.n) ? 'shop' : /^w_(gate|slide|door|arch)/.test(m.n) ? 'gate' : /^w_/.test(m.n) ? 'wall' : /^(i_|o_)/.test(m.n) ? 'state' : m.n === 'x_plain' ? 'plain' : null));
  const sunUp = C.suns.map(s => Math.max(0.05, s[1] / Math.hypot(...s)));

  /* ── a square's lights, read when it stands: where their stop lines lie, which way they look, their round ── */
  function lamps(T) {
    const rec = where.get(key(T.i, T.j)), h = []; if (!rec) throw new Error(`street.bin knows no square ${T.i}, ${T.j}: signs.py has to be run after tiles.py`); if (rec.n[8] > T.ways.length) throw new Error(`street.bin was made for other squares than ${T.i}, ${T.j}: run signs.py again`);
    for (let i = rec.o[4]; i < rec.o[4] + rec.n[4]; i++) { const a = D.Hh[i] * TAU / 256, dx = Math.sin(a), dz = -Math.cos(a), back = D.Hd[i] / 5 - 1; if (T.hole && T.hole[clamp(D.H[2 * i + 1] * 0.1 | 0, 0, 399) * 400 + clamp(D.H[2 * i] * 0.1 | 0, 0, 399)] === 254) continue; if (within(T.still, D.H[2 * i] * 0.05, D.H[2 * i + 1] * 0.05)) continue; h.push(D.H[2 * i] * 0.05 + T.i * TS - dx * back, D.H[2 * i + 1] * 0.05 + T.j * TS - dz * back, dx, dz, (D.Hs[i] | D.Hg[i] << 8 | D.Ht[i] << 16 | D.Ho[i] << 24) >>> 0); }
    for (const [x, z, a, , back, code] of T.lights || []) h.push(x + T.i * TS - Math.sin(a) * back, z + T.j * TS + Math.cos(a) * back, Math.sin(a), -Math.cos(a), code); return h;      // (those of a street whose years were read off pictures: data/city/drawn, light)
  }

  /* ── a square furnished: once, when he comes near ── */
  function build(T) {
    const W = T.walk, ox = T.i * TS, oz = T.j * TS, rec = where.get(key(T.i, T.j)), L = T.light, spill = T.ground.material.uniforms.tSpill.value.image.data;
    const f = [], u = [], s = [], ff = [], fu = [], pf = [], pu = []; let sat = 0;                          // things (8 numbers, 4, their shape), what lies flat (7, 3), plates (6, 3)
    /** the light at a spot, packed: sky, morning sun, evening sun, lamps; dim: under a parasol, own: a lamp of its own */
    const lightAt = (x, z, dim = 1, own = 0) => { const a0 = clamp(x / 4, 0, 49.999), b0 = clamp(z / 4, 0, 49.999), c = a0 | 0, r = b0 | 0, a = a0 - c, b = b0 - r, i = 4 * (r * 51 + c), j = i + 204, m = k => (L[i + k] * (1 - a) + L[i + 4 + k] * a) * (1 - b) + (L[j + k] * (1 - a) + L[j + 4 + k] * a) * b; return (m(0) * dim | Math.min(255, m(1) / sunUp[0]) * (dim < 0.2 ? 0 : dim < 1 ? 0.3 : 1) << 8 | Math.min(255, m(2) / sunUp[1]) * (dim < 0.2 ? 0 : 1) << 16 | Math.min(255, m(3) + own) << 24) >>> 0; };
    const shopAt = (x, z) => spill[clamp(z | 0, 0, TS - 1) * TS + clamp(x | 0, 0, TS - 1)], { net, ashore, planted, apart, cornered } = footing(W);
    let his = false;                                                                                       // (true while what a building of its own, or a quarter, has standing there is set out: city.js, give)
    /** where he is set down when he comes to a place, and just before it (rules.keep: [x, z, r]), nobody sits or stands and nothing is put up */
    const arrivals = ((C.rules && C.rules.keep) || []).filter(q => q[0] > ox - 6 && q[0] < ox + TS + 6 && q[1] > oz - 6 && q[1] < oz + TS + 6).map(q => [q[0] - ox, q[1] - oz, q[2] * q[2]]), kept = (x, z) => { for (const q of arrivals) if ((x - q[0]) ** 2 + (z - q[1]) ** 2 < q[2]) return true; return false; };
    /* on a plot whose streets are its own stands only what belongs to it, and of the city's things the traffic lights (255: with them, 254: none there then) */
    const H = T.hole, held = H ? (x, z) => H[clamp(z * 2 | 0, 0, 399) * 400 + clamp(x * 2 | 0, 0, 399)] : () => 0, LIGHTS = new Set(['signal', 'mast', 'arm', 'head', 'count']), away = (x, z, light) => { if (his) return false; if (C.mine(x + ox, z + oz)) return true; const m = held(x, z); return m > 0 && !(m === 255 && light); };
    const put = (name, x, z, y, a, q = {}) => { if (away(x, z, LIGHTS.has(name))) return; s.push(shapes[name]); f.push(x + ox, z + oz, y, a, q.size || 1, q.along || 1, q.rep || 1, q.when || ALL); u.push(lightAt(x, z, q.dim, q.own), q.tint || 0, q.more || 0, Math.min(255, shopAt(x, z) + (q.shop || 0))); };
    /** kind (0 zebra, 1 line, 2 picture, 3 shade under a thing, 4 a figure's shadow, 5 a parasol's, 6 the halo of a light, 7 the light of a bulb on the ground), its cell, how strong; across and along */
    const lie = (kind, x, z, y, a, w, l, k = 1, c = 0, when = ALL, code = 0) => { if (away(x, z, kind === 6)) return; ff.push(x + ox, z + oz, y, a, w, l, when); fu.push((kind | c << 4 | Math.round(k * 255) << 8 | shopAt(x, z) << 24) >>> 0, lightAt(x, z), code); };
    const plate = (kind, x, z, y, a, w, h, code, count = 0) => { if (away(x, z, kind === 2)) return; pf.push(x + ox, z + oz, y, a, w, h); pu.push((kind | count << 4 | shopAt(x, z) << 24) >>> 0, lightAt(x, z), code); };
    /** is all of a rectangle round x, z free (half as long along u, half as deep across it); shut: it is no more */
    const over = (x, z, ux, uz, a, b, g) => { const n = Math.max(1, Math.ceil(a / 0.35)), m = Math.max(1, Math.ceil(b / 0.35)); for (let i = -n; i <= n; i++) for (let j = -m; j <= m; j++) if (g(x + ux * a * i / n - uz * b * j / m, z + uz * a * i / n + ux * b * j / m)) return true; return false; };
    /** no tree and no pole nearer than d */
    const clear = (x, z, d) => { for (const a of [T.items.trees, T.items.poles]) for (let k = 0; k < a.length; k += 8) if (Math.abs(a[k] - x) < d && Math.hypot(a[k] - x, a[k + 1] - z) < d) return false; return true; };
    const fits = (x, z, ux, uz, a, b) => { const n = Math.max(1, Math.ceil(a / 0.35)), m = Math.max(1, Math.ceil(b / 0.35)), da = a / n, db = b / m; for (let i = -n; i <= n; i++) for (let j = -m; j <= m; j++) { const p = x + ux * da * i - uz * db * j, q = z + uz * da * i + ux * db * j; if (p < 0 || q < 0 || p >= TS || q >= TS || W[(q * 2 | 0) * 400 + (p * 2 | 0)] !== 2 || kept(p, q)) return false; } return true; }, shut = (x, z, ux = 1, uz = 0, a = 0, b = 0) => { over(x, z, ux, uz, a, b, (p, q) => { if (p >= 0 && q >= 0 && p < TS && q < TS) W[(q * 2 | 0) * 400 + (p * 2 | 0)] = 0; return false; }); };
    /** would a rectangle closed cut the walk round it in two, for whoever needs a metre: the stretches that hang together in 12 m round it, before and after */
    const seen = new Uint8Array(1250), stack = new Uint16Array(625), splits = (x, z, ux, uz, a, b) => {
      const c0 = (x * 2 | 0) - 12, r0 = (z * 2 | 0) - 12, free = new Uint8Array(702); for (let r = 0; r < 25; r++) for (let c = 0; c < 25; c++) if (c0 + c >= 0 && r0 + r >= 0 && c0 + c < 400 && r0 + r < 400 && W[(r0 + r) * 400 + c0 + c] === 2) free[r * 26 + c] = 3; over(x, z, ux, uz, a, b, (p, q) => { const c = (p * 2 | 0) - c0, r = (q * 2 | 0) - r0; if (c >= 0 && r >= 0 && c < 25 && r < 25) free[r * 26 + c] &= 1; return false; });
      seen.fill(0); const flood = (bit, at) => { const wide = i => (free[i] & free[i + 1] & free[i + 26] & free[i + 27] & bit) !== 0, parts = []; let k = 0; for (let r = 0; r < 25; r++) for (let c = 0; c < 25; c++) { const s = r * 25 + c; if (seen[at + s] || !wide(r * 26 + c)) continue; k++; let n = 1, m = 0; stack[0] = s; seen[at + s] = k; while (n) { const q = stack[--n], C = q % 25, R = (q - C) / 25; m++; for (let d = 0; d < 9; d++) { const u = C + d % 3 - 1, v = R + (d / 3 | 0) - 1, g = v * 25 + u; if (u < 0 || v < 0 || u > 24 || v > 24 || seen[at + g] || !wide(v * 26 + u)) continue; seen[at + g] = k; stack[n++] = g; } } parts.push([s, m]); } return parts; };
      flood(1, 0); const had = new Set(); for (const [s, m] of flood(2, 625)) { if (m < 8) continue; const k = seen[s]; if (had.has(k)) return true; had.add(k); } return false;
    };
    const she = new Set(['s_seller', 's_eat', 't_call', 't_wait']);
    /** somebody: seated or standing, in clothes the dice choose; h: how much higher than on a stool, y: the ground there */
    const person = (name, x, z, a, r, q = {}) => { if (!name || (!his && (sat > 34 || kept(x, z) || C.mine(x + ox, z + oz)))) return; if (!his) sat++; const print = name === 's_seller' && r() < 0.5, top = paint(q.wear || (print ? 'suit' : she.has(name) ? 'blouse' : 'shirt'), r), acc = paint(name === 's_back' || name === 't_hip' ? 'hat' : name === 't_wait' || name === 's_seller' ? 'mask' : 'bag', r); const y = q.y || 0.13; put(name, x, z, y + (q.h || 0), a, { ...q, size: 0.96 + r() * 0.07, tint: (top | (print || q.wear ? top : paint('legs', r)) << 8 | acc << 16 | (Math.floor(r() * 4) | Math.floor(r() * 4) << 4) << 24) >>> 0, more: (print ? 256 : 0) | 512 | Math.floor(r() * 255) << 16 }); lie(3, x, z, y + 0.012, 0, 0.8, 0.8, 0.5, 0, q.when); if (name[0] === 't' && !(q.dim < 0.2)) { const [sx, sy, sz] = C.suns[0], h = Math.hypot(sx, sz), l = 1.66 * h / sy; lie(4, x - sx / h * l / 2, z - sz / h * l / 2, 0.144, facing(-sx, -sz), 0.52, l, 1, 7, MORNING & (q.when || ALL)); } };

    /* the pieces of way: where each begins, which way it runs, how long, whose piece, how far along, half its width, its kind, the box it can matter in; on which side of one a spot lies, and how far from its middle */
    const segs = [], long = T.ways.map(() => 0); T.ways.forEach(([kd, hw, , p], w) => { if (kd & 24) return; let a = 0; for (let k = 0; k + 3 < p.length; k += 2) { const dx = p[k + 2] - p[k], dz = p[k + 3] - p[k + 1], l = Math.hypot(dx, dz); if (l > 0.05) segs.push([p[k], p[k + 1], dx / l, dz / l, l, w, a, hw, kd, Math.min(p[k], p[k + 2]) - hw - 11, Math.min(p[k + 1], p[k + 3]) - hw - 11, Math.max(p[k], p[k + 2]) + hw + 11, Math.max(p[k + 1], p[k + 3]) + hw + 11]); a += l; } long[w] = a; });
    const grid = Array.from({ length: 100 }, () => []), about = (x, z) => grid[clamp(z / 20 | 0, 0, 9) * 10 + clamp(x / 20 | 0, 0, 9)]; for (const g of segs) for (let r = clamp(g[10] / 20 | 0, 0, 9); r <= clamp(g[12] / 20 | 0, 0, 9); r++) for (let c = clamp(g[9] / 20 | 0, 0, 9); c <= clamp(g[11] / 20 | 0, 0, 9); c++) grid[r * 10 + c].push(g);
    const side = (g, x, z) => g[2] * (z - g[1]) - g[3] * (x - g[0]) > 0 ? 1 : -1, off = (g, x, z) => { const k = clamp((x - g[0]) * g[2] + (z - g[1]) * g[3], 0, g[4]); return Math.hypot(x - g[0] - g[2] * k, z - g[1] - g[3] * k); };

    /** how far the roadway goes on from x, z along dx, dz */
    const shore = (x, z, dx, dz, most) => { let s = 0; while (s < most) { const X = x + dx * (s + 0.25), Z = z + dz * (s + 0.25); if (X >= 0 && Z >= 0 && X < TS && Z < TS && net(X, Z) !== 1) break; s += 0.25; } return s; };
    /* what the map knows */
    const [oP, oA, oX, oL, oH, oB, oM, oQ, oW, oK] = rec.o, [nP, nA, nX, nL, nH, nB, nM] = rec.n, U5 = 0.05, lit = (T.lights || []).map(q => [q[7], q[8]]); let q = oQ; for (let i = oH; i < oH + nH; i++) if (!within(T.still, D.H[2 * i] * U5, D.H[2 * i + 1] * U5)) { const p = ashore(D.H[2 * i] * U5, D.H[2 * i + 1] * U5); if (p) lit.push(p); }
    for (let i = oP; i < oP + nP; i++) {
      const at_ = ashore(D.P[2 * i] * U5, D.P[2 * i + 1] * U5); if (!at_ || (T.posted && T.posted.some(p => Math.hypot(p[0] - at_[0], p[1] - at_[1]) < 42))) { q += D.Pn[i]; continue; } const [x, z] = apart(cornered(at_, T.ways), lit); put('post', x, z, 0.13, 0); lie(3, x, z, 0.142, 0, 0.4, 0.4, 0.5); shut(x, z); const had = [];
      for (let k = 0; k < D.Pn[i]; k++, q++) { const h = D.ph[q] * TAU / 256, dx = Math.sin(h), dz = -Math.cos(h), low = had.filter(p => dx * p[0] + dz * p[1] > 0.6).length; had.push([dx, dz]); plate(0, x + dx * 0.42, z + dz * 0.42, 2.42 - 0.43 * low, h - Math.PI / 2, 0.75, 0.40, D.pn[q]); }
    }
    const hang = nA ? hooks(T.far.geometry.getAttribute('at').array, T.far.geometry.getAttribute('nor').array, net) : null;
    for (let i = oA; i < oA + nA; i++) { const h = D.Ah[i] * TAU / 256, on = hang(D.A[2 * i] * U5, D.A[2 * i + 1] * U5, h); if (on) plate(0, ...on, D.Ak[i] ? 2.46 : 1.84, h + Math.PI, 0.60, 0.32, D.An[i]); }
    /* What is painted there. The map knows a crossing as a point on a line and a stop line by the way it belongs to; where roadways run together each would paint over the other's asphalt. So a crossing goes from kerb to kerb the shortest way within half a right angle, one to a place, and none where
       two streets' roadways meet; a stop line lies before the crossing it belongs to, or before the other street's roadway; an arrow on nobody else's. (The broken lines keep to the same rule: work.js) */
    /** does another way than those that run the same way (dx, dz) go over that spot; m: that much within its edge */
    const met = (x, z, dx, dz, m = 0.7) => about(x, z).some(c => (c[8] & 3) < 3 && Math.abs(dx * c[3] - dz * c[2]) > 0.4 && (k => k > 0 && k < c[4])((x - c[0]) * c[2] + (z - c[1]) * c[3]) && Math.abs((z - c[1]) * c[2] - (x - c[0]) * c[3]) < c[7] - m);
    /** two rectangles, one on the other? [x, z, cos, sin, half across, half along] */
    const laps = (p, q, m = 0) => { for (const [u, v] of [[p[2], p[3]], [-p[3], p[2]], [q[2], q[3]], [-q[3], q[2]]]) { const far = o => Math.abs(o[2] * u + o[3] * v) * o[4] + Math.abs(-o[3] * u + o[2] * v) * o[5]; if (Math.abs((q[0] - p[0]) * u + (q[1] - p[1]) * v) > far(p) + far(q) + m) return false; } return true; };
    const bars = (T.bars || []).slice(), painted = [], open = (x, z) => x < 0.5 || z < 0.5 || x > TS - 0.5 || z > TS - 0.5;      // (bars: the crossings that were read off pictures, stripe by stripe, each with half its length; halts: the stop lines that were)
    for (let i = oX; i < oX + nX; i++) {
      const h0 = D.Xh[i] * TAU / 256, x = D.X[2 * i] * U5, z = D.X[2 * i + 1] * U5; if (net(x, z) !== 1 || within(T.bare, x, z)) continue; let best = null;
      for (let e = 0; e < 17; e++) { const by = (e % 2 ? 1 : -1) * Math.ceil(e / 2), px = x - Math.sin(h0) * by, pz = z + Math.cos(h0) * by; if (net(px, pz) !== 1) continue;      // (up to eight metres along its street: where the mouth of a side street has narrowed, beside a divider and not before its head)
        for (let q = 0; q < 13; q++) { const h = h0 + (q % 2 ? 1 : -1) * Math.ceil(q / 2) * 0.1, c = Math.cos(h), s = Math.sin(h), l = shore(px, pz, -c, -s, 17) - 0.3, r = shore(px, pz, c, s, 17) - 0.3, w = l + r, dear = w * (1 + 0.02 * q) + 0.35 * Math.abs(by); if (l < 16 && r < 16 && w < 24 && w > 2.4 && (!best || dear < best[0])) best = [dear, h, px + c * (r - l) / 2, pz + s * (r - l) / 2, w]; } }
      if (!best) { if (T.told) continue; const l = Math.min(shore(x, z, -Math.cos(h0), -Math.sin(h0), 17), D.Xl[i] / 10) - 0.3, r = Math.min(shore(x, z, Math.cos(h0), Math.sin(h0), 17), D.Xr[i] / 10) - 0.3, at = (d, l) => open(x + Math.cos(h0) * d * (l + 1.5), z + Math.sin(h0) * d * (l + 1.5)); if ((at(-1, l) || at(1, r)) && l + r > 2.4) best = [0, h0, x + Math.cos(h0) * (r - l) / 2, z + Math.sin(h0) * (r - l) / 2, l + r]; else continue; }      // (hard by the edge of the square, where its far kerb is the neighbour's: as the map has it)
      const [, h, X, Z, w] = best, c = Math.cos(h), s = Math.sin(h), box = [X, Z, c, s, w / 2, 1.75]; if ([-0.3, 0, 0.3].filter(f => met(X + c * w * f, Z + s * w * f, s, -c)).length > 1 || painted.some(q => laps(q, box, 1)) || bars.some(q => Math.abs((q[0] - X) * s - (q[1] - Z) * c) < 14 && Math.abs((q[0] - X) * c + (q[1] - Z) * s) < w / 2 + 1)) continue;      // (nor within fourteen metres of one that was read off a picture)
      painted.push(box); lie(0, X, Z, 0.018, h, w, 3.5, 0.35 + 0.6 * dice(x + ox, z + oz, 3)());
    }
    const lined = [], lanesOf = [];
    for (let i = oL; i < oL + nL; i++) {
      if (within(T.still, D.L[2 * i] * U5, D.L[2 * i + 1] * U5)) continue;
      const h = D.Lh[i] * TAU / 256, nx = Math.cos(h), nz = Math.sin(h), dx = nz, dz = -nx, l0 = (D.Ll[i] - 20) / 10; let x = D.L[2 * i] * U5, z = D.L[2 * i + 1] * U5, back = 0;      // (dx, dz: the way they come)
      const before = painted.filter(q => Math.abs(q[2] * nx + q[3] * nz) > 0.75).map(q => [(q[0] - x) * dx + (q[1] - z) * dz, (q[0] - x) * nx + (q[1] - z) * nz, q]).filter(([a, b, q]) => a > -11 && a < 9 && Math.abs(b) < q[4] + 4).sort((a, b) => Math.abs(a[0]) - Math.abs(b[0]))[0]; if (before) { const a = before[0] - 1.75 / Math.abs(before[2][2] * nx + before[2][3] * nz) - 1.1; x += dx * a; z += dz * a; }
      const drawn = before ? [] : bars.map(q => [(q[0] - x) * dx + (q[1] - z) * dz, (q[0] - x) * nx + (q[1] - z) * nz, q[2]]).filter(([a, b]) => a > -11 && a < 9 && Math.abs(b) < 9); if (drawn.length > 2) { const a = Math.min(...drawn.map(q => q[0] - q[2])) - 1.1; x += dx * a; z += dz * a; }
      const told = (T.halts || []).map(q => [(q[0] + q[2]) / 2, (q[1] + q[3]) / 2, Math.hypot(q[2] - q[0], q[3] - q[1]), (q[2] - q[0]) * nx + (q[3] - q[1]) * nz]).find(q => Math.abs(q[3]) > 0.8 * q[2] && Math.abs((q[0] - x) * dx + (q[1] - z) * dz) < 8 && Math.abs((q[0] - x) * nx + (q[1] - z) * nz) < q[2] / 2 + 4); if (told) { if (!lanesOf.some(q => q[0] === told[0] && q[1] === told[1])) lanesOf.push([told[0], told[1], h, told[2] / 2, told[2], told[0], told[1]]); continue; }      // (where the street's own was read off a picture, that one counts)
      const spots = e => [0, 0.5, -0.4].map(f => [x - dx * e + nx * f * D.Lr[i] / 10, z - dz * e + nz * f * D.Lr[i] / 10]); while (back < 14 && spots(back).some(([p, q]) => met(p, q, dx, dz))) back += 1.5; if (back >= 14) continue; x -= dx * back; z -= dz * back;
      const l = l0 > 1 ? Math.min(l0 + 3, shore(x, z, -nx, -nz, 14) - 0.3) : l0, r0 = shore(x, z, nx, nz, 14), r = Math.min(D.Lr[i] / 10 + 3, r0 - 0.3); if (net(x + nx, z + nz) !== 1 || l + r < 1.5 || (r < r0 - 0.5 && !open(x + nx * (r + 1), z + nz * (r + 1)))) continue;      // (it ends at the kerb on the right of whoever comes, or it belongs to no roadway that is there)
      const m = (r - l) / 2, w = l + r, box = [x + nx * m, z + nz * m, nx, nz, w / 2, 0.2]; if (lined.some(q => laps(q, box, 0.6)) || lanesOf.some(q => Math.cos(q[2] - h) > 0.9 && Math.abs((q[5] - box[0]) * dx + (q[6] - box[1]) * dz) < 6 && Math.abs((q[5] - box[0]) * nx + (q[6] - box[1]) * nz) < (q[4] + w) / 2 - 1) || painted.some(q => laps(q, box)) || bars.some(q => laps([q[0], q[1], nx, nz, 0.3, q[2]], box, 0.4))) continue; lined.push(box); lie(1, x + nx * m, z + nz * m, 0.019, h, w, 0.4, 0.4 + 0.5 * dice(x + ox, z + oz, 4)()); lanesOf.push([x, z, h, l, w, box[0], box[1]]);      // (one line for whoever comes that way, though the map has two ways there)
    }
    const arrows = []; for (const [x, z, h, l, w] of lanesOf) {                                                // (and before each, a car's length off, the arrows of its lanes)
      const nx = Math.cos(h), nz = Math.sin(h), dx = nz, dz = -nx, lanes = Math.round(w / 3.5); if (lanes > 1) for (let k = 0; k < lanes; k++) { const a = -l + (k + 0.5) * w / lanes, X = x + nx * a - dx * 6, Z = z + nz * a - dz * 6, on = [X, Z, nx, nz, 0.7, 2.05]; if ([-2, 0, 2].every(e => net(X + dx * e, Z + dz * e) === 1 && !met(X + dx * e, Z + dz * e, dx, dz, 0.3)) && ![painted, lined, arrows].some(l => l.some(q => laps(q, on))) && !bars.some(q => laps([q[0], q[1], nx, nz, 0.3, q[2]], on, 0.3))) { arrows.push(on); lie(2, X, Z, 0.019, h, 1.35, 4.05, 0.82, k === 0 ? 4 : k === lanes - 1 ? 6 : 3); } }
    }
    /** a traffic light for whoever comes with the heading h: on its post, or with an arm that reaches out over the lanes on his left (less than nothing: on his right, from a mast between the roadways); counts: with a clock */
    const lamp = (x, z, h, reach, code, counts) => {
      const dx = Math.sin(h), dz = -Math.cos(h); put(reach ? 'mast' : 'signal', x, z, 0.13, h, { tint: code }); lie(6, x - dx * 0.2, z - dz * 0.2, 3.15, h, 0.62, 0.22, 1, 0, ALL, code); if (reach) lie(6, x + dz * reach - dx * 0.16, z - dx * reach - dz * 0.16, 5.75, h, 0.86, 0.30, 1, 0, ALL, code); lie(3, x, z, 0.142, 0, 0.6, 0.6, 0.5); shut(x, z);
      const at = (l, y) => { const X = x + dz * l, Z = z - dx * l; if (counts) { put('count', X, Z, y, h); plate(2, X - dx * 0.08, Z - dz * 0.08, y, h, 0.38, 0.32, code); } };                                               // (left of whoever comes: out over the lanes)
      if (reach) { put('arm', x, z, 0.13, reach < 0 ? h + Math.PI : h, { along: Math.abs(reach), tint: code }); put('head', x + dz * reach, z - dx * reach, 0.13, h, { tint: code }); at(reach - Math.sign(reach) * 0.66, 5.76); } else at(0, 3.88);
    };
    for (let i = oH; i < oH + nH; i++) {                                                    // (over a street of eight metres and less no arm reaches: there the lights hang on their post alone, as on Quán Thánh, 9/2014; `two`: it is but one half of a street with a belt in its middle)
      if (within(T.still, D.H[2 * i] * U5, D.H[2 * i + 1] * U5)) continue; const at_ = ashore(D.H[2 * i] * U5, D.H[2 * i + 1] * U5); if (!at_) continue; const [x, z] = at_, h = D.Hh[i] * TAU / 256, dx = Math.sin(h), dz = -Math.cos(h), wide = Math.min(...[0, 6, 11, 16].map(b => { const X = x - dx * b, Z = z - dz * b, on = [0.8, 1.6, 2.4, 3.2].find(l => net(X + dz * l, Z - dx * l) === 1); return on ? shore(X + dz * on, Z - dx * on, dz, -dx, 14) : 99; })), half = segs.reduce((b, c) => { const q = off(c, x, z); return q < 16 && Math.abs(c[2] * dx + c[3] * dz) > 0.8 && (!b || q < b[0]) ? [q, c] : b; }, null), two = half && half[1][8] & 4 && segs.some(c => c[5] !== half[1][5] && c[8] & 4 && T.ways[c[5]][2] === T.ways[half[1][5]][2] && off(c, x, z) < 34 && c[2] * half[1][2] + c[3] * half[1][3] < 0), reach = wide < 7.6 && !two ? 0 : D.Ha[i] / 10, code = (D.Hs[i] | D.Hg[i] << 8 | D.Ht[i] << 16 | D.Ho[i] << 24) >>> 0, counts = D.Ho[i] % 5 < 3; lamp(x, z, h, reach, code, counts);
    }
    for (const [, , h, reach, , code, counts, x, z] of T.lights || []) lamp(x, z, h, reach, code, counts);      // (still: where the lights and the stops of a street were read off its pictures, year by year, the map's of 2026 are left out)
    for (let i = oB; i < oB + nB; i++) {
      if (within(T.still, D.B[2 * i] * U5, D.B[2 * i + 1] * U5)) continue; const at_ = ashore(D.B[2 * i] * U5, D.B[2 * i + 1] * U5); if (!at_) continue; const [x, z] = at_, h = D.Bh[i] * TAU / 256, dx = Math.sin(h), dz = -Math.cos(h), nx = -dz, nz = dx, r = dice(x + ox, z + oz, 5), roof = D.Bk[i] && !over(x, z, dx, dz, 2.1, 0.85, (p, q) => net(p, q) === 1); let X = x, Z = z;      /* (where the walk is narrower than a roof is deep there is a post alone) */ if (roof) { put('shelter', x, z, 0.13, h, { shop: 90 }); lie(3, x, z, 0.142, h, 2.4, 5, 0.45); X = x + dx * 3 - nx * 0.75; Z = z + dz * 3 - nz * 0.75; } if (!roof || net(X, Z) === 2) { put('busstop', X, Z, 0.13, h); lie(3, X, Z, 0.142, 0, 0.5, 0.5, 0.5); shut(X, Z); }
      const wait = Math.floor(r() * (roof ? 4 : 3)), low = bag(['s_phone', 's_old', 's_tea'], r), up = bag(['t_wait', 't_call', 't_arms', 't_hip'], r); for (let k = 0; k < wait; k++) { const a = (k - 0.8) * 1.1 + r() * 0.5, b = roof ? 0.1 + r() * 0.4 : 0.9 + r() * 0.8, p = x + dx * a + nx * (roof ? 0.30 : b), t = z + dz * a + nz * (roof ? 0.30 : b), when = pick([DAY, MORNING, ALL, 6], r); if (roof && k < 2) person(low(), p - nx * 0.12, t - nz * 0.12, facing(-nx, -nz), r, { h: 0.18, when, shop: 90 }); else { const P = x - dx * (a + 1.4) + nx * (roof ? -0.3 : 0.6), Q = z - dz * (a + 1.4) + nz * (roof ? -0.3 : 0.6); if (fits(P, Q, 1, 0, 0.25, 0.25)) { person(up(), P, Q, facing(-nx + (r() - 0.5), -nz + (r() - 0.5)), r, { when }); shut(P, Q); } } }
      if (roof) shut(x, z, dx, dz, 2.1, 0.7);
    }
    for (const [n, x, z, h, long, wait] of T.stops || []) {      // (h: the way the bus goes, the roadway on its left hand; long: a roof of that length along the kerb, with a bench; 0: a post alone)
      const dx = Math.sin(h), dz = -Math.cos(h), nx = -dz, nz = dx, r = dice(x + ox, z + oz, 5), low = bag(['s_phone', 's_old', 's_tea'], r), up = bag(['t_wait', 't_call', 't_arms', 't_hip'], r); put(n, x, z, 0.13, h, long ? { shop: 90 } : {}); lie(3, x, z, 0.142, h, long ? 2.2 : 0.5, long ? long + 0.8 : 0.5, 0.45); shut(x, z, dx, dz, long / 2, long ? 0.7 : 0);
      for (let k = 0; k < wait; k++) { const when = pick([DAY, MORNING, ALL, 6], r), a = (long ? long * 0.7 : 4) * ((k + 0.5) / wait - 0.5) + (r() - 0.5) * 0.7; if (long && k % 2 === 0) { person(low(), x + dx * a + nx * 0.18, z + dz * a + nz * 0.18, facing(-nx, -nz), r, { h: 0.18, when, shop: 90 }); continue; } const b = long ? -1.05 - r() * 0.4 : 0.7 + r() * 0.9, X = x + dx * (a + (long ? 0 : 1.2)) + nx * b, Z = z + dz * (a + (long ? 0 : 1.2)) + nz * b; if (fits(X, Z, 1, 0, 0.25, 0.25)) { person(up(), X, Z, facing(-nx + (r() - 0.5), -nz + (r() - 0.5)), r, { when }); shut(X, Z); } }
    }
    // (what divides the roadways of a street whose ground was measured: [0 rail, 1 hedge, 2 low shrubs, 3 kerbstones in red and white, 4 a bed of red leaves, 5 a transformer between its two poles, 6 a rim of hedge a foot high, 7 a bed of green with red flowers, 8 a hedge of yellow leaves clipped square, x, z, x, z])
    for (const [k, x0, z0, x1, z1] of T.rails || []) { const l = Math.hypot(x1 - x0, z1 - z0), h = facing(x1 - x0, z1 - z0), rep = Math.max(1, Math.round(l / 2)), x = (x0 + x1) / 2, z = (z0 + z1) / 2; if (k === 5) put('trans', x, z, 0.13, h - Math.PI / 2, { along: l / 2.6 }); else if (k === 3 || k === 9) put('kerb2', x, z, k === 9 ? -0.10 : 0, h - Math.PI / 2, { along: l / 2 / rep, rep }); else if (k === 2 || k === 4 || k === 7) for (let i = 0; i < rep; i++) { const e = (i + 0.5) / rep, X = x0 + (x1 - x0) * e, Z = z0 + (z1 - z0) * e, r = dice(X + ox, Z + oz, 12); put(k === 7 ? 'bedg' : k === 4 ? 'bed' : 'shrub' + (1 + Math.floor(r() * 3)), X, Z, k === 2 ? 0.10 : 0, h - Math.PI / 2 + (r() < 0.5 ? Math.PI : 0), { along: l / 2 / rep * (0.96 + 0.1 * r()), size: 0.86 + 0.34 * r() }); } else { const s = k === 6 ? 0.45 : 1, n = Math.max(1, Math.round(l / 2 / s)); put(k === 8 ? 'hedgey' : k ? 'hedge' : 'rail', x, z, k === 8 ? 0.12 : k ? 0.05 : 0.02, h - Math.PI / 2, { size: s, along: l / 2 / s / n, rep: n }); } if (k !== 3 && k !== 6) shut(x, z, Math.sin(h), -Math.cos(h), l / 2, k ? 0.62 : 0.05); }
    // (what was seen to stand at its spot: a shape of the kit and which way it looks; and a corner's post with its streets' names, where the map had others)
    for (const [n, x, z, a, size] of T.things || []) { put(n, x, z, 0.13, a, { size }); shut(x, z); }
    for (const [x, z, ...L] of T.posts || []) { put('post', x, z, 0.13, 0); lie(3, x, z, 0.142, 0, 0.4, 0.4, 0.5); shut(x, z); for (const [n, a] of L) { const h = a * Math.PI / 180; if (!names.includes(n)) names.push(n); plate(0, x + Math.sin(h) * 0.42, z - Math.cos(h) * 0.42, 2.42, h - Math.PI / 2, 0.75, 0.40, names.indexOf(n)); } }
    /** a lake's railing stands at the water. Where its line in the map lies on what is roadway now (the path along the shore was given its breadth: data/city/make/kerbside.py), it goes over to the water's edge: how far, and to which side; null: there is no water near */
    const ashoreOf = (x, z, ux, uz) => { let best = null; for (const d of [1, -1]) for (let s = 0.25; s < 9; s += 0.25) if ([0, 0.5, 1, 1.5].every(e => !net(x - uz * d * (s + e), z + ux * d * (s + e)))) { if (!best || s < best[0]) best = [s, d]; break; } return best && [(best[0] - 0.35) * best[1]]; };
    /** what grows in a line on a strip ends where the strip ends: [how much shorter at its beginning, at its end] */
    const rooted = (x, z, ux, uz, l, size) => { const out = s => [-0.42, 0, 0.42].some(b => net(x + ux * s - uz * b * size, z + uz * s + ux * b * size) === 1); if (out(0)) return [0, 0]; let a = 0, b = 0; while (a < l / 2 && out(-l / 2 + a + 0.1)) a += 0.25; while (b < l / 2 && out(l / 2 - b - 0.1)) b += 0.25; return [a, b]; };
    /* A railing between two carriageways stands on their divider. Where there is none it stands on the asphalt itself, as the steel ones do that were set down in the middle of a street, but only in a row of eight metres and more:
       a stump that comes out beyond a divider's end, or a piece by itself in the middle of a road, is left out. By a piece's number: [what it stands on (1 a divider, 0 the asphalt, -1 it does not stand), from, to], metres from its middle */
    const ROW = 8, rows = new Map(); { const U = []; for (let i = oM; i < oM + nM; i++) { if (D.Mk[i]) continue; const x = D.M[2 * i] * U5, z = D.M[2 * i + 1] * U5, l = D.Ml[i] / 10, h = D.Mh[i] * TAU / 65536, ux = Math.sin(h), uz = -Math.cos(h), n = Math.max(1, Math.round(l / 2)); let was = null;
        for (let k = 0; k < n; k++) { const s = (k + 0.5) * l / n - l / 2, X = x + ux * s, Z = z + uz * s; let on = 0, a = null, e = 0; for (let q = -3.5; q < 4; q++) if ([-0.25, 0, 0.25].some(b => net(X + ux * q * l / n / 8 - uz * b, Z + uz * q * l / n / 8 + ux * b) !== 1)) { on++; if (a === null) a = q; e = q; } const u = { i, X, Z, s, half: l / n / 2, a: a > -2.5 ? s + (a - 0.5) * l / n / 8 : s - l / n / 2, b: e < 2.5 ? s + (e + 0.5) * l / n / 8 : s + l / n / 2, road: X < 0.5 || Z < 0.5 || X > TS - 0.5 || Z > TS - 0.5 ? !!(was && was.road) : on < 5, row: 0 }; U.push(was = u); } }
      const R = U.filter(u => u.road); for (const u of R) { if (u.row) continue; const g = [u]; u.row = -1; let long = 0, edge = false; for (let k = 0; k < g.length; k++) { long += 2 * g[k].half; if (Math.min(g[k].X, g[k].Z) < 2.5 || Math.max(g[k].X, g[k].Z) > TS - 2.5) edge = true; for (const o of R) if (!o.row && Math.hypot(o.X - g[k].X, o.Z - g[k].Z) < 3.2) { o.row = -1; g.push(o); } } for (const o of g) o.row = edge ? ROW : long; }
      for (const u of U) { const on = u.road ? (u.row >= ROW - 0.1 ? 0 : -1) : 1, L = rows.get(u.i) || (rows.set(u.i, []), rows.get(u.i)), e = L[L.length - 1]; const from = on === 1 ? u.a : u.s - u.half, to = on === 1 ? u.b : u.s + u.half; if (e && e[0] === on) e[2] = to; else L.push([on, from, to]); } }
    let next = 9;                                                                      // (along a lake: how far on to the next bench)
    for (let i = oM; i < oM + nM; i++) { const k = D.Mk[i], at_ = k === 1 ? planted(D.M[2 * i] * U5, D.M[2 * i + 1] * U5) : [D.M[2 * i] * U5, D.M[2 * i + 1] * U5]; if (!at_) continue; let [x, z] = at_, l = D.Ml[i] / 10, size = 1; const h = D.Mh[i] * TAU / 65536, ux = Math.sin(h), uz = -Math.cos(h), told = T.told && k !== 2 && about(x, z).some(c => T.told.has(c[5]) && off(c, x, z) < c[7] + 8), own = ((C.rules && C.rules.divided) || []).find(q => x + ox > q.box[0] && z + oz > q.box[1] && x + ox < q.box[2] && z + oz < q.box[3]); if (told || within(T.quiet, x, z)) continue;
      if (k === 2 && [0, 0.45, -0.45].some(e => net(x + ux * l * e, z + uz * l * e) === 1)) { const to = ashoreOf(x, z, ux, uz); if (!to) { next -= l; continue; } x -= uz * to[0]; z += ux * to[0]; if ([0, 0.45, -0.45].some(e => net(x + ux * l * e, z + uz * l * e) === 1)) { next -= l; continue; } }
      if (k === 1) { const over = (f, b) => net(x + ux * l * f - uz * b, z + uz * l * f + ux * b) === 1, by = b => [-0.47, -0.24, 0, 0.24, 0.47].reduce((n, f) => n + over(f, b), 0);
        for (const e of [1, -1]) for (let q = 0; q < 6; q++) { if (by(0.45 * e) < 2) break; if (by(-0.75 * e)) { size = by(0.25 * e) && by(-0.25 * e) ? 0 : 0.7; break; } x += uz * 0.25 * e; z -= ux * 0.25 * e; } if (!size) continue;      // (one that would lean over a kerb stands in from it; a low one where the strip is no broader than that; none on a mere kerb)
        const [a, b] = own && own.less ? own.less : rooted(x, z, ux, uz, l, size); if (a || b) { x += ux * (a - b) / 2; z += uz * (a - b) / 2; l -= a + b; if (l < 0.6) continue; } }
      if (k === 0) { const past = (s, d) => [-0.25, 0, 0.25].every(e => net(x + ux * (s + 0.6 * d) - uz * e, z + uz * (s + 0.6 * d) + ux * e) === 1); for (let [on, a, b] of rows.get(i) || []) { if (on < 0) continue; if (on) { if (past(a, -1)) a += 0.5; if (past(b, 1)) b -= 0.5; if (own && own.less) { a = Math.max(a, own.less[0] - l / 2); b = Math.min(b, l / 2 - own.less[1]); } if (b - a < 0.8) continue; }      // (it ends half a metre before its divider does)
        const m = (a + b) / 2, n = Math.max(1, Math.round((b - a) / 2)), X = x + ux * m, Z = z + uz * m; put(own && own.as ? own.as : 'rail', X, Z, on ? 0.16 : 0.02, h - Math.PI / 2, { along: (b - a) / 2 / n, rep: n }); shut(X, Z, ux, uz, (b - a) / 2, 0.05); } continue; }
      const rep = Math.max(1, Math.round(l / 2)); put(own && own.as ? own.as : k === 1 ? 'hedge' : 'fence', x, z, k === 2 ? 0.15 : 0.16, h - Math.PI / 2, { along: l / 2 / rep / size, rep, size }); shut(x, z, ux, uz, l / 2, k === 1 ? 0.62 : 0.05);                                    // (nobody comes nearer to a hedge than an arm's length)
      if (k !== 2) continue; const dry = (a, b) => net(a, b) > 0, on = dry(x - uz * 2.2, z + ux * 2.2) ? 1 : -1, nx = -uz * on, nz = ux * on;
      for (; next < l; next += 26) {      // one sits facing the water, a bin beside every other bench
        const r = dice(x + ox, z + oz, 11), a = next - l / 2, at = (p, q) => [x + ux * (a + p) + nx * q, z + uz * (a + p) + nz * q], [X, Z] = at(0, 1.2), look = facing(-nx, -nz), who = bag(['s_back', 's_phone', 's_tea', 's_old'], r); next += r() * 12; if (over(...at(0, 2.45), ux, uz, 0.9, 0.7, (p, q) => !dry(p, q)) || over(X, Z, ux, uz, 0.75, 0.4, (p, q) => net(p, q) === 1) || about(X, Z).some(c => off(c, X, Z) < ((c[8] & 3) === 3 ? 1 : c[7] + 0.6)) || !clear(X, Z, 1.3)) continue;
        const y = RISE[net(...at(0, 1.9))]; put('bench', X, Z, y, look); lie(3, X, Z, y + 0.012, look, 1.7, 1, 0.5); for (const p of [-0.32, 0.34]) if (r() < 0.4) person(who(), ...at(p, 1.2), look + (r() - 0.5) * 0.3, r, { h: 0.16, y, when: pick([ALL, 6, NIGHT, MORNING, 6], r) }); shut(X, Z, ux, uz, 0.75, 0.4); if (r() < 0.5 && dry(...at(1.5, 2.2)) && !over(...at(1.5, 1), ux, uz, 0.35, 0.35, (p, q) => net(p, q) === 1)) { const [p, q] = at(1.5, 1); put('bin', p, q, y, look + Math.PI); lie(3, p, q, y + 0.012, 0, 0.9, 0.9, 0.5); shut(p, q, ux, uz, 0.3, 0.3); }
      } next -= l; }

    /* the trees: earth in a kerb where they stand on a walk, lime on the trunk where that street has it */
    const t = T.items.trees, limed = T.limed = new Uint8Array(t.length / 8), year = +String(C.day || '').slice(0, 4) || 2013, white = new Set(T.limes || []), flats = new Set(T.flats || []), washed = new Set(T.plains || []), pits = (C.rules && C.rules.pits) || {}, plain = new Set((C.rules && C.rules.unlimed) || []);
    for (let i = 0; i < t.length; i += 8) {
      const x = t[i], z = t[i + 1], k = t[i + 2] & 31; if (white.size && white.has(Math.round(x * 100) + '_' + Math.round(z * 100))) limed[i / 8] = 2;      // (written down with the tree: white and nothing more, as his pictures have it)
      if ((net(x + 1.3, z) === 2) + (net(x - 1.3, z) === 2) + (net(x, z + 1.3) === 2) + (net(x, z - 1.3) === 2) < 2) continue; let g = null, d = 9; for (const c of about(x, z)) { if (x < c[9] || z < c[10] || x > c[11] || z > c[12]) continue; const q = off(c, x, z) - c[7]; if (q < d) { d = q; g = c; } } if (!g || (g[8] & 3) === 3) continue;
      const strip = g[8] & 4 && side(g, x, z) < 0 && segs.some(c => c[5] !== g[5] && c[8] & 4 && T.ways[c[5]][2] === T.ways[g[5]][2] && off(c, x, z) < 34 && side(c, x, z) < 0 && c[2] * g[2] + c[3] * g[3] < 0), name = T.ways[g[5]][2]; if (!plain.has(name) && !washed.has(Math.round(x * 100) + '_' + Math.round(z * 100)) && k !== 7 && k !== 9 && (k < 12 || k === 20) && (T.told && T.told.has(g[5]) ? dice(x + ox, z + oz, 13)() < (k === 0 || k === 20 ? 0.85 : 0.38) : seed(name + 'v') < (k < 2 || k === 6 ? 0.55 : 0.3))) limed[i / 8] = limed[i / 8] || 1;      // (the page's trees wear it: things.js. Along a street read off pictures some have it, the old khayas nearly all; one that is written down as white until some year has none after it)
      if (flats.size && flats.has(Math.round(x * 100) + '_' + Math.round(z * 100))) continue;      // (`nopit`: it comes up between the blocks with nothing round it)
      const own = pits[name], room = own && !over(x, z, g[2], g[3], own[1], own[2] || own[1], (p, q) => net(p, q) === 1); if (room) { put(own[3] && year <= own[3].to ? own[3].as : own[0], x, z, 0.13, Math.atan2(g[2], -g[3]) - Math.PI / 2, {}); continue; }      // (pits: what a tree of that street stands in, where it was seen: its shape, half its length along the street, half its depth; and { to, as }: until the end of that year another one)
      if (strip) continue; const want = k === 0 || k === 11 || k === 20 ? 1.65 : k === 1 || k === 4 || k === 6 ? 1.2 : 0.86, half = [1.65, 1.2, 0.86, 0.7].find(s => s <= want && !over(x, z, g[2], g[3], s / 2, s / 2, (p, q) => net(p, q) === 1)); if (half) put('pit', x, z, 0.13, Math.atan2(g[3], g[2]), { size: half });
    }
    const po = T.items.poles; for (let i = 0; i < po.length; i += 8) if ((po[i + 2] === 0 || po[i + 2] === 5) && dice(po[i] + ox, po[i + 1] + oz, 6)() < 0.10) put('horns', po[i], po[i + 1], 0, po[i + 3]);

    /* the ground floors as the Worker chose them, each with the way it looks on: x, z its left end as one stands before it, D the walk's depth there */
    const G = T.far.geometry, at = G.getAttribute('at').array, col = G.getAttribute('col').array, nor = G.getAttribute('nor').array, F = [];
    for (let v = 0; v < at.length / 4 - 3; v += 4) {
      if (at[4 * v + 1] || at[4 * v + 5]) continue; const m = col[4 * v + 3], kind = KIND[m], top = at[4 * v + 9] / 50; if (!kind || top < 1.5 || (kind === 'plain' && top > 2.5)) continue; const x = at[4 * v] / 50, z = at[4 * v + 2] / 50, dx = at[4 * v + 4] / 50 - x, dz = at[4 * v + 6] / 50 - z, w = Math.hypot(dx, dz); if (w < 1.2) continue;
      const ux = dx / w, uz = dz / w, nx = -uz, nz = ux, cx = x + dx / 2, cz = z + dz / 2; if (nor[4 * v] * nx + nor[4 * v + 2] * nz < 0) continue; let g = null, d = 11; for (const c of about(cx, cz)) { if (cx < c[9] || cz < c[10] || cx > c[11] || cz > c[12]) continue; const k = clamp((cx - c[0]) * c[2] + (cz - c[1]) * c[3], 0, c[4]), ex = c[0] + c[2] * k - cx, ez = c[1] + c[3] * k - cz, l = Math.hypot(ex, ez), q = l - c[7]; if (q < d && ex * nx + ez * nz > 0.8 * l) { d = q; g = c; } } if (!g) continue;
      F.push({ x, z, ux, uz, nx, nz, w, m, kind, top, g, D: d, tone: col[4 * v] << 16 | col[4 * v + 1] << 8 | col[4 * v + 2], out: (meta.fronts[mods[m].n] || { out: 0 }).out });
    }
    /* the houses' numbers: each step of the street's own line of numbers falls on one front; a front between two takes the last with a letter, now and then */
    const first = []; { let k = oK; for (let w = 0; w < T.ways.length; w++) for (const e of [0, 1]) { const c = w < rec.n[8] ? D.Nc[2 * (oW + w) + e] : 0; first.push([k, c & 15, c >> 4]); k += c & 15; } }
    const taken = new Set(); let last = null;
    for (const e of F) {
      if (e.kind === 'wall' || e.kind === 'plain') continue; const same = last && last.m === e.m && last.tone === e.tone && Math.hypot(last.x + last.ux * last.w - e.x, last.z + last.uz * last.w - e.z) < 0.3; last = e; if (same && (e.kind === 'state' || e.kind === 'shut')) continue;
      const g = e.g, sd = side(g, e.x + e.nx, e.z + e.nz), [k0, n, odd] = first[2 * g[5] + (sd > 0 ? 1 : 0)]; if (!n) continue; const len = long[g[5]], num = (x, z) => { const s = clamp((g[6] + (x - g[0]) * g[2] + (z - g[1]) * g[3]) / len, 0, 1) * 255; let k = k0; while (k < k0 + n - 2 && D.Nt[k + 1] < s) k++; const a = D.Nt[k], b = D.Nt[k + 1]; return D.Nv[k] + (D.Nv[k + 1] - D.Nv[k]) * clamp((s - a) / Math.max(1, b - a), 0, 1); };
      const a = num(e.x, e.z), b = num(e.x + e.ux * e.w, e.z + e.uz * e.w), lo = Math.min(a, b), hi = Math.max(a, b), r = dice(e.x + ox, e.z + oz, 7); let v = Math.floor(lo) + 1; if ((v & 1) !== odd) v++; let code = 0, count = 0, letter = -1; if (v > hi) { v -= 2; if (v < 1 || r() < 0.45 || hi - lo < 1e-3) continue; letter = 0; } while (taken.has(g[5] * 2 + (sd > 0) + ':' + v + ':' + letter) && letter < 3) letter++; if (letter > 2) continue; taken.add(g[5] * 2 + (sd > 0) + ':' + v + ':' + letter);
      const t = String(v); for (const c of t) code |= +c << 4 * count++; if (letter >= 0) code |= 10 + letter << 4 * count++; const no = (meta.fronts[mods[e.m].n] || {}).no || [0.16, 1.7, 0.05], md = mods[e.m], X = no[0] * e.w / md.w, n_ = no[2] + 0.016; plate(1, e.x + e.ux * X + e.nx * n_, e.z + e.uz * X + e.nz * n_, no[1] * e.top / md.h, Math.atan2(e.uz, e.ux), count < 3 ? 0.20 : count < 4 ? 0.23 : 0.26, 0.15, code, count);
    }

    /* the pavement's own life, front by front */
    const seat = (x, z, a, r, q, tone) => { const turn = (r() - 0.5) * 0.5, c = tone || paint('stool', r); if ([[0.34, 0], [-0.34, 0], [0, 0.34], [0, -0.34]].some(([p, u]) => net(x + p, z + u) === 1)) return false; put('stool', x, z, 0.13, a + turn, { ...q, tint: c << 16 }); lie(3, x, z, 0.141, 0, 0.5, 0.5, 0.45, 0, q.when); return true; };      // (no: it would stand on the roadway)
    for (const e of F) {
      const r = dice(e.x + ox, e.z + oz, 8), { ux, uz, nx, nz, w, D: deep, kind, out } = e, P = (a, b) => [e.x + ux * a + nx * b, e.z + uz * a + nz * b], street = (e.g[8] & 3) < 3, wide = (e.g[8] & 3) < 2, along = facing(ux, uz), outward = facing(nx, nz), mid = w / 2; if (mods[e.m].n[0] === 'k') { if (r() < 0.6) continue; }
      /** would one still get by: at both ends and in the middle of a stretch, a metre and more of the walk's depth is free beside b0 … b1 */
      const passes = (a0, a1, b0, b1) => { for (const a of [a0, (a0 + a1) / 2, a1]) { let run = 0, most = 0; for (let b = 0.2; b < deep; b += 0.25) { if ((b > b0 - 0.12 && b < b1 + 0.12) || net(e.x + ux * a + nx * b, e.z + uz * a + nz * b) !== 2) run = 0; else if ((run += 0.25) > most) most = run; } if (most < 1.2) return false; } return true; }, room = (a0, a1, b0, b1) => { const [x, z] = P((a0 + a1) / 2, (b0 + b1) / 2); return fits(x, z, ux, uz, (a1 - a0) / 2, (b1 - b0) / 2) && passes(a0, a1, b0, b1) && !splits(x, z, ux, uz, (a1 - a0) / 2, (b1 - b0) / 2); }, close = (a0, a1, b0, b1) => { const [x, z] = P((a0 + a1) / 2, (b0 + b1) / 2); shut(x, z, ux, uz, (a1 - a0) / 2, (b1 - b0) / 2); };
      const level = a => { for (const b of [0.6, 0.85, 1.1]) { const v = net(...P(a, b)); if (v) return RISE[v]; } return RISE[0]; }; let pots = 0; const beside = a => { let run = 0; for (let b = 0.55; b < 3.2; b += 0.15) { if (net(e.x + ux * a + nx * b, e.z + uz * a + nz * b)) run += 0.15; else if (run > 0 || b > 1) break; } return run; };                                    // (how high the ground lies before the wall; how much of an alley is free beyond what stands at its wall: a metre, though the house across has its pots out too)
      if (kind === 'door' || kind === 'shut' || kind === 'gate' || kind === 'state') {      // pots beside the door, herbs in a box
        if (r() < (kind === 'door' ? 0.42 : 0.14) && (street ? deep > 1.2 : !about(...P(mid, 0.3)).some(c => (c[8] & 3) !== 3 && off(c, ...P(mid, 0.3)) < c[7] + w / 2))) { const n = 1 + Math.floor(r() * 3), left = r() < 0.5; for (let i = 0; i < n; i++) { const a = left ? 0.28 + i * 0.46 : w - 0.28 - i * 0.46, [x, z] = P(a, 0.27 + r() * 0.06 + (kind === 'gate' ? 0.1 : 0)), what = pick(['pot1', 'pot2', 'pot3', 'herbs', 'pot1'], r); const y = level(a); if (a > 0 && a < w && clear(x, z, 0.4) && (street ? y === RISE[2] : beside(a) >= 1.75)) { pots++; put(what, x, z, y, outward + (r() - 0.5) * 0.4, { size: 0.8 + r() * 0.35 }); lie(3, x, z, y + 0.012, 0, 0.7, 0.7, 0.5); } } }
      }
      if (!street || deep < 1.3) continue;
      if (kind === 'food' && deep > 2.3) {                                                  // low tables before a food shop
        const b0 = Math.max(0.55, out + 0.45), when = pick([ALL, ALL, 5, MORNING, 6], r), tone = paint('stool', r); const who = bag(['s_eat', 's_tea', 's_eat', 's_phone', 's_old'], r); let a = 0.15; while (a + 1.7 <= w + 0.2) { if (room(a, a + 1.6, b0, b0 + 0.6)) { const [x, z] = P(a + 0.8, b0 + 0.3), q = { when, shop: 60 }; put('ptable', x, z, 0.13, outward + (r() < 0.5 ? Math.PI : 0), q); lie(3, x, z, 0.142, along, 1, 1, 0.5, 0, when); for (const [da, db] of [[-0.56, 0], [0.56, 0], [0, 0.50]]) { const X = x + ux * da + nx * db, Z = z + uz * da + nz * db, h = facing(x - X, z - Z); if (r() < 0.86) { const on = seat(X, Z, h, r, q, tone); if (r() < 0.45 && on) person(who(), X - Math.sin(h) * 0.02, Z + Math.cos(h) * 0.02, h, r, q); } } close(a, a + 1.6, b0, b0 + 0.75); } a += 1.85; }
      } else if (kind === 'cafe' && deep > 2.4 && r() < 0.8) {                              // a row of low seats that looks at the street
        const who = bag(['s_back', 's_phone', 's_tea', 's_old'], r), b0 = Math.max(0.6, out + 0.12), tone = paint('stool', r), when = pick([ALL, DAY, 6], r); for (let a = 0.5; a < w - 0.3; a += 0.82) { if (!room(a - 0.3, a + 0.3, b0, b0 + 0.75)) continue; const [x, z] = P(a, b0 + 0.12), q = { when, shop: 50 }; const on = seat(x, z, outward, r, q, tone); if (r() < 0.62 && on) person(who(), x, z, outward + (r() - 0.5) * 0.5, r, q); if (r() < 0.5) { const [X, Z] = P(a + 0.38, b0 + 0.55); seat(X, Z, outward, r, q, tone); } close(a - 0.3, a + 0.3, b0, b0 + 0.6); }
      }
      const kerb = deep - 0.55, tree = !fits(...P(mid, kerb), ux, uz, 0.2, 0.2); let p = r();
      // a tea stall: by the kerb, under a tree if there is one, or against a wall where no shop opens
      if (p < (kind === 'wall' || kind === 'plain' || kind === 'shut' ? 0.085 : 0.045) && deep > 2.5) {
        const wall = (kind === 'wall' || kind === 'plain' || kind === 'shut') && r() < 0.5, full = deep > 4.8, b = wall ? 0.85 : kerb - (full ? 0.75 : 0.35), dp = full ? 1.05 : 0.45, V = r() < 0.5 ? 1 : -1;
        for (const a of [mid, mid + 1.1, mid - 1.1]) if (room(a - 1.25, a + 1.25, b - dp, b + dp)) {
          const when = pick([ALL, ALL, DAY, 6], r), shade = r() < 0.75, q = { when, dim: shade ? 0.72 : 1, shop: 0 }, [x, z] = P(a - V * 0.45, b), S = (v, s) => [x + ux * V * v + nx * s, z + uz * V * v + nz * s], look = facing(ux * V, uz * V), tone = paint('stool', r), lamp = shade && when & NIGHT ? 46 : 0, who = bag(['s_tea', 's_back', 's_phone', 's_old'], r); q.shop = lamp; put('tea', x, z, 0.13, look, q); lie(3, x, z, 0.142, look, 1.1, 0.9, 0.55, 0, when); const [sx, sz] = S(-0.60, 0.05); seat(sx, sz, look, r, q, tone); person(r() < 0.75 ? 's_seller' : 's_old', sx, sz, look, r, q);
          if (shade) { const [X, Z] = S(-0.32, -0.34 * (wall ? -1 : 1)); put('parasol', X, Z, 0.13, r() * 3, { when, tint: paint('parasol', r) << 16, shop: lamp }); const [ax, ay, az] = C.suns[0], h = Math.hypot(ax, az), l = 2.3 * h / ay; lie(5, X - ax / h * l, Z - az / h * l, 0.145, facing(-ax, -az), 2.4, 2.5, 1, 0, MORNING & when); lie(3, X, Z, 0.140, 0, 3, 3, 0.28, 0, when); if (lamp) { put('bulb', X, Z, 0.30, 0, { when: NIGHT }); lie(7, X, Z, 0.146, 0, 5.4, 5.4, 1, 0, NIGHT); } }
          for (const [v, s] of full ? [[0.74, -0.38], [0.86, 0.26], [0.30, 0.86], [0.26, -0.84], [1.36, 0.02], [1.25, -0.72]] : [[0.72, -0.28], [0.84, 0.30], [1.38, -0.1], [1.45, 0.32]]) { if (r() < 0.2) continue; const [X, Z] = S(v, s), h = facing(x - X, z - Z) + (r() - 0.5) * 0.7; const on = seat(X, Z, h, r, q, tone); if (r() < 0.55 && on) person(who(), X, Z, h, r, q); }
          close(a - 1.25, a + 1.25, b - dp, b + dp); break;
        }
      } else if (p < 0.105 && deep > 2.7 && (kind === 'wall' || kind === 'plain') && room(mid - 0.7, mid + 0.7, 0.6, 1.7)) {      // a barber under the open sky, his mirror on the wall
        const [x, z] = P(mid, 1.06), look = facing(-nx, -nz); put('barber', x, z, 0.13, look, { when: DAY }); lie(3, x, z, 0.142, 0, 1, 1, 0.5, 0, DAY); person('s_old', x, z, look, r, { h: 0.24, when: DAY }); const [X, Z] = P(mid + 0.62, 1.5); person('t_hip', X, Z, facing(x - X, z - Z), r, { when: DAY }); close(mid - 0.7, mid + 0.8, 0.5, 1.7);
      } else if (p < 0.116 && deep > 3 && !tree && room(mid - 1.4, mid + 0.8, kerb - 0.55, kerb + 0.3)) {                       // sugar cane, pressed as one waits
        const [x, z] = P(mid, kerb - 0.1); put('sugar', x, z, 0.13, facing(-nx, -nz), { tint: paint('stool', r) << 16 }); lie(3, x, z, 0.142, along, 1.4, 1, 0.55); const [X, Z] = P(mid - 0.95, kerb - 0.1); person('t_call', X, Z, along, r, { when: DAY }); close(mid - 1.4, mid + 0.8, kerb - 0.55, kerb + 0.3);
      } else if (p < 0.128 && wide && deep > 2.6 && !tree && room(mid - 1.1, mid + 1.6, kerb - 0.4, kerb + 0.3)) {              // tyres mended
        const [x, z] = P(mid, kerb - 0.05); put('pump', x, z, 0.13, facing(-nx, -nz), { when: DAY }); const [X, Z] = P(mid + 1.2, kerb - 0.05); seat(X, Z, facing(-nx, -nz), r, { when: DAY }); person(pick(['s_back', 's_phone', 's_old'], r), X, Z, facing(-ux - nx, -uz - nz), r, { when: DAY }); close(mid - 1.1, mid + 1.6, kerb - 0.4, kerb + 0.3);
      } else if (p < 0.140 && deep > 2.6 && !tree && room(mid - 1.2, mid + 1.5, kerb - 0.45, kerb + 0.3)) {                     // flowers on a bicycle
        const when = r() < 0.6 ? MORNING : DAY, [x, z] = P(mid, kerb); put('bike', x, z, 0.13, along, { when }); lie(3, x, z, 0.142, along, 0.6, 1.8, 0.4, 0, when); const [X, Z] = P(mid + 0.1, kerb - 0.62); seat(X, Z, facing(-nx, -nz), r, { when }); person('s_seller', X, Z, facing(-nx, -nz), r, { when }); close(mid - 1.2, mid + 1.5, kerb - 0.75, kerb + 0.3);
      } else if (p < 0.168 && kind !== 'food' && kind !== 'cafe' && kind !== 'shop' && deep > 1.6 && !pots) { const a = r() < 0.5 ? 0.5 : w - 0.5, [x, z] = P(a, 0.36), n = r() < 0.6 ? 'cab1' : 'cab2'; if (level(a) !== RISE[2] || !clear(x, z, 0.7) || !passes(a - 0.4, a + 0.4, 0, 0.55) || splits(x, z, ux, uz, 0.4, 0.2)) continue; put(n, x, z, 0.13, outward); lie(3, x, z, 0.142, along, 0.8, 1.2, 0.5); shut(x, z, ux, uz, 0.4, 0.2); }
      else if (p < 0.180 && deep > 2 && !tree && room(mid - 0.4, mid + 0.4, kerb - 0.3, kerb + 0.3)) { const [x, z] = P(mid, kerb); put('bin', x, z, 0.13, facing(-nx, -nz)); lie(3, x, z, 0.142, 0, 0.9, 0.9, 0.5); shut(x, z, ux, uz, 0.3, 0.3); }
      else if (p < 0.198 && deep > 2.3 && !tree && room(mid - 1.1, mid + 1.1, kerb - 0.8, kerb + 0.3)) { const [x, z] = P(mid, kerb - 0.55); put('cart', x, z, 0.13, along + (r() < 0.5 ? Math.PI : 0), { when: NIGHT }); lie(3, x, z, 0.142, along, 1.3, 2.1, 0.55, 0, NIGHT); }
      else if (p < 0.27 && (kind === 'shop' || kind === 'door' || kind === 'food') && deep > 2) {                                // somebody at a door, two who talk
        const b = Math.max(out, 0.35) + 0.5, a = 0.6 + r() * (w - 1.2), two = r() < 0.4 && a > 1.3, when = pick([ALL, DAY, 6, MORNING, 2], r); if (room(a - (two ? 0.95 : 0.25), a + 0.25, b - 0.25, b + 0.25)) { const [x, z] = P(a, b); person(pick(['t_arms', 't_hip', 't_call', 't_arms'], r), x, z, two ? facing(-ux + nx * 0.3, -uz + nz * 0.3) : outward + (r() - 0.5) * 1.6, r, { when }); if (two) { const [X, Z] = P(a - 0.78, b + 0.12); person(pick(['t_call', 't_hip', 't_wait'], r), X, Z, facing(ux + nx * 0.2, uz + nz * 0.2), r, { when }); } close(a - (two ? 0.95 : 0.25), a + 0.25, b - 0.25, b + 0.25); } }
    }
    /* what is let into the ground: covers in the roadway, gratings by the kerb, slabs in the walk */
    for (const [ax, az, dx, dz, l, w, , hw, kd] of segs) { if ((kd & 3) === 3) continue; for (let a = 9 + dice(ax + ox, az + oz, 9)() * 22; a < l - 4; a += 31) { const r = dice(ax + dx * a + ox, az + dz * a + oz, 10), h = facing(dx, dz), X = ax + dx * a, Z = az + dz * a, at = (b, e = 0) => [X - dz * b + dx * e, Z + dx * b + dz * e]; let [x, z] = at((r() - 0.5) * hw); if (net(x, z) === 1) lie(2, x, z, 0.014, r() * 6, 0.76, 0.76, 0.95, 0); for (const g of kd & 4 ? [1] : [-1, 1]) { [x, z] = at(g * (hw - 0.32), 4); if (net(x, z) === 1 && net(...at(g * (hw + 0.4), 4)) === 2) lie(2, x, z, 0.014, h, 0.40, 0.80, 0.95, 1); [x, z] = at(g * (hw + 1.0), 11); if (r() < 0.6 && fits(x, z, dx, dz, 0.5, 0.5)) lie(2, x, z, 0.137, h, 0.86, 0.86, 0.8, 2); } } }
    /* those who stand about on the ground of a building of its own (city.js: invite), seated as low as a stool stands or on their feet; y: its floor there */
    his = true; for (const l of C.guests.values()) for (const [X, Z, y, a, name, when, wear, dim] of l) { const x = X - ox, z = Z - oz; if (x >= 0 && z >= 0 && x < TS && z < TS) person(name, x, z, a, dice(X, Z, 77), { y, when: when || DAY, wear, dim: dim ?? undefined }); }
    { const r = dice(ox + 7, oz + 3, 21); for (const [what, X, Z, a, y = 0, q = {}] of C.company(T)) { const x = X - ox, z = Z - oz; if (what === 'shade') lie(3, x, z, y + 0.008, a, q.w, q.l, q.k ?? 0.5, 0, q.when || ALL); else if (/^[stw]_/.test(what)) person(what, x, z, a, r, { ...q, h: y - 0.13 + (q.h || 0) }); else if (shapes[what]) put(what, x, z, y, a, q); } } his = false;                          // (and who and what a quarter has on its ground, rows [what, x, z, the way it looks, how high it stands, { when, … }]; `shade`: the dark under a thing)
    T.street = { n: s.length, s, f: Float32Array.from(f), u: Uint32Array.from(u), ff: Float32Array.from(ff), fu: Uint32Array.from(fu), pf: Float32Array.from(pf), pu: Uint32Array.from(pu), sat, segs, lanes: null, light: (x, z) => [lightAt(x, z), shopAt(x, z)] };
  }

  /* ── the lists filled anew: when he has moved a little, when the hour or a square has changed, when a name has been written ── */
  let was = [1e9, 1e9], hour = null, dirty = true;
  function some(L, at, n, x, z, y, a, size, along, light, tint, more, shop) { let i = L.n; if (i + n > L.max) { L.over++; return; } L.n += n; for (let q = 0; q < n; q++, i++) { const k = 4 * i; L.A[k] = x; L.A[k + 1] = z; L.A[k + 2] = y; L.A[k + 3] = a; L.S[2 * i] = size; L.S[2 * i + 1] = along; L.B[k] = (at + q * LOT * 3 | shop << 24) >>> 0; L.B[k + 1] = light; L.B[k + 2] = tint; L.B[k + 3] = more; } }
  function fill(x, z) {
    solid.n = cut.n = flat.n = plates.n = solid.over = cut.over = 0; const now = HOUR[C.hour] || 0, want = new Map();
    for (const [r0, r1] of [[-1, 784], [784, 1e9]]) for (const T of C.tiles.values()) {                                        // (first what stands within 28 m of him: where much stands, the lists fill up)
      const o = T.street; if (!o || Math.hypot(Math.max(T.i * TS - x, 0, x - (T.i + 1) * TS), Math.max(T.j * TS - z, 0, z - (T.j + 1) * TS)) > (r0 < 0 ? 28 : REACH)) continue; const { f, u, s, ff, fu, pf, pu } = o;
      for (let i = 0, k = 0; i < o.n; i++, k += 8) {
        if (!(f[k + 7] & now)) continue; const X = f[k], Z = f[k + 1], d = (X - x) ** 2 + (Z - z) ** 2, h = s[i]; if (d > h.far || d < r0 || d >= r1) continue; const near = d < h.near, e = h.sets[near ? 0 : 1], a = f[k + 3], rep = f[k + 6], q = 4 * i;
        const n = d < 3600 ? rep : 1, along = n > 1 ? f[k + 5] : f[k + 5] * rep;                                          // (what runs along a line: piece by piece near by, far off one piece drawn out)
        for (let c = 0; c < n; c++) { const m = (c - (n - 1) / 2) * 2 * along * f[k + 4], px = n > 1 ? X + Math.cos(a) * m : X, pz = n > 1 ? Z + Math.sin(a) * m : Z; if (e[1]) some(solid, e[0], e[1], px, pz, f[k + 2], a, f[k + 4], along, u[q], u[q + 1], u[q + 2], u[q + 3]); if (e[3]) some(cut, e[2], e[3], px, pz, f[k + 2], a, f[k + 4], along, u[q], u[q + 1], u[q + 2], u[q + 3]); }
      }
      for (let i = 0, k = 0; k < ff.length; i++, k += 7) { const kind = fu[3 * i] & 15, d = (ff[k] - x) ** 2 + (ff[k + 1] - z) ** 2; if (d < r0 || d >= r1 || !(ff[k + 6] & now) || d > (kind < 2 ? 32400 : kind === 2 ? 3600 : kind === 6 ? 62500 : 2116) || flat.n >= flat.max) continue; const n = flat.n++, q = 4 * n; flat.A[q] = ff[k]; flat.A[q + 1] = ff[k + 1]; flat.A[q + 2] = ff[k + 2]; flat.A[q + 3] = ff[k + 3]; flat.S[2 * n] = ff[k + 4]; flat.S[2 * n + 1] = ff[k + 5]; flat.B[q] = fu[3 * i]; flat.B[q + 1] = fu[3 * i + 1]; flat.B[q + 2] = fu[3 * i + 2]; }
      for (let i = 0, k = 0; k < pf.length; i++, k += 6) { const kind = pu[3 * i] & 15, d = (pf[k] - x) ** 2 + (pf[k + 1] - z) ** 2; if (d < r0 || d >= r1 || d > (kind === 1 ? 1156 : 12100) || plates.n >= plates.max) continue; const n = plates.n++, q = 4 * n; plates.A[q] = pf[k]; plates.A[q + 1] = pf[k + 1]; plates.A[q + 2] = pf[k + 2]; plates.A[q + 3] = pf[k + 3]; plates.S[2 * n] = pf[k + 4]; plates.S[2 * n + 1] = pf[k + 5]; plates.B[q] = pu[3 * i]; plates.B[q + 1] = pu[3 * i + 1]; let code = pu[3 * i + 2]; if (kind === 0) { if (d < (want.get(code) ?? 1e9)) want.set(code, d); code = layer.get(code) || 0; } plates.B[q + 2] = code; }
    }
    for (const L of [solid, cut, flat, plates]) L.show();
    const list = [...want].sort((a, b) => a[1] - b[1]).slice(0, LAYERS - 1).map(a => a[0]), on = new Set(list); wants = list.filter(n => !layer.has(n)); if (wants.length) for (let k = 1; k < LAYERS; k++) if (owner[k] !== null && !on.has(owner[k])) { layer.delete(owner[k]); owner[k] = null; }
  }

  /* ── those who walk ── */
  const STEPS = 60, round = (a, f) => { const n = a.length, x = (f % 1 + 1) % 1 * n, i = Math.floor(x), t = x - i, p = k => a[(i + k + n) % n]; return p(0) + 0.5 * t * (p(1) - p(-1) + t * (2 * p(-1) - 5 * p(0) + 4 * p(1) - p(2) + t * (3 * (p(0) - p(1)) + p(2) - p(-1)))); };      // (a smooth way through the values, round and round)
  const leg = (f, k) => [round(GAIT.hip, f) * k * RAD, (3 + round(GAIT.knee, f) * (0.3 + 0.7 * k)) * RAD, round(GAIT.ankle, f) * k * RAD];
  /** the walk with steps k times as long: how high the hip is, how far a round of steps carries, and how much ahead of an even glide the body is, so that the foot on the ground stays where it is */
  function gait(k) {
    const sole = f => { const [h, n, a] = leg(f, k), x = 0.405 * Math.sin(h) + 0.385 * Math.sin(h - n), y = -0.405 * Math.cos(h) - 0.385 * Math.cos(h - n), c = Math.cos(h - n + a), s = Math.sin(h - n + a); return [[-0.055, -0.085], [0.10, -0.085], [0.165, -0.070]].map(([u, v]) => [x + u * c - v * s, y + u * s + v * c]); }, both = i => [...sole(i / STEPS), ...sole(i / STEPS + 0.5)], high = [], on = [0]; let P = both(0);
    for (let i = 0; i < STEPS; i++) { let low = 0; P.forEach((p, q) => { if (p[1] < P[low][1]) low = q; }); high.push(-P[low][1]); const N = both(i + 1); on.push(on[i] + P[low][0] - N[low][0]); P = N; } const far = on[STEPS], lead = high.map((_, i) => on[i] - far * i / STEPS), m = lead.reduce((a, b) => a + b, 0) / STEPS; return { k, far, high, lead: lead.map(v => v - m) };
  }
  const EASY = gait(1), SHORT = gait(0.74), WHO = { w_man: ['shirt', 1, 1.22, EASY], w_she: ['blouse', 0.945, 1.12, EASY], w_suit: ['suit', 0.945, 0.92, SHORT], w_old: ['shirt', 1, 0.72, SHORT], w_vendor: ['blouse', 0.945, 1.0, SHORT] }, walkers = [], near = (T, x, z) => Math.hypot(Math.max(T.i * TS - x, 0, x - (T.i + 1) * TS), Math.max(T.j * TS - z, 0, z - (T.j + 1) * TS)), luck = dice(1, 2, 3);
  /** where one strolls in a square: on its pavements; on a plot that brings its own ground (hole), where that plot's net is free and a kerb high (a strip of grass lies a little higher) */
  const paved = T => { const o = T.street; if (o.paved) return o.paved; if (!T.hole) return (o.paved = T.walk); const W = T.walk.slice(); for (let i = 0; i < 160000; i++) if (T.hole[i]) { const x = T.i * TS + (i % 400 + 0.5) / 2, z = T.j * TS + ((i / 400 | 0) + 0.5) / 2, y = C.walk.free(x, z) ? C.walk.floor(x, z) - GROUND - C.rise(x, z) : 0; W[i] = y > 0.1 && y < 0.155 ? 2 : 0; } return (o.paved = W); };
  const open = (X, Z, else_ = false) => { const T = C.tiles.get(key(Math.floor(X / TS), Math.floor(Z / TS))); return T && T.street ? paved(T)[((Z - T.j * TS) * 2 | 0) * 400 + ((X - T.i * TS) * 2 | 0)] === 2 : else_; };      // (else_: what to say of a square that is not furnished yet)
  /** the ways along the pavements of a square, one side of one street after another: from what is free, the smoothest line about the middle; a point a metre (left of a wide one-way roadway lies the strip between it and its twin: nobody strolls there) */
  function lanes(T) {
    const o = T.street; if (!o.lanes) { o.lanes = []; o.todo = []; T.ways.forEach(([kd], w) => { if (kd & 24 || (kd & 3) === 3) return; o.todo.push([w, 1]); if (!(kd & 4) || (kd & 3) === 2) o.todo.push([w, -1]); }); } if (!o.own) { o.own = true; o.lanes.push(...C.strolls(T)); } if (!o.todo.length) return false; const [w, sd] = o.todo.pop(), [, hw, , p] = T.ways[w], W = paved(T), K = 15, ox = T.i * TS, oz = T.j * TS;
    const strip = (x, z, ux, uz) => o.segs.some(c => { if (c[5] === w || (c[8] & 3) === 3 || Math.abs(c[2] * ux + c[3] * uz) < 0.9) return false; const k = clamp((x - c[0]) * c[2] + (z - c[1]) * c[3], 0, c[4]), ex = c[0] + c[2] * k - x, ez = c[1] + c[3] * k - z; return Math.hypot(ex, ez) < c[7] + 24 && (ux * ez - uz * ex) * sd > 6; });      // (beyond it lies the roadway's twin)
    const free = (x, z) => { const c = x * 2 | 0, r = z * 2 | 0; if (c < 1 || r < 1 || c > 398 || r > 398) return false; const i = r * 400 + c; return W[i] === 2 && W[i - 1] === 2 && W[i + 1] === 2 && W[i - 400] === 2 && W[i + 400] === 2; };
    let cost = null, back = [], pts = []; const end = () => { if (back.length >= 16) { let k = cost.indexOf(Math.min(...cost)); const q = []; for (let i = back.length - 1; i >= 0; i--) { q.push(pts[i][k]); k = back[i][k]; } q.reverse(); for (let t = 0; t < 2; t++) for (let i = 1; i + 1 < q.length; i++) q[i] = [(q[i - 1][0] + 2 * q[i][0] + q[i + 1][0]) / 4, (q[i - 1][1] + 2 * q[i][1] + q[i + 1][1]) / 4]; o.lanes.push(q.map(([x, z]) => [x + ox, z + oz])); } cost = null; back = []; pts = []; };
    let carry = 0, twin = false; for (let i = 0; i + 3 < p.length; i += 2) {
      const dx = p[i + 2] - p[i], dz = p[i + 3] - p[i + 1], l = Math.hypot(dx, dz); if (l < 0.01) continue; const ux = dx / l, uz = dz / l; let s = carry; for (; s < l; s += 1) {
        const line = [], next = Array(K).fill(1e9), from = Array(K).fill(0); let any = false; if ((s | 0) % 5 === 0) twin = strip(p[i] + ux * s, p[i + 1] + uz * s, ux, uz); for (let k = 0; k < K && !twin; k++) { const b = (hw + 0.5 + 0.42 * k) * sd, x = p[i] + ux * s - uz * b, z = p[i + 1] + uz * s + ux * b; line.push([x, z]); if (!free(x, z)) continue; const own = Math.abs(k - 4) * 0.12; if (!cost) { next[k] = own; any = true; continue; } for (const q of [k, k - 1, k + 1]) if (q >= 0 && q < K && cost[q] + own + (q === k ? 0 : 0.6) < next[k]) { next[k] = cost[q] + own + (q === k ? 0 : 0.6); from[k] = q; any = true; } }
        if (!any || Math.min(...next) > 1e8) { end(); continue; } cost = next; back.push(from); pts.push(line); } carry = s - l;
    } end(); return true;
  }
  const spot = (L, s) => { const i = clamp(Math.floor(s), 0, L.length - 2), t = clamp(s - i, 0, 1); return [L[i][0] + (L[i + 1][0] - L[i][0]) * t, L[i][1] + (L[i + 1][1] - L[i][1]) * t]; };
  let rest = 0, folkAge = 0;
  /* lines of their own, beside those the squares give: round a lake, along streets that are closed to wheels (strolls); `by`: which of them pass near him, and where */
  let own = [], more = 0, by = [], ware = 0.14, together = 0;
  const beside = (x, z) => { by = []; for (const L of own) { let least = 1e9, k = 0; for (let i = 0; i < L.length; i += 4) { const d = (L[i][0] - x) ** 2 + (L[i][1] - z) ** 2; if (d < least) { least = d; k = i; } } if (least < 60 * 60) by.push([L, k]); } };
  function come(x, z, first) {
    const P = by.length && luck() < 0.85 ? pick(by, luck) : null, T = P ? null : pick([...C.tiles.values()].filter(T => T.street && T.street.lanes && T.street.lanes.length && near(T, x, z) < 60), luck); if (!P && !T) return; const L = P ? P[0] : pick(T.street.lanes, luck), s = P ? clamp(P[1] + (luck() * 2 - 1) * 62, 0, L.length - 1) : luck() * (L.length - 1), [X, Z] = spot(L, s), d = Math.hypot(X - x, Z - z), gap = P ? (more > 30 ? 1.4 : 3) : 5; if (d > 62 || d < (first ? (P ? 3 : 7) : 26) || walkers.some(w => Math.hypot(w.x - X, w.z - Z) < gap)) return;
    const lead = join(P ? one(luck, ware) : one(luck, 0.14), L, s, X, Z, first ? 1 : 0); if (!P || luck() >= together || lead.name === 'w_vendor') return;      // (two by two along the lake, now and then a child between)
    const side = luck() < 0.5 ? 1 : -1, kid = luck() < 0.3, go = (name, off, lag, size) => { if (walkers.length < MOST) join(name, L, s, X, Z, lead.fade, { lead, off: side * off, lag }, size).v = lead.v; }; if (kid) lead.v = Math.min(lead.v, 0.82);
    go(lead.name === 'w_man' ? (luck() < 0.75 ? 'w_she' : 'w_man') : luck() < 0.45 ? 'w_man' : 'w_she', kid ? 0.98 : 0.6, luck() * 0.3); if (kid) go(luck() < 0.5 ? 'w_she' : 'w_man', 0.48, 0.12, 0.6 + luck() * 0.14);
  }
  /** who it is: a share `w` of them with a shoulder pole, by day */
  const one = (r, w) => { const u = r(), v = C.hour === 'toi' ? 0 : w, k = 1 - v; return u < 0.40 * k ? 'w_man' : u < 0.70 * k ? 'w_she' : u < (ware < 0.1 ? 0.78 : 0.88) * k ? 'w_suit' : u < k ? (ware < 0.1 && r() < 0.6 ? 'w_man' : 'w_old') : 'w_vendor'; };
  function join(name, L, s, X, Z, fade, by_ = null, size = 0.96 + luck() * 0.07) {
    const [cloth, k, v, G] = WHO[name], print = name === 'w_suit', top = paint(cloth, luck), used = new Set(walkers.map(w => w.slot)); let slot = 0; while (used.has(slot)) slot++;
    const w = { name, L, s, way: luck() < 0.5 ? 1 : -1, x: X, z: Z, a: null, v: v * (0.9 + luck() * 0.2), now: 0, f: luck(), k, G, size, side: 0, slot, fade, with: by_, tint: (top | (print ? top : paint('legs', luck)) << 8 | paint('bag', luck) << 16 | (Math.floor(luck() * 4) | Math.floor(luck() * 4) << 4) << 24) >>> 0, print }; walkers.push(w); return w;
  }
  function onward(w) {      // at a lane's end: over to one that begins near by, round the corner, or back
    const e = w.way > 0 ? w.L[w.L.length - 1] : w.L[0], c = []; const mine = own.includes(w.L), sets = [...C.tiles.values()].filter(T => T.street && T.street.lanes && near(T, e[0], e[1]) < 5).map(T => T.street.lanes); if (own.length) sets.push(own); for (const set of sets) for (const L of set) if (L !== w.L) for (const [q, s, way] of [[L[0], 0, 1], [L[L.length - 1], L.length - 1, -1]]) { const l = Math.hypot(q[0] - e[0], q[1] - e[1]); if (l > 6) continue; let ok = true; if (!(mine && set === own)) for (let t = 0.2; t < l; t += 0.3) if (!open(e[0] + (q[0] - e[0]) * t / l, e[1] + (q[1] - e[1]) * t / l)) { ok = false; break; } if (ok) c.push([L, s, way, q, l]); }
    if (!c.length) { w.way = -w.way; w.s = clamp(w.s, 0, w.L.length - 1.001); return; } const [L, s, way, q, l] = pick(c, luck), n = Math.max(1, Math.round(l)); w.L = l < 0.8 ? L : [...Array.from({ length: n + 1 }, (_, i) => [e[0] + (q[0] - e[0]) * i / n, e[1] + (q[1] - e[1]) * i / n]), ...(way > 0 ? L.slice(1) : L.slice(0, -1).reverse())]; if (l < 0.8) { w.s = s; w.way = way; } else { w.s = 0; w.way = 1; }
  }
  const tell = (slot, i, a, b, c, d) => { const o = 4 * (5 * slot + i); crowd[o] = a; crowd[o + 1] = b; crowd[o + 2] = c; crowd[o + 3] = d; };
  function walk(dt, x, z) {
    if (walkers.length) tWalk.needsUpdate = true;
    for (let i = walkers.length - 1; i >= 0; i--) {
      const w = walkers[i], G = w.G; let ahead = [w.x - x, w.z - z], d = Math.hypot(...ahead); w.lost = own.includes(w.L) || open(...spot(w.L, w.s), true) ? 0 : (w.lost || 0) + dt; if (d > 74 || w.lost > 0.4) w.fade -= dt * (d > 74 ? 1 : 3);                     // (lost: a building has come with ground of its own, and no pavement is where he walks: he goes, others come)
      else w.fade = Math.min(1, w.fade + dt * 1.2); if (w.fade < 0) { w.gone = true; walkers.splice(i, 1); folkAge = 1e9; continue; }
      if (w.with && w.with.lead.gone) w.with = null; const p = w.with && w.with.lead; if (p) { w.L = p.L; w.way = p.way; w.s = clamp(p.s - w.with.lag * p.way, 0, p.L.length - 1); }                                        // (who walks with another goes where he goes, beside him)
      const [ax, az] = spot(w.L, w.s - 0.5 * w.way), [bx, bz] = spot(w.L, w.s + 0.5 * w.way), to = facing(bx - ax, bz - az); if (w.a === null) w.a = to; let turn = ((to - w.a) % TAU + TAU + Math.PI) % TAU - Math.PI; w.a += clamp(turn, -2.6 * dt, 2.6 * dt); turn = Math.abs(turn);
      const hx = Math.sin(w.a), hz = -Math.cos(w.a), front = -(ahead[0] * hx + ahead[1] * hz), lat = ahead[0] * hz - ahead[1] * hx, stop = d < 0.7 && front > 0.2; let want = stop ? 0 : w.v * Math.max(0, Math.cos(Math.min(turn, Math.PI / 2))), aside = open(w.x - hz * 0.7, w.z + hx * 0.7) ? 0.2 : 0, dodge = front > 0 && front < 4.5 && Math.abs(lat) < 0.95 ? (lat > 0 ? -1.2 : 1.2) * (1 - Math.abs(lat)) : 0;                             // (one keeps to the right, goes round whoever stands in the way, and waits when there is no room)
      if (p) { if (dodge) p.dodge = dodge; } else { dodge = dodge || w.dodge || 0; w.dodge = 0; }
      if (!p) for (const o of walkers) if (o !== w && !(o.with && o.with.lead === w)) { const ex = o.x - w.x, ez = o.z - w.z; if (ex > 2.6 || ex < -2.6 || ez > 2.6 || ez < -2.6) continue; const l = Math.hypot(ex, ez); if (l < 2.6 && ex * hx + ez * hz > 0.3 * l) { if (Math.cos(o.a - w.a) < 0) aside *= 2.2; else if (o.now <= w.now && l < 1.5) want = Math.min(want, o.now * 0.9); } }
      if (p) { if (stop) p.now = 0; w.now = p.now; w.side += clamp(p.side + w.with.off - w.side, -1.2 * dt, 1.2 * dt); } else { w.now += clamp(want - w.now, -2.5 * dt, 1.6 * dt); w.side += dodge ? clamp(dodge, -0.9 * dt, 0.9 * dt) : clamp(aside - w.side, -0.35 * dt, 0.35 * dt); w.s += w.now * dt * w.way; } w.f = (w.f + w.now * dt / (G.far * w.k * w.size)) % 1; if (!p && (w.s < 0 || w.s > w.L.length - 1)) onward(w);
      const [px, pz] = spot(w.L, w.s), e = clamp(w.now / w.v, 0, 1), j = Math.floor(w.f * STEPS) % STEPS, t = w.f * STEPS - Math.floor(w.f * STEPS), at = a => a[j] + (a[(j + 1) % STEPS] - a[j]) * t, lead = at(G.lead) * w.k * w.size * e, rx = Math.cos(w.a), rz = Math.sin(w.a), l = leg(w.f, G.k), r = leg(w.f + 0.5, G.k); w.x = px + rx * w.side; w.z = pz + rz * w.side;
      { const q = C.tiles.get(key(Math.floor(w.x / TS), Math.floor(w.z / TS))), n = q && q.built ? q.walk[((w.z - q.j * TS) * 2 | 0) * 400 + ((w.x - q.i * TS) * 2 | 0)] : 2, to = n === 1 ? 0 : n === 3 ? 0.1 : 0.13; w.y = w.y === undefined ? to : w.y + (to - w.y) * Math.min(1, dt * 6); }      // (on a roadway, on grass, on the walk)
      tell(w.slot, 0, w.x + hx * lead, w.z + hz * lead, w.a, w.size); tell(w.slot, 1, l[0] * e, l[1] * e, l[2] * e, (r[0] - 0.12) * 0.62 * e); tell(w.slot, 2, r[0] * e, r[1] * e, r[2] * e, (l[0] - 0.12) * 0.62 * e); tell(w.slot, 3, w.y + ((at(G.high) - 0.875) * e) * w.k * w.size, 0.045 * e, w.k, 0.02 * Math.sin(w.f * 2 * TAU + 1.1) * e); tell(w.slot, 4, w.fade, 0, 0, 0);
      const lod = d < 9 ? 0 : 1; if (lod !== w.lod) { w.lod = lod; folkAge = 1e9; }
    }
    if ((folkAge += dt) > 0.35) {      // their lots, and the light where they are
      folkAge = 0; folk.n = 0; for (const w of walkers) { const T = C.tiles.get(key(Math.floor(w.x / TS), Math.floor(w.z / TS))); if (!T || !T.street) continue; const e = shapes[w.name].sets[w.lod], [li, sh] = T.street.light(w.x - T.i * TS, w.z - T.j * TS); some(folk, e[0], e[1], 0, 0, 0, 0, 1, 1, li, w.tint, w.slot | (w.print ? 256 : 0), sh); } folk.show();
    }
  }

  /* ── the lights ── */
  function ahead(x, z, heading) {
    const dx = Math.sin(heading * RAD), dz = -Math.cos(heading * RAD); let best = null, least = 1e9; for (const T of C.tiles.values()) { const h = near(T, x, z) < 60 && T.signals; if (h) for (let i = 0; i < h.length; i += 5) { if (h[i + 2] * dx + h[i + 3] * dz < 0.8) continue; const ex = h[i] - x, ez = h[i + 1] - z, d = ex * dx + ez * dz, side = ez * dx - ex * dz; if (d < -1 || d > 55 || side < -1.5 || side > 24) continue; const c = d + 1.5 * side; if (c < least) { least = c; best = [h[i + 4], d]; } } }                             // (a light stands on the right of those it stops)
    return best && { state: phase(best[0], C.U.uTime.value), d: Math.max(0, best[1]) };
  }
  const lum = c => 0.3 * c.x + 0.59 * c.y + 0.11 * c.z;
  return {
    add(T) { T.signals = lamps(T); }, drop(T) { T.street = T.signals = null; dirty = true; },
    tick(dt, x, z) {
      let next = null, least = REACH + 40; for (const T of C.tiles.values()) if (T.signals && !T.street) { const d = near(T, x, z) + 0.01 * Math.hypot((T.i + 0.5) * TS - x, (T.j + 0.5) * TS - z); if (d < least) { least = d; next = T; } } if (next) { build(next); dirty = true; }                             // (one square at a time, the nearest first)
      if (C.hour !== hour) { hour = C.hour; const day = lum(C.U.uUp.value); U.uBeam.value = 3.4 * day + 1.2 * C.U.uGlow.value; dirty = true; folkAge = 1e9; }                             // (a lamp is as bright as it has to be to be seen by day)
      if (dirty || Math.hypot(was[0] - x, was[1] - z) > 2) { const jump = Math.hypot(was[0] - x, was[1] - z) > 60; if (jump) { walkers.length = 0; folkAge = 1e9; rest = 0; } was = [x, z]; dirty = false; fill(x, z); beside(x, z); }
      else if (wants.length) { let k = 1; while (k < LAYERS && owner[k] !== null) k++; if (k < LAYERS) { const n = wants.shift(); write(k, names[n]); owner[k] = n; layer.set(n, k); if (!wants.length) dirty = true; } else wants.length = 0; }
      else { let made = false; for (const T of C.tiles.values()) if (T.street && near(T, x, z) < 66 && lanes(T)) { made = true; break; } if (!made) { const first = rest < 60; rest++; const many = Math.min(MOST, (C.hour === 'chieu' ? CROWD : C.hour === 'sang' ? CROWD - 3 : CROWD - 6) + (by.length ? more : 0)); for (let k = first ? (more > 60 ? 14 : 6) : rest % (more > 60 ? 5 : 20) === 0; k > 0 && walkers.length < many; k--) come(x, z, first); } }
      if (dt > 0) walk(Math.min(dt, 0.1), x, z);
    },
    /** lines [[x, z], …] a metre a step along which more people walk than along other streets, and how many more; whoever was on a line that is gone goes with it. o.ware: how many of a hundred carry their wares on a shoulder pole; o.together: how many walk with somebody */
    strolls(lines, many, o = {}) { ware = o.ware ?? 0.14; together = o.together ?? 0.3; const keep = new Set(lines); for (let i = walkers.length - 1; i >= 0; i--) if (own.includes(walkers[i].L) && !keep.has(walkers[i].L)) walkers.splice(i, 1); own = lines; more = many; rest = 0; folkAge = 1e9; if (was[0] < 1e8) beside(...was); },
    /** in long sleeves and trousers (sleeves.py) */
    cold(on) { U.uCold.value = on ? 1 : 0; dirty = true; },
    signal: (x, z, heading) => { const a = ahead(x, z, heading); return a && a.state; }, ahead,
    get walkers() { return walkers; }, get stats() { let things = 0, people = 0, bare = 0; for (const T of C.tiles.values()) if (!T.street) bare++; else { things += T.street.n; people += T.street.sat; } return { things, people, bare, walkers: walkers.length, lots: [solid.n, cut.n, folk.n], flat: flat.n, plates: plates.n, over: solid.over + cut.over, names: layer.size, tris: (solid.n + cut.n + folk.n) * LOT + (flat.n + plates.n) * 2 }; },
  };
}
