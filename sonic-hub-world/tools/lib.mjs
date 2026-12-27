// What the tools share: headless Chrome through Playwright (software WebGL), three.js served from node_modules in
// place of the CDN, and a built place page opened and ready. Run the tools from the module's folder, after a build.
//   PLACE=<id>      which place (default: the first under places/)
//   CHROME=<path>   the browser (default: /usr/bin/google-chrome)
//   PLAYWRIGHT=<dir with node_modules/playwright>   (default: this module's own, else /opt/npm-tools)
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';

export const PLACE = process.env.PLACE || fs.readdirSync('places').filter(d => fs.existsSync(`places/${d}/place.js`)).sort()[0];
export const pageFile = (place = PLACE) => path.resolve(`dist/places/${place}.html`);

function playwright() {
  for (const base of [process.env.PLAYWRIGHT, process.cwd(), '/opt/npm-tools'].filter(Boolean)) {
    try { return createRequire(path.join(base, 'node_modules') + '/')('playwright'); } catch { /* try the next */ }
  }
  throw new Error('Playwright not found: npm i -D playwright, or set PLAYWRIGHT to a folder that has it');
}

export async function launch() {
  const { chromium } = playwright();
  return chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', headless: true, args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox', '--enable-webgl'] });
}

/* The pages' own type (B3a). They take it from Google (Phudu, Be Vietnam Pro), which no test browser reaches: until 24/12/2026 every
   picture and every measure was of a NARROWER fallback face. The two addresses are answered here from npm's copies of the same faces
   (@fontsource/*, devDependencies). Answered, not put in as a style: the page's own <link> is what is tried — a family or a weight it
   does not ask for is missing here as it is on his telephone. */
const TYPE = 'node_modules/@fontsource', CSS_AT = 'https://fonts.googleapis.com/', FILE_AT = 'https://fonts.gstatic.com/';
/** what the two addresses would answer to this request, or null: { status, contentType, headers, body } */
export function typeAnswer(url) {
  const headers = { 'access-control-allow-origin': '*' };
  if (url.startsWith(CSS_AT)) {
    const css = new URL(url).searchParams.getAll('family').map(f => { const [name, w = 'wght@400'] = f.split(':'), pkg = name.toLowerCase().replace(/ /g, '-');
      return w.replace('wght@', '').split(';').map(n => fs.readFileSync(`${TYPE}/${pkg}/${n}.css`, 'utf8').replace(/url\(\.\/files\/([^)]+\.woff2)\)/g, `url(${FILE_AT}${pkg}/$1)`).replace(/,\s*url\(\.\/files\/[^)]+\.woff\)\s*format\('woff'\)/g, '')).join('\n'); }).join('\n');
    return { status: 200, contentType: 'text/css', headers, body: css };
  }
  if (url.startsWith(FILE_AT)) { const [pkg, f] = new URL(url).pathname.slice(1).split('/'); return { status: 200, contentType: 'font/woff2', headers, body: fs.readFileSync(`${TYPE}/${pkg}/files/${f}`) }; }
  return null;
}
/** waits until every face the page asks for is in, all its letters; throws if the page has not the two families */
export async function typeIn(page) {
  // (a bare harness of a check's own, a canvas and no words — the rooms' build-it-twice pages — has no type to wait for; a page with the interface has)
  if (await page.evaluate(() => !document.querySelector('#name, h1, .slip, link[href*="fonts.googleapis"]'))) return;
  const got = await page.evaluate(async () => { const F = [...document.fonts]; await Promise.all(F.map(f => f.load().catch(() => null))); await document.fonts.ready; return F.map(f => [f.family.replace(/['"]/g, ''), f.weight, f.status]); });
  const bad = got.filter(q => q[2] !== 'loaded'), miss = ['Phudu', 'Be Vietnam Pro'].filter(n => !got.some(q => q[0] === n && q[2] === 'loaded'));
  if (bad.length || miss.length) throw new Error(`the page's own type is not in: ${miss.length ? 'no ' + miss.join(', ') : ''} ${bad.map(q => q.join(' ')).join('; ')} (npm install; tools/lib.mjs)`);
}

/** Opens a place's page. o: { width, height, dpr (device pixels per CSS pixel), mobile, place, query ('?at=…'), hash ('#bep'), wait (for the place to be built), pause (stop its own frame loop), site (served as on the web though it fetches nothing: its links to other pages can be followed) } */
export async function open(browser, o = {}) {
  const { width = 1280, height = 720, dpr = 1, mobile = width < 700, place = PLACE, query = '', hash = '', wait = true, pause = true, site = false } = o;
  const three = fs.readFileSync('node_modules/three/build/three.module.min.js');
  const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: dpr, hasTouch: mobile, isMobile: mobile });
  const page = await ctx.newPage(); const logs = [];
  page.on('pageerror', e => logs.push('pageerror ' + e.message));
  page.on('console', m => { if (m.type() === 'error' && !/ERR_FAILED/.test(m.text())) logs.push('console ' + m.text()); });
  // a world fetches its data as it goes, which a page opened from a file may not: it is served from dist/ under a made-up address
  const world = site || fs.existsSync(`dist/world/${place}`), SITE = 'http://world.test/';
  const types = { html: 'text/html', json: 'application/json', js: 'text/javascript', svg: 'image/svg+xml' };
  await page.route('**/*', route => {
    const u = route.request().url();
    if (u.startsWith('file://')) return route.continue();
    if (u.endsWith('/three.module.min.js')) return route.fulfill({ status: 200, contentType: 'text/javascript', body: three });
    // (an address without .html is the page of that name, as on the site: Caddyfile try_files — a check may follow a link)
    if (u.startsWith(SITE)) { const f0 = path.resolve('dist', decodeURIComponent(new URL(u).pathname).replace(/^\/+/, '')), f = !fs.existsSync(f0) && fs.existsSync(f0 + '.html') ? f0 + '.html' : f0; return fs.existsSync(f) && fs.statSync(f).isFile() ? route.fulfill({ status: 200, contentType: types[f.split('.').pop()] || 'application/octet-stream', body: fs.readFileSync(f) }) : route.fulfill({ status: 404, body: 'not found' }); }
    const face = typeAnswer(u); if (face) return route.fulfill(face);
    return route.abort();
  });
  await page.goto((world ? `${SITE}places/${place}.html` : 'file://' + pageFile(place)) + query + hash);
  await typeIn(page);
  if (wait) {
    const ok = await page.waitForFunction(() => window.__world && window.__world.ready, null, { timeout: 120000 }).then(() => true).catch(() => false);
    if (!ok) { console.log('NOT READY'); console.log(logs.join('\n')); await browser.close(); process.exit(1); }
    if (pause) await page.evaluate(() => window.__world.pause(true));
  }
  return { page, ctx, logs };
}
