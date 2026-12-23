/* What stands about in numbers — trees, clumps of leaves, tufts — is drawn a shape at a time, every copy of it at once, whether
   he looks that way or not. Here each shape's list is cut to the copies within his field of view and a margin round it, anew when
   he has turned a few degrees or walked a step. In the morning, when they throw shadows, those near him stay whichever way he looks. */
import * as THREE from 'three';

const TURN = 0.06, STEP = 1.2, NEAR = 70;                 // after how much of a turn (radians) and of a walk (metres) the lists are cut anew; how near to him all are kept in the morning
/** the crowds of one group: every instanced mesh in it, its whole list kept aside; cut(planes, eye, near) leaves in it only what those planes hold */
export function crowd(group) {
  const all = [], m = new THREE.Matrix4(), c = new THREE.Vector3();
  group.traverse(o => {
    if (!o.isInstancedMesh || o.count < 6) return; if (!o.geometry.boundingSphere) o.geometry.computeBoundingSphere();
    const n = o.count, s = o.geometry.boundingSphere, at = new Float32Array(n * 4), M = o.instanceMatrix.array.slice(0, n * 16);
    for (let i = 0; i < n; i++) { m.fromArray(M, i * 16); c.copy(s.center).applyMatrix4(m); at[4 * i] = c.x; at[4 * i + 1] = c.y; at[4 * i + 2] = c.z; at[4 * i + 3] = s.radius * m.getMaxScaleOnAxis(); }
    o.instanceMatrix.setUsage(THREE.DynamicDrawUsage); all.push({ o, n, at, M, C: o.instanceColor ? o.instanceColor.array.slice(0, n * 3) : null, shown: n });
  });
  return function cut(planes, eye, near) {
    for (const q of all) {
      const { o, n, at, M, C } = q, W = o.instanceMatrix.array, K = o.instanceColor && o.instanceColor.array; let k = 0;
      for (let i = 0; i < n; i++) {
        const x = at[4 * i], y = at[4 * i + 1], z = at[4 * i + 2], d = Math.hypot(x - eye.x, y - eye.y, z - eye.z), r = at[4 * i + 3] + 1.5 + d * 0.09; let on = true;
        if (d - r > near) for (const p of planes) if (p.normal.x * x + p.normal.y * y + p.normal.z * z + p.constant < -r) { on = false; break; }
        if (!on) continue; for (let e = 0; e < 16; e++) W[16 * k + e] = M[16 * i + e]; if (K) for (let e = 0; e < 3; e++) K[3 * k + e] = C[3 * i + e]; k++;
      }
      o.count = k; if (k) { o.instanceMatrix.needsUpdate = true; if (K) o.instanceColor.needsUpdate = true; } q.shown = k;
    }
  };
}
/** tells when he has turned or walked enough: looks(cam) → the planes that bound what he sees then, else null; cam as the world hands it to its sites (engine/world/app.js proxy): position, getWorldDirection, fov, aspect */
export function gaze() {
  const cam = new THREE.PerspectiveCamera(60, 1, 0.1, 2000), f = new THREE.Frustum(), m = new THREE.Matrix4(), dir = new THREE.Vector3(), was = new THREE.Vector3(0, 9, 0), at = new THREE.Vector3(1e9, 0, 0), to = new THREE.Vector3();
  return c => {
    c.getWorldDirection(dir); if (dir.dot(was) > Math.cos(TURN) && dir.dot(was) < 1.5 && at.distanceTo(c.position) < STEP && Math.abs(cam.fov - c.fov) < 0.5 && Math.abs(cam.aspect - c.aspect) < 0.01) return null;
    was.copy(dir); at.copy(c.position); cam.fov = c.fov; cam.aspect = c.aspect; cam.position.copy(c.position); cam.lookAt(to.copy(c.position).add(dir)); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    m.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); f.setFromProjectionMatrix(m); return f.planes;
  };
}
export { NEAR };
