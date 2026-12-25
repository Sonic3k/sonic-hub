/* What things are made of. One picture of noise is all there is to load; grain, turf, strata, brickwork and water are
   worked out from it where they are looked at. ENV holds what every surface shares: the light, the air, the time. */
import * as THREE from 'three';

export const ENV = {
  T: { value: 0 }, noise: { value: null }, sunDir: { value: new THREE.Vector3(-0.45, 0.75, 0.5).normalize() }, sunCol: { value: new THREE.Color('#fff0d2') },
  air: { value: new THREE.Color('#cfe6f5') }, airSun: { value: new THREE.Color('#ffe9c4') }, airLow: { value: new THREE.Color('#e9f3ee') }, fog: { value: new THREE.Vector4(44, 0.011, -3, 0) }, rim: { value: new THREE.Color('#bfe0ff') }, wind: { value: 1 },
  skyA: { value: new THREE.Color('#3f97dd') }, skyB: { value: new THREE.Color('#a8d8f2') }, skyC: { value: new THREE.Color('#fdf0d2') }, hero: { value: new THREE.Vector3() }, caus: { value: 0 },
};

/* ── noise: r soft clouds · g fine grain · b pebbles · a brushed streaks, all of it tiling ── */
export function makeNoise(n = 256) {
  const d = new Uint8Array(n * n * 4), lat = (s, p) => { const a = new Float32Array(p * p); let q = s * 7919 + 13; for (let i = 0; i < a.length; i++) { q = (q * 1103515245 + 12345) & 0x7fffffff; a[i] = q / 0x7fffffff; } return a; };
  const oct = (p, s) => { const a = lat(s, p), f = n / p; return (x, y) => { const u = x / f, v = y / f, i = Math.floor(u), j = Math.floor(v), fx = u - i, fy = v - j, sx = fx * fx * (3 - 2 * fx), sy = fy * fy * (3 - 2 * fy), g = (k, l) => a[(l % p) * p + (k % p)]; return (g(i, j) * (1 - sx) + g(i + 1, j) * sx) * (1 - sy) + (g(i, j + 1) * (1 - sx) + g(i + 1, j + 1) * sx) * sy; }; };
  const A = [oct(4, 1), oct(8, 2), oct(16, 3), oct(32, 4)], B = [oct(16, 5), oct(32, 6), oct(64, 7), oct(128, 8)], S = [oct(4, 11), oct(64, 12), oct(128, 13)];
  const cells = []; let q = 77; const R = () => { q = (q * 1103515245 + 12345) & 0x7fffffff; return q / 0x7fffffff; }; const cn = 12; for (let i = 0; i < cn * cn; i++) cells.push([(i % cn + R()) * n / cn, (Math.floor(i / cn) + R()) * n / cn, 0.6 + R() * 0.7]);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const i = (y * n + x) * 4; let a = A[0](x, y) * 0.5 + A[1](x, y) * 0.27 + A[2](x, y) * 0.15 + A[3](x, y) * 0.08, b = B[0](x, y) * 0.34 + B[1](x, y) * 0.28 + B[2](x, y) * 0.22 + B[3](x, y) * 0.16;
    let m = 1e9; const cx = Math.floor(x / n * cn), cy = Math.floor(y / n * cn); for (let k = -1; k <= 1; k++) for (let l = -1; l <= 1; l++) { const c = cells[((cy + l + cn) % cn) * cn + ((cx + k + cn) % cn)]; let dx = Math.abs(c[0] - x), dy = Math.abs(c[1] - y); dx = Math.min(dx, n - dx); dy = Math.min(dy, n - dy); m = Math.min(m, Math.hypot(dx, dy) / c[2]); }
    const st = S[0](x, y) * 0.35 + S[1](x, (y * 0 + Math.floor(y / 4) * 4) % n) * 0.2 + S[2]((x >> 3) % n, y) * 0.45;
    d[i] = Math.min(255, Math.max(0, ((a - 0.5) * 1.7 + 0.5) * 255)); d[i + 1] = Math.min(255, Math.max(0, ((b - 0.5) * 1.8 + 0.5) * 255)); d[i + 2] = Math.min(255, Math.max(0, (1 - m / (n / cn) * 1.25) * 255)); d[i + 3] = st * 255;
  }
  const t = new THREE.DataTexture(d, n, n, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}

