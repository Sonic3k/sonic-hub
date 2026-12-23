/* Cebu IT Park as he walked it in 2020–2021: what the tiles (data/bake.py) do not draw, built by hand on ground of its own
   (park/lay.js: the tiles leave a hole for it). This file puts the parts together and shows each only from as near as it
   can be made out; the parts are in park/:
     · ebloc3.js    eBloc 3, where he worked: the tower, the drop-off, the arcade with FPT's front, the 7-Eleven, the
                    milk-tea shop he took pictures of
     · pyramid.js   The Pyramid, the shop under it, its garden
     · garden.js    V. Padriga Street, the bank, Garden Bloc's paths, trees, poles, wires
     · avida.js     Avida Towers Cebu, where he lived: podium, towers, the shops at its foot; yard.js the ground before Tower 2,
                    its pool, the way in, the lobby
     · street.js    I. Villa Street, the garden's low houses; bar.js the bar across from his door
     · market.js    Sugbo Mercado; mall.js the mall of Central Bloc with its supermarket; towers.js what stands round about
     · here still   the tower cranes on Avida Riala (itpark.json, data/site.py), the glow about the lamps, and the hills of
                    Cebu behind the city, drawn far off (hills.json, data/terrain.py): a ring of ground from 1.1 km to 25 km,
                    scaled down about the eye so that it lies inside the camera's reach and keeps the angles it is seen at.
   What rests on what: README "cebu: what it rests on". Nothing is made when this file is read. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { makeSolids } from '../../engine/world/solids.js';
import S from './itpark.json';
import HILLS from './hills.json';
import { Park, Sheet, makeWalk, shades } from './park/kit.js';
import { P, mk } from './park/mat.js';
import { base, ofE, STREET } from './park/lay.js';
import { lampsAt, loadLight } from './park/light.js';
import { plants } from './park/planting.js';
import { plantMaterial } from '../../engine/plants.js';
import * as EB from './park/ebloc3.js';
import * as PY from './park/pyramid.js';
import * as GA from './park/garden.js';
import * as TW from './park/towers.js';
import * as AV from './park/avida.js';
import * as SM from './park/market.js';
import * as ST from './park/street.js';
import * as ML from './park/mall.js';
import * as MT from './park/metro.js';
import { padriga } from './park/padriga.js';
import { eb2shops } from './park/eb2shops.js';
import { crowd, gaze, NEAR } from './park/crowd.js';
import { cars, plainCars } from './park/vehicles.js';

/** where he may walk round the site: outlines with holes (engine/nav.js inPiece) — the map's, and the shops' floors as they
    are built —, the ground's height there, and what stops him (filled in while the site is built) */
const WS = makeWalk();
export const walk = { area: [...S.walk.area], floor: (x, z, y) => WS.floorAt(x, z, y, base(x, z)), turned: null };
export const SITE = S;

const pairs = f => { const p = []; for (let i = 0; i + 1 < f.length; i += 2) p.push([f[i], f[i + 1]]); return p; };
const lin = c => new THREE.Color(c);

