/* The park's own light. The sun and its shadows are the world's (engine/light.js); what the world's light does not know
   is how much of the sky a spot sees — under an arcade, a tent, a tree, deep in a shop — and what the lamps of the evening
   throw on the things round them. Both are followed once, ray by ray, off the built park itself (data/light: export.mjs,
   park.c, bake.py) and kept as a grid of points over the ground, a cell every CELL metres:
     sky    how much of the open sky's light arrives there (what the ground and the walls hand on counted in), and from
            which side: for a face that looks along n it is a + b·n
     lamp   what the lamps burning in the evening give there, in three colours
     way    from which side that comes, and how much more one side has of it than the other
   A material of the park asks them at the point a step before its face, on the side it looks to: so a wall's two sides
   do not share their light. Until the grid is there (it is fetched once the page stands) everything is as under open sky. */
import * as THREE from 'three';

const flat = v => { const t = new THREE.Data3DTexture(new Uint8Array(v), 1, 1, 1); t.format = THREE.RGBAFormat; t.needsUpdate = true; return t; };
const NONE = { sky: flat([172, 128, 169, 128]), lamp: flat([0, 0, 0, 255]), way: flat([128, 128, 128, 255]) };
export const U = {
  uPkSky: { value: NONE.sky }, uPkLamp: { value: NONE.lamp }, uPkWay: { value: NONE.way },
  uPkAt: { value: new THREE.Vector3() }, uPkSize: { value: new THREE.Vector3(1, 1, 1) }, uPkCell: { value: 1 },
  uPkOn: { value: 0 },                                   // 0: no grid yet
  uPkNight: { value: 0 },                                // how strongly the evening's lamps burn (0: by day)
  uPkDay: { value: 0 },                                  // the shops' lamps by day, a share of the same light
};

const PARS = `
uniform highp sampler3D uPkSky, uPkLamp, uPkWay; uniform vec3 uPkAt, uPkSize; uniform float uPkCell, uPkOn, uPkNight, uPkDay;
varying vec3 vPkP; varying vec3 vPkN;`;
const BODY = `#include <lights_fragment_maps>
#if defined( RE_IndirectDiffuse )
  if (uPkOn > 0.5) {
    vec3 pkn = normalize(vPkN) * faceDirection, pkq = (vPkP + pkn * uPkCell * 0.8 - uPkAt) / uPkSize;
    if (pkq.x > 0.0 && pkq.x < 1.0 && pkq.z > 0.0 && pkq.z < 1.0 && pkq.y < 1.0) {
      pkq.y = max(pkq.y, 0.0);
      vec4 pks = texture(uPkSky, pkq); float pkv = clamp((pks.r + dot(pks.gba * 2.0 - 1.0, pkn)) / (0.675 + 0.325 * pkn.y), 0.0, 1.25);
      vec2 pke = smoothstep(vec2(0.0), vec2(0.04), min(pkq.xz, 1.0 - pkq.xz)); pkv = mix(1.0, pkv, pke.x * pke.y * smoothstep(1.0, 0.82, pkq.y));
      vec3 pkl = texture(uPkLamp, pkq).rgb; pkl *= pkl * 6.0; vec3 pkw = texture(uPkWay, pkq).rgb * 2.0 - 1.0; pkl *= max(0.0, 1.0 + 2.0 * dot(pkw, pkn));
      irradiance = irradiance * pkv + pkl * (uPkNight + uPkDay) * PI;
      iblIrradiance *= pkv;
      #if defined( RE_IndirectSpecular )
        radiance *= pkv;
      #endif
    }
  }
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
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>' + PARS).replace('#include <lights_fragment_maps>', BODY);
  };
  m.customProgramCacheKey = own ? () => 'park|' + key() : () => 'park';
  return m;
}

/** takes the grid (data/light/bake.py writes it): a head of numbers in JSON, then the three pictures' bytes, gzipped */
export async function loadLight(url) {
  const r = await fetch(url); if (!r.ok) throw new Error('park light ' + r.status);
  const raw = new Uint8Array(await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  setLight(raw);
}
export function setLight(raw) {
  const n = new DataView(raw.buffer, raw.byteOffset).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(raw.subarray(4, 4 + n))), [nx, ny, nz] = H.n, N = nx * ny * nz; let at = 4 + n;
  /* each channel lies by itself, every number kept as its step from the one before it (they change little: it packs small) */
  const take = ch => { const out = new Uint8Array(N * 4).fill(255); for (const c of ch) { let v = 0; for (let i = 0; i < N; i++) { v = (v + raw[at++]) & 255; out[i * 4 + c] = v; } } const t = new THREE.Data3DTexture(out, nx, ny, nz); t.format = THREE.RGBAFormat; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t; };
  U.uPkSky.value = take([0, 1, 2, 3]); U.uPkLamp.value = take([0, 1, 2]); U.uPkWay.value = take([0, 1, 2]);
  U.uPkAt.value.fromArray(H.at); U.uPkSize.value.set(nx * H.cell, ny * H.cell, nz * H.cell); U.uPkCell.value = H.cell; U.uPkOn.value = 1;
}
/** hour by hour: the evening's lamps burn; by day only those a shop leaves on, a small share */
export function lampsAt(id) { U.uPkNight.value = id === 'toi' ? 1 : 0; U.uPkDay.value = id === 'toi' ? 0 : id === 'chieu' ? 0.32 : 0.2; }
