/* (run 10) The walk zone of a world (its data: world/zone.json, written by the place's data/walkzone.py from the baked
   tiles and the map): where he may walk out of doors beyond any site's own area, and how high he stands there.
   In cells of `cell` metres: `in` the part of an edge cell inside the zone, `shut` what is closed to a walker's middle
   (buildings, walls and fences, water — grown by his radius), `up` the raised ground [height, outlines] (walks, strips,
   medians, aprons); outlines in decimetres from the cell's corner, tested even–odd (a courtyard is a hole in its block). */
const decode = rs => rs.map(r => { const a = new Float32Array(r.length); for (let i = 0; i < r.length; i++) a[i] = r[i] / 10; return a; });
function inRings(rings, x, z) {
  let c = false;
  for (const r of rings) for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) {
    const xi = r[2 * i], zi = r[2 * i + 1], xj = r[2 * j], zj = r[2 * j + 1];
    if ((zi > z) !== (zj > z) && x < xi + (z - zi) / (zj - zi) * (xj - xi)) c = !c;
  }
  return c;
}
export function makeZone(Z) {
  const C = Z.cell, cells = new Map();
  for (const [k, e] of Object.entries(Z.cells)) {
    const [i, j] = k.split('_').map(Number);
    cells.set(k, { x: i * C, z: j * C, in: e.in ? decode(e.in) : null, shut: e.shut ? decode(e.shut) : null, up: (e.up || []).map(([y, rs]) => [y, decode(rs)]) });
  }
  const cell = (x, z) => cells.get(Math.floor(x / C) + '_' + Math.floor(z / C));
  const ring = Z.ring, xs = ring.filter((_, i) => i % 2 === 0), zs = ring.filter((_, i) => i % 2 === 1);
  return {
    ring, box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)], counts: Z.counts, tiles: Z.tiles, tileKeys: (Z.tile_list || []).map(f => f.replace('.json', '')), ground: Z.ground,
    /** inside the zone at all (its edge holds him) */
    has(x, z) { const e = cell(x, z); return !!e && (!e.in || inRings(e.in, x - e.x, z - e.z)); },
    /** may his middle stand here: in the zone and not in what is closed */
    free(x, z) { const e = cell(x, z); if (!e) return false; const u = x - e.x, v = z - e.z; return (!e.in || inRings(e.in, u, v)) && !(e.shut && inRings(e.shut, u, v)); },
    /** the ground's height under him: the raised pieces' own, else the roadway's */
    floor(x, z) { const e = cell(x, z); if (e) { const u = x - e.x, v = z - e.z; for (const [y, rs] of e.up) if (inRings(rs, u, v)) return y; } return Z.ground; },
  };
}
