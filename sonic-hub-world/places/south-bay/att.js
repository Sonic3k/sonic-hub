/* The two dark towers at Imperial Highway and Nash Street, El Segundo — the campus he went to work at from 3/2019 to the end
   of 2022 — as a site of the South Bay world: their glass in its grid, their feet, and the ground before them as it was on
   the date shown. The tiles hold the two blocks (OpenStreetMap ways 233388657 and 233388656); this clothes them, a hand's
   breadth proud of their walls, so that what stops a walker and what shows from afar stay the tiles' own.

   SEEN from the street (Street View through his own Chrome, looked at and measured on 26/12/2026: the shop's evidence
   SEEN-years-2019-2022.md, part B), by date (att.json `stages`):
     · to the spring of 2020: a building site. 3/2019: fence panels with pale printed screens along Imperial, black mesh along
       Nash, a black square board on two posts at the corner; 5/2019: heaps of earth and a low steel frame between the
       towers; 10/2019: the frame sheathed in blue, a lift; the towers' feet pale concrete.
     · from 11/2020 on: finished. The feet dark blue-grey, a clipped hedge and slim young trees with round-headed lamps along
       both streets, a blue slab with the campus's name at the corner, a white hall between the towers behind a row of round
       trees (4–5 m high in 2/2021, 5–6 m and touching in 2022) with grasses and agaves under them.
   GUESSED: when between 10/2019 and 11/2020 the site was finished (drawn from 6/2020); how deep the white hall is and what
   its walls are; the lifts', the heaps' and the single plants' places. The names are plain letters; no logo is drawn. In
   2015 the ground between the towers was a plaza with three flagpoles (the years' layers: layers.js). */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { Acc } from '../../engine/world/sitekit.js';
import { plantMaterial, treeAt, shrubAt, hedgeBox, palmAt, mergePlants } from '../../engine/plants.js';
import A from './att.json';
import { buildAttWalk } from './att-walk.js';

const C = c => new THREE.Color(c), WHITE = C('#f3f2ee');

/** eight panes by eight of dark blue-grey glass in their black frames, no two of one shade · 14.6 m each way (the windows with a light on behind them after dark: imperial.js) */
const PANES = 8, PANE = 1.826;
const glassTex = () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(71), s = w / PANES; g.fillStyle = '#15181c'; g.fillRect(0, 0, w, h);
  for (let r = 0; r < PANES; r++) for (let c = 0; c < PANES; c++) {
    const t = R(), v = 0.95 + R() * 0.1; R();
    const base = t < 0.02 ? [142, 147, 152] : t < 0.035 ? [70, 76, 84] : [104, 111, 121], G = g.createLinearGradient(0, r * s, 0, (r + 1) * s);
    G.addColorStop(0, `rgb(${base.map(k => Math.min(255, k * v * 1.08) | 0)})`); G.addColorStop(1, `rgb(${base.map(k => k * v * 0.9 | 0)})`); g.fillStyle = G; g.fillRect(c * s + 3, r * s + 3, s - 6, s - 6);
  }
}, { aniso: 8 });
/** plain letters on a colour (or on none), one line under another, the first the largest */
const wordsTex = (lines, ink, ground) => canvasTex(512, 512, (g, w, h) => {
  if (ground) { g.fillStyle = ground; g.fillRect(0, 0, w, h); } else g.clearRect(0, 0, w, h);
  g.fillStyle = ink; g.textAlign = 'center'; g.textBaseline = 'middle';
  lines.forEach(([txt, y, size]) => { g.font = `600 ${size * h}px "Be Vietnam Pro", Arial, sans-serif`; const m = g.measureText(txt).width; g.save(); g.translate(w / 2, y * h); g.scale(Math.min(1, w * 0.86 / m), 1); g.fillText(txt, 0, 0); g.restore(); });
}, { repeat: false });

