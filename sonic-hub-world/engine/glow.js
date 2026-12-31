/* Shapes and light made beforehand. A place may keep what stands in it, and how light falls on every part of it, in
   files of its own (dist/world/<id>/, written by the place's data/ scripts) instead of building them in the page:

     <name>.glow          the shapes: gzip of 'GLOW', the length of a JSON head, the head, the numbers (see read())
     <name>-<hour>.webp   the light on the flat parts at an hour: light over pi, coded as
                          log2(1 + light / scale * (2 ^ RANGE - 1)) / RANGE: every step is the same few hundredths
                          (where the shapes' head says `fine`: three grey pictures one above another: how bright, and
                          so many times over how much redder and how much bluer — a picture keeps its colours coarsely)
     <name>-<hour>.glow   the light on the corners of everything too small for a chart, coded alike
     <picture>.webp       what the surfaces wear
     sol-<way>-<hour>.webp  where a place asks for it (o.sol): the sun on its level ground, finer than the light on the rest

   The light was followed from surface to surface (sun, sky, lamps, and what each wall gives on to the next), so nothing
   in the page lights these shapes: their materials are ordinary MeshStandardMaterials that take the light written down
   for them in place of the engine's lamps, and mirror the room they stand in (a picture of it from its middle, drawn
   once an hour) as far as light reaches them. The animated look stands in for them as for any other (engine/look.js:
   a stand-in runs a material's own changes too). Nothing is made when this file is read. */
import * as THREE from 'three';
import * as GROUND from './ground.js';

export const RANGE = 16;
/** how the camera balances its white: what all light read here is multiplied by (a place sets it with the hour and the room it is seen from; 1, 1, 1: as it is) */
export const WHITE = { value: new THREE.Vector3(1, 1, 1) };
/** how an eye that has got used to the shade sees into it: what is darker than y is brought nearer to it, by the power x (0: as written down) */
export const LIFT = { value: new THREE.Vector2(0, 1) };
/** no light brighter than this is drawn (only while a room's mirror picture is taken: a patch of sun in it would turn every varnish white) */
const CAP = { value: 1e6 };
const PAD = 'GLOW';

/** asked for again, twice, after a moment, when the way there fails (a telephone between two masts) */
async function again(ask) { for (let k = 0; ; k++) { try { return await ask(); } catch (e) { if (k > 1 || (e && e.gone)) throw e; await new Promise(r => setTimeout(r, 900 * 3 ** k)); } } }
export async function open(url) {
  const b = await again(async () => { const r = await fetch(url); if (!r.ok) throw Object.assign(new Error(`${url}: ${r.status}`), { gone: r.status < 500 }); return new Uint8Array(await r.arrayBuffer()); });
  if (b[0] !== 0x1f || b[1] !== 0x8b) return b.buffer;                              // (a server that unpacked it on the way)
  return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}
/** the head and the numbers of a .glow file */
export function read(buf) {
  const d = new DataView(buf); for (let i = 0; i < 4; i++) if (d.getUint8(i) !== PAD.charCodeAt(i)) throw new Error('not a glow file');
  const n = d.getUint32(4, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n)));
  return { head, buf, at: 8 + n };
}

/** numbers written down as the step from each to the next, one component after the other, one byte after the other (they
    pack to half that way): back to themselves. n things of c numbers each, of the kind T */
export function unstep(buf, off, T, n, c) {
  const B = T.BYTES_PER_ELEMENT, s = new Uint8Array(buf, off, n * c * B), a = new T(n * c);
  for (let k = 0; k < c; k++) {
    const b0 = k * B * n, b1 = B > 1 ? b0 + n : -1, b2 = B > 2 ? b0 + 2 * n : -1; let v = 0;
    for (let i = 0; i < n; i++) { let z = s[b0 + i]; if (b1 >= 0) z |= s[b1 + i] << 8; if (b2 >= 0) z = (z | s[b2 + i] << 16 | s[b2 + n + i] << 24) >>> 0; v = (v + ((z >>> 1) ^ -(z & 1))) | 0; a[i * c + k] = v; }
  }
  return a;
}

/** a corner where faces come together to a point from all round (the tip of a leaf, the top of a roof) may have been written down
    looking nowhere, and light cannot be reckoned for that: it looks the way its faces do together.
    N: its numbers, `step` of them a corner, `one` standing for 1; P: the places; I: the triangles */
export function tips(N, step, one, P, I) {
  let at = null; for (let i = 0; i < N.length; i += step) if (!N[i] && !N[i + 1] && !N[i + 2]) (at = at || new Map()).set(i / step, [0, 0, 0]);
  if (!at) return;
  for (let t = 0; t < I.length; t += 3) {
    const q = [at.get(I[t]), at.get(I[t + 1]), at.get(I[t + 2])]; if (!q[0] && !q[1] && !q[2]) continue;
    const a = 3 * I[t], b = 3 * I[t + 1], c = 3 * I[t + 2], u = [P[b] - P[a], P[b + 1] - P[a + 1], P[b + 2] - P[a + 2]], v = [P[c] - P[a], P[c + 1] - P[a + 1], P[c + 2] - P[a + 2]];
    const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]; for (const w of q) if (w) for (let k = 0; k < 3; k++) w[k] += n[k];
  }
  for (const [i, w] of at) { const l = Math.hypot(...w); for (let k = 0; k < 3; k++) N[i * step + k] = l > 1e-12 ? w[k] / l * one : k === 1 ? one : 0; }
}

