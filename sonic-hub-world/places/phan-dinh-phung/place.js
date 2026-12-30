/* The Phan Đình Phùng high school on Cửa Bắc, Hà Nội, between 2005 and 2012: the yard under its khayas, the main building with
   its second floor's corridor, and room 14. Drawn after the photographs of those years kept in Sonic Hub, an all-round picture
   taken in the yard in 2021 and pictures from the air (EVIDENCE.md). This file is the place as the engine sees it. Its shapes and
   the light on them were made beforehand (dist/world/phan-dinh-phung/, data/make; engine/glow.js reads them), in sets that
   stand in one time of the place or another:

     chung   the main building from outside, its arcade, the yard, the stage, the school next door
     cay     the trees, the houses across the streets
     trong   the second floor's corridor, the stairs, the classrooms
     xua     the tiled row along Cửa Bắc, the gate, the east house as it was, the yard behind the old classrooms where the
             bicycles stood, the teachers' college beyond its wall
     xe      the bicycles in it, drawn only for who can see them
     cu      the old classrooms on the south side, the yellow wall and the sheds beside them
     dang    the same side while it was a building site
     moi     the new house, the east house with its fourth storey, the sports hall, the gate with its board

   It is a place of its own and the inside behind the school's gate in the world of Hà Nội (places/ha-noi). */
import * as THREE from 'three';
import { glow, filesOf, film, WHITE, LIFT as SIGHT } from '../../engine/glow.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { TIMES, POSTERS, BOARD } from './times.js';
import { card, notes, OUT } from './cards.js';
import { SKY, SUN_AT, skyFor } from '../ha-noi/sky.js';

