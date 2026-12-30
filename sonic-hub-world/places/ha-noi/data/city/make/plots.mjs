// node plots.mjs out.json : the ground of whoever builds on a plot of his own (../../../buildings, ../../../khu), for heights.py: a plot is level, however the streets round it climb
import fs from 'node:fs'; import { fileURLToPath } from 'node:url';
globalThis.document = { createElement: () => ({ getContext: () => new Proxy({}, { get: () => () => ({ data: [], addColorStop() {} }) }), style: {} }) }; globalThis.window = globalThis; globalThis.location = { search: '', href: 'http://x/' }; globalThis.navigator ??= {};
const at = f => import(fileURLToPath(new URL('../../../' + f, import.meta.url))), { BUILDINGS } = await at('buildings/index.js'), { QUARTERS = [] } = await at('khu/index.js'), rows = [];
for (const B of [...BUILDINGS, ...QUARTERS]) { const r = B.ring || (B.states && B.states[0].ring) || B.box, ring = Array.isArray(r && r[0]) ? r[0] : r; if (ring) rows.push({ id: B.id, ring }); }
fs.writeFileSync(process.argv[2], JSON.stringify(rows)); console.log(rows.length, 'plots');
