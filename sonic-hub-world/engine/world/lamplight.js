/* What the street lamps do for what stands beside the street. Under each of them a pool of light lies on the ground (tiles.js); a wall, a bridge's pier, a trunk or a crown within its reach
   takes some of the same light, of the same colour — his clip of 29/12/2022 (IMG_7310) goes from orange piers to white ones under the light rail, and the palms stand yellow-green
   against a dark sky. A light for each lamp would cost every surface a sum over all of them; so the pools are drawn once from straight above, round the eye, and each surface reads there how
   much light there is where it stands. It is not the pool's own fall: the ground nine metres from a lamp gets a sixth of what lies under it, a wall there, which looks at the lamp, a third and more. How far up
   it goes, and how much an underside gets of it, by eye against that clip. */
import * as THREE from 'three';

export const LAMPS = { uLampOn: { value: 0 }, uLampMap: { value: null }, uLampAt: { value: new THREE.Vector3() } };
const LAID = 12, REACH = 240, SHARE = 0.4, WIDE = 2;                                   // (SHARE: what the picture holds of a pool's own strength, so that two together are not cut off; WIDE: a wall takes a lamp's light from twice as far as its pool goes)
/** how much a wall gets, by how far from the lamp it stands: from the middle of the picture to its edge, WIDE pools' reach */
function fall() {
  const n = 128, d = new Uint8Array(4 * n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const r = Math.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2), v = r >= 1 ? 0 : (1 - r ** 4) ** 2 / (1 + 13 * r * r), i = 4 * (y * n + x); d[i] = d[i + 1] = d[i + 2] = 255 * v; d[i + 3] = 255; }
  const t = new THREE.DataTexture(d, n, n, THREE.RGBAFormat); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
}

/** the pools seen from above; pools: their mesh (instanced, each with its colour), warm: the colour of a lamp that says no other */
export function lampMap(renderer, scene, pools, warm) {
  const rt = new THREE.WebGLRenderTarget(384, 384, { generateMipmaps: false, depthBuffer: false }), cam = new THREE.OrthographicCamera(-REACH, REACH, REACH, -REACH, 0, 80), was = new THREE.Color();
  const ink = new THREE.MeshBasicMaterial({ map: fall(), color: new THREE.Color(warm).multiplyScalar(SHARE), transparent: true, depthTest: false, depthWrite: false, toneMapped: false, fog: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide });
  ink.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <begin_vertex>', `vec3 transformed = position * vec3( ${WIDE.toFixed(1)}, 1.0, ${WIDE.toFixed(1)} );`); };
  cam.up.set(0, 0, -1); cam.layers.set(LAID); pools.layers.enable(LAID); LAMPS.uLampMap.value = rt.texture; rt.texture.name = 'the lamps’ light from above';
  return (x, z) => {
    LAMPS.uLampAt.value.set(x, z, 1 / (2 * REACH)); cam.position.set(x, 60, z); cam.lookAt(x, 0, z);
    const to = renderer.getRenderTarget(), a = renderer.getClearAlpha(), clear = renderer.autoClear, due = renderer.shadowMap.needsUpdate, own = scene.overrideMaterial; renderer.getClearColor(was);
    renderer.setRenderTarget(rt); renderer.setClearColor('#000000', 1); renderer.autoClear = false; renderer.clear(); renderer.shadowMap.needsUpdate = false; scene.overrideMaterial = ink; renderer.render(scene, cam);
    scene.overrideMaterial = own; renderer.shadowMap.needsUpdate = due; renderer.autoClear = clear; renderer.setClearColor(was, a); renderer.setRenderTarget(to);
  };
}

/** a material that takes the lamps' light. all: whichever way it looks (leaves); else what looks up gets none (the pools lie on it already) and an underside less */
export function lamplit(m, all = false) {
  const was = m.onBeforeCompile, key = m.customProgramCacheKey ? m.customProgramCacheKey() : '';
  m.onBeforeCompile = (sh, r) => {
    if (was) was.call(m, sh, r); Object.assign(sh.uniforms, LAMPS);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vLampAt;').replace('#include <project_vertex>', `#include <project_vertex>
  { vec4 lampAt_ = vec4( transformed, 1.0 );
  #ifdef USE_INSTANCING
    lampAt_ = instanceMatrix * lampAt_;
  #endif
  vLampAt = ( modelMatrix * lampAt_ ).xyz; }`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uLampOn; uniform sampler2D uLampMap; uniform vec3 uLampAt; varying vec3 vLampAt;').replace('#include <opaque_fragment>', `
  if ( uLampOn > 0.0 ) {
    float up_ = ( vec4( normal, 0.0 ) * viewMatrix ).y;
    outgoingLight += diffuseColor.rgb * texture2D( uLampMap, vec2( vLampAt.x - uLampAt.x, uLampAt.y - vLampAt.z ) * uLampAt.z + 0.5 ).rgb * uLampOn * ( 1.0 - smoothstep( 5.0, 15.0, vLampAt.y ) ) * ( 0.3 + 0.7 * smoothstep( 0.2, 1.4, vLampAt.y ) )${all ? '' : ' * ( 1.0 - smoothstep( 0.55, 0.9, up_ ) ) * mix( 1.0, 0.5, smoothstep( 0.3, 0.9, - up_ ) )'};
  }
  #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => key + ' lamplit' + all; return m;
}
/** after dark (1) or not (0) */
export const lampsOn = v => { LAMPS.uLampOn.value = v ? 1.5 : 0; };
