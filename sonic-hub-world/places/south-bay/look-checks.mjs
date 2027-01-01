// South Bay in a look (engine/look.js; README: Looks): the world page drawn as Hoạt hình holds as the plain one does.
//   - opened with ?look=hoat-hinh it opens in it (its button pressed), drives 10 s and walks 5 s drawn in it, with no error
//   - every lit material drawn in a frame of it is drawn by its toon stand-in: none is left drawn the plain way (what is
//     drawn unlit — lamps, glows, the sky, the bright dots, a lit screen — keeps its own material, by the look's rule; listed by name)
//   - nothing turns black or goes: the picture is about as bright as the plain one, and has hardly more black in it
//   - the two buttons switch it both ways and the address follows; it holds through a jump, a door (the place inside is
//     drawn in it) and back out; the panel's links to other pages carry it
//   - what a frame costs in it, at three places (on the freeway, on Emerald by the home, on foot at the Amie stall): its calls
//     in all within 1.5 × the plain frame's (the world's and the cabin's; the sun's shadow, drawn now and then, apart in both)
// Run from the module's folder after a build: node places/south-bay/look-checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';

const LOOK = 'hoat-hinh', KEEP = /^(MeshBasicMaterial|ShaderMaterial|SpriteMaterial|PointsMaterial|LineBasicMaterial|LineDashedMaterial)$/;
const browser = await launch();
const results = []; const ok = (name, cond, extra = '') => { results.push(cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const open = (o = {}) => openPage(browser, { width: 640, height: 400, mobile: false, place: 'south-bay', ...o });

/* in the page: what one frame drew, material by material (three tells each object the material it is drawn with) */
const AUDIT = () => {
  const W = window.__world;
  window.__audit = (scenes, frame) => {
    const seen = new Map(), hooked = [];
    for (const sc of scenes) sc.traverse(o => { if (!o.isMesh && !o.isSprite && !o.isPoints && !o.isLine) return; hooked.push([o, o.onBeforeRender]); const own = o.onBeforeRender;
      o.onBeforeRender = function (r, s, c, g, m) { const k = m.type + '|' + (o.name || (o.parent && o.parent.name) || `${o.parent && o.parent.isScene ? 'scene' : 'group'}: ${o.geometry ? o.geometry.type : o.type}${m.uniforms && m.uniforms.uTop ? ' (the sky)' : ''}`); seen.set(k, (seen.get(k) || 0) + 1); if (m.userData && m.userData.plants && m.isMeshToonMaterial) (m.name === 'far trees' ? far : plants).add(m); return own.apply(this, arguments); }; });
    const plants = new Set(), far = new Set();   // (the trees near the eye; those far off, each one a picture turned to it: engine/world/woods.js)
    try { frame(); } finally { for (const [o, f] of hooked) o.onBeforeRender = f; }
    // a plant's stand-in keeps the plant's own program (its wind, its leaves lit through): built on a stand-in shader, it has both
    const program = m => { const sh = { uniforms: {}, vertexShader: '#include <common>\n#include <uv_vertex>\n#include <begin_vertex>\n#include <shadowmap_vertex>', fragmentShader: '#include <common>\n#include <map_pars_fragment>\n#include <normal_fragment_begin>\n#include <map_fragment>\n#include <emissivemap_fragment>\n#include <lights_fragment_maps>\n#include <lights_fragment_end>' }; m.onBeforeCompile(sh); return sh; };
    const wind = [...plants].map(m => { const sh = program(m); return !!sh.uniforms.uPlantTime && /uPlantTime/.test(sh.vertexShader) && /sway/.test(sh.vertexShader) && /uSoft/.test(sh.fragmentShader) && /indirectSpecular = vec3\( 0\.0 \)/.test(sh.fragmentShader); });
    // a far tree's keeps its own: the picture of its kind turned to the eye, and how each leaf of it faces
    const facing = [...far].map(m => { const sh = program(m); return !!sh.uniforms.uBox && /uBox\[/.test(sh.vertexShader) && /cameraPosition/.test(sh.vertexShader) && /tFarN/.test(sh.fragmentShader) && /uSoft/.test(sh.fragmentShader) && /indirectSpecular = vec3\( 0\.0 \)/.test(sh.fragmentShader); });
    const plain = [], kept = {}, toon = []; for (const [k, n] of seen) { const [type, name] = k.split('|'); if (type === 'MeshToonMaterial') toon.push(name); else if (/^MeshStandardMaterial|MeshPhysicalMaterial$/.test(type)) plain.push(`${name} (${type})`); else (kept[type] = kept[type] || new Set()).add(name); }
    return { toon: toon.length, plants: wind.length, wind: wind.filter(Boolean).length, far: facing.length, facing: facing.filter(Boolean).length, plain, kept: Object.fromEntries(Object.entries(kept).map(([t, s]) => [t, [...s]])) };
  };
  // brightness and the share of black, as the screen gets it
  window.__grab = () => {
    const cv = document.getElementById('scene'), c2 = document.createElement('canvas'), g = c2.getContext('2d', { willReadFrequently: true });
    W.draw(); W.draw(); c2.width = cv.width; c2.height = cv.height; g.drawImage(cv, 0, 0);
    const d = g.getImageData(0, 0, c2.width, c2.height).data; let s = 0, black = 0; const n = d.length / 4;
    for (let i = 0; i < n; i++) { const l = 0.2126 * d[i * 4] + 0.7152 * d[i * 4 + 1] + 0.0722 * d[i * 4 + 2]; s += l; if (l < 10) black++; }
    return { mean: s / n, black: black / n };
  };
};
const settle = async page => page.evaluate(async () => { const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)); for (let k = 0; k < 4; k++) { W.step(1 / 60); await wait(20); } for (let w = 0; w < 200 && !W.settled(2); w++) { W.step(1 / 60); await wait(50); } W.step(1 / 60); });
/* the three places a frame is counted at, and the two the plain picture is held to */
const PLACES = {
  freeway: async page => page.evaluate(async () => { const W = window.__world; W.from(null); await W.route('att-anza-1a'); W.setView('cabin'); W.at(W.routes().find(r => r.id === 'att-anza-1a').length / 2); }),
  emerald: async page => page.evaluate(async () => { const W = window.__world; W.from(null); await W.route('amie-hueoi'); W.setView('cabin'); W.at(200); }),
  'amie-stall': async page => page.evaluate(async () => { const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)); W.from(null); await W.goTo('amie-20710'); for (let k = 0; k < 40 && W.mode() !== 'foot'; k++) await wait(100); }),
};

