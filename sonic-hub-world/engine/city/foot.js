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
  /** a post beside others that stand where they must (traffic lights, by a street's name): sixty centimetres off, where the walk has room, if it would stand in one of them */
  const apart = ([x, z], L) => { const by = (X, Z) => L.some(p => Math.hypot(p[0] - X, p[1] - Z) < 0.45); if (by(x, z)) for (let k = 0; k < 16; k++) { const X = x + Math.cos(k * TAU / 16) * 0.65, Z = z + Math.sin(k * TAU / 16) * 0.65; if (net(X, Z) === 2 && !beside(X, Z, 0.36) && !by(X, Z)) return [X, Z]; } return [x, z]; };
  /** a post with a street's name by an alley: at its corner, not in the middle of its mouth */
  const cornered = ([x, z], ways) => {
    for (const [kd, hw, , w] of ways) if ((kd & 27) === 3) for (let k = 0; k + 3 < w.length; k += 2) {
      const ax = w[k], az = w[k + 1], ux = w[k + 2] - ax, uz = w[k + 3] - az, l = Math.hypot(ux, uz) || 1, f = Math.max(0, Math.min(1, ((x - ax) * ux + (z - az) * uz) / (l * l))), px = ax + ux * f, pz = az + uz * f; if (Math.hypot(x - px, z - pz) >= Math.min(0.7, hw * 0.6)) continue;
      for (const o of [hw + 0.45, hw + 0.9]) for (const s of [o, -o]) { const X = px - uz / l * s, Z = pz + ux / l * s; if (net(X, Z) === 2 && !beside(X, Z, 0.36)) return [X, Z]; }
    } return [x, z];
  };
  return { net, ashore, planted, apart, cornered };
};
/** Where an alley's plate hangs, x, z, which looks along the heading h (radians, clockwise from the frame's north): on a house's wall. Where the house stands otherwise than when the plates were laid out (drawn back from a roadway, written down anew) it goes to the
    wall that is there and looks the same way, up to three metres and a half before it or behind. null: there is none and one walks below, it would hang in the air (over ground nobody walks on it hangs on a gate or a garden's wall and stays; at the square's edge
    the wall may be the next square's). at, nor: the corners of the square's fronts, four and four, as the Worker lays them (work.js: farOf); net: footing */
export const hooks = (at, nor, net) => {
  const W = []; for (let v = 0; v + 3 < at.length / 4; v += 4) { if (at[4 * v + 1] || at[4 * v + 5]) continue; const x = at[4 * v] / 50, z = at[4 * v + 2] / 50, dx = at[4 * v + 4] / 50 - x, dz = at[4 * v + 6] / 50 - z, w = Math.hypot(dx, dz); if (w > 0.4) W.push([x, z, dx / w, dz / w, w, nor[4 * v] / 127, nor[4 * v + 2] / 127]); }
  return (x, z, h) => {
    const nx = Math.sin(h), nz = -Math.cos(h); let on = null, most = 3.5; for (const [a, b, ux, uz, w, px, pz] of W) {
      if (px * nx + pz * nz < 0.85) continue; const s = (x - a) * ux + (z - b) * uz, past = Math.max(0, -s, s - w), d = Math.abs((x - a) * px + (z - b) * pz) + past; if (past > 1.6 || d >= most) continue; const t = w > 0.7 ? Math.max(0.34, Math.min(w - 0.34, s)) : w / 2; most = d; on = [a + ux * t + px * 0.05, b + uz * t + pz * 0.05];
    } return on || (net(x, z) === 0 || Math.min(x, z, TS - x, TS - z) < 4 ? [x, z] : null);
  };
};
