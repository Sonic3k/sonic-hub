/* What he saw out of this window: one wide picture for each hour, put together from the pictures and films he took from
   it (data/view/), each laid where its camera pointed — noon of 22/11/2020 (IMG_4540), the evening with the piece of
   rainbow of 24/11 (IMG_4552 and its film IMG_4554), the night he came, 19/11 (IMG_4524, IMG_4525); what those do not
   reach comes out of the evening's wide film (IMG_4564) and New Year's night (IMG_4725), in the hour's own colours.
   Drawn far off, all round the window's side, as the plain look shows the place; the animated look keeps the drawn city
   (view.js), which is also what stands there until the picture has come. Nothing is made when this file is read. */
import * as THREE from 'three';

/** what the pictures cover, in degrees: bearing from straight out of the window (right is plus), height over the horizon */
export const SPAN = { a0: -66, a1: 84, e0: -54, e1: 44 };
const HOURS = ['sang', 'chieu', 'toi'];
/* from deep in the room a camera sees to the room: by day what is outside turns lighter (IMG_4537 to IMG_4539), at night, with the lamps on,
   darker (IMG_4527); by the window it is as he took it: how far each hour goes that way (a power on the picture's values) */
const LIFT = { sang: 0.6, chieu: 0.74, toi: 1.25 }, TURN = { sang: [1.42, 1.33, 1.2], chieu: [1.06, 1.04, 1], toi: [1, 1, 1] };          // (and its colours' strength)

export function buildOutlook(scene, eye, at) {
  const R = 900, nu = 60, nv = 40, pos = [], uv = [], idx = [], { a0, a1, e0, e1 } = SPAN, r = Math.PI / 180;
  /* wider than the pictures: their edge rows and columns go on (what is there is only seen along the wall, or straight down) */
  const A = [-100, 100], E = [-90, 90];
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) {
    const a = A[0] + (A[1] - A[0]) * i / nu, e = E[0] + (E[1] - E[0]) * j / nv, c = Math.cos(e * r);
    pos.push(eye[0] + R * Math.sin(a * r) * c, eye[1] + R * Math.sin(e * r), eye[2] - R * Math.cos(a * r) * c); uv.push((a - a0) / (a1 - a0), (e - e0) / (e1 - e0));
  }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i, b = a + 1, c = a + nu + 1, d = c + 1; idx.push(a, b, c, b, d, c); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  const lift = { value: 1 }, sky = { value: new THREE.Vector3(1, 1, 1) }, land = { value: new THREE.Vector3(1, 1, 1) }, grey = { value: 0 }, white = { value: 0 }, mat = new THREE.MeshBasicMaterial({ toneMapped: false, fog: false, side: THREE.DoubleSide, depthWrite: false });
  mat.onBeforeCompile = s => { s.uniforms.uLift = lift; s.uniforms.uSky = sky; s.uniforms.uLand = land; s.uniforms.uGrey = grey; s.uniforms.uWhite = white; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uLift, uGrey, uWhite; uniform vec3 uSky, uLand;').replace('#include <map_fragment>', '#include <map_fragment>\n\tdiffuseColor.rgb = pow(max(diffuseColor.rgb, vec3(1e-4)), vec3(uLift));\n\t{ float up = vMapUv.y * 98.0 - 54.0, right = clamp((vMapUv.x * 150.0 - 96.0) / 30.0, 0.0, 1.0), s = up < 20.0 ? mix(uSky.x, uSky.y, clamp((up - 4.0) / 16.0, 0.0, 1.0)) : mix(uSky.y, uSky.z, clamp((up - 20.0) / 16.0, 0.0, 1.0)); diffuseColor.rgb *= mix(mix(uLand.y, uLand.z, right), mix(s, uLand.x, right), smoothstep(0.6, 2.2, up)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(dot(diffuseColor.rgb, vec3(0.3, 0.5, 0.2))), uGrey + uWhite * max(right, smoothstep(0.6, 2.2, up) * (1.0 - clamp((up - 8.0) / 12.0, 0.0, 1.0)))); }'); };
  mat.customProgramCacheKey = () => 'outlook';
  const mesh = new THREE.Mesh(g, mat); mesh.name = 'outlook'; mesh.matrixAutoUpdate = false; mesh.frustumCulled = false; mesh.renderOrder = -8; mesh.visible = false; scene.add(mesh);
  const tex = {}; let hour = null, gone = false, shown = null;
  /** the picture of an hour, loaded once asked for; a promise of whether it is there */
  const get = h => tex[h] || (tex[h] = new THREE.TextureLoader().loadAsync(at(`view-${h}.webp`)).then(t => {
    if (gone) { t.dispose(); return null; }
    t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; return t;
  }).catch(e => { if (!gone) console.warn('the view did not come:', e && e.message || e); delete tex[h]; return null; }));
  return {
    mesh, get ready() { return !!mat.map; },
    /** the hour whose picture is up */
    get shown() { return shown; },
    /** how bright it is in what mirrors it (a window is some hundred times brighter than the room, which a picture cannot show): its colour's strength,
        and how much of it each part has (data/light/bake.py: MUCH): the sky at its foot, 20° up, high up, on the right; the land, the land on the right;
        and a little whiter than the telephone drew it, `w` more on the right and low in the sky (the wardrobe's doors, the sheen of the right wall in
        IMG_4538 and IMG_4539); without them, as it is shown */
    bright(c, m = [1, 1, 1, 1, 1, 1], w = 0) { mat.color.setRGB(...(c || [1, 1, 1])); sky.value.set(m[0], m[1], m[2]); land.value.set(m[3], m[4], m[5]); grey.value = c ? 0.15 : 0; white.value = c ? w : 0; if (c) lift.value = 1; },
    /** shows an hour (the one before it stays until the new picture is here); resolves to whether it is there */
    setHour(h) { hour = HOURS.includes(h) ? h : 'sang'; const want = hour; return get(want).then(t => { if (!t || gone || want !== hour) return false; const had = mat.map; if (had && had !== t) had.dispose(); mat.map = t; shown = want; if (!had) mat.needsUpdate = true; return true; }); },
    /** how far into the room the eye is */
    animate(cam) { const k = THREE.MathUtils.smoothstep(cam.position.z, 0.7, 3.2); lift.value = 1 + (LIFT[hour || 'sang'] - 1) * k; mat.color.setRGB(...TURN[hour || 'sang'].map(v => 1 + (v - 1) * k)); },
    dispose() { gone = true; for (const p of Object.values(tex)) Promise.resolve(p).then(t => t && t.dispose()); },
  };
}
