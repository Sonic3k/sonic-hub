/* What the sites of a world built by hand share: a growing mesh of coloured quads (first written in
   places/south-bay/anza.js, which still carries its own copy). */
import * as THREE from 'three';

/** the solids of a thing that runs from a to b, `half` thick to each side: boxes square to the map, as many as it takes for a
    run that stands aslant to be no thicker than 3 cm more than it is drawn (one box round the Anza alley's wall, 156 m long and
    a degree out of true, stood 1.1 m wide in the alley: he was held by nothing he could see) */
export function solidsAlong(a, b, half, y0, y1) {
  const dx = b[0] - a[0], dz = b[1] - a[1], n = Math.max(1, Math.ceil(Math.min(Math.abs(dx), Math.abs(dz)) / 0.03));
  return Array.from({ length: n }, (_, k) => { const p = [a[0] + dx * k / n, a[1] + dz * k / n], q = [a[0] + dx * (k + 1) / n, a[1] + dz * (k + 1) / n]; return { x0: Math.min(p[0], q[0]) - half, x1: Math.max(p[0], q[0]) + half, y0, y1, z0: Math.min(p[1], q[1]) - half, z1: Math.max(p[1], q[1]) + half }; });
}
/** a growing mesh: quads with a colour each (anticlockwise seen from the side they face); uv from the world, one
    repeat of the texture every `s` metres, unless the quad brings its own */
