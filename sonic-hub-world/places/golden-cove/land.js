/* The land, the sea and what is far at Golden Cove: made from the measured ground (relief.js) when the place is built (engine/coast.js). Coloured by rule from his pictures (EVIDENCE.md): the cliffs to the north orange
   (IMG_3475), the headland to the south dark and brown in beds (IMG_3480), the lawn green (28 December), earth where people walk, dark ground under the shrubs. */
import { fbm, lin, mix, step, buildCoast } from '../../engine/coast.js';
import { turfTex } from './build.js';
import { grid, inGrid, ground, inside, near, nearBy, ring, HORIZON, SKERRIES, SEA, BELTS, LAWNS, TRAILS, ROAD, PARK, WALKS, WALK, isPaved } from './plan.js';

const C = { orange: lin('#a0743f'), orange2: lin('#c39a62'), brown: lin('#6c5a45'), brown2: lin('#8a765a'), dark: lin('#4c4236'), pale: lin('#c9b48c'), green: lin('#565c30'), dry: lin('#84744e'), grass: lin('#66713a'), lawn: lin('#5a6a2e'), lawn2: lin('#6b773a'), lawn3: lin('#4a582a'), dirt: lin('#83705a'), dirt2: lin('#6f5f49'), under: lin('#3a3822'), stone: lin('#8a8378'), wet: lin('#35322f'), plot: lin('#77824a') };
const BL = Object.values(BELTS);

/** the ground's colour at [E, N]: h its height, up the upward part of its normal */
function colour(E, N, h, up, far) {
  const big = fbm(E * 0.035, N * 0.035), fine = fbm(E * 0.3 + 40, N * 0.3), mid = fbm(E * 0.11 + 7, N * 0.11), south = step(-40, -90, N), high = !far && h > 45 && h < 58 && E > -90 && E < 60 && N > -34 && N < 150;
  let top = mix(C.dry, C.grass, step(0.38, 0.60, big)); if (E > -12 && N > 0 && nearBy(ROAD.line, E, N, 6) > 5 && h > 49) top = C.plot;
  if (high) {
    const lawn = LAWNS.some((p, i) => inside(p, E, N) || nearBy(ring(p), E, N, 3) < (i === 2 ? 2.6 : 0.8)), belt = BL.some(p => inside(p, E, N)), tr = Math.min(...TRAILS.map(t => nearBy(t, E, N, 3)));
    if (lawn) top = mix(mix(mix(C.lawn, C.lawn2, step(0.4, 0.7, mid)), C.lawn3, step(0.5, 0.7, fine)), C.dirt2, step(0.68, 0.80, fbm(E * 0.4 + 11, N * 0.4)) * 0.6);
    if (belt) top = C.under; else if (tr < 2.2) top = mix(C.dirt, top, lawn && !(E < -46) ? step(0.15, 0.9 + mid, tr) * 0.6 + 0.4 : step(0.5 + mid * 0.9, 1.3 + mid * 1.2, tr) * 0.9);   // (trodden grass on the lawn, bare earth beyond it)
  }
  // the rock: beds of it lie nearly level, a few metres thick, and show as bands on the headland
  const bed = fbm(h * 0.55 + (E + N) * 0.006, 5.3 + (E - N) * 0.004, 3), a = mix(C.orange, C.orange2, step(0.35, 0.68, fbm(E * 0.10, N * 0.10 + h * 0.2))), b = mix(mix(C.brown, C.brown2, step(0.40, 0.62, bed)), C.dark, step(0.50, 0.66, fbm(h * 0.9 + 9 + E * 0.004, (E + N) * 0.016)) * 0.8);
  let rock = mix(a, b, south); rock = mix(rock, C.pale, step(0.56, 0.74, fbm(E * 0.05 + 9, h * 0.22)) * (0.55 - 0.35 * south));
  const steep = far ? 0 : step(0.74, 0.55, up + (fine - 0.5) * 0.16), slope = step(0.985, 0.90, up);
  const talus = mix(C.green, mix(C.orange, C.brown, south), step(0.42, 0.66, fbm(E * 0.07 + 3, N * 0.07)) * (far ? 0.15 : 0.85));
  let c = mix(mix(top, talus, high && h > 48.2 ? slope * 0.08 : slope), rock, steep);
  c = mix(c, mix(C.stone, C.wet, step(3.4, 1.5, h + fine)), step(8, 5, h + (fine - 0.5) * 2) * step(0.5, 0.8, up + 0.1));
  if (high && isPaved(E, N)) c = C.stone;
  const k = 0.80 + 0.40 * fine; return [c[0] * k, c[1] * k, c[2] * k];
}

/** under the paved ground the measured one lies a little lower, so that it comes through nowhere (not at the edges: there the paving meets it) */
const level = (id, E, N, h) => (id === 'near' && (inside(PARK, E, N) ? nearBy(ring(PARK), E, N, 1) > 0.7 : nearBy(ROAD.line, E, N, 5) < ROAD.w / 2 - 0.7 || WALKS.some(w => nearBy(w, E, N, 2) < WALK / 2 - 0.65)) ? h - 0.12 : h);

/** how much of the ground is turf: the lawns, thinner on the trodden lines, with bare patches in it */
const turfAt = (id, E, N) => { if (id !== 'near' || isPaved(E, N)) return 0; let t = 0; LAWNS.forEach((p, i) => { const d = nearBy(ring(p), E, N, 3); if (inside(p, E, N)) t = Math.max(t, d + (i === 2 ? 2.4 : 0.6)); else if (d < (i === 2 ? 2.4 : 0.6)) t = Math.max(t, (i === 2 ? 2.4 : 0.6) - d); }); if (!t) return 0; const tr = Math.min(...TRAILS.map(q => nearBy(q, E, N, 2))); return Math.min(1, t / 1.2) * (tr < 1.4 ? 0.55 + 0.32 * tr : 1); };

export const buildLand = scene => buildCoast(scene, { skin: { map: turfTex, across: 1.7, at: turfAt }, grid, inGrid, ground, SEA, HORIZON, SKERRIES, C, colour, level, finest: 'near', top: 60, sheets: [['near', []], ['south', []], ['north', []], ['coast', ['near', 'south', 'north']], ['hills', ['coast']]], far: 'catalina', dim: 'monica', eye: [-10, 25], mid: [-60, 20], shore: [-640, -560, 250, 330], stones: { e: [-300, 360], n: [-430, 760], dry: 1900, wet: 500, fine: 0 } });
