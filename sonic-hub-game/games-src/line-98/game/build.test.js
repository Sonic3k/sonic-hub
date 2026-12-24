// node game/build.test.js — the page as it is built: what it carries, that its parts agree, and that the one the portal serves is this one.
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const ROOT = path.join(__dirname, '..'), read = f => fs.readFileSync(path.join(ROOT, f), 'utf8'), page = require('./build'), html = page();
let passed = 0; const test = (name, fn) => { try { fn(); passed++; } catch (e) { console.log('FAIL', name, '\n ', e.stack.split('\n').slice(0, 4).join('\n  ')); process.exitCode = 1; } };
const between = (a, b) => html.slice(html.indexOf(a) + a.length, html.indexOf(b, html.indexOf(a) + a.length)), files = (dir, end) => fs.readdirSync(path.join(__dirname, dir)).filter(f => f.endsWith(end)).sort();
const js = between('</script>\n<script>\n', '\n</script>\n</body>');

test('the page carries the rules as they are, and nothing is left unfilled', () => {
  assert.strictEqual(between('<script id="rules">', '</script>').trim(), read('engine/rules.js').trim()); assert.ok(!/__[A-Z]+__/.test(html), 'a mark was left unfilled');
});
test('its script is one that a browser will read', () => { assert.ok(js.length > 100000); assert.doesNotThrow(() => new vm.Script(js, { filename: 'page.js' })); });
test('the page needs nothing beside it but the portal\'s own mark, and talks to the save service alone', () => {
  const asked = [...html.slice(0, html.indexOf('<script')).matchAll(/(?:src|href)="([^"#][^"]*)"/g)].map(m => m[1]).filter(u => !u.startsWith('data:')); assert.deepStrictEqual(asked, ['/favicon.svg']);
  const sites = new Set([...html.matchAll(/https?:\/\/[a-z0-9.-]+/g)].map(m => m[0])); assert.deepStrictEqual([...sites], ['https://sonic-hub-game-api-production.up.railway.app']);
  assert.ok(html.includes('const CONFIG = {"api":"https://sonic-hub-game-api-production.up.railway.app","game":"line-98"};')); assert.ok(page({ api: '' }).includes('const CONFIG = {"api":"","game":"line-98"};'), 'built to keep its players in the browser alone, it still talks to a service');
});
test('it runs quietly: no eval, no words written to the console but errors', () => { const own = files('src', '.js').map(f => read('game/src/' + f)).join('\n'); assert.ok(!/\beval\(|new Function|console\.log/.test(own)); });

/** the looks as the page has them */
function looks() {
  const box = { Lines: require('../engine/rules'), location: { search: '' }, URLSearchParams, document: {}, crypto: globalThis.crypto, localStorage: { getItem: () => null }, matchMedia: () => ({ matches: false }), console };
  vm.runInNewContext(files('src', '.js').filter(f => /^(00|15|30|50|54|56|58.)-/.test(f)).map(f => read('game/src/' + f)).join('\n') + '\n;this.LOOKS = LOOKS;', box); return box.LOOKS;
}
test('there are eight looks, and each has all it takes: seven colours, letters, a voice, a picture for its button, its shaders', () => {
  const all = looks(); assert.strictEqual(all.length, 8); assert.strictEqual(new Set(all.map(l => l.key)).size, 8);
  for (const l of all) {
    assert.strictEqual(l.pal.length, 7, l.key); for (const c of [...l.pal, l.ink, l.faint, l.back, l.edge]) assert.match(c, /^#[0-9a-f]{6}$/, `${l.key}: ${c} is not a colour`);
    assert.ok(html.includes(`font-family:"Line ${l.type}"`), `${l.key}: no letters called ${l.type}`); assert.ok(files('chips', '.webp').includes(l.key + '.webp'), `${l.key} has no picture for its button`);
    for (const k of ['touch', 'land', 'no']) assert.ok(l.voice[k] && l.voice[k].hz && l.voice[k].gain && l.voice[k].parts.length, `${l.key} has no sound for ${k}`); assert.ok(l.voice.root && l.voice.note.parts.length, l.key + ' has no notes');
    const parts = [...read(`game/glsl/${l.glsl || l.key}.glsl`).matchAll(/^\/\/# (\w+)/gm)].map(m => m[1]); for (const need of ['surf', 'ball', 'shade', 'band', 'over']) assert.ok(parts.includes(need), `${l.key} does not say how to draw its ${need}`);
  }
});
test('every sign the game writes is in the letters of every look', () => {
  // the letters are cut down to these signs (tools/type.sh)
  assert.ok(read('tools/type.sh').includes('U+0020-007E,U+00D7,U+2019')); const said = [...read('game/shell.html').replace(/<style[\s\S]*?<\/style>|<!--[\s\S]*?-->/g, '').matchAll(/>([^<>]+)</g)].map(m => m[1]).filter(t => !/__/.test(t)).join('') + [...read('game/src/75-page.js').matchAll(/>([^<>`$]+)</g)].map(m => m[1]).join('');
  for (const ch of new Set(said.replace(/\s/g, ''))) assert.ok(/[\x20-\x7e×’]/.test(ch), `"${ch}" is not among the signs tools/type.sh keeps`);
});
test('the page the portal serves is the one these sources build', () => { assert.ok(fs.existsSync(page.SERVED), 'public/games/line-98.html is not there: npm run build'); assert.ok(fs.readFileSync(page.SERVED, 'utf8') === html, 'public/games/line-98.html is out of date: npm run build'); });
console.log(process.exitCode ? 'some tests failed' : `${passed} tests passed`);