/** is p in the box [x0, y0, z0, x1, y1, z1, turn] (turn: by so many degrees about its own middle, if it is said) */
export function holds([x0, y0, z0, x1, y1, z1, turn], p) {
  let { x, z } = p; if (p.y < y0 || p.y >= y1) return false;
  if (turn) { const a = turn * Math.PI / 180, mx = (x0 + x1) / 2, mz = (z0 + z1) / 2, u = x - mx, v = z - mz; x = mx + u * Math.cos(a) - v * Math.sin(a); z = mz + u * Math.sin(a) + v * Math.cos(a); }
  return x >= x0 && x < x1 && z >= z0 && z < z1;
}
/** the net one walks on where a building brings its own ground (city.js: walk.lay): { x, z, s, w, h, low, up } */
export async function unpackNet(url) {
  const buf = await open(url), d = new DataView(buf); if (String.fromCharCode(...new Uint8Array(buf, 0, 4)) !== 'NETS') throw new Error('not a net'); const n = d.getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n))), c = h.w * h.h;
  return { ...h, low: new Uint8Array(buf, 8 + n, c), up: h.up ? new Uint8Array(buf, 8 + n + c, c) : null };
}

/* ── what the materials learn ── */
const V_HEAD = `
attribute vec2 aLm; attribute vec3 aVl; centroid varying vec2 vLm; centroid varying vec3 vVl; varying vec3 vWp;      // (centroid: at a thin edge the light is read inside the face; read outside it, it came out as white dots)
#ifdef GLOW_SWAY
attribute float aSway; uniform float uTime; uniform vec4 uSway;
#endif
`;
const V_BODY = `
vLm = aLm; vVl = aVl;
#ifdef GLOW_SWAY
{ vec3 q = (modelMatrix * vec4(transformed, 1.0)).xyz; float a = dot(q, vec3(1.7, 0.6, 2.3)) * uSway.w;
  transformed += uSway.xyz * aSway * vec3(sin(uTime * 1.1 + a) + 0.45 * sin(uTime * 2.7 + a * 1.9), 0.5 * sin(uTime * 1.9 + a * 1.3), sin(uTime * 0.9 + a * 1.1 + 1.3) + 0.4 * sin(uTime * 3.1 + a * 2.3)); }
#endif
vWp = (modelMatrix * vec4(transformed, 1.0)).xyz;
`;
const F_HEAD = `
uniform sampler2D tGlow; uniform float uGlow, uGlowRef, uMirror, uCap; uniform vec3 uEye0, uBox0, uBox1, uWhite; uniform vec2 uLift, uTurn, uStep;
centroid varying vec2 vLm; centroid varying vec3 vVl; varying vec3 vWp;
#ifdef GLOW_FINE
float glowGrey(vec2 p) { return texture2D(tGlow, vec2(p.x, p.y / 3.0)).r; }
vec3 glowPage(vec2 p) { return glowGrey(p) + vec3((texture2D(tGlow, vec2(p.x, (p.y + 1.0) / 3.0)).r - 0.501961) * GLOW_FINE.x, 0.0, (texture2D(tGlow, vec2(p.x, (p.y + 2.0) / 3.0)).r - 0.501961) * GLOW_FINE.y); }
#else
vec3 glowPage(vec2 p) { return texture2D(tGlow, p).rgb; }
#endif
vec3 glowHere() {
  vec3 q = vLm.x > 0.9999 ? vVl : glowPage(vLm); vec2 h = fract(gl_FragCoord.xy * vec2(0.06711056, 0.00583715)); float n = fract(52.9829189 * fract(h.x + h.y));
#if !defined( USE_MAP ) || defined( GLOW_EVEN )
  if (vLm.x <= 0.9999) {      // a plain wall (or pale plaster and white tiles, where the head says even): what is written down goes in 255 steps, in squares sixteen wide, and there they showed. Where the light runs evenly it is read round about as well, each reading for less the further it is from this one: all of it up to three steps, none from nine (a hard limit at five drew stairs of its own)
    vec2 px = 1.0 / vec2(textureSize(tGlow, 0)); float a = n * 6.2832;
#ifdef GLOW_FINE
    px.y *= 3.0; vec2 s = vec2(q.g, 1.0);                                          // (its colours are written finely enough)
    for (int i = 0; i < 8; i++) { float o = glowGrey(vLm + vec2(cos(a), sin(a)) * px * 16.0 * sqrt((float(i) + 0.5) / 8.0)); s += vec2(o, 1.0) * clamp(1.5 - abs(o - q.g) * 42.5, 0.0, 1.0); a += 2.39996; }
    q += s.x / s.y - q.g;
#else
    vec4 s = vec4(q, 1.0);
    for (int i = 0; i < 8; i++) { vec3 o = glowPage(vLm + vec2(cos(a), sin(a)) * px * 16.0 * sqrt((float(i) + 0.5) / 8.0)), d = abs(o - q); s += vec4(o, 1.0) * clamp(1.5 - max(d.r, max(d.g, d.b)) * 42.5, 0.0, 1.0); a += 2.39996; }
    q = s.rgb / s.a;
#endif
  }
#endif
  q += (n - 0.5) / 255.0;                                                         // the steps of what is written down, broken up
  vec3 g = (exp2(max(q, 0.0) * ${RANGE.toFixed(1)}) - 1.0) * uGlow; if (uLift.x > 0.0) g *= pow(max(uLift.y / max(dot(g, vec3(0.30, 0.59, 0.11)), 1e-4), 1.0), uLift.x); return g;
}
`;
/* The sun on the ground under trees: a picture of its own, drawn much finer than the light written down for the rest (that has the sky's light and what comes off the walls there, not the sun's). One picture for all that lies level, seen from above: how much of the sun's disc is seen from the ground at each spot */
const F_SOL = `
uniform sampler2D tSol; uniform vec4 uSolAt; uniform vec3 uSolC;
vec3 solHere(vec3 p, float up) { if (up < 0.7) return vec3(0.0); vec2 u = (p.xz - uSolAt.xy) * uSolAt.zw; vec2 i = step(vec2(0.0), u) * step(u, vec2(1.0)); return uSolC * texture2D(tSol, u).r * i.x * i.y; }
`;
/* leaves far off: the smaller a picture is read, the more its leaves and the sky between them run together, and a crown grew thin with the distance. What is left of them counts for more there */
const F_LEAF = `
{ vec2 q = vMapUv * vec2(textureSize(map, 0)); float lod = 0.5 * log2(max(dot(dFdx(q), dFdx(q)), dot(dFdy(q), dFdy(q)))); diffuseColor.a *= 1.0 + 0.24 * clamp(lod, 0.0, 5.0); }
`;
const F_BODY = `
{
#ifdef DAPPLED
  vec3 gl = glowHere(), gd = dappled(gl, vWp, inverseTransformDirection(normalize(vNormal), viewMatrix)); if (vWp.y < uFloor || DAPPLED > 1) gl = gd; gl = min(gl * uWhite, vec3(uCap));
#elif defined( GLOW_SOL )
  vec3 gl = min((glowHere() + solHere(vWp, inverseTransformDirection(normalize(vNormal), viewMatrix).y)) * uWhite, vec3(uCap));
#else
  vec3 gl = min(glowHere() * uWhite, vec3(uCap));
#endif
#ifdef TOON
  { float l = max(max(gl.r, gl.g), max(gl.b, 1e-4)), e = log2(l) * 1.4, f = floor(e), s = (f + smoothstep(0.35, 0.65, e - f)) / 1.4; gl *= mix(1.0, exp2(s) / l, 0.75); }
#endif
#ifdef LIES_TURF
  if (dot(normalize(vNormal), normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz)) < 0.8 || vWp.y > uFloor) gl = max(gl, vec3(0.75, 1.0, 0.85) * uGlowRef * 0.10);      // (between the leaves of a hedge it is never quite dark)
#endif
  irradiance = gl * PI; reflectedLight.directDiffuse = vec3(0.0); reflectedLight.directSpecular = vec3(0.0);
#if defined( RE_IndirectSpecular )
  iblIrradiance = vec3(0.0);
  #if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_CUBE_UV )
  { // the room it stands in, seen from this very point and not from the middle its picture was drawn from
    vec3 rv = reflect(-geometryViewDir, geometryNormal); rv = normalize(mix(rv, geometryNormal, material.roughness * material.roughness)); rv = inverseTransformDirection(rv, viewMatrix);
    if (uBox1.x > uBox0.x) { mat2 T = mat2(uTurn.x, uTurn.y, -uTurn.y, uTurn.x); vec3 w = vWp - uEye0, q = rv; w.xz = T * w.xz; q.xz = T * q.xz; w += uEye0; vec3 a = (uBox1 - w) / q, b = (uBox0 - w) / q, m = max(a, b);      /* (a room that stands askew is measured along its own walls) */
      float t = max(min(min(m.x, m.y), m.z), 0.0); rv = vWp + rv * t - uEye0;
      if (uStep.y > 0.0) { float k = floor((uStep.x < 1.0 ? vWp.x - uEye0.x : vWp.z - uEye0.z) / uStep.y + 0.5) * uStep.y; if (uStep.x < 1.0) rv.x -= k; else rv.z -= k; }      /* (a walk between columns is the same bay after bay: its picture is taken in one, and stands in each) */ }
    float lit = dot(gl, vec3(0.30, 0.59, 0.11));
    radiance = textureCubeUV(envMap, rv, material.roughness).rgb * envMapIntensity * uMirror * mix(clamp(lit / uGlowRef, 0.0, 1.0), 1.0, 0.25 * (1.0 - material.roughness));
  }
  #endif
#endif
}
#include <lights_fragment_end>`;