/* ── geometry by material: walls of outlines, caps, boxes, all merged ───────────────────────────────────────────── */
function Acc() {
  const P = [], N = [], U = [];
  const v = (x, y, z, nx, ny, nz, u = 0, w = 0) => { P.push(x, y, z); N.push(nx, ny, nz); U.push(u, w); };
  const A = {
    get empty() { return !P.length; },
    v,
    /** a quad by its four corners in order round it, facing n */
    quad(a, b, c, d, n, ua = [0, 0, 1, 0, 1, 1, 0, 1]) {
      const q = [a, b, c, d]; const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], wx = c[0] - a[0], wy = c[1] - a[1], wz = c[2] - a[2];
      const cx = uy * wz - uz * wy, cy = uz * wx - ux * wz, cz = ux * wy - uy * wx, ord = cx * n[0] + cy * n[1] + cz * n[2] >= 0 ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2];
      for (const k of ord) v(q[k][0], q[k][1], q[k][2], n[0], n[1], n[2], ua[2 * k], ua[2 * k + 1]);
    },
    /** a triangle facing the side n points to (its own normal, turned to that side) */
    tri(a, b, c, n) {
      const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], wx = c[0] - a[0], wy = c[1] - a[1], wz = c[2] - a[2];
      let cx = uy * wz - uz * wy, cy = uz * wx - ux * wz, cz = ux * wy - uy * wx; const l = Math.hypot(cx, cy, cz); if (l < 1e-9) return;
      const ok = cx * n[0] + cy * n[1] + cz * n[2] >= 0; if (!ok) { cx = -cx; cy = -cy; cz = -cz; }
      for (const p of ok ? [a, b, c] : [a, c, b]) v(p[0], p[1], p[2], cx / l, cy / l, cz / l, p[3] || 0, p[4] || 0);
    },
    /** the walls of an outline that turns the positive way (x, z), from y0 to y1; u in metres / tw along it, v (y − y0) / th */
    walls(pts, y0, y1, tw = 1, th = 1, pick = null) {
      let s = 0;
      for (let i = 0; i < pts.length; i++) {
        const a = pts[i], b = pts[(i + 1) % pts.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 0.01) continue;
        if (!pick || pick(i, L)) { const nx = (b[1] - a[1]) / L, nz = -(b[0] - a[0]) / L;
          A.quad([b[0], y0, b[1]], [a[0], y0, a[1]], [a[0], y1, a[1]], [b[0], y1, b[1]], [nx, 0, nz], [(s + L) / tw, 0, s / tw, 0, s / tw, (y1 - y0) / th, (s + L) / tw, (y1 - y0) / th]); }
        s += L;
      }
    },
    /** a flat top over an outline at y, facing up (or down) */
    cap(pts, y, up = true, ut = 0) {
      const idx = THREE.ShapeUtils.triangulateShape(pts.map(p => new THREE.Vector2(p[0], p[1])), []);
      for (const [a, b, c] of idx) A.tri([pts[a][0], y, pts[a][1], ut ? pts[a][0] / ut : 0, ut ? pts[a][1] / ut : 0], [pts[b][0], y, pts[b][1], ut ? pts[b][0] / ut : 0, ut ? pts[b][1] / ut : 0], [pts[c][0], y, pts[c][1], ut ? pts[c][0] / ut : 0, ut ? pts[c][1] / ut : 0], [0, up ? 1 : -1, 0]);
    },
    /** an upright box: centre (x, z), its long axis at heading-free angle a (radians, from +x towards +z), half sizes, y0…y1 */
    box(x, z, a, hl, hw, y0, y1) {
      const c = Math.cos(a), s = Math.sin(a), C = [[-hl, -hw], [hl, -hw], [hl, hw], [-hl, hw]].map(([l, w]) => [x + c * l - s * w, z + s * l + c * w]);
      const pts = C.slice(); const ar = (pts[1][0] - pts[0][0]) * (pts[2][1] - pts[0][1]) - (pts[1][1] - pts[0][1]) * (pts[2][0] - pts[0][0]);
      const ring = ar > 0 ? pts : pts.slice().reverse();
      A.walls(ring, y0, y1); A.cap(ring, y1, true); A.cap(ring, y0, false);
    },
    /** a bar from p to q (square section t) */
    bar(p, q, t) {
      const d = new THREE.Vector3(q[0] - p[0], q[1] - p[1], q[2] - p[2]), L = d.length(); if (L < 1e-4) return;
      d.normalize(); const up = Math.abs(d.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0), s = new THREE.Vector3().crossVectors(d, up).normalize().multiplyScalar(t / 2), r = new THREE.Vector3().crossVectors(s, d).normalize().multiplyScalar(t / 2);
      const P0 = new THREE.Vector3(...p), corner = (k, at) => P0.clone().addScaledVector(d, at).add(s.clone().multiplyScalar(k & 1 ? 1 : -1)).add(r.clone().multiplyScalar(k & 2 ? 1 : -1));
      const ring = [0, 1, 3, 2];
      for (let k = 0; k < 4; k++) { const i = ring[k], j = ring[(k + 1) % 4], a0 = corner(i, 0), b0 = corner(j, 0), b1 = corner(j, L), a1 = corner(i, L), n = a0.clone().add(b0).multiplyScalar(0.5).sub(P0).sub(d.clone().multiplyScalar(d.dot(a0.clone().add(b0).multiplyScalar(0.5).sub(P0)))).normalize(); A.quad(a0.toArray(), b0.toArray(), b1.toArray(), a1.toArray(), n.toArray()); }
    },
    mesh(mat, name, o = {}) {
      if (!P.length) return null;
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
      g.computeBoundingSphere();
      const m = new THREE.Mesh(g, mat); m.name = name; m.castShadow = o.cast !== false; m.receiveShadow = o.recv !== false; m.matrixAutoUpdate = false; return m;
    },
  };
  return A;
}

/* ── the pictures the walls wear (drawn once a build; plain letters, no one's lettering) ────────────────────────── */
/* ── the hills, far off ───────────────────────────────────────────────────────────────────────────────────────────── */
const HILL_FROM = 1100, HILL_SCALE = 0.05;           // the rings from 1.1 km out; scaled by 1/20 about the eye (25 km → 1.25 km)
const HAZE = { sang: ['#c9d6dd', '#5c7a4e', '#7f97a6'], chieu: ['#e4cdb4', '#6a6e45', '#a08e86'], toi: ['#1f2333', '#141a1a', '#1b2030'] };   // the air's colour, the land's, the sea's
function hillsMesh() {
  const R = HILLS.radii, H = HILLS.h, nA = 360 / HILLS.step, rings = R.map((r, k) => k).filter(k => R[k] >= HILL_FROM);
  const pos = [], far = [], sea = [], shadeN = [];
  for (const k of rings) for (let a = 0; a < nA; a++) {
    const t = a * HILLS.step * Math.PI / 180, r = R[k], h = H[k][a];
    pos.push(r * Math.sin(t), Math.max(h, -HILLS.ground) - 1.5, -r * Math.cos(t)); far.push(r); sea.push(h <= -HILLS.ground + 1 ? 1 : 0);
  }
  const idx = [];
  for (let i = 0; i + 1 < rings.length; i++) for (let a = 0; a < nA; a++) {
    const p = i * nA + a, q = i * nA + (a + 1) % nA, r_ = (i + 1) * nA + a, s = (i + 1) * nA + (a + 1) % nA;
    idx.push(p, q, r_, q, s, r_);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(pos.length), 3));
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, fog: false, depthWrite: false, depthTest: false }));
  m.name = 'itpark hills'; m.renderOrder = -9; m.frustumCulled = false; m.matrixAutoUpdate = false;
  const nor = g.attributes.normal;
  m.userData.paint = (hour, sunDir) => {
    const [air, land, water] = HAZE[hour] || HAZE.sang, A = lin(air), L = lin(land), W = lin(water), c = g.attributes.color, tmp = new THREE.Color();
    for (let i = 0; i < far.length; i++) {
      const lit = 0.72 + 0.4 * Math.max(0, -(nor.getX(i) * sunDir[0] + nor.getY(i) * sunDir[1] + nor.getZ(i) * sunDir[2]));
      const k = Math.min(0.93, 0.5 + 0.45 * (1 - Math.exp(-far[i] / 9000)));
      tmp.copy(sea[i] ? W : L).multiplyScalar(sea[i] ? 1 : lit).lerp(A, k); c.setXYZ(i, tmp.r, tmp.g, tmp.b);
    }
    c.needsUpdate = true;
  };
  return m;
}

