/* What grows in Columbia Park but the garden's own beds: every tree where the aerial picture has it, of the kind his pictures show there or, further off, one like its neighbours (plan.js TREES); the grass and the clover round where he stood. */
import * as THREE from 'three';
import { plantMaterial, mergePlants } from '../../engine/plants.js';
import { boughAt, sprayMaterial } from '../../engine/boughs.js';
import { leafy, bladesTex, clump } from '../../engine/wild.js';
import { rng } from '../../engine/tex.js';
import { fbm } from '../../engine/coast.js';
import { TREES, VIEWS, ground, paved } from './plan.js';
import { over, inGarden } from './land.js';

/* each kind: the engine's tree that stands for it, how high its crown's radius makes it, its leaves' colour, its bark's */
const KIND = {
  pine: { h: 1.5, tint: [['#4d5a45', '#6a765a'], ['#525e49', '#707b60']], bark: '#6d5a49', spray: 'needle', n: 7, per: 3, size: 0.62, low: 0.34, fork: 0.24, dome: 0.8, clump: 2.2 },
  gum: { h: 2.4, tint: [['#5a624e', '#7b8369'], ['#606855', '#838a70']], bark: '#a89a86', spray: 'gum', n: 8, per: 3, size: 0.66, low: 0.36, fork: 0.2, dome: 0.3, clump: 1.3 },
  round: { h: 1.6, tint: [['#69715c', '#929a7e'], ['#646d57', '#8c9378']], bark: '#75695b', spray: 'twig', n: 15, per: 4, size: 0.44, low: 0.27, fork: 0.26, dome: 0.55 },
  dark: { h: 1.25, tint: [['#4a5038', '#6b734e'], ['#4e543c', '#707854']], bark: '#5d5347', spray: 'gloss', n: 15, per: 4, size: 0.5, low: 0.25, fork: 0.24, dome: 0.75 },
  plane: { h: 1.7, tint: [['#6a7a46', '#93a262']], bark: '#c9c0ae', spray: 'twig', n: 5, per: 4, size: 0.7, low: 0.26, fork: 0.2, dome: 0.4 }, plum: { h: 1.4, tint: [['#4f333c', '#6d4a53']], bark: '#5a4a44', spray: 'twig', n: 14, per: 4, size: 0.44, low: 0.3, fork: 0.26, dome: 0.5 },
  bare: { h: 1.5, tint: [['#8b7d6e', '#8b7d6e']], bark: '#7f7366', spray: 'twig', n: 50, per: 0, size: 0.4, low: 0.3, fork: 0.27, dome: 0, mid: 0.52, vase: 1, wave: 0.35, thin: 0.0045 },
};
const NEAR = 36;

