/* A city of streets: its houses, ground, trees and poles in squares of 200 m round whoever walks there.

   The numbers of a square (footprints, heights, which side looks on what, roadways, walks, water, trees) are a few
   kilobytes; a Worker (work.js) makes of them what is drawn, with the light each corner gets, by the rules the region
   gives (which parts of the kit a kind of house is put together from). From afar a front is a picture of its parts, straight
   on; within NEAR metres the same parts stand there as they are built. Nothing here knows Hà Nội: the region hands in
   { base, rules, hours, … } (places/ha-noi/city.js).

   What it gives: { group, tick(dt, x, z, y), setHour(id), settled(x, z, r), walk (a walk zone as foot.js asks for: free, floor,
   ready, near …), nameAt(x, z), lightAt(x, z), give(id, ring) and dress(object): a building made by hand in its place, plant(id, rows): trees of its own, stats } */
import * as THREE from 'three';
import { cityWork } from './work.js';
import { ears } from './ears.js';
import { WHITE } from '../glow.js';
import { SHADE, leafShade } from './shade.js';
import { yearly } from './quarter.js';
import { RISE, land, readRelief, riser, riseUniforms } from './relief.js';
import { ahead, take } from '../ahead.js';
import { handed } from './handed.js';

const TS = 200, CELL = 20, CN = TS / CELL, GROUND = -13.4;
const key = (i, j) => i + '_' + j;

/* ── one light for all of it: what the sky gives to a face that looks each way, the sun of the hour, the lamps ── */
const LIGHT = /* glsl */`
uniform vec3 uUp, uN, uE, uS, uW, uSunA, uSunB, uLamp, uWhite; uniform float uGlow, uWet, uDry;
vec3 skyOn(vec3 n) { vec3 q = n * n; return q.x * (n.x > 0.0 ? uE : uW) + q.y * (n.y > 0.0 ? uUp : (uN + uE + uS + uW) * 0.11) + q.z * (n.z > 0.0 ? uS : uN); }
// what a face gets of the sky it sees, and of the walls round it that see more: as it came out when the estate's street was traced (data/city/make/lightfit.py)
float openTo(float x, float up) { return min(1.25, 0.02 + x * (1.3 - 0.25 * max(up, 0.0))); }
// two rooms in three are lit by a tube, the third by a bulb
vec3 lampOf(float g) { return mod(floor(g * 255.0 + 0.5), 3.0) < 0.5 ? vec3(1.0, 0.72, 0.42) : vec3(0.80, 0.96, 0.98); }
${SHADE}
vec3 lightOf(vec4 l, vec3 n) { return ((skyOn(n) * openTo(l.x, n.y) + (uSunA + uSunB) * 0.035 * min(1.0, l.x * 2.0)) * leafSun.z + uSunA * l.y * leafSun.x + uSunB * l.z * leafSun.y + leafGlow * max(l.y, l.z) + uLamp * l.w) * uWhite; }
`;
const END = /* glsl */`
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
`;
const F_TOP = /* glsl */`precision highp float; precision highp sampler2DArray; layout(location = 0) out highp vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
#define varying in
#define texture2D texture
#include <common>
#include <fog_pars_fragment>
`;
const V_TOP = /* glsl */`
#define varying out
#include <common>
#include <fog_pars_vertex>
${RISE}`;

/** a sheet of cells → the layers of an array of pictures (and, from `mask`'s red, their fourth channel) */
async function bitmap(url) { const r = await take(url); if (!r.ok) throw new Error(url + ' ' + r.status); return createImageBitmap(await r.blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); }
function cells(img, size, per, n, pad = 0) {                                     // (pad: so many pixels of its own other side lie round each cell)
  const c = document.createElement('canvas'), out = new Uint8Array(size * size * 4 * n), rows = Math.ceil(n / per), P = size + 2 * pad; c.width = P * per; c.height = P * rows; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0);
  for (let k = 0; k < n; k++) { const p = g.getImageData((k % per) * P + pad, Math.floor(k / per) * P + pad, size, size).data, o = k * size * size * 4; for (let y = 0; y < size; y++) out.set(p.subarray(y * size * 4, (y + 1) * size * 4), o + (size - 1 - y) * size * 4); }
  return out;
}
/** a cell that is laid many times over: its outermost rows are what the sheet's packing let in from its neighbours; they take what lies further in */
function mend(a, size, k) { const o = k * size * size * 4, at = (x, y) => o + 4 * (y * size + x), n = 3; for (let y = 0; y < size; y++) for (let e = 0; e < n; e++) for (let c = 0; c < 3; c++) { a[at(e, y) + c] = (a[at(n + e, y) + c] * (e + 1) + a[at(size - 1 - n - e, y) + c] * (n - e)) / (n + 1); a[at(size - 1 - e, y) + c] = (a[at(size - 1 - n - e, y) + c] * (e + 1) + a[at(n + e, y) + c] * (n - e)) / (n + 1); } for (let x = 0; x < size; x++) for (let e = 0; e < n; e++) for (let c = 0; c < 3; c++) { a[at(x, e) + c] = (a[at(x, n + e) + c] * (e + 1) + a[at(x, size - 1 - n - e) + c] * (n - e)) / (n + 1); a[at(x, size - 1 - e) + c] = (a[at(x, size - 1 - n - e) + c] * (e + 1) + a[at(x, n + e) + c] * (n - e)) / (n + 1); } }
/** the outermost two rows of a cell, where the sheet's packing let its neighbours' colour in: as the third */
function hem(a, size, k) { const o = k * size * size * 4, at = (x, y) => o + 4 * (y * size + x), m = size - 1; for (let i = 0; i < size; i++) for (let e = 0; e < 2; e++) for (let c = 0; c < 3; c++) { a[at(e, i) + c] = a[at(2, i) + c]; a[at(m - e, i) + c] = a[at(m - 2, i) + c]; } for (let i = 0; i < size; i++) for (let e = 0; e < 2; e++) for (let c = 0; c < 3; c++) { a[at(i, e) + c] = a[at(i, 2) + c]; a[at(i, m - e) + c] = a[at(i, m - 2) + c]; } return a; }
function layers(data, size, n, srgb, aniso = 4) { const t = new THREE.DataArrayTexture(data, size, size, n); t.format = THREE.RGBAFormat; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = aniso; t.needsUpdate = true; return t; }
function plain(img, { srgb = true, aniso = 4, repeat = false } = {}) { const t = new THREE.Texture(img); t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.flipY = false; t.wrapS = t.wrapT = repeat ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; t.anisotropy = aniso; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t; }

