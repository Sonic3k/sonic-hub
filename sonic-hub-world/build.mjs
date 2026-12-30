// Builds the site into dist/:
//   places/<id>.html   one self-contained page per place (its script inline; three.js comes from the CDN)
//   world/<id>/…       the data a place fetches once its page is up (places/<id>/world/): what a world loads as the eye
//                      moves (written by its data/world.py), a room's cloth and light (places/avida-cebu-t2)
//                      a world is a place whose meta says engine: 'world' (engine/world/app.js runs it)
//   index.html         the list of places
//   places.json        the same list as data, for Sonic Hub's Portal (served with CORS, see Caddyfile)
// usage: node build.mjs [--min]
import { build } from 'esbuild';
import fs from 'fs';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';
import { eraOf, eraCss } from './engine/eras.js';
import { HUB } from './engine/hub.js';
import { ATLAS, withBaked, LEVEL, sayTimes, spansOf, sayWhen, usualWhen, yearOf, yearsOf, stagesOf, momentFor, dateOf } from './engine/atlas.js';

const root = path.dirname(fileURLToPath(import.meta.url));
const at = (...p) => path.join(root, ...p);
const min = process.argv.includes('--min');
// three is imported by its full address, so the page needs no import map (older phone browsers have none)
const THREE_URL = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js';

const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fill = (tpl, vars) => tpl.replace(/\{\{(\w+)\}\}/g, (m, k) => { if (!(k in vars)) throw new Error(`the template asks for {{${k}}}, which nothing provides`); return vars[k]; });

/** a place whose days fall into phases (meta.phases): a button for each, in place of the years */
const phasesSlip = PH => `<div id="years" class="slip">
    <p id="phase-of"><span>Giai đoạn</span><output id="phase-out">${esc(PH[0].name)}</output></p>
    <div id="phases" role="group" aria-label="Giai đoạn">${PH.map(p => `<button type="button" data-phase="${esc(p.id)}" aria-pressed="false" title="${esc(`${p.name} · ${p.label}`)}">${esc(p.tick)}</button>`).join('')}</div>
  </div>`;
/** the years under the slider: every year when they fit, else only the two ends */
function yearsSlip(Y) {
  if (!Y || Y.to <= Y.from) return '';
  const n = Y.to - Y.from, all = n <= 9;
  const ticks = [];
  for (let y = Y.from; y <= Y.to; y++) if (all || y === Y.from || y === Y.to) ticks.push(`<span data-y="${y}">${y === Y.from || y === Y.to ? y : String(y).slice(2)}</span>`);
  return `<div id="years" class="slip">
    <label for="year"><span>Năm</span><output id="year-out" for="year">${Y.start}</output></label>
    <input type="range" id="year" min="${Y.from}" max="${Y.to}" step="1" value="${Y.start}">
    <div id="ticks" aria-hidden="true">${ticks.join('')}</div>
  </div>`;
}