/* how light becomes a picture: the curve read off a telephone's photographs for the Cebu flat (places/avida-cebu-t2/lit.js,
   which says how) — no hard fall into black, the colour of a dim thing kept, a long soft end where it is bright, a trace of
   grain. The animated look keeps the engine's own. */
const CH = THREE.ShaderChunk, FILM = 'vec3 CustomToneMapping( vec3 color ) { color *= toneMappingExposure; vec3 x = color * ( 2.25 * pow( max( dot( color, vec3( 0.3, 0.5, 0.2 ) ), 1e-6 ), 0.3 ) ); x = x / ( 1.0 + 0.8 * x ) + 0.002; float n = fract( sin( dot( gl_FragCoord.xy, vec2( 12.9898, 78.233 ) ) ) * 43758.5453 ) - 0.5; return clamp( x * ( 1.0 + 0.034 * n ) + 0.0006 * n, 0.0, 1.0 ); }';
let plainFilm = null;
export function film(renderer, on) {
  if (!CH.tonemapping_pars_fragment.includes(FILM)) CH.tonemapping_pars_fragment = CH.tonemapping_pars_fragment.replace(/vec3 CustomToneMapping\s*\(\s*vec3 color\s*\)\s*\{[^}]*\}/, FILM);
  if (plainFilm === null) plainFilm = renderer.toneMapping;
  const t = on ? THREE.CustomToneMapping : plainFilm; if (renderer.toneMapping !== t) renderer.toneMapping = t;
}

