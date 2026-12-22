/* What he saw out of this window: one wide picture for each hour, put together from the pictures and films he took from
   it (data/view/), each laid where its camera pointed — noon of 22/11/2020 (IMG_4540), the evening with the piece of
   rainbow of 24/11 (IMG_4552 and its film IMG_4554), the night he came, 19/11 (IMG_4524, IMG_4525); what those do not
   reach comes out of the evening's wide film (IMG_4564) and New Year's night (IMG_4725), in the hour's own colours.
   Drawn far off, all round the window's side, as the plain look shows the place; the animated look keeps the drawn city
   (view.js), which is also what stands there until the picture has come. Nothing is made when this file is read. */
import * as THREE from 'three';

/** what the pictures cover, in degrees: bearing from straight out of the window (right is plus), height over the horizon */
export const SPAN = { a0: -66, a1: 84, e0: -54, e1: 44 };
/* how the pictures lie to the room: they were put together by cameras solved less well than the ones the room now stands on, and laid against IMG_4537 and IMG_4538 (a hundred and ninety
   points of the town shared, a seventh of a degree apart) all of it is turned 2.6° to the left and 1° down, and is a fortieth smaller than was thought (the telephone's lens is that much
   longer) — degrees, and degrees of the picture to one of the world */
export const LAID = { turn: 2.64, tilt: 1.05, k: 1 / 0.975 };
const HOURS = ['sang', 'chieu', 'toi'];
/* from deep in the room a camera sees to the room: by day what is outside turns lighter and paler the farther off the window is, the sky before the land (IMG_4537 from three
   metres, IMG_4538 and IMG_4539 from four and a half and five), at night, with the lamps on, darker (IMG_4527); by the window it is as he took it. For each hour, three metres
   from the window and five: a power on the picture's values, how strong its red, green and blue, and how much stronger again the sky */
const DEEP = { sang: [[0.42, 1.28, 1.13, 0.97, 1.14], [0.36, 1.58, 1.44, 1.16, 0.93]], chieu: [[0.74, 1.06, 1.04, 1, 1], [0.7, 1.12, 1.08, 1.02, 1.04]], toi: [[1.25, 1, 1, 1, 1], [1.25, 1, 1, 1, 1]] };

/* (for what mirrors it, by day: nothing of the picture, but how bright each part of what is outside was in truth: lit.js, `parts`) */
const PARTS = `
	if (uByPart > 0.5) {
		float a = (vMapUv.x * 150.0 - 66.0) / ${LAID.k.toFixed(5)} - ${LAID.turn.toFixed(3)}, up = (vMapUv.y * 98.0 - 54.0) / ${LAID.k.toFixed(5)} - ${LAID.tilt.toFixed(3)} * cos(radians(a)), low = smoothstep(0.0, 1.6, up), high = smoothstep(11.0, 19.0, up), w[6], e = 1.0, q; vec3 row = vec3(1.0 - low, low - high, high), sum = vec3(0.0);
		q = smoothstep(-49.0, -41.0, a); w[0] = e - q; e = q; q = smoothstep(-26.0, -18.0, a); w[1] = e - q; e = q; q = smoothstep(-4.0, 4.0, a); w[2] = e - q; e = q; q = smoothstep(18.0, 26.0, a); w[3] = e - q; e = q; q = smoothstep(41.0, 49.0, a); w[4] = e - q; w[5] = q;
		for (int i = 0; i < 6; i++) sum += w[i] * (row.x * uPart[i] * uHue[0] + row.y * uPart[i + 6] * uHue[1] + row.z * uPart[i + 12] * uHue[2]); diffuseColor.rgb = sum * diffuse;
	}`;

