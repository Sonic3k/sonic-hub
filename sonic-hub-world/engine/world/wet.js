/* A road after rain, at night (his last evening there, 29/12/2022: IMG_7305 to 7307, the clips IMG_7309 and 7310).

   What shines stands in it a second time, upside down and drawn out toward the eye: a wet road is a rough mirror, and a rough mirror
   smears along the line of sight and hardly across it. So each light gets one strip on the ground, from the eye's side of the point a
   true mirror would show it in to nearly under the light itself; the card lays it (nothing to work out when the eye moves).
   The road itself is darker, and far off, where one looks along it, it gives back the sky (asphalt.js, wetten()).
   How dark, how long and how bright: by eye, against those pictures. */
import * as THREE from 'three';

/** 0 a dry road, 1 one that it has just rained on; the sky's light low over the road ahead: shared by all that is wet */
export const WET = { uWet: { value: 0 }, uWetSky: { value: new THREE.Color('#3a3f4a') }, uWetLow: { value: 0 }, uPaved: { value: null }, uPavedAt: { value: new THREE.Vector3() } };

/** what is paved round the eye, seen from straight above, at his own height: 1 a street's asphalt, 0.5 concrete, 0 grass and earth, which give no light back. Taken anew when he has gone 30 m on. A square's
    meshes say which they are by a layer of their own (LAID): pave(mesh, 0 asphalt | 1 concrete) */
const LAID = [10, 11], REACH = 210;
export const pave = (mesh, kind) => { if (mesh) mesh.layers.enable(LAID[kind]); };
export function paving(renderer, scene) {
  const rt = new THREE.WebGLRenderTarget(700, 700, { format: THREE.RedFormat, generateMipmaps: false }), cam = new THREE.OrthographicCamera(-REACH, REACH, REACH, -REACH, 0, 6), at = { x: 1e9, z: 1e9, y: 1e9 }, was = new THREE.Color(), mats = ['#ffffff', '#bcbcbc'].map(c => new THREE.MeshBasicMaterial({ color: c, toneMapped: false, fog: false, side: THREE.DoubleSide }));   // (#bcbcbc: half the light)
  cam.up.set(0, 0, -1); WET.uPaved.value = rt.texture; rt.texture.name = 'what is paved';
  return {
    /** fresh: a square came or went */
    look(x, z, low, fresh) {
      if (!fresh && Math.hypot(x - at.x, z - at.z) < 30 && Math.abs(low - at.y) < 0.8) return; at.x = x; at.z = z; at.y = low; WET.uPavedAt.value.set(x, z, 1 / (2 * REACH)); cam.position.set(x, low + 3, z); cam.lookAt(x, low, z);
      const to = renderer.getRenderTarget(), a = renderer.getClearAlpha(), clear = renderer.autoClear, due = renderer.shadowMap.needsUpdate, own = scene.overrideMaterial; renderer.getClearColor(was);
      renderer.setRenderTarget(rt); renderer.setClearColor('#000000', 1); renderer.autoClear = false; renderer.clear(); renderer.shadowMap.needsUpdate = false;      // (the sun's shadows are not this picture's to draw)
      for (const k of [1, 0]) { cam.layers.set(LAID[k]); scene.overrideMaterial = mats[k]; renderer.render(scene, cam); }
      scene.overrideMaterial = own; renderer.shadowMap.needsUpdate = due; renderer.autoClear = clear; renderer.setClearColor(was, a); renderer.setRenderTarget(to);
    },
  };
}

