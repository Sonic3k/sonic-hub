/* The page the portal serves is the one these sources make. */
const assert = require('assert'), fs = require('fs'), page = require('../build.js');
const made = page(), served = fs.readFileSync(page.SERVED, 'utf8'); assert.strictEqual(served, made, 'the served page is behind its sources: run npm run build'); assert(!/__[A-Z]+__/.test(made), 'a mark was left unfilled');
for (const m of made.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)) new (require('vm').Script)(m[1]);
assert(/"game":"nobody-noticed"/.test(made) && /sonic-hub-game-api/.test(made)); const art = new Set([...made.matchAll(/nobody-noticed-art\/([\w-]+)\.webp/g)].map(m => m[1])); for (const a of art) assert(fs.existsSync(require('path').join(page.SERVED, '..', 'nobody-noticed-art', a + '.webp')), a);
console.log('build: the served page is up to date');