export async function makeCity({ base, rules, resolve, hours, fronts = null, when = null, era = null, reach = 620, nearReach = 34, lamps = [], ghost = null, soft = [], drawn = null, relief = null, onError = e => console.warn('city:', e) }) {
  const group = new THREE.Group(); group.name = 'city'; group.matrixAutoUpdate = false;
  const json = f => take(base + f).then(r => { if (!r.ok) throw new Error(f + ' ' + r.status); return r.json(); }), bytes = f => take(base + f).then(r => { if (!r.ok) throw new Error(f + ' ' + r.status); return r.arrayBuffer(); });
  const [index, kit, high] = await Promise.all([json('index.json'), json('kit.json'), relief ? readRelief(base + relief) : null]), rise = land.rise = riser(high); land.known = true;      // (high: where the ground has heights of its own: relief.js)
  const R = resolve(rules, kit);

  /* ── the Worker: it learns what it has to know while the pictures come ── */
  let uid = 0; const waits = new Map(), src = `const W=(${cityWork})((${ears})());onmessage=async e=>{const m=e.data;try{const r=await W[m.do](m);const x=[],see=o=>{if(!o||typeof o!=='object')return;if(o.buffer instanceof ArrayBuffer){if(!x.includes(o.buffer))x.push(o.buffer);return;}if(!Array.isArray(o))for(const v of Object.values(o))see(v);};see(r);postMessage({no:m.no,r},x);}catch(err){postMessage({no:m.no,err:String(err&&err.stack||err)});}};`;
  const worker = new Worker(URL.createObjectURL(new Blob([src], { type: 'text/javascript' }))); worker.onmessage = e => { const w = waits.get(e.data.no); waits.delete(e.data.no); if (w) e.data.err ? w[1](new Error(e.data.err)) : w[0](e.data.r); };
  const ask = m => new Promise((ok, bad) => { const no = ++uid; waits.set(no, [ok, bad]); worker.postMessage({ ...m, no }); });      // (no: the question's number; id, where a question has one, is whose ground or whose building it is about)
  const suns = ['sang', 'chieu'].map(h => (hours[h] && hours[h].sun ? hours[h].sun.dir : [0, -1, 0]));
  const born = (drawn ? bytes(drawn).catch(() => null) : Promise.resolve(null)).then(known => ask({ do: 'init', base, kit, rules: R, suns, lamps, ghost, soft, fronts, drawn: known, relief: high, index: { blocks: index.blocks } })); born.catch(() => {});
  const more = Promise.all(Object.entries(R.grounds || {}).map(([k, f]) => bitmap(base + f).then(b => [+k, b], () => null)));      // (R.grounds: { 42: a file }: single grounds that came later, each for a free cell of the sheet)
  const n = kit.mods.length, [day, mask, nig, brd, gnd] = await Promise.all(['kit.webp', 'kit-mask.webp', 'kit-night.webp', 'boards.webp', 'ground.webp'].map(f => bitmap(base + f)));
  const S = kit.cell, A = cells(day, S, kit.per, n), B = cells(mask, S, kit.per, n); for (let i = 0; i < S * S * n; i++) A[4 * i + 3] = B[4 * i + 2] > 127 ? 0 : 40 + B[4 * i] * 215 / 255;                                              // (0: nothing there; from 40 up: how much of the house's paint it takes)
  kit.mods.forEach((m, k) => { if (m.k === 'x') mend(A, S, k); });
  const G = cells(nig, S / 2, kit.per, n); { const h = S / 2; for (let k = 0; k < n; k++) for (let y = 0; y < h; y++) for (let x = 0; x < h; x++) G[4 * (k * h * h + y * h + x) + 3] = B[4 * (k * S * S + 2 * y * S + 2 * x) + 1]; }
  const tSkin = layers(A, S, n, true, 8), tNight = layers(G, S / 2, n, true, 2), tBoards = plain(brd, { aniso: 8 }), pG = gnd.width / 4, nG = Math.max(4 * Math.round(gnd.height / pG), 1 + Math.max(0, ...Object.keys(R.grounds || {}).map(Number))), gd = cells(gnd, 512, 4, nG, (pG - 512) / 2); for (const q of await more) if (q && q[0] < nG) gd.set(cells(q[1], 512, 1, 1, (q[1].width - 512) / 2), q[0] * 512 * 512 * 4); for (let k = 0; k < nG && pG === 512; k++) hem(gd, 512, k); const tGround = layers(gd, 512, nG, true, 8);
  let tMats = null, tKit = null;                                                  // (what the near shapes wear comes later)
  await born; await ask({ do: 'grounds', n: nG });
  /** which stretch of fronts.json a day lies in */
  const stretchOf = d => { if (!fronts || !d) return 0; const k = fronts.until.findIndex(u => !u || d <= u); return k < 0 ? fronts.until.length - 1 : k; }, shutOn = d => !!(d && fronts && fronts.shut && fronts.shut.days.some(([a, b]) => d >= a && d <= b)); let stretch = 0, shut = false;
  const nearThere = Promise.all([bytes('kit.bin').then(near => ask({ do: 'init', base, kit, rules: R, suns, index: { blocks: index.blocks }, relief: high, near })), bitmap(base + 'kit-mats.webp'), bitmap(base + 'kit-light.webp')]).then(([, m, l]) => { tMats = layers(cells(m, 512, 4, kit.mats.length), 512, kit.mats.length, true, 8); tKit = plain(l, { srgb: false, aniso: 1 }); UN.tMats.value = tMats; UN.tKit.value = tKit; return true; });
  nearThere.catch(onError);

  /* ── what it all wears ── */
  const V3 = () => ({ value: new THREE.Vector3() }), U = { ...riseUniforms(high), uUp: V3(), uN: V3(), uE: V3(), uS: V3(), uW: V3(), uSunA: V3(), uSunB: V3(), uLamp: V3(), uGlow: { value: 0 }, uWet: { value: 0 }, uDry: { value: 0 }, uWhite: WHITE, uTime: { value: 0 }, tSkin: { value: tSkin }, tNight: { value: tNight }, tBoards: { value: tBoards }, tGround: { value: tGround }, uNear: { value: new Int32Array(4) }, uFade: { value: 1 }, uPlain: { value: Math.max(0, kit.mods.findIndex(m => m.k === 'x')) }, fogColor: { value: new THREE.Color() }, fogNear: { value: 1 }, fogFar: { value: 1e4 } };
  /* the trees' shade: whoever draws the trees (things.js) says where they stand */
  const shade = leafShade(suns, (x, z, r, put) => { for (const t of things) if (t.crowns) t.crowns(x, z, r, put); }, { woods: () => things.find(t => t.casters) || null, which: () => (U.uSunA.value.x > 0 ? 0 : U.uSunB.value.x > 0 ? 1 : -1), rise }); Object.assign(U, shade.U); group.add(shade.beat);
  const farMat = new THREE.ShaderMaterial({ name: 'city far', glslVersion: THREE.GLSL3, fog: true, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1, uniforms: U, vertexShader: V_TOP + /* glsl */`
    in vec4 at; in vec2 pic; in vec4 lit, col, nor; out vec2 vUv; out vec4 vLit; out vec3 vTint, vN, vW; flat out float vLay, vGlow; uniform highp int uNear[4];
    void main() {
      vUv = pic / 256.0; vLit = lit; vTint = col.rgb * col.rgb; vLay = floor(col.a * 255.0 + 0.5); vN = nor.xyz; vGlow = at.w / 255.0; int c = int(floor(nor.w * 127.0 + 0.5));
      vec3 p = at.xyz / 50.0; p.y += ${GROUND.toFixed(1)}; vec4 mvPosition = modelViewMatrix * vec4(p, 1.0); if (vLay > 249.5) mvPosition.xyz *= 0.992; vW = (modelMatrix * vec4(p, 1.0)).xyz; gl_Position = projectionMatrix * mvPosition;
      if (c >= 0 && ((uNear[c >> 5] >> (c & 31)) & 1) == 1 && vLay < 249.5) gl_Position = vec4(2.0, 2.0, 2.0, 0.0);
      #include <fog_vertex>
    }`, fragmentShader: F_TOP + /* glsl */`
    uniform sampler2DArray tSkin, tNight; uniform sampler2D tBoards; uniform float uPlain; in vec2 vUv; in vec4 vLit; in vec3 vTint, vN, vW; flat in float vLay, vGlow; ${LIGHT}
    void main() {
      vec3 n = normalize(vN); underLeaves(vW, n); vec3 l = lightOf(vLit, n), c;
      if (vLay > 249.5) { c = texture(tBoards, vUv).rgb; c = c * l + c * uGlow * vGlow * 0.8; }
      else {
        vec4 t = texture(tSkin, vec3(vUv, vLay)), e = texture(tNight, vec3(vUv, vLay)); if (t.a < 0.08) discard; t.a = clamp((t.a - 0.157) / 0.843, 0.0, 1.0); if (vLay > uPlain - 0.5) t.rgb *= 0.68 + 0.76 * texture(tSkin, vec3(vUv * 4.7 + 0.31, vLay)).g; c = t.rgb * mix(vec3(1.0), vTint, t.a) * l;
        // a pane gives back the sky it faces, more of it the flatter one looks along it
        vec3 v = normalize(cameraPosition - vW); float f = 0.05 + 0.75 * pow(1.0 - clamp(dot(v, n), 0.0, 1.0), 4.0); c = mix(c, (uUp * 0.35 + skyOn(n) * 0.75) * uWhite * (0.25 + 0.75 * vLit.x), f * e.a);
        c += e.rgb * 2.0 * mix(vec3(1.0), lampOf(vGlow), e.a) * uGlow * vGlow;
      }
      gl_FragColor = vec4(c, 1.0); ${END}
    }` });
  const groundMat = (light, spill, shade, hole) => new THREE.ShaderMaterial({ name: 'city ground', glslVersion: THREE.GLSL3, fog: true, defines: { ...(shade ? { SHADE: 1 } : {}), ...(hole ? { HOLE: 1 } : {}) }, polygonOffset: !!hole, polygonOffsetFactor: 1, polygonOffsetUnits: 3, uniforms: { ...U, tLight: { value: light }, tSpill: { value: spill }, tShade: { value: shade }, tHole: { value: hole } }, vertexShader: V_TOP + /* glsl */`
    in vec4 nor; out vec3 vP, vN, vW; flat out float vLay; void main() { vP = position; vN = nor.xyz; vLay = floor(nor.w * 127.0 + 0.5); vec4 mvPosition = modelViewMatrix * vec4(position, 1.0); vW = (modelMatrix * vec4(position, 1.0)).xyz;
      /* what lies on something else a hair's breadth higher (kerbstones 17 on the walk, dust 18, lines 10, mended squares 19 on the roadway, tiles 21 let into a walk) is drawn a little nearer to the eye than it is: where the ground is uneven the two follow it each in its own corners */
      float over = vLay > 16.5 && vLay < 18.5 ? 0.010 : vLay == 10.0 || vLay == 19.0 || vLay == 21.0 ? 0.016 : 0.0; gl_Position = projectionMatrix * vec4(mvPosition.xyz * (1.0 - min(0.02, over / max(0.4, cameraPosition.y - vW.y))), 1.0);
      #include <fog_vertex>
    }`, fragmentShader: F_TOP + /* glsl */`
    uniform sampler2DArray tGround; uniform sampler2D tLight, tSpill, tShade; uniform float uTime; in vec3 vP, vN, vW; flat in float vLay; ${LIGHT}
    #ifdef HOLE
    uniform sampler2D tHole;
    #endif
    void main() {
      #ifdef HOLE
      if (texture(tHole, vP.xz / 200.0).r > 0.8) discard;                      // the ground a building brings itself (a little less of it: no seam shows)
      #endif
      vec3 n = normalize(vN); vec2 run = normalize(vec2(-vN.z, vN.x) + 1e-6); float dust = vLay > 17.5 && vLay < 18.5 ? clamp(length(vN.xz) * 3.0, 0.0, 1.0) : 0.0; bool ochre = vLay == 10.0 && length(vN.xz) > 0.15; if ((vLay > 15.5 || ochre) && n.y > 0.85) n = vec3(0.0, 1.0, 0.0);      // (a kerb's pieces lean a little the way it faces: that says which way it runs, and how near it is)
      vec4 l = texture(tLight, (vP.xz / 4.0 + 0.5) / 51.0);
      #ifdef SHADE
      { // under trees: less of the sky, and of the sun only what finds its way through the leaves
        vec2 s = texture(tShade, vP.xz / 200.0).rg; leafRough = 1.0 - s.g; underLeaves(vW, n); leafSun.z = 1.0; l.x *= s.r; l.z *= mix(1.0, s.r, 0.8);
      }
      #else
      underLeaves(vW, n);
      #endif
      vec3 c, L = lightOf(l, n); if (uGlow > 0.0) L += vec3(1.0, 0.98, 0.92) * (texture(tSpill, vP.xz / 200.0).r * 0.64 * uGlow * 3.0) * uWhite;                // (0.64: 255 / 400, work.js spillOf)
      if (vLay > 99.5) {                                                        // a canal of the town: black-green, thick, hardly a ripple; what it gives back is its own banks, and far along it a dull sky
        vec3 v = normalize(cameraPosition - vW); float rp = texture(tGround, vec3(vW.xz * vec2(0.31, 0.22) + vec2(uTime * 0.004, uTime * 0.002), 11.0)).r + texture(tGround, vec3(vW.zx * vec2(0.83, 0.57) - vec2(uTime * 0.003, 0.0), 11.0)).r - 1.0, scum = smoothstep(0.52, 0.80, 0.6 * texture(tGround, vec3(vW.xz * 0.11 + uTime * 0.0008, 11.0)).r + 0.4 * texture(tGround, vec3(vW.zx * 0.47, 11.0)).r);
        float f = 0.025 + 0.80 * pow(1.0 - clamp(v.y + rp * 0.030, 0.0, 1.0), 5.0), hz = v.y + rp * 0.03; vec3 sky = (uUp * 0.45 + (uN + uE + uS + uW) * 0.25) * uWhite * vec3(0.46, 0.47, 0.42); c = mix(vec3(0.026, 0.031, 0.016), vec3(0.052, 0.058, 0.030), scum) * L + mix(vec3(0.055, 0.062, 0.038) * L, sky, 0.62 * smoothstep(0.03, 0.30, hz)) * f;
      } else if ((vLay > 3.5 && vLay < 4.5) || (vLay > 97.5 && vLay < 98.5)) {      // water: green-grey where one looks down into it (the Red River, 98: red-brown with silt, duller and greyer in the dry months); farther off it mirrors, first the pale sky low over the houses, then the other bank with its trees
        vec3 v = cameraPosition - vW; float off = length(v), calm = 1.0 - 0.94 * smoothstep(12.0, 70.0, off), w = (sin(vW.x * 1.7 + uTime * 0.9 + sin(vW.z * 0.9 + uTime * 0.5) * 1.3) * 0.5 + sin(vW.z * 2.3 - uTime * 0.7 + vW.x * 0.6) * 0.5) * calm; v /= off;
        vec2 air = vec2(texture(tGround, vec3(vW.xz * vec2(0.017, 0.011) + uTime * 0.0012, 11.0)).r, texture(tGround, vec3(vW.zx * vec2(0.043, 0.029) - uTime * 0.0017, 11.0)).r) - 0.5, q = vW.xz + 3.0 * air;                  // (where a breath of wind lies on it)
        float rp = (texture(tGround, vec3(q * vec2(0.42, 0.27) + vec2(uTime * 0.016, uTime * 0.007), 11.0)).r + texture(tGround, vec3(q.yx * vec2(0.71, 1.13) + vec2(uTime * 0.012, -uTime * 0.021), 11.0)).r - 1.0) * calm;          // (the small ripples: a picture of nothing in particular, twice over itself, pushed about a little so that it never comes back in rows; far off they melt together)
        float f = 0.03 + 0.97 * pow(1.0 - clamp(v.y + w * 0.02 + rp * 0.07, 0.0, 1.0), 5.0), hz = v.y + w * 0.012 + rp * 0.075, open = max(smoothstep(0.012, 0.085, hz + 0.05 * (air.x + air.y)), smoothstep(90.0, 330.0, off));                                             // (water one sees three hundred metres off is a great lake's, and its bank a mere line)
        vec3 body = vec3(0.050, 0.086, 0.054), far_ = vec3(0.058, 0.078, 0.052) * L; if (vLay > 97.5) { float silt = texture(tGround, vec3(q * vec2(0.013, 0.021) - uTime * vec2(0.0016, 0.0013), 11.0)).r + 0.5 * texture(tGround, vec3(q.yx * vec2(0.057, 0.041) - uTime * vec2(0.0031, 0.0037), 11.0)).r - 0.75; body = mix(vec3(0.225, 0.130, 0.068), vec3(0.158, 0.112, 0.070), uDry) * (1.0 + 0.45 * silt); far_ = mix(body * L, far_, 0.45); }
        vec3 sky = (uUp * 0.6 + (uN + uE + uS + uW) * 0.25) * uWhite * vec3(0.50, 0.54, 0.52) * (1.0 + 0.8 * exp(-5.0 * max(hz, 0.0))); c = body * L * (1.0 - f) + mix(far_, sky, open) * f * (0.96 + 0.08 * w);
        if (uGlow > 0.0) { float a = atan(v.x, v.z) * 46.0 + w * 0.10, i = floor(a), h1 = fract(sin(i * 12.9898) * 43758.5453), h2 = fract(sin(i * 78.233) * 24634.6345), e = fract(a) - 0.5; c += mix(vec3(1.0, 0.62, 0.30), vec3(0.85, 0.92, 1.0), step(0.6, h2)) * step(0.55, h1) * exp(-e * e * 26.0) * smoothstep(0.004, 0.02, hz) * exp(-hz * (14.0 + 30.0 * h2)) * f * uGlow * uWhite * 0.9; }                // (and by night its lamps, drawn out)
      } else {
        float k = vLay; vec2 q = n.y > 0.5 ? vW.xz / 3.0 : vec2((vW.x + vW.z) / 3.0, vW.y / 3.0); if ((k > 15.5 && k < 16.5) || (k > 19.5 && n.y > 0.5)) { if (length(vN.xz) > 0.25) q = vec2(dot(vW.xz, run), dot(vW.xz, vec2(run.y, -run.x))) / 3.0; } else if (k > 29.5 && k < 30.5) q = vec2(dot(vW.xz, run), vW.y) / 3.0; else if (k > 16.5 && k < 17.5) q = vec2(dot(vW.xz, run), n.y > 0.5 ? dot(vW.xz, vec2(run.y, -run.x)) : vW.y) / 3.0;
        c = texture(tGround, vec3(q, k)).rgb; if (ochre) c *= vec3(0.95, 0.60, 0.13);                                         // (a yellow box on the roadway)
        if (k > 17.5 && k < 18.5) { float edge = 1.0 - smoothstep(0.007, 0.018, 0.705 - dust), h = texture(tGround, vec3(vW.xz / 6.3, 11.0)).r, h2 = texture(tGround, vec3(vW.zx / 1.9, 11.0)).r;
          c = mix(mix(texture(tGround, vec3(q, 0.0)).rgb, texture(tGround, vec3(dot(vW.xz, run) / 3.0, dot(vW.xz, vec2(run.y, -run.x)) / 3.0, 33.0)).rgb, edge), c * vec3(0.93, 0.89, 0.82), mix(0.92, 0.74, edge) * clamp(dust * 1.55 - 0.72 * h - 0.34 * h2, 0.0, 1.0)); c *= (1.0 - 0.38 * smoothstep(0.90, 0.985, dust) * smoothstep(0.25, 0.7, h2 * 0.6 + h * 0.5)) * (1.0 - 0.34 * smoothstep(0.86, 1.0, dust)); }      // (the first foot from the kerb is cement, cast in a strip; over both the dust the wheels throw there, a pace wide, more here and less there, and at the kerb's very foot what stays damp)
        else if (n.y > 0.5 && (k == 1.0 || (k > 11.5 && k < 16.5) || k == 20.0 || k == 22.0 || (k > 23.5 && k < 29.5) || k == 31.0 || (k > 33.5 && k < 37.5) || k == 40.0 || k > 41.5)) { float d = smoothstep(0.30, 0.78, 0.62 * texture(tGround, vec3(vW.zx / 8.7 + 0.19, 11.0)).r + 0.42 * texture(tGround, vec3(vW.xz / 2.3, 11.0)).r); c *= mix(vec3(1.0), vec3(0.95, 0.875, 0.755), 0.25 + 0.6 * d); }      // (a walk wears a film of dust, browner than its tiles, thick where nobody treads)
        if (k > 16.5 && k < 17.5) c *= mix(vec3(0.89, 0.83, 0.76), vec3(1.12, 1.07, 1.03), smoothstep(0.25, 0.75, 0.6 * texture(tGround, vec3(vW.xz / 7.1, 11.0)).r + 0.4 * texture(tGround, vec3(vW.zx / 1.3, 11.0)).r));      // (kerbstones as they are after some years of wheels and rain; between how pale they are against the roadway in his pictures of 23/11/2010 and 1/5/2011 and how dirty on 11/10/2014)
        if (k > 16.5 && k < 17.5 && n.y < 0.5) c *= mix(0.90, 0.52, clamp(-n.y * 3.2, 0.0, 1.0));                                    // (their face, dark toward its foot, where little of the sky comes and all the dirt stays: by that line one tells the roadway from what lies beside it)
        if (uDry > 0.0 && k == 38.0) c = mix(c, texture(tGround, vec3(q, 41.0)).rgb, uDry);                       // (the lawn under Kim Mã's old trees is yellow in winter; Liễu Giai's is watered)
        float m = texture(tGround, vec3(vW.zx / 37.0, 11.0)).r;
        #ifdef SHADE
        if (k > ${nG}.5 && k < ${nG + 1}.5) c = mix(c, texture(tGround, vec3(q.yx * 1.07, ${nG}.0)).rgb, smoothstep(0.03, 0.17, texture(tGround, vec3(vW.xz / 23.0 + 0.21, 11.0)).r + 0.4 * (m - 0.5) + 0.05));      // (a grove's floor: grass over most of it, earth where one walks)
        #endif
        float s_ = k < 0.5 || k > 17.5 ? 0.26 : (k > 1.5 && k < 2.5) || k > 15.5 ? 0.36 : 0.56; c *= (1.0 - 0.5 * s_ + s_ * m) * L;
        if (uWet > 0.0 && n.y > 0.5 && (k < 2.5 || k > 5.5)) {                 // rain on it: darker, the sky in it the flatter one looks, most where water stands
          vec3 v = normalize(cameraPosition - vW); float p = smoothstep(0.50, 0.72, texture(tGround, vec3(vW.xz / 11.0, 11.0)).r), f = (0.03 + 0.97 * pow(1.0 - clamp(v.y, 0.0, 1.0), 5.0)) * (0.5 + 0.5 * p); c = c * (1.0 - uWet * (0.26 + 0.16 * p)) + uUp * 0.6 * uWhite * openTo(l.x, 1.0) * f * uWet; }
      }
      gl_FragColor = vec4(c, 1.0); ${END}
    }` });
  const UN = { ...U, tMats: { value: null }, tKit: { value: null } };
  const nearMat = new THREE.ShaderMaterial({ name: 'city near', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: UN, vertexShader: V_TOP + /* glsl */`
    in vec4 nor, col, lit, own; in vec2 pic, lm; out vec2 vUv, vLm; out vec4 vLit; out vec3 vTint, vN, vW, vOwn; flat out float vLay, vKind;
    void main() { vUv = pic / 1024.0; vLm = lm; vLit = lit; vTint = col.rgb * col.rgb; vLay = floor(col.a * 255.0 + 0.5); vN = nor.xyz; vOwn = vec3(own.xy, own.w); vKind = floor(own.z * 255.0 + 0.5); vec4 mvPosition = modelViewMatrix * vec4(position, 1.0); vW = (modelMatrix * vec4(position, 1.0)).xyz; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: F_TOP + /* glsl */`
    uniform sampler2DArray tMats; uniform sampler2D tKit; uniform float uFade; in vec2 vUv, vLm; in vec4 vLit; in vec3 vTint, vN, vW, vOwn; flat in float vLay, vKind; ${LIGHT}
    void main() {
      if (uFade < 1.0 && fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715)))) > uFade) discard;
      if (vKind > 3.5 && !gl_FrontFacing) discard; vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; underLeaves(vW, n); vec4 t = vLay < 254.5 ? texture(tMats, vec3(vUv, vLay)) : vec4(1.0); if (t.a < 0.45) discard;
      vec2 a = vLm.x > 0.9999 ? vOwn.xy : texture(tKit, vLm).rg; a *= a; float open = max(0.09, a.x * 1.3 / 0.65), own = a.y * 2.0; vec3 c = t.rgb * vTint, l = lightOf(vLit, n) * open, o = c * l;
      if (vKind > 1.5 && vKind < 2.5) { vec3 v = normalize(cameraPosition - vW); float f = 0.05 + 0.75 * pow(1.0 - clamp(dot(v, n), 0.0, 1.0), 4.0); o = mix(o, (uUp * 0.35 + skyOn(n) * 0.75) * uWhite * (0.25 + 0.75 * vLit.x) * min(open, 1.0), f); c = lampOf(vOwn.z) * 0.175; }                                              // (own: the room behind the pane as the kit has it, kitbake.py, PANE)
      else if (vKind > 2.5 && vKind < 3.5) o += vec3(6.0) * uGlow * vOwn.z;
      o += c * own * uGlow * vOwn.z * 2.0;
      gl_FragColor = vec4(o, 1.0); ${END}
    }` });

  /* ── the squares ── */
  const tiles = new Map(), has = new Set(index.squares.map(([i, j]) => key(i, j))); if (R.open) for (const l of [R.open.water, R.open.fields]) for (const [j, a, b] of l) for (let i = a; i <= b; i++) has.add(key(i, j));      // (and those out on the water, which the map was not fetched for: work.js, bareSquare)
  const geo = (d, at) => { const q = new THREE.BufferGeometry(); for (const [nm, a, s, nrm] of at) q.setAttribute(nm, new THREE.BufferAttribute(a, s, nrm)); q.setIndex(new THREE.BufferAttribute(d.idx, 1)); return q; };
  const things = [];                                                             // (trees, poles: each { add(tile, items), drop(tile), tick(eye) })
  /** the light on a square's ground as whoever stands there has it: the trees' shade taken off (the ground's own picture has it finer) */
  const shaded = (l, s) => { const o = l.slice(); for (let r = 0; r < 51; r++) for (let c = 0; c < 51; c++) { let a = 0, b = 0; for (const [u, v] of [[0, 0], [-1.5, 0], [1.5, 0], [0, -1.5], [0, 1.5]]) { const i = 2 * (Math.max(0, Math.min(TS - 1, Math.floor(r * 4 + v))) * TS + Math.max(0, Math.min(TS - 1, Math.floor(c * 4 + u)))); a += s[i] / 1275; b += s[i + 1] / 1275; } const i = 4 * (r * 51 + c); o[i] *= a; o[i + 1] *= b; o[i + 2] *= 0.35 + 0.65 * a; } return o; };
  let births = 0;
  /* the last time each square was asked for: the question's number, and when it is answered. The Worker takes the questions one after the other, so a square asked for after it was told of a plot has that plot in it already, and need not be made once more for it (give) */
  const last = new Map();
  /** later: a list; the square is made, and changes places with what stood there only when what it has put on that list is called: several squares, and what they were made anew for, turn in one frame (give) */
  function make(T, later = null) { const done = make_(T, later); done.catch(() => {}); last.set(key(T.i, T.j), { no: uid, done }); return done; }      // (make_ asks before it first waits: uid is that question's number)
  async function make_(T, later) {
    T.born = ++births; const r = await ask({ do: 'square', i: T.i, j: T.j }); if (!r || T.gone || !tiles.get(key(T.i, T.j))) return; const g = new THREE.Group(); g.position.set(T.i * TS, 0, T.j * TS); g.matrixAutoUpdate = false; g.updateMatrix();
    const f = r.far, m = new THREE.Mesh(geo(f, [['at', f.pos, 4, false], ['pic', f.uv, 2, false], ['lit', f.lit, 4, true], ['col', f.col, 4, true], ['nor', f.nor, 4, true]]), farMat); m.geometry.boundingSphere = new THREE.Sphere(new THREE.Vector3(TS / 2, 10, TS / 2), 175); m.matrixAutoUpdate = false; m.onBeforeRender = () => { U.uNear.value = T.near; farMat.uniformsNeedUpdate = true; }; g.add(m);
    const q = r.ground, lt = new THREE.DataTexture(q.light, q.S, q.S, THREE.RGBAFormat); lt.minFilter = lt.magFilter = THREE.LinearFilter; lt.needsUpdate = true; const sp = new THREE.DataTexture(q.spill, TS, TS, THREE.RedFormat); sp.minFilter = sp.magFilter = THREE.LinearFilter; sp.unpackAlignment = 1; sp.needsUpdate = true; const sh = q.shade ? new THREE.DataTexture(q.shade, TS, TS, THREE.RGFormat) : null; if (sh) { sh.minFilter = sh.magFilter = THREE.LinearFilter; sh.unpackAlignment = 1; sh.needsUpdate = true; }
    let ho = null; if (q.hole) { ho = new THREE.DataTexture(q.hole, 400, 400, THREE.RedFormat); ho.minFilter = ho.magFilter = THREE.LinearFilter; ho.unpackAlignment = 1; ho.needsUpdate = true; } const e = new THREE.Mesh(geo(q, [['position', q.pos, 3, false], ['nor', q.nor, 4, true]]), groundMat(lt, sp, sh, ho)); e.geometry.boundingSphere = new THREE.Sphere(new THREE.Vector3(TS / 2, GROUND, TS / 2), 145); e.matrixAutoUpdate = false; g.add(e); g.updateMatrixWorld(true);
    const put = () => {
    const was = tiles.get(key(T.i, T.j)); if (T.gone || !was || was.born > T.born) { m.geometry.dispose(); e.geometry.dispose(); for (const t of [lt, sp, sh, ho]) if (t) t.dispose(); e.material.dispose(); return; }        // (he has gone on, or a newer one of it stands there already)
    if (was !== T) { drop(was); tiles.set(key(T.i, T.j), T); } group.add(g); Object.assign(T, { g, far: m, main: f.main, ground: e, walk: q.walk, hole: q.hole, road: q.road, light: q.shade ? shaded(q.light, q.shade) : q.light, asMapped: r.ways, ways: mended(r.ways, T), ...handed(r), tris: (f.idx.length + q.idx.length) / 3, built: true }); for (const t of things) t.add(T);
    };
    if (later) later.push(put); else put();
  }
  function drop(T) { T.gone = true; const k = key(T.i, T.j); if (tiles.get(k) === T) tiles.delete(k); for (const c of T.cells.values()) if (c.mesh) { c.mesh.removeFromParent(); c.mesh.geometry.dispose(); } if (T.g) { for (const t of things) t.drop(T); T.g.removeFromParent(); T.far.geometry.dispose(); T.ground.geometry.dispose(); T.ground.material.uniforms.tLight.value.dispose(); T.ground.material.uniforms.tSpill.value.dispose(); for (const k of ['tShade', 'tHole']) if (T.ground.material.uniforms[k].value) T.ground.material.uniforms[k].value.dispose(); T.ground.material.dispose(); } }
  const far = (T, x, z) => Math.hypot(Math.max(T.i * TS - x, 0, x - (T.i + 1) * TS), Math.max(T.j * TS - z, 0, z - (T.j + 1) * TS));
  let busy = 0, was = null, wanted = [];
  function look(x, z) {
    for (const [id, q] of holds) if (performance.now() > q.till) { holds.delete(id); was = null; }
    if (!was || Math.hypot(was[0] - x, was[1] - z) > 25) {
      was = [x, z]; wanted = []; const r = Math.ceil(reach / TS), i0 = Math.floor(x / TS), j0 = Math.floor(z / TS);
      for (let i = i0 - r; i <= i0 + r; i++) for (let j = j0 - r; j <= j0 + r; j++) if (has.has(key(i, j)) && !held(i, j)) { const d = far({ i, j }, x, z); if (d < reach) wanted.push([d, i, j]); } wanted.sort((a, b) => a[0] - b[0]);
      for (const T of [...tiles.values()]) if (far(T, x, z) > reach + 160) drop(T);
    }
    while (busy < 2 && wanted.length) { const [, i, j] = wanted.shift(), k = key(i, j); if (tiles.has(k)) continue; const T = { i, j, cells: new Map(), near: new Int32Array(4), built: false }; tiles.set(k, T); busy++; T.ready = make(T).catch(e => { T.failed = true; onError(`square ${k}: ${e.message}`); }).finally(() => { busy--; }); }
  }
  /** what stands on the roofs is drawn only as far as it can be made out: from the street a square's width and a bit, from up among the roofs twice that */
  function plainer(x, z, y) { const r = y > GROUND + 6 ? 440 : 240; for (const T of tiles.values()) { if (!T.built) continue; const less = far(T, x, z) > r; if (T.less !== less) { T.less = less; T.far.geometry.setDrawRange(0, less ? T.main : Infinity); } } }
  /* the near shapes: cells of 20 m, made when the eye comes within nearReach of them and kept a while. They come and go through a sieve of dots, over the flat pictures they stand for */
  const SIFT = 0.35;
  function nearCell(T, c) {
    const N = { mesh: null, on: false, fade: 0 }; T.cells.set(c, N);
    ask({ do: 'near', i: T.i, j: T.j, cells: [c] }).then(r => {
      if (!r || T.gone || T.cells.get(c) !== N) return; if (!r.idx.length) { N.none = true; return; }
      const m = new THREE.Mesh(geo(r, [['position', r.pos, 3, false], ['nor', r.nor, 4, true], ['pic', r.uv, 2, false], ['lm', r.luv, 2, true], ['col', r.col, 4, true], ['lit', r.lit, 4, true], ['own', r.own, 4, true]]), nearMat); m.matrixAutoUpdate = false; m.name = 'near'; m.visible = false; m.geometry.computeBoundingSphere();
      m.onBeforeRender = () => { UN.uFade.value = N.fade; nearMat.uniformsNeedUpdate = true; }; T.g.add(m); m.updateMatrixWorld(true); N.mesh = m;
    }).catch(e => { onError('near ' + e.message); });
  }
  function closer(x, z, dt) {
    if (!tKit) return; const want = [];
    for (const T of tiles.values()) {
      if (!T.built) continue; const d = far(T, x, z); if (d > nearReach && !T.cells.size) continue; T.near.fill(0);
      for (let c = 0; c < CN * CN; c++) {
        const cx = T.i * TS + (c % CN) * CELL, cz = T.j * TS + Math.floor(c / CN) * CELL, q = Math.hypot(Math.max(cx - x, 0, x - cx - CELL), Math.max(cz - z, 0, z - cz - CELL)), C = T.cells.get(c);
        if (!C) { if (q < nearReach) want.push([q, T, c]); continue; }
        C.on = q < nearReach + (C.on ? 5 : 0); if (C.none) { if (q > nearReach + 50) T.cells.delete(c); continue; } if (!C.mesh) continue;
        C.fade = Math.max(0, Math.min(1, C.fade + (C.on ? dt : -dt) / SIFT)); C.mesh.visible = C.fade > 0; if (C.fade === 1) T.near[c >> 5] |= 1 << (c & 31);
        if (q > nearReach + 50) { C.mesh.removeFromParent(); C.mesh.geometry.dispose(); T.cells.delete(c); }
      }
    }
    want.sort((a, b) => a[0] - b[0]); for (const [, T, c] of want) nearCell(T, c);
  }

  /* ── where one may walk, and what the street is called ── */
  const at = (x, z) => tiles.get(key(Math.floor(x / TS), Math.floor(z / TS))), net = (x, z) => { const T = at(x, z); if (!T || !T.built) return 0; const c = Math.floor((x - T.i * TS) * 2), r = Math.floor((z - T.j * TS) * 2); return T.walk[r * 400 + c]; };
  /* … on the ground a building brings with it, by a net of its own, finer and of two floors: { x, z, s: metres a cell, w, h, low, up: Uint8Array, a number a cell: 0 not its ground, 1 closed,
     else (n - 2) * 4 cm - 20 cm over the street }. How high he stands (y) says which floor is meant; where none is given, the lower */
  const nets = new Map(), cellAt = (x, z, y) => {
    for (const q of nets.values()) { const c = Math.floor((x - q.x) / q.s), r = Math.floor((z - q.z) / q.s); if (c < 0 || r < 0 || c >= q.w || r >= q.h) continue; const i = r * q.w + c, a = q.low[i], b = q.up ? q.up[i] : 0; if (!a) continue; const up = GROUND + rise(x, z) - 0.2, A = a > 1 ? up + (a - 2) * 0.04 : NaN, B = b > 1 ? up + (b - 2) * 0.04 : NaN; if (y === undefined || y === null) return A === A ? A : B; const da = Math.abs(A - y), db = Math.abs(B - y); return db < da || A !== A ? (B === B ? B : NaN) : A; }
    return undefined;                                                              // (undefined: no building's ground; NaN: closed)
  };
  /** the same, and a crack between two such grounds, a cell wide, is none: what is open on either side of it is open */
  const over = (x, z, y) => {
    const h = cellAt(x, z, y); if (h !== undefined && h === h) return h; for (const [a, b] of [[0.2, 0], [0, 0.2]]) { const p = cellAt(x + a, z + b, y), q = cellAt(x - a, z - b, y); if (p !== undefined && q !== undefined && Math.abs(p - q) < 0.2) return (p + q) / 2; } return h;
  };
  /** how high one stands on a flight of steps that climbs from one level of the ground to the other (work.js, stepped: the foot by the wall, the head by the wall, the head outside, the foot outside); undefined where there is none */
  const onSteps = (x, z) => { const T = at(x, z); for (const [ax, az, bx, bz, , , dx, dz] of (T && T.flights) || []) { const X = T.i * TS, Z = T.j * TS, ux = bx - ax, uz = bz - az, vx = dx - ax, vz = dz - az, px = x - X - ax, pz = z - Z - az, f = (px * ux + pz * uz) / (ux * ux + uz * uz), g = (px * vx + pz * vz) / (vx * vx + vz * vz); if (f < 0 || f > 1 || g < -0.12 || g > 1) continue; const lo = Math.min(rise(X + ax, Z + az, -1), rise(X + dx, Z + dz, -1)); return lo + (rise(X + bx, Z + bz, 1) - lo) * f; } return undefined; };
  const walk = { free: (x, z, y) => { const h = nets.size ? over(x, z, y) : undefined; return h === undefined ? net(x, z) > 0 : h === h && (y === undefined || y === null || Math.abs(h - y) < 0.62); }, floor: (x, z, y) => { const h = nets.size ? over(x, z, y) : undefined; if (h !== undefined) return h === h ? h : GROUND; const s = onSteps(x, z); return GROUND + (s === undefined ? rise(x, z) + (net(x, z) >= 2 ? 0.13 : 0) : s + 0.13); }, own: (x, z) => nets.size > 0 && cellAt(x, z) !== undefined, turn: 0, lay: (id, q) => { if (q) nets.set(id, q); else if (!nets.delete(id)) return; walk.turn++; }, has: (x, z) => has.has(key(Math.floor(x / TS), Math.floor(z / TS))), ready: (x, z) => { const T = at(x, z); return !has.has(key(Math.floor(x / TS), Math.floor(z / TS))) || !!(T && T.built); } };
  /** the open spot nearest a point, if one lies within r (a spot written down beside a wall) */
  walk.nearest = (x, z, r = 12) => { if (walk.free(x, z)) return [x, z]; for (let d = 0.5; d <= r; d += 0.5) { const n = Math.ceil(d * 8); let best = null; for (let k = 0; k < n; k++) { const a = k / n * 2 * Math.PI, u = x + Math.cos(a) * d, v = z + Math.sin(a) * d; if (walk.free(u, v) && walk.free(u + Math.cos(a) * 0.5, v + Math.sin(a) * 0.5)) { best = [u, v]; break; } } if (best) return best; } return null; };
  function nameAt(x, z, r = 14) {
    let best = '', bd = r; const i0 = Math.floor(x / TS), j0 = Math.floor(z / TS);
    for (let i = i0 - 1; i <= i0 + 1; i++) for (let j = j0 - 1; j <= j0 + 1; j++) { const T = tiles.get(key(i, j)); if (!T || !T.built || far(T, x, z) > r) continue; const u = x - i * TS, v = z - j * TS; for (const [, w, nm, p] of T.ways) if (nm) for (let k = 0; k + 3 < p.length; k += 2) { const ax = p[k], az = p[k + 1], bx = p[k + 2] - ax, bz = p[k + 3] - az, t = Math.max(0, Math.min(1, ((u - ax) * bx + (v - az) * bz) / Math.max(1e-6, bx * bx + bz * bz))), d = Math.hypot(u - ax - bx * t, v - az - bz * t) - w; if (d < bd) { bd = d; best = nm; } } }
    if (!best) for (const g of given.values()) for (const [n, ring] of (g.quarter && g.quarter.named) || []) if (lies(ring, x, z)) return n;      // (no street beside him: what the quarter's ground is called there)
    return best;
  }
  /** the light on the ground there: how much of the sky, sun, sun, lamps (0..1) */
  function lightAt(x, z) { const T = at(x, z); if (!T || !T.built) return null; const u = (x - T.i * TS) / 4, v = (z - T.j * TS) / 4, c = Math.min(49, Math.floor(u)), r = Math.min(49, Math.floor(v)), a = u - c, b = v - r, g = (p, q, m) => T.light[4 * (q * 51 + p) + m] / 255; return [0, 1, 2, 3].map(m => (g(c, r, m) * (1 - a) + g(c + 1, r, m) * a) * (1 - b) + (g(c, r + 1, m) * (1 - a) + g(c + 1, r + 1, m) * a) * b); }
  /** how far an eye opens at that spot: by the light on what stands round it, and never so far that the bright walls go white (the rule the estate's own galleries were given: bake_out.py, eyes) */
  function eyeAt(x, z, d) {
    const h = under(hour), l = [0, 0, 0, 0], lum = c => 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]; if (!h) return null; let n = 0; const q = d ? Math.hypot(d.x, d.z) || 1 : 1;
    // in a narrow lane on a plot of its own he sees by the light of the lane, not by that of the bright yard at its end: the nearer counts more
    const here = d && nets.size && cellAt(x, z) !== undefined ? lightAt(x, z) : null, deep = here ? Math.max(0, Math.min(1, (0.5 - here[0]) / 0.15)) : 0;
    for (const [r, w] of d ? [[0, 1], [7, 1], [16, 1 - 0.6 * deep], [30, 0.7 - 0.5 * deep]] : [[0, 1]]) { const X = x + (d ? d.x / q * r : 0), Z = z + (d ? d.z / q * r : 0), m = lightAt(X, Z), u = m && shade.at(X, Z); if (u) { m[0] *= 1 - 0.6 * u[2]; m[1] *= 1 - u[0]; m[2] *= 1 - u[1]; } if (m) { n += w; for (let k = 0; k < 4; k++) l[k] += m[k] * w; } } if (!n) return null; for (let k = 0; k < 4; k++) l[k] /= n;
    if (d && h.sun) { const s = h.sun.dir, a = Math.max(0, -(s[0] * d.x + s[2] * d.z) / q); l[hour === 'chieu' ? 2 : 1] += a * l[0] * 0.35; }            // (looking away from the sun: at walls it shines on)
    const sides = (lum(h.n) + lum(h.e) + lum(h.s) + lum(h.w)) / 4, sun = h.sun ? lum(h.sun.rgb) * l[hour === 'chieu' ? 2 : 1] : 0;
    const L = h.gain * ((lum(h.up) * 0.5 + sides * 0.5) * Math.min(1.2, 0.02 + l[0] * 1.15) + sun * 0.7 + (h.lamp ? lum(h.lamp) * (l[3] * 0.6 + 0.12) : 0)), v = Math.max(1e-4, 0.36 * L), a = (0.17 / v) ** 0.78, b = 0.82 / (v * 2.4); return Math.min(h.lamp ? 3.2 : 1.7, Math.max(0.012, (h.open || 1) * (1 + 0.5 * deep) * (a ** -3 + b ** -3) ** (-1 / 3)));
  }
  /* ── buildings of their own (README: "A building at its door"): while one stands, the city leaves its own house out there ── */
  const given = new Map(), guests = new Map(); let asked = 0; const inside = (r, x, z) => { let c = false; for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) { const zi = r[2 * i + 1], zj = r[2 * j + 1]; if ((zi > z) !== (zj > z) && x < r[2 * i] + (z - zi) / (zj - zi) * (r[2 * j] - r[2 * i])) c = !c; } return c; };
  /** give(id, ring) — the ground [x, z, x, z, …] is that building's; give(id, null) — the city has it back. A promise: the squares round it stand again as they are to.
      give(id, ring, more) — of whoever brings more than a house:
        ground  true: it lays its own ground there: the city's is cut away, and its walk net closed (engine/city/building.js: `ground`)
        bare    true: it has a pavement of its own: only the city's raised one is cut away, and its walk net closed (`bare`)
      or a stretch of street, with what stood along it on a day:
        stage   which day's: the squares are made anew when it is another
        solid   [{ ring, h }] how high what he puts there is, for the city's light
        lamps   [[x, y, z, strength]] his own street lamps, in place of the city's there
        shut    [ring] where none of the city's may go: a street not yet laid
        street  a ring whose roadway and walks are his as well: nothing stands or is painted there that the city would put (street.js)
        few     how much of the city's traffic there was on that street (1: all of it)
        ways    (w, T) → the way as it was measured, [kind, half its width, name, points in the square's metres], or null: as the map has it, or false: there was none
        bikes   [[x, z, the way it looks (radians from +x to +z), a throw of the dice]] motorbikes that stand there
        people  who stands there, rows as `invite` takes them: they come and go with the stage
      or a plot traced beforehand, the street itself with what stands along it (engine/city/plot.js); `ring` may then be several, [[x, z, …], …]:
        own     its ground is its own, walks and roadway: the city's is not drawn there, and where one walks its own net says (walk.lay); the city's traffic goes on over it
        dark    no traffic lights of the city's stand on it
        tall    how high what stands there is, { x, z, cell, rows } (work.js: ghost)
        cut     the city's houses its edge runs through, and what is left of them (work.js: cuts)
      or a quarter (quarter.js), a ground of several rings with all that lies and grows on it, in the city's own squares and light:
        quarter { rings, plots: outlines of buildings whose place is cleared, squares, trees, lamps, net, masses (work.js: ground), named: [[its name, ring], …], age: { year }: the city's houses as they were then }
        round() called when the nearest five squares stand again */
  async function give(id, ring, more = null) {
    /* the squares a building stands on turn all at once, and the building with them (whoever gives the ground puts it down as soon as this is done): neither its house and the city's one in the other, nor a hole where the one is gone and the other not there. A quarter's are many, and it has no one shape to wait for: each as it comes */
    const Q = more && more.quarter, later = Q || (!ring && more) ? null : []; if (ring && ring.length) given.set(id, { ...more, id, ring }); else if (!given.delete(id)) return; if (!ring) guests.delete(id); else if (more && more.people) guests.set(id, more.people); const n = ++asked;
    const plots = [...given.values()].flatMap(({ id, ring, ground, bare, stage, solid, lamps, shut, street, own, dark, tall, cut, quarter: q }) => (q ? [...q.rings.map(r => ({ id, ring: r, open: true })), ...(q.plots || []).map(r => ({ id, ring: r }))]
      : (Array.isArray(ring[0]) ? ring : [ring]).map((r, i) => ({ id, ring: r, ground, bare, stage, street, own, dark, ...(i ? null : { solid, lamps, shut, tall, cut }) }))));
    const told = Promise.all([ask({ do: 'plots', plots }), Q || !ring ? ask({ do: 'ground', id, ...(Q || {}), age: undefined }) : [], Q && Q.age ? ask({ do: 'age', ...Q.age }).then(ofAll) : []]), no = uid, gone = (await told).flat(); if (n < asked - 40) return;
    const bent = [...tiles.values()].filter(T => T.built && JSON.stringify(mended(T.asMapped, T)) !== JSON.stringify(T.ways)).map(T => key(T.i, T.j));          // (a street he measured runs on into squares that are not his: or it broke off at their edge)
    const [x, z] = was || [0, 0], L = [...new Set([...gone, ...bent])].map(k => tiles.get(k)).filter(Boolean).sort((a, b) => far(a, x, z) - far(b, x, z)).map(T => { const a = last.get(key(T.i, T.j)); return a && a.no > no ? a.done : T.built ? again(T, true, later) : T.ready && T.ready.then(() => (T.gone ? null : again(T, true, later))); });      // (the nearest first; one that was being made just then may still have the old ground: once more; one asked for since has the new)
    if (more && more.round) Promise.all(L.slice(0, 5)).then(more.round, more.round); await Promise.all(L.map(p => p && p.catch(onError))); if (later) for (const put of later) put();
  }
  /** do none of the squares a ring (or several) reaches into stand yet, nor are they being made: whoever gives such ground away now spares the city a house it would have to take down again */
  function unmade(ring) { if (!ring || !ring.length) return false; for (const r of Array.isArray(ring[0]) ? ring : [ring]) { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (let i = 0; i < r.length; i += 2) { a = Math.min(a, r[i]); c = Math.max(c, r[i]); b = Math.min(b, r[i + 1]); d = Math.max(d, r[i + 1]); } for (let i = Math.floor((a - 1) / TS); i <= Math.floor((c + 1) / TS); i++) for (let j = Math.floor((b - 1) / TS); j <= Math.floor((d + 1) / TS); j++) if (tiles.has(key(i, j))) return false; } return true; }
  /** squares nobody asks for until whoever lays their ground has said how: hold(id, box), and hold(id, null) once he has. Half a minute at the most: a file that does not come leaves the city as it is */
  const holds = new Map(), held = (i, j) => { for (const q of holds.values()) if ((i + 1) * TS > q.box[0] && i * TS < q.box[2] && (j + 1) * TS > q.box[1] && j * TS < q.box[3] && performance.now() < q.till) return true; return false; };
  function hold(id, box) { if (box) holds.set(id, { box, till: performance.now() + 30000 }); else if (holds.delete(id)) was = null; }
  /** is a spot some building's own street, or a quarter's own ground; how much traffic there is on it */
  const boxes = new WeakMap(), lies = (r, x, z) => { let b = boxes.get(r); if (!b) { b = [1e9, 1e9, -1e9, -1e9]; r.forEach((v, i) => { const k = i % 2; b[k] = Math.min(b[k], v); b[k + 2] = Math.max(b[k + 2], v); }); boxes.set(r, b); } return x > b[0] && x < b[2] && z > b[1] && z < b[3] && inside(r, x, z); };
  const mine = (x, z) => { for (const g of given.values()) if (g.quarter ? g.quarter.rings.some(r => lies(r, x, z)) : g.street && lies(g.street, x, z)) return true; return false; }, few = (x, z) => { let f = 1; for (const g of given.values()) if (g.few != null && g.street && inside(g.street, x, z)) f *= g.few; return f; };
  /** what the quarters have on their ground, id → by square: `by`: who and what stands and sits there, for the street's own hand to set out (street.js: company), `ways`: along what lines one strolls, `stand`: which cars and motorbikes are left there, [x, z, the way it looks, a car] */
  const hosts = new Map(), here = (T, k) => [...hosts.values()].flatMap(h => h[k].get(key(T.i, T.j)) || []), company = T => here(T, 'by'), strolls = T => here(T, 'ways');
  /** which motorbikes (and cars) of all of them stand in a square: rows of four, [x, z, the way it looks, a throw of the dice; 2 and more: on the bare ground, 4 and more: a car] */
  const standing = T => { const o = []; for (const g of given.values()) for (const [x, z, a, r] of g.bikes || []) if (Math.floor(x / TS) === T.i && Math.floor(z / TS) === T.j) o.push(x - T.i * TS, z - T.j * TS, a, r); for (const [x, z, a, car] of here(T, 'stand')) o.push(x - T.i * TS, z - T.j * TS, a, (car ? 4 : 2) + Math.abs(Math.sin(x * 12.9898 + z * 78.233) * 43758.5453) % 1 * 0.999); return o; };
  /** (a way that was not there keeps its place in the list, for street.bin counts them: without a name, and barred, bit 8) */
  function mended(ways, T) { for (const g of given.values()) if (g.ways) ways = ways.map(w => { const q = g.ways(w, T); return q === false ? [w[0] | 8, w[1], '', w[3]] : q || w; }); return ways; }
  /** the trees a building of its own has on its ground, drawn as the city's own are (things.js: trees): rows of eight as `items.trees` has them, but in the region's metres — a file of them; or [[x, z, kind, height, a throw
      of the dice], …], whose light is asked for here (plot: what `give` was told of the ground they stand on). null: they go. Of several asked for one after the other the last stays */
  const planted = new Map(), planting = new Map();
  async function plant(id, what, plot = null) {
    const my = {}; planting.set(id, my); if (!what || !what.length) { planted.delete(id); return; } let rows;
    if (typeof what === 'string') { const r = await fetch(what); if (!r.ok) throw new Error(what + ' ' + r.status); rows = new Float32Array((await r.json()).flat()); }
    else {
      const n = what.length, pts = new Float32Array(n * 12); what.forEach(([x, z, , h], i) => { pts.set([x, GROUND + h * 0.7, z, 0, 1, 0], 6 * i); pts.set([x, GROUND + h * 0.95, z, 0, 1, 0], 6 * (n + i)); }); const { lit } = await ask({ do: 'light', pts, id, ring: plot && plot.ring, solid: plot && plot.solid });
      for (let i = 0; i < 4 * n; i += 4) if (lit[i] < 64) for (let k = 0; k < 4; k++) lit[i + k] = Math.max(lit[i + k], lit[4 * n + i + k] * 0.8);      // (one that stands hard by a house, its middle within the house's bulk: it has the light of its top)
      rows = new Float32Array(what.length * 8); what.forEach(([x, z, kind, h, u], i) => rows.set([x, z, kind, h, u, lit[4 * i] / 255, Math.max(lit[4 * i + 1], lit[4 * i + 2]) / 255, lit[4 * i + 3] / 255], 8 * i));
    }
    for (let i = 7; i < rows.length; i += 8) rows[i] = Math.min(0.98, rows[i]);           // (the lamps' share stays under one: whole numbers there say how deep in a grove a tree stands, things.js)
    if (planting.get(id) === my) planted.set(id, rows);
  }
  /** who stands about on such a building's ground: rows [x, z, the floor's height over the street, the way he looks (radians clockwise from north), a figure of the street's kit (street.js), hours or 0 (by day), what he wears from head to foot (street.js: PAINT; left out: as the dice fall), how much of the open sky's light reaches him (left out: all; under 0.2 he stands within doors and gets no sun)]; null: nobody. The squares they stand in are furnished anew */
  async function invite(id, rows, now = true) {
    const was = guests.get(id) || []; if (rows) guests.set(id, rows); else guests.delete(id); if (!now || JSON.stringify(was) === JSON.stringify(rows || [])) return;
    const k = new Set([...was, ...(rows || [])].map(q => key(Math.floor(q[0] / TS), Math.floor(q[1] / TS)))); await Promise.all([...k].map(q => tiles.get(q)).filter(T => T && T.built).map(T => again(T)));
  }
  /** which motorbikes and cars stand there from now on (give: bikes), when that is another matter than what stands on the plot: no car is left where on some days of the year people sit. The squares they stand in are furnished anew */
  async function park(id, rows) {
    const g = given.get(id), was = (g && g.bikes) || []; if (!g || JSON.stringify(was) === JSON.stringify(rows || [])) return; g.bikes = rows || [];
    const k = new Set([...was, ...g.bikes].map(q => key(Math.floor(q[0] / TS), Math.floor(q[1] / TS)))); await Promise.all([...k].map(q => tiles.get(q)).filter(T => T && T.built).map(T => again(T)));
  }
  /** the day the city stands at ('2013-06-09'): houses known by themselves turn to what they were then (rules: `fronts`, and the region's fronts.json by stretches of days), and so do the streets that were read off
      photographs of several years (`drawn`: a file of them, places/ha-noi/data/city/drawn). e: what holds for all the others in an earlier year, near and far (work.js: high; null: as the numbers have it). past: that rule, and whether the cranes over what was going up in 2013
      were there (belt.js). While a quarter stands near, each of those houses has its own throw instead (work.js: grew). Of several days asked for one after the other the last stays */
  let moment = '', rule = null; const past = { era: null, cranes: true }, stale = new Set(), ofAll = r => (r.every ? [...tiles.keys()] : r.of);
  async function setWhen(d, e = null) {
    const r = e && (e.low || (e.gone || []).length) ? JSON.stringify([e.low, e.top, e.keep, e.gone]) : null, other = r !== rule; if (d === moment && !other) return; moment = d; U.uDry.value = [1, 1, 0.8, 0.3, 0, 0, 0, 0, 0, 0.3, 0.9, 1][+String(d || '').slice(5, 7) - 1] || 0; rule = r; past.era = e; past.cranes = !e || !!e.cranes; for (const t of things) if (t.setWhen) t.setWhen(d);
    const y = yearly(d), L = await Promise.all([other ? ask({ do: 'era', era: e, ...(hosts.size ? { year: y < 2013.3 ? y : 0 } : null) }).then(ofAll) : [], ask({ do: 'when', day: d, n: stretchOf(d), shut: shutOn(d) }).then(q => (Array.isArray(q) ? q : ofAll(q)))]); for (const k of L.flat()) stale.add(k);
    await Promise.all([...stale].map(async k => { const T = tiles.get(k); if (T && !T.built) await T.ready; if (moment !== d) return; stale.delete(k); if (T && T.built && !T.gone) await again(T); }));
  }
  /** a square made anew; what stood there shows until the new one does. The nearest first, no more than six on their way (the Worker always has the next one lying there); asked for once more before its turn has come, it is made once.
      plot: for a building that comes or goes (give): two of the six are kept for those, so that what he has left behind him does not stand there, and cost, until a whole city has turned to another year */
  const turns = new Map(), anew = new Set(); let making = 0, plotting = 0;                      // (anew: those that are being made just now)
  function again(T, plot = false, later = null) { const k = key(T.i, T.j); let q = turns.get(k); if (!q) { q = { i: T.i, j: T.j, plot, later }; q.done = new Promise((ok, no) => { q.ok = ok; q.no = no; }); turns.set(k, q); next(); } else { if (plot) q.plot = true; if (q.later !== later) q.later = null; } return q.done; }      // (later: make; asked for by two who would each have it turn with their own, it turns by itself)
  function next() {
    while (making < 6 && turns.size) {
      const [x, z] = was || [0, 0], own = plotting < 2 && [...turns.values()].some(q => q.plot); let q = null, d = Infinity; for (const o of turns.values()) { const f = far(o, x, z); if (f < d && (o.plot || !own)) { d = f; q = o; } }
      const k = key(q.i, q.j); turns.delete(k); anew.add(k); making++; if (q.plot) plotting++; make({ i: q.i, j: q.j, cells: new Map(), near: new Int32Array(4), built: false }, q.later).then(q.ok, q.no).finally(() => { making--; anew.delete(k); if (q.plot) plotting--; next(); });
    }
  }
  /** a quarter's ground wears more than the city's pictures: a second sheet of them, laid behind the first, however many that has (places/ha-noi/data/khu/groundtex.py; a quarter counts its own from 16 on: work.js, ground). Once; whoever asks again gets the same promise */
  let second = null;
  const wear = url => (second = second || bitmap(url).then(img => {
    const m = 4 * Math.round(img.height / 512), a = cells(img, 512, 4, m); for (let k = 0; k < m; k++) hem(a, 512, k); const was_ = U.tGround.value, all = new Uint8Array(gd.length + a.length); all.set(gd); all.set(a, gd.length);
    const t = layers(all, 512, nG + m, true, 8); U.tGround.value = t; was_.dispose(); }).catch(e => { second = null; throw e; }));
  /* ── what is made by hand in the city's light: ordinary shapes with ordinary materials (color, map, alphaTest, side, transparent and opacity; emissive: what of it burns by night; with its map as emissiveMap too: what is lit by lamps at its foot), every corner given the four
     numbers the houses' have. Whoever builds here writes a scene as anywhere else and hands it to dress(); no lamp of the engine lights this region ── */
  const worn = new Map();
  function dressed(m) {
    let q = worn.get(m); if (q) return q; const map = m.map || null, burn = m.emissiveMap && m.emissiveMap !== map ? m.emissiveMap : null, em = m.emissive && (m.emissive.r + m.emissive.g + m.emissive.b > 0) ? m.emissive.clone().multiplyScalar(m.emissiveIntensity ?? 1) : null;
    q = new THREE.ShaderMaterial({ name: 'city dress ' + (m.name || ''), glslVersion: THREE.GLSL3, fog: true, side: m.side, transparent: m.transparent, depthWrite: m.depthWrite, vertexColors: !!m.vertexColors, defines: { ...(map ? { MAP: 1 } : {}), ...(burn ? { BURN: 1 } : m.emissiveMap ? { FLOOD: 1 } : {}), ...(m.vertexColors ? { TINT: 1 } : {}) }, uniforms: { ...U, uColor: { value: m.color ? m.color.clone() : new THREE.Color(1, 1, 1) }, tMap: { value: map }, tBurn: { value: burn }, uMap: { value: map ? (map.updateMatrix(), map.matrix) : new THREE.Matrix3() }, uCut: { value: m.alphaTest || 0 }, uClear: { value: m.opacity ?? 1 }, uBurn: { value: em || new THREE.Color(0, 0, 0) } }, vertexShader: V_TOP + /* glsl */`
      in vec4 lit; uniform mat3 uMap; out vec2 vUv; out vec4 vLit; out vec3 vN, vTint; void main() { vUv = (uMap * vec3(uv, 1.0)).xy; vLit = lit; vN = normalize(mat3(modelMatrix) * normal);
        #ifdef TINT
        vTint = color.rgb;
        #else
        vTint = vec3(1.0);
        #endif
        vec4 mvPosition = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }`, fragmentShader: F_TOP + /* glsl */`
      uniform vec3 uColor, uBurn; uniform sampler2D tMap, tBurn; uniform float uCut, uClear; in vec2 vUv; in vec4 vLit; in vec3 vN, vTint; ${LIGHT}
      void main() { vec4 t = vec4(uColor * vTint, uClear);
        #ifdef MAP
        t *= texture(tMap, vUv);
        #endif
        if (t.a < uCut) discard; vec3 n = normalize(vN), b = uBurn; if (!gl_FrontFacing) n = -n;
        #ifdef BURN
        b *= texture(tBurn, vUv).rgb;
        #endif
        #ifdef FLOOD
        b *= t.rgb;                                                                   // (a wall lit by lamps at its foot shows what it wears)
        #endif
        gl_FragColor = vec4(t.rgb * lightOf(vLit, n) + b * uGlow, t.a); ${END} }` });
    worn.set(m, q); return q;
  }
  async function dress(root, ring = null, plot = null, id = null) {
    root.updateMatrixWorld(true); const M = [], same = new Map(); root.traverse(o => { const P = o.isMesh && o.geometry.attributes.position; if (!P || o.geometry.attributes.lit) return; if (same.has(P)) { same.get(P).push(o); return; } if (!o.geometry.attributes.normal) o.geometry.computeVertexNormals(); same.set(P, []); M.push(o); });      // (same: the others that share its corners)
    const total = M.reduce((a, o) => a + o.geometry.attributes.position.count, 0), pts = new Float32Array(total * 6), v = new THREE.Vector3(), w = new THREE.Matrix3(); let k = 0;
    for (const o of M) { const P = o.geometry.attributes.position, N = o.geometry.attributes.normal; w.getNormalMatrix(o.matrixWorld); for (let i = 0; i < P.count; i++, k += 6) { v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld); pts[k] = v.x; pts[k + 1] = v.y; pts[k + 2] = v.z; v.fromBufferAttribute(N, i).applyMatrix3(w).normalize(); pts[k + 3] = v.x; pts[k + 4] = v.y; pts[k + 5] = v.z; } }
    const { lit } = await ask({ do: 'light', pts, ring, id, solid: plot && plot.solid }); k = 0; for (const o of M) { const n = o.geometry.attributes.position.count, a = new THREE.BufferAttribute(lit.slice(4 * k, 4 * (k + n)), 4, true); k += n; for (const q of [o, ...same.get(o.geometry.attributes.position)]) { q.geometry.setAttribute('lit', a); q.material = Array.isArray(q.material) ? q.material.map(dressed) : dressed(q.material); } } return root;
  }
  if (when) setWhen(when, era).catch(onError);
  let hour = null, late = false, due = 0;
  /** is all within r of a point built */
  const settled = (x, z, r = 150) => { const i0 = Math.floor((x - r) / TS), i1 = Math.floor((x + r) / TS), j0 = Math.floor((z - r) / TS), j1 = Math.floor((z + r) / TS); for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) if (has.has(key(i, j)) && far({ i, j }, x, z) < r) { const T = tiles.get(key(i, j)); if (!T || (!T.built && !T.failed)) return false; } return true; };
  /** does the picture round a point stand as it is to stay: its squares, none of them about to be made another time, whatever is laid over them (expect), and the shapes near by. The page keeps its cover on till then (streets.js: due), so that he never sees a street without its trees turn into one with them */
  function whole(x, z, r = 150) {
    if (!settled(x, z, r) || due > 0 || !tKit) return false; for (const k of [...turns.keys(), ...anew]) { const [i, j] = k.split('_').map(Number); if (far({ i, j }, x, z) < r) return false; }
    for (const T of tiles.values()) if (T.built && far(T, x, z) < nearReach) for (let c = 0; c < CN * CN; c++) { const cx = T.i * TS + (c % CN) * CELL, cz = T.j * TS + Math.floor(c / CN) * CELL; if (Math.hypot(Math.max(cx - x, 0, x - cx - CELL), Math.max(cz - z, 0, z - cz - CELL)) >= nearReach) continue; const n = T.cells.get(c); if (!n || (!n.none && !n.mesh)) return false; }
    return true;
  }
  /** how much of that stands: [so many, of so many] */
  function share(x, z, r = 150) { let a = 0, b = 0; for (let i = Math.floor((x - r) / TS); i <= Math.floor((x + r) / TS); i++) for (let j = Math.floor((z - r) / TS); j <= Math.floor((z + r) / TS); j++) if (has.has(key(i, j)) && far({ i, j }, x, z) < r) { b++; const T = tiles.get(key(i, j)); if (T && (T.built || T.failed)) a++; } return [a, b]; }
  /** the hour as it is under the sky of the day: hours[id][weather] lays its own over it (sky(…)) */
  let weather = null; const under = id => { const h = hours[id], w = h && weather && h[weather]; return w ? { ...h, ...w } : h; };
  function setHour(id) { const h = under(id); if (!h) return; hour = id; if (late !== !!h.glow) { late = !late; ask({ do: 'late', on: late }).then(async () => { for (const T of [...tiles.values()]) if (T.built && !T.gone) await again(T); }).catch(onError); } for (const [k, q] of [['uUp', h.up], ['uN', h.n], ['uE', h.e], ['uS', h.s], ['uW', h.w], ['uLamp', h.lamp || [0, 0, 0]]]) U[k].value.fromArray(q).multiplyScalar(h.gain); U.uSunA.value.fromArray(id === 'sang' && h.sun ? h.sun.rgb : [0, 0, 0]).multiplyScalar(h.gain); U.uSunB.value.fromArray(id === 'chieu' && h.sun ? h.sun.rgb : [0, 0, 0]).multiplyScalar(h.gain); U.uGlow.value = (h.glow || 0) * h.gain; U.uWet.value = h.damp || 0; }
  return {
    /** a sheet of pictures, so many a row, each with so many pixels of its own other side round it, as an array of layers that repeat */
    pictures: (url, size, per, n, pad = 0) => bitmap(url).then(b => layers(cells(b, size, per, n, pad), size, n, true, 8)),
    group, U, kit, index, rules: R, rise, walk, nameAt, lightAt, eyeAt, setHour, setWhen, get day() { return moment; }, past, give, wear, mine, few, standing, hosts, company, strolls, plant, planted, invite, park, guests, dress, suns, ears: ears(), things, shade, tiles, near: nearThere, LIGHT, END, F_TOP, V_TOP, ask,
    get hour() { return hour; },
    /** another weather (a key of the hours' own: `grey`), or null: the hours as they are */
    sky(w) { if (w === weather) return; weather = w; if (hour) setHour(hour); },
    /** y: how high the eye is (left out: on the street) */
    tick(dt, x, z, y = GROUND) { y -= rise(x, z); U.uTime.value += dt; look(x, z); plainer(x, z, y); closer(x, z, dt); for (const t of things) if (t.tick) t.tick(dt, x, z); shade.tick(dt, x, z); },
    settled, whole, share, unmade, hold,
    /** so many layers more are on their way (−1: one of them is here, or will not come) */
    expect(n) { due += n; },
    get stats() { let t = 0, b = 0; for (const T of tiles.values()) if (T.built) { b++; t += T.tris; } return { squares: b, tris: t, busy: busy + making + turns.size, near: [...tiles.values()].reduce((a, T) => a + [...T.cells.values()].filter(c => c.mesh).length, 0) }; },
    dispose() { for (const T of [...tiles.values()]) drop(T); worker.terminate(); farMat.dispose(); nearMat.dispose(); for (const t of [tSkin, tNight, tBoards, U.tGround.value, tMats, tKit]) if (t) t.dispose(); shade.dispose(); group.removeFromParent(); },
  };
}