const loaders = { tex: null };
export function picture(url, { srgb = true, repeat = true, aniso = 8, flip = true } = {}) {
  loaders.tex = loaders.tex || new THREE.TextureLoader();
  return again(() => new Promise((ok, no) => loaders.tex.load(url, t => { t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = aniso; t.flipY = flip; t.needsUpdate = true; ok(t); }, undefined, () => no(new Error(url)))));
}

/** the address of a place's files as this page finds them (../world/<id>/ beside the site's pages, or under the page itself) */
export function filesOf(id) { return /\/places\//.test(location.pathname) || /\/places$/.test(location.pathname) ? new URL(`../world/${id}/`, location.href).href : new URL(`world/${id}/`, location.href).href; }

/** Opens <base><name>.glow. Gives { group, head, nodes, setHour(id), settled(), tick(dt, clock), mirror(renderer, scene), dispose() };
    nothing shows until its shapes and the light of the hour asked for are both there. o: { hour, aniso, pictures: base of the pictures, only(mesh), quiet: leave it to the place to show it, cells: metres (or for each mesh, by what its head says: q => metres): cut the widest meshes (more than `least` corners, 60000 unless said) into squares this wide, drawn only where he looks, rooms: (x, z, y) → the number of the part of the place that lies there (-1: drawn always), for `rooms()`, whole: how many corners a mesh may have and still not be cut into them (48000 unless said); what hangs on a node of its own is in none, pics: a Map several sets share, so that a picture they all wear is fetched and kept once (whoever made it gives them back), pages: the same for the pages their light lies on, when one is the page of two (head.page: the set whose page it is), flat: without the pictures of how rough a thing is to the touch (a telephone), soil: what time and weather did to its ground and its roofs (ground.js); with `sun`, the city's own uniforms, the sun under its trees falls in flecks, soft: what is cut out by a picture (leaves, rails, wire) has edges as fine as the page's own (alpha to coverage), sol: a name: the sun on its level ground is a picture of its own, <base>sol-<name>-<hour>.webp (hours whose head has no `sol` have none), sols: a Map several sets share, so that this picture is fetched once (whoever made it gives them back), spare: a telephone, which takes it at half its size } */
export function glow(base, name, o = {}) {
  const group = new THREE.Group(); group.name = 'glow ' + name; group.visible = false; group.matrixAutoUpdate = false;
  const U = { tGlow: { value: null }, uGlow: { value: 1 }, uTime: { value: 0 } }, zones = new Map(), mats = [], meshes = [], roomed = [], nodes = [], pics = o.pics || new Map(), lights = new Map(), geos = [];
  let near_ = null, head = null, hour = o.hour || null, dead = false, shown = null, eyes = null, boxes = null, whites = null;
  const zoneOf = id => { if (!zones.has(id)) zones.set(id, { uMirror: { value: 1 }, uGlowRef: { value: 0.35 }, uEye0: { value: new THREE.Vector3() }, uBox0: { value: new THREE.Vector3(1, 1, 1) }, uBox1: { value: new THREE.Vector3(0, 0, 0) }, uTurn: { value: new THREE.Vector2(1, 0) }, uStep: { value: new THREE.Vector2(0, 0) }, env: null, mats: [] }); return zones.get(id); };
  const pic = (f, opt) => { const k = f + JSON.stringify(opt); if (!pics.has(k)) pics.set(k, picture((o.pictures || base) + f + '.webp', { aniso: o.aniso || 8, ...opt })); return pics.get(k); };

  const sol = o.sol ? { tSol: { value: null }, uSolAt: { value: new THREE.Vector4() }, uSolC: { value: new THREE.Vector3() } } : null, sols = o.sols || new Map();
  /** the sun on the ground at an hour: one number a dot (a telephone takes it at half its size) */
  const solOf = id => { if (!sols.has(id)) sols.set(id, again(async () => { const r = await fetch(`${base}sol-${o.sol}-${id}.webp`); if (!r.ok) throw Object.assign(new Error('sol ' + r.status), { gone: r.status < 500 }); let b = await createImageBitmap(await r.blob(), { colorSpaceConversion: 'none' }); if (o.spare) b = await createImageBitmap(b, { resizeWidth: b.width >> 1, resizeHeight: b.height >> 1, resizeQuality: 'medium' }); const t = new THREE.Texture(b); t.format = THREE.RedFormat; t.colorSpace = THREE.NoColorSpace; t.flipY = false; t.unpackAlignment = 1; t.anisotropy = o.aniso || 8; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t; })); return sols.get(id); };
  const S = o.soil, soil = S && { tPlan: { value: null }, tSoil: { value: null }, tMass: { value: null }, uPlan: { value: new THREE.Vector4(S.at[0], S.at[1], 1 / (S.at[2] - S.at[0]), 1 / (S.at[3] - S.at[1])) }, uFloor: { value: S.floor }, ...(S.sun || {}) }, liesAs = d => (S && GROUND.LIES.includes(S.mats[d.id]) ? S.mats[d.id] : null);

  function material(d, zone) {
    const fine = head.fine, m = new THREE.MeshStandardMaterial({ roughness: d.rough ?? 0.6, metalness: d.metal ?? 0, side: d.two ? THREE.DoubleSide : THREE.FrontSide }), z = zoneOf(zone);
    m.name = d.id; m.color.setRGB(...(d.color || [1, 1, 1])); if (d.emi) { m.emissive.setRGB(...d.emi); m.emissiveIntensity = 1; }
    if (d.alpha === 'cut') { m.alphaTest = 0.5; if (o.soft) { m.alphaTest = 0.4; m.alphaToCoverage = true; m.blending = THREE.CustomBlending; m.blendSrc = THREE.OneFactor; m.blendDst = THREE.ZeroFactor; m.blendSrcAlpha = THREE.ZeroFactor; m.blendDstAlpha = THREE.OneFactor; } } else if (d.alpha === 'blend' || d.opacity != null) { m.transparent = true; m.opacity = d.opacity ?? 1; m.depthWrite = !!d.depth; }
    m.envMapIntensity = d.shine ?? 1; m.vertexColors = !!d.tint; m.userData.glow = d; if (d.lamp) m.userData.lampGlow = d.lamp;
    if (d.offset) { m.polygonOffset = true; m.polygonOffsetFactor = -d.offset; m.polygonOffsetUnits = -d.offset; }
    m.onBeforeCompile = sh => {
      Object.assign(sh.uniforms, U, { uWhite: WHITE, uLift: LIFT, uCap: CAP, uMirror: z.uMirror, uGlowRef: z.uGlowRef, uEye0: z.uEye0, uBox0: z.uBox0, uBox1: z.uBox1, uTurn: z.uTurn, uStep: z.uStep }); if (d.sway) sh.uniforms.uSway = { value: new THREE.Vector4(...d.sway) };
      const lies = liesAs(d); if (lies) { Object.assign(sh.uniforms, soil); sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>' + GROUND.BODY); }
      if (d.leaf) sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>' + F_LEAF); if (sol && d.sol) Object.assign(sh.uniforms, sol);
      const def = d.sway ? '#define GLOW_SWAY\n' : '';
      sh.vertexShader = def + sh.vertexShader.replace('#include <common>', '#include <common>' + V_HEAD).replace('#include <begin_vertex>', '#include <begin_vertex>' + V_BODY);
      sh.fragmentShader = (fine ? `#define GLOW_FINE vec2(${fine.map(k => (1 / k).toFixed(6)).join()})\n` : '') + (d.even ? '#define GLOW_EVEN\n' : '') + (sol && d.sol ? '#define GLOW_SOL\n' : '') + (lies ? `#define LIES_${lies.toUpperCase()}\n` + (S.sun && lies !== 'stone' ? `#define DAPPLED ${lies === 'roof' ? 2 : 1}\n` : '') : '') + sh.fragmentShader.replace('#include <common>', '#include <common>' + F_HEAD + (sol && d.sol ? F_SOL : '') + (lies ? GROUND.HEAD : '')).replace('#include <lights_fragment_end>', F_BODY)
        .replace('#include <color_fragment>', '#if defined( USE_COLOR )\ndiffuseColor.rgb *= vColor * vColor;\n#endif');              // a tint is written down as its root, so that dark ones keep their steps
    };
    m.customProgramCacheKey = () => 'glow' + (fine ? 'f' + fine.join() : '') + (d.sway ? 's' : '') + (d.even ? 'e' : '') + (d.leaf ? 'l' : '') + (sol && d.sol ? 'o' : '') + (liesAs(d) ? liesAs(d) + (S.sun ? 'd' : '') : ''); mats.push(m); z.mats.push(m); return m;
  }
  /** a mesh that spreads wide, cut into squares of so many metres that wear the same numbers: what lies behind one's back is not drawn; and before that into the rooms the place names (o.rooms), so that what lies round a corner is not drawn either */
  function parts(m, size, whole) {
    const g = m.geometry, I = g.index.array, P = g.attributes.position.array, n = I.length / 3, at = new Map(), own = new Uint16Array(n), count = [], room = [], of = o.rooms && m.userData.q.node < 0 ? o.rooms : null;
    for (let t = 0; t < n; t++) { const a = 3 * I[3 * t], b = 3 * I[3 * t + 1], c = 3 * I[3 * t + 2], x = (P[a] + P[b] + P[c]) / 3, z = (P[a + 2] + P[b + 2] + P[c + 2]) / 3, r = of ? of(x, z, (P[a + 1] + P[b + 1] + P[c + 1]) / 3) : -1, k = r * 2 ** 27 + (size ? Math.floor(x / size) * 4096 + Math.floor(z / size) : 0); let i = at.get(k); if (i === undefined) { i = count.length; at.set(k, i); count.push(0); room.push(r); } own[t] = i; count[i]++; }
    if (of) { m.userData.rooms = whole ? [...new Set(room)] : [room[0]]; roomed.push(m); } if (whole || count.length < 2) return; const from = count.map((_, i) => count.slice(0, i).reduce((a, b) => a + b, 0)), to = from.slice(), J = new I.constructor(I.length); for (let t = 0; t < n; t++) { const o_ = 3 * to[own[t]]++; J[o_] = I[3 * t]; J[o_ + 1] = I[3 * t + 1]; J[o_ + 2] = I[3 * t + 2]; }
    const box = new THREE.Box3(), v = new THREE.Vector3(); m.geometry = piece(0); for (let i = 1; i < count.length; i++) { const p = new THREE.Mesh(piece(i), m.material); p.name = m.name; p.userData.q = m.userData.q; if (of) { p.userData.rooms = [room[i]]; roomed.push(p); } p.matrixAutoUpdate = m.matrixAutoUpdate; m.parent.add(p); }
    function piece(i) { const c = new THREE.BufferGeometry(), a = J.subarray(3 * from[i], 3 * (from[i] + count[i])); for (const [k, w] of Object.entries(g.attributes)) c.setAttribute(k, w); c.setIndex(new THREE.BufferAttribute(a, 1)); box.makeEmpty(); for (const q of a) box.expandByPoint(v.fromArray(P, 3 * q)); c.boundingBox = box.clone(); c.boundingSphere = box.getBoundingSphere(new THREE.Sphere()); geos.push(c); return c; }
  }
  const opened = open(base + name + '.glow').then(read); opened.catch(() => {});
  /** the pictures a material of its head wears: [where it wears it, its name, is it a colour] */
  const worn = d => [['map', d.map, true], ...(o.flat ? [] : [['normalMap', d.nmap, false]]), ['roughnessMap', d.rmap, false], ['emissiveMap', d.emap, true]].filter(w => w[1]);
  async function build() {
    const { head: h, buf, at } = await opened; if (dead) return; head = h;
    for (const i of new Set(h.meshes.filter(q => !o.only || o.only(q, h)).map(q => q.mat))) for (const [, f, srgb] of worn(h.mats[i])) pic(f, { srgb, repeat: !h.mats[i].clamp }).catch(() => {});      // (asked for before the shapes are unpacked, which takes the machine a while)
    const made = new Map(), of = (q, k, T, c, n = q.nv) => (q.z || '').includes(k) ? unstep(buf, at + q[k], T, n, c) : new T(buf, at + q[k], n * c);
    for (const n of h.nodes) { const g = new THREE.Group(); g.name = n.name; g.position.set(...n.at); g.userData.node = n; group.add(g); nodes.push(g); }
    for (const q of h.meshes) {
      if (o.only && !o.only(q, h)) continue;
      const g = new THREE.BufferGeometry(), P = new Float32Array(q.nv * 3), p = of(q, 'p', Uint16Array, 3), [x0, y0, z0, x1, y1, z1] = q.box, s = [(x1 - x0) / 65535, (y1 - y0) / 65535, (z1 - z0) / 65535];
      for (let i = 0; i < P.length; i += 3) { P[i] = x0 + p[i] * s[0]; P[i + 1] = y0 + p[i + 1] * s[1]; P[i + 2] = z0 + p[i + 2] * s[2]; }
      const uv = new Float32Array(q.nv * 2), u = of(q, 'u', Uint16Array, 2), [u0, v0, u1, v1] = q.uvb; for (let i = 0; i < uv.length; i += 2) { uv[i] = u0 + u[i] / 65535 * (u1 - u0); uv[i + 1] = v0 + u[i + 1] / 65535 * (v1 - v0); }
      if (o.lift) { const n = q.node >= 0 ? h.nodes[q.node].at : [0, 0, 0]; for (let v = 0; v < P.length; v += 3) P[v + 1] += o.lift(P[v] + n[0], P[v + 2] + n[2]); }
      g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(of(q, 'n', Int8Array, 4), 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
      g.setAttribute('aLm', new THREE.BufferAttribute(of(q, 'l', Uint16Array, 2), 2, true)); g.setAttribute('aVl', new THREE.BufferAttribute(new Uint8Array(q.nv * 3), 3, true));
      if (q.k != null) g.setAttribute('color', new THREE.BufferAttribute(of(q, 'k', Uint8Array, 3), 3, true)); if (q.w != null) g.setAttribute('aSway', new THREE.BufferAttribute(of(q, 'w', Uint8Array, 1), 1, true));
      const I = of(q, 'i', q.nv > 65535 ? Uint32Array : Uint16Array, 1, q.ni), kept = o.trim ? o.trim(h.mats[q.mat].id, P, I) : I; if (!kept.length) { g.dispose(); continue; }      // (trim: which of its faces are drawn, where the place lays part of that itself)
      g.setIndex(new THREE.BufferAttribute(kept, 1)); tips(g.attributes.normal.array, 4, 127, P, g.index.array); g.computeBoundingSphere(); g.computeBoundingBox(); geos.push(g);
      const key = q.mat + '|' + (q.zone || ''); if (!made.has(key)) made.set(key, material(h.mats[q.mat], q.zone || ''));
      const m = new THREE.Mesh(g, made.get(key)); m.name = `${name} ${h.mats[q.mat].id}`; m.userData.q = q; m.matrixAutoUpdate = q.node >= 0; m.castShadow = m.receiveShadow = false; if (h.mats[q.mat].alpha === 'blend' || h.mats[q.mat].opacity != null) m.renderOrder = 2;
      (q.node >= 0 ? nodes[q.node] : group).add(m); meshes.push(m); const size = typeof o.cells === 'function' ? o.cells(q) : o.cells, wide = size && q.ni > (o.least || 60000); if ((wide || o.rooms) && m.renderOrder === 0) parts(m, wide ? size : 0, !wide && q.ni < (o.whole ?? 48000));      // (a small mesh is not cut: it is drawn where any of its rooms shows)
    }
    for (const z of h.zones || []) { const q = zoneOf(z.id); q.uEye0.value.set(...z.eye); q.uBox0.value.set(...z.lo); q.uBox1.value.set(...z.hi); if (z.turn) q.uTurn.value.set(Math.cos(z.turn * Math.PI / 180), Math.sin(z.turn * Math.PI / 180)); if (z.step) q.uStep.value.set(...z.step); }      // (turn: how far, in degrees, what it stands in is turned about the eye; lo and hi are then measured along its own walls, from the eye)
    if (S && h.mats.some(liesAs)) await Promise.all([['tPlan', S.map, { srgb: false, repeat: false, flip: false }], ['tSoil', S.soil, {}], ['tMass', S.leaf, {}]].map(([k, f, opt]) => pic(f, opt).then(t => { soil[k].value = t; }).catch(e => console.warn('glow', e.message))));
    await Promise.all(mats.map(async m => {
      const d = m.userData.glow, t = d.tile || [1, 1], w = [];
      const set = (slot, f, srgb) => { w.push(pic(f, { srgb, repeat: !d.clamp }).then(x => { let y = x; if (t[0] !== 1 || t[1] !== 1) { y = x.clone(); y.repeat.set(1 / t[0], 1 / t[1]); y.needsUpdate = true; geos.push(y); } m[slot] = y; }).catch(e => console.warn('glow', e.message))); };
      for (const [slot, f, srgb] of worn(d)) set(slot, f, srgb); if (d.nmap && !o.flat) m.normalScale.set(d.nk ?? 1, d.nk ?? 1);
      await Promise.all(w); m.needsUpdate = true;
    }));
  }
  const built = build();
  /** the light on the corners, three numbers each: green, and red and blue as what they are away from it */
  function corners(v) {
    if (!v.head.steps) return new Uint8Array(v.buf, v.at); const n = head.nv, a = unstep(v.buf, v.at, Uint8Array, n, 3);
    for (let i = 0; i < a.length; i += 3) { a[i] += a[i + 1]; a[i + 2] += a[i + 1]; } return a;
  }
  const sheet = f => { const get = () => picture(base + f + '.webp', { srgb: false, repeat: false, aniso: 1, flip: false }); if (!o.pages) return get(); if (!o.pages.has(f)) o.pages.set(f, get()); return o.pages.get(f); };
  function lightOf(id) {
    if (!lights.has(id)) lights.set(id, Promise.all([opened.then(({ head: h }) => sheet((h.page || name) + '-' + id)), open(base + name + '-' + id + '.glow').then(read), built]).then(async ([page, v]) => { const sun = sol && v.head.sol ? await solOf(id).catch(e => { console.warn('glow', e.message); return null; }) : null; page.generateMipmaps = false; page.minFilter = THREE.LinearFilter; if (head && head.fine) { page.format = THREE.RedFormat; page.unpackAlignment = 1; } return { page, v, sun, on: dead ? null : corners(v) }; }));      // (put away while its light was still on the way: nothing to write it on)
    return lights.get(id);
  }
  let wait = Promise.resolve(), scale = 1, share = 1;
  function setHour(id) {
    hour = id; if (shown === id) return Promise.resolve();
    wait = lightOf(id).then(({ page, v, on, sun }) => {
      if (dead || hour !== id) return; const h = v.head; if (sol) { const q = h.sol && sun ? h.sol : null; sol.tSol.value = q ? sun : null; sol.uSolC.value.set(...(q ? q.c : [0, 0, 0])); if (q) { sol.uSolAt.value.set(q.at[0], q.at[1], 1 / (q.at[2] - q.at[0]), 1 / (q.at[3] - q.at[1])); } } U.tGlow.value = page; scale = h.scale / (2 ** RANGE - 1); U.uGlow.value = scale * share; for (const [n, z] of zones) z.uGlowRef.value = (h.refs && h.refs[n]) || h.ref; shown = id; eyes = h.eye || null; boxes = h.box || null; whites = h.white || null;
      for (const m of meshes) { const q = m.userData.q, a = m.geometry.attributes.aVl; a.array.set(on.subarray(q.v0 * 3, (q.v0 + q.nv) * 3)); a.needsUpdate = true; }
      for (const m of mats) { const d = m.userData.glow; if (d.lamp) { const k = (h.lamps || {})[d.lamp] ?? 0; m.emissiveIntensity = k; } }
      if (!o.quiet) group.visible = true; if (o.onHour) o.onHour(id, h);
    });
    return wait;
  }
  if (hour) setHour(hour);
  return {
    group, nodes, get head() { return head; }, get hour() { return shown; }, /** how open a camera is in each room, as the hour's light says */ get eyes() { return eyes; }, /** where each of those rooms lies */ get boxes() { return boxes; }, /** … and how it balances its white there */ get whites() { return whites; }, meshes, mats, zones, setHour, settled: () => wait, built,
    /** the light of another hour, fetched ahead of its time */
    ahead: id => lightOf(id).catch(() => {}),
    tick(dt) { U.uTime.value += dt; },
    /** it stands so much higher than it was made: its rooms' mirrors know it (the group itself is moved by whoever holds it) */
    raised(dy) { for (const z of zones.values()) for (const u of [z.uEye0, z.uBox0, z.uBox1]) if (u !== z.uEye0 || z.uBox1.value.x > z.uBox0.value.x) u.value.y += dy; },
    /** which of its rooms are drawn: [true, false, …] by the numbers o.rooms gives */
    rooms(on) { for (const m of roomed) m.visible = m.userData.rooms.some(r => r < 0 || on[r]); },
    /** nothing of it is drawn that lies farther than so many metres from there (it is looked at again when he has gone a metre or two) */
    upto(x, z, far) { if (near_ && Math.hypot(near_[0] - x, near_[1] - z) < 1.5) return; if (!meshes.length) return; near_ = [x, z]; group.traverse(m => { const b = m.isMesh && m.geometry.boundingBox; if (b) m.visible = Math.hypot(Math.max(b.min.x - x, 0, x - b.max.x), Math.max(b.min.z - z, 0, z - b.max.z)) < far; }); },
    /** how much of its own light it shows (1: all of it) */
    dim(k) { share = k; U.uGlow.value = scale * share; },
    /** each zone's surroundings: the room as it is now, drawn from its middle (after an hour's light has come). hide: what should not be in the picture.
        only: the name of one room: its picture alone is drawn and given back (a render target, the caller's to keep and to put away), for every set that has a part of that room to `wear` */
    mirror(renderer, scene, hide = [], only = null) {
      const pm = new THREE.PMREMGenerator(renderer), was = hide.map(x => x.visible), tone = renderer.toneMapping, sh = renderer.shadowMap.autoUpdate; hide.forEach(x => { x.visible = false; }); renderer.toneMapping = THREE.NoToneMapping;
      let one = null; for (const [id, z] of zones) {
        if (!(z.uBox1.value.x > z.uBox0.value.x) || (only !== null && id !== only)) continue; const cube = new THREE.WebGLCubeRenderTarget(256, { type: THREE.HalfFloatType, generateMipmaps: false }), cam = new THREE.CubeCamera(0.05, 400, cube); cam.position.copy(z.uEye0.value); const k = z.uMirror.value; z.uMirror.value = 0.6; CAP.value = 30 * z.uGlowRef.value; cam.update(renderer, scene); CAP.value = 1e6; z.uMirror.value = k;
        const rt = pm.fromCubemap(cube.texture); cube.dispose(); if (only !== null) { one = rt; continue; } if (z.env) z.env.dispose(); z.env = rt; for (const m of z.mats) { m.envMap = rt.texture; m.needsUpdate = true; }
      }
      hide.forEach((x, i) => { x.visible = was[i]; }); renderer.toneMapping = tone; renderer.shadowMap.autoUpdate = sh; pm.dispose(); return one;
    },
    /** what shines in the room `id` returns this picture of it (one that mirror(…, id) of this set or of another drew) */
    wear(id, texture) { const z = zones.get(id); if (z) for (const m of z.mats) { if (!m.envMap !== !texture) m.needsUpdate = true; m.envMap = texture; } },
    dispose() { dead = true; for (const g of geos) g.dispose(); for (const m of mats) m.dispose(); for (const z of zones.values()) if (z.env) z.env.dispose(); if (!o.pics) for (const p of pics.values()) p.then(t => t.dispose(), () => {}); if (!o.pages) for (const l of lights.values()) l.then(x => x.page.dispose(), () => {}); if (!o.sols) for (const t of sols.values()) t.then(x => x.dispose(), () => {}); group.removeFromParent(); },
  };
}
