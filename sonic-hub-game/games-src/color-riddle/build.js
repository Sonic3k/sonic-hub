#!/usr/bin/env node
/* Puts the game together as one page:

     node build.js                 →  ../../public/games/color-riddle.html, where the portal serves it from
     node build.js --out <file>    →  the same page somewhere else
     node build.js --api <url>     →  a page that keeps its players with another save service ('' for this browser only)

   Everything is in the page: the typefaces (npm install first), the drawings, the sounds. The save client is the
   portal's own, read from sonic-hub-game-api. */
const fs = require('fs'), path = require('path');
const ROOT = __dirname, read = f => fs.readFileSync(path.join(ROOT, f), 'utf8'), SERVED = path.join(ROOT, '..', '..', 'public', 'games', 'color-riddle.html');
// the letters of Vietnamese too: a player may have a name with them
const FONTS = [['Josefin Sans', 'josefin-sans', 400], ['Josefin Sans', 'josefin-sans', 600], ['Josefin Sans', 'josefin-sans', 700], ['League Spartan', 'league-spartan', 600], ['League Spartan', 'league-spartan', 700]], SETS = { latin: 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD', vietnamese: 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB' };
const inScript = t => t.replace(/<\/script/gi, '<\\/script').replace(/<!--/g, '<\\!--');
function fonts() { return FONTS.flatMap(([family, pkg, weight]) => Object.entries(SETS).map(([set, range]) => { const f = path.join(ROOT, 'node_modules', '@fontsource', pkg, 'files', `${pkg}-${set}-${weight}-normal.woff2`); if (!fs.existsSync(f)) throw new Error(`${pkg} ${set} is not installed: run npm install here first`); return `@font-face{font-family:'${family}';font-weight:${weight};font-display:swap;src:url(data:font/woff2;base64,${fs.readFileSync(f).toString('base64')}) format('woff2');unicode-range:${range}}`; })).join('\n'); }
/** The page as text. api: where the players are kept. */
function page({ api = 'https://sonic-hub-game-api-production.up.railway.app' } = {}) {
  const src = fs.readdirSync(path.join(ROOT, 'src')).filter(f => f.endsWith('.js')).sort(), save = fs.readFileSync(path.join(ROOT, '..', '..', '..', 'sonic-hub-game-api', 'client', 'sonic-save.js'), 'utf8');
  const fill = { '/*STYLE*/': fonts() + '\n' + read('style.css'), '/*SCRIPT*/': inScript(`${save}\nconst CONFIG = ${JSON.stringify({ api, game: 'color-riddle' })};\n` + src.map(f => read('src/' + f).replace(/^if \(typeof module.*$/gm, '')).join('\n')) };
  let html = read('shell.html'); for (const mark in fill) { if (!html.includes(mark)) throw new Error('shell.html has lost its ' + mark); html = html.replace(mark, () => fill[mark]); } return html;
}
module.exports = page; module.exports.SERVED = SERVED;

if (require.main === module) { const arg = n => { const i = process.argv.indexOf(n); return i < 0 ? undefined : process.argv[i + 1]; }, out = path.resolve(arg('--out') || SERVED), html = page({ api: arg('--api') }); fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out, html); console.log(`built ${path.relative(process.cwd(), out)}, ${Math.round(Buffer.byteLength(html) / 1024)} KB`); }
