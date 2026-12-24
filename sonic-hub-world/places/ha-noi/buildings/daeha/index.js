/* The office house at the corner of Đào Tấn and Kim Mã that closes the view down Liễu Giai: two bellied faces of blue glass, north and south, between pale piers with small windows,
   a wide cornice, two little pavilions on the roof.

   What it rests on. His pictures of 30/11/2013 from Liễu Giai's east pavement, the street's own of October 2014 (floors, colours, the glass between its piers, the cornice, the pavilions);
   the outline and the height are the city's (the map, the heights of 2016). It is taken to have stood the same since 1996; its low front house and the south face are guessed after the north one. */
const G0 = -13.4, H = 66;
/** the tower's outline, its sides in order: g glass, w wall with windows, . a short return */
const RING = [[-225.9, 546.0], [-220.3, 570.7], [-225.5, 571.8], [-224.4, 575.9], [-228.4, 578.9], [-238.8, 583.7], [-244.0, 585.2], [-254.7, 586.7], [-262.2, 586.4], [-263.1, 582.3], [-268.1, 583.4], [-273.8, 556.3], [-269.5, 555.5], [-270.2, 551.4], [-258.7, 546.2], [-252.6, 544.5], [-245.5, 543.2], [-238.5, 542.5], [-231.2, 543.0], [-230.2, 546.8]], SIDES = 'ww.ggggg.www.gggggg.w'.slice(0, 20);
const LOW = [[-222.4, 551.8], [-212.9, 596.4], [-226.2, 602.4], [-237.8, 604.2], [-253.2, 598.8], [-264.5, 600.4], [-275.2, 562.0], [-273.8, 556.3]];
const dice = s => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
function sheet(THREE, w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d')); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; }
/** 9 m by 13.6 m: six panes across, four floors; a pale line at every slab */
const pane = (THREE, night) => sheet(THREE, 384, 512, g => {
  const r = dice(night ? 23 : 17); g.fillStyle = night ? '#000' : '#243040'; g.fillRect(0, 0, 384, 512);
  for (let f = 0; f < 4; f++) for (let k = 0; k < 6; k++) { const y = f * 128, l = 0.8 + 0.4 * r(), on = r() < 0.16; if (night) { if (on) { g.fillStyle = `rgba(255,232,190,${0.35 + 0.5 * r()})`; g.fillRect(k * 64 + 3, y + 26, 58, 74); } continue; } g.fillStyle = `rgb(${62 * l | 0},${84 * l | 0},${106 * l | 0})`; g.fillRect(k * 64 + 2, y + 24, 60, 100); g.fillStyle = `rgb(${46 * l | 0},${62 * l | 0},${80 * l | 0})`; g.fillRect(k * 64 + 2, y + 6, 60, 16); }
  if (!night) { g.fillStyle = '#8d9aa6'; for (let f = 0; f < 4; f++) g.fillRect(0, f * 128, 384, 4); g.fillStyle = '#5d6d7e'; for (let k = 0; k < 6; k++) g.fillRect(k * 64 - 1, 0, 3, 512); }
});
/** 4.6 m by 13.6 m of the pale wall: a window a floor, its sill and its shade */
const wall = (THREE, night) => sheet(THREE, 192, 512, g => {
  const r = dice(night ? 41 : 37); g.fillStyle = night ? '#000' : '#cfc9ba'; g.fillRect(0, 0, 192, 512);
  if (!night) for (let i = 0; i < 260; i++) { g.fillStyle = r() < 0.5 ? 'rgba(150,140,120,0.07)' : 'rgba(255,255,255,0.08)'; g.fillRect(r() * 192, r() * 512, 20 * r() + 4, 34 * r() + 6); }
  for (let f = 0; f < 4; f++) { const y = f * 128 + 34; if (night) { if (r() < 0.2) { g.fillStyle = 'rgba(255,226,176,0.7)'; g.fillRect(44, y, 104, 66); } continue; } g.fillStyle = '#b3ac9b'; g.fillRect(0, f * 128, 192, 3); g.fillStyle = '#e2ddcf'; g.fillRect(38, y - 6, 116, 78); g.fillStyle = '#2c3a4b'; g.fillRect(44, y, 104, 66); g.fillStyle = '#54677b'; g.fillRect(44, y, 104, 20); g.fillStyle = '#a9b2b8'; g.fillRect(94, y, 4, 66); }
});
/** walls round a ring, in belts of some 17 m so that the light on them can change; every side by its own pictures, w metres wide, 13.6 high */
function rise(THREE, ring, sides, y0, y1, mats) {
  const by = {}, n = ring.length; let area = 0; for (let i = 0; i < n; i++) { const [a, b] = [ring[i], ring[(i + 1) % n]]; area += a[0] * b[1] - b[0] * a[1]; }
  for (let i = 0, run = 0; i < n; i++) {
    const s = sides[i] || 'w', o = by[s] = by[s] || { p: [], u: [], ix: [] }, [w] = mats[s]; let a = ring[i], b = ring[(i + 1) % n]; const L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (s !== 'g') run = 0; if (area > 0) [a, b] = [b, a];
    const m = Math.max(1, Math.round((y1 - y0) / 17)), c = Math.max(1, Math.round(L / 13)), v = o.p.length / 3, wide = s === 'g' ? 1 : Math.max(1, Math.round(L / w)) * w / L;
    for (let k = 0; k <= m; k++) for (let q = 0; q <= c; q++) { const y = y0 + (y1 - y0) * k / m, t = q / c; o.p.push(a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t); o.u.push((run + (area > 0 ? 1 - t : t) * L * wide) / w * (area > 0 ? -1 : 1), (y - y0) / 13.6); }
    for (let k = 0; k < m; k++) for (let q = 0; q < c; q++) { const e = v + k * (c + 1) + q; o.ix.push(e, e + 1, e + c + 2, e, e + c + 2, e + c + 1); } if (s === 'g') run += L;
  }
  return Object.entries(by).map(([s, o]) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(o.p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(o.u, 2)); g.setIndex(o.ix); g.computeVertexNormals(); return new THREE.Mesh(g, mats[s][1]); });
}
function lid(THREE, ring, y, mat) { const g = new THREE.ShapeGeometry(new THREE.Shape(ring.map(([x, z]) => new THREE.Vector2(x, -z)))); g.rotateX(-Math.PI / 2); g.translate(0, y, 0); return new THREE.Mesh(g, mat); }
const grown = (ring, by) => { const c = ring.reduce((a, q) => [a[0] + q[0] / ring.length, a[1] + q[1] / ring.length], [0, 0]); return ring.map(([x, z]) => { const l = Math.hypot(x - c[0], z - c[1]); return [x + (x - c[0]) / l * by, z + (z - c[1]) / l * by]; }); };