export function Acc(s = 2) {
  const pos = [], nor = [], col = [], uv = [], idx = [];
  const A = {
    quad(a, b, c, d, k, uvs) {
      const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2];
      let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
      const i0 = pos.length / 3, ax = Math.abs(nx), ay = Math.abs(ny), az = Math.abs(nz);
      [a, b, c, d].forEach((p, i) => {
        pos.push(p[0], p[1], p[2]); nor.push(nx, ny, nz); col.push(k.r, k.g, k.b);
        if (uvs) uv.push(uvs[2 * i], uvs[2 * i + 1]); else if (ay >= ax && ay >= az) uv.push(p[0] / s, p[2] / s); else if (ax >= az) uv.push(p[2] / s, p[1] / s); else uv.push(p[0] / s, p[1] / s);
      });
      idx.push(i0, i0 + 1, i0 + 2, i0, i0 + 2, i0 + 3);
    },
    tri(a, b, c, k) { A.quad(a, b, c, c, k); },
    /** a box; `skip`: faces left out, of 'xXyYzZ' (small letter: the low side) */
    box(x0, y0, z0, x1, y1, z1, k, skip = '') {
      if (!skip.includes('Y')) A.quad([x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0], k);
      if (!skip.includes('y')) A.quad([x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], k);
      if (!skip.includes('x')) A.quad([x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0], k);
      if (!skip.includes('X')) A.quad([x1, y0, z1], [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], k);
      if (!skip.includes('z')) A.quad([x1, y0, z0], [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], k);
      if (!skip.includes('Z')) A.quad([x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], k);
    },
    /** a vertical slab from (ax, az) to (bx, bz), t thick, from y0 to y1, with its top and ends; `along`: uv runs along
        it (u in metres / su, v in metres / sv) */
    slab(ax, az, bx, bz, y0, y1, t, k, su = 0, sv = 0, u0 = 0) {
      const L = Math.hypot(bx - ax, bz - az) || 1, nx = -(bz - az) / L * t / 2, nz = (bx - ax) / L * t / 2;
      const P = (x, z, sgn, y) => [x + nx * sgn, y, z + nz * sgn], uvs = su ? (a, b) => [a / su, y0 / sv, b / su, y0 / sv, b / su, y1 / sv, a / su, y1 / sv] : () => undefined;
      A.quad(P(ax, az, 1, y0), P(bx, bz, 1, y0), P(bx, bz, 1, y1), P(ax, az, 1, y1), k, uvs(u0, u0 + L));
      A.quad(P(bx, bz, -1, y0), P(ax, az, -1, y0), P(ax, az, -1, y1), P(bx, bz, -1, y1), k, uvs(u0 + L, u0));
      A.quad(P(ax, az, 1, y1), P(bx, bz, 1, y1), P(bx, bz, -1, y1), P(ax, az, -1, y1), k);
      A.quad(P(ax, az, -1, y0), P(ax, az, 1, y0), P(ax, az, 1, y1), P(ax, az, -1, y1), k);
      A.quad(P(bx, bz, 1, y0), P(bx, bz, -1, y0), P(bx, bz, -1, y1), P(bx, bz, 1, y1), k);
    },
    /** a post of `n` sides, radius r0 at its foot and r1 at its top */
    post(x, z, r0, r1, y0, y1, k, n = 8, cap = true) {
      for (let i = 0; i < n; i++) {
        const a = i / n * Math.PI * 2, b = (i + 1) / n * Math.PI * 2, ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
        A.quad([x + ca * r0, y0, z - sa * r0], [x + cb * r0, y0, z - sb * r0], [x + cb * r1, y1, z - sb * r1], [x + ca * r1, y1, z - sa * r1], k);
        if (cap) A.tri([x, y1, z], [x + ca * r1, y1, z - sa * r1], [x + cb * r1, y1, z - sb * r1], k);
      }
    },
    /** a thin bar from p to q (a wire, a rail), w by w */
    bar(p, q, w, k) {
      const dx = q[0] - p[0], dy = q[1] - p[1], dz = q[2] - p[2], L = Math.hypot(dx, dy, dz) || 1, u = [dx / L, dy / L, dz / L];
      const up = Math.abs(u[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], s = [u[1] * up[2] - u[2] * up[1], u[2] * up[0] - u[0] * up[2], u[0] * up[1] - u[1] * up[0]], sl = Math.hypot(...s);
      const e1 = s.map(v => v / sl * w / 2), e2 = [u[1] * e1[2] - u[2] * e1[1], u[2] * e1[0] - u[0] * e1[2], u[0] * e1[1] - u[1] * e1[0]];
      const c = (o, i, j) => [o[0] + e1[0] * i + e2[0] * j, o[1] + e1[1] * i + e2[1] * j, o[2] + e1[2] * i + e2[2] * j];
      for (const [i0, j0, i1, j1] of [[1, 1, -1, 1], [-1, 1, -1, -1], [-1, -1, 1, -1], [1, -1, 1, 1]]) A.quad(c(p, i0, j0), c(p, i1, j1), c(q, i1, j1), c(q, i0, j0), k);
    },
    /** a flat polygon (x, z points) at height y, facing up */
    poly(pts, y, k) {
      const v = pts.map(([x, z]) => new THREE.Vector2(x, z)), tris = THREE.ShapeUtils.triangulateShape(v, []);
      for (const [a, b, c] of tris) {
        const P = i => [pts[i][0], y, pts[i][1]], cr = (pts[b][0] - pts[a][0]) * (pts[c][1] - pts[a][1]) - (pts[b][1] - pts[a][1]) * (pts[c][0] - pts[a][0]);
        if (cr < 0) A.tri(P(a), P(b), P(c), k); else A.tri(P(a), P(c), P(b), k);
      }
    },
    /** a band w wide along a line of (x, z) points, at height y */
    band(line, w, y, k) {
      for (let i = 0; i + 1 < line.length; i++) {
        const [ax, az] = line[i], [bx, bz] = line[i + 1], L = Math.hypot(bx - ax, bz - az) || 1, nx = -(bz - az) / L * w / 2, nz = (bx - ax) / L * w / 2;
        A.quad([ax - nx, y, az - nz], [bx - nx, y, bz - nz], [bx + nx, y, bz + nz], [ax + nx, y, az + nz], k);   // (seen from above: left edge, then right)
      }
      for (let i = 1; i + 1 < line.length; i++) A.post(line[i][0], line[i][1], w / 2, w / 2, y - 0.001, y, k, 10);   // (the joints)
    },
    mesh(mat, name, cast = true) {
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
      g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
      const m = new THREE.Mesh(g, mat); m.name = name; m.castShadow = cast; m.receiveShadow = true; m.matrixAutoUpdate = false; m.updateMatrix(); return m;
    },
  };
  return A;
}
