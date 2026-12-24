/* Lotte Center Hanoi, going up at the corner of Liễu Giai and Đào Tấn: the tower every view from 32 Vạn Bảo ends on.

   What it rests on. Its outline, the tower's and the podium's: the map (ways 727570330 and 1195985607, 272 m and 36 m when done).
   June 2013: his film from the gallery and the stair (MVI_3110, 9/6/2013) has it practically at its full height, its glass nearly closed,
   the top some 34 m still bare concrete under two cranes; a picture from the air of 13/6/2013 has the podium's six floors with their
   red-brown stone on. From October 2013 on it is the finished house, its podium pale, as in his pictures of 30/11/2013.
   Begun in October 2009, topped out in July 2013, opened on 2/9/2014: how high it stood in the years between is
   the estate's own reckoning (places/ha-noi/round.js had it). The pattern of panes, fins and stone is a guess in the manner of the
   finished house. Its ground, and the glass front toward the street: lot.js.

   It is also the pattern for the buildings to come: one folder, one object (its fields: engine/city/building.js), a line in ../index.js. */
import { asIn } from '../../eras.js';
const G0 = -13.4;                                                                  // the street's ground
const AXIS = [-296, 441];
/** the tower: two slabs side by side, a slit between them */
const SLABS = [[[-312.2, 487.1], [-339.6, 461.1], [-306.4, 435.9], [-288.6, 452.8]], [[-303.6, 433.1], [-277.8, 397.5], [-253.0, 423.4], [-285.8, 450.0]]], SLIT = [[-304.9, 437.9], [-301.8, 434.6], [-287.3, 448.5], [-290.2, 451.6]];
const PODIUM = [[-312.2, 487.1], [-353.3, 496.1], [-370.1, 417.4], [-277.8, 397.5], [-303.6, 433.1], [-306.4, 435.9], [-339.6, 461.1]];
/** how high the raw house had grown by June of a year, and how far its glass */
const GROWN = { 2010: [6, 0], 2011: [42, 0], 2012: [150, 110], 2013: [262, 228] }, DONE = [272, 272];