/** a set of lights and their strips. begin(), put(…) for each, end(). `most`: how many at once */
export function streaks(root, most, name) {
  const strip = new THREE.PlaneGeometry(1, 1, 2, 10), g = new THREE.InstancedBufferGeometry(); g.setIndex(strip.index); g.setAttribute('position', strip.attributes.position); g.setAttribute('uv', strip.attributes.uv);
  const at = new THREE.InstancedBufferAttribute(new Float32Array(4 * most), 4).setUsage(THREE.DynamicDrawUsage), tint = new THREE.InstancedBufferAttribute(new Float32Array(4 * most), 4).setUsage(THREE.DynamicDrawUsage);
  g.setAttribute('at', at); g.setAttribute('tint', tint); g.instanceCount = 0;
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, blending: THREE.AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, side: THREE.DoubleSide, uniforms: { uWet: WET.uWet, uWetLow: WET.uWetLow, uPaved: WET.uPaved, uPavedAt: WET.uPavedAt },
    vertexShader: `
      attribute vec4 at, tint; uniform float uWet, uWetLow; varying vec2 vUv, vP; varying vec3 vC; varying float vM;
      void main() {
        vUv = uv; vec2 eye = cameraPosition.xz, d = at.xz - eye; float far = max( length( d ), 0.5 ), up = max( 0.35, cameraPosition.y - uWetLow ), high = max( 0.08, at.y - at.w );
        vec2 u = d / far, n = vec2( - u.y, u.x );
        float mir = far * up / ( up + high ), a = mir * 0.42, b = mix( mir, far, 0.62 ); vM = ( mir - a ) / ( b - a );
        float s = mix( a, b, uv.y ), w = tint.w * ( 0.75 + 0.5 * s / far ) + 0.012 * s;
        vec2 p = eye + u * s + n * position.x * w; vP = p;
        float sn = up / sqrt( up * up + s * s ), fresnel = 0.03 + 0.97 * pow( 1.0 - sn, 5.0 );
        vC = tint.rgb * fresnel * uWet * ( 1.0 - smoothstep( 120.0, 210.0, far ) );
        gl_Position = projectionMatrix * viewMatrix * vec4( p.x, mix( uWetLow, at.w, s / far ) + 0.02, p.y, 1.0 );
      }`,
    fragmentShader: `
      varying vec2 vUv, vP; varying vec3 vC; varying float vM; uniform sampler2D uPaved; uniform vec3 uPavedAt;
      float h( vec2 p ) { return fract( sin( dot( p, vec2( 41.3, 289.1 ) ) ) * 43758.5453 ); }
      float grain( vec2 p ) { vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3.0 - 2.0 * f ); return mix( mix( h( i ), h( i + vec2( 1.0, 0.0 ) ), f.x ), mix( h( i + vec2( 0.0, 1.0 ) ), h( i + 1.0 ), f.x ), f.y ); }
      void main() {
        float x = ( vUv.x - 0.5 ) * 2.0, across = exp( -3.6 * x * x ) * ( 1.0 - x * x ), s = vUv.y;
        float along = s < vM ? smoothstep( 0.0, vM, s ) : 1.0 - smoothstep( vM, 1.0, s ) * 0.96;
        float g = 0.45 + 0.75 * grain( vP * 1.7 ) + 0.35 * ( grain( vP * 9.0 ) - 0.5 );
        float on = texture2D( uPaved, vec2( vP.x - uPavedAt.x, uPavedAt.y - vP.y ) * uPavedAt.z + 0.5 ).r;
        gl_FragColor = vec4( vC * across * along * g * on, 1.0 );
        #include <colorspace_fragment>
      }` });
  const mesh = new THREE.Mesh(g, m); mesh.name = name; mesh.frustumCulled = false; mesh.renderOrder = 3; mesh.visible = false; mesh.matrixAutoUpdate = false; root.add(mesh);
  let n = 0, ex = 0, ez = 0; const A = at.array, C = tint.array, best = [];
  return {
    mesh, begin(x, z) { n = 0; ex = x; ez = z; best.length = 0; },
    /** the few of them that are brightest where the eye is: [{ x, y, z, r, g, b, k }, …] (what the drops on a car's glass catch) */
    best,
    /** a light at (x, y, z) over ground at `low` (WET.uWetLow: the ground under the eye; the strip lies on the slope between the two); its colour (as bright as it is to be seen again), how broad it is (m) */
    put(x, y, z, low, r, gr, b, broad) { if (n >= most) return; const i = 4 * n++; A[i] = x; A[i + 1] = y; A[i + 2] = z; A[i + 3] = low; C[i] = r; C[i + 1] = gr; C[i + 2] = b; C[i + 3] = broad;
      const k = (r + gr + b) / ((x - ex) ** 2 + (z - ez) ** 2 + 60); if (best.length < 5 || k > best[4].k) { if (best.length === 5) best.pop(); let j = best.length; while (j > 0 && best[j - 1].k < k) j--; best.splice(j, 0, { x, y, z, r, g: gr, b, k }); } },
    end() { g.instanceCount = n; mesh.visible = n > 0 && WET.uWet.value > 0; if (!n) return; for (const q of [at, tint]) { q.clearUpdateRanges(); q.addUpdateRange(0, 4 * n); q.needsUpdate = true; } },
  };
}

/** a ground's own material made to take rain: darker, and a mirror of the sky's low light where one looks along it. `puddles`: how uneven */
export function wetten(m, puddles = 1) {
  const was = m.onBeforeCompile, key = m.customProgramCacheKey ? m.customProgramCacheKey() : '';
  m.onBeforeCompile = (sh, r) => {
    if (was) was.call(m, sh, r); sh.uniforms.uWet = WET.uWet; sh.uniforms.uWetSky = WET.uWetSky;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWetAt;').replace('#include <project_vertex>', '#include <project_vertex>\n  vWetAt = ( modelMatrix * vec4( transformed, 1.0 ) ).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
uniform float uWet; uniform vec3 uWetSky; varying vec3 vWetAt;
float wetHash( vec2 p ) { return fract( sin( dot( p, vec2( 12.7, 78.2 ) ) ) * 4375.85 ); }
float wetSlow( vec2 p ) { vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3.0 - 2.0 * f ); return mix( mix( wetHash( i ), wetHash( i + vec2( 1.0, 0.0 ) ), f.x ), mix( wetHash( i + vec2( 0.0, 1.0 ) ), wetHash( i + 1.0 ), f.x ), f.y ); }`)
      .replace('#include <alphamap_fragment>', '#include <alphamap_fragment>\n  diffuseColor.rgb *= 1.0 - 0.42 * uWet;')
      .replace('#include <opaque_fragment>', `
  if ( uWet > 0.0 ) {
    float up_ = smoothstep( 0.6, 0.9, ( vec4( normal, 0.0 ) * viewMatrix ).y ), ct = clamp( dot( normal, normalize( vViewPosition ) ), 0.0, 1.0 ), pool_ = 0.55 + ${(0.9 * puddles).toFixed(2)} * smoothstep( 0.45, 0.8, 0.6 * wetSlow( vWetAt.xz * 0.23 ) + 0.4 * wetSlow( vWetAt.xz * 1.1 ) );
    outgoingLight += uWetSky * ( 0.02 + 0.98 * pow( 1.0 - ct, 5.0 ) ) * pool_ * uWet * up_;
  }
  #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => key + ' wet' + puddles; return m;
}

