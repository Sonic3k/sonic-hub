/* The trees and palms of a world's streets, grown beforehand (places/south-bay/data/woods.py): a trunk whose limbs reached
   for the air they could have, its leaves on boughs' ends painted leaf by leaf, each corner of them as light as the sky over
   it lets it be. A tree is drawn one of three ways, by how far it stands (tiles.js: refreshNear):
     · whole: some two hundred boughs on their limbs;
     · plain: a third as many, larger, on the trunk and its first forks;
     · from far as one picture turned to the eye (cards: every tree of a square in one draw call). The picture was taken from
       the shape itself, and with it goes which way each dot of it looks: the sun falls on it as on the tree.
   A kind is a kind of engine/plants.js TREE_KINDS, as high and as wide there as here, so that a square's list of trees means
   the same to both; a palm's head stands on a trunk of its own.
   Files beside the tiles: woods.bin (the shapes), woods.webp (the boughs), fars.webp (from far), farn.webp (its normals). */
import * as THREE from 'three';
import { TREE_KINDS, PALM_KINDS, leavesOf, mergePlants, DRAWN } from '../plants.js';

async function numbers(url) {
  const r = await fetch(url); if (!r.ok) throw new Error(`${url}: ${r.status}`); const b = new Uint8Array(await r.arrayBuffer());
  return b[0] === 0x1f && b[1] === 0x8b ? new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : b.buffer;   // (a server may have unpacked it on the way)
}
const picture = (url, srgb) => new Promise((ok, no) => new THREE.TextureLoader().load(url, t => { t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = srgb ? 4 : 1; ok(t); }, undefined, () => no(new Error(url))));

/** a sheet that brings its smaller copies with it (data/woods.py `chained`: the whole at the left, half of it at its right, a quarter under that …; upside down, as a texture is read): from far a spray keeps its cover */
async function sheet(url, cols) {
  const img = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error(url)); i.src = url; }), w = Math.round(img.naturalWidth * 2 / 3), h = img.naturalHeight, L = [];
  const cut = async (x, y, a, b) => { try { return await createImageBitmap(img, x, y, a, b, { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); } catch { const c = document.createElement('canvas'); c.width = a; c.height = b; c.getContext('2d').drawImage(img, x, y, a, b, 0, 0, a, b); return c; } };
  for (let l = 0, y = h; (w / cols) >> l >= 8; l++) { if (l) y -= h >> l; L.push(await cut(l ? w : 0, l ? y : 0, w >> l, h >> l)); }
  const t = new THREE.Texture(L[0]); t.mipmaps = L; t.generateMipmaps = false; t.flipY = false; t.minFilter = THREE.LinearMipmapLinearFilter; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.needsUpdate = true; return t;
}
/** how much of each picture of such a sheet passes the cut at each of its levels (for the checks) */
function covers(t, cols, names) {
  return Object.fromEntries(names.map((n, k) => [n, t.mipmaps.map(b => { const c = b.width / cols, q = document.createElement('canvas'); q.width = q.height = c; const g = q.getContext('2d', { willReadFrequently: true }); g.drawImage(b, (k % cols) * c, b.height - ((k / cols | 0) + 1) * c, c, c, 0, 0, c, c); const d = g.getImageData(0, 0, c, c).data; let m = 0; for (let i = 3; i < d.length; i += 4) if (d[i] >= 127.5) m++; return +(m / c / c).toFixed(3); })]));
}

/** the shapes, as the file holds them → { name: [[whole, …], plain] }, far: the boxes the pictures show */
function shapes(buf) {
  const n = new DataView(buf).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), V = H.units.reduce((a, u) => a + u.nv, 0), N = H.units.reduce((a, u) => a + u.nt, 0); let o = 4 + n;
  const take = (T, c) => { const a = new T(buf, o, c); o += c * T.BYTES_PER_ELEMENT; o += (4 - (o % 4)) % 4; return a; };
  const P = take(Int16Array, V * 3), M = take(Int8Array, V * 3), U = take(Uint16Array, V * 2), C = take(Uint8Array, V * 4), I = take(Uint16Array, N * 3), out = new Map(); let v = 0, t = 0;
  for (const u of H.units) {
    const p = new Float32Array(u.nv * 3), m = new Int8Array(u.nv * 4), c = new Float32Array(u.nv * 3), s = new Float32Array(u.nv), g = new THREE.BufferGeometry();
    for (let i = 0; i < u.nv; i++) { for (let k = 0; k < 3; k++) { p[3 * i + k] = P[3 * (v + i) + k] / 32767 * u.k; m[4 * i + k] = M[3 * (v + i) + k]; c[3 * i + k] = C[4 * (v + i) + k] / 200; } s[i] = C[4 * (v + i) + 3] / 102; }
    g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(m, 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(U.slice(2 * v, 2 * (v + u.nv)), 2, true)); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.setAttribute('sway', new THREE.BufferAttribute(s, 1));
    g.setIndex(new THREE.BufferAttribute(I.slice(3 * t, 3 * (t + u.nt)), 1)); g.computeBoundingSphere(); g.userData = { trunk: u.w || null, name: u.n }; v += u.nv; t += u.nt;
    const q = out.get(u.n) || { whole: [], plain: null }; if (u.l) q.plain = g; else q.whole.push(g); out.set(u.n, q);
  }
  return { units: out, far: H.far };
}

