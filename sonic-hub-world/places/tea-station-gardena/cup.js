/* What the two evenings have in common: the laminate of the tables and the cup, of 32 ounces (107 mm across its rim), with its blue band and its flat lid. */
import * as THREE from 'three';
import { M, canvasTex, plateTex, rng } from '../../engine/tex.js';
import * as E from '../../engine/eatery.js';

const { nc } = E;
/** the cup: its foot's radius, its rim's, its height; R: its radius at a height */
export const CUP = { r0: 0.0345, r1: 0.0531, h: 0.166 }, R = v => CUP.r0 + (CUP.r1 - CUP.r0) * v / CUP.h;

/** the black laminate of the tables, a fine weave pressed into it */
export const woven = ({ k = 1, uv = 0.16 } = {}) => { const m = new THREE.MeshStandardMaterial({ roughness: 0.42, map: canvasTex(512, 512, (g, w, h) => { const G = rng(8); g.fillStyle = '#1d1817'; g.fillRect(0, 0, w, h); for (let i = 0; i < w; i += 4) for (let j = 0; j < h;) { const l = 7 + G() * 26; g.fillStyle = G() < 0.5 ? `rgba(128,112,102,${G() * 0.30 * k})` : `rgba(6,4,4,${G() * 0.5 * k})`; g.fillRect(i, j, 2.2, l); j += l; } }) }); m.userData.uv = [uv, uv]; return m; };

/** the band round the cup, its upper edge like weeds on a sea floor (what is printed on it is left out) */
export const band = (ink = '#4fb0ff') => { const m = new THREE.MeshStandardMaterial({ roughness: 0.42, transparent: true, alphaTest: 0.5, map: plateTex(1024, 192, (g, w, h) => { const G = rng(9); g.clearRect(0, 0, w, h); g.fillStyle = ink; g.fillRect(0, h * 0.42, w, h * 0.58); for (let i = 0; i < 420; i++) { const x = i / 420 * w, t = 0.30 + 0.10 * Math.sin(i / 420 * 18.85) + 0.06 * Math.sin(i / 420 * 56.5), l = h * (0.42 - t) * (0.4 + G() * 0.9); g.lineWidth = 2 + G() * 5; g.strokeStyle = ink; g.beginPath(); g.moveTo(x, h * 0.45); g.quadraticCurveTo(x + (G() - 0.5) * 14, h * 0.45 - l * 0.6, x + (G() - 0.5) * 26, h * 0.45 - l); g.stroke(); if (G() < 0.4) { g.beginPath(); g.arc(x + (G() - 0.5) * 24, h * 0.42 - l * (0.8 + G() * 0.5), 1.5 + G() * 4, 0, 7); g.fillStyle = ink; g.fill(); } } }) }); m.userData.noCast = true; return m; };

/** the cup itself: its clear wall and foot, the flat lid (`bare`: the wall alone, for a cup whose foot and lid are drawn) */
export function walls(b, bare) {
  const { r0, r1, h } = CUP;
  b.cyl(E.clear('#ffffff', 0.08, 0.05), 0, 0, 0, r0 * 1.01, h, { r2: r1 * 1.01, seg: 44, open: true, ...nc }); if (bare) return; b.cyl(E.clear('#fff3d0', 0.22, 0.05), 0, 0, 0, r0, 0.003, { seg: 30, ...nc }); b.cyl(E.clear('#f4f4ee', 0.34, 0.08), 0, h - 0.008, 0, r1 * 1.05, 0.0145, { seg: 44, open: true, ...nc }); b.cyl(E.clear('#f4f4ee', 0.22, 0.08), 0, h + 0.004, 0, r1 * 1.05, 0.002, { r2: r1 * 0.98, seg: 44, ...nc }); b.geo(E.clear('#ffffff', 0.55, 0.05), new THREE.TorusGeometry(r1 * 1.04, 0.0013, 6, 60).rotateX(Math.PI / 2).translate(0, h + 0.006, 0), nc); b.geo(E.clear('#ffffff', 0.30, 0.05), new THREE.TorusGeometry(r1 * 0.80, 0.0014, 6, 44).rotateX(Math.PI / 2).translate(0, h + 0.006, 0), nc);
}
