// The plots the city of Hà Nội has at a point: for whoever makes a building of its own there (README: "A building at its door").
//   node tools/plot.mjs <lat> <lon> [metres round it, default 25]      or, in the region's own metres:  node tools/plot.mjs x=<x> z=<z> [metres]
// For each house: its outline (`ring`, ready for the building's), its height, the street it looks on, the spot before its door and the heading he faces it at.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { cityWork } from '../engine/city/work.js';
import { ears } from '../engine/city/ears.js';

const A = 27.3 * Math.PI / 180, LAT = 21.0345 - 9.3 / 110574, LON = 105.8175 - 33.6 / 103904, KX = 103949, KZ = 110717.5, F0 = [5.70, 6.32];   // (data/city/make/frame.py)
export const toMetres = (lat, lon) => { const e = (lon - LON) * KX, s = (LAT - lat) * KZ; return [e * Math.cos(A) + s * Math.sin(A) + F0[0], -e * Math.sin(A) + s * Math.cos(A) + F0[1]]; };
export const toMap = (x, z) => { const a = x - F0[0], b = z - F0[1], e = a * Math.cos(A) - b * Math.sin(A), s = a * Math.sin(A) + b * Math.cos(A); return [LAT - s / KZ, LON + e / KX]; };
const KINDS = ['nhà ống', 'nhà tập thể', 'văn phòng, khách sạn', 'biệt thự', 'trường, cơ quan', 'nhà kho, mái tôn', 'nhà tháp', 'phố cổ', 'đình, chùa, nhà thờ'];

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [a, b, c] = process.argv.slice(2), dir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../places/ha-noi/world/city'); if (!b) { console.log('usage: node tools/plot.mjs <lat> <lon> [metres]'); process.exit(1); }
  const [x, z] = /^x=/.test(a) ? [+a.slice(2), +b.slice(2)] : toMetres(+a, +b), r = +(c || 25);
  globalThis.fetch = async u => { const f = path.join(dir, u); return fs.existsSync(f) ? { ok: true, arrayBuffer: async () => { const q = fs.readFileSync(f); return q.buffer.slice(q.byteOffset, q.byteOffset + q.byteLength); } } : { ok: false, status: 404 }; };
  const W = cityWork(ears()), index = JSON.parse(fs.readFileSync(path.join(dir, 'index.json'))); await W.init({ base: '', kit: null, rules: {}, suns: [], index });
  const list = await W.houses({ x, z, r }), f1 = v => +v.toFixed(1), at = toMap(x, z); console.log(`x ${f1(x)}, z ${f1(z)} · ${at[0].toFixed(6)}, ${at[1].toFixed(6)} · ${list.length} plots within ${r} m`);
  for (const q of list.slice(0, 40)) {
    const n = q.ring.length / 2; let best = null; for (let i = 0; i < n; i++) { const j = (i + 1) % n, l = Math.hypot(q.ring[2 * j] - q.ring[2 * i], q.ring[2 * j + 1] - q.ring[2 * i + 1]), w = q.faces[i] === 'street' ? 2 : q.faces[i] === 'lane' ? 1 : 0; if (w && (!best || w * 100 + l > best.w)) best = { w: w * 100 + l, i, j, l }; }
    let door = ''; if (best) { const [ax, az, bx, bz] = [q.ring[2 * best.i], q.ring[2 * best.i + 1], q.ring[2 * best.j], q.ring[2 * best.j + 1]], nx = (bz - az) / best.l, nz = -(bx - ax) / best.l, mx = (ax + bx) / 2, mz = (az + bz) / 2; door = ` · front ${f1(best.l)} m, stand at [${f1(mx + nx * 2)}, ${f1(mz + nz * 2)}] facing ${Math.round((Math.atan2(-nx, nz) * 180 / Math.PI + 360) % 360)}°`; }
    console.log(`${f1(q.d)} m · ${KINDS[q.kind]} · cao ${f1(q.h)} m · ${q.street || 'không tên phố'}${door}\n   ring: [${q.ring.map(f1).join(', ')}]`);
  }
}
