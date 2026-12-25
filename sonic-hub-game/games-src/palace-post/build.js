#!/usr/bin/env node
/* Puts the game together as one page (npm install first):

     node build.js                 →  ../../public/games/palace-post.html, where the portal serves it from
     node build.js --out <file>    →  the same page somewhere else
     node build.js --api <url>     →  a page that keeps its players with another save service ('' for this browser only)

   Everything is in the page: three.js, the typefaces, the levels, the sounds. The save client is the portal's own, read
   from sonic-hub-game-api. */
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { build } from 'esbuild';
const ROOT = path.dirname(fileURLToPath(import.meta.url)), read = f => fs.readFileSync(path.join(ROOT, f), 'utf8'); export const SERVED = path.join(ROOT, '..', '..', 'public', 'games', 'palace-post.html');
// the letters of Vietnamese too: a player may have a name with them
const FONTS = [['Caprasimo', 'caprasimo', 400, ['latin']], ['Be Vietnam Pro', 'be-vietnam-pro', 500, ['latin', 'vietnamese']], ['Be Vietnam Pro', 'be-vietnam-pro', 600, ['latin', 'vietnamese']]], SETS = { latin: 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD', vietnamese: 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB' };
const inScript = t => t.replace(/<\/script/gi, '<\\/script').replace(/<!--/g, '<\\!--');
const fonts = () => FONTS.flatMap(([family, pkg, weight, sets]) => sets.map(set => { const f = path.join(ROOT, 'node_modules', '@fontsource', pkg, 'files', `${pkg}-${set}-${weight}-normal.woff2`); if (!fs.existsSync(f)) throw new Error(`${pkg} ${set} is not installed: run npm install here first`); return `@font-face{font-family:'${family}';font-weight:${weight};font-display:swap;src:url(data:font/woff2;base64,${fs.readFileSync(f).toString('base64')}) format('woff2');unicode-range:${SETS[set]}}`; })).join('\n');
/** The page as text. api: where the players are kept. */
export async function page({ api = 'https://sonic-hub-game-api-production.up.railway.app', minify = true } = {}) {
  const r = await build({ entryPoints: [path.join(ROOT, 'src/app/main.js')], bundle: true, format: 'iife', target: 'es2021', minify, write: false, legalComments: 'none', logLevel: 'error' }), save = fs.readFileSync(path.join(ROOT, '..', '..', '..', 'sonic-hub-game-api', 'client', 'sonic-save.js'), 'utf8');
  const fill = { '/*STYLE*/': fonts() + '\n' + read('style.css'), '/*SCRIPT*/': inScript(`${save}\nconst CONFIG = ${JSON.stringify({ api, game: 'palace-post' })};\n/* three.js, https://threejs.org, MIT License */\n${r.outputFiles[0].text}`) };
  let html = read('shell.html'); for (const mark in fill) { if (!html.includes(mark)) throw new Error('shell.html has lost its ' + mark); html = html.replace(mark, () => fill[mark]); } return html;
}
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) { const arg = n => { const i = process.argv.indexOf(n); return i < 0 ? undefined : process.argv[i + 1]; }, out = path.resolve(arg('--out') || SERVED), html = await page({ api: arg('--api') }); fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out, html); console.log(`built ${path.relative(process.cwd(), out)}, ${Math.round(Buffer.byteLength(html) / 1024)} KB`); }