/* The air between: thicker with distance, thicker low down, warmer towards the sun. Every material takes it. */
THREE.ShaderChunk.fog_pars_vertex = '#ifdef USE_FOG\nvarying vec3 vWp;\n#endif';
THREE.ShaderChunk.fog_vertex = `#ifdef USE_FOG
vec4 wP_ = vec4(transformed, 1.);
#ifdef USE_INSTANCING
  wP_ = instanceMatrix * wP_;
#endif
vWp = (modelMatrix * wP_).xyz;
#endif`;
THREE.ShaderChunk.fog_pars_fragment = '#ifdef USE_FOG\nvarying vec3 vWp; uniform vec3 fogColor, uAirSun, uAirLow, uSunDir; uniform float fogNear, fogFar; uniform vec4 uFog;\n#endif';
export const AIR = `vec3 toEye = vWp - cameraPosition; float dist_ = length(toEye); float fog_ = 1. - exp(-max(0., dist_ - uFog.x)*uFog.y); fog_ = max(fog_, uFog.w*smoothstep(uFog.z + 1.5, uFog.z - 6., vWp.y)*.9);
  float low_ = smoothstep(9., -3., vWp.y); vec3 air_ = mix(fogColor, uAirLow, low_*.7); air_ = mix(air_, uAirSun, pow(max(dot(toEye/dist_, uSunDir), 0.), 3.)*.8);`;
THREE.ShaderChunk.fog_fragment = `#ifdef USE_FOG
{ ${AIR} gl_FragColor.rgb = mix(gl_FragColor.rgb, air_, fog_); }
#endif`;

