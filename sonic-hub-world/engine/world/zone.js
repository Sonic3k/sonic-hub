/* (run 10) The walk zones of a world — (A2) a list: world/zones.json says of each its id, its edge and the tiles it touches; its
   ground is a file of its own (world/zones/<id>.json, half a megabyte), fetched when he comes near on foot. Written by the place's data/walkzone.py from the baked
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
/** index: what zones.json holds; get(file) → a promise of a zone's own file */
export function makeZones(index, get) {
  const cells = new Map(), got = new Map(), list = index.map(z => { const xs = z.ring.filter((_, i) => i % 2 === 0), zs = z.ring.filter((_, i) => i % 2 === 1); return { ...z, box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)], loaded: null }; });
  let C = 50, ground = -0.02, gone = null;
  const cell = (x, z) => cells.get(Math.floor(x / C) + '_' + Math.floor(z / C));
  const at = (x, z) => list.find(q => x > q.box[0] && x < q.box[2] && z > q.box[1] && z < q.box[3] && inRings([q.ring], x, z)) || null;
  return {
    list, at, tileKeys: [...new Set(list.flatMap(z => z.tile_list.map(f => f.replace('.json', ''))))],
    /** the zone's ground, fetched once */
    load(id) {
      const q = list.find(z => z.id === id); if (!q) return Promise.resolve(null);
      if (!got.has(id)) got.set(id, get(q.file).then(Z => {
        C = Z.cell; ground = Z.ground;
        for (const [k, e] of Object.entries(Z.cells)) { const [i, j] = k.split('_').map(Number); cells.set(k, { x: i * C, z: j * C, in: e.in ? decode(e.in) : null, shut: e.shut ? decode(e.shut) : null, up: (e.up || []).map(([y, rs]) => [y, decode(rs)]) }); }
        q.loaded = { counts: Z.counts, tiles: Z.tiles }; return q;
      }).catch(() => { got.delete(id); return null; }));
      return got.get(id);
    },
    /** the zones whose edge comes within r metres of a point: asked for */
    near(x, z, r) { for (const q of list) if (!q.loaded && x > q.box[0] - r && x < q.box[2] + r && z > q.box[1] - r && z < q.box[3] + r) this.load(q.id); },
    /** is the ground at this point there, if it lies in a zone at all */
    ready(x, z) { const q = at(x, z); return !q || !!q.loaded; },
    /** inside a zone at all (its edge holds him) */
    has(x, z) { const e = cell(x, z); return !!e && (!e.in || inRings(e.in, x - e.x, z - e.z)); },
    /** (the page's) f(x, z): is what is closed at this point a building that did not stand there on the date shown? (layers.js) */
    unless(f) { gone = f; },
    /** may his middle stand here: in the zone and not in what is closed */
    free(x, z) { const e = cell(x, z); if (!e) return false; const u = x - e.x, v = z - e.z; return (!e.in || inRings(e.in, u, v)) && !(e.shut && inRings(e.shut, u, v) && !(gone && gone(x, z))); },
    /** the ground's height under him: the raised pieces' own, else the roadway's */
    floor(x, z) { const e = cell(x, z); if (e) { const u = x - e.x, v = z - e.z; for (const [y, rs] of e.up) if (inRings(rs, u, v)) return y; } return ground; },
  };
}