/** the way light travels, in this plan's axes (places/ha-noi/sky.js has the sun's bearings) */
export const sunDir = id => { const [az, alt] = SUN_AT[id], a = (az - P.NORTH) * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
/* Nothing here is lit by the engine's own lamps: this is the sky outside, and how open the eye is to begin with. */
/* The morning's yard lies in the trees' shade: he sees it a little brighter than the light alone would say, as in the photographs taken there. */
const LIFT = { sang: { yard: 1, court: 1, gate: 1.1, room14: 1.14, old: 1.4 }, toi: { yard: 1.3, court: 1.4, gate: 1.1 } };
/* An eye in the corridor sees the leaves out of the window and the wall beside it at once; one exposure for both made the leaves white. So what lies in the shade there is brought nearer to what is bright (engine/glow.js, LIFT),
   by so much in each part, and the whole kept darker for it: a middling grey, MID, stays as it was, white, TOP, comes down */
const SEES = { corrw: 0.3, corrm: 0.3, corre: 0.3, stairup: 0.3, stairdown: 0.36, arcade: 0.26, arce: 0.26, room14: 0.2, wc: 0.2, old: 0.16, wing: 0.2, east: 0.2, under: 0.2, yard: 0.1, court: 0.1, gate: 0.1 }, MID = 0.17, TOP = 0.9;
/* What the camera makes of the light's colour, part by part, read off his photographs of those mornings beside the same spots here: under the trees all light comes from the blue of the sky, yet his
   ground is a warm grey; through the leaves it comes green into the corridor and the stairs' hall, yet their tiles are white; room 14, with the sun on the yellow house across and its tubes burning, is a
   cream between the greenish one of 19/5/2008 and the warm one of 12 and 13/5. This goes most of the way. */
const SHADE = { sang: {
  yard: [1.16, 1, 0.9], court: [1.22, 1, 0.85], gate: [1.14, 1, 0.9], south: [1.1, 1, 0.94], sanxe: [1.1, 1, 0.94], loi: [1.1, 1, 0.94], arcade: [1.06, 1, 0.96], arce: [1.06, 1, 0.96],
  old: [1.16, 1, 0.9], wing: [1.16, 1, 0.9], east: [1.16, 1, 0.9], under: [1.16, 1, 0.9], corner: [1.14, 1, 0.9], alley: [1.14, 1, 0.9], behind: [1.14, 1, 0.9], wc: [1.1, 1, 0.94], open: [1.1, 1, 0.94],
  corrw: [1.13, 1, 1.02], corrm: [1.13, 1, 1.02], corre: [1.13, 1, 1.02], stairup: [1.16, 1, 0.95], stairdown: [1.23, 1, 0.82], room14: [0.94, 1, 1.07],
}, chieu: { yard: [1.05, 1, 0.94], court: [1.1, 1, 0.88], gate: [1.1, 1, 0.87], south: [1.08, 1, 0.9], sanxe: [1.1, 1, 0.86], loi: [1.1, 1, 0.88], corner: [1.08, 1, 0.9], alley: [1.08, 1, 0.9], behind: [1.08, 1, 0.9], open: [1.08, 1, 0.9], under: [1.06, 1, 0.92] } }, PLAIN = [1, 1, 1];
/* At a window of the corridor upstairs, or under an arch of the arcade, the yard fills the view, and it is many times brighter than where he stands: how far the eye goes from the one (0) toward the other (1), by how
   near he stands, how straight he looks out and whether it is an opening he looks at, not the wall between two. x, z: which way he looks, level */
const upTo1 = v => Math.max(0, Math.min(1, v));
/** how far, and what he then looks at: a spot of the grounds, and toward which wind from there (0 north, 1 east, 2 south, 3 west) */
const outward = (p, x, z) => {
  if (!(p.x > P.X0 && p.x < 73 && p.y > P.L1 && p.y < P.L2 + 3 && p.z > -3.4 && p.z < 0.4)) return null;
  if (p.y > P.L2 && p.x < 4.4 && x < -0.6) {          // the window at the corridor's west end: Cửa Bắc and the houses over the way, with the sun on them
    const off = Math.abs(p.z - z / x * (p.x - P.X0) + 1.95); return [0.72 * upTo1((3.6 - p.x) / 1.2) * upTo1((-x - 0.6) / 0.35) * upTo1((1.2 - off) / 0.6), -14, 10, 3];
  }
  if (z <= 0.6) return null;
  const at = (p.x + x / z * Math.max(0, -0.2 - p.z) - P.X0) / P.BAY, off = Math.abs(at - Math.floor(at) - 0.5) * P.BAY; return [0.72 * upTo1((p.z + 2.1) / 0.8) * upTo1((z - 0.6) / 0.35) * upTo1(((p.y > P.L2 ? 1.25 : 1.9) - off) / 0.6), p.x, 24, 2];
};
/** how open the eye is at a spot of the yard, toward the four winds: between the four nearest of the spots it was worked out for (data/make/eyegrid.py), as the logarithm goes */
const amid = ({ at: [x0, z0, dx, dz, nx, nz], e }, x, z) => {
  const u = Math.max(0, Math.min(nx - 1.001, (x - x0) / dx)), v = Math.max(0, Math.min(nz - 1.001, (z - z0) / dz)), i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j, l = (i, j, k) => Math.log(e[4 * (j * nx + i) + k]);
  return [0, 1, 2, 3].map(k => Math.exp((1 - b) * ((1 - a) * l(i, j, k) + a * l(i + 1, j, k)) + b * ((1 - a) * l(i, j + 1, k) + a * l(i + 1, j + 1, k))));
};
const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#f4efe6', '#e6d9c8', '#bba894', '#ffffff'], env: 0.4, exposure: 0.6, lamps: {} };
/* how strongly the sky, and the ground under it, show in what shines a little (plastic, iron, leaves). At night the yard has a hundredth of the day's light and that picture did not: crates and leaves came out with a pale veil
   over them, and the steel under the stall's glass case shone like a lamp */
const ENV = { toi: { env: 0.1, room: ['#14161e', '#14161e', '#0c0b10', '#14161e'] } };
/* The yard at night wants the eye wide open, and the sky over the roofs and the lit windows of the houses round about came out burnt white by it: how bright they are to be seen, however far it opens */
const NIGHT = { sky: 0.9, panes: 1.5 };
const light = {
  sun: sunDir('sang'), outdoor: true, shadow: { center: [40, 1, 20], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: Object.fromEntries(Object.entries(SKY).map(([id, h]) => [id, { ...none, dir: sunDir(id), ...h, ...ENV[id] }])),
};

/* In at the gate, across the court to where the bicycles are left, back to the yard and the stage, up the stairs, down the corridor, into the room.
   After 2009 there is no such yard: then straight along the court. */
const E = 1.52, U = P.L2 + E;
const IN = [{ p: [-1.2, E, 46.4], h: 72, pitch: 0, t: 0.01, cut: true, label: 'Cổng Cửa Bắc' }, { p: [-1.2, E, 46.4], h: 70, pitch: 0, t: 2.6 }];
const BIKES = [
  { p: [13.6, E, 45.0], h: 78, pitch: 1, t: 4.8, label: 'Sân bóng rổ' }, { p: [21.6, E, 47.8], h: 104, pitch: 0, t: 4.2 }, { p: [26.6, E, 50.3], h: 104, pitch: 0, t: 3.2, label: 'Lối vào chỗ để xe' }, { p: [31.75, E, 50.5], h: 180, pitch: -2, t: 3.4 },
  { p: [31.75, E, 61.4], h: 178, pitch: -3, t: 4.4 }, { p: [33.4, E, 66.4], h: 214, pitch: -5, t: 3.2, label: 'Chỗ để xe đạp' }, { p: [33.4, E, 66.4], h: 262, pitch: -6, t: 2.8 }, { p: [34.4, E, 70.2], h: 180, pitch: 2, t: 3.4, label: 'Phía Phan Đình Phùng' }, { p: [34.4, E, 70.2], h: 84, pitch: 3, t: 3.0 },
  { p: [31.4, E, 64.2], h: 350, pitch: 1, t: 3.2 }, { p: [31.75, E, 59.4], h: 0, pitch: 1, t: 2.4 }, { p: [31.75, E, 50.5], h: 330, pitch: 2, t: 3.8 }, { p: [26.6, E, 50.3], h: 312, pitch: 3, t: 2.8 }, { p: [22.8, E, 48.4], h: 10, pitch: 4, t: 2.6 }, { p: [27.4, E, 37.6], h: 20, pitch: 5, t: 4.8 }, { p: [28.6, E, 25.4], h: 38, pitch: 5, t: 4.4, label: 'Sân trường' },
];
const COURT = [{ p: [6.6, E, 44.4], h: 60, pitch: 2, t: 5.0 }, { p: [17.4, E, 34.0], h: 40, pitch: 3, t: 5.6, label: 'Sân bóng rổ' }, { p: [28.6, E, 25.4], h: 38, pitch: 5, t: 5.4, label: 'Sân trường' }];
const REST = [
  { p: [39.4, E, 19.4], h: 12, pitch: 5, t: 4.8 }, { p: [41.2, E, 11.0], h: 0, pitch: 3, t: 4.0, label: 'Sân khấu' }, { p: [41.2, E, 11.0], h: 118, pitch: 3, t: 3.6 }, { p: [41.2, E, 11.0], h: 190, pitch: 2, t: 3.8 },
  { p: [41.6, P.L1 + E, 3.0], h: 352, pitch: 2, t: 4.4 }, { p: [41.4, P.L1 + E, -1.9], h: 276, pitch: -3, t: 3.6, label: 'Hiên tầng một' }, { p: [24.0, P.L1 + E, -1.95], h: 270, pitch: -3, t: 6.4 }, { p: [7.0, P.L1 + E, -1.95], h: 268, pitch: -2, t: 6.4 },
  { p: [3.2, P.L1 + E, -1.6], h: 340, pitch: 6, t: 2.6, label: 'Cầu thang' }, { p: [2.1, P.L1 + E, -2.9], h: 0, pitch: 14, t: 1.8 }, { p: [2.1, P.YM + E, -8.2], h: 0, pitch: 6, t: 3.6 }, { p: [3.0, P.YM + E, -9.3], h: 90, pitch: 2, t: 1.8 }, { p: [4.05, P.YM + E, -8.25], h: 178, pitch: 10, t: 1.8 }, { p: [4.05, U, -3.2], h: 176, pitch: 2, t: 3.4 },
  { p: [3.9, U, -2.0], h: 100, pitch: -4, t: 2.0 }, { p: [7.4, U, -1.95], h: 90, pitch: -5, t: 2.6, label: 'Hành lang tầng hai' }, { p: [20.2, U, -1.9], h: 92, pitch: -4, t: 6.4 }, { p: [24.4, U, -1.6], h: 182, pitch: -14, t: 3.2, label: 'Nhìn xuống sân' }, { p: [24.4, U, -1.6], h: 204, pitch: -16, t: 3.0 },
  { p: [28.7, U, -2.0], h: 40, pitch: 4, t: 3.4 }, { p: [28.73, U, -3.2], h: 352, pitch: -2, t: 1.8 }, { p: [28.6, U, -4.35], h: 300, pitch: -4, t: 2.0, label: 'Phòng 14' }, { p: [23.3, U, -4.35], h: 272, pitch: -6, t: 4.0 }, { p: [23.3, U, -4.6], h: 66, pitch: -5, t: 3.0 }, { p: [23.3, U, -7.1], h: 88, pitch: -3, t: 2.4 }, { p: [23.3, U, -7.1], h: 20, pitch: -4, t: 2.6 }, { p: [23.3, U, -7.1], h: 88, pitch: -4, t: 2.4 },
];

const SOUTH = { k05: 'cu', k07: 'cu', k08: 'dang', k10: 'moi' };
let south = 'cu';                                  // what stands on the south side of the place that was built last: the ground there goes with it
const SPARE = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches;

export default {
  meta, views: P.VIEWS, start: 'san-truong',
  bounds: P.BOUNDS, floor: (x, z, y) => P.floorAt(x, z, y, south), near: 0.08, far: 900, speed: 1.7, tapRange: 26,
  gate: [-6.75, 44.2, -6.0, 48.2, 270, 0], onward: OUT,
  light, card, notes,
  get tour() { return [...IN, ...(south === 'moi' ? COURT : BIKES), ...REST]; },

  /** Builds the school as it stood in one of its times (and again after the world disposed it: nothing is kept between builds). */
  build({ scene, shared, ctx, renderer, phase }) {
    const id = TIMES[phase] ? phase : meta.start, base = filesOf('phan-dinh-phung'), names = TIMES[id], box = ([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 }); south = SOUTH[id];
    for (const n of names) shared.solids.push(...SOLIDS[n].map(box)); shared.solids.push(...P.WALLS[south].map(box));
    for (const [k, [x, y, z, r]] of Object.entries(P.DOTS)) if (!P.DOTS_IN[k] || P.DOTS_IN[k].includes(id)) ctx.hot.push({ id: k, pos: k === 'phia-nam' ? P.SOUTHDOT[south] : [x, y, z], r });
    film(renderer, true);
    let gone = false, hour = ctx.hour, stale = false, eye = 1, see = 0, seen = Promise.resolve(), up = false;
    const sols = new Map(), sets = names.map(n => ({ n, g: glow(base, n, { hour, quiet: true, soft: true, sol: south, sols, spare: SPARE, cells: n === 'trong' ? 0 : SPARE ? 22 : 30 }) })), inner = sets.find(s => s.n === 'trong'), bikes = sets.find(s => s.n === 'xe'); for (const s of sets) { s.g.group.visible = false; scene.add(s.g.group); }
    /* what differs only by a picture: the two posters by the stage, what is chalked on the board, the class's sign on the wall at the back */
    const dress = () => { const L = new THREE.TextureLoader(), load = (f, m) => L.load(base + f + '.webp', t => { if (gone) { t.dispose(); return; } t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; m.map = t; m.needsUpdate = true; }); for (const s of sets) for (const m of s.g.mats) { const q = m.userData.glow.id; if (POSTERS[id][q]) load(POSTERS[id][q], m); if (q === 'board' && BOARD[id] !== 'board') { m.map = null; m.color.set('#234b41'); m.needsUpdate = true; } if (q === 'heart2') m.visible = BOARD[id] === 'board'; } };
    const fans = [], panes = [];
    function show() {
      seen = Promise.all(sets.map(s => s.g.built.then(() => s.g.setHour(hour)))).then(() => {
        if (gone) return; if (!up) { up = true; dress(); for (const s of sets) panes.push(...s.g.mats.filter(m => m.userData.lampGlow === 'panes')); for (const g of inner.g.nodes) if (g.userData.node.kind === 'fan') fans.push(g); }
        for (const s of sets) s.g.group.visible = true; stale = true; was.set(1e6, 0, 0);
      }).catch(e => { if (!gone) console.warn('the school did not come:', e && e.message || e); });
      return seen;
    }
    /* a camera carried from the bright yard into the room takes a moment to see: how open it is in each part, toward each wind, comes with the light */
    const d = new THREE.Vector3(), was = new THREE.Vector3(1e6, 0, 0), told = (p) => { for (const s of [...sets].reverse()) { const h = s.g.eyes; if (!h) continue; for (const [n, b] of Object.entries(P.PARTS)) if (h[n] && p.x >= b[0] && p.x < b[3] && p.y >= b[1] && p.y < b[4] && p.z >= b[2] && p.z < b[5]) return [h[n], n]; } return null; };
    /* in the yard itself, from the grid that goes with the south side as it stands */
    const part = p => { const q = told(p); if (!q || q[1] !== 'yard' && q[1] !== 'court') return q; for (const s of sets) { const h = s.g.eyes; if (h && h.grid) return [amid(h.grid, p.x, p.z), q[1]]; } return q; };
    function open_(dt, cam) {
      const at = part(cam.position); if (!at) return; const e = at[0]; cam.getWorldDirection(d); const n = Math.hypot(d.x, d.z) || 1, x = d.x / n, z = d.z / n, w = [Math.max(0, -z) ** 2, Math.max(0, x) ** 2, Math.max(0, z) ** 2, Math.max(0, -x) ** 2], k = Math.exp(w.reduce((a, v, i) => a + v * Math.log(e[i]), 0)) * ((LIFT[hour] || {})[at[1]] || 1) * (() => { const o = outward(cam.position, x, z), y = o && o[0] && part({ x: o[1], y: E, z: o[2] }); return y ? Math.pow(y[0][o[3]] / e[o[3]], o[0]) : 1; })();
      const jump = was.distanceToSquared(cam.position) > 0.6, f = 1 - Math.exp(-dt * 2.0), b = (SHADE[hour] || {})[at[1]] || PLAIN; eye = jump ? k : eye * Math.pow(k / eye, f); if (jump) WHITE.value.set(...b); else WHITE.value.lerp({ x: b[0], y: b[1], z: b[2] }, f); was.copy(cam.position); const s = (SEES[at[1]] || 0) * (hour === 'toi' ? 0.5 : 1); see = jump ? s : see + (s - see) * f; SIGHT.value.set(see, TOP / eye); const wide = eye * Math.pow(MID / TOP, see); renderer.toneMappingExposure = wide;
      let top = scene; while (top.parent) top = top.parent; if (top.userData.openSky) top.userData.openSky(hour === 'toi' ? Math.min(1, NIGHT.sky / wide) : skyFor(hour, wide));
      if (hour === 'toi') for (const m of panes) m.emissiveIntensity = Math.min(1.1, NIGHT.panes / wide);
    }
    show();
    return {
      loaded: seen, sets, get waiting() { return !up; }, async settled() { let s; do { s = seen; await s; } while (s !== seen); return up; },
      setHour(h) { if (h === hour && up) return; hour = h; show(); },
      animate(dt, clock, cam) {
        film(renderer, !scene.userData.look); if (!up) return; for (const s of sets) s.g.tick(dt); for (const g of fans) { g.rotation.y -= dt * (hour === 'toi' ? 3.2 : 0.9); g.updateMatrix(); }
        if (stale && cam) { stale = false; const dots = scene.children.filter(o => o.isSprite || o.isMesh && o.renderOrder >= 19); inner.g.mirror(renderer, scene, dots); }
        if (cam) { open_(dt, cam); if (bikes) bikes.g.group.visible = P.seesBikes(cam.position); }
      },
      dispose() { gone = true; WHITE.value.set(1, 1, 1); SIGHT.value.set(0, 1); if (!ctx.entered) film(renderer, false); for (const s of sets) s.g.dispose(); for (const t of sols.values()) t.then(x => x.dispose(), () => {}); },
    };
  },
};