/** a place's rooms as an outline, fitted into its own box (metres → a viewBox in centimetres) */
function planOf(rooms) {
  if (!rooms || !rooms.length) return null;
  const x0 = Math.min(...rooms.map(r => r.x0)), z0 = Math.min(...rooms.map(r => r.z0)), x1 = Math.max(...rooms.map(r => r.x1)), z1 = Math.max(...rooms.map(r => r.z1));
  const cm = v => Math.round(v * 100);
  return { box: [cm(x1 - x0), cm(z1 - z0)], rooms: rooms.map(r => [cm(r.x0 - x0), cm(r.z0 - z0), cm(r.x1 - r.x0), cm(r.z1 - r.z0)]) };
}
const planSvg = p => (p ? `<svg viewBox="-4 -4 ${p.box[0] + 8} ${p.box[1] + 8}" preserveAspectRatio="xMaxYMin meet" aria-hidden="true">${p.rooms.map(([x, y, w, h]) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" vector-effect="non-scaling-stroke"/>`).join('')}</svg>` : '');

async function buildPlace(id, tpls) {
  const meta = (await import(pathToFileURL(at('places', id, 'meta.js')).href)).default;
  if (meta.id !== id) throw new Error(`places/${id}/meta.js says its id is "${meta.id}"`);
  const world = meta.engine === 'world', tpl = world ? tpls.world : tpls.place;
  const roads = at('places', id, 'world', 'routes.json'), onFoot = world && fs.existsSync(roads) && !JSON.parse(fs.readFileSync(roads, 'utf8')).length;
  if (fs.existsSync(at('places', id, 'world'))) fs.cpSync(at('places', id, 'world'), at('dist', 'world', id), { recursive: true });
  const r = await build({
    stdin: { contents: `import place from './places/${id}/place.js';\nimport { run } from './engine/${world ? 'world/' : ''}app.js';\nrun(place);\n`, resolveDir: root, loader: 'js' },
    bundle: true, format: 'esm', external: ['three'], minify: min, write: false, target: 'es2020', legalComments: 'none',
  });
  const src = r.outputFiles[0].text;
  if (!/from\s*["']three["']/.test(src)) throw new Error('no import of three found');
  const js = src.replace(/from\s*["']three["']/g, 'from"' + THREE_URL + '"').replace(/<\/script/g, '<\\/script');
  const Y = meta.years || null, span = Y ? (Y.to > Y.from ? `${Y.from}–${Y.to}` : String(Y.from)) : '';
  const html = fill(tpl, {
    era: eraOf(Y ? Y.start : new Date().getFullYear()).key,
    era_css: eraCss(),
    page: esc(`${meta.title}${span ? ' ' + span : ''}`),
    title: esc(meta.title), sub: esc(meta.sub), sub_span: esc([meta.sub, span].filter(Boolean).join(' · ')),
    intro: esc(meta.intro), credit: meta.credit ? `<p class="credit">${esc(meta.credit)}</p>` : '', aria: esc(meta.aria || meta.title + '.'),
    hours: meta.hours.map((h, i) => `<button type="button" id="h-${esc(h.id)}" aria-pressed="${i === 0}">${esc(h.label)}</button>`).join(''),
    hours_hidden: meta.hours.length > 1 ? '' : ' hidden', hours_many: meta.hours.length > 3 ? ' class="many"' : '',
    // what the place calls the spots he can be put at (meta.spots, one word or two): rooms, unless it says otherwise
    spots: esc(meta.spots || 'Phòng'), spots_list: esc('Các ' + (meta.spots || 'Phòng').toLowerCase()),
    years: meta.phases ? phasesSlip(meta.phases) : yearsSlip(Y),
    // (a seat, `still`: nothing is said of walking, and the button that closes the slip says that it closes it)
    keys: meta.still ? 'Kéo để nhìn quanh, hoặc dùng phím mũi tên.' : 'Kéo để nhìn quanh, chạm sàn để đi tới, hoặc dùng phím mũi tên.',
    hint: meta.still && meta.dots === false ? 'Kéo để nhìn quanh' : meta.still ? 'Kéo để nhìn quanh · chạm chấm sáng để xem' : 'Kéo để nhìn quanh · chạm sàn để đi tới · ngón trái đẩy để đi · chạm chấm sáng để xem',
    walk: meta.still ? 'Đóng' : 'Tự đi',
    // (a world with no route is walked only: how one walks is said there, not how a phone is held at the wheel)
    how_on: onFoot ? ' class="on"' : '', how: onFoot ? 'Kéo để nhìn quanh · chạm chỗ muốn tới để đi · ngón trái đẩy để đi · chạm chấm sáng để xem' : 'Xoay ngang điện thoại thì nhìn đường rộng hơn; để dọc thì thấy cả vô-lăng lẫn màn hình.',
  }).replace('/*__BUNDLE__*/', () => js);
  fs.writeFileSync(at('dist', 'places', `${id}.html`), html);
  console.log(`dist/places/${id}.html`, (html.length / 1024).toFixed(1) + ' KB');
  const era = eraOf(Y ? Y.start : new Date().getFullYear());
  return { id, title: meta.title, sub: meta.sub, kind: meta.kind || '', where: meta.where || '', years: Y ? { from: Y.from, to: Y.to } : null, span, blurb: meta.blurb || '', path: `/places/${id}`, era: { paper: era.paper, ink: era.ink }, plan: planOf(meta.plan), tz: meta.tz || 0 };
}

fs.rmSync(at('dist'), { recursive: true, force: true });
fs.mkdirSync(at('dist', 'places'), { recursive: true });
const tpls = { place: fs.readFileSync(at('engine', 'page.html'), 'utf8'), world: fs.readFileSync(at('engine', 'world', 'page.html'), 'utf8') };
const ids = fs.readdirSync(at('places')).filter(d => fs.existsSync(at('places', d, 'place.js'))).sort();
const places = [];
for (const id of ids) places.push(await buildPlace(id, tpls));
// oldest first: the list reads as a life
places.sort((a, b) => (a.years ? a.years.from : 9999) - (b.years ? b.years.from : 9999) || a.title.localeCompare(b.title, 'vi'));

/* the list page from the atlas: its regions, and under each its places — one card a place (never one per scene or per
   route): its times, what it was, how far it is built, "Tới đó" (its region's page at that place, at a full moment: its
   usual date — its inside's first day, else the first day of its longest time) and, where it has an inside, "Vào thẳng"
   (the scene's own page, at the same date, or the place's first day in the nearest of the scene's years) */
const built = new Map(places.map(p => [p.id, p]));
for (const R of ATLAS.regions) if (R.page) { const f = path.join(root, 'places', R.page, 'world', 'places.json'); if (fs.existsSync(f)) withBaked(JSON.parse(fs.readFileSync(f, 'utf8'))); }   // (the spots a region's bake found: a place at level 1 is reached there too)
const span = p => { const l = stagesOf(p); return l.length ? [yearOf(l[0].from), Math.max(...l.map(t => yearOf(t.to)))] : null; }, yearsOfPlace = p => (span(p) ? span(p).join('–') : sayTimes(p));      // (a place built as it was in several years: those)
function card(p, R) {
  const scene = (p.inside || []).map(i => built.get(i.scene)).find(Boolean), d = usualWhen(p), y = d ? yearOf(d) : null, era = eraOf(y || 2019);
  const world = R.page && built.get(R.page), tz = world ? (world.tz || 0) : 0;
  const goTo = R.page && p.level >= 1 && (p.spots || []).length && d ? `/places/${R.page}?at=${encodeURIComponent(momentFor(p, d, 9, 47, tz))}&to=${p.id}` : null;
  const sy = scene && scene.years && y != null ? Math.max(scene.years.from, Math.min(scene.years.to, y)) : y;   // (the scene's own years hold its page)
  const enter = scene && d ? `${scene.path}?at=${encodeURIComponent(momentFor(p, sy === y ? d : sy, 9, 47, tz))}` : null;
  const what = p.what || spansOf(p).map(t => t.what).filter((v, i, a) => a.indexOf(v) === i).concat((p.times || []).length && span(p) ? 'xem được qua các năm từ ' + span(p).join(' tới ') : []).join('; ');
  return `<li class="place${p.level < 1 ? ' unbuilt' : ''}" style="--c:${era.ink};--p:${era.paper}">
      <span class="face">${planSvg(scene && scene.plan)}<span class="yrs">${esc(yearsOfPlace(p))}</span><b>${esc(p.short || p.name)}</b></span>
      <span class="body">
        <span class="where">${esc([p.kind, p.address].filter(Boolean).join(' · '))}</span>
        <span class="sub">${esc(what)}</span>
        <span class="level">${esc(LEVEL[p.level] || '')}</span>
        ${scene ? `<span class="blurb">${esc(scene.blurb)}</span>` : ''}
        <span class="acts">${goTo ? `<a class="go" href="${goTo}">Tới đó</a>` : ''}${enter ? `<a class="go alt" href="${enter}">Vào thẳng</a>` : ''}</span>
      </span>
    </li>`;
}
const began = p => { const t = spansOf(p)[0]; return t ? dateOf(t.from).y : 9999; };
const regions = ATLAS.regions.map(R => {
  const ps = ATLAS.places.filter(p => p.region === R.id && (!R.stands || p.level > 1)).sort((a, b) => b.level - a.level || began(a) - began(b)), more = R.stands ? ATLAS.places.filter(p => p.region === R.id && p.level === 1) : [];      // (a city that stands whole: its many corners in a line of links, not a card each)
  const ys = yearsOf(R);
  return `<section class="region"><h2>${esc(R.name)}</h2><p class="rsub">${esc(ys.length ? `${ys[0]}–${ys[ys.length - 1]}` : '')}${R.page ? '' : ' · chưa có đường phố, chỉ có bên trong'}</p>
    <ul class="places">
    ${ps.map(p => card(p, R)).join('\n    ')}
    </ul>${more.length ? `\n    <p class="rsub">Đứng trên phố, cả thành phố như tháng ${sayWhen(R.stands.as)}:</p>\n    <p class="more">${more.map(p => `<a href="/places/${R.page}?to=${p.id}">${esc(p.short || p.name)}</a>`).join('')}</p>` : ''}</section>`;
}).join('\n  ');
fs.writeFileSync(at('dist', 'index.html'), fill(fs.readFileSync(at('site', 'index.html'), 'utf8'), { regions, hub: HUB, count: String(ATLAS.places.length) }));
// places[] stays what the hub's Portal reads (the built pages, each with its plan); atlas adds the organisation
fs.writeFileSync(at('dist', 'places.json'), JSON.stringify({ version: 1, name: 'Nơi chốn', places: places.map(({ span, tz, ...p }) => p),
  atlas: { regions: ATLAS.regions.map(r => ({ id: r.id, name: r.name, page: r.page, years: yearsOf(r), start: r.start })), places: ATLAS.places.map(p => ({ id: p.id, region: p.region, name: p.name, kind: p.kind, level: p.level, times: (p.times || []).map(t => ({ from: t.from, to: t.to, what: t.what })) })) } }) + '\n');
for (const f of fs.readdirSync(at('site'))) if (f !== 'index.html') fs.copyFileSync(at('site', f), at('dist', f));
console.log('dist/index.html ·', places.length, 'place(s):', places.map(p => p.id).join(', '));
