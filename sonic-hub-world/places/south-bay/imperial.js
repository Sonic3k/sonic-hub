/* The towers along Imperial Highway, El Segundo, as they stand from the I-105 and from the ramp down to Nash Street: the campus he worked at, 2019–2022, by day and after dark. A site of the South Bay world.
   The tiles hold the blocks (OpenStreetMap); att.js has clothed the two western ones. This adds what his pictures of 29/12/2022 from the freeway show (imperial.json): the eastern tower's bands of glass and
   the pale lines round its floors, the names on the roofs' edges in plain letters, the windows with a light on behind them — row by row as many as were lit that evening — and the red lamps on the corners. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { Acc } from '../../engine/world/sitekit.js';
import I from './imperial.json';

const C = c => new THREE.Color(c), chance = (a, b, c) => { const s = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return s - Math.floor(s); };
/** which way a wall from a to b looks (the outline runs with the building on its left hand or its right: `turn`): the letter of the nearest of the four, and its unit normal */
const looks = (a, b, turn) => { const dx = b[0] - a[0], dz = b[1] - a[1], L = Math.hypot(dx, dz), n = [dz / L * turn, -dx / L * turn]; return { L, u: [dx / L, dz / L], n, side: Math.abs(n[0]) > Math.abs(n[1]) ? (n[0] > 0 ? 'E' : 'W') : (n[1] > 0 ? 'S' : 'N') }; };
const area = p => p.reduce((s, q, i) => { const r = p[(i + 1) % p.length]; return s + q[0] * r[1] - r[0] * q[1]; }, 0);
const words = (text, w, h) => canvasTex(1024, Math.round(1024 * h / w), (g, W, H) => { g.clearRect(0, 0, W, H); g.fillStyle = '#ffffff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 ${H * 0.94}px "Be Vietnam Pro", Arial, sans-serif`; const m = g.measureText(text).width; g.save(); g.translate(W / 2, H * 0.53); g.scale(W * 0.97 / m, 1); g.fillText(text, 0, 0); g.restore(); }, { repeat: false, aniso: 8 });
/* What one sees of a lit office through a pane from below, eight of them side by side, light on black (it is added to the glass): 0–4 a room with its ceiling's lamps on, brown under them, desks and people's things dark
   against it; 5 blinds half down; 6 one lamp left on somewhere at the back; 7 only the light of the corridor */
const KINDS = 8, roomTex = () => canvasTex(1024, 128, (g, w, h) => { const G = rng(33), s = w / KINDS; g.fillStyle = '#000'; g.fillRect(0, 0, w, h); for (let i = 0; i < KINDS; i++) { const x = i * s; g.save(); g.beginPath(); g.rect(x + 3, 2, s - 6, h - 4); g.clip();
  if (i < 6) { const q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, i === 5 ? '#6b5228' : '#8a6a33'); q.addColorStop(0.45, i === 3 ? '#5c4520' : '#7a5c2b'); q.addColorStop(1, '#2c2110'); g.fillStyle = q; g.fillRect(x, 0, s, h);
    for (let k = 0; k < 2 + i % 3; k++) { const a = x + s * (0.12 + 0.76 * G()), b = h * (0.10 + 0.24 * G()), r = s * (0.16 + 0.14 * G()), t = g.createRadialGradient(a, b, 1, a, b, r); t.addColorStop(0, '#fff0b8'); t.addColorStop(0.45, '#e9c06a'); t.addColorStop(1, 'rgba(160,120,50,0)'); g.save(); g.translate(a, b); g.scale(1.5, 0.5); g.translate(-a, -b); g.fillStyle = t; g.fillRect(a - r, b - r, 2 * r, 2 * r); g.restore(); }
    if (i === 2 || i === 4) { g.fillStyle = '#d9b468'; g.fillRect(x + s * (i === 2 ? 0.66 : 0.08), h * 0.16, s * 0.24, h * 0.8); }
    g.fillStyle = '#0c0904'; for (let k = 0; k < 3; k++) { const a = x + s * G(), l = s * (0.12 + 0.2 * G()); g.fillRect(a, h * (0.62 + 0.22 * G()), l, h * 0.4); } if (i === 5) { g.fillStyle = 'rgba(10,8,4,0.55)'; for (let y = 0; y < h * 0.6; y += 6) g.fillRect(x, y, s, 3); } }
  else { const a = x + s * 0.5, b = h * (i === 6 ? 0.3 : 0.5), r = s * (i === 6 ? 0.2 : 0.45), t = g.createRadialGradient(a, b, 1, a, b, r); t.addColorStop(0, i === 6 ? '#ffe9b0' : '#33260f'); t.addColorStop(0.5, i === 6 ? '#c08a3c' : '#1a1307'); t.addColorStop(1, 'rgba(0,0,0,0)'); g.save(); g.translate(a, b); g.scale(1.6, i === 6 ? 0.45 : 1); g.translate(-a, -b); g.fillStyle = t; g.fillRect(a - r, b - r, 2 * r, 2 * r); g.restore(); }
  g.fillStyle = '#000'; if (i < 5) g.fillRect(x + s * 0.485, 0, s * 0.03, h); g.restore(); } }, { repeat: false, aniso: 8 });

/* one floor of the eastern tower's glass, four panes across: the slab's dark band below, the window's band over it, both of one blue mirror glass, a thin joint between one pane and the next */
const PANES = 4, bandTex = () => canvasTex(256, 256, (g, w, h) => { const G = rng(12); g.fillStyle = '#3b4d63'; g.fillRect(0, 0, w, h); g.fillStyle = '#4a607a'; g.fillRect(0, 0, w, h / 2); for (let i = 0; i < PANES; i++) { g.fillStyle = `rgba(${G() < 0.5 ? '14,20,30' : '140,165,195'},${(0.05 + G() * 0.10).toFixed(2)})`; g.fillRect(i * w / PANES, 0, w / PANES, h / 2); g.fillStyle = '#222d3a'; g.fillRect(i * w / PANES - 1, 0, 2, h); } });

/* a wall of the white building: big panels with fine joints, two to a floor's height */
const wallTex = () => canvasTex(256, 256, (g, w, h) => { const G = rng(21); for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { const v = 246 + 9 * G() | 0; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(i * w / 2, j * h / 2, w / 2, h / 2); } g.fillStyle = 'rgba(120,116,110,0.55)'; for (const k of [0, 0.5]) { g.fillRect(k * w, 0, 1.6, h); g.fillRect(0, k * h, w, 1.6); } });
/* a band of windows: grey-blue panes with thin uprights, a darker one now and then */
const ribbonTex = () => canvasTex(512, 64, (g, w, h) => { const G = rng(22), n = 8; for (let i = 0; i < n; i++) { const v = 0.82 + 0.3 * G(), q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, `rgb(${70 * v | 0},${86 * v | 0},${98 * v | 0})`); q.addColorStop(1, `rgb(${104 * v | 0},${122 * v | 0},${133 * v | 0})`); g.fillStyle = q; g.fillRect(i * w / n, 0, w / n, h); g.fillStyle = '#d4d0c8'; g.fillRect(i * w / n, 0, 2.5, h); } });
/** the white building with the paper's name, 2300 E Imperial Hwy (imperial.json `paper`): it stands in every year, its names from `from` on. → { body, names, lit(acc, …) } */
function paper(P, lit, WARM) {
  const wall = Acc(6), glass = Acc(1), W = C('#e6e1d7'), G_ = C('#ffffff'), DARK = C('#4b5157'), R = P.rows, up = (a, b, y0, y1, o, acc, k, [u0, u1, v1] = []) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = [-(b[1] - a[1]) / L * o, (b[0] - a[0]) / L * o]; acc.quad([a[0] + n[0], y0, a[1] + n[1]], [b[0] + n[0], y0, b[1] + n[1]], [b[0] + n[0], y1, b[1] + n[1]], [a[0] + n[0], y1, a[1] + n[1]], k, v1 === undefined ? undefined : [u0, 0, u1, 0, u1, v1, u0, v1]); };   // (a wall from a to b, left to right as one sees it from outside; o: how far out)
  const bands = (a, b, n0, n1, m0 = 0.9, m1 = 0.9) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], p = [a[0] + u[0] * m0, a[1] + u[1] * m0], q = [b[0] - u[0] * m1, b[1] - u[1] * m1], l = L - m0 - m1; for (let k = n0; k < n1; k++) { const y = R.first + k * R.floor; up(p, q, y - R.h / 2, y + R.h / 2, 0.04, glass, G_, [0, l / 12.8, 1]); up(p, q, y + R.h / 2 - 0.02, y + R.h / 2 + 0.16, 0.05, wall, DARK);
    for (let s = 0; s + 3.2 <= l;) { const room = 1 + Math.floor(chance(p[0] + s, k, p[1]) * 3), on = chance(k * 3.7 + p[1], s, p[0]) < P.lit, col = WARM[Math.floor(chance(s, k, p[0]) * 4)], q0 = 0.8 + chance(k, s + 1, p[1]) * 0.6; for (let j = 0; j < room && s + 1.6 <= l; j++, s += 1.6) if (on) { const kind = Math.floor(chance(s + 0.3, k, p[0] + 2) * 6), i0 = [p[0] + u[0] * (s + 0.05), p[1] + u[1] * (s + 0.05)], i1 = [p[0] + u[0] * (s + 1.55), p[1] + u[1] * (s + 1.55)]; up(i0, i1, y - R.h / 2 + 0.05, y + R.h / 2 - 0.05, 0.07, lit, col.clone().multiplyScalar(q0), [(kind + 0.02) / KINDS, (kind + 0.98) / KINDS, 1]); } } } };
  const [cx0, cz0, cx1, cz1, ch] = P.core, [nx0, nz0, nx1, nz1, nh] = P.north, [sx0, sz0, sx1, sz1, sh] = P.south, B = P.bay, top = P.low.y, foot = (a, b) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.round(L / 6)), at = t => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; for (let i = 0; i < n; i++) up(at((i + 0.09) / n), at((i + 0.91) / n), 0.3, 4.3, 0.04, glass, C('#8d959b'), [0, 0.4, 1]); };
  // the middle: a plain slab, higher than the rest
  wall.box(cx0, 0, cz0, cx1, ch, cz1, W, 'y'); wall.box(cx0 + 0.3, ch, cz0 + 0.3, cx1 - 0.3, ch + 0.02, cz1 - 0.3, C('#a8a49b'), 'xXyzZ');
  // the south part, and the north part up to the floor the round bay stands on
  wall.box(sx0, 0, sz0, sx1, sh, sz1, W, 'yz'); wall.box(nx0, 0, nz0, nx1, B.y0, nz1, W, 'yZ');
  // its top floor, lower on both sides of the bay
  const lows = P.low.x, tops = [[nx0, lows[0][0], nh], [lows[0][0], lows[0][1], top], [lows[1][0], lows[1][1], top], [lows[1][1], nx1, nh]]; for (const [x0, x1, y] of tops) wall.box(x0, B.y0, nz0, x1, y, nz1, W, 'yZ');
  for (const [a, b] of [[[nx1, nz0], [nx0, nz0]], [[sx0, sz1], [sx1, sz1]]]) { bands(a, b, 0, a[1] === nz0 ? 5 : 6); foot(a, b); }
  bands([lows[0][0] + 7, nz0], [nx0, nz0], 5, 6, 0.3); bands([nx1, nz0], [lows[1][1] - 6, nz0], 5, 6, 0.9, 0.3);
  for (const [a, b] of [[[nx0, nz0], [nx0, nz1]], [[sx0, sz0], [sx0, sz1]], [[nx1, nz1], [nx1, nz0]], [[sx1, sz1], [sx1, sz0]]]) { bands(a, b, 0, 6, 0.7, 0.7); foot(a, b); }
  // the round bay: glass on the arc, a white rim, its roof
  const zc = nz0 + B.r, half = Math.asin(B.half / B.r), N = 14, on = (t, r) => { const a = -half + 2 * half * t; return [B.x - Math.sin(a) * r, zc - Math.cos(a) * r]; }, arc = 2 * half * B.r; for (let i = 0; i < N; i++) { const a = on(i / N, B.r), b = on((i + 1) / N, B.r), a1 = on(i / N, B.r + 0.4), b1 = on((i + 1) / N, B.r + 0.4), u = arc / N / 12.8;
    up(a, b, B.y0, B.y1, 0, glass, G_, [u * i, u * (i + 1), 3]); up(a1, b1, B.y1, B.y1 + B.rim, 0, wall, W); wall.quad([a1[0], B.y1 + B.rim, a1[1]], [b1[0], B.y1 + B.rim, b1[1]], [B.x, B.y1 + B.rim, zc - 1.5], [B.x, B.y1 + B.rim, zc - 1.5], C('#b4b0a7')); wall.quad([b1[0], B.y1, b1[1]], [a1[0], B.y1, a1[1]], [a[0], B.y1, a[1]], [b[0], B.y1, b[1]], C('#8f8b84')); }
  for (const t of [0, 1]) { const e = on(t, B.r), k = [e[0], nz1]; if (t) up(e, k, B.y0, B.y1 + B.rim, 0, wall, W); else up(k, e, B.y0, B.y1 + B.rim, 0, wall, W); }
  // the name on its roof, bent as the roof's edge is
  const T = P.letters, lh = T.w / 2 / (B.r + 0.2), M = 16, pos = [], uv = [], ix = []; for (let i = 0; i <= M; i++) { const a = -lh + 2 * lh * i / M, x = B.x - Math.sin(a) * (B.r + 0.2), z = zc - Math.cos(a) * (B.r + 0.2); pos.push(x, T.y, z, x, T.y + T.h, z); uv.push(i / M, 0, i / M, 1); if (i < M) { const k = i * 2; ix.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); for (const [x, z] of [on(0.1, B.r - 0.2), on(0.37, B.r - 0.2), on(0.63, B.r - 0.2), on(0.9, B.r - 0.2)]) wall.bar([x, B.y1 + B.rim, z], [x, T.y + T.h * 0.8, z], 0.08, DARK);
  return { wall, glass, name: g };
}

