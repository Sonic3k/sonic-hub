/* His studio on the 23rd storey of Avida Towers Cebu, Tower 2 — 19 November 2020 to 6 March 2021: the place as the
   engine sees it — where things are (plan.js), how it is lit at the Cebu world's three hours, the tour, how it is
   built (room.js: the shell; things.js: the kitchenette, the bed, the furniture, what he worked with and what says he
   lived there, made of the shapes in shapes.js), and what comes after the page: the cloth (linen.js), what the window
   looks out on (outlook.js: his own pictures; view.js: the city drawn from the map), the room's own light (lit.js). It is
   a place of its own (its own page) and a place entered from the world (by Tower 2's lobby door on I. Villa Street):
   see the README's contract "Adding an inside". Nothing is made when this file is read. */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { PHASE, FIRST } from './phases.js';
import { mats, buildShell, buildDoor } from './room.js';
import { buildThings } from './things.js';
import { buildView, FRAME, FOG } from './view.js';
import { buildOutlook } from './outlook.js';
import { createLight } from './lit.js';
import { readCloth, linenMats, hangLinen } from './linen.js';
import { card, notes, sayYear } from './cards.js';

const { W, H, DK, DD, WIN, DOOR, TABLE, TV, BED, LAMP, FLUSH, KITCHEN } = P;

/* The sun over Cebu on 5/3/2021, as the world has it (places/cebu/place.js: SUN — the checks hold the two equal): at 7:45
   at 102°, 25° up; at 17:30 at 263°, 5° up. The room's own north is its window (FRAME.axis, 22.4° on the compass), so
   each bearing is turned by that much. The window looks away from both suns: no sunlight comes in, his pictures agree. */