/* ── what it wears: drawn, laid over the walls by the metre ── */
export function sheet(THREE, w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d')); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t; }
export const dice = s => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
/** 12 m by 16.4 m of glass: eight panes across, four floors, a white fin at every other pane */
const glass = THREE => sheet(THREE, 512, 512, g => {
  const r = dice(7); for (let f = 0; f < 4; f++) for (let k = 0; k < 8; k++) { const l = 0.86 + 0.24 * r(), y = f * 128; g.fillStyle = `rgb(${92 * l | 0},${122 * l | 0},${143 * l | 0})`; g.fillRect(k * 64, y, 64, 100); g.fillStyle = `rgb(${62 * l | 0},${82 * l | 0},${98 * l | 0})`; g.fillRect(k * 64, y + 100, 64, 28); g.fillStyle = 'rgba(28,36,42,0.85)'; g.fillRect(k * 64, y, 2, 128); }
  g.fillStyle = 'rgba(30,38,44,0.9)'; for (let f = 0; f < 4; f++) { g.fillRect(0, f * 128, 512, 2); g.fillRect(0, f * 128 + 99, 512, 2); } g.fillStyle = '#d9dcdc'; for (let k = 0; k < 8; k += 2) g.fillRect(k * 64 - 2, 0, 6, 512);
});
/** 12 m by 16.4 m of the raw house: slabs, columns, the dark between; a net here and there */
const raw = THREE => sheet(THREE, 256, 256, g => {
  const r = dice(11); g.fillStyle = '#3a3835'; g.fillRect(0, 0, 256, 256); for (let f = 0; f < 4; f++) { for (let k = 0; k < 4; k++) { const v = r(); g.fillStyle = v < 0.3 ? '#4f7a57' : v < 0.45 ? '#7d766c' : `rgba(20,20,19,${0.2 + 0.5 * r()})`; g.fillRect(k * 64 + 8, f * 64 + 10, 56, 54); } g.fillStyle = '#a39d92'; g.fillRect(0, f * 64, 256, 11); } g.fillStyle = '#968f84'; for (let k = 0; k < 4; k++) g.fillRect(k * 64, 0, 9, 256);
});
/** 12 m by 12 m of the podium: red-brown stone, slits of window */
const stone = THREE => sheet(THREE, 256, 256, g => {
  const r = dice(5); for (let y = 0; y < 16; y++) for (let x = 0; x < 8; x++) { const l = 0.88 + 0.22 * r(); g.fillStyle = `rgb(${128 * l | 0},${84 * l | 0},${68 * l | 0})`; g.fillRect(x * 32 + (y % 2) * 16 - 16, y * 16, 33, 17); } g.fillStyle = 'rgba(60,36,28,0.5)'; for (let y = 0; y < 16; y++) g.fillRect(0, y * 16, 256, 1);
  g.fillStyle = '#39464f'; for (let f = 0; f < 2; f++) for (let k = 0; k < 4; k++) g.fillRect(k * 64 + 20, f * 128 + 36, 14, 74);
});

/** 12 m by 12 m of the podium as it was finished: pale panels, thin ribs, a belt of bluish glass (his pictures of 30/11/2013, the street's of 10/2014) */
const panel = THREE => sheet(THREE, 256, 256, g => {
  const r = dice(13); for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { const l = 0.95 + 0.08 * r(); g.fillStyle = `rgb(${204 * l | 0},${207 * l | 0},${204 * l | 0})`; g.fillRect(x * 32, y * 32, 31, 31); } g.fillStyle = '#a7adad'; for (let x = 0; x < 8; x++) g.fillRect(x * 32 + 30, 0, 3, 256);
  g.fillStyle = '#8fa9ba'; g.fillRect(0, 150, 256, 46); g.fillStyle = '#c9cfcf'; for (let x = 0; x < 8; x++) g.fillRect(x * 32 + 14, 150, 3, 46);
});

/** walls from one ring to a smaller one above it, in belts of some 20 m so that the light on them can change; pictures `w` metres wide and `h` high */
export function rise(THREE, ring, y0, y1, at, w, h, mat) {
  const p = [], u = [], ix = [], n = ring.length, m = Math.max(1, Math.round((y1 - y0) / 20)); let run = 0, area = 0; for (let i = 0; i < n; i++) { const [a, b] = [ring[i], ring[(i + 1) % n]]; area += a[0] * b[1] - b[0] * a[1]; } const R = area > 0 ? ring : [...ring].reverse();
  for (let i = 0; i < n; i++) { const a = R[i], b = R[(i + 1) % n], L = Math.hypot(b[0] - a[0], b[1] - a[1]), v = p.length / 3, c = Math.max(1, Math.round(L / 14)); for (let k = 0; k <= m; k++) for (let q = 0; q <= c; q++) { const y = y0 + (y1 - y0) * k / m, f = q / c, [X, Z] = at(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, y); p.push(X, y, Z); u.push((run + L * f) / w, (y - G0) / h); } for (let k = 0; k < m; k++) for (let q = 0; q < c; q++) { const s = v + k * (c + 1) + q; ix.push(s, s + c + 1, s + 1, s + 1, s + c + 1, s + c + 2); } run += L; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setIndex(ix); g.computeVertexNormals(); return new THREE.Mesh(g, mat);
}
export function lid(THREE, ring, y, at, mat) { const s = new THREE.Shape(ring.map(([x, z]) => { const [X, Z] = at(x, z, y); return new THREE.Vector2(X, -Z); })), g = new THREE.ShapeGeometry(s); g.rotateX(-Math.PI / 2); g.translate(0, y, 0); return new THREE.Mesh(g, mat); }

/** the whole of it at a height: { raw, glass } in metres over the street */
function house(THREE, M, [H, W]) {
  const o = new THREE.Group(), thin = (x, z, y) => { const k = 1 - 0.14 * (y - G0) / 280; return [AXIS[0] + (x - AXIS[0]) * k, AXIS[1] + (z - AXIS[1]) * k]; }, top = G0 + H, to = G0 + Math.min(H, W), low = (x, z) => [x, z];
  for (const s of SLABS) { if (to > G0) o.add(rise(THREE, s, G0, to, thin, 12, 16.4, M.glass)); if (top > to) o.add(rise(THREE, s, to, top, thin, 12, 16.4, M.raw)); o.add(lid(THREE, s, top, thin, M.slab)); }
  o.add(rise(THREE, SLIT, G0, top - 6, thin, 12, 16.4, M.raw), lid(THREE, SLIT, top - 6, thin, M.slab));
  const P = Math.min(36, H * 0.6); if (P > 5) o.add(rise(THREE, PODIUM, G0, G0 + P, low, 12, 12, H < 60 ? M.raw : H === DONE[0] ? M.panel : M.stone), lid(THREE, PODIUM, G0 + P, low, M.slab));
  if (H !== DONE[0] && H > 20) for (const [k, s] of SLABS.entries()) {                // a crane on either slab, its jib up at a slant
    const c = s.reduce((a, q) => [a[0] + q[0] / 4, a[1] + q[1] / 4], [0, 0]), [x, z] = thin(...c, top), d = k ? 1 : -1, mast = new THREE.Mesh(new THREE.BoxGeometry(1.5, 34, 1.5).translate(x, top + 17, z), M.crane), jib = new THREE.Mesh(new THREE.BoxGeometry(1.1, 42, 1.1).translate(0, 21, 0).rotateZ(-0.62 * d).rotateY(0.5 + k).translate(x, top + 31, z), M.crane), back = new THREE.Mesh(new THREE.BoxGeometry(9, 1.6, 1.8).translate(-4.5 * d, 0, 0).rotateY(0.5 + k).translate(x, top + 31, z), M.crane), lamp = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.9, 0.9).translate(x, top + 35, z), M.lamp); o.add(mast, jib, back, lamp);
  }
  return o;
}

export default {
  id: 'lotte', name: 'Lotte Center Hanoi', at: AXIS, reach: 4200,
  ring: [-253.0, 423.4, -285.8, 450.0, -288.6, 452.8, -312.2, 487.1, -353.3, 496.1, -370.1, 417.4, -277.8, 397.5],
  make({ THREE }) {
    const M = { glass: new THREE.MeshStandardMaterial({ map: glass(THREE) }), raw: new THREE.MeshStandardMaterial({ map: raw(THREE) }), stone: new THREE.MeshStandardMaterial({ map: stone(THREE) }), panel: new THREE.MeshStandardMaterial({ map: panel(THREE) }), slab: new THREE.MeshStandardMaterial({ color: '#8d877c' }), crane: new THREE.MeshStandardMaterial({ color: '#a5492c' }), lamp: new THREE.MeshStandardMaterial({ color: '#5a1a14', emissive: '#ff2010', emissiveIntensity: 40 }) }, o = new THREE.Group();
    for (const [y, h] of [...Object.entries(GROWN), ['done', DONE]]) { const g = house(THREE, M, h); g.name = String(y); o.add(g); } return o;
  },
  setWhen(d, o) { const y = asIn(+d.slice(0, 4), d), n = y > 2013 ? 'done' : String(y); for (const g of o.children) g.visible = g.name === n; },
};
