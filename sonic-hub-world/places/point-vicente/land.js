/* The land, the sea and what is far: made from the measured ground (relief.js) when the place is built (engine/coast.js). Coloured by rule from his pictures (EVIDENCE.md): orange-brown rock where it is steep, darker
   towards the tip; green scrub on the lesser slopes under it; grey stones along the water, dark where they are wet; dry scrub and grass on the top. */
import { fbm, lin, mix, step, buildCoast } from '../../engine/coast.js';
import { grid, inGrid, ground, inside, near, TERRACE, STEPS, CENTRE, HORIZON, TRAIL, FENCE, SKERRIES, SEA } from './plan.js';

const C = { rock: lin('#8c6040'), rock2: lin('#a98258'), tip: lin('#6d5f50'), pale: lin('#b89c74'), green: lin('#4f5a34'), dry: lin('#83754f'), grass: lin('#7d8450'), lawn: lin('#7c8a4a'), dirt: lin('#a28d6c'), stone: lin('#8f8a80'), wet: lin('#3d3a36') };

/** the ground's colour at [E, N]: h its height, up the upward part of its normal */
function colour(E, N, h, up, far) {
  const big = fbm(E * 0.035, N * 0.035), fine = fbm(E * 0.3 + 40, N * 0.3), tip = step(40, -40, N) * step(-10, -40, E) + step(-105, -125, E) * step(285, 300, N) * 0.4;
  let top = mix(C.dry, C.grass, step(0.4, 0.62, big)); if (N > 200 && near(TRAIL, E, N) < 60 && near(FENCE, E, N) > 9) top = mix(top, C.lawn, 0.6);
  let rock = mix(mix(C.rock, C.rock2, step(0.35, 0.7, fbm(E * 0.12, N * 0.12 + h * 0.2))), C.tip, tip); rock = mix(rock, C.pale, step(0.55, 0.75, fbm(E * 0.05 + 9, h * 0.22)) * 0.55); if (h > 34) rock = mix(rock, C.pale, 0.25 * step(34, 39, h));
  const steep = far ? 0 : step(0.68, 0.50, up + (fine - 0.5) * 0.14), slope = step(0.985, 0.93, up);
  const talus = mix(C.green, C.rock, step(0.46, 0.70, fbm(E * 0.07 + 3, N * 0.07)) * (far ? 0.15 : 0.75) + tip * 0.3);
  let c = mix(mix(top, talus, slope), rock, steep);
  c = mix(c, mix(C.stone, C.wet, step(3.2, 1.4, h + fine)), step(7, 4.8, h + (fine - 0.5) * 2) * step(0.55, 0.8, up + 0.1));
  const k = 0.82 + 0.36 * fine; return [c[0] * k, c[1] * k, c[2] * k];
}

const flat = (E, N) => (inside(TERRACE.area, E, N) || near([...TERRACE.area, TERRACE.area[0]], E, N) < 0.55 ? TERRACE.y - 0.35 : inside([STEPS.foot[0], STEPS.head[0], STEPS.head[1], STEPS.foot[1]], E, N) ? 1 : inside(CENTRE, E, N) ? TERRACE.y - 0.4 : null);
/** the terrace and the centre stand on ground levelled for them; under the steps it lies lower */
function level(id, E, N, h) { if (id !== 'near') return h; const f = flat(E, N); return f === 1 ? h - 0.9 : f !== null ? Math.min(h, f) : h; }

export const buildLand = scene => buildCoast(scene, { grid, inGrid, ground, SEA, HORIZON, SKERRIES, C, colour, level, finest: 'near', sheets: [['near', []], ['head', ['near']], ['coast', ['near', 'head']], ['hills', ['coast']]], far: 'catalina', dim: 'monica', eye: [0, 300], mid: [-60, 230], shore: [-640, -320, 250, 330], stones: { e: [-235, 235], n: [-90, 500], dry: 1700, wet: 420 } });