/** the ground floors' glass in its frames (`lit`: what shows through it after dark: a hall, its ceiling's lamps, its floor) · 7.3 by 4.5 m, laid by the world's own metres */
const bayTex = lit => { const t = canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = lit ? '#000000' : '#ffffff'; g.fillRect(0, 0, w, h);
  if (lit) {
    const R = rng(19), wall = g.createLinearGradient(0, h * 0.14, 0, h * 0.8); wall.addColorStop(0, '#d8b988'); wall.addColorStop(1, '#7d6340'); g.fillStyle = '#4c3e2b'; g.fillRect(0, 0, w, h * 0.14); g.fillStyle = wall; g.fillRect(0, h * 0.14, w, h * 0.66); g.fillStyle = '#33271a'; g.fillRect(0, h * 0.8, w, h * 0.2);
    for (let k = 0; k < 5; k++) { const x = (k + 0.5) / 5 * w; g.fillStyle = '#fff2d6'; g.fillRect(x - 9, h * 0.05, 18, 5); const b = g.createRadialGradient(x, h * 0.2, 0, x, h * 0.2, 34); b.addColorStop(0, 'rgba(255,236,200,0.75)'); b.addColorStop(1, 'rgba(255,236,200,0)'); g.fillStyle = b; g.fillRect(x - 34, h * 0.14, 68, 60); g.fillStyle = 'rgba(255,226,178,0.28)'; g.fillRect(x - 6, h * 0.81, 12, h * 0.17); }
    for (let k = 0; k < 3; k++) { g.fillStyle = 'rgba(40,30,20,0.55)'; const x = R() * w; g.fillRect(x, h * (0.56 + R() * 0.08), 26 + R() * 34, h * 0.22); }
  }
  g.fillStyle = lit ? '#000000' : '#2b3036'; for (let k = 0; k < 5; k++) g.fillRect(k / 5 * w, 0, 3, h); g.fillRect(0, h * (1 - 2.7 / 4.5), w, 3); g.fillRect(0, h - 5, w, 5);
}, { aniso: 8 }); t.repeat.set(1 / 7.3, 1 / 4.5); return t; };

