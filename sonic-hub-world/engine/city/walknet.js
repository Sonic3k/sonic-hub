/* Where one may walk in a building of many walls and floors: a net of cells of a quarter of a metre over its own ground, laid
   down with its shapes (places/ha-noi/buildings/van-mieu/data/make/walk.py) and turned as the building stands. A cell has up to
   three floors, one over the other; what comes and goes with the years (a pond, a rail, a stall) is a layer of its own.

     const net = await walknet(url)  →  { box, has(x, z), floor(x, z, y), setLayers(names) }

   The file: gzip of 'NETZ', the head's length, a JSON head, the codes (a byte a cell, 0: nothing to stand on).
     head: { cell: metres, at: [x, z] of the building's own zero, turn: degrees, u0, v0: where the net begins on its axes (u its east, v its north),
             w, h: cells, low, step: a code's height is low + step × code, box: [x0, z0, x1, z1] in the region's metres,
             layers: { name: { box: [c0, r0, c1, r1], lo: where its codes begin, hi: those of an upper floor, top: those of a third,
                               own: where its own ground is marked (there it takes the place of what lies under it, elsewhere it leaves it alone) | shut: it only closes cells } } } */
export async function walknet(url) {
  const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); let b = await r.arrayBuffer(); const u = new Uint8Array(b);
  if (u[0] === 0x1f && u[1] === 0x8b) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const n = new DataView(b).getUint32(4, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, n))), D = new Uint8Array(b, 8 + n), { cell, w, h, low, step } = H;
  const a = H.turn * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), [X0, Z0] = H.at;
  let lo = new Uint8Array(w * h), hi = new Uint8Array(w * h), top = null, shown = null;
  const cellAt = (x, z) => { const dx = x - X0, dz = z - Z0, p = Math.floor((dx * c - dz * s - H.u0) / cell), q = Math.floor((-dx * s - dz * c - H.v0) / cell); return p < 0 || q < 0 || p >= w || q >= h ? -1 : q * w + p; };
  /** what stands now: the layers named, one laid over the other in that order → whether the floors are others than they were (the first time: no) */
  function setLayers(names) {
    const k = names.filter(n => H.layers[n]).join(), first = shown === null; if (k === shown) return false; shown = k; const L = new Uint8Array(w * h), U = new Uint8Array(w * h), T = names.some(n => (H.layers[n] || {}).top != null) ? new Uint8Array(w * h) : null;
    for (const nm of names) {
      const l = H.layers[nm]; if (!l) continue; const [c0, r0, c1, r1] = l.box, m = c1 - c0;
      for (let q = r0; q < r1; q++) for (let p = c0; p < c1; p++) {
        const i = (q - r0) * m + p - c0, o = q * w + p;
        if (l.shut != null) { if (D[l.shut + i]) L[o] = 0; } else if (l.own == null ? D[l.lo + i] : D[l.own + i]) { L[o] = D[l.lo + i]; U[o] = l.hi != null ? D[l.hi + i] : 0; if (T) T[o] = l.top != null ? D[l.top + i] : 0; }
      }
    }
    lo = L; hi = U; top = T; return !first;
  }
  return {
    box: H.box, setLayers, names: Object.keys(H.layers),
    has(x, z) { const i = cellAt(x, z); return i >= 0 && (lo[i] > 0 || hi[i] > 0 || !!top && top[i] > 0); },
    /** the floor under somebody whose feet are at y: the highest he could step onto, else the lowest there is */
    floor(x, z, y = -1e9) { const i = cellAt(x, z); if (i < 0) return null; const A = lo[i] ? low + step * lo[i] : null, B = hi[i] ? low + step * hi[i] : null, C = top && top[i] ? low + step * top[i] : null; if (C !== null && (A === null && B === null || C <= y + 0.5)) return C; if (B !== null && (A === null || B <= y + 0.5)) return B; return A; },
  };
}