/** a kind's tree, grown (boughs.js); `m`: how near he comes to it — how close its twigs stand, how many sprays end one, how many masses fill the crown (for each square metre of its width) and how large each is */
const LOD = { near: { k: 1, per: 1, mass: 7, size: 0.42 }, mid: { k: 0.42, per: 0.75, mass: 8, size: 0.55, dim: 0.9 }, far: { k: 0.13, per: 0, mass: 3.4, size: 0.95, far: true, dim: 0.85 } };
const grown = (kind, t, o, m) => { const K = KIND[kind], h = o.h; return boughAt({ low: t.low ?? h * K.low, fork: t.fork ?? Math.min(2.3, h * K.fork), trunk: t.trunk ?? 0.05 + o.r * 0.02, limbs: 3 + o.i % 3, n: Math.round(Math.max(18, o.r * o.r * K.n * (t.full ?? 1) * m.k)), per: Math.round(K.per * m.per), size: K.size, spray: K.spray, dome: t.dome ?? (t.vase ? 0 : K.dome), mid: t.mid ?? K.mid, vase: t.vase ?? K.vase, clump: K.clump, wave: t.wave ?? K.wave, thin: K.thin, far: m.far, dim: m.dim, mass: K.per ? Math.round(o.r * o.r * m.mass) : 0, massSize: m.size, seed: 3 + o.i, turn: o.i * 1.3, tint: K.tint[o.i % K.tint.length][0], tint2: K.tint[o.i % K.tint.length][1], bark: K.bark, lean: t.lean, at: o.at, h, r: o.r }); };
export function buildTrees(scene) {
  const mat = plantMaterial(), spots = Object.values(VIEWS).map(v => [v.pose[0], -v.pose[2]]), close = [], fine = [], far = {}, stems = [];
  TREES.forEach((t, i) => {
    const [E, N] = t.at, y = ground(E, N) - 0.1, d = Math.min(...spots.map(p => Math.hypot(p[0] - E, p[1] - N))), h = t.h ?? t.r * KIND[t.kind].h; stems.push([E, N, Math.min(0.42, 0.09 + t.r * 0.032)]);
    // (near him each tree is its own, grown limb by limb; beyond that a few such trees stand for all of a kind)
    if (d < NEAR && t.r > 1.7) { const o = grown(t.kind, t, { at: [E, y, -N], h, r: t.r, i }, d < 17 ? LOD.near : LOD.mid); close.push(o.wood); if (KIND[t.kind].per) fine.push(o.leaves); }
    else (far[t.kind] ||= []).push([E, y, N, t.r, h, i]);
  });
  const add = (o, name, cast) => { o.name = name; o.castShadow = cast; o.receiveShadow = true; scene.add(o); return o; };
  add(new THREE.Mesh(mergePlants(close), mat), 'trees close by', true); add(new THREE.Mesh(mergePlants(fine), sprayMaterial()), 'their leaves', true);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color();
  for (const kind in far) for (let s = 0; s < 2; s++) { const L = far[kind].filter((_, i) => i % 2 === s); if (!L.length) continue; const K = KIND[kind], u = grown(kind, {}, { at: [0, 0, 0], h: 5 * K.h, r: 5, i: s + 1 }, LOD.far); for (const [g, m, name] of [[u.wood, mat, 'wood'], [u.leaves, sprayMaterial(), 'leaves']]) { if (name === 'leaves' && !K.per) continue; const o = new THREE.InstancedMesh(g, m, L.length); L.forEach(([E, y, N, r, h, i], n) => { o.setMatrixAt(n, m4.compose(new THREE.Vector3(E, y, -N), q.setFromAxisAngle(up, i * 2.4), new THREE.Vector3(r / 5, h / (5 * K.h), r / 5))); const v = 0.9 + 0.05 * (i % 5); o.setColorAt(n, c.setRGB(v, v, v)); }); o.frustumCulled = false; add(o, `trees further off, ${name}`, false); } }
  return { stems, trees: TREES.length };
}

/** the grass stands up where he comes near it: short blades, clover in dark patches at the end of March */
export function buildGrass(scene, day) {
  const G = rng(43), spring = day === '2022-03-27', at = spring ? [[-13, -87], [-17, -84], [-22, -82]] : [[35, -2], [38, 1]], K = [], W = [], tone = spring ? ['#8f9f4a', '#9dab55', '#819548', '#b0ae62', '#8a9b46'] : ['#a3a558', '#b4ab66', '#929a4c', '#c1b176', '#9c9f52'];
  for (let i = 0; i < (spring ? 17000 : 9000); i++) { const p = at[G() * at.length | 0], r = 13 * Math.sqrt(G()), a = G() * 6.283, E = p[0] + Math.cos(a) * r, N = p[1] + Math.sin(a) * r; if (over(E, N) > -0.1 || paved(E, N, 0.06) || inGarden(E, N) || G() < r / 15) continue; const v = fbm(E * 0.35 + 7, N * 0.35), bare = fbm(E * 0.22 + 40, N * 0.22); if (bare > 0.62 && G() < 0.85) continue; const y = ground(E, N) - 0.01; if (spring && v > 0.55 && G() < 0.75) W.push([E, y, N, 0.10 + 0.09 * G(), 0.04 + 0.035 * G(), ['#74883f', '#7d9147', '#6b8038'][G() * 3 | 0]]); else K.push([E, y, N, 0.13 + 0.16 * G(), (spring ? 0.035 : 0.03) + 0.045 * G(), tone[G() * 5 | 0]]); }
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color(), m = leafy({ map: bladesTex(), alphaTest: 0.42, roughness: 0.9, emissive: '#7f9040', emissiveIntensity: 0.015 });
  for (const [name, L] of [['grass', K], ['clover', W]]) { if (!L.length) continue; const o = new THREE.InstancedMesh(clump(), m, L.length); L.forEach(([E, y, N, r, h, t], i) => { o.setMatrixAt(i, m4.compose(new THREE.Vector3(E, y, -N), q.setFromAxisAngle(up, i * 2.399), new THREE.Vector3(r, h, r))); o.setColorAt(i, c.set(t)); }); o.name = name; o.receiveShadow = true; o.frustumCulled = false; scene.add(o); }
  return K.length + W.length;
}