export function buildAtt({ scene }) {
  const glassM = new THREE.MeshStandardMaterial({ map: glassTex(), roughness: 0.2, metalness: 0.62, envMapIntensity: 1.25 }),
    footM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85 }), plainM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.75 }),
    darkM = new THREE.MeshStandardMaterial({ color: '#56616c', roughness: 0.1, metalness: 1, map: bayTex(false), emissive: '#ffffff', emissiveMap: bayTex(true), emissiveIntensity: 0 }), lampM = new THREE.MeshStandardMaterial({ color: '#f4f2ea', emissive: '#ffe2b0', emissiveIntensity: 0, roughness: 0.6 });
  /* (a stage's meshes hang in a group of their own inside one more: the world shows and hides a site's near parts by their outer object — app.js `fine` — and the date by the inner) */
  let named = null;
  const parts = {}, stage = (id, far) => { const k = id + (far ? ' far' : ''); if (!parts[k]) { const o = new THREE.Group(), g = new THREE.Group(); o.name = (far ? 'att towers ' : 'att fine ') + id; o.add(g); scene.add(o); parts[k] = { id, g }; } return parts[k].g; };
  const put = (m, name, cast = true, at = scene) => { m.name = name; m.castShadow = cast; m.receiveShadow = true; m.matrixAutoUpdate = false; at.add(m); return m; };

  /* ── the towers, always there: glass, a pale cap, the feet (their colour the date's) ── */
  const glass = Acc(1), foot = Acc(3), cap = Acc(3), bays = Acc(1);
  for (const T of A.towers) {
    const e = 0.12, x0 = T.x0 - e, x1 = T.x1 + e, z0 = T.z0 - e, z1 = T.z1 + e, y0 = A.glassFrom, y1 = T.h - A.cap, S = PANE * PANES, k = C('#ffffff');
    const face = (a, b, L) => { const n = Math.round(L / PANE) / PANES; glass.quad([a[0], y0, a[1]], [b[0], y0, b[1]], [b[0], y1, b[1]], [a[0], y1, a[1]], k, [0, 0, n, 0, n, (y1 - y0) / S, 0, (y1 - y0) / S]); };
    face([x1, z0], [x0, z0], x1 - x0); face([x0, z1], [x1, z1], x1 - x0); face([x0, z0], [x0, z1], z1 - z0); face([x1, z1], [x1, z0], z1 - z0);
    cap.box(x0 - 0.08, y1, z0 - 0.08, x1 + 0.08, T.h + 0.1, z1 + 0.08, C('#8d9091'), 'y');
    const f = 0.3; foot.box(x0 - f, A.fasciaFrom, z0 - f, x1 + f, y0, z1 + f, WHITE); bays.box(x0, 0, z0, x1, A.fasciaFrom, z1, k, 'yY');
    /* the piers between the bays, on every side */
    for (const [ax, L, at] of [['x', x1 - x0, s => [x0 + s, z0 - f, x0 + s + A.pier, z0]], ['x', x1 - x0, s => [x0 + s, z1, x0 + s + A.pier, z1 + f]], ['z', z1 - z0, s => [x0 - f, z0 + s, x0, z0 + s + A.pier]], ['z', z1 - z0, s => [x1, z0 + s, x1 + f, z0 + s + A.pier]]]) {
      const n = Math.max(2, Math.round((L - A.pier) / A.bay)), step = (L - A.pier) / n; for (let i = 0; i <= n; i++) { const [a, b, c, d] = at(i * step); foot.box(a, 0, b, c, A.fasciaFrom, d, WHITE, 'yY'); }
    }
  }
  put(glass.mesh(glassM, 'att towers glass', false), 'att towers glass', false); put(cap.mesh(plainM, 'x'), 'att towers cap', false); put(foot.mesh(footM, 'x'), 'att towers feet', false); put(bays.mesh(darkM, 'x', false), 'att towers bays', false);
  const sheet = (tex, w, h, x, y, z, ry, name, o = {}) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6, transparent: !!o.clear, alphaTest: o.clear ? 0.4 : 0, side: THREE.FrontSide })); m.position.set(x, y, z); m.rotation.y = ry; m.updateMatrix(); return put(m, name, false, o.at || scene); };

  /* ── the walk between them and the parking structure: on every date ── */
  const walk = buildAttWalk({ put, glassM: darkM }); scene.add(walk.night);

  /* ── what stands there on some dates: a group for each stage ── */
  const P = A.stages, plants = plantMaterial();
  {
    const G = Acc(2), F = P.site.fence, pale = ['#cbc6bc', '#b7b1a6', '#a8a298', '#c3beb4'].map(C);
    let i = 0; for (let x = F.x0; x < F.x1 - 0.1; x += 3.05, i++) { const b = Math.min(F.x1, x + 3.0); G.box(x, 0.12, F.z - 0.03, b, F.h, F.z + 0.03, pale[(i * 7 + (i >> 1)) % 4]); G.box(x - 0.03, 0, F.z - 0.05, x + 0.03, F.h + 0.08, F.z + 0.05, C('#8f9496')); }
    for (let z = F.z + 0.6; z < F.zEnd - 0.1; z += 3.05) { G.box(F.xNash - 0.02, 0.1, z, F.xNash + 0.02, 1.85, Math.min(F.zEnd, z + 3.0), C('#24272a')); G.box(F.xNash - 0.04, 0, z - 0.03, F.xNash + 0.04, 1.95, z + 0.03, C('#8f9496')); }
    const [bx, bz] = P.site.board; for (const s of [-0.9, 0.9]) G.box(bx + s - 0.06, 0, bz - 0.06, bx + s + 0.06, 1.8, bz + 0.06, C('#5a4a3a')); G.box(bx - 1.25, 1.7, bz - 0.08, bx + 1.25, 4.2, bz + 0.08, C('#1b1d20'));
    for (const [x, z, a, r] of P.site.lifts) {                                        // a boom lift: its body on four wheels, the arm up, the basket
      const O = C('#d4532b'), K = C('#2a2c2e'), c = Math.cos(a), s = Math.sin(a); G.box(x - 1.3, 0.45, z - 0.9, x + 1.3, 1.5, z + 0.9, O); for (const [u, v] of [[-1, -0.95], [1, -0.95], [-1, 0.95], [1, 0.95]]) G.box(x + u - 0.4, 0, z + v - 0.15, x + u + 0.4, 0.8, z + v + 0.15, K);
      G.bar([x, 1.5, z], [x - c * r * 0.4, 4.2, z - s * r * 0.4], 0.32, O); G.bar([x - c * r * 0.4, 4.2, z - s * r * 0.4], [x + c * r, 9.4, z + s * r], 0.24, O); G.box(x + c * r - 0.7, 9.3, z + s * r - 0.5, x + c * r + 0.7, 10.3, z + s * r + 0.5, C('#e8e6e0'));
    }
    put(G.mesh(plainM, 'x'), 'att fine site fence', true, stage('site'));
    const H = A.hall, frame = Acc(2), blue = Acc(2), ST = C('#3d434a');
    for (let x = H.x0; x <= H.x1 + 0.1; x += (H.x1 - H.x0) / 5) for (const z of [H.z0, (H.z0 + H.z1) / 2, H.z1]) frame.box(x - 0.16, 0, z - 0.16, x + 0.16, H.h - 0.5, z + 0.16, ST);
    for (const z of [H.z0, (H.z0 + H.z1) / 2, H.z1]) frame.box(H.x0 - 0.2, H.h - 0.75, z - 0.14, H.x1 + 0.2, H.h - 0.3, z + 0.14, ST); for (let x = H.x0; x <= H.x1 + 0.1; x += (H.x1 - H.x0) / 5) frame.box(x - 0.12, H.h - 0.7, H.z0, x + 0.12, H.h - 0.35, H.z1, ST);
    put(frame.mesh(plainM, 'x'), 'att fine frame', true, stage('frame'));
    blue.box(H.x0, 0.3, H.z0, H.x1, H.h - 0.2, H.z1, C('#2f74b5'), 'y'); for (let x = H.x0; x <= H.x1 + 0.1; x += (H.x1 - H.x0) / 9) blue.box(x - 0.06, 0.3, H.z0 - 0.04, x + 0.06, H.h - 0.2, H.z0, C('#dfe6ec')); blue.box(H.x0 - 0.1, H.h - 0.2, H.z0 - 0.1, H.x1 + 0.1, H.h, H.z1 + 0.1, C('#d9dcdd'));
    put(blue.mesh(plainM, 'x'), 'att fine sheathing', true, stage('sheathed'));
  }
  {
    const G = Acc(2), H = A.hall, D = P.done, walls = Acc(2);
    walls.box(H.x0 - 0.8, H.h - 2.2, H.z0 - 0.8, H.x1 + 0.8, H.h, H.z1 + 0.4, C('#f1f0ec')); walls.box(H.x0, 0, H.z0 + 1.2, H.x1, H.h - 2.2, H.z1, C('#39434c'), 'yY'); for (let x = H.x0 + 0.6; x < H.x1; x += 4.3) walls.box(x - 0.14, 0, H.z0 - 0.3, x + 0.14, H.h - 2.2, H.z0, C('#f1f0ec'), 'yY');
    const done = stage('done'); put(walls.mesh(plainM, 'x'), 'att fine hall', true, done);
    const S = D.slab, a = S.a * Math.PI / 180; { const g = new THREE.BoxGeometry(S.w, S.h, 0.5), m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: '#2f5f86', roughness: 0.5 })); m.position.set(S.x, S.h / 2, S.z); m.rotation.y = a; m.updateMatrix(); put(m, 'att fine slab', true, done); }
    sheet(wordsTex([[S.words[0], 0.17, 0.2], [S.words[1], 0.36, 0.13]], '#eef2f5', '#2f5f86'), S.w - 0.1, S.h - 0.1, S.x + Math.sin(a) * 0.27, S.h / 2, S.z + Math.cos(a) * 0.27, a, 'att fine slab words', { at: done });
    sheet(wordsTex([[S.words[0], 0.5, 0.8]], '#3a4650', null), 9, 3.2, H.x0 + 33, H.h - 1.1, H.z0 - 0.84, Math.PI, 'att fine hall words', { clear: true, at: done });
    { const T = A.towers[1]; named = sheet(wordsTex([['AT&T', 0.5, 0.62]], '#eef2f5', null), 13, 5.4, T.x1 - 7.6, T.h - 4.2, T.z0 - 0.18, Math.PI, 'att towers name', { clear: true, at: stage('named', true) }).material; named.emissiveMap = named.map; named.emissive.set('#46c6ff'); named.emissiveIntensity = 0; }
    for (const [x, z] of D.lamps) { G.post(x, z, 0.07, 0.05, 0, 4.0, C('#3a3f43'), 8); }
    for (const [x, z] of D.racks) for (let k = 0; k < 5; k++) { const q = z + k * 0.75; for (const u of [-0.35, 0.35]) G.box(x + u - 0.025, 0, q - 0.025, x + u + 0.025, 0.85, q + 0.025, C('#c8332b')); G.box(x - 0.375, 0.8, q - 0.025, x + 0.375, 0.85, q + 0.025, C('#c8332b')); }
    { const [x, z] = D.panel, B = ['#e2873a', '#2f74b5', '#efe7d2', '#3b8f7a', '#d9493a'].map(C); for (let k = 0; k < 5; k++) G.box(x - 0.06, 0.5 + k * 0.62, z - 1.3, x + 0.06, 0.5 + (k + 1) * 0.62, z + 1.3, B[k]); }   // (a picture panel by the corner of the tower's foot: only its colours in bands)
    put(G.mesh(plainM, 'x'), 'att fine furniture', true, done);
    const L = Acc(1); for (const [x, z] of D.lamps) L.box(x - 0.3, 4.0, z - 0.3, x + 0.3, 4.16, z + 0.3, WHITE); put(L.mesh(lampM, 'x', false), 'att fine lamps', false, done);
    /* the planting: hedges and slim trees along both streets; before the hall a row of round trees over grasses */
    const pl = [], grass = (x, z, k) => pl.push(shrubAt({ r: 0.42 + (k % 4) * 0.07, seed: 500 + k, at: [x, 0.05, z], tint: ['#7f9148', '#93a057', '#6f8a4a', '#a88a4a', '#c2703a'][k % 5], cards: 18 }));
    for (const [x0, z0, x1, z1] of D.hedges) pl.push(hedgeBox({ x0, y0: 0.05, z0, x1, y1: 0.8, z1, seed: 21 + (x0 | 0) % 7 }));
    D.slim.forEach(([x, z], k) => pl.push(treeAt('upright', { h: 4.6 + (k % 3) * 0.5, r: 0.95, seed: 610 + k, at: [x, 0.05, z] })));
    for (let k = 0, x = D.row.x1; x > D.row.x0; x -= 1.7, k++) { grass(x, D.row.z - 1.9, k); if (k % 2) grass(x + 0.6, D.row.z + 1.6, k + 3); }
    D.palms.forEach(([x, z, h], k) => pl.push(palmAt({ h, seed: 640 + k, at: [x, 0.05, z] })));
    const bed = (list, name, at) => put(new THREE.Mesh(mergePlants(list), plants), name, true, at);
    bed(pl, 'att trees planting', done);
    const row = (h, r, s) => { const l = []; for (let k = 0, x = D.row.x1; x >= D.row.x0; x -= D.row.every, k++) l.push(treeAt('round', { h: h * (0.94 + (k * 5 % 4) * 0.04), r: r * (0.95 + (k * 3 % 4) * 0.04), seed: s + k, at: [x, 0.05, D.row.z], tint: '#6f8c4a' })); return l; };
    bed(row(4.4, 1.75, 660), 'att trees row young', stage('young')); bed(row(5.7, 2.45, 680), 'att trees row grown', stage('grown'));
  }

  let shown = null;                                                                // (null, not '': a day on which none of them stands must put them all away the first time too)
  return {
    setWhen(d) {
      const day = String(d).slice(0, 10), in_ = (a, b) => day >= a && day <= b, on = {
        site: in_(P.site.from, P.site.to), frame: in_(P.site.from, P.site.sheathedFrom), sheathed: day > P.site.sheathedFrom && day <= P.site.to,
        done: day > P.site.to, named: day > P.site.to, young: day > P.site.to && day < P.done.grown, grown: day >= P.done.grown };
      const key = Object.entries(on).filter(q => q[1]).map(q => q[0]).join(' '); if (key === shown) return; shown = key;
      for (const { id, g } of Object.values(parts)) g.visible = !!on[id];
      footM.color.set(on.done ? P.done.foot : P.site.foot);
    },
    setHour(id) { const n = id === 'toi'; named.emissiveIntensity = n ? 2.2 : 0; lampM.emissiveIntensity = n ? 1.8 : 0; darkM.emissiveIntensity = n ? 0.4 : 0; walk.setHour(id); },
    /** for the checks: what of the ground before the towers is shown */
    shown: () => [...new Set(Object.values(parts).filter(p => p.g.visible).map(p => p.id))].join(' '), towers: A.towers,
  };
}
