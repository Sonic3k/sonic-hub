#!/usr/bin/env node
/* Puts the game together as one page that needs nothing beside it:

     node game/build.js                 →  ../../public/games/line-98.html, where the portal serves it from
     node game/build.js --out <file>    →  the same page somewhere else
     node game/build.js --api <url>     →  a page that keeps its players with another save service ('' for this browser only)

   Everything is in the page: the rules as engine/rules.js has them, the shaders, the letters (game/type, cut down to the
   signs the game writes), the small pictures of the looks (game/chips). The save client is the portal's own, read from
   sonic-hub-game-api. */
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..'), read = f => fs.readFileSync(path.join(ROOT, f), 'utf8'), SERVED = path.join(ROOT, '..', '..', 'public', 'games', 'line-98.html');
const inScript = text => text.replace(/<\/script/gi, '<\\/script').replace(/<!--/g, '<\\!--');
/** a shader without its remarks and the room round its lines; the names its parts go by stay */
const tight = text => text.split('\n').map(l => (/^\/\/# /.test(l) ? l : l.replace(/\s*\/\/.*$/, '').trim())).filter(Boolean).join('\n');
const files = (dir, end) => { const d = path.join(__dirname, dir); return fs.existsSync(d) ? fs.readdirSync(d).filter(f => f.endsWith(end)).sort() : []; };
const data = (file, kind) => `data:${kind};base64,${fs.readFileSync(path.join(__dirname, file)).toString('base64')}`;
/** the page as text */
function page({ api = 'https://sonic-hub-game-api-production.up.railway.app' } = {}) {
  const glsl = {}, chips = {}; for (const f of files('glsl', '.glsl')) glsl[f.slice(0, -5)] = tight(read('game/glsl/' + f)); for (const f of files('chips', '.webp')) chips[f.slice(0, -5)] = data('chips/' + f, 'image/webp');
  const letters = files('type', '.woff2').map(f => `@font-face{font-family:"Line ${f[0].toUpperCase() + f.slice(1, -6)}";font-display:swap;src:url(${data('type/' + f, 'font/woff2')}) format("woff2")}`).join('\n');
  const save = fs.readFileSync(path.join(ROOT, '..', '..', '..', 'sonic-hub-game-api', 'client', 'sonic-save.js'), 'utf8');
  const js = "(function () {\n'use strict';\n" + save + `\nconst CONFIG = ${JSON.stringify({ api, game: 'line-98' })};\nconst GLSL = ${JSON.stringify(glsl)};\nconst CHIPS = ${JSON.stringify(chips)};\n` + files('src', '.js').map(f => read('game/src/' + f)).join('\n') + '\n})();';
  const fill = { '/*__STYLE__*/': letters + '\n' + read('game/style.css'), '/*__RULES__*/': inScript(read('engine/rules.js')), '/*__JS__*/': inScript(js) };
  let html = read('game/shell.html');
  for (const mark in fill) { if (!html.includes(mark)) throw new Error('game/shell.html has lost its ' + mark); html = html.replace(mark, () => fill[mark]); }
  return html;
}
module.exports = page; module.exports.SERVED = SERVED;
if (require.main === module) {
  const arg = n => { const i = process.argv.indexOf(n); return i < 0 ? undefined : process.argv[i + 1]; }, out = path.resolve(arg('--out') || SERVED), html = page({ api: arg('--api') });
  fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out, html); console.log(`built ${path.relative(process.cwd(), out)}, ${Math.round(Buffer.byteLength(html) / 1024)} KB`);
}