/** how high and how wide (half) a kind's shape is made (data/woods.py: h, r) */
const SIZE = { fig: [2.14, 1], round: [2.9, 0.88], gum: [5.1, 0.82], upright: [3.4, 0.57], cypress: [4.4, 0.36], flowering: [1.9, 0.96], pine: [5, 1], umbrella: [2.2, 1], lollipop: [3.33, 1], glossy: [2.4, 1], weeping: [2.6, 1.02], pollard: [2, 0.95], shrub: [1.86, 1] };
/** a shape set down: sx how wide, sy how high, ry how it is turned, lean (about z, before it is turned) */
function set(g, sx, sy, ry, at, tint = null, lean = 0) {
  const n = g.attributes.position.count, P = g.attributes.position.array, M = g.attributes.normal.array, U = g.attributes.uv.array, C = g.attributes.color.array, p = new Float32Array(3 * n), m = new Float32Array(3 * n), u = new Float32Array(2 * n), c = new Float32Array(3 * n), s = Float32Array.from(g.attributes.sway.array, v => v * sx), cy = Math.cos(ry), sn = Math.sin(ry), cl = Math.cos(lean), sl = Math.sin(lean);
  for (let i = 0; i < n; i++) {
    const x0 = P[3 * i] * sx, y0 = P[3 * i + 1] * sy, z = P[3 * i + 2] * sx, x = x0 * cl + y0 * sl, a = M[4 * i] / 127, b = M[4 * i + 1] / 127, d = M[4 * i + 2] / 127;
    p[3 * i] = at[0] + x * cy + z * sn; p[3 * i + 1] = (at[1] || 0) + y0 * cl - x0 * sl; p[3 * i + 2] = at[2] - x * sn + z * cy; m[3 * i] = a * cy + d * sn; m[3 * i + 1] = b; m[3 * i + 2] = -a * sn + d * cy; u[2 * i] = U[2 * i] / 65535; u[2 * i + 1] = U[2 * i + 1] / 65535; for (let k = 0; k < 3; k++) c[3 * i + k] = C[3 * i + k] * (tint ? tint[k] : 1);
  }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.BufferAttribute(p, 3)); o.setAttribute('normal', new THREE.BufferAttribute(m, 3)); o.setAttribute('uv', new THREE.BufferAttribute(u, 2)); o.setAttribute('color', new THREE.BufferAttribute(c, 3)); o.setAttribute('sway', new THREE.BufferAttribute(s, 1)); o.setIndex(new THREE.BufferAttribute(Uint32Array.from(g.index.array), 1)); o.userData.woods = true; return o;
}

const COLS = 4, NAMES = [...TREE_KINDS, ...PALM_KINDS], LEAVES = ['small', 'broad', 'glossy', 'gum', 'needle', 'scale', 'feather', 'plum', 'fan', 'plume', 'dead'];   // (LEAVES: woods.py CELLS, less the bark)
/* a card turned about the upright to whoever looks (to the sun, in the shadow's own picture): what the vertex shader of any material must be told */
const TURN = `
	vec3 cAt = instanceMatrix[3].xyz, cEye = (isOrthographic ? vec3(viewMatrix[0][2], viewMatrix[1][2], viewMatrix[2][2]) : cameraPosition - (modelMatrix * vec4(cAt, 1.0)).xyz);
	vec3 cR = normalize(vec3(cEye.z, 0.0, -cEye.x) + vec3(1e-6, 0.0, 0.0)), cF = normalize(vec3(cEye.x, 0.0, cEye.z)); vec4 cBox = uBox[int(kind + 0.5)]; float cFlip = instanceMatrix[0].x < 0.0 ? -1.0 : 1.0;
	transformed = cAt + cR * (position.x * 2.0 * cBox.x * length(instanceMatrix[0].xyz)) + vec3(0.0, (cBox.y + position.y * cBox.z) * instanceMatrix[1].y, 0.0);`;
