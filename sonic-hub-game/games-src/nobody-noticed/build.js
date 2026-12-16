#!/usr/bin/env node
/* Puts the game together as one page:

     node build.js                 →  ../../public/games/nobody-noticed.html, where the portal serves it from
     node build.js --out <file>    →  the same page somewhere else
     node build.js --api <url>     →  a page that keeps its players with another save service ('' for this browser only)

   The pictures are beside it, in ../../public/games/nobody-noticed-art/ (made by art/render.py). The typefaces are
   carried in the page (npm install first). The save client is the portal's own, read from sonic-hub-game-api. */
const fs = require('fs'), path = require('path');
const ROOT = __dirname, read = f => fs.readFileSync(path.join(ROOT, f), 'utf8'), SERVED = path.join(ROOT, '..', '..', 'public', 'games', 'nobody-noticed.html');
const FONTS = [['Corben', 'corben', 700], ['Overlock', 'overlock', 400], ['Overlock', 'overlock', 700], ['Overlock', 'overlock', 900], ['Courier Prime', 'courier-prime', 400], ['Courier Prime', 'courier-prime', 700]];
const inScript = t => t.replace(/<\/script/gi, '<\\/script').replace(/<!--/g, '<\\!--');

function fonts() {
  return FONTS.map(([family, pkg, weight]) => { const f = path.join(ROOT, 'node_modules', '@fontsource', pkg, 'files', `${pkg}-latin-${weight}-normal.woff2`); if (!fs.existsSync(f)) throw new Error(`${pkg} is not installed: run npm install here first`); return `@font-face{font-family:'${family}';font-weight:${weight};font-display:swap;src:url(data:font/woff2;base64,${fs.readFileSync(f).toString('base64')}) format('woff2')}`; }).join('\n');
}
/** The page as text. api: where the players are kept. */
function page({ api = 'https://sonic-hub-game-api-production.up.railway.app' } = {}) {
  const src = fs.readdirSync(path.join(ROOT, 'src')).filter(f => f.endsWith('.js')).sort(), apart = { '/*__PAINT__*/': ['00-paint.js'], '/*__BRUSHWORK__*/': ['30-brushwork.js'] }, rest = src.filter(f => !Object.values(apart).flat().includes(f));
  const fill = {
    '/*__FONTS__*/': fonts(), '/*__CSS__*/': read('style.css'),
    '/*__SAVE__*/': inScript(fs.readFileSync(path.join(ROOT, '..', '..', '..', 'sonic-hub-game-api', 'client', 'sonic-save.js'), 'utf8')),
    '/*__PAINT__*/': inScript(read('src/00-paint.js')), '/*__BRUSHWORK__*/': inScript(read('src/30-brushwork.js')),
    '/*__JS__*/': inScript(`const CONFIG = ${JSON.stringify({ api, game: 'nobody-noticed' })};\n` + rest.map(f => read('src/' + f)).join('\n')),
  };
  let html = read('shell.html'); for (const mark in fill) { if (!html.includes(mark)) throw new Error('shell.html has lost its ' + mark); html = html.replace(mark, () => fill[mark]); } return html;
}
module.exports = page; module.exports.SERVED = SERVED;

if (require.main === module) {
  const arg = n => { const i = process.argv.indexOf(n); return i < 0 ? undefined : process.argv[i + 1]; }, out = path.resolve(arg('--out') || SERVED), html = page({ api: arg('--api') });
  fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out, html); console.log(`built ${path.relative(process.cwd(), out)}, ${Math.round(Buffer.byteLength(html) / 1024)} KB`);
}
