/* A looking glass on the wall of a room made beforehand (engine/glow.js). What such a room keeps for its varnish and its tiles, one small soft picture of itself, will not do for a mirror as tall as a child: here the glass shows
   the room as it is seen from where he stands. The room is drawn a second time from his place on the other side of the glass, through the glass as through a window, so that the picture lies on it corner to corner.

   What it costs, and when: only while the glass is in sight, within `reach` metres and before him, and only when he has moved, the eye has opened or closed or the hour has changed; looking about from one spot costs nothing,
   and a phone draws it at every second step. The picture is written down as the screen has it (tone, white, sRGB), so that every material keeps the one program it has and none is made or changed for it.

     const glass = lookingGlass({ renderer, scene, set, zone: 'truoc' });     … in tick: glass.tick(cam);     … glass.dispose(); */
import * as THREE from 'three';

const VERT = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }', FRAG = 'uniform sampler2D tRoom; varying vec2 vUv; void main() { gl_FragColor = vec4(texture2D(tRoom, vUv).rgb, 1.0); }';

/** set: what glow() gave · zone, material: which of its panes is the glass (a flat quad) · keep: how much of the light the old glass gives back · reach: metres (9, on a phone 5.5) · height: of the picture, in pixels */
export function lookingGlass({ renderer, scene, set, zone, material = 'mirror', keep = 0.66, reach, height }) {
  const phone = typeof matchMedia !== 'undefined' && matchMedia('(pointer: coarse)').matches, far = reach || (phone ? 5.5 : 9), tall = height || (phone ? 896 : 1216), eye = new THREE.PerspectiveCamera(), E = new THREE.Vector3(), was = new THREE.Vector3(1e9, 0, 0), mid = new THREE.Vector3(), a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), q = new THREE.Vector3();
  const right = new THREE.Vector3(), up = new THREE.Vector3(), out = new THREE.Vector3(), M = new THREE.Matrix4(), sees = new THREE.Frustum(), ball = new THREE.Sphere(); eye.matrixAutoUpdate = eye.matrixWorldAutoUpdate = false;
  let mesh = null, pane = null, target = null, open = 0, hour = null, skip = false, gone = false; const cost = { calls: 0, tris: 0 };
  /* the picture hangs in the old glass as a pane of its own, and one of the two is drawn: so no mesh ever wears another's material, and what hides the glass hides both */
  const hang = on => { if (pane.visible === on) return; pane.visible = on; if (on) mesh.layers.disable(0); else mesh.layers.enable(0); };

  set.built.then(() => {
    if (gone) return; mesh = set.meshes.find(m => m.userData.q.zone === zone && m.material.userData.glow && m.material.userData.glow.id === material && m.geometry.attributes.position.count === 4); if (!mesh) return;
    // its corners as one sees them from behind the wall: a below on the left, b below on the right, c above on the left; `out` points to that side
    const P = mesh.geometry.attributes.position, N = mesh.geometry.attributes.normal, V = [0, 1, 2, 3].map(i => new THREE.Vector3().fromBufferAttribute(P, i)).sort((s, t) => s.y - t.y); out.fromBufferAttribute(N, 0).negate().normalize();
    const low = V.slice(0, 2), high = V.slice(2); up.copy(high[0]).add(high[1]).sub(low[0]).sub(low[1]).normalize(); right.crossVectors(up, out).normalize(); low.sort((s, t) => s.dot(right) - t.dot(right)); high.sort((s, t) => s.dot(right) - t.dot(right)); a.copy(low[0]); b.copy(low[1]); c.copy(high[0]);
    out.crossVectors(right, up); mid.copy(b).add(c).multiplyScalar(0.5); ball.set(mid, b.distanceTo(c) / 2);
    const uv = new Float32Array(8), w = b.distanceTo(a), h = c.distanceTo(a); for (let i = 0; i < 4; i++) { q.fromBufferAttribute(P, i).sub(a); uv[2 * i] = q.dot(right) / w; uv[2 * i + 1] = q.dot(up) / h; }
    const g = mesh.geometry.clone(); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    target = new THREE.WebGLRenderTarget(Math.round(tall * w / h / 8) * 8, tall, { samples: 4, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, anisotropy: 4 }); target.texture.colorSpace = THREE.SRGBColorSpace; target.texture.internalFormat = 'RGBA8'; target.isXRRenderTarget = true;      // (so three writes into it what it would write on the screen)
    pane = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: { tRoom: { value: target.texture } }, vertexShader: VERT, fragmentShader: FRAG, toneMapped: false })); pane.renderOrder = mesh.renderOrder; pane.visible = false; mesh.add(pane);
  }).catch(() => {});

  function draw() {
    /* he stands at E; the light that comes to him off the glass comes from where he would stand behind it */
    const d = q.copy(E).sub(a).dot(out); eye.position.copy(E).addScaledVector(out, -2 * d); const n = -d, la = a.clone().sub(eye.position), lb = b.clone().sub(eye.position), lc = c.clone().sub(eye.position);
    eye.matrixWorld.makeBasis(right, up, out).setPosition(eye.position); eye.matrixWorldInverse.copy(eye.matrixWorld).invert(); eye.near = n; eye.far = 400;
    eye.projectionMatrix.makePerspective(right.dot(la), right.dot(lb), up.dot(lc), up.dot(la), n, eye.far); eye.projectionMatrixInverse.copy(eye.projectionMatrix).invert();
    const marks = scene.children.filter(o => o.visible && (o.isSprite || (o.isMesh && o.renderOrder >= 19))), x = renderer.toneMappingExposure, before = renderer.getRenderTarget(), sh = renderer.shadowMap.autoUpdate; for (const o of marks) o.visible = false;
    mesh.visible = false; renderer.shadowMap.autoUpdate = false; renderer.toneMappingExposure = x * keep; renderer.setRenderTarget(target); renderer.render(scene, eye); cost.calls = renderer.info.render.calls; cost.tris = renderer.info.render.triangles;
    renderer.setRenderTarget(before); renderer.toneMappingExposure = x; renderer.shadowMap.autoUpdate = sh; mesh.visible = true; for (const o of marks) o.visible = true;
  }

  return {
    /** what the last picture in the glass cost */ cost,
    tick(cam) {
      if (!pane || !cam || !set.group.visible) return; if (scene.userData.look) { hang(false); was.x = 1e9; return; }      // (another way of drawing the place has its own way with glass)
      E.copy(cam.position); if (q.copy(E).sub(a).dot(out) > -0.03 || E.distanceTo(mid) > far || !mesh.visible) { hang(false); was.x = 1e9; return; }
      cam.updateMatrixWorld(); sees.setFromProjectionMatrix(M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); if (!sees.intersectsSphere(ball)) return;
      const x = renderer.toneMappingExposure, first = was.x > 1e8, moved = first || was.distanceToSquared(E) > 1e-6 || Math.abs(x / open - 1) > 0.004 || hour !== set.hour; if (!moved) return; if (phone && !first && (skip = !skip)) return;
      draw(); was.copy(E); open = x; hour = set.hour; hang(true);
    },
    dispose() { gone = true; if (target) target.dispose(); if (pane) { pane.material.dispose(); pane.geometry.dispose(); } },
  };
}