/* ── the glow about the lamps of the evening: a soft disc of light round each that stands out of doors, drawn in one go ──── */
function halos(list) {
  const pos = [], col = [], size = []; for (const [x, y, z, r, g, b, , day] of list) { const k = Math.max(r, g, b); if (g > r * 1.15 || (day > 0.5 && k < 6)) continue; pos.push(x, y, z); const c = k || 1, f = day > 0.5 ? 0.4 : 1; col.push(r / c * f, g / c * f, b / c * f); size.push(k > 20 ? 2.6 : k > 8 ? 1.7 : k > 3 ? 1.1 : 0.7); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('size', new THREE.Float32BufferAttribute(size, 1));
  const m = new THREE.ShaderMaterial({ uniforms: { uPx: { value: 900 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: 'attribute float size; attribute vec3 color; uniform float uPx; varying vec3 vC; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.0); float d = -p.z; vC = color * smoothstep(260.0, 60.0, d); p.xyz *= 1.0 - 0.25 / max(d, 1.0); gl_Position = projectionMatrix * p; gl_PointSize = min(420.0, size * uPx / max(d, 0.5)); }',
    fragmentShader: 'varying vec3 vC; void main(){ float r = length(gl_PointCoord - 0.5) * 2.0, a = max(0.0, 1.0 - r); a = a * a * a * 0.34 + exp(-r * r * 90.0) * 0.3; gl_FragColor = vec4(pow(vC, vec3(0.4545)) * a, 1.0); }' });
  const o = new THREE.Points(g, m); o.name = 'itpark halos'; const px = new THREE.Vector2(); o.onBeforeRender = (r, _, cam) => { m.uniforms.uPx.value = cam.projectionMatrix.elements[5] * r.getDrawingBufferSize(px).y / 2; }; o.frustumCulled = false; o.matrixAutoUpdate = false; o.renderOrder = 6; return o;
}

/* ── the site ─────────────────────────────────────────────────────────────────────────────────────────────────────── */
/** the park's lamps come in six kinds, so that what shines alike is drawn in one go: a sign's lit ground, the orange holes, cool tubes, lanterns that burn only in the evening, warm ones that burn a little by day, warm ones that burn all day */
const glows = ctx => (c, k, b, day) => { const q = new THREE.Color(c); return k < 1.3 && day < 0.9 ? ctx.lampMat('#eef0ea', 0.95, 0.86, 0.3) : q.g < 0.45 ? ctx.lampMat('#f2a24c', 2.3, 0.92, 0.55) : q.b >= q.r * 0.86 ? ctx.lampMat('#eef4ff', 1.6, 0.92, 1.2) : day < 0.4 ? ctx.lampMat('#ffe0a8', 2.8, 0.95, 0.22) : day < 1.2 ? ctx.lampMat('#ffdca4', 2, 0.92, 1) : ctx.lampMat('#ffd08a', 3, 0.98, 2); };
const WHOLE = /[?&]nolight/.test(typeof location === 'undefined' ? '' : location.search);          // (while the light is being followed everything is there: data/light/export.mjs)
const LOD = { market: [50, 11], pyramid: [100, 7], houses: [75, 7], bar: [54, 11], 'pyramid garden': [60, 6], 'pyramid front': [70, 6], street: [120, 7], 'avida front': [75, 9], 'avida shops': [42, 5], furniture: [90, 4], court: [75, 12], padriga: [80, 9], arcade: [55, 6], signs: [60, 4], lobby: [45, 5], 'skyline west': [150, 9], 'skyline east': [170, 9], 'skyline avida': [170, 9] };
/** how much surface a mesh has, all its copies together */
const surface = o => { const lit = o.material.emissive && !o.material.userData.plants && o.material.emissive.getHex() ? 25 : 1; const p = o.geometry.attributes.position, x = o.geometry.index, n = x ? x.count : p.count, a = [0, 0, 0], b = [0, 0, 0], c = [0, 0, 0], at = (i, v) => { const k = x ? x.getX(i) : i; v[0] = p.getX(k); v[1] = p.getY(k); v[2] = p.getZ(k); }; let s = 0; for (let i = 0; i + 2 < n; i += 3) { at(i, a); at(i + 1, b); at(i + 2, c); const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2]; s += Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / 2; } return s * lit * (o.isInstancedMesh ? o.count : 1); };          // (what shines counts for more: small bulbs are seen from far)
/** builds the site into `scene` (SUN: the world's sunlight at each hour, which lights the hills); returns { setHour(id), animate(dt, clock, eye), card(id), dispose() } */
export function buildItPark({ scene, shared, ctx, renderer }, SUN = null) {
  /* the city's own trees: their leaves as dull as the park's (which are copies with a program of their own: trees.js `through`), their bark as it is */
  { const m = plantMaterial(); if (!m.userData.own) { const own = m.userData.own = m.onBeforeCompile; m.onBeforeCompile = (sh, r) => { own(sh, r); sh.fragmentShader = sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n\t{ float leafy = smoothstep( 0.02, 0.2, ( diffuseColor.g - max( diffuseColor.r, diffuseColor.b ) ) / max( diffuseColor.g, 0.001 ) ); diffuseColor.rgb = mix( diffuseColor.rgb, mix( vec3( dot( diffuseColor.rgb, vec3( 0.2126, 0.7152, 0.0722 ) ) ), diffuseColor.rgb, 0.72 ) * 0.58, leafy ); }')
      .replace('#include <alphatest_fragment>', '{ vec2 cbDot = vMapUv * vec2( 2048.0, 1024.0 ); float cbFar = 0.5 * log2( max( max( dot( dFdx( cbDot ), dFdx( cbDot ) ), dot( dFdy( cbDot ), dFdy( cbDot ) ) ), 1.0 ) ), a = diffuseColor.a; diffuseColor.a = mix( smoothstep( alphaTest, alphaTest + fwidth( a ), a ), smoothstep( 0.3, 0.95, a ), smoothstep( 1.4, 3.2, cbFar ) ); if ( diffuseColor.a < 0.02 ) discard; }'); }; m.customProgramCacheKey = () => 'cebu city leaves'; } }
  /* the parts: each a group of its own, shown when the eye is within `reach` of `at` (the towers: from anywhere) */
  const chunks = [], lampList = [], sheets = { work: new Sheet('work'), garden: new Sheet('garden'), mall: new Sheet('mall'), market: new Sheet('market'), metro: new Sheet('metro'), hall: new Sheet('hall') }, env = { ctx, sheet: sheets.work, plants, lamp: glows(ctx), glass: P.glass(), glassEdge: P.glassEdge(), frostWarm: P.film('#b9aa9a', 0.8), frostBlue: P.film('#9db1b9', 0.84), frostBand: P.film('#e9edec', 0.6) }, night = new Map();
  /* what shines only in the evening and by day is what it is: a window pane like the others, a strip of lamps along a white edge */
  const late = env.late = (key, k, o) => { if (!night.has(key)) { const m = mk('late ' + key, () => new THREE.MeshStandardMaterial(typeof o === 'function' ? o() : o)); m.userData.noCast = true; night.set(key, { m, k }); } return night.get(key).m; };
  env.pane = (c, k) => late('pane' + c, k, { color: '#84888b', roughness: 0.14, metalness: 0.3, emissive: c, emissiveIntensity: 0 }); env.led = (c, k) => late('led' + c, k, { color: '#dfe1e6', roughness: 0.6, emissive: c, emissiveIntensity: 0 });
  env.hole = late('hole', 2.2, { color: '#6f6b74', roughness: 0.9, emissive: '#f2a24c', emissiveIntensity: 0 });
  /** o: only (the one hour it is there), unless (x, z, y) → true where something always stands before it */
  function part(name, at, reach, fn, far = false, only = null, unless = null) {
    const outer = new THREE.Group(), inner = new THREE.Group(), b = new Park(WS); env.sheet = sheets[name === 'market' ? 'market' : /^(pyramid|avida|street|houses|bar)/.test(name) ? 'garden' : /^(court|eb2 shops)$/.test(name) ? 'mall' : name === 'mall hall' ? 'hall' : name === 'supermarket' ? 'metro' : 'work']; b.casts = /^(fpt|store|tea|lobby|eb2|mall|supermarket|avida shops)/.test(name) ? false : /^(skyline|pyramid|arcade|signs|furniture|avida|market|houses|bar|street)/.test(name) ? true : null; b.dayShare = /^(street|houses|bar)/.test(name) ? 0.18 : name === 'market' ? 0.3 : 1; outer.name = 'itpark ' + (far ? 'towers ' : 'fine ') + name; outer.add(inner); scene.add(outer);
    fn(b, env, inner, WS); for (const m of b.build(inner)) m.name = name; { const l = [...b.marks, ...(inner.userData.marks || [])]; if (l.length) inner.add(shades(l)); } lampList.push(...b.lampList); inner.traverse(o => { if (o.isInstancedMesh) o.updateMatrix(); }); /* of a part with many small things only the sheets with the most surface are drawn from far off: [from how many metres, how many of them] */
    const lod = LOD[name]; let fine = null; if (lod) { const l = []; inner.traverse(o => { if (o.isMesh) l.push([surface(o), o]); }); fine = l.sort((p, q) => q[0] - p[0]).slice(lod[1]).map(p => p[1]); } chunks.push({ name, inner, at, reach, only, unless, fine, fineAt: lod && lod[0], fineOn: true, cut: !WHOLE && /^(trees|undergrowth|padriga|court|pyramid garden|furniture)$/.test(name) ? crowd(inner) : null });
  }
  /* (from between the market's tents the boards along the street hide what lies beyond it) */
  const within = (x, z, y) => { const [s, d] = SM.frame(x, z); return y < 3.2 && s > -4.4 && s < 26 && d > 2.9 && d < 41; }, below = y => y < -1.5, inMall = (x, z, y) => { const [u, v] = ML.toM(x, z); return below(y) || (y < 4.3 && u > -0.5 && u < 54 && v > 1 && v < 46); }, atMall = (x, z, y) => { const [u, v] = ML.toM(x, z); return below(y) || (y < 4.3 && u > -14 && u < 46 && v > -32 && v < 40); }, upMall = (x, z, y) => !inMall(x, z, y), fenced = (x, z, y) => { const [s, d] = SM.frame(x, z); return y < 3.2 && ((s > -4.4 && s < 26 && d > 2.9 && d <= 41) || (s > 1 && s < 32 && d > 41 && d < 75)); };
  part('skyline west', [-85, -10], 1e9, (b, e, g) => { EB.tower(b, e); TW.flats(b, e, g); TW.ebloc2(b, e); TW.hmTower(b, e); }, true); part('skyline avida', [66, -190], 1e9, (b, e, g) => { AV.podium(b, e); AV.towers(b, e, g, S); }, true); part('skyline east', [190, 40], 1e9, (b, e) => { TW.seda(b, e); TW.central(b, e); TW.skyrise4(b, e); ML.shell(b, e); }, true); part('trees', [0, -80], 420, GA.grove, false, null, inMall); part('ground', [-20, -80], 700, GA.ground);
  part('arcade', [-83, -17], 150, EB.arcade); part('fpt', [-98, -24], 62, EB.fpt); part('store', [-87, -14], 55, EB.store); part('tea', [-72, -7], 55, EB.teaShop); part('lobby', [-70, -5], 90, EB.lobby); part('signs', [-84, -34], 130, GA.signs);
  part('pyramid', [-46, -52], 420, PY.pyramid, false, null, atMall); part('pyramid front', [-41, -63], 110, PY.front, false, null, within); part('pyramid garden', [-27, -47], 100, PY.garden);
  part('paths', [-15, -80], 95, GA.paths); part('furniture', [-20, -50], 260, GA.furniture); part('undergrowth', [-25, -65], 40, GA.undergrowth);
  for (const [id, u, v] of [['fpt', 9.8, 5.75], ['seven', 31.2, 5.75], ['dakasi', 45.1, 5.75]]) { const [x, z] = ofE(u, v); ctx.hot.push({ id, pos: [x, STREET + 1.55, z], r: 0.4 }); }
  ctx.hot.push({ id: 'pyramid', pos: [-40.9, 1.5, -63.3], r: 0.4 }, { id: 'dog', pos: [-16.9, 1.42, -51.9], r: 0.3 });
  part('avida front', [66, -166], 105, AV.front, false, null, fenced); part('avida bags', [70, -176], 40, AV.bags, false, 'sang'); part('avida shops', [94, -161], 70, AV.shopfronts, false, null, fenced); part('street', [50, -152], 190, ST.street); part('market', [12, -130], 95, SM.market); part('houses', [48, -48], 140, ST.houses); part('bar', [72, -106], 95, ST.bar, false, null, within);
  part('cars', [60, -150], 90, (b, e, g) => cars(g, [...e.streetCars, ...e.villaCars], 'parked cars'), false, null, fenced); part('court', [156, 26], 115, ML.court, false, null, atMall); part('mall hall', [213, 104], 62, MT.hall); part('supermarket', [214, 92], 44, MT.supermarket, false, null, upMall); part('padriga', [200, 118], 130, padriga); part('eb2 shops', [-1, 17], 46, eb2shops);
  part('deck cars', [60, -160], 130, (b, e, g) => plainCars(g, e.deckCars, 'deck cars'), false, null, fenced);
  { const by = new Map(), T = 500, so = makeSolids(); for (const q of WS.turned) { const i = Math.floor(q[1] / T), j = Math.floor(q[2] / T), k = i + '_' + j; if (!by.has(k)) by.set(k, [i, j, []]); by.get(k)[2].push(q[0], q[1] - i * T, q[2] - j * T, ...q.slice(3)); } for (const [i, j, l] of by.values()) so.set(i, j, Float32Array.from(l)); walk.turned = so; walk.area.push(...WS.area); }
  const mats = [], add = (m, name) => { mats.push(m); return m; };
  const std = (o) => add(new THREE.MeshStandardMaterial({ roughness: 0.85, ...o }));
  const M = {
    dark: std({ color: '#25292c', roughness: 0.7 }),
    crane: std({ color: '#e9e6dc', roughness: 0.6 }),
    weight: std({ color: '#7b7d7c' }),
  };
  const red = ctx.lampMat('#ff3b2a', 3.0, 0.6, 0.6);
  const groups = { cranes: new THREE.Group() };
  groups.cranes.name = 'itpark cranes';
  for (const g of Object.values(groups)) scene.add(g);
  const acc = {}; const A = k => (acc[k] = acc[k] || Acc());

  { const [x, z] = AV.at(9.6, 3.1), [u, v] = AV.at(51.8, -8.7); ctx.hot.push({ id: 'sugbo', pos: SM.POSTER, r: 0.45 }, { id: 'pool', pos: [x, 1.5, z], r: 0.4 }, { id: 'beanleaf', pos: [u, 1.6, v], r: 0.4 }, { id: 'shaka', pos: [81.7, 1.75, -118.9], r: 0.45 }); }
  { const [x, z] = ML.ofM(17.7, 3.6), [u, v] = ML.ofM(MT.JIGSAW[0], MT.JIGSAW[1] + 0.5); const [cx, cz] = ML.ofM(37.4, 6.6), [tx, tz] = [120.9 + 13.7 * 0.8602 - 1.1 * 0.51, 7.3 + 13.7 * 0.51 + 1.1 * 0.8602]; ctx.hot.push({ id: 'metro', pos: [x, 1.55, z], r: 0.4 }, { id: 'jigsaw', pos: [u, ML.DEEP + 1.6, v], r: 0.35 }, { id: 'cafe', pos: [cx, 1.5, cz], r: 0.4 }, { id: 'corte', pos: [tx, 1.6, tz], r: 0.4 }, { id: 'eb2', pos: [-7.9, 0.7, 15.7], r: 0.4 }); }

  /* Avida Riala: the tower cranes on Tower 4 (topping out) and Tower 5 (its podium) — a mast, the jib and its counter-jib,
     the counterweight, the cab, a red lamp on the tip */
  const reds = [];
  for (const r of S.riala) for (const [cx, cz, h, hd] of r.cranes) {
    const a = hd * Math.PI / 180, ux = Math.sin(a), uz = -Math.cos(a);
    A('crane').box(cx, cz, 0, 0.85, 0.85, 0, h);
    A('crane').bar([cx - ux * 14, h + 0.8, cz - uz * 14], [cx + ux * 48, h + 0.8, cz + uz * 48], 1.2);
    A('crane').bar([cx, h, cz], [cx, h + 6, cz], 0.9); A('crane').bar([cx, h + 6, cz], [cx + ux * 30, h + 1.4, cz + uz * 30], 0.12); A('crane').bar([cx, h + 6, cz], [cx - ux * 12, h + 1.4, cz - uz * 12], 0.12);
    A('weight').box(cx - ux * 12, cz - uz * 12, Math.atan2(uz, ux), 1.6, 1.1, h - 1.6, h + 0.2);
    A('dark').box(cx + ux * 1.6, cz + uz * 1.6, Math.atan2(uz, ux), 0.9, 0.9, h - 2.4, h - 0.3);
    reds.push([cx + ux * 48, h + 1.6, cz + uz * 48], [cx, h + 6.5, cz]);
  }
  const redM = new THREE.InstancedMesh(new THREE.SphereGeometry(0.35, 8, 6), red, Math.max(1, reds.length)); redM.count = reds.length; redM.name = 'itpark cranes lamps';
  { const mm = new THREE.Matrix4(); reds.forEach((p, i) => { mm.makeTranslation(...p); redM.setMatrixAt(i, mm); }); groups.cranes.add(redM); }

  /* merged meshes, grouped by what shows from afar */
  const into = { crane: 'cranes', weight: 'cranes', dark: 'cranes' };
  for (const [k, a] of Object.entries(acc)) { const m = a.mesh(M[k], 'itpark ' + into[k] + ' ' + k); if (m) { m.updateMatrix(); groups[into[k]].add(m); } }
  // (no solids of its own: the walk area keeps him off every wall — itpark.json, data/site.py)

  /* the door's bright dot is the world's (foot.js, from the atlas); the hills */
  const hills = hillsMesh(); scene.add(hills); const glow = halos(lampList); scene.add(glow);
  const eye = new THREE.Vector3(), looks = gaze(); let planes = null;
  let hour = ctx.hour, deep = false;                         // (deep: down in the supermarket, where no hour of the day comes in)
  /* only the morning's sun throws shadows here: at half past five it reaches no ground, in the evening there is none */
  const casters = []; for (const c of chunks) c.inner.traverse(o => { if (o.isMesh && o.castShadow) casters.push(o); });
  function setHour(id) {
    hour = id; const lit = id === 'toi'; for (const m of casters) m.castShadow = id === 'sang'; if (renderer) renderer.shadowMap.needsUpdate = true;
    for (const q of Object.values(sheets)) q.litMat.emissiveIntensity = lit ? 1.1 : 0.55; for (const { m, k } of night.values()) m.emissiveIntensity = lit ? k : 0; lampsAt(id, deep); glow.visible = lit;
    hills.userData.paint(id, (SUN && SUN[id]) || [0.4, -0.6, 0.4]);
  }
  setHour(hour); if (!/[?&]nolight/.test(location.search)) (async () => { for (const u of ['../world/cebu/light.bin', 'world/cebu/light.bin']) try { await loadLight(new URL(u, location.href).href); if (renderer) renderer.shadowMap.needsUpdate = true; return; } catch { /* the next */ } console.warn('the park: its light was not found'); })();
  return {
    setHour,
    /** the hills stay round the eye, at their angles (scaled about it) */
    animate(dt, clock, cam) {
      eye.copy(cam.position); let moved = false; const anew = looks(cam); if (anew) planes = anew; if (deep !== (eye.y < -1.5)) { deep = !deep; lampsAt(hour, deep); } for (const c of chunks) { const d = Math.hypot(eye.x - c.at[0], eye.z - c.at[1]), on = (!c.only || c.only === hour) && d < c.reach + (c.inner.visible ? 6 : 0) && !(c.unless && c.unless(eye.x, eye.z, eye.y)) && (eye.y > -1.5 || /^(supermarket|mall hall)$/.test(c.name));          // (down in the supermarket nothing of the ground above is seen)
        const came = on && !c.inner.visible; if (on !== c.inner.visible) { c.inner.visible = on; moved = true; } if (on && c.cut && (anew || came || c.cutAt !== hour)) { c.cutAt = hour; c.cut(planes, eye, hour === 'sang' ? NEAR : 0); } if (on && c.fine) { const f = d < c.fineAt + (c.fineOn ? 4 : 0); if (f !== c.fineOn) { c.fineOn = f; for (const m of c.fine) m.visible = f; } } } if (moved && renderer) renderer.shadowMap.needsUpdate = true;
      hills.position.set(eye.x * (1 - HILL_SCALE), eye.y * (1 - HILL_SCALE), eye.z * (1 - HILL_SCALE)); hills.scale.setScalar(HILL_SCALE); hills.updateMatrix(); hills.updateMatrixWorld(true); },
    card, parts: () => chunks.map(c => [c.name, c.inner.visible]), lampList, walk: WS,
    dispose() { glow.geometry.dispose(); glow.material.dispose(); for (const m of mats) { for (const k of ['map', 'emissiveMap']) if (m[k]) m[k].dispose(); m.dispose(); } },
  };
}

/** what a bright dot of the site opens */
function card(id) {
  if (id === 'fpt') return { title: 'FPT Software · eBloc 3', body: [
    ['p', 'Chỗ làm của anh đợt onsite ở Cebu: văn phòng FPT ở tầng trệt toà eBloc 3, sau dãy cột xám, mặt kính dán chữ, tấm băng “Let\'s celebrate”. Dựng theo ảnh anh chụp chiều 5/3/2021 và hai tấm trong tờ chỉ đường của văn phòng.'],
    ['p', 'Logo và poster thay bằng chữ trơn. Bên trong cửa kính chỉ thấy lờ mờ trong ảnh, nên bàn ghế sâu hơn là đoán.', 'small'],
  ] };
  if (id === 'dakasi') return { title: 'Trà sữa Dakasi', body: [
    ['p', 'Quán trà sữa ngay dưới văn phòng, anh chụp chiều 5/3/2021: hai cánh cửa kính, bảng thực đơn treo, tủ ly mẫu, mảng tường vàng, ghế nhựa trắng đệm gỗ.'],
    ['p', 'Quán nằm ở ô nào trên hành lang thì ảnh không cho biết, chỗ này là đoán. Logo của quán không vẽ lại.', 'small'],
  ] };
  if (id === 'seven') return { title: '7-Eleven · eBloc 3', body: [
    ['p', 'Cửa hàng cạnh cửa văn phòng, dựng theo tấm ảnh năm 2019 trong tờ chỉ đường: chữ lớn sau kính, băng “Now serving fried chicken”, bàn ghế gỗ ngoài hành lang.'],
    ['p', 'Hàng trên kệ vẽ chung chung, không theo nhãn thật.', 'small'],
  ] };
  if (id === 'pyramid') return { title: 'The Pyramid @ IT Park', body: [
    ['p', 'Kim tự tháp trắng trong Garden Bloc: phía chữ là Oppa\'s Kitchen và quầy trà D\'Bear, phía vách kính là sân bàn mây đen. Ảnh anh chụp chiều 5/3/2021, đứng dưới tán cây đầu lối đá.'],
    ['p', 'Mặt trắng, các hàng lỗ và chữ đo theo ảnh; bên trong sau vách kính tối là đoán.', 'small'],
  ] };
  if (id === 'dog') return { title: 'Con chó trên bờ tường', body: [
    ['p', 'Chiều 5/3/2021 nó nằm ngủ trên bờ tường bong sơn, cạnh lối sỏi; tấm trước nó gục đầu, tấm sau nó ngẩng lên nhìn anh.'],
  ] };
  if (id === 'sugbo') return { title: 'Sugbo Mercado', body: [
    ['p', 'Chợ đêm ăn uống ngay dưới nhà, bên kia phố I. Villa: cổng vòm xanh đen chữ bóng đèn cam, lều trắng, bàn gỗ, sân lát gạch cỏ. Ảnh anh chụp chiều 5/3/2021, lúc chợ còn khai báo y tế ở cổng.'],
    ['p', 'Chỗ từng dãy lều đo từ hai tấm chụp trên cao (tháng 1/2021) ghép với bốn tấm của anh. Trong ảnh nhận ra được “Kuzina Guadalupe”, quầy trái cây, quầy nướng, quầy salad; các quầy khác bán gì là đoán.', 'small'],
  ] };
  if (id === 'pool') return { title: 'Hồ nước trước sảnh', body: [
    ['p', 'Hồ hình lưỡi liềm lát gạch xanh ôm mặt sàn bê tông, cọ thân khoanh, lối gạch xám chạy dọc bờ tường vào cửa sảnh. Anh chụp chỗ này tối mưa 17/12/2020, đèn xanh dưới nước; và trưa 6/3/2021, ngồi trong sảnh cạnh vali nhìn ra.'],
    ['p', 'Hồ, tường, cọ, đèn thấp đo từ năm tấm ảnh ghép lại. Mấy bậc hồ sát toà nhà thấy được một phần, khúc trong cùng là đoán.', 'small'],
  ] };
  if (id === 'beanleaf') return { title: 'Beanleaf · chân tháp 2', body: [
    ['p', 'Quán cà phê, trà sữa ở tầng trệt Avida (mở trong năm 2020 theo bài giới thiệu của sugbo.ph).'],
    ['p', 'Anh có ghé hay không thì ảnh không cho biết. Bên trong quán là đoán.', 'small'],
  ] };
  if (id === 'shaka') return { title: 'Shakas · quán bên kia đường', body: [
    ['p', 'Quán có sân gỗ trên cao ngay trước cửa sảnh: lan can que tre giăng đèn vàng, mái rơm trên mấy thân cây, hai bụi chuối rẻ quạt, ván lướt sóng dựng ở cột. Dựng từ bốn tấm anh chụp: đêm 17/12/2020 và 22/1/2021, chiều 5/3/2021 hai tấm.'],
    ['p', 'Đi cầu thang bên phải lên được sân trên. Phần sâu phía sau, quầy, bàn ghế là đoán; chữ trên biển viết trơn.', 'small'],
  ] };
  if (id === 'metro') return { title: 'Siêu thị Metro · tầng hầm 1', body: [
    ['p', 'Siêu thị ở tầng hầm 1 của Ayala Malls Central Bloc, mở từ 6/12/2019. Đi thang cuốn này xuống.'],
    ['p', 'Mái hiên nhô ra trước cửa đặt theo ảnh vệ tinh; thang cuốn sát vách kính, quầy đá, thang máy dựng theo ảnh đường phố 2023–2025. Cửa hàng nào ở ô nào và cách bày bên trong siêu thị là đoán. Bảng “No face mask, no face shield, no entry”, chai rửa tay, dấu chân cách một mét là quy định của mấy tháng đó.', 'small'],
  ] };
  if (id === 'corte') return { title: 'Sân giữa Central Bloc', body: [
    ['p', 'Lối đi trong trung tâm thương mại, hai bên là quán: bãi cỏ, ghế gỗ, vòm sắt dây leo, mái tôn trắng treo thanh giằng. Dựng theo ảnh đường phố 2023–2024.'],
    ['p', 'A Little Tea, Yi Fang, The Lemon Co., BreadTalk, Burger Joint, Rico\'s Lechon, Bo\'s Coffee đều có trong trung tâm này năm 2020 (Cebu Daily News, The Freeman). Quán nào đứng ô nào là đoán; ô không biết của ai thì để kính dán mờ. Anh có ghé quán nào không thì ảnh không cho biết.', 'small'],
  ] };
  if (id === 'eb2') return { title: 'Dãy quán dưới eBloc 2', body: [
    ['p', 'Toà ngay cạnh eBloc 3, trên đường V. Padriga: gà rán, trà sữa Chatime, ArmyNavy, trà sữa Libertea, nhà thuốc, sau dãy cột xám.'],
    ['p', 'Tên quán và thứ tự lấy theo bản đồ bây giờ; quán nào mở vào những tháng anh ở đó, và bên trong ra sao, là đoán.', 'small'],
  ] };
  if (id === 'cafe') return { title: 'Quán cà phê cạnh cửa', body: [
    ['p', 'Starbucks Reserve mở ở tầng trệt trung tâm này ngày 20/12/2019, sát cửa phố V. Padriga (SunStar, Cebu Daily News).'],
    ['p', 'Bàn ghế, quầy và cách bày là đoán; tên viết chữ trơn, không vẽ logo.', 'small'],
  ] };
  if (id === 'jigsaw') return { title: 'Kệ tranh ghép hình', body: [
    ['p', 'Anh từng kể siêu thị gần nhà có bán hộp ghép hình phong cảnh thung lũng Yosemite. Kệ này đặt theo lời kể đó.'],
    ['p', 'Kệ đứng chỗ nào là đoán, hình trên hộp vẽ mới.', 'small'],
  ] };
  return null;
}