const share = s => { s.uniforms.uT = ENV.T; s.uniforms.uNoise = ENV.noise; s.uniforms.uSunDir = ENV.sunDir; s.uniforms.uAirSun = ENV.airSun; s.uniforms.uAirLow = ENV.airLow; s.uniforms.uFog = ENV.fog; s.uniforms.uRim = ENV.rim; s.uniforms.uWind = ENV.wind; s.uniforms.uSunCol = ENV.sunCol; s.uniforms.uCaus = ENV.caus; };
const MIXED = new Map();   // paints written the same way share one program, whatever their colours
/** o.gloss: shiny · o.noise [scale, amount] · o.wind · o.frag / o.vert: what to do to the colour / the point · o.rim */
export function paint(o = {}) {
  const base = { vertexColors: o.vc !== false, map: o.map || null, side: o.side || THREE.FrontSide, transparent: !!o.alpha, opacity: o.opacity ?? 1, alphaTest: o.cut || 0, emissive: new THREE.Color(o.glow || 0), emissiveIntensity: o.power ?? 1, emissiveMap: o.glowMap || null, color: new THREE.Color(o.color || '#ffffff'), depthWrite: o.depthWrite !== false };
  const m = o.gloss !== undefined ? new THREE.MeshStandardMaterial({ ...base, roughness: o.gloss, metalness: o.metal || 0, envMapIntensity: o.env ?? 0.9 }) : new THREE.MeshLambertMaterial(base);
  const rim = o.rim ?? 0.35, ns = o.noise || [0.21, 0.16], text = [o.frag, o.vert, o.vpars, o.fpars, o.last, o.vnorm, o.wind, ns, rim, o.nofog].join('|'); if (!MIXED.has(text)) MIXED.set(text, MIXED.size);
  m.userData.u = o.u || {};
  m.onBeforeCompile = s => {
    share(s); Object.assign(s.uniforms, m.userData.u);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nuniform float uT, uWind; varying vec3 vWn; ${o.vpars || ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>\n${o.wind ? `{ vec4 w0 = vec4(position,1.);
        #ifdef USE_INSTANCING
          w0 = instanceMatrix * w0;
        #endif
        w0 = modelMatrix*w0; float a = sin(uT*1.7 + w0.x*.55 + w0.z*.4)*.6 + sin(uT*3.1 + w0.x*1.3)*.25 + .35; float k = ${o.wind}*uWind; transformed.x += a*k; transformed.y -= abs(a)*k*.22; }` : ''}${o.vert || ''}`)
      .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>\n${o.vnorm || ''}`)
      .replace('#include <defaultnormal_vertex>', `#include <defaultnormal_vertex>\nvec3 wn_ = objectNormal;
        #ifdef USE_INSTANCING
          wn_ = mat3(instanceMatrix)*wn_;
        #endif
        vWn = normalize(mat3(modelMatrix)*wn_);`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform float uT, uCaus; uniform sampler2D uNoise; uniform vec3 uRim, uSunCol; varying vec3 vWn; ${o.fpars || ''}
      vec4 nz(vec3 p, vec3 n, float s){ vec3 a = abs(n); vec2 q = a.y > a.x && a.y > a.z ? p.xz : a.x > a.z ? p.zy : p.xy; return texture2D(uNoise, q*s); }`)
      .replace('#include <color_fragment>', `#include <color_fragment>\n${ns[1] ? `{ vec4 q = nz(vWp, vWn, ${ns[0].toFixed(3)}); diffuseColor.rgb *= 1. + (q.r - .5)*${ns[1].toFixed(3)} + (q.g - .5)*${(ns[1] * 0.7).toFixed(3)}; }` : ''}\n${o.frag || ''}`)
      .replace('#include <opaque_fragment>', `{ float rm = pow(1. - clamp(dot(normalize(normal), normalize(vViewPosition)), 0., 1.), 3.); outgoingLight += uRim*rm*${rim.toFixed(2)}*(.45 + .55*vWn.y); if (uCaus > 0.) { vec2 q = vWp.xz*.34 + vWp.y*vec2(.11, .07); float a = texture2D(uNoise, q*.21 + uT*.019).r, b = texture2D(uNoise, q*.26 - uT*.022).r; outgoingLight += vec3(.5,.92,1.)*pow(max(0., 1. - abs(a - b)*3.3), 6.)*uCaus*(.22 + .78*max(vWn.y, 0.)); } }\n${o.last || ''}\n#include <opaque_fragment>`)
      .replace('#include <fog_pars_fragment>', '#include <fog_pars_fragment>');
    if (!/varying vec3 vWp;/.test(s.fragmentShader.split('void main')[0].replace('#include <fog_pars_fragment>', ''))) { // the noise reads the world, so its place comes before the helpers
      s.fragmentShader = s.fragmentShader.replace('#include <fog_pars_fragment>', THREE.ShaderChunk.fog_pars_fragment.replace('varying vec3 vWp;', '')).replace('#include <common>', '#include <common>\nvarying vec3 vWp;');
    }
    if (o.nofog) s.fragmentShader = s.fragmentShader.replace('#include <fog_fragment>', '');
  };
  m.customProgramCacheKey = () => 'p' + MIXED.get(text); m.fog = true; return m;
}

/* ── ground: turf over earth ── the shape says how high its edge is (top); the rest is painted by distance from there */
export function landMat(c) {
  const u = { gA: { value: new THREE.Color(c.grass[0]) }, gB: { value: new THREE.Color(c.grass[1]) }, sA: { value: new THREE.Color(c.soil[0]) }, sB: { value: new THREE.Color(c.soil[1]) }, stC: { value: new THREE.Color(c.stone || c.soil[0]) }, turf: { value: c.turf ?? 1 }, wetY: { value: c.wet ?? -0.9 }, strat: { value: c.strata ?? 0.5 }, pebK: { value: c.peb ?? 0.85 } };
  return paint({ u, noise: [0.05, 0.12], rim: 0.25, vpars: 'attribute float top; varying float vTop;', vert: 'vTop = top;', fpars: 'varying float vTop; uniform vec3 gA, gB, sA, sB, stC; uniform float turf, wetY, strat, pebK;', frag: `
    { float d = vTop - vWp.y; vec2 q = vec2(vWp.x + vWp.z*.7, vWp.y - vWp.z*.3); float n1 = texture2D(uNoise, q*.045).r, n2 = texture2D(uNoise, vWp.xz*.31 + q.y*.2).g, n3 = texture2D(uNoise, q*vec2(.13,.17)).g; vec4 pb = texture2D(uNoise, q*.11 + n1*.05);
      float e = .24 + .16*(n1 - .5) + .085*sin(vWp.x*2.3 + n1*7.) + .055*sin(vWp.x*5.9 + 1.3) + .03*sin(vWp.x*13.); float up = smoothstep(.35, .7, vWn.y);
      float g = max(up, smoothstep(e + .025, e - .025, d))*turf;
      vec3 so = mix(sA, sB, clamp(d*.13 + (n1-.5)*.35, 0., 1.)); float ly = sin((vWp.y*1.15 + n1*1.6)*4.6); so *= 1. + strat*(.10*smoothstep(.2, .95, ly) - .10*smoothstep(-.3, -.95, ly)); so *= .90 + .22*n3;
      float peb = smoothstep(.60, .68, pb.b); so = mix(so, stC*(.78 + .5*smoothstep(.6, .95, pb.b)), peb*pebK*smoothstep(.5, 1.1, d)); so *= 1. - .26*pebK*smoothstep(.50,.60,pb.b)*(1. - peb);
      so *= mix(.52, 1., smoothstep(e - .02, e + .42, d)); so *= mix(1., .62, smoothstep(wetY + .34, wetY + .05, vWp.y + (n3-.5)*.2));
      vec3 gr = mix(gA, gB, clamp(n2*1.1 - .1 + (n1-.5)*.6, 0., 1.)); gr *= 1. + .16*smoothstep(.10, .0, abs(d - e + .07))*(1. - up); gr *= mix(1., .80 + .3*n2, up);
      diffuseColor.rgb = mix(so, gr, g); }` });
}

/* ── mountains and hills: grass where it is flat enough, rock where it is not ── */
export function hillMat(c) {
  const u = { gA: { value: new THREE.Color(c.grass[0]) }, gB: { value: new THREE.Color(c.grass[1]) }, rA: { value: new THREE.Color(c.rock[0]) }, rB: { value: new THREE.Color(c.rock[1]) }, cap: { value: new THREE.Color(c.cap || c.grass[1]) }, k: { value: new THREE.Vector4(c.steep ?? 0.46, c.capY ?? 99, c.big ?? 1, c.haze ?? 0) } };
  return paint({ u, noise: [0.02, 0.08], rim: 0.18, fpars: 'uniform vec3 gA, gB, rA, rB, cap; uniform vec4 k;', frag: `
    { vec2 q = vec2(vWp.x + vWp.z*.5, vWp.y - vWp.z*.25)/k.z; float n1 = texture2D(uNoise, q*.021).r, n2 = texture2D(uNoise, q*.085).g, n3 = texture2D(uNoise, vec2(q.x*.055 + n1*.12, q.y*.030)).r, n4 = texture2D(uNoise, vec2(q.x*.12, q.y*.05) + n1*.2).r;
      float g = smoothstep(k.x - .05, k.x + .05, vWn.y + (n1 - .5)*.34 + (n2 - .5)*.16); vec3 r = mix(rB, rA, clamp(n3*1.5 - .25 + (vWn.y - .3)*.5, 0., 1.)); r *= .88 + .24*n2; r *= 1. - .30*smoothstep(.05, .0, abs(n4 - .5)); r = mix(r, rB*.72, smoothstep(.10, .0, abs(vWn.y + (n1 - .5)*.34 + (n2 - .5)*.16 - k.x + .05))*.35);
      vec3 gr = mix(gA, gB, clamp(n1*1.7 - .45 + (vWn.y - .62)*1.5, 0., 1.)); gr *= .92 + .18*n2; float sp = smoothstep(.60, .70, texture2D(uNoise, q*.05 + 3.1).b); gr = mix(gr, gA*.86, sp*.26);
      vec3 c = mix(r, gr, g); c = mix(c, cap*(.9 + .2*n2), smoothstep(k.y - 1.2, k.y + 1.2, vWp.y + (n1 - .5)*5.)*smoothstep(.3, .6, vWn.y + n2*.25)); diffuseColor.rgb = c; }`, last: c.haze ? `{ vec3 e_ = normalize(vWp - cameraPosition); outgoingLight = mix(outgoingLight, mix(fogColor, uAirLow, smoothstep(10., -2., vWp.y)*.6), k.w); }` : '' });
}

/* ── cut stone in courses ── */
export function wallMat(c) {
  const u = { cA: { value: new THREE.Color(c.a) }, cB: { value: new THREE.Color(c.b) }, cM: { value: new THREE.Color(c.m) }, sz: { value: new THREE.Vector4(c.w || 1, c.h || 0.5, c.gap || 0.045, c.moss || 0) }, moss: { value: new THREE.Color(c.mossCol || '#5d7a3c') } };
  return paint({ u, noise: [0.04, 0.16], rim: c.rim ?? 0.25, vpars: 'attribute float top; varying float vTop;', vert: 'vTop = top;', fpars: 'varying float vTop; uniform vec3 cA, cB, cM, moss; uniform vec4 sz; float hs(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1)))*43758.5); }', frag: `
    { vec3 a = abs(vWn); vec2 q = a.y > .6 ? vec2(vWp.x, vWp.z) : a.x > .6 ? vec2(vWp.z + .5, vWp.y) : vWp.xy; q /= sz.xy; float row = floor(q.y); q.x += mod(row, 2.)*.5 + hs(vec2(row, 3.))*.12; vec2 id = vec2(floor(q.x), row), f = fract(q); vec2 e = min(f, 1. - f)*sz.xy; float r = hs(id); float n = texture2D(uNoise, vWp.xy*.19 + r).g, n1 = texture2D(uNoise, vWp.xy*.05).r;
      float jt = smoothstep(sz.z*.35, sz.z, min(e.x, e.y) + (n - .5)*.03); vec3 c = mix(cA, cB, clamp(r*.9 + (n1 - .5)*.7, 0., 1.)); c *= .86 + .3*n; float bev = smoothstep(.16, .03, (1. - f.y)*sz.y)*.20 - smoothstep(.16, .03, f.y*sz.y)*.20; c *= 1. + bev*(1. - step(.6, a.y)); c = mix(cM*(.8 + .4*n), c, jt);
      if (sz.w > 0.) { float m = smoothstep(.62 - sz.w*.3, .78, n1 + .35*smoothstep(1.4, 0., vTop - vWp.y)); c = mix(c, moss*(.7 + .6*n), m*.8); } diffuseColor.rgb = c; }` });
}

/* ── water ── a sheet to the horizon: sky in it, sun on it, foam where it meets land (the land's edges come in as a strip) */
export function waterMat(c, land) {
  const m = new THREE.ShaderMaterial({ transparent: false, fog: false, uniforms: { uT: ENV.T, uNoise: ENV.noise, uSunDir: ENV.sunDir, uSunCol: ENV.sunCol, sA: ENV.skyA, sB: ENV.skyB, sC: ENV.skyC, uAirSun: ENV.airSun, uAirLow: ENV.airLow, uFog: ENV.fog, fogColor: ENV.air, deep: { value: new THREE.Color(c.deep) }, shoal: { value: new THREE.Color(c.shoal) }, foam: { value: new THREE.Color(c.foam || '#ffffff') }, land: { value: land.tex }, lw: { value: land.w }, zz: { value: new THREE.Vector2(c.back ?? -3.1, c.front ?? 1.15) }, calm: { value: c.calm ?? 1 } },
    vertexShader: 'varying vec3 vWp; void main(){ vec4 w = modelMatrix*vec4(position,1.); vWp = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }',
    fragmentShader: `varying vec3 vWp; uniform float uT, lw, calm; uniform sampler2D uNoise, land; uniform vec3 uSunDir, uSunCol, sA, sB, sC, deep, shoal, foam, fogColor, uAirSun, uAirLow; uniform vec4 uFog; uniform vec2 zz;
      vec3 sky(vec3 d){ float h = clamp(d.y, 0., 1.); return mix(mix(sC, sB, smoothstep(0., .16, h)), sA, smoothstep(.12, .6, h)); }
      void main(){ vec3 eye = vWp - cameraPosition; float D = length(eye); vec3 V = eye/D; vec2 p = vWp.xz; float far = smoothstep(20., 240., D);
        vec4 a = texture2D(uNoise, p*vec2(.050,.085) + vec2(uT*.012, uT*.006)), b = texture2D(uNoise, p*vec2(.021,.043) - vec2(uT*.007, -uT*.004)), f = texture2D(uNoise, p*vec2(.16,.27) + vec2(-uT*.02, uT*.013));
        vec2 g = vec2(a.r - b.g, a.g - b.r)*.55 + (f.rg - .5)*.34; vec3 N = normalize(vec3(g.x*.34*calm, 1., g.y*.46*calm)); N = normalize(mix(N, vec3(0.,1.,0.), far*.72));
        vec3 R = reflect(V, N); R.y = abs(R.y); float F = .03 + .97*pow(1. - max(dot(-V, N), 0.), 5.); F = min(F, .78);
        float lx = texture2D(land, vec2(vWp.x/lw, .5)).r*16.; float dz = max(0., max(vWp.z - zz.y, zz.x - vWp.z)); float d = length(vec2(lx, dz)); if (vWp.x < 0. || vWp.x > lw) d = max(d, dz);
        float sh = exp(-d*.42)*smoothstep(-26., -3., vWp.z); vec3 body = mix(deep, shoal, clamp(sh*.95 + (a.r - .5)*.22 + .05, 0., 1.)); body *= .84 + .32*b.r;
        vec3 c = mix(body, sky(R), F); vec3 H = normalize(uSunDir - V); float sp = pow(max(dot(N, H), 0.), 260.); c += uSunCol*(sp*2.2 + pow(max(dot(N, H), 0.), 34.)*.10);
        c += uSunCol*smoothstep(.80, .93, f.g*a.g*1.75)*.16*(1. - far);
        float w = sin(d*5.2 - uT*1.5 + a.r*6.)*.5 + .5; float fm = smoothstep(.30, .05, d + (f.r - .5)*.35) + smoothstep(.72, .95, w)*smoothstep(1.6, .25, d)*.55*smoothstep(.35, .6, f.g); c = mix(c, foam, clamp(fm, 0., 1.)*.86*step(d, 3.)*smoothstep(-30., -4., vWp.z));
        float fog_ = 1. - exp(-max(0., D - uFog.x)*uFog.y*1.05); vec3 air_ = mix(fogColor, uAirLow, .7); air_ = mix(air_, uAirSun, pow(max(dot(V, uSunDir), 0.), 3.)*.8); gl_FragColor = vec4(mix(c, air_, fog_), 1.); }` });
  return m;
}
/** lava, seen the same way */
export function lavaMat(land) {
  return new THREE.ShaderMaterial({ uniforms: { uT: ENV.T, uNoise: ENV.noise, uFog: ENV.fog, fogColor: ENV.air, land: { value: land.tex }, lw: { value: land.w } }, vertexShader: 'varying vec3 vWp; void main(){ vec4 w = modelMatrix*vec4(position,1.); vWp = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }',
    fragmentShader: `varying vec3 vWp; uniform float uT, lw; uniform sampler2D uNoise, land; uniform vec3 fogColor; uniform vec4 uFog;
      void main(){ vec2 p = vWp.xz; float D = length(vWp - cameraPosition); vec4 w = texture2D(uNoise, p*.03 + uT*.006); vec2 q = p*vec2(.055,.075) + (w.rg - .5)*.35; float a = texture2D(uNoise, q + vec2(uT*.011, 0.)).r, b = texture2D(uNoise, q*2.3 - vec2(uT*.017, uT*.004)).b, c = texture2D(uNoise, q*1.4 + vec2(0., uT*.01)).g;
        float h = a*.75 + b*.32 + c*.18 - .22; float cr = smoothstep(.38, .66, h); vec3 col = mix(vec3(.10,.012,.012), vec3(.80,.075,.01), smoothstep(.16,.46,h)); col = mix(col, vec3(1.55,.36,.03), cr*.9); col = mix(col, vec3(2.1,1.0,.18), smoothstep(.66,.95,h)); col *= .86 + .14*sin(uT*1.3 + p.x*.4);
        float lx = texture2D(land, vec2(vWp.x/lw, .5)).r*16.; float dz = max(0., max(vWp.z - 1.2, -3. - vWp.z)); float d = length(vec2(lx, dz)); col += vec3(1.1,.34,.05)*smoothstep(.45, .0, d + (c-.5)*.4); float fog_ = 1. - exp(-max(0., D - uFog.x)*uFog.y*1.6); gl_FragColor = vec4(mix(col, fogColor + vec3(.10,.02,.0), fog_), 1.); }` });
}
/** the land's edges along the level, for the foam: how far each spot is from the nearest ground */
export function landStrip(w, solid) {
  const k = 4, n = Math.min(4096, w * k), d = new Uint8Array(n * 4), dist = new Float32Array(n).fill(99); for (let i = 0; i < n; i++) if (solid((i + 0.5) / n * w)) dist[i] = 0;
  const s = w / n; for (let i = 1; i < n; i++) dist[i] = Math.min(dist[i], dist[i - 1] + s); for (let i = n - 2; i >= 0; i--) dist[i] = Math.min(dist[i], dist[i + 1] + s); for (let i = 0; i < n; i++) { const v = Math.min(255, dist[i] / 16 * 255); d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = v; d[i * 4 + 3] = 255; }
  const t = new THREE.DataTexture(d, n, 1, THREE.RGBAFormat); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return { tex: t, w };
}