export function buildImperial({ scene }) {
  const lineM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, emissive: '#7d8a90', emissiveIntensity: 0 }), litM = new THREE.MeshBasicMaterial({ vertexColors: true, map: roomTex(), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }), redM = new THREE.MeshBasicMaterial({ color: '#ff3a26' }), signs = [];
  const put = (m, name) => { m.name = name; m.castShadow = m.receiveShadow = false; m.matrixAutoUpdate = false; m.updateMatrix(); scene.add(m); return m; };
  const glassM = new THREE.MeshStandardMaterial({ map: bandTex(), roughness: 0.18, metalness: 0.62, envMapIntensity: 1.25 }), glass = Acc(1), roof = Acc(2), lines = Acc(4), lit = Acc(4), red = Acc(1), WARM = ['#ffffff', '#ffe9c8', '#ffdca6', '#fff4e2'].map(C);
  const named = (x, y, z) => I.names.some(N => { const [a, b, c] = N.at; return Math.abs(y - b) < N.h / 2 + 1.4 && (N.face === 'N' ? Math.abs(x - a) < N.w / 2 + 1 && Math.abs(z - c) < 1 : Math.abs(z - c) < N.w / 2 + 1 && Math.abs(x - a) < 1); });
  I.towers.forEach((T, t) => {
    const turn = area(T.pts) > 0 ? 1 : -1, out = T.proud ?? 0.10; T.pts.forEach((a, i) => {
      const b = T.pts[(i + 1) % T.pts.length], { L, u, n, side } = looks(a, b, turn), at = (s, y, o) => [a[0] + u[0] * s + n[0] * o, y, a[1] + u[1] * s + n[1] * o], flat = (acc, s0, s1, y0, y1, o, k, uv) => (turn > 0 ? acc.quad(at(s1, y0, o), at(s0, y0, o), at(s0, y1, o), at(s1, y1, o), k, uv) : acc.quad(at(s0, y0, o), at(s1, y0, o), at(s1, y1, o), at(s0, y1, o), k, uv));
      if (T.lines) { const S = C(T.lines.strong), W = C(T.lines.weak), v = y => (y - T.base) / T.floor, U = L / (T.pane * PANES); flat(glass, 0, L, 0, T.h, 0.05, C('#ffffff'), turn > 0 ? [U, v(0), 0, v(0), 0, v(T.h), U, v(T.h)] : [0, v(0), U, v(0), U, v(T.h), 0, v(T.h)]); for (let k = 0; k <= T.n; k++) { const y = T.base + k * T.floor; if (y < T.h - 0.3) flat(lines, -0.05, L + 0.05, y - 0.11, y + 0.11, out, S); if (y + T.floor / 2 < T.h - 0.3) flat(lines, -0.05, L + 0.05, y + T.floor / 2 - 0.06, y + T.floor / 2 + 0.06, out, W); } }
      const m = Math.max(1, Math.round((L - 0.8) / T.pane)), w = (L - 0.8) / m, P = T.lit[side]; if (L > 4) for (let k = 0; k < T.n; k++) {
        /* lights stand in rooms, not in single panes: a room is two to five panes; its own shade of light and how bright; where the floor is dark a lamp here and there */
        for (let c = 0; c < m;) { const room = 2 + Math.floor(chance(t * 31 + i, k, c) * 4), on = chance(c + 0.37, k * 3.1 + i, t + 2) < P[k], col = WARM[Math.floor(chance(c, k + 9, i + t) * 4)], q = 0.75 + chance(k, c + 5, t * 7 + i) * 0.75;
          for (let j = c; j < Math.min(m, c + room); j++) { const d = chance(j + 3, k, t * 5 + i), kind = on ? (d < 0.86 ? Math.floor(d / 0.86 * 6) : 7) : d < 0.075 ? 6 : d < 0.16 ? 7 : -1; if (kind < 0) continue; const s0 = 0.4 + j * w + 0.05, s1 = 0.4 + (j + 1) * w - 0.05, y = T.base + k * T.floor, mid = at((s0 + s1) / 2, y + (T.sill + T.head) / 2, 0); if (named(...mid)) continue;
            const u0 = (kind + 0.02) / KINDS, u1 = (kind + 0.98) / KINDS; flat(lit, s0, s1, y + T.sill, y + T.head, out + 0.02, col.clone().multiplyScalar(q), [u0, 0, u1, 0, u1, 1, u0, 1]); }
          c += room; }
      }
    });
  });
  const Q = paper(I.paper, lit, WARM);
  put(Q.wall.mesh(new THREE.MeshStandardMaterial({ vertexColors: true, map: wallTex(), roughness: 0.8 }), 'x', false), 'paper walls'); put(Q.glass.mesh(new THREE.MeshStandardMaterial({ vertexColors: true, map: ribbonTex(), roughness: 0.22, metalness: 0.45, envMapIntensity: 1.1 }), 'x', false), 'paper glass');
  for (const [x0, z0, x1, z1, y0, y1] of I.roofs) roof.box(x0, y0, z0, x1, y1, z1, C('#8b8a84'), 'y');   // what stands on their roofs
  for (const [x, y, z] of I.beacons.at) { red.post(x, z, 0.05, 0.05, y - 1.2, y - 0.2, C('#3a3a3a'), 6); red.box(x - 0.2, y - 0.2, z - 0.2, x + 0.2, y + 0.2, z + 0.2, C('#ffffff')); }
  const B = [put(glass.mesh(glassM, 'x', false), 'imperial glass'), put(roof.mesh(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85 }), 'x', false), 'imperial roofs')], L = put(lines.mesh(lineM, 'imperial lines', false), 'imperial lines'), W = put(lit.mesh(litM, 'imperial windows', false), 'imperial windows'), R = put(red.mesh(redM, 'imperial lamps', false), 'imperial lamps');
  for (const N of I.names) { const map = words(N.text, N.w, N.h), m = new THREE.Mesh(new THREE.PlaneGeometry(N.w, N.h), new THREE.MeshStandardMaterial({ color: N.day || '#eef2f5', map, emissiveMap: map, emissive: N.night, emissiveIntensity: 0, transparent: true, alphaTest: 0.02, roughness: 0.6 })), [nx, nz, yaw] = N.face === 'E' ? [1, 0, Math.PI / 2] : N.face === 'W' ? [-1, 0, -Math.PI / 2] : [0, -1, Math.PI]; m.position.set(N.at[0] + nx * 0.35, N.at[1], N.at[2] + nz * 0.35); m.rotation.y = yaw; signs.push(put(m, `imperial name ${N.text}`)); }
  { const T = I.paper.letters, map = words(T.text, T.w, T.h); signs.push(put(new THREE.Mesh(Q.name, new THREE.MeshStandardMaterial({ color: T.day, map, emissiveMap: map, emissive: T.night, emissiveIntensity: 0, transparent: true, alphaTest: 0.02, roughness: 0.6, side: THREE.DoubleSide })), 'imperial name on the round roof')); }
  let night = false, day = true; const show = () => { L.visible = day; for (const b of B) b.visible = day; lineM.emissiveIntensity = night ? 0.12 : 0; W.visible = R.visible = night && day; for (const s of signs) { s.visible = day; s.material.emissiveIntensity = night ? 1.5 : 0; } }; show();
  return { setHour(id) { night = id === 'toi'; show(); }, setWhen(d) { day = String(d).slice(0, 10) >= I.from; show(); } };
}
