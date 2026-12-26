/* Lights that are points: a string of bulbs on a tree, lamps far off, windows across the water. One draw call for all the rows given; each is drawn as large as it is and no smaller than a few pixels, the fainter the
   smaller it would be. The place's animate() sets uPx (the picture's height over twice the tangent of half its angle) and uMore. Used by long-beach and main-street-garden-grove. */
import * as THREE from 'three';

const DOT = 'vec2 q = gl_PointCoord - 0.5; float r2 = dot(q, q) * 4.0; if (r2 > 1.0) discard;';
/** steady lights: rows of [x, y, z, colour, size in metres, strength] */
export function lights(rows, uPx, uMore, name) {
  const P = [], C = [], S = [], c = new THREE.Color(); for (const [x, y, z, col, s, k] of rows) { P.push(x, y, z); c.set(col); C.push(c.r * k, c.g * k, c.b * k); S.push(s); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('aC', new THREE.Float32BufferAttribute(C, 3)); g.setAttribute('aS', new THREE.Float32BufferAttribute(S, 1));
  const m = new THREE.ShaderMaterial({ uniforms: { uPx, uMore }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: 'attribute vec3 aC; attribute float aS; uniform float uPx, uMore; varying vec3 vC; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * p; float s = aS * uPx / -p.z * 3.6, m = max(s, 3.6); vC = aC * uMore * min(1.0, s * s / (m * m) + 0.12); gl_PointSize = min(m, 90.0); }',
    fragmentShader: `varying vec3 vC; void main(){ ${DOT} float k = exp(-r2 * 16.0) + 0.09 * (1.0 - r2) * (1.0 - r2) * (1.0 - r2); gl_FragColor = vec4(vC * k, 1.0);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` });
  m.name = name; m.userData.noCast = true; const o = new THREE.Points(g, m); o.name = name; o.frustumCulled = false; o.renderOrder = 4; o.layers.enable(1); return o;
}