const CELL = `vMapUv = vec2(mod(kind + 0.5, ${COLS}.0) - 0.5 + 0.5 + position.x * (instanceMatrix[0].x < 0.0 ? -1.0 : 1.0) * 0.98, uRows - 1.0 - floor((kind + 0.5) / ${COLS}.0) + 0.01 + position.y * 0.98) / vec2(${COLS}.0, uRows);`;

/** base: the address of the world's folder → a promise of
    { material, unit(kind i, whole, which), palm(i, whole), bole, trunk(i, which): [[x, y, z, r] at the foot, … at a waist's height],
      cards(n): an empty square's worth of far trees (put each with setMatrixAt and its kind in .kinds), farMaterial } */
export async function openWoods(base) {
  const [buf, map, fars, farn] = await Promise.all([numbers(base + 'woods.bin'), sheet(base + 'woods.webp', COLS), sheet(base + 'fars.webp', COLS), picture(base + 'farn.webp', false)]);
  const S = shapes(buf), rows = Math.ceil(NAMES.length / COLS); farn.anisotropy = 1; map.name = 'woods';
  /* near: engine/plants.js's leaves (lit as one crown, light through them, the wind), on this sheet */
  const material = leavesOf(map, { glow: 0.07, back: [0.58, 0.63, 0.50], drawn: 1.9 });
  /* far */
  const U = { uBox: { value: S.far.map(b => new THREE.Vector4(b[0], b[1], b[2], 0)) }, uRows: { value: rows }, tFarN: { value: farn } }; while (U.uBox.value.length < 16) U.uBox.value.push(new THREE.Vector4(1, 0, 1, 0));
  const farMaterial = new THREE.MeshStandardMaterial({ map: fars, alphaTest: 0.5, alphaToCoverage: true, side: THREE.DoubleSide, roughness: 0.9, emissive: '#e6ecc0', emissiveIntensity: 0.07 });
  farMaterial.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float kind; uniform vec4 uBox[16]; uniform float uRows; varying vec3 vCR, vCU, vCF;')
      .replace('#include <uv_vertex>', '#include <uv_vertex>\n\t' + CELL)
      .replace('#include <begin_vertex>', `vec3 transformed;${TURN}\n\tvCR = mat3(viewMatrix) * cR * cFlip; vCU = mat3(viewMatrix) * vec3(0.0, 1.0, 0.0); vCF = mat3(viewMatrix) * cF;`)
      .replace('#include <project_vertex>', 'vec4 mvPosition = modelViewMatrix * vec4(transformed, 1.0);\n\tgl_Position = projectionMatrix * mvPosition;')
      .replace('#include <worldpos_vertex>', '#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0\n\tvec4 worldPosition = modelMatrix * vec4(transformed, 1.0);\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D tFarN; varying vec3 vCR, vCU, vCF;')
      .replace('#include <normal_fragment_begin>', 'float faceDirection = 1.0;\n\tvec3 cN = texture2D(tFarN, vMapUv).xyz * 2.0 - 1.0;\n\tvec3 normal = normalize(vCR * cN.x + vCU * cN.y + vCF * cN.z);\n\tvec3 nonPerturbedNormal = normal;' + DRAWN(1.9))
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n\ttotalEmissiveRadiance *= diffuseColor.rgb;')
      .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n\treflectedLight.indirectSpecular = vec3( 0.0 );\n\treflectedLight.directSpecular *= 0.3;');
  };
  farMaterial.customProgramCacheKey = () => 'far trees'; farMaterial.userData.plants = true; farMaterial.name = 'far trees';
  const Q = new THREE.PlaneGeometry(1, 1).translate(0, 0.5, 0); const bushes = new Map(), rings = [];
  return {
    material, farMaterial, bole: S.units.get('bole').whole[0],
    /** a tree of kind i of TREE_KINDS: whole (one of its kinds' grown shapes, by `which`) or plain */
    unit(i, whole, which = 0) { const u = S.units.get(TREE_KINDS[i]); return whole ? u.whole[which % u.whole.length] : u.plain; },
    /** (for the checks) each picture's cover, whole and in its smaller copies */
    cover: () => ({ ...covers(map, COLS, LEAVES.map(n => 'bough ' + n)), ...covers(fars, COLS, NAMES.map(n => 'far ' + n)) }),
    /** how many whole shapes there are of it */
    shapes: i => S.units.get(TREE_KINDS[i]).whole.length,
    palm(i, whole) { const u = S.units.get(PALM_KINDS[i]); return whole ? u.whole[0] : u.plain; },
    trunk(i, which = 0) { const L = S.units.get(TREE_KINDS[i]).whole, w = L[which % L.length].userData.trunk; return [w.slice(0, 4), w.slice(4)]; },
    /** (1/1/2027) how broad a palm's stem is, y of its height up */
    stem(y) { const p = S.units.get('bole').whole[0].attributes.position.array; if (!rings.length) for (let i = 0; i < p.length; i += 3) { const r = Math.hypot(p[i], p[i + 2]), q = rings.find(e => Math.abs(e[0] - p[i + 1]) < 0.004); if (!q) rings.push([p[i + 1], r]); else q[1] = Math.max(q[1], r); } rings.sort((a, b) => a[0] - b[0]);
      let k = 0; while (k + 2 < rings.length && rings[k + 1][0] < y) k++; const [a, b] = [rings[k], rings[k + 1]]; return a[1] + (b[1] - a[1]) * Math.max(0, Math.min(1, (y - a[0]) / (b[0] - a[0]))); },
    /** (1/1/2027) a shrub's body at a walker's height, 0.36 to 1.5 m over its foot: within how much of its radius half of its leaves there lie (the loose ones beyond give way). h: how high a metre of the shape stands. 0: it does not reach so high */
    bush(which, h) {
      const L = S.units.get('shrub').whole, w = which % L.length, at = w + '.' + Math.round(h * 20); if (bushes.has(at)) return bushes.get(at);
      const g = L[w], p = g.attributes.position.array, ix = g.index.array, M = []; let all = 0, n = 0, r = 0;
      for (let k = 0; k < ix.length; k += 3) {
        const [a, b, c] = [0, 1, 2].map(q => p.subarray(3 * ix[k + q], 3 * ix[k + q] + 3)), u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], v = [c[0] - a[0], c[1] - a[1], c[2] - a[2]], A = Math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]);
        for (const e of [a, b, c, [(a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3, (a[2] + b[2] + c[2]) / 3]]) if (e[1] * h > 0.36 && e[1] * h < 1.5) { M.push([Math.hypot(e[0], e[2]), A]); all += A; }
      }
      M.sort((a, b) => a[0] - b[0]); for (const [d, A] of M) { n += A; if (n >= all / 2) { r = d; break; } }
      bushes.set(at, r); return r;
    },
    /** a tree set by hand: h its height, r its crown's radius, at, seed; tint: how its leaves differ from its kind's (a factor for red, green, blue) */
    tree(kind, o, tint) { const i = Math.max(0, TREE_KINDS.indexOf(kind)), u = S.units.get(TREE_KINDS[i]), seed = o.seed ?? 1; return set(u.whole[seed % u.whole.length], (o.r || 1) / SIZE[TREE_KINDS[i]][1], (o.h || 1) / SIZE[TREE_KINDS[i]][0], o.ry ?? (seed * 2.1) % 6.2832, o.at || [0, 0, 0], tint && tint.map(v => Math.min(1.5, Math.max(0.55, v)))); },
    /** a fan palm set by hand: h, lean (radians towards +x before it is turned), at, seed */
    fan(o) {
      const seed = o.seed ?? 1, ry = o.ry ?? (seed * 1.7) % 6.2832, lean = o.lean || 0, k = (o.s || 1) * (0.92 + (seed % 7) * 0.025), at = o.at || [0, 0, 0], q = [at[0] + Math.sin(lean) * o.h * Math.cos(ry), at[1] + Math.cos(lean) * o.h, at[2] - Math.sin(lean) * o.h * Math.sin(ry)], a = set(S.units.get('bole').whole[0], 1, o.h, ry, at, null, lean), b = set(S.units.get('fan').whole[0], k, k, ry, q); a.userData.woods = b.userData.woods = false; const g = mergePlants([a, b]); g.userData.woods = true; return g;
    },
    /** n far trees (and palms' heads: kinds after the trees') as one mesh */
    cards(n) {
      const g = new THREE.BufferGeometry(), kinds = new Float32Array(n); g.setIndex(Q.index); g.setAttribute('position', Q.attributes.position); g.setAttribute('normal', Q.attributes.normal); g.setAttribute('uv', Q.attributes.uv); g.setAttribute('kind', new THREE.InstancedBufferAttribute(kinds, 1));
      const m = new THREE.InstancedMesh(g, farMaterial, n); m.kinds = kinds; m.castShadow = false; m.receiveShadow = false; m.matrixAutoUpdate = false; return m;
    },
  };
}
