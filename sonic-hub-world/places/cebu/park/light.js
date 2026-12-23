/* The park's own light. The sun and its shadows are the world's (engine/light.js); what the world's light does not know
   is how much of the sky a spot sees — under an arcade, a tent, a tree, deep in a shop — and what the lamps of the evening
   throw on the things round them. Both are followed once, ray by ray, off the built park itself (data/light: export.mjs,
   park.c, bake.py) and kept as a grid of points over the ground, a cell every CELL metres:
     sky    how much of the open sky's light arrives there (what the ground and the walls hand on counted in), and from
            which side: for a face that looks along n it is a + b·n
     lamp   what the lamps burning in the evening give there, in three colours, and which share of it burns by day too
     way    from which side that comes, and how much more one side has of it than the other
   A material of the park asks them at the point a step before its face, on the side it looks to: so a wall's two sides
   do not share their light. Until the grid is there (it is fetched once the page stands) everything is as under open sky. */
import * as THREE from 'three';

const flat = v => { const t = new THREE.Data3DTexture(new Uint8Array(v), 1, 1, 1); t.format = THREE.RGBAFormat; t.needsUpdate = true; return t; };
const NONE = { sky: flat([172, 128, 169, 128]), lamp: flat([0, 0, 0, 255]), way: flat([128, 128, 128, 255]) }, MOST = 6;      // (so many stretches of ground, each a grid of its own, side by side in the same three pictures)
export const U = {
  uPkSky: { value: NONE.sky }, uPkLamp: { value: NONE.lamp }, uPkWay: { value: NONE.way },
  uPkAt: { value: Array.from({ length: MOST }, () => new THREE.Vector4(0, 0, 0, 1)) },              // each grid's corner, its cell
  uPkN: { value: Array.from({ length: MOST }, () => new THREE.Vector4(0, 0, 0, 0)) },               // its points along x, y, z; where it begins in the pictures (along z)
  uPkDim: { value: new THREE.Vector3(1, 1, 1) },
  uPkOn: { value: 0 },                                   // how many there are (0: none yet)
  uPkNight: { value: 0 },                                // how strongly the evening's lamps burn (0: by day)
  uPkDay: { value: 0 },                                  // the shops' lamps by day, a share of the same light
  uPkSun: { value: new THREE.Vector2(-2, -1) },          // between which heights the low sun begins to reach (what stands lower lies in the shadow of the towers and the hills)
};

const PARS = `
uniform highp sampler3D uPkSky, uPkLamp, uPkWay; uniform vec4 uPkAt[${MOST}], uPkN[${MOST}]; uniform vec3 uPkDim; uniform int uPkOn; uniform float uPkNight, uPkDay; uniform vec2 uPkSun;
varying vec3 vPkP; varying vec3 vPkN;`;
const SUNLIT = THREE.ShaderChunk.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', 'getDirectionalLightInfo( directionalLight, directLight ); directLight.color *= smoothstep( uPkSun.x, uPkSun.y, vPkP.y );');
const BODY = `#include <lights_fragment_maps>
#if defined( RE_IndirectDiffuse )
  { vec3 pkn = normalize(vPkN) * faceDirection;
  for (int pki = 0; pki < ${MOST}; pki++) {
    if (pki >= uPkOn) break;
    float pkc = uPkAt[pki].w; vec3 pkm = uPkN[pki].xyz, pkq = (vPkP + pkn * pkc * 0.8 - uPkAt[pki].xyz) / pkc;
    if (pkq.x > 0.0 && pkq.x < pkm.x && pkq.z > 0.0 && pkq.z < pkm.z && pkq.y < pkm.y && pkq.y > -2.0) {
      vec3 pkt = (clamp(pkq, vec3(0.5), pkm - 0.5) + vec3(0.0, 0.0, uPkN[pki].w)) / uPkDim;
      vec4 pks = texture(uPkSky, pkt); float pkv = clamp((pks.r + dot(pks.gba * 2.0 - 1.0, pkn)) / (0.675 + 0.325 * pkn.y), 0.0, 1.25);
      vec2 pke = smoothstep(vec2(0.0), vec2(5.0), min(pkq.xz, pkm.xz - pkq.xz)); pkv = mix(1.0, pkv, pke.x * pke.y * smoothstep(pkm.y, pkm.y - 2.5, pkq.y));
      vec4 pk4 = texture(uPkLamp, pkt); vec3 pkl = pk4.rgb * pk4.rgb * 6.0 * (uPkNight + uPkDay * pk4.a), pkw = texture(uPkWay, pkt).rgb * 2.0 - 1.0; float pkd = min(1.0, length(pkw));
      #ifdef PK_LEAFY
        float pkf = 1.55 + 0.9 * dot(pkw, pkn);          // (leaves stand every way and let light through: a hedge glows on the side turned from its lamp too, IMG_4637)
      #else
        float pkf = max(0.42 * smoothstep(-0.3, -0.9, pkn.y), 1.0 + 2.0 * dot(pkw, pkn));          // (a ceiling: the grid's point it asks lies under the lamps that hang from it, and would call them behind it)
      #endif
      irradiance = irradiance * pkv + pkl * pkf * PI;
      iblIrradiance *= pkv;
      #if defined( RE_IndirectSpecular )
        /* what shines gives the lamps back: a glint towards the side most of their light comes from, a glow from all round */
        vec3 pkr = inverseTransformDirection(reflect(-geometryViewDir, geometryNormal), viewMatrix); float pkg = min(70.0, 2.0 / max(1e-4, material.roughness * material.roughness * material.roughness * material.roughness) - 2.0 + 1.0);
        radiance = radiance * pkv + pkl * (0.5 * (1.0 - pkd) + pkd * (pkg + 1.0) * 0.5 * pow(max(0.0, dot(pkw, pkr) / max(pkd, 1e-3)), pkg));
      #endif
      break;
    }
  } }
#endif`;

