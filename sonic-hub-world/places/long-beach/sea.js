/* The water by night: what is over it seen upside down in it. A camera under the water looks up at what is far (layer 1: the liner, the lights, the shells, the smoke, the far land, the sky) and draws it small;
   the water then shows that picture broken by its ripples: long wavering columns, as his pictures have them. */
import * as THREE from 'three';
import { SEA } from './plan.js';

export function buildSea(scene, renderer) {
  const W = 1024, H = 512, rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }), cam = new THREE.PerspectiveCamera(); cam.layers.set(1);
  const mat = new THREE.ShaderMaterial({ uniforms: { uT: { value: 0 }, uMir: { value: rt.texture }, uM: { value: new THREE.Matrix4() }, uDeep: { value: new THREE.Color('#03050a') } },
    vertexShader: 'varying vec3 vP; void main(){ vP = (modelMatrix * vec4(position, 1.0)).xyz; gl_Position = projectionMatrix * viewMatrix * vec4(vP, 1.0); }',
    fragmentShader: `uniform float uT; uniform sampler2D uMir; uniform mat4 uM; uniform vec3 uDeep; varying vec3 vP;
      float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
      float vn(vec2 p){ vec2 i = floor(p), f = fract(p), u = f*f*(3.0-2.0*f); return mix(mix(h21(i), h21(i+vec2(1,0)), u.x), mix(h21(i+vec2(0,1)), h21(i+vec2(1,1)), u.x), u.y); }
      void main(){
        vec3 V = cameraPosition - vP; float d = length(V.xz), g = V.y / length(V); vec2 dir = V.xz / d, q = vec2(dot(vP.xz, vec2(-dir.y, dir.x)), dot(vP.xz, dir));   // across the line of sight, and along it
        // ripples: long across, short along; the farther, the more of them one point covers
        float foot = d * 0.0012 / max(g, 0.004), w1 = vn(vec2(q.x / 5.0, q.y / 1.6 + uT * 0.55)) - 0.5, w2 = vn(vec2(q.x / 1.7 + 7.0, q.y / 0.55 - uT * 0.8)) - 0.5, w3 = vn(vec2(q.x / 21.0, q.y / 9.0 + uT * 0.22)) - 0.5;
        float a1 = 1.0 - smoothstep(0.5, 4.0, foot), a2 = 1.0 - smoothstep(0.18, 1.4, foot), a3 = 1.0 - smoothstep(3.0, 22.0, foot); float tilt = 0.050 * w1 * a1 + 0.045 * w2 * a2 + 0.030 * w3 * a3, side = 0.010 * (w2 * a2 + w1 * a1);
        vec4 c = uM * vec4(vP, 1.0); vec2 uv = c.xy / c.w * 0.5 + 0.5; float s = 0.018 + 0.030 * (1.0 - a1); vec3 r = vec3(0.0); float t = 0.0;
        for (int i = -4; i <= 4; i++) { float f = float(i) / 4.0, k = exp(-f * f * 1.6); vec2 p = uv + vec2(side * (0.6 + 0.4 * f), tilt + f * s); vec3 m = texture2D(uMir, clamp(p, 0.002, 0.998)).rgb; r += min(m, vec3(9.0)) * k; t += k; }
        float F = 0.05 + 0.95 * pow(1.0 - clamp(g, 0.0, 1.0), 4.0); vec3 col = uDeep + r / t * F * 0.92;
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
    const was = renderer.getRenderTarget(), nu = renderer.shadowMap.needsUpdate, clear = renderer.autoClear; renderer.shadowMap.needsUpdate = false; m.visible = false; px(H / (2 * Math.tan(cam.fov * Math.PI / 360))); renderer.autoClear = true; renderer.setRenderTarget(rt); renderer.render(scene, cam); info.calls = renderer.info.render.calls; info.tris = renderer.info.render.triangles; renderer.setRenderTarget(was); renderer.autoClear = clear; m.visible = true; renderer.shadowMap.needsUpdate = nu;
    mat.uniforms.uM.value.copy(bias.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
  }
  return { mat, mesh: m, reflect, info, dispose() { rt.dispose(); } };
}