export const SUN_AT = { sang: [102, 25], chieu: [263, 5], toi: [200, 55] };
const dir = (az, alt) => { const a = (az - FRAME.axis) * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const SUN = { sang: dir(...SUN_AT.sang), chieu: dir(...SUN_AT.chieu), toi: dir(...SUN_AT.toi) };

const light = {
  sun: SUN.sang,
  outdoor: true,
  shadow: { center: [W / 2, 1.5, DD / 2], left: -7, right: 7, top: 7, bottom: -7, near: 1, far: 70, back: 34 },
  /* the lamp of woven shades, the round light by the kitchenette, the corridor's */
  lamps: { tran: [LAMP[0], H - 0.5, LAMP[1], 8], den: [FLUSH[0], H - 0.15, FLUSH[1], 6], hanh: [DOOR.x0 + 0.08, 1.4, DD - 0.32, 3.5], ngay: [(WIN.x0 + WIN.x1) / 2, 1.45, -1.3, 14] },
  hours: {
    sang: {
      sky: { top: '#5f95d6', mid: '#a9c5e1', horizon: '#dfe6ea', ground: '#7d7a72', sun: '#fff6e0', glow: '#fff2d8', stars: 0, clouds: [0.52, '#f7f7f4', '#a6aeb7'] },
      sun: ['#fff1dc', 2.6], hemi: ['#e2e6e8', '#b8b0a0', 0.62], room: ['#f1efe8', '#e6dfce', '#d5c19c', '#ffffff'], env: 0.34, exposure: 1.0,
      fog: FOG.sang, lamps: { tran: ['#fff1d6', 0], den: ['#f4f6ff', 0], hanh: ['#fff1d6', 0], ngay: ['#eef2f8', 40] }, lit: false,
    },
    chieu: {
      dir: SUN.chieu,
      sky: { top: '#4f7fc0', mid: '#c2b8ba', horizon: '#ffcc94', ground: '#6a5f55', sun: '#fff0c8', glow: '#ff9d4f', stars: 0, clouds: [0.42, '#ffd9b0', '#8f8794'] },
      sun: ['#ffb36a', 3.2], hemi: ['#c4c8da', '#a08a74', 0.6], room: ['#e6dccd', '#dccdb6', '#c9b08a', '#ffcf98'], env: 0.34, exposure: 1.06,
      fog: FOG.chieu, lamps: { tran: ['#ffe2b8', 1.4], den: ['#f4f6ff', 0], hanh: ['#ffe2b8', 0], ngay: ['#ffdcb4', 26] }, lit: false,
    },
    toi: {
      dir: SUN.toi,
      sky: { top: '#0a1124', mid: '#1b2238', horizon: '#5e4a4c', ground: '#0c0b0d', sun: '#000000', glow: '#000000', stars: 0.35, clouds: [0.3, '#3a3540', '#16151c'] },
      sun: ['#9fb4ff', 0.1], hemi: ['#575a64', '#463d31', 0.56], room: ['#3a3530', '#2e2a26', '#1f1a15', '#ffc788'], env: 0.12, exposure: 1.12,
      fog: FOG.toi, lamps: { tran: ['#ffe2bc', 9], den: ['#eef1ff', 16], hanh: ['#ff9a4a', 2], ngay: ['#8090b0', 0] }, lit: true,
    },
  },
};

/** the same in a phase whose lamp of woven shades did not burn (the evening he came: phases.js) */
const lightIn = now => (now.lamp ? light : { ...light, hours: Object.fromEntries(Object.entries(light.hours).map(([k, h]) => [k, { ...h, lamps: { ...h.lamps, tran: [h.lamps.tran[0], 0], den: [h.lamps.den[0], h.lamps.den[1] * 1.35] } }])) });
const phaseOf = id => (PHASE[id] ? id : FIRST);

/* The tour: in at the door, down the corridor into the room and to the window, out of it, the bed, the table he worked
   at, the television, the kitchenette, back to the door. */
const V = P.VIEWS;
const tour = [
  { p: V.cua.pose.slice(0, 3), h: V.cua.pose[3], pitch: V.cua.pose[4], t: 0.01, cut: true, label: 'Cửa vào' },
  { p: V.cua.pose.slice(0, 3), h: V.cua.pose[3], pitch: V.cua.pose[4], t: 2.4 },
  { p: [2.55, P.E, 4.6], h: 345, pitch: -5, t: 3.6 },
  { p: [2.4, P.E, 2.2], h: 352, pitch: -4, t: 3.6 },
  { p: V['cua-so'].pose.slice(0, 3), h: V['cua-so'].pose[3], pitch: V['cua-so'].pose[4], t: 2.8, label: 'Cửa sổ' },
  { p: [2.3, P.E, 0.75], h: 8, pitch: -22, t: 3.4 },
  { p: [2.3, P.E, 0.75], h: 300, pitch: -12, t: 3.0 },
  { p: V.giuong.pose.slice(0, 3), h: V.giuong.pose[3], pitch: V.giuong.pose[4], t: 3.2, label: 'Giường' },
  { p: V.ban.pose.slice(0, 3), h: V.ban.pose[3], pitch: V.ban.pose[4], t: 3.4, label: 'Bàn làm việc' },
  { p: V.tivi.pose.slice(0, 3), h: V.tivi.pose[3], pitch: V.tivi.pose[4], t: 3.0, label: 'Tivi' },
  { p: [1.6, P.E, 3.4], h: 215, pitch: -14, t: 3.4, label: 'Bếp' },
  { p: [2.62, P.E, 4.8], h: 180, pitch: -4, t: 3.2 },
  { p: [2.64, P.E, 6.0], h: 180, pitch: -4, t: 2.6, label: 'Cửa ra' },
];

export default {
  meta,
  views: P.VIEWS,
  start: 'cua',
  bounds: P.BOUNDS,
  /* the camera reaches the city's far edge (some 4 km off); its near plane a little out, for the depth of what is far */
  near: 0.08, far: 5000,
  speed: 1.3, tapRange: 7,
  light, lightOf: id => lightIn(PHASE[phaseOf(id)]), tour, card, notes, sayYear,

  /** Builds the studio as it stood in a phase of his stay (meta.js, phases.js) and its view into the scene (and again after the world disposed it: nothing kept between builds). */
  build({ scene, shared, ctx, renderer, phase }) {
    const id = phaseOf(phase), now = PHASE[id], light = lightIn(now), m = mats(now), b = new Builder(shared);
    buildShell(b, m, ctx, scene, now);
    const life = buildThings(b, scene, shared, now); buildDoor(m, scene, ctx, now.ajar);
    b.build(scene); for (const o of scene.children) if (o.material && o.material.name === 'padCloth') o.userData.near = 0.014;          // (the mouse's pad lies so close to the table that it has the table's own light: lit.js)
    /* the bright dots: the door out, the window, his table, the television, the bed, the kitchenette */
    ctx.hot.push({ id: 'ra-ngoai', pos: [(DOOR.x0 + DOOR.x1) / 2, 1.45, DD - 0.08], r: 0.5 });
    ctx.hot.push({ id: 'cua-so', pos: [WIN.mid, 1.65, 0.3], r: 0.35 });
    ctx.hot.push({ id: 'ban', pos: [TABLE.x0 + 0.25, TABLE.h + 0.25, (TABLE.z0 + TABLE.z1) / 2], r: 0.3 });
    ctx.hot.push({ id: 'tivi', pos: [W - 0.32, TV.y, TV.z], r: 0.3 });
    ctx.hot.push({ id: 'giuong', pos: [(BED.x0 + BED.x1) / 2 + 0.2, 0.85, (BED.z0 + BED.z1) / 2], r: 0.35 });
    ctx.hot.push({ id: 'bep', pos: [0.5, KITCHEN.top + 0.35, DK - 0.55], r: 0.3 });
    /* what comes after (world/avida-cebu-t2/, beside the page): the cloth as it fell. Until it is here its stand-ins lie there */
    let gone = false, stir = null, still = 0; const at = f => new URL(`../world/avida-cebu-t2/${f}`, location.href).href, bytes = f => fetch(at(f)).then(r => { if (!r.ok) throw new Error(`${f}: ${r.status}`); return r.arrayBuffer(); });
    const loaded = (async () => {
      const picture = (f, wanted = true) => (wanted ? new THREE.TextureLoader().loadAsync(at(f)) : null), slept = now.bed === 'slept', L = slept ? null : bytes('made.bin').then(readCloth);
      const [C, laid, ...T] = await Promise.all([bytes('cloth.bin').then(readCloth), L, picture('crease.webp'), picture('seat.webp'), picture('rumple.webp'), picture('wardrobe.webp'), picture('bag.webp', now.desk === 'full'), picture('heap.webp', slept), picture('made.webp', now.bed === 'made'), picture('case.webp', !slept)]);
      if (gone) { for (const t of T) if (t) t.dispose(); return false; }
      const [creaseTex, seatTex, rumpleTex, woodTex, bagTex, heapTex, madeTex, caseTex] = T, { m, plain } = life, aniso = m.sheet.map.anisotropy; for (const [t, n] of [[woodTex, 16], [bagTex, 8], [heapTex, 16]]) if (t) { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = n; }
      m.wardrobe.map = woodTex; m.wardrobe.needsUpdate = true; if (bagTex) { m.bagMilk.map = bagTex; m.bagMilk.opacity = 0.8; m.bagMilk.needsUpdate = true; }
      if (m.vinylSeat.normalMap) m.vinylSeat.normalMap.dispose(); seatTex.anisotropy = aniso; m.vinylSeat.normalMap = seatTex; m.vinylSeat.normalScale.set(0.62, 0.62);
      const linen = hangLinen(C, m, linenMats(C, m, { creaseTex, rumpleTex, heapTex, madeTex, caseTex }), now.bed, laid);
      for (const o of [...plain.children]) { plain.remove(o); o.geometry.dispose(); } scene.remove(plain);
      for (const o of linen.meshes) scene.add(o); life.dress(linen.washing, rumpleTex); stir = linen.stir;
      renderer.shadowMap.needsUpdate = true; return true;
    })().catch(e => { if (!gone) console.warn('the room\'s cloth did not come:', e && e.message || e); return false; });
    /* what is outside: his own pictures in the plain look; in the animated one (or if they do not come) the drawn city, built when it is first
       asked for. The room's own light (lit.js) is the plain look's too: with it the painted shadows at the furniture's feet go */
    const out = buildOutlook(scene, [WIN.mid, P.E, 0], at), painted = scene.children.filter(o => o.material === life.m.shade), lit = createLight(scene, renderer, f => at(`${id}/${f}`), now); let view = null, sky = null, mirror = false, failed = false;
    const cityHour = () => view.setHour(hour, (light.hours[hour] && light.hours[hour].dir) || light.sun), city = () => { if (!view) { view = buildView(scene, (c, k, base, day) => ctx.lampMat(c, k, base, day)); view.group = scene.getObjectByName('view'); view.group.traverse(o => { const l = o.material && o.material.userData.lamp; if (l) o.material.emissiveIntensity = light.hours[hour].lit ? l.k : l.day; }); cityHour(); } return view; };
    const show = () => {
      const plain = !scene.userData.look, on = out.ready && plain, own = lit.on && plain, drawn = !plain || failed; lit.film(own); out.mesh.visible = on; if (drawn) city(); if (view) view.group.visible = view.hills.visible = drawn && !on;
      sky = sky || scene.getObjectByName('sky'); if (sky) sky.visible = !on; for (const o of painted) o.visible = !own;
      if (own && mirror && (out.shown === hour || failed)) { mirror = false; const dots = [], burns = lit.burns[hour], strength = burns.parts || burns.out; lit.reflect(() => { scene.traverse(o => { if (o.isSprite && o.visible) { dots.push(o); o.visible = false; } }); out.bright(...(strength.of ? [strength] : strength)); }, () => { for (const o of dots) o.visible = true; out.bright(); }, out.ready ? out.mesh.material.map : null); }
    };
    /* a camera that has the bright window large in its picture darkens the room (IMG_4537 beside IMG_4538 and IMG_4539, one minute, one room): how much of
       the picture the window takes, how far the room goes down for it, and how far it comes up when the window is not in the picture at all (IMG_4532); slowly, or at once where the eye has jumped */
    const GLARE = [0.62, 0.24], DIM = { sang: 0.56, chieu: 0.7, toi: 1 }, LIFT = { sang: 1.85, chieu: 1.5, toi: 1 }, was = { p: new THREE.Vector3(1e3, 0, 0), d: new THREE.Vector3(), k: 1, w: 0 }, to = new THREE.Vector3(), dir_ = new THREE.Vector3();
    const expose = (dt, cam) => {
      cam.getWorldDirection(dir_); let k = 1, w = 0;
      if (lit.on && !scene.userData.look) {
        to.set((WIN.x0 + WIN.x1) / 2, (WIN.y0 + WIN.y1) / 2, 0).sub(cam.position); const d2 = Math.max(0.35, to.lengthSq()), v = Math.tan(cam.fov * Math.PI / 360), share = (WIN.x1 - WIN.x0) * (WIN.y1 - WIN.y0) * Math.max(0, cam.position.z) / Math.pow(d2, 1.5) / (4 * v * v * cam.aspect), off = to.normalize().dot(dir_);
        /* (at night a lamp in the picture does it: the round one the evening he came — IMG_4523, towards it, beside IMG_4526, away from it, a minute apart — else the six bulbs of the other, close to: IMG_4824 beside IMG_2815) */
        if (hour === 'toi' && !now.lamp) { to.set(FLUSH[0], H - 0.1, FLUSH[1]).sub(cam.position).normalize(); k = 1 + (GLARE[0] - 1) * THREE.MathUtils.smoothstep(to.dot(dir_), 0.45, 0.86); }
        else if (hour === 'toi') { to.set(LAMP[0], H - 0.3, LAMP[1]).sub(cam.position); const near = 0.35 / to.lengthSq(); w = THREE.MathUtils.smoothstep(near, 0.03, 0.17) * THREE.MathUtils.smoothstep(to.normalize().dot(dir_), 0.5, 0.9); k = 1 + (GLARE[1] - 1) * w; }          // (and it takes that lamp for white, more or less: there the round light by the kitchenette is blue)
        else k = 1 + ((DIM[hour] ?? 1) - 1) * THREE.MathUtils.smoothstep(share, 0.085, 0.17) * THREE.MathUtils.smoothstep(off, 0.72, 0.93) + ((LIFT[hour] ?? 1) - 1) * (1 - THREE.MathUtils.smoothstep(off, 0.25, 0.92));
      }
      const jump = was.p.distanceToSquared(cam.position) > 0.2 || was.d.dot(dir_) < 0.9; was.k = jump ? k : was.k + (k - was.k) * (1 - Math.exp(-dt * 2.4)); was.w = jump ? w : was.w + (w - was.w) * (1 - Math.exp(-dt * 2.4)); lit.U.uWhite.value.set(1 - 0.19 * was.w, 1 + 0.03 * was.w, 1 + 0.6 * was.w); was.p.copy(cam.position); was.d.copy(dir_); renderer.toneMappingExposure = light.hours[hour].exposure * was.k;
    };
    let hour = ctx.hour, seen = null;
    const lamps = loaded.then(() => lit.load(scene.children.filter(o => !/^(view|view hills|outlook|sky)$/.test(o.name)), hour)).then(ok => { mirror = ok; return ok; }).catch(e => { if (!gone) console.warn('the room\'s light did not come:', e && e.message || e); return false; });
    const setHour = id => { hour = id; if (view) cityHour(); life.setHour(id); seen = Promise.all([out.setHour(id).then(ok => { if (!ok && !gone && hour === id && !out.ready) failed = true; }), lit.setHour(id).then(ok => { if (ok) mirror = true; })]); };
    setHour(hour);
    return {
      loaded, setHour, lit, city, phase: id,
      /** a touch on the table at night, about New Year: the coffee of one evening, the chess of another (tech.js) */
      touch(id) { const r = id === 'ban' && life.turn ? life.turn() : undefined; if (r) renderer.shadowMap.needsUpdate = true; return r; },
      /** when everything the hour now shown needs is here (for the tools) */
      async settled() { const ok = await loaded; await lamps; let s; do { s = seen; await s; } while (s !== seen); return ok; },
      animate(dt, clock, cam) { show(); if (cam) { if (view) view.animate(cam); out.animate(cam); expose(dt, cam); } life.animate(dt); if (stir) stir(still += Math.min(dt, 0.1)); },
      dispose() { gone = true; if (view) view.dispose(); out.dispose(); lit.dispose(); },
    };
  },
};