/** one mesh for each material: a house seen from everywhere costs few draws */
function together(THREE, o) {
  const by = new Map(), out = new THREE.Group(); for (const m of o.children) { let q = by.get(m.material); if (!q) by.set(m.material, q = { p: [], n: [], u: [], i: [] }); const g = m.geometry, v = q.p.length / 3; q.p.push(...g.attributes.position.array); q.n.push(...g.attributes.normal.array); q.u.push(...g.attributes.uv.array); if (g.index) for (const k of g.index.array) q.i.push(k + v); else for (let k = 0; k < g.attributes.position.count; k++) q.i.push(k + v); }
  for (const [m, q] of by) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(q.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(q.n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(q.u, 2)); g.setIndex(q.i); out.add(new THREE.Mesh(g, m)); } return out;
}

export default {
  id: 'daeha', name: 'Toà nhà Daeha', at: [-247, 565], reach: 1500, ring: [-226.5, 541.5, -211, 597, -226, 604, -265, 602, -276, 562, -274.5, 550, -259, 544.5, -238, 540.5],
  make({ THREE }) {
    const S = q => new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, ...q }), lit = m => ({ emissive: '#ffffff', emissiveMap: m, emissiveIntensity: 0.5 }), M = { g: [9, S({ map: pane(THREE), ...lit(pane(THREE, true)) })], w: [4.6, S({ map: wall(THREE), ...lit(wall(THREE, true)) })], '.': [4.6, S({ color: '#c6c0b1' })] }, pale = S({ color: '#d3cdbe' }), roof = S({ color: '#9d9a92' }), tile = S({ color: '#6f6a66' }), o = new THREE.Group(), top = G0 + H;
    o.add(...rise(THREE, RING, SIDES, G0 + 4, top, M), ...rise(THREE, RING, '.'.repeat(20), G0, G0 + 4, M));
    const eave = grown(RING, 1.7); o.add(...rise(THREE, eave, '.'.repeat(20), top, top + 1.5, { '.': [4.6, pale] }), lid(THREE, eave, top + 1.5, roof), lid(THREE, eave, top, pale));
    for (const [x, z] of [[-236.5, 563.5], [-257.0, 566.5]]) {                         // the pavilions: four walls, a low hipped roof
      const a = -0.2, c = Math.cos(a), s = Math.sin(a), at = (u, v) => [x + u * c - v * s, z + u * s + v * c], q = [at(-5, -4), at(5, -4), at(5, 4), at(-5, 4)], y = top + 1.5; o.add(...rise(THREE, q, '....', y, y + 3.4, { '.': [4.6, pale] }));
      const e = [at(-6, -5), at(6, -5), at(6, 5), at(-6, 5)], r = [at(-2, 0), at(2, 0)], g = new THREE.BufferGeometry(), P = [...e.map(([X, Z]) => [X, y + 3.4, Z]), ...r.map(([X, Z]) => [X, y + 5.6, Z])], T = [[0, 1, 5], [0, 5, 4], [1, 2, 5], [2, 3, 4], [2, 4, 5], [3, 0, 4]]; g.setAttribute('position', new THREE.Float32BufferAttribute(T.flat().flatMap(i => P[i]), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Array(T.length * 6).fill(0), 2)); g.computeVertexNormals(); o.add(new THREE.Mesh(g, tile), lid(THREE, e, y + 3.4, pale));
    }
    // the low house at its foot: shop fronts of dark glass under a pale wall
    const low = { w: [4.6, M.w[1]], g: [9, M.g[1]] }; o.add(...rise(THREE, LOW, 'gggggggw', G0, G0 + 4.6, low), ...rise(THREE, LOW, '........', G0 + 4.6, G0 + 7.2, { '.': [4.6, pale] }), lid(THREE, LOW, G0 + 7.2, roof));
    return together(THREE, o);
  },
};