export function buildOutlook(scene, eye, at) {
  const R = 900, nu = 60, nv = 40, pos = [], uv = [], idx = [], { a0, a1, e0, e1 } = SPAN, r = Math.PI / 180;
  /* wider than the pictures: their edge rows and columns go on (what is there is only seen along the wall, or straight down) */
  const A = [-100, 100], E = [-90, 90];
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) {
    const a = A[0] + (A[1] - A[0]) * i / nu, e = E[0] + (E[1] - E[0]) * j / nv, c = Math.cos(e * r);
    pos.push(eye[0] + R * Math.sin(a * r) * c, eye[1] + R * Math.sin(e * r), eye[2] - R * Math.cos(a * r) * c); uv.push(((a + LAID.turn) * LAID.k - a0) / (a1 - a0), ((e + LAID.tilt * Math.cos(a * r)) * LAID.k - e0) / (e1 - e0));
  }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i, b = a + 1, c = a + nu + 1, d = c + 1; idx.push(a, b, c, b, d, c); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  const lift = { value: 1 }, sky = { value: new THREE.Vector3(1, 1, 1) }, land = { value: new THREE.Vector3(1, 1, 1) }, grey = { value: 0 }, white = { value: 0 }, side = { value: new THREE.Vector2() }, parts = { value: new Float32Array(18) }, hues = { value: [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()] }, byPart = { value: 0 }, mat = new THREE.MeshBasicMaterial({ toneMapped: false, fog: false, side: THREE.DoubleSide, depthWrite: false });
  mat.onBeforeCompile = s => { s.uniforms.uLift = lift; s.uniforms.uSky = sky; s.uniforms.uLand = land; s.uniforms.uGrey = grey; s.uniforms.uWhite = white; s.uniforms.uSide = side; s.uniforms.uPart = parts; s.uniforms.uHue = hues; s.uniforms.uByPart = byPart; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uLift, uGrey, uWhite; uniform vec2 uSide; uniform vec3 uSky, uLand; uniform float uPart[18], uByPart; uniform vec3 uHue[3];').replace('#include <map_fragment>', '#include <map_fragment>\n\t{ vec3 c = max(diffuseColor.rgb, vec3(1e-4)); diffuseColor.rgb = mix(pow(c, vec3(uLift)), c * pow(dot(c, vec3(0.3, 0.5, 0.2)), uLift - 1.0), 0.6 * (1.0 - smoothstep(0.2, 2.0, vMapUv.y * 98.0 - 54.0))); }\n\t{ float up = vMapUv.y * 98.0 - 54.0, right = clamp((vMapUv.x * 150.0 - 96.0) / 30.0, 0.0, 1.0), s = up < 20.0 ? mix(uSky.x, uSky.y, clamp((up - 4.0) / 16.0, 0.0, 1.0)) : mix(uSky.y, uSky.z, clamp((up - 20.0) / 16.0, 0.0, 1.0)); diffuseColor.rgb *= mix(mix(uLand.y, uLand.z, right), mix(s, uLand.x, right), smoothstep(0.6, 2.2, up)); { float a = vMapUv.x * 150.0 - 66.0; diffuseColor.rgb *= (1.0 - uSide.x * clamp((-a - 22.0) / 24.0, 0.0, 1.0)) * (1.0 + uSide.y * (clamp((a - 56.0) / 14.0, 0.0, 1.0) + 1.5 * clamp((a - 70.0) / 12.0, 0.0, 1.0))); } diffuseColor.rgb = mix(diffuseColor.rgb, vec3(dot(diffuseColor.rgb, vec3(0.3, 0.5, 0.2))), uGrey + uWhite * (1.0 - clamp((up - 8.0) / 12.0, 0.0, 1.0)) * max(clamp((vMapUv.x * 150.0 - 88.0) / 16.0, 0.0, 1.0), smoothstep(0.6, 2.2, up))); }' + PARTS); };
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
        `sides` how much dimmer far on the left, how much brighter far on the right (bake.py: SIDES);
        and a little whiter than the telephone drew it, `w` more on the right and low in the sky (the wardrobe's doors, the sheen of the right wall in
        IMG_4538 and IMG_4539); or its `parts` alone (lit.js); without them, as it is shown */
    bright(c, m = [1, 1, 1, 1, 1, 1], w = 0, sides = [0, 0]) { byPart.value = 0; if (c && c.of) { byPart.value = 1; parts.value.set(c.of.flat()); c.seen.forEach((h, i) => hues.value[i].set(...h)); mat.color.setScalar(c.k); lift.value = 1; return; } mat.color.setRGB(...(c || [1, 1, 1])); sky.value.set(m[0], m[1], m[2]); land.value.set(m[3], m[4], m[5]); grey.value = c ? 0.04 : 0; white.value = c ? w : 0; side.value.set(...(c ? sides : [0, 0])); if (c) lift.value = 1; },
    /** shows an hour (the one before it stays until the new picture is here); resolves to whether it is there */
    setHour(h) { hour = HOURS.includes(h) ? h : 'sang'; const want = hour; return get(want).then(t => { if (!t || gone || want !== hour) return false; const had = mat.map; if (had && had !== t) had.dispose(); mat.map = t; shown = want; if (!had) mat.needsUpdate = true; return true; }); },
    /** how far into the room the eye is */
    animate(cam) { const z = cam.position.z, k = THREE.MathUtils.smoothstep(z, 0.7, 3.2), q = THREE.MathUtils.smoothstep(z, 3.1, 4.9), [a, b] = DEEP[hour || 'sang'], [p, r, g_, b_, s] = a.map((v, i) => 1 + (v - 1) * k + (b[i] - v) * q); lift.value = p; mat.color.setRGB(r, g_, b_); sky.value.setScalar(s); land.value.set(s, 1, 1); },
    dispose() { gone = true; for (const p of Object.values(tex)) Promise.resolve(p).then(t => t && t.dispose()); },
  };
}