{
  /* ── opened in the look: it drives and walks drawn in it ── */
  const { page, logs } = await open({ query: '?look=' + LOOK });
  await page.evaluate(AUDIT);
  const first = await page.evaluate(id => ({ look: window.__world.lookId(), pressed: document.getElementById('l-' + id).getAttribute('aria-pressed'), plain: document.getElementById('l-plain').getAttribute('aria-pressed'), url: new URLSearchParams(location.search).get('look'), words: [...document.querySelectorAll('#looks button')].map(b => b.textContent), under: !!document.querySelector('#side > #hours + #looks') }), LOOK);
  ok('opened with ?look=hoat-hinh, the page opens in it: its button pressed, the address keeps it; the two buttons under the hours say Chân thực and Hoạt hình', first.look === LOOK && first.pressed === 'true' && first.plain === 'false' && first.url === LOOK && first.words.join('|') === 'Chân thực|Hoạt hình' && first.under, JSON.stringify(first));
  const drive = await page.evaluate(async () => {
    const W = window.__world; W.setHour('sang'); await W.route('esa-att'); W.setView('cabin'); W.go(); const s0 = W.car().s;
    for (let k = 0; k < 600; k++) { W.step(1 / 60); if (k % 10 === 0) W.draw(); }
    return { m: W.car().s - s0, look: W.lookId(), cost: W.lookCost() };
  });
  ok('in the look the car drives 10 s, every tenth frame drawn in it, with no error', drive.m > 20 && drive.look === LOOK && drive.cost.calls > 0 && !logs.length, `${drive.m.toFixed(0)} m driven; ${logs.slice(0, 3).join(' | ') || 'no error'}`);
  await PLACES['amie-stall'](page); await settle(page);
  await page.focus('#scene'); await page.keyboard.down('KeyW');
  const walk = await page.evaluate(async () => { const W = window.__world, a = W.foot(); for (let k = 0; k < 300; k++) { W.step(1 / 60); if (k % 10 === 0) W.draw(); } const b = W.foot(); return { m: Math.hypot(b.x - a.x, b.z - a.z), mode: W.mode(), look: W.lookId() }; });
  await page.keyboard.up('KeyW');
  ok('in the look he walks 5 s at the Amie stall, drawn in it, with no error', walk.mode === 'foot' && walk.m > 1 && walk.look === LOOK && !logs.length, `${walk.m.toFixed(1)} m walked; ${logs.slice(0, 3).join(' | ') || 'no error'}`);

  /* ── every lit material drawn the look's way: at the three places, by day and by night, and from a tool's eye at a corner ── */
  const left = [], kept = {}; let toon = 0, plants = 0, wind = 0, far = 0, facing = 0;
  const audit = async (what) => { const a = await page.evaluate(() => { const W = window.__world, sc = [W.scene(), W.cabin().scene]; if (W.mode() === 'inside') sc.push(W.walker().scene()); return window.__audit(sc, () => W.draw()); }); toon += a.toon; plants += a.plants; wind += a.wind; far += a.far; facing += a.facing; left.push(...a.plain.map(p => what + ': ' + p)); for (const [t, ns] of Object.entries(a.kept)) for (const n of ns) (kept[t] = kept[t] || new Set()).add(n); };
  for (const hour of ['sang', 'toi']) {
    await page.evaluate(h => window.__world.setHour(h), hour);
    for (const [name, go] of Object.entries(PLACES)) { await go(page); await settle(page); await audit(`${name} ${hour}`); }
  }
  await page.evaluate(async () => { const W = window.__world; await W.route('amie-hueoi'); W.at(0); W.from([4320, 1.6, 9017], [4288, 1.2, 9003], 62); }); await settle(page); await audit('the corner of Amie and Emerald');
  await page.evaluate(() => window.__world.from(null));
  ok('every lit material drawn in a frame of the look is drawn by its toon stand-in (the tiles, the roads and their paint, the buildings, the sites, the cars, the plants with their wind, the cabin)', toon > 50 && !left.length, `${toon} drawn the toon way; ${left.length ? 'left plain: ' + [...new Set(left)].slice(0, 8).join(', ') : 'none left plain'}`);
  ok('the plants and palms near the eye are drawn by a stand-in that keeps their own program: the wind in their leaves, their leaves lit through', plants > 0 && wind === plants, `${wind} of ${plants} plant frames with the wind`);
  ok('the trees far off are drawn by a stand-in that keeps theirs: the picture of their kind turned to the eye, lit by how its leaves face', far > 0 && facing === far, `${facing} of ${far} far frames`);
  const exempt = Object.entries(kept).map(([t, s]) => `${t}: ${[...s].slice(0, 12).join(', ')}${s.size > 12 ? ` … (${s.size})` : ''}`);
  ok('what keeps its own material is only what is drawn unlit (lamps, glows, lit windows of light, the sky, the bright dots, screens): by the look\'s rule it takes the glow and the screen\'s curve with the rest', Object.keys(kept).every(t => KEEP.test(t)), exempt.join(' · '));

  /* ── nothing turns black or goes: about as bright as plain, hardly more black ── */
  const bright = [];
  for (const hour of ['sang', 'toi']) {
    await page.evaluate(h => window.__world.setHour(h), hour);
    for (const [name, go] of Object.entries(PLACES)) {
      await go(page); await settle(page);
      const r = await page.evaluate(id => { const W = window.__world; W.setLook(''); const p = window.__grab(); W.setLook(id); const l = window.__grab(); return { p, l }; }, LOOK);
      bright.push({ at: `${name} ${hour}`, ...r });
    }
  }
  const off = bright.filter(b => Math.abs(b.l.mean - b.p.mean) > Math.max(0.25 * b.p.mean, 6) || b.l.black > b.p.black + 0.03);
  ok('nothing turns black or goes: at each place, by day and by night, the look is within a quarter of the plain picture\'s brightness (6 levels of 255 where the night is all but black) and has at most 3 % more black', !off.length,
    bright.map(b => `${b.at} ${b.l.mean.toFixed(0)}/${b.p.mean.toFixed(0)} black ${(b.l.black * 100).toFixed(1)}/${(b.p.black * 100).toFixed(1)} %`).join(' · '));

  /* ── through a jump, a door and back out ── */
  await page.evaluate(h => window.__world.setHour(h), 'sang');
  const door = await page.evaluate(async id => {
    const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)), url = () => new URLSearchParams(location.search).get('look');
    const out = {}; await W.goTo('hueoi-2021'); for (let k = 0; k < 40 && W.mode() !== 'foot'; k++) await wait(100);
    out.jump = W.lookId() === id && url() === id;
    const d = W.doors().find(x => x.open && x.of && W.atlas().places.some(p => p.id === x.of)) || W.doors().find(x => x.open);
    if (!d) return { ...out, none: true };
    out.door = d.id; if (d.of) { await W.goTo(d.of); for (let k = 0; k < 40 && W.mode() !== 'foot'; k++) await wait(100); }
    out.entered = await W.enter(d.id, true); W.step(1 / 60);
    out.inside = W.mode() === 'inside' && W.lookId() === id && url() === id;
    out.audit = window.__audit([W.walker().scene()], () => W.draw());
    await W.leave(true); W.step(1 / 60); W.draw();
    out.back = W.mode() === 'foot' && W.lookId() === id && url() === id;
    return out;
  }, LOOK);
  ok('the look holds through a jump, through a door (the place inside drawn in it, every lit material the toon way) and back out; the address keeps it', door.jump && door.entered && door.inside && door.back && door.audit && door.audit.toon > 0 && !door.audit.plain.length,
    `jump ${door.jump}, in ${door.entered && door.inside}, out ${door.back} · door ${door.door}: ${door.audit ? `${door.audit.toon} drawn the toon way inside, ${door.audit.plain.length ? 'left plain: ' + door.audit.plain.slice(0, 5).join(', ') : 'none left plain'}` : 'no door'}`);
  const links = await page.evaluate(async id => { const W = window.__world; W.panel(true, 'regions'); await new Promise(f => setTimeout(f, 50)); const hs = [...document.querySelectorAll('#panel a[href^="/places/"]')].map(a => a.getAttribute('href')); W.panel(false); return { n: hs.length, all: hs.every(h => new URLSearchParams(h.split('?')[1]).get('look') === id), one: hs[0] || '' }; }, LOOK);
  ok('the panel\'s links to the pages of other regions and places carry the look', links.n > 0 && links.all, `${links.n} links, e.g. ${links.one}`);

  /* ── the buttons: both ways, the address follows ── */
  const turned = (page, want) => page.waitForFunction(w => window.__world.lookId() === w, want, { timeout: 60000 }).then(() => true).catch(() => false);
  await page.click('#l-plain'); const toPlain = await turned(page, '');
  const p1 = await page.evaluate(() => ({ url: new URLSearchParams(location.search).has('look'), pressed: document.getElementById('l-plain').getAttribute('aria-pressed') }));
  await page.click('#l-' + LOOK); const toLook = await turned(page, LOOK);
  const p2 = await page.evaluate(id => ({ url: new URLSearchParams(location.search).get('look'), pressed: document.getElementById('l-' + id).getAttribute('aria-pressed') }), LOOK);
  ok('the two buttons switch the look off and on again, and the address follows', toPlain && !p1.url && p1.pressed === 'true' && toLook && p2.url === LOOK && p2.pressed === 'true', JSON.stringify({ p1, p2 }));

  /* ── what a frame costs in each look, at the three places ── */
  const rows = [];
  for (const [name, go] of Object.entries(PLACES)) {
    await go(page); await settle(page);
    const c = await page.evaluate(id => {
      const W = window.__world; W.setLook('');
      let calls, tris, shadow = null;
      if (W.mode() === 'foot') { W.draw(); W.draw(); const i = W.info(); calls = i.calls; tris = i.tris; }   // (on foot a frame is one drawing, from his eyes)
      else { const plain = W.cost(); calls = plain.world.calls + (W.view() === 'cabin' ? plain.cabin.calls : 0); tris = plain.world.tris + (W.view() === 'cabin' ? plain.cabin.tris : 0); shadow = plain.shadow; }
      W.setLook(id); W.draw(); W.draw(); const l = W.lookCost();
      return { plain: { calls, tris, shadow }, look: l, dpr: W.info().dpr };
    }, LOOK);
    rows.push({ name, ...c });
  }
  for (const r of rows) console.log(`  ${r.name}: plain ${r.plain.calls} calls, ${(r.plain.tris / 1e6).toFixed(2)} M tris, 1 pass${r.name === 'amie-stall' ? '' : ' + the cabin'} · look ${r.look.total} calls (${r.look.calls} the scene's), ${(r.look.tris / 1e6).toFixed(2)} M tris, ${r.look.passes} passes, buffers ${r.look.targets.map(t => t.slice(0, 2).join('×') + (t[2] ? ' ' + t[2] : '')).join(', ')}`);
  ok('a frame in the look costs at most 1.5 × the plain frame\'s calls, at the three places (the triangles the same)', rows.every(r => r.look.total <= 1.5 * r.plain.calls && Math.abs(r.look.tris - r.plain.tris) <= 0.02 * r.plain.tris),
    rows.map(r => `${r.name} ${r.look.total}/${r.plain.calls} = ${(r.look.total / r.plain.calls).toFixed(2)}×`).join(' · '));
  /* ── (A1) the power lines are lines: from Emerald's roadway in three frames, each of the four wires on the
     crossarms between two poles, followed along its own curve (tilework.js: the arms, the sag) a pixel at a time: the picture
     with the wires and the one without differ there all the way — never a gap. (Drawn as thin as they are, they broke into dashes.) ── */
  const FRAMES = [{ eye: [4075, 1.6, 9018], look: [4150, 8, 9006], fov: 55, span: [4090.9, 9008.9, 4129.5, 9009.1] },          // the near span, 0.35 … 0.6 px thick
    { eye: [4155, 1.6, 9020], look: [4055, 9.5, 9008.5], fov: 24, span: [4022.8, 9007.8, 4090.9, 9008.9] },                      // one from 64 to 132 m off, 0.3 px (1/1/2027: with the trees as high as they are, crowns stood behind half of a wire from the old eye)
    { eye: [3790, 1.6, 9016], look: [3720, 9, 9009], fov: 40, span: [3740, 9008.6, 3700, 9008.6] }];                            // one on Emerald west of Hawthorne, 0.3 px
  const wire = { wires: 0, out: [] };
  for (const F0 of FRAMES) { const one = await page.evaluate(async ([id, F0]) => {
    const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)), eye = F0.eye, look = F0.look;
    W.setLook(id); W.setHour('sang'); await W.route('amie-hueoi'); W.at(0); W.from(eye, look, F0.fov); for (let k = 0; k < 6; k++) { W.step(1 / 60); await wait(20); } for (let k = 0; k < 200 && !W.settled(2); k++) { W.step(1 / 60); await wait(50); } W.step(1 / 60);
    const cv = document.getElementById('scene'), c2 = document.createElement('canvas'), g = c2.getContext('2d', { willReadFrequently: true }); c2.width = cv.width; c2.height = cv.height;
    const grab = () => { W.draw(); g.drawImage(cv, 0, 0); return g.getImageData(0, 0, c2.width, c2.height).data; };
    const ws = []; W.scene().traverse(o => { if (o.name === 'wires') ws.push(o); });
    const on = grab().slice(); for (const w of ws) w.visible = false; const off = grab().slice(); for (const w of ws) w.visible = true;
    const mt = ws[0].material; mt.depthTest = false; mt.needsUpdate = true; const over = grab().slice(); mt.depthTest = true; mt.needsUpdate = true; W.draw();   // (the wires drawn over everything: a point that shows here and not there lies behind a pole or a crown — hidden, no gap)
    const w = cv.width, h = cv.height, dif = (x, y, on) => { let m = 0; for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) { const q = 4 * ((y + j) * w + x + i); m = Math.max(m, Math.abs(on[q] - off[q]) + Math.abs(on[q + 1] - off[q + 1]) + Math.abs(on[q + 2] - off[q + 2])); } return m; };
    const f = [0, 1, 2].map(k => look[k] - eye[k]), fl = Math.hypot(...f), F = f.map(v => v / fl), Rl = Math.hypot(F[0], F[2]), R = [-F[2] / Rl, 0, F[0] / Rl], U = [-F[1] * F[0] / Rl, Rl, -F[1] * F[2] / Rl], K = h / 2 / Math.tan(F0.fov * Math.PI / 360);
    const px = P => { const d = P.map((v, k) => v - eye[k]), z = d[0] * F[0] + d[1] * F[1] + d[2] * F[2]; return [w / 2 + (d[0] * R[0] + d[2] * R[2]) / z * K, h / 2 - (d[0] * U[0] + d[1] * U[1] + d[2] * U[2]) / z * K, z]; };
    const out = [];
    for (const [x0, z0, x1, z1, a, b] of [[...F0.span, 0.03, 0.97]]) for (const [o, y0] of [[-1.05, 11.35], [1.05, 11.35], [-0.9, 10.05], [0.9, 10.05]]) {
      const L = Math.hypot(x1 - x0, z1 - z0), nx = -(z1 - z0) / L, nz = (x1 - x0) / L, sag = Math.max(0.3, 0.025 * L); let n = 0, hid = 0, miss = 0, run = 0, gap = 0, last = null, thin = 9;
      for (let t = a; t <= b; t += 0.0005) { const u = Math.max(4, Math.min(12, Math.round(L / 12))), i = Math.min(u - 1, Math.floor(t * u)), y = q => y0 - sag * 4 * q * (1 - q), Y = y(i / u) + (y((i + 1) / u) - y(i / u)) * (t * u - i), p = px([x0 + (x1 - x0) * t + nx * o, Y, z0 + (z1 - z0) * t + nz * o]), X = Math.round(p[0] - 0.5), V = Math.round(p[1] - 0.5);
        if (last && last[0] === X && last[1] === V) continue; last = [X, V]; if (X < 2 || V < 2 || X > w - 3 || V > h - 3) continue; const q = 4 * (V * w + X); if (off[q] + off[q + 1] + off[q + 2] < 330) continue;   /* (dark leaves behind it: a dark line is not to be seen there) */ n++; thin = Math.min(thin, 0.05 * K / p[2]); if (dif(X, V, over) < 40) { miss++; gap = Math.max(gap, ++run); } else { run = 0; if (dif(X, V, on) < 40) hid++; } }
      out.push({ n, hid, miss, gap, thin: +thin.toFixed(2) });
    }
    W.from(null); return { wires: ws.length, out };
  }, [LOOK, F0]); wire.wires += one.wires; wire.out.push(...one.out); }
  ok('the power lines are unbroken lines in the look: the four wires of three spans over Emerald, near and far, followed pixel by pixel against sky and pale walls, thinner than a pixel as they stand, none with a gap', wire.wires > 0 && wire.out.length === 12 && wire.out.every((o, i) => o.n > (i < 4 ? 100 : 40) && o.miss === 0 && o.hid < 0.5 * o.n && o.thin < 1), wire.out.map(o => `${o.n} px, ${o.miss} missed (longest gap ${o.gap}), ${o.hid} behind a pole or a tree, ${o.thin} px thick at the thinnest`).join(' · '));
  ok('no error the whole way', !logs.length, logs.slice(0, 5).join(' | '));
}
/* ── on a telephone, upright and on its side: the look's buttons under the hours, clear of the name and of the street's line ── */
for (const [w, h] of [[390, 844], [360, 740], [844, 390], [667, 375]]) {
  const { page, logs, ctx } = await open({ width: w, height: h, dpr: 2, mobile: true, query: '?look=' + LOOK });
  const r = await page.evaluate(async () => {
    const W = window.__world; document.getElementById('go').click(); await W.route('amie-hueoi'); W.go(); for (let k = 0; k < 40; k++) W.step(0.05); W.draw();
    const box = id => { const e = document.getElementById(id), b = e.getBoundingClientRect(); return b.width && b.height ? [b.left, b.top, b.right, b.bottom] : null; };
    const inner = id => { const e = document.getElementById(id), rs = [...e.children].filter(c => getComputedStyle(c).display !== 'none' && !c.hidden).map(c => c.getBoundingClientRect()).filter(b => b.width); return rs.length ? [Math.min(...rs.map(b => b.left)), Math.min(...rs.map(b => b.top)), Math.max(...rs.map(b => b.right)), Math.max(...rs.map(b => b.bottom))] : null; };
    const street = document.getElementById('street'), sr = document.createRange(); sr.selectNodeContents(street); const sb = sr.getBoundingClientRect();
    return { looks: box('looks'), hours: box('hours'), name: box('name'), street: street.textContent ? [sb.left, sb.top, sb.right, sb.bottom] : null, say: inner('say-row'), w: innerWidth };
  });
  const hit = (a, b) => a && b && a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
  const under = r.looks && r.hours && r.looks[1] >= r.hours[3] - 0.5 && Math.abs(r.looks[2] - r.hours[2]) < 1.5;
  ok(`telephone ${w} × ${h}: the look's buttons stand under the hours, clear of the name, the street's name and the line under it`, under && !hit(r.looks, r.name) && !hit(r.looks, r.street) && !hit(r.looks, r.say) && r.looks[2] <= r.w && !logs.length,
    `looks ${r.looks ? r.looks.map(Math.round).join(',') : '—'}; street ${r.street ? r.street.map(Math.round).join(',') : '—'}; line ${r.say ? r.say.map(Math.round).join(',') : '—'}`);
  await ctx.close();
}
/* ── on foot out in the walk zone, with the scooter's button and the line under the street's name (run 10), upright and wide ── */
for (const [w, h, dpr] of [[390, 844, 2], [1280, 720, 1]]) {
  const { page, logs, ctx } = await open({ width: w, height: h, dpr, mobile: w < 900, query: '?look=' + LOOK + '&at=2019-06-15T09:00' });
  await page.evaluate(AUDIT);
  const r = await page.evaluate(async () => {
    const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)), out = {};
    document.getElementById('go').click(); await W.goTo('amie-20710'); for (let k = 0; k < 40 && W.mode() !== 'foot'; k++) await wait(100);   await W.loadZones();
    let p = null; for (let rr = 4; rr < 60 && !p; rr += 2) for (let a = 0; a < 6.28 && !p; a += 0.3) { const x = 4290 + rr * Math.cos(a), z = 9016 + rr * Math.sin(a); if (W.zoneFree(x, z)) p = [x, z]; }
    W.footTo(p[0], p[1], 270, -4); for (let i = 0; i < 300 && !W.settled(2); i++) { W.step(0); await wait(50); } W.step(1 / 60); W.draw(); document.getElementById('arrive').classList.remove('on');
    const box = id => { const e = document.getElementById(id); if (!e || e.hidden) return null; const b = e.getBoundingClientRect(); return b.width && b.height ? [b.left, b.top, b.right, b.bottom] : null; };
    const street = document.getElementById('street'), sr = document.createRange(); sr.selectNodeContents(street); const sb = sr.getBoundingClientRect();
    const read = () => ({ looks: box('looks'), name: box('name'), street: street.textContent ? [sb.left, sb.top, sb.right, sb.bottom] : null, say: box('say'), ride: box('f-ride'), car: box('f-car'), rideWord: document.getElementById('f-ride').textContent });
    out.walk = read(); document.getElementById('f-ride').click(); W.step(1 / 60); W.draw(); out.ride = read(); out.drawn = window.__audit([W.scene()], () => W.draw()); out.look = W.lookId(); out.mode = W.mode();
    return out;
  });
  const hit = (a, b) => a && b && a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
  const clear = q => !!q.ride && !!q.looks && ['name', 'street', 'say', 'ride', 'car'].every(k => !hit(q.looks, q[k])) && !hit(q.ride, q.name);
  ok(`${w} × ${h}, on foot in the walk zone: the scooter's button, the line under the street's name and the look's buttons keep clear of one another, walking and riding; on the scooter the frame is still drawn the toon way`, clear(r.walk) && clear(r.ride) && r.walk.rideWord === 'Scooter' && r.ride.rideWord === 'Đi bộ' && r.look === LOOK && r.mode === 'foot' && r.drawn.toon > 20 && !r.drawn.plain.length && !logs.length,
    `looks ${r.walk.looks ? r.walk.looks.map(Math.round).join(',') : '—'}; Scooter ${r.walk.ride ? r.walk.ride.map(Math.round).join(',') : '—'}; line ${r.walk.say ? r.walk.say.map(Math.round).join(',') : '—'}; ${r.drawn.toon} drawn the toon way, ${r.drawn.plain.length} plain; ${logs.slice(0, 2).join(' | ')}`);
  await ctx.close();
}
await browser.close();
const bad = results.filter(r => !r).length;
console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`);
process.exit(bad ? 1 : 0);