/** the drops on a car's windscreen: its four corners (the foot's left and right, the head's left and right) in the car's frame, metres; the wipers' arcs [x, y along the glass, radius] where fewer are left */
export function drops(corners, arcs) {
  const [a, b, c, d] = corners, g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([...a, ...b, ...d, ...a, ...d, ...c], 3));
  const up = Math.hypot(c[1] - a[1], c[2] - a[2]); g.setAttribute('uv', new THREE.Float32BufferAttribute([a[0], 0, b[0], 0, d[0], up, a[0], 0, d[0], up, c[0], up], 2));
  const N = 5, at = Array.from({ length: N }, () => new THREE.Vector3(0, 1, 0)), tint = Array.from({ length: N }, () => new THREE.Vector3());
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { uWet: WET.uWet, uAt: { value: at }, uTint: { value: tint } },
    vertexShader: 'varying vec2 vUv; varying vec3 vP; void main(){ vUv = uv; vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 ); }',
    fragmentShader: `
      uniform float uWet; uniform vec3 uAt[ ${N} ], uTint[ ${N} ]; varying vec2 vUv; varying vec3 vP;
      vec2 h2( vec2 p ) { return fract( sin( vec2( dot( p, vec2( 127.1, 311.7 ) ), dot( p, vec2( 269.5, 183.3 ) ) ) ) * 43758.5453 ); }
      float drop( vec2 p, float size, float share, float r0, float r1 ) {
        vec2 q = p / size, i = floor( q ), h = h2( i ), k = h2( i + 71.3 ); if ( k.x > share ) return 0.0;
        float r = mix( r0, r1, k.y * k.y ), l = length( q - i - 0.5 - ( h - 0.5 ) * ( 1.0 - 2.0 * r ) ), e = fwidth( q.x ) + fwidth( q.y ); return ( 1.0 - smoothstep( r - 0.5 * e, r + 0.5 * e, l ) ) * ( 0.35 + 0.65 * smoothstep( 0.0, r, l ) ) * min( 1.0, r / max( e, 1e-4 ) );
      }
      void main() {
        float left_ = 1.0; ${arcs.map(([x, y, r]) => `left_ *= mix( 0.3, 1.0, smoothstep( ${(r - 0.006).toFixed(3)}, ${(r + 0.006).toFixed(3)}, length( vUv - vec2( ${x.toFixed(3)}, ${y.toFixed(3)} ) ) ) );`).join(' ')}
        float some = 0.35 + 0.9 * h2( floor( vUv / 0.05 ) ).x, k = drop( vUv, 0.0032, 0.6 * left_ * some, 0.12, 0.3 ) * 0.7 + drop( vUv * mat2( 0.8, 0.6, -0.6, 0.8 ) + 3.7, 0.0105, 0.42 * left_ * some, 0.06, 0.19 );
        if ( k < 0.002 ) discard; vec3 d = normalize( vP - cameraPosition ), c = vec3( 0.006, 0.0065, 0.0075 );
        for ( int i = 0; i < ${N}; i++ ) { float x = 1.0 - dot( d, uAt[ i ] ); c += uTint[ i ] * ( 0.8 * exp( - x / 0.005 ) + 0.13 * exp( - x / 0.035 ) ); }
        gl_FragColor = vec4( c * k * uWet, 1.0 );
        #include <colorspace_fragment>
      }` });
  const mesh = new THREE.Mesh(g, m); mesh.name = 'drops on the glass'; mesh.renderOrder = 5; const v = new THREE.Vector3();
  /** list: the lights (streaks().best); rig: the car in the world; eye: the driver's, in the car's frame */
  mesh.userData.light = (list, rig, eye) => { for (let i = 0; i < N; i++) { const l = list[i]; if (!l) { tint[i].set(0, 0, 0); continue; } rig.worldToLocal(v.set(l.x, l.y, l.z)); at[i].copy(v).sub(eye).normalize(); const f = Math.min(1.2, 900 * l.k); tint[i].set(l.r * f, l.g * f, l.b * f); } };
  return mesh;
}
