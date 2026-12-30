/* Where something may stand: a square's net of half metres (engine/city/work.js, `walk`: 1 a roadway, a lane or rails, 2 a walk or what divides two roadways, 3 grass, 0 nothing one walks on) asked for a foot of dry ground.
   Shared by what sets things out on the pavements (street.js), by what drives between them (traffic.js) and by the check that goes over the whole city for posts in a roadway (places/ha-noi/checks-ground.mjs), so that both know one rule. */
export const TS = 200, TAU = Math.PI * 2;
/** The roadway to one side of a spot on a way, (nx, nz) the way there: [from, to] in metres. The map's breadth w of it is a guess, the ground beside it may have been measured since, and nobody rides on a walk or a divider. From: nought, or behind a narrow
    divider that the way runs along. W the net, H the cells a building lays its own ground on (his kerbs the net does not know: it is looked at again behind them) */
export const strip = (W, H, x, z, nx, nz, w) => {
  let from = 0; for (let v = 0; v < w + 0.25; v += 0.25) {
    const a = Math.floor((x + nx * v) * 2), b = Math.floor((z + nz * v) * 2); if (a < 0 || b < 0 || a > 399 || b > 399) break; const q = b * 400 + a, dry = !(H && H[q]) && W[q] !== 1; if (!v && dry && !W[q]) return [0, w];                 // (the way itself lies on ground nobody has laid: a site of its own, the estate; nothing is known of its kerbs)
    if (from === v - 0.25 || !v ? dry : false) { if (v > 2.6) return [0, 0]; from = v; continue; } if (dry) return [from && from + 0.25, Math.max(0, v - 0.25)];
  } return from + 0.5 >= w && from ? [0, 0] : [from && from + 0.25, w];
};
/** the same for the n points X, Z (the square's metres) of a way, along both pieces that meet in each: [to the right of whoever goes along it, of whoever comes back, and where each begins] */
export const kerbs = (W, H, X, Z, n, w) => {
  const R = [new Float32Array(n).fill(w), new Float32Array(n).fill(w), new Float32Array(n), new Float32Array(n)];
  for (let k = 0; k + 1 < n; k++) {
    const dx = X[k + 1] - X[k], dz = Z[k + 1] - Z[k], l = Math.hypot(dx, dz) || 1;
    for (let s = Math.min(0.5, l / 2); s < l; s++) for (let c = 0; c < 2; c++) {
      const [a, b] = strip(W, H, X[k] + dx * s / l, Z[k] + dz * s / l, (c ? dz : -dz) / l, (c ? -dx : dx) / l, w); for (const q of [k, k + 1]) { if (b < R[c][q]) R[c][q] = b; if (a > R[2 + c][q]) R[2 + c][q] = a; }
    }
  } return R;
};
export const footing = W => {
  const net = (x, z) => (x < 0 || z < 0 || x >= TS || z >= TS ? 0 : W[(z * 2 | 0) * 400 + (x * 2 | 0)]);
  const beside = (x, z, d) => { for (let k = 0; k < 8; k++) if (net(x + Math.cos(k * TAU / 8) * d, z + Math.sin(k * TAU / 8) * d) === 1) return true; return false; };
  /** the nearest dry foot to a spot that lies in a roadway (kerbs may have been measured since the map's things were set out), or null. The net's cells are half a metre wide: what it calls a walk may still be the roadway's last hand's breadth,
      so a foot wants dry ground all round it; on a strip too narrow for that it stays where it is, if that is no roadway */
  const ashore = (x, z, dry = v => v === 2) => {
    const wet = net(x, z) === 1, near = (most, by) => { for (let d = 0.25; d < most; d += 0.25) for (let k = 0, n = d < 2 ? 16 : d < 4 ? 32 : 56; k < n; k++) { const X = x + Math.cos(k * TAU / n) * d, Z = z + Math.sin(k * TAU / n) * d; if (dry(net(X, Z)) && !beside(X, Z, by)) return [X, Z]; } return null; };
    if (!wet && !beside(x, z, 0.36)) return [x, z]; const most = wet ? 7 : 2.6, a = near(most, 0.55) || near(most, 0.36) || near(most, 0.2); if (a || !wet) return a || [x, z];
    const k = near(7, 0); return k && ashore(...k, dry);                                               // (only a strip's edge is in reach: from there on to where a foot has room)
  };
  /** a hedge's place: on a strip, off the asphalt by the breadth of its leaves where there is room; null: there is no strip there */
  const planted = (x, z) => (net(x, z) < 2 ? null : ashore(x, z, v => v > 1));
  return { net, ashore, planted };
};