/** gives a material the park's light (its own changes to its program, if it has any, are kept) */
export function underPark(m) {
  const own = m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile ? m.onBeforeCompile : null, key = m.customProgramCacheKey.bind(m);
  m.onBeforeCompile = function (sh, r) {
    if (own) own.call(m, sh, r);
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vPkP; varying vec3 vPkN;')
      .replace('#include <fog_vertex>', `#include <fog_vertex>
  { vec4 pkw = vec4(transformed, 1.0); vec3 pkn = objectNormal;
  #ifdef USE_INSTANCING
    pkw = instanceMatrix * pkw; pkn = mat3(instanceMatrix) * pkn;
  #endif
  vPkP = (modelMatrix * pkw).xyz; vPkN = mat3(modelMatrix) * pkn; }`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>' + PARS).replace('#include <lights_fragment_begin>', SUNLIT).replace('#include <lights_fragment_maps>', BODY);
  };
  if (m.userData.plants) m.defines = { ...m.defines, PK_LEAFY: '' };
  m.customProgramCacheKey = own ? () => 'park|' + key() : () => 'park';
  return m;
}

/** takes the grids (data/light/bake.py writes them): a head of numbers in JSON, then the channels' bytes, gzipped */
export async function loadLight(url) {
  const r = await fetch(url); if (!r.ok) throw new Error('park light ' + r.status);
  const raw = new Uint8Array(await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  setLight(raw);
}
export function setLight(raw) {
  const n = new DataView(raw.buffer, raw.byteOffset).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(raw.subarray(4, 4 + n))), nx = Math.max(...H.boxes.map(b => b.n[0])), ny = Math.max(...H.boxes.map(b => b.n[1])), nz = H.boxes.reduce((s, b) => s + b.n[2], 0), N = nx * ny * nz; let at = 4 + n;
  const pic = [0, 1, 2].map(() => new Uint8Array(N * 4)), off = []; H.boxes.reduce((s, b) => { off.push(s); return s + b.n[2]; }, 0);
  /* each channel of each grid lies by itself, every number kept as its step from what its neighbours lead one to expect (it packs small) */
  H.boxes.forEach((b, k) => { const [a, c, d] = b.n; for (const [p, chs] of [[0, 4], [1, 4], [2, 3]]) for (let ch = 0; ch < chs; ch++) { const out = pic[p], v = new Uint8Array(a * c * d); for (let i = 0; i < v.length; i++) { const x = i % a, y = (i / a | 0) % c, W = x ? v[i - 1] : 0, Q = y ? v[i - a] : i >= a * c ? v[i - a * c] : 0, R = x && y ? v[i - a - 1] : x && i >= a * c ? v[i - a * c - 1] : 0, g = !x ? Q : (!y && i < a * c) ? W : Math.max(Math.min(W, Q), Math.min(Math.max(W, Q), W + Q - R)); v[i] = (raw[at++] + g) & 255; } for (let i = 0; i < v.length; i++) { const x = i % a, y = (i / a | 0) % c, z = i / (a * c) | 0; out[((z + off[k]) * ny + y) * nx * 4 + x * 4 + ch] = v[i]; } } });
  ['uPkSky', 'uPkLamp', 'uPkWay'].forEach((k, i) => { const t = new THREE.Data3DTexture(pic[i], nx, ny, nz); t.format = THREE.RGBAFormat; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; U[k].value = t; });
  H.boxes.forEach((b, k) => { U.uPkAt.value[k].set(...b.at, b.cell); U.uPkN.value[k].set(...b.n, off[k]); }); U.uPkDim.value.set(nx, ny, nz); U.uPkOn.value = H.boxes.length;
}
/** hour by hour: the evening's lamps burn; by day only those a shop leaves on, a small share; at half past five the sun, 5° up behind I. Villa's towers, reaches only what is high (in none of his pictures of that hour does it lie on the ground) */
export function lampsAt(id, deep = false) { if (id === 'chieu') U.uPkSun.value.set(24, 52); else U.uPkSun.value.set(-2, -1); U.uPkNight.value = id === 'toi' ? 1 : 0; U.uPkDay.value = id === 'toi' ? 0 : id === 'chieu' || deep ? 1 : 0.6; }
