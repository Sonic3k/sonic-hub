/* Still water in what is made beforehand (engine/glow.js): a temple's well, a pond, a lake. The colour of the water and the light on it are the set's own; here it is given
   what still water does besides: it returns what stands round it, more the flatter one looks at it, a little shaken by the air.

     const w = still(set, { hide: () => [objects], mirror: true, reach: 80 })   →  { tick(dt), dispose() } or null: no water in it

   Such water is dark, green and quite still, and returns a little more than clear water would. Water is every material whose name begins with `nuoc`. mirror: what stands round it is drawn once more, seen from under the water, while it is in the picture and he is within `reach` metres; hide: what
   need not be seen in it. Without a mirror, and from farther off, it returns an even dark green under the sky, as water between trees does. */
import * as THREE from 'three';

const COARSE = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches;
export function still(set, { hide = () => [], mirror = true, reach = 80 } = {}) {
  const mats = set.mats.filter(m => /^nuoc/.test(m.name)); if (!mats.length) return null; const water = []; set.group.traverse(o => { if (o.isMesh && mats.includes(o.material)) water.push(o); });
  // one face of water in a set returns a picture: the well or the lake, not the small basins green with weed (their faces lie at other heights)
  const main = (mirror && (water.find(o => o.material.name !== 'nuocxanh') || water[0])) || null, uT = { value: 0 }, own = () => ({ tRef: { value: null }, uRefAt: { value: new THREE.Matrix4() }, uRefOn: { value: 0 }, uT });
  const U = own(); let rt = null, last = -1, turn = 0, dead = false;
  for (const m of mats) {
    const was = m.onBeforeCompile, key = m.customProgramCacheKey;
    m.onBeforeCompile = (sh, r) => {
      was.call(m, sh, r); Object.assign(sh.uniforms, main && m === main.material ? U : own());
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform mat4 uRefAt; varying vec4 vRef;').replace('#include <project_vertex>', '#include <project_vertex>\nvRef = uRefAt * modelMatrix * vec4(transformed, 1.0);');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D tRef; uniform float uRefOn, uT; varying vec4 vRef;').replace('#include <opaque_fragment>', `
{
  vec3 wv = normalize(cameraPosition - vWp); vec2 q = vWp.xz;
  float a = sin(q.x * 1.3 + uT * 0.8 + sin(q.y * 0.7 + uT * 0.45) * 1.4) * 0.5 + sin(q.y * 1.9 - uT * 0.6 + q.x * 0.5) * 0.5, b = sin(q.x * 6.1 - uT * 1.3 + sin(q.y * 4.3) * 1.1) * 0.5 + sin(q.y * 7.3 + uT * 1.1 + q.x * 2.2) * 0.5, k = 0.0022 * a + 0.0010 * b;
  outgoingLight *= 0.62; float f = 0.05 + 0.95 * pow(1.0 - clamp(wv.y + k * 2.0, 0.0, 1.0), 4.0); vec3 low = outgoingLight * vec3(1.05, 1.2, 0.95) * 0.9, got = low;
  if (uRefOn > 0.0) { vec2 at = vRef.xy / vRef.w + vec2(k * 0.7, k * 2.4); got = mix(low, texture2D(tRef, clamp(at, 0.002, 0.998)).rgb, uRefOn); }
  outgoingLight = mix(outgoingLight, got, f * 0.92);
}
#include <opaque_fragment>`);
    };
    m.customProgramCacheKey = () => key.call(m) + ' still'; m.needsUpdate = true;
  }
  /* what it returns: the same scene seen from under it, all that lies below its face cut away (three's own Reflector does it so) */
  const cam = new THREE.PerspectiveCamera(), R = new THREE.Vector3(), E = new THREE.Vector3(), N = new THREE.Vector3(0, 1, 0), V = new THREE.Vector3(), L = new THREE.Vector3(), T = new THREE.Vector3(), rot = new THREE.Matrix4(), plane = new THREE.Plane(), clip = new THREE.Vector4(), q = new THREE.Vector4(), box = new THREE.Box3();
  function draw(renderer, eye, mesh) {
    if (last === renderer.info.render.frame || dead) return; E.setFromMatrixPosition(eye.matrixWorld); if (!eye.isPerspectiveCamera) return;
    box.copy(mesh.geometry.boundingBox || (mesh.geometry.computeBoundingBox(), mesh.geometry.boundingBox)).applyMatrix4(mesh.matrixWorld); const y = box.max.y, d = box.distanceToPoint(E); if (E.y < y + 0.05 || d > reach) { U.uRefOn.value = 0; return; }
    U.uRefOn.value = Math.min(1, (reach - d) / 15); if (COARSE && rt && (turn ^= 1)) return; const size = renderer.getDrawingBufferSize(new THREE.Vector2()), w = Math.min(COARSE ? 420 : 900, Math.round(size.x * 0.6)), h = Math.max(2, Math.round(w * size.y / size.x));
    if (!rt || rt.width !== w || rt.height !== h) { if (rt) rt.dispose(); rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: COARSE ? 0 : 4 }); U.tRef.value = rt.texture; }
    R.set(0, y, 0); V.subVectors(R, E).reflect(N).negate().add(R); rot.extractRotation(eye.matrixWorld); L.set(0, 0, -1).applyMatrix4(rot).add(E); T.subVectors(R, L).reflect(N).negate().add(R);
    cam.position.copy(V); cam.up.set(0, 1, 0).applyMatrix4(rot).reflect(N); cam.lookAt(T); cam.fov = eye.fov; cam.aspect = eye.aspect; cam.near = eye.near; cam.far = eye.far; cam.zoom = eye.zoom; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    U.uRefAt.value.set(0.5, 0, 0, 0.5, 0, 0.5, 0, 0.5, 0, 0, 0.5, 0.5, 0, 0, 0, 1).multiply(cam.projectionMatrix).multiply(cam.matrixWorldInverse);
    plane.setFromNormalAndCoplanarPoint(N, R).applyMatrix4(cam.matrixWorldInverse); clip.set(plane.normal.x, plane.normal.y, plane.normal.z, plane.constant); const P = cam.projectionMatrix.elements; q.set((Math.sign(clip.x) + P[8]) / P[0], (Math.sign(clip.y) + P[9]) / P[5], -1, (1 + P[10]) / P[14]); clip.multiplyScalar(2 / clip.dot(q)); P[2] = clip.x; P[6] = clip.y; P[10] = clip.z + 1 - 0.003; P[14] = clip.w;
    let scene = mesh; while (scene.parent) scene = scene.parent; const off = [...water, ...hide()].filter(o => o && o.visible), to = renderer.getRenderTarget(), sh = renderer.shadowMap.autoUpdate; for (const o of off) o.visible = false; renderer.shadowMap.autoUpdate = false; renderer.setRenderTarget(rt); renderer.state.buffers.depth.setMask(true); if (renderer.autoClear === false) renderer.clear();
    renderer.render(scene, cam); renderer.shadowMap.autoUpdate = sh; renderer.setRenderTarget(to); for (const o of off) o.visible = true; if (eye.viewport !== undefined) renderer.state.viewport(eye.viewport);
    last = renderer.info.render.frame;                                         // (a picture in a picture counts as a frame of its own)
  }
  if (main) main.onBeforeRender = (r, s, c) => { if (c !== cam) draw(r, c, main); };
  return { /** the water that returns a picture */ face: main, tick(dt) { uT.value += dt; }, dispose() { dead = true; if (rt) rt.dispose(); } };
}
