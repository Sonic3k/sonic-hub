/* The water by night: what is over it seen upside down in it. A camera under the water looks up at what is far (layer 1: the liner, the lights, the shells, the smoke, the far land, the sky) and draws it small;
   the water then shows that picture broken by its ripples: long wavering columns, as his pictures have them. */
import * as THREE from 'three';
import { SEA } from './plan.js';

export function buildSea(scene, renderer) {
  const W = 1024, H = 512, rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }), cam = new THREE.PerspectiveCamera(); cam.layers.set(1);
  /* the same picture drawn out upright: what the many small waves far off make of a light (a tall soft column) */
  const opt = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: false }, lo = new THREE.WebGLRenderTarget(W, 128, opt), soft = new THREE.WebGLRenderTarget(W, 128, opt), flat = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), sc = new THREE.Scene();
  const pull = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { uS: { value: null }, uR: { value: 0 } }, vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }', fragmentShader: 'uniform sampler2D uS; uniform float uR; varying vec2 vU; void main(){ vec3 r = vec3(0.0); float t = 0.0; for (int i = -16; i <= 16; i++) { float f = float(i) / 16.0, k = exp(-f * f * 3.0); r += min(texture2D(uS, vec2(vU.x, clamp(vU.y + f * uR, 0.002, 0.998))).rgb, vec3(12.0)) * k; t += k; } gl_FragColor = vec4(r / t, 1.0); }' }), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), pull); quad.frustumCulled = false; sc.add(quad);
  const mat = new THREE.ShaderMaterial({ uniforms: { uT: { value: 0 }, uMir: { value: rt.texture }, uSoft: { value: soft.texture }, uM: { value: new THREE.Matrix4() }, uK: { value: 1 }, uDeep: { value: new THREE.Color('#03050a') } },
    vertexShader: 'varying vec3 vP; void main(){ vP = (modelMatrix * vec4(position, 1.0)).xyz; gl_Position = projectionMatrix * viewMatrix * vec4(vP, 1.0); }',
    fragmentShader: `uniform float uT; uniform sampler2D uMir, uSoft; uniform mat4 uM; uniform float uK; uniform vec3 uDeep; varying vec3 vP;
      float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
      float vn(vec2 p){ vec2 i = floor(p), f = fract(p), u = f*f*(3.0-2.0*f); return mix(mix(h21(i), h21(i+vec2(1,0)), u.x), mix(h21(i+vec2(0,1)), h21(i+vec2(1,1)), u.x), u.y); }
      void main(){
        vec3 V = cameraPosition - vP; float d = length(V.xz), g = V.y / length(V); vec2 q = vP.xz;
        // ripples; the farther, the more of them one point covers
        float foot = d * 0.0012 / max(g, 0.004), w1 = vn(q / 2.3 + vec2(uT * 0.30, uT * 0.42)) - 0.5, w2 = vn(q / 0.8 + vec2(7.0 - uT * 0.5, uT * 0.6)) - 0.5, w3 = vn(q / 13.0 + vec2(uT * 0.10, uT * 0.12)) - 0.5;
        float a1 = 1.0 - smoothstep(0.5, 4.0, foot), a2 = 1.0 - smoothstep(0.18, 1.4, foot), a3 = 1.0 - smoothstep(3.0, 22.0, foot), w4 = vn(q / vec2(46.0, 60.0) + uT * 0.05) - 0.5; float tilt = 0.050 * w1 * a1 + 0.045 * w2 * a2 + 0.030 * w3 * a3 + 0.022 * w4, side = 0.010 * (w2 * a2 + w1 * a1);
        vec4 c = uM * vec4(vP, 1.0); vec2 uv = c.xy / c.w * 0.5 + 0.5; tilt *= uK; side *= uK; float s = 0.020 * min(uK, 1.5); vec3 r = vec3(0.0); float t = 0.0;
        for (int i = -6; i <= 6; i++) { float f = float(i) / 6.0, k = exp(-f * f * 1.6); vec2 p = uv + vec2(side * (0.6 + 0.4 * f), tilt + f * s); vec3 m = texture2D(uMir, clamp(p, 0.002, 0.998)).rgb; r += min(m, vec3(9.0)) * k; t += k; }
        r = mix(texture2D(uSoft, clamp(uv + vec2(side, tilt), 0.002, 0.998)).rgb * 1.25 * t, r, a1 * 0.75 / max(1.0, uK * 0.5)); float F = 0.05 + 0.95 * pow(1.0 - clamp(g, 0.0, 1.0), 4.0); vec3 col = uDeep + r / t * F * 0.85;
        gl_FragColor = vec4(col, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
  mat.name = 'sea'; mat.userData.noCast = true; const m = new THREE.Mesh(new THREE.CircleGeometry(9000, 64).rotateX(-Math.PI / 2).translate(0, SEA, 0), mat); m.name = 'sea'; scene.add(m);
  const eye = new THREE.Vector3(), fw = new THREE.Vector3(), up = new THREE.Vector3(), bias = new THREE.Matrix4(), info = { calls: 0, tris: 0 };
  /** draw what the water shows for this eye; px(h): told how many lines the picture has, for what is drawn as points */
  function reflect(camera, px) {
    camera.updateMatrixWorld(); eye.setFromMatrixPosition(camera.matrixWorld); if (eye.y < SEA + 0.2) return; fw.set(0, 0, -1).transformDirection(camera.matrixWorld); up.set(0, 1, 0).transformDirection(camera.matrixWorld);
    cam.fov = Math.min(110, camera.fov * 1.12); cam.aspect = camera.aspect; cam.near = 5; cam.far = camera.far; cam.updateProjectionMatrix(); cam.position.set(eye.x, 2 * SEA - eye.y, eye.z); cam.up.set(-up.x, up.y, -up.z); cam.up.set(0, 1, 0); cam.lookAt(eye.x + fw.x, 2 * SEA - eye.y - fw.y, eye.z + fw.z); cam.updateMatrixWorld();
    const was = renderer.getRenderTarget(), nu = renderer.shadowMap.needsUpdate, clear = renderer.autoClear; renderer.shadowMap.needsUpdate = false; m.visible = false; px(H / (2 * Math.tan(cam.fov * Math.PI / 360)), 3.2); renderer.autoClear = true; renderer.setRenderTarget(rt); renderer.render(scene, cam); info.calls = renderer.info.render.calls; info.tris = renderer.info.render.triangles; { const K = Math.min(7, Math.max(0.6, 0.466 / Math.tan(camera.fov * Math.PI / 360))); pull.uniforms.uS.value = rt.texture; pull.uniforms.uR.value = 0.03; renderer.setRenderTarget(lo); renderer.render(sc, flat); pull.uniforms.uS.value = lo.texture; pull.uniforms.uR.value = Math.min(0.5, 0.085 * K); renderer.setRenderTarget(soft); renderer.render(sc, flat); } renderer.setRenderTarget(was); renderer.autoClear = clear; m.visible = true; renderer.shadowMap.needsUpdate = nu;
    mat.uniforms.uK.value = Math.min(7, Math.max(0.6, 0.466 / Math.tan(camera.fov * Math.PI / 360))); mat.uniforms.uM.value.copy(bias.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
  }
  return { mat, mesh: m, reflect, info, dispose() { rt.dispose(); lo.dispose(); soft.dispose(); pull.dispose(); quad.geometry.dispose(); } };
}
