// The city's own numbers for the squares round the quarters, taken out of its packed files: node squares.mjs → osm/squares.json (lay.py: city)
import fs from 'fs'; import os from 'os'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const HERE = path.dirname(fileURLToPath(import.meta.url)), R = path.join(HERE, '../../../..'), D = path.join(R, 'places/ha-noi/world/city'), out = process.env.KHU_SRC || path.join(HERE, 'osm');
const open = path.join(os.tmpdir(), 'work-open.mjs'); fs.writeFileSync(open, fs.readFileSync(path.join(R, 'engine/city/work.js'), 'utf8').replace('  return {\n    async init(m) {', '  return {\n    raw: square,\n    async init(m) {'));
const { cityWork } = await import(pathToFileURL(open)), { ears } = await import(pathToFileURL(path.join(R, 'engine/city/ears.js')));
globalThis.fetch = async u => { const f = path.join(D, u); return fs.existsSync(f) ? { ok: true, arrayBuffer: async () => { const q = fs.readFileSync(f); return q.buffer.slice(q.byteOffset, q.byteOffset + q.byteLength); } } : { ok: false, status: 404 }; };
const W = cityWork(ears()), S = {}; await W.init({ base: '', kit: null, rules: {}, suns: [], index: JSON.parse(fs.readFileSync(path.join(D, 'index.json'))) });
for (let i = 11; i <= 21; i++) for (let j = -4; j <= 10; j++) { const t = await W.raw(i, j); if (t) S[i + '_' + j] = Object.fromEntries(Object.entries(t).map(([k, v]) => [k, ArrayBuffer.isView(v) ? Array.from(v) : v])); }
fs.mkdirSync(out, { recursive: true }); fs.writeFileSync(path.join(out, 'squares.json'), JSON.stringify(S)); console.log(Object.keys(S).length, 'squares');
