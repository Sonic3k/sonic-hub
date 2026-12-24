/* A level made visible. build() raises the land, the sky and everything that stands still; sync() puts what moves where
   the game says it is, between one tick and the next, and answers what has just happened with dust and light. */
import * as THREE from 'three';
import { T, BELOW } from '../sim/const.js';
import { ENV, landMat, hillMat, waterMat, landStrip, paint } from './mats.js';
import { Pile, V3, clamp, lerp, rand, place, tube, turned, rbox, egg } from './geo.js';
import { slab, hillMesh, mountain, range, runs } from './land.js';
import { skyDome, clouds, skyEnv } from './sky.js';
import { palm, poplar, floraMats, grassOn, manyBy, flowerGeo, stoneGeo, bushGeo, farTree } from './flora.js';
import { Blocks, blockMats, pipeMesh, postBox, checkPost, platMesh } from './blocks.js';
import { makeFoe, familyOf, itemMesh, planeMesh, boomerang, hammerMesh, quillMesh, critterMats } from './critters.js';
import { Fx } from './fx.js';
import { themeOf } from './themes.js';
import { build as buildPlaces } from './places.js';

const R = Math.random;
export class Stage {
  constructor(gfx) {
    this.gfx = gfx; this.scene = new THREE.Scene(); this.scene.fog = new THREE.Fog('#cfe6f5', 1, 2);
    this.sun = new THREE.DirectionalLight('#fff', 3); this.sun.castShadow = true; const s = this.sun.shadow; s.mapSize.set(gfx.level > 1 ? 2048 : 1024, gfx.level > 1 ? 2048 : 1024); s.bias = -0.0006; s.normalBias = 0.035; s.radius = 2.2; this.scene.add(this.sun, this.sun.target); this.hemi = new THREE.HemisphereLight('#fff', '#888', 1); this.scene.add(this.hemi);
    this.pts = [0, 1, 2, 3].map(() => { const p = new THREE.PointLight('#ffa24a', 0, 9, 1.6); p.visible = false; this.scene.add(p); return p; }); this.world = new THREE.Group(); this.scene.add(this.world); this.sky = skyDome(); this.scene.add(this.sky); this.flora = floraMats(); this.bm = blockMats(); this.fx = new Fx(this.scene); this.pool = {}; this.live = new Map(); this.shot = new Map(); this.t = 0; this.cam = { x: 0, y: 5, z: 32, shake: 0, zoom: 1 }; this.view = { w: 24, h: 13.5 }; this.lights = [];
  }
  /* ── the light of a place ── */
  light(name) {
    const h = this.theme = themeOf(name), E = ENV; this.themeName = name; const set = (u, c) => u.value.set(c);
    set(E.skyA, h.sky[0]); set(E.skyB, h.sky[1]); set(E.skyC, h.sky[2]); E.sunDir.value.set(...h.sun[0]).normalize(); set(E.sunCol, h.sun[1]); set(E.air, h.air[0]); set(E.airSun, h.air[1]); set(E.airLow, h.air[2]); E.fog.value.set(h.fog[0], h.fog[1], h.fog[2] ?? -3, h.fog[3] ?? 0); set(E.rim, h.rim || '#cfe6ff'); E.wind.value = h.wind ?? 1;
    this.scene.fog.color.copy(E.air.value); this.sun.color.set(h.sun[1]); this.sun.intensity = h.sun[2]; this.hemi.color.set(h.fill[0]); this.hemi.groundColor.set(h.fill[1]); this.hemi.intensity = h.fill[2]; const u = this.sky.material.uniforms; u.disc.value = h.disc ?? 1; u.stars.value = h.stars || 0; u.band.value = h.band ?? 0.16; this.sky.visible = h.dome !== false;
    this.lampN = h.lamps || 0; this.pts.forEach((p, i) => { p.visible = i < this.lampN; }); ENV.caus.value = h.caus || 0; if (this.env) this.env.dispose(); this.env = skyEnv(this.gfx.r); this.scene.environment = this.env; this.scene.environmentIntensity = h.env ?? 0.8;
    const g = h.grade, f = this.gfx.f; f.expo.value = g.expo; f.sat.value = g.sat; f.con.value = g.con; f.bloom.value = g.bloom; f.vig.value = g.vig; f.gain.value.set(...(g.gain || [1, 1, 1])); f.lift.value.set(...(g.lift || [0, 0, 0])); f.tint.value.set(...(g.tint || [0.72, 0.7, 0.86])); f.wet.value = h.wet || 0;
  }
  clear() {
    const drop = o => { o.traverse(c => { if (c.geometry && !c.userData.keep) c.geometry.dispose(); }); }; for (const c of [...this.world.children]) { this.world.remove(c); drop(c); }
    for (const v of this.live.values()) this.scene.remove(v.g); for (const l of Object.values(this.pool)) l.length = 0; this.live.clear(); for (const v of this.shot.values()) this.scene.remove(v); this.shot.clear(); this.fx.p.length = 0; this.fx.bits.length = 0; this.tick = []; this.pl = []; this.lights.length = 0;
  }
  add(o) { this.world.add(o); return o; }
  mesh(g, m, cast = true) { const q = new THREE.Mesh(g, m); q.castShadow = cast; q.receiveShadow = true; return this.add(q); }

  build(L) {
    this.clear(); this.L = L; this.light(L.theme); const h = this.theme, W = L.w; this.zoneName = L.theme;
    this.inside = x => { for (let i = 1; i < L.zones.length; i++) if (x >= L.zones[i].x0 && x < L.zones[i].x1) return !!themeOf(L.zones[i].theme).palace; return !!h.palace && !(this.outdoors && this.outdoors(x)); };
    this.main = L.zones[0].x1; if (h.kind !== 'in') this.country(L, h); buildPlaces(this, L, h);
    this.blocks = new Blocks(L, this.inside); this.add(this.blocks.g);
    for (const p of L.pipes) this.add(pipeMesh(p, this.bm));
    if (L.box) { this.box = postBox(L.box.n, this.bm); this.box.position.set(L.box.x + 0.5, L.box.y + 0.5, 0); this.add(this.box); } else this.box = null;
    this.posts = L.checks.map(c => { const p = checkPost(this.bm); p.position.set(c.x, c.y, -0.75); this.add(p); return p; });
    this.letters = L.letters.map(l => { const m = itemMesh('letter'); m.position.set(l.x, l.y + 0.5, 0); this.add(m); return m; });
  }
  /** open country: the sea or a river, the land, what grows on it, mountains behind */
  country(L, h) {
    const W = this.main, solid = []; for (let x = 0; x < W; x++) { let s = 0; for (let y = -BELOW; y < 1; y++) if (L.tiles[L.at(x, y)] === T.GROUND) s = 1; solid.push(s); }
    if (h.water) { const strip = landStrip(W, x => solid[Math.floor(x)]); const g = new THREE.PlaneGeometry(W + 900, 520, 1, 1); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, waterMat(h.water, strip)); m.position.set(W / 2, L.fluidY, -224); m.frustumCulled = false; this.add(m); }
    const lm = this.landM = landMat({ ...h.land, wet: h.water ? L.fluidY : -99 }), rs = runs(L, r => r.st === 'ground'); this.ground = rs;
    const piles = {}; for (const r of rs) { if (r.x0 >= W) continue; const g = slab(r.x0, Math.min(r.x1, W), r.y, -20, { rl: r.l === null || r.l < r.y, rr: r.r === null || r.r < r.y }); (piles[Math.floor(r.x0 / 40)] ||= []).push(g); if (r.x0 === 0) piles[0].push(slab(-30, 0, r.y, -20, {})); if (r.x1 >= W) piles[Math.floor(r.x0 / 40)].push(slab(W, W + 34, r.y, -20, {})); }
    for (const l of Object.values(piles)) { const p = new Pile(); p.l = l; this.mesh(p.geo2(), lm); }
    const G = rs.filter(r => r.x0 < W).map(r => [r.x0 === 0 ? -28 : r.x0, r.x1 >= W ? W + 30 : r.x1, r.y]); if (h.grass !== false) this.add(grassOn(G, W, this.flora, { colors: h.tufts, seed: L.n, step: this.gfx.phone ? 0.34 : 0.21 }));
    this.meadow(L, h, G); const hm = hillMat({ ...h.hill, big: 1.0 });
    for (const H of L.hills) this.mesh(hillMesh(H, H.x0), hm);
    const back = hillMat({ ...h.hill, ...(h.back || {}), haze: h.haze ?? 0.16 }), woods = []; L.decos.forEach((d, i) => { if (d.k !== 'mt') return; const [cx, hh, l, r] = d.a, g = mountain(cx, hh, l, r, -15 - (i % 3) * 2.2, 8.5, i + L.n * 5); woods.push(...g.trees(Math.round((r - l) * (this.gfx.phone ? 1.1 : 2)))); this.mesh(g, back, false); }); if (woods.length) this.add(manyBy(farTree(h.woods || 'round', ...(h.woodCol || ['#2f7a3d', '#a4d45c'])), this.flora.far ||= paint({ noise: [0.2, 0.2], rim: 0.25 }), woods, W, { cast: false }));
    (h.far || []).forEach((f, i) => { const m = hillMat({ ...f.c, big: 3 + i * 3, steep: 0.55, cap: f.cap, capY: f.capY }); this.mesh(range(-160, W + 160, f.z, f.h, L.n * 11 + i * 7, f.step || 4 + i * 2.5, f.base ?? -3), m, false); });
    if (h.clouds) this.add(clouds({ ...h.clouds, x0: -150, x1: W + 150, seed: L.n * 3 + 1, n: Math.round(h.clouds.n * (W + 300) / 400) }));
    for (const d of L.decos) { if (d.k === 'palm') { const p = palm(d.a[1] || 7, d.a[0] | 0, this.flora); p.position.set(d.a[0], this.groundAt(d.a[0]), -1.55); this.add(p); } if (d.k === 'tree') { const p = poplar(d.a[1] || 6.4, Math.round(d.a[0] * 3), this.flora, h.tree); p.position.set(d.a[0], this.groundAt(d.a[0]), -1.6); this.add(p); } }
    if (h.birds) this.flock(h.birds);
  }
  groundAt(x) { for (const r of this.ground || []) if (x >= r.x0 && x < r.x1) return r.y; return 0; }
  meadow(L, h, G) {
    const q = rand(L.n * 91), F = [], S = [], B = [], col = h.flowers || ['#ffffff', '#ffd355', '#ff8f7a']; for (const [a, b, y] of G) { for (let x = a + 0.6; x < b - 0.6; x += 1.3 + q() * 3.4) { const k = q(); if (k < 0.5) { const n = 1 + Math.floor(q() * 3); for (let i = 0; i < n; i++) F.push({ x: x + (q() - 0.5) * 0.9, y: y - 0.02, z: q() < 0.3 ? 0.86 : -1.1 - q() * 1.5, s: 0.85 + q() * 0.7, r: (q() - 0.5) * 0.8, c: col[Math.floor(q() * col.length)] }); } else if (k < 0.66) S.push({ x, y: y + 0.04, z: q() < 0.35 ? 0.72 : -1.5 - q(), s: 0.25 + q() * 0.4, r: q() * 6 }); else if (k < 0.76 && b - a > 6) B.push({ x, y: y - 0.05, z: -2.3 - q() * 0.4, s: 0.75 + q() * 0.6, r: q() * 0.5 }); } }
    if (h.meadow !== false) { this.add(manyBy(flowerGeo('#ffffff', '#ffb62e'), this.flora.stem, F, this.main)); this.add(manyBy(bushGeo(3, ...(h.bush || ['#3f8a3c', '#b2dc5c'])), this.flora.leaf, B, this.main, { cast: true })); } this.add(manyBy(stoneGeo(4), this.flora.stone, S, this.main, { cast: true }));
  }
  flock(n) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0.12, 0.7, 0.16, -0.05, 0.1, 0, -0.18, 0, 0, 0.12, -0.1, 0, -0.18, -0.7, 0.16, -0.05, 0.7, 0.16, -0.05, 1.25, 0, -0.22, 0.4, 0.06, -0.16, -0.7, 0.16, -0.05, -0.4, 0.06, -0.16, -1.25, 0, -0.22], 3)); const m = new THREE.MeshBasicMaterial({ color: this.theme.bird || '#ffffff', side: THREE.DoubleSide, fog: true }); const B = []; for (let i = 0; i < n; i++) { const b = new THREE.Mesh(g, m); b.userData = { a: R() * 6, r: 6 + R() * 9, x: R() * this.main, y: 11 + R() * 7, z: -22 - R() * 30, s: 0.6 + R() * 0.5 }; this.add(b); B.push(b); } this.tick.push(dt => { void dt; for (const b of B) { const u = b.userData, a = this.t * 0.35 * u.s + u.a, cx = this.cam.x; let X = ((u.x + this.t * 1.1 - cx + 40) % 80 + 80) % 80 - 40 + cx; b.position.set(X + Math.cos(a) * u.r, u.y + Math.sin(a * 1.7) * 1.2, u.z + Math.sin(a) * 4); b.rotation.set(0.25, -a, Math.sin(a) * 0.3); const f = Math.sin(this.t * 7 * u.s + u.a) * (Math.sin(this.t * 0.7 + u.a) > -0.2 ? 0.55 : 0.08); b.scale.set(0.9, 1 + f * 3.2, 0.9); } }); }

  /* ── every frame ── */
  frame(w, hero, k, dt) {
    this.t += dt; ENV.T.value = this.t; this.world_ = w; const L = this.L, h = w.hero, P = this.prev, hx = P ? lerp(P.x, h.x, k) : h.x, hy = P ? lerp(P.y, h.y, k) : h.y; ENV.hero.value.set(hx, hy + 0.7, 0);
    this.look(w, hx, hy, dt); const v = this.view, x0 = this.cam.x - v.w / 2 - 3, x1 = this.cam.x + v.w / 2 + 3;
    this.blocks.update(w, x0, x1, this.t, dt);
    if (this.box) { this.box.position.y = L.box.y + 0.5 + Math.sin(this.t * 1.7) * 0.05; this.box.rotation.y = Math.sin(this.t * 0.9) * 0.14 + (this.boxHit ? Math.sin(this.t * 22) * 0.12 * Math.max(0, 1 - (this.t - this.boxHit) * 1.2) : 0); }
    this.posts.forEach((p, i) => { const u = p.userData, on = w.check >= i ? 1 : 0; u.on += (on - u.on) * Math.min(1, dt * 7); u.flag.position.y = lerp(0.75, 1.92, u.on); if (u.ring > 0) { u.ring -= dt; u.hang.rotation.z = Math.sin(this.t * 19) * u.ring * 0.5; } });
    this.letters.forEach((m, i) => { m.visible = !w.got[i]; if (m.visible) { m.rotation.y = this.t * 2.1 + i; m.position.y = L.letters[i].y + 0.5 + Math.sin(this.t * 2 + i) * 0.09; if (R() < dt * 2.5) this.fx.add({ x: m.position.x + (R() - 0.5), y: m.position.y + (R() - 0.5) * 0.9, k: 1, s: 0.17, life: 0.7, c: '#ffe9a0', b: 2 }); } });
    // platforms
    while (this.pl.length < w.plats.length) { const p = w.plats[this.pl.length], m = platMesh(p, this.bm, this.inside(p.x)); this.scene.add(m); this.world.add(m); this.pl.push(m); }
    w.plats.forEach((p, i) => { const m = this.pl[i], j = p.jump || Math.abs(p.y - p.py) > 1; m.visible = !p.off && p.x < x1 && p.x + p.w > x0; if (!m.visible) return; m.position.set((j ? p.x : lerp(p.px, p.x, k)) + p.w / 2, j ? p.y : lerp(p.py, p.y, k), 0); if (p.k === 'swing') m.rotation.z = -(p.ang || 0) * 0.35; if (p.k === 'hover') { m.rotation.z = Math.sin(this.t * 1.7 + i) * 0.025 - (p.x - p.px) * 0.6; m.userData.fan.rotation.z -= dt * 17; } if (p.k === 'fall') m.rotation.z = Math.sin(this.t * 30) * 0.03; });
    // everybody
    const seen = this.live; for (const s of seen.values()) s.stale = true;
    for (const f of w.foes) { if (!f.awake || f.k === 'cannon' || f.k === 'beam' || f.x < x0 - 2 || f.x > x1 + 2) continue; const fam = familyOf(f.k); let m = seen.get(f.id); if (m && m.fam !== fam) { this.retire(f.id, m); m = null; } if (!m) { m = (this.pool[fam] || []).pop() || (f.k === 'king' ? this.king() : makeFoe(f.k)); m.fam = fam; m.first = true; this.scene.add(m.g); seen.set(f.id, m); } m.stale = false; const q = P && P.f.get(f.id), X = q ? lerp(q[0], f.x, k) : f.x, Y = q ? lerp(q[1], f.y, k) : f.y; m.g.position.set(X, Y, f.k === 'dart' ? 0 : 0); m.g.visible = true; m.update(f, dt, this.t); if (f.k === 'ember' && f.st === 'up' && R() < dt * 40) this.fx.add({ x: X + (R() - 0.5) * 0.4, y: Y + 0.3, k: 6, s: 0.16, life: 0.5, c: '#ff8a2a', b: 1.6, vy: -0.5 }); if (f.k === 'dart' && !f.dead && R() < dt * 34) this.fx.add({ x: X - f.dir * 0.5, y: Y + 0.32, k: 2, s: 0.13, grow: 1.6, life: 0.55, c: '#e9e4dc', a: 0.75, vx: -f.dir * 0.6, vy: 0.3 }); }
    for (const [id, m] of seen) if (m.stale) this.retire(id, m);
    // things in flight
    const put = (o, key, make, f) => { let m = this.shot.get(o); if (!m) { m = make(); this.scene.add(m); this.shot.set(o, m); } m.userData.on = this.t; f(m); };
    for (const i of w.items) put(i, 0, () => itemMesh(i.k), m => { m.position.set(i.x, i.y, i.rise > 0 ? -0.1 : 0.1); const s = i.rise > 0 ? clamp(1.1 - i.rise) : 1; m.scale.setScalar(s); if (i.k === 'bun') m.rotation.z = 0; if (i.k === 'star' || i.k === 'shield') m.rotation.y = Math.sin(this.t * 3) * 0.6; if (i.k === 'coin') m.rotation.y = this.t * 9; if (i.k === 'leaf') m.rotation.z = Math.cos(i.t * 2.6) * 0.6; if (i.k === 'star' && R() < dt * 16) this.fx.add({ x: i.x + (R() - 0.5) * 0.6, y: i.y + R() * 0.8, k: 1, s: 0.2, life: 0.5, c: '#ffe27a', b: 2 }); });
    for (const p of w.planes) put(p, 0, planeMesh, m => { m.position.set(p.x, p.y, 0.1); m.rotation.set(Math.sin(p.t * 9) * 0.3 + 0.5, p.vx < 0 ? Math.PI : 0, Math.atan2(p.vy, Math.abs(p.vx)) * (p.vx < 0 ? 1 : 1)); });
    for (const s of w.shots) put(s, 0, () => (s.k === 'boom' ? boomerang() : s.k === 'hammer' ? hammerMesh() : quillMesh()), m => { m.position.set(s.x, s.y + 0.25, 0.1); if (s.k === 'boom') m.rotation.set(0.25, 0, -s.dir * s.t * 21); else if (s.k === 'hammer') m.rotation.set(0, 0, -Math.sign(s.vx) * s.t * 13); else m.rotation.set(0, 0, 0); });
    for (const [o, m] of this.shot) if (m.userData.on !== this.t) { this.scene.remove(m); this.shot.delete(o); }
    if (hero) hero.update(h, hx, hy, dt, { flash: w.freeze > 0, hide: this.dark > 0.98 || (h.state === 'pipe' && h.phase === 1) || (h.state === 'door' && h.phase === 1) || (h.state === 'dead' && (h.how === 'water' || h.how === 'lava') && h.st > 0.12) }); if (hero) hero.root.position.z = h.state === 'pipe' ? 0 : h.climb ? 0.42 : 0.12;
    this.lamps(w); for (const f of this.tick) f(dt); this.fx.update(dt); const c = this.gfx.cam; this.sky.position.copy(c.position); this.sun.target.position.set(this.cam.x, this.cam.y - 1, 0);
    const st = (v.w + 12) / this.sun.shadow.mapSize.x, sd = ENV.sunDir.value, sx = Math.round(this.cam.x / st) * st, sy = Math.round(this.cam.y / st) * st; this.sun.target.position.set(sx, sy, -1); this.sun.position.set(sx + sd.x * 40, sy + sd.y * 40, -1 + sd.z * 40); this.sun.target.updateMatrixWorld(); const sc = this.sun.shadow.camera, r = v.w / 2 + 6; if (sc.right !== r) { sc.left = -r; sc.right = r; sc.top = Math.max(13, v.h * 0.72); sc.bottom = -sc.top; sc.near = 4; sc.far = 95; sc.updateProjectionMatrix(); }
  }
  /** four lamps that go to wherever the nearest flames are */
  lamps(w) { const n = this.lampN; if (!n) return; const A = [], cx = this.cam.x, cy = this.cam.y; for (const l of this.lights) A.push([Math.hypot(l.x - cx, (l.y - cy) * 0.6), l]); for (const f of w.foes) if (f.awake && !f.dead && ((f.k === 'wick' && f.st !== 'out') || (f.k === 'ember' && f.st === 'up'))) A.push([Math.hypot(f.x - cx, f.y - cy) * 0.55, { x: f.x, y: f.y + 1.1, z: 1.0, c: '#ffa24a', p: 17, d: 8.5, f: f.id }]); A.sort((a, b) => a[0] - b[0]); this.pts.forEach((P, i) => { const l = i < n && A[i] && A[i][0] < 22 ? A[i][1] : null; if (!l) { P.intensity *= 0.8; return; } const fl = l.on ? l.on() : 0.86 + 0.1 * Math.sin(this.t * 11 + l.f) + 0.07 * Math.sin(this.t * 23 + l.f * 3); P.position.set(l.x, l.y, l.z); P.color.set(l.c); P.distance = l.d; P.intensity = l.p * fl * clamp((22 - A[i][0]) / 6); }); }
  retire(id, m) { this.scene.remove(m.g); this.live.delete(id); (this.pool[m.fam] ||= []).push(m); }
  /** keeps where everybody was, to draw between two ticks */
  keep(w) { const f = new Map(); for (const q of w.foes) if (q.awake) f.set(q.id, [q.x, q.y]); this.prev = { x: w.hero.x, y: w.hero.y, f }; }
  jump() { this.prev = null; this.camSet = false; }

  look(w, hx, hy, dt) {
    const c = this.cam, g = this.gfx, L = this.L, h = w.hero, asp = g.w / g.h; let vh = asp > 1.25 ? 13.6 : lerp(20, 13.6, clamp((asp - 0.5) / 0.75)), vw = vh * asp; if (vw < 13.5) { vw = 13.5; vh = vw / asp; } if (vw > 27) { vw = 27; vh = vw / asp; } this.view.w = vw; this.view.h = vh;
    let z = L.zones[0]; for (const q of L.zones) if (hx >= q.x0 && hx < q.x1) z = q; if (z.theme !== this.zoneName) { this.zoneName = z.theme; this.light(z.theme); }
    const tall = asp < 0.8 ? 0.16 : 0, look = clamp(h.vx * 0.42, -3.4, 3.4); this.ahead = (this.ahead || 0) + (look - (this.ahead || 0)) * (1 - Math.exp(-2.1 * dt)); let tx = hx + this.ahead, lo = z.x0 + vw / 2, hi = z.x1 - vw / 2; tx = hi < lo ? (z.x0 + z.x1) / 2 : clamp(tx, lo, hi);
    // up and down only when it is worth it: he may jump without the picture jumping with him
    const base = z.y0 + vh / 2 - (vh > 16 ? (vh - 14) * (0.5 + tall) : 0), top = z.y1 - vh / 2; let want = this.wy ?? base; const calm = h.ground || h.climb || h.swim || h.state !== 'play', near = hy - want; if (calm) want = Math.max(base, hy + 1.6); else if (near > vh * 0.20) want = hy - vh * 0.20 + 0; else if (near < -vh * 0.22) want = hy + vh * 0.22; if (h.state === 'dead') want = this.wy ?? base; this.wy = clamp(want, Math.min(base, top), Math.max(base, top));
    if (!this.camSet) { c.x = tx; c.y = this.wy; this.camSet = true; this.ahead = 0; } c.x += (tx - c.x) * (1 - Math.exp(-7.5 * dt)); c.y += (this.wy - c.y) * (1 - Math.exp(-(h.vy < -9 ? 7 : 3.6) * dt)); c.x = hi < lo ? tx : clamp(c.x, lo, hi);
    const cam = g.cam, d = vh / 2 / Math.tan(cam.fov * Math.PI / 360) / (c.zoom || 1); c.shake *= Math.exp(-7 * dt); const sx = Math.sin(this.t * 71) * c.shake, sy = Math.cos(this.t * 83) * c.shake; cam.position.set(c.x + sx, c.y + d * 0.088 + sy, d); cam.lookAt(c.x + sx, c.y + sy, 0); cam.near = Math.max(2, d - 22); cam.far = 900; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  }

  /* ── what has just happened ── */
  on(e, w) {
    const F = this.fx, { x, y } = e, th = this.theme, dust = th.dust || '#efe4cc';
    switch (e.t) {
      case 'coin': F.burst(5, i => ({ x: x + (R() - 0.5) * 0.5, y: y + (R() - 0.5) * 0.6, k: 1, s: 0.16 + R() * 0.14, life: 0.35 + i * 0.05, c: '#ffe27a', b: 2.2, vy: 0.8 })); break;
      case 'coinpop': { const m = itemMesh('coin'); this.scene.add(m); const u = { t: 0 }; this.tick.push(dt => { if (u.off) return; u.t += dt; m.position.set(x, y + 0.4 + 9.5 * u.t - 17 * u.t * u.t, 0.2); m.rotation.y = u.t * 24; if (u.t > 0.5) { this.scene.remove(m); u.off = 1; F.burst(4, () => ({ x: x + (R() - 0.5) * 0.5, y: m.position.y + (R() - 0.5) * 0.5, k: 1, s: 0.22, life: 0.35, c: '#ffe27a', b: 2 })); } }); this.tick = this.tick.slice(-60); break; }
      case 'bump': this.blocks.bump(x, y, e.c); break; case 'bounce': this.blocks.bump(x, y, T.BOUNCE); F.add({ x: x + 0.5, y: y + 1.05, k: 4, s: 0.5, grow: 1.6, life: 0.3, c: '#ffffff', a: 0.6, fl: 0.3, w: 0 }); break; case 'shake': this.blocks.shake(x, y); break;
      case 'break': { const pal = this.inside(x), c = pal ? ['#9fd3e2', '#f0c878', '#e69a8c', '#d8c9a4'] : ['#c9694a', '#dd8a62', '#b9583c', '#e4cfa9']; for (let i = 0; i < 9; i++) F.bit(x + 0.2 + R() * 0.6, y + 0.2 + R() * 0.6, c[i % 4], 0.2 + R() * 0.2, pal ? { sz: [1.1, 1.1, 0.18] } : {}); F.burst(6, () => ({ x: x + R(), y: y + R(), k: 2, s: 0.25, grow: 1, life: 0.5, c: dust, a: 0.6 })); this.cam.shake = Math.max(this.cam.shake, 0.05); break; }
      case 'land': F.burst(e.v > 13 ? 8 : 5, i => ({ x: x + (i % 2 ? 0.25 : -0.25), y: y + 0.08, vx: (i % 2 ? 1 : -1) * (1 + R() * 2.2), vy: 0.4 + R(), k: 2, s: 0.13 + R() * 0.1, grow: 1.2, drag: 5, life: 0.42, c: dust, a: 0.62 })); break;
      case 'jump': F.burst(3, () => ({ x: x + (R() - 0.5) * 0.4, y: y + 0.06, vx: (R() - 0.5) * 2, vy: 0.3, k: 2, s: 0.12, grow: 1, drag: 4, life: 0.34, c: dust, a: 0.5 })); break;
      case 'stomp': F.add({ x, y: y + 0.05, k: 4, s: 0.35, grow: 2, life: 0.24, c: '#ffffff', a: 0.9, fl: 0.4, w: 0 }); F.burst(6, i => ({ x, y, vx: Math.cos(i / 6 * 6.28) * 5, vy: Math.sin(i / 6 * 6.28) * 3 + 1, k: 1, s: 0.22, drag: 4, life: 0.32, c: '#fff3c0', b: 1.8 })); break;
      case 'kick': case 'knock': F.burst(4, i => ({ x, y: y + 0.4, vx: (R() - 0.5) * 7, vy: (R() - 0.2) * 5, k: 1, s: 0.24, life: 0.28, c: '#fff3c0', b: 1.6 })); break;
      case 'knockout': F.burst(7, i => ({ x, y, vx: Math.cos(i) * 6, vy: Math.sin(i) * 6, k: 1, s: 0.26, drag: 4, life: 0.35, c: '#fff3c0', b: 1.8 })); break;
      case 'clang': F.burst(5, () => ({ x, y, vx: (R() - 0.5) * 9, vy: R() * 6, k: 1, s: 0.18, g: 16, life: 0.4, c: '#ffd98a', b: 2 })); break;
      case 'splash': case 'plop': F.burst(e.t === 'plop' ? 8 : 22, () => ({ x: x + (R() - 0.5) * 0.7, y: this.L.fluidY + 0.1, z: 0.6, vx: (R() - 0.5) * 5, vy: 4 + R() * 8, k: 0, s: 0.06 + R() * 0.09, g: 22, life: 0.8, c: '#e9fbff', a: 0.95 })); F.add({ x, y: this.L.fluidY + 0.08, z: 0.4, k: 4, s: 0.5, grow: 2.4, life: 0.7, c: '#ffffff', a: 0.8, fl: 0.2, w: 0 }); break;
      case 'die': if (e.how === 'water') this.on({ t: 'splash', x, y }, w); else if (e.how === 'lava') { F.burst(26, () => ({ x: x + (R() - 0.5) * 0.8, y: this.L.fluidY + 0.1, vx: (R() - 0.5) * 5, vy: 4 + R() * 9, k: 6, s: 0.12 + R() * 0.14, g: 18, life: 0.9, c: '#ff8a2a', b: 2 })); } else this.cam.shake = 0.12; break;
      case 'goal': this.boxHit = this.t; F.burst(34, i => ({ x, y, vx: (R() - 0.5) * 11, vy: 3 + R() * 9, k: 3, s: 0.1 + R() * 0.07, g: 13, drag: 1.2, life: 1.5, sp: (R() - 0.5) * 16, c: ['#cf3f36', '#fbf6ea', '#2b5d9f', '#ffd355'][i % 4] })); break;
      case 'power': F.burst(12, i => ({ x: w.hero.x + Math.cos(i / 12 * 6.28) * 0.6, y: w.hero.y + 0.6 + Math.sin(i / 12 * 6.28) * 0.7, vx: Math.cos(i / 12 * 6.28) * 2, vy: Math.sin(i / 12 * 6.28) * 2 + 1, k: 1, s: 0.3, life: 0.6, c: '#fff1a8', b: 2 })); break;
      case 'star': case 'shield': case 'letter': case 'extra': F.burst(14, i => ({ x, y: y + 0.3, vx: Math.cos(i / 14 * 6.28) * 5, vy: Math.sin(i / 14 * 6.28) * 5, k: 1, s: 0.32, drag: 3, life: 0.6, c: e.t === 'shield' ? '#bdeaff' : '#ffe27a', b: 2 })); if (e.t === 'letter') F.word(x, y + 0.9, 'LETTER', '#ffe9a0'); break;
      case 'shieldoff': F.burst(16, i => ({ x: x + Math.cos(i / 16 * 6.28) * 0.9, y: y + 0.8 + Math.sin(i / 16 * 6.28) * 0.9, vx: Math.cos(i / 16 * 6.28) * 3, vy: Math.sin(i / 16 * 6.28) * 3, k: 5, s: 0.15, drag: 2, life: 0.6, c: '#dff6ff' })); break;
      case 'life': F.word(x, y + 0.5, '1UP', '#b9f07a'); break;
      case 'check': { const p = this.posts[e.i]; if (p) p.userData.ring = 1.4; F.burst(8, i => ({ x: x - 0.4, y: y + 2.1, vx: Math.cos(i) * 3, vy: Math.sin(i) * 3 + 1, k: 1, s: 0.25, drag: 2, life: 0.6, c: '#ffe27a', b: 2 })); break; }
      case 'shoot': F.burst(7, () => ({ x, y, vx: e.s * (1 + R() * 4), vy: (R() - 0.4) * 2.4, k: 2, s: 0.2 + R() * 0.12, grow: 1.4, drag: 3, life: 0.6, c: '#e9e4dc', a: 0.85 })); F.add({ x, y, k: 6, s: 0.6, life: 0.12, c: '#ffcf7a', b: 2 }); break;
      case 'button': this.cam.shake = 0.12; break; case 'wings': F.burst(8, () => ({ x: x + (R() - 0.5) * 0.8, y, vx: (R() - 0.5) * 4, vy: 1 + R() * 2, k: 3, s: 0.1, g: 2.5, drag: 1.5, life: 1.3, sp: 5, sway: 1, c: '#ffffff' })); break;
      case 'straw': F.burst(18, () => ({ x: x + (R() - 0.5) * 0.7, y: y + (R() - 0.5), vx: (R() - 0.5) * 7, vy: 2 + R() * 6, k: 3, s: 0.1, g: 9, drag: 1.4, life: 1.1, sp: 8, c: R() < 0.5 ? '#f0cf6a' : '#d9a43c' })); break;
      case 'crumple': F.burst(4, () => ({ x, y, vx: (R() - 0.5) * 4, vy: R() * 3, k: 3, s: 0.09, g: 6, life: 0.6, sp: 8, c: '#eaf4ff' })); break; case 'puff': F.burst(9, () => ({ x, y, vx: (R() - 0.5) * 1.5, vy: 1 + R() * 1.6, k: 2, s: 0.16, grow: 1.6, life: 0.8, c: '#cfcad8', a: 0.7 })); break;
      case 'stroke': F.burst(4, () => ({ x: x + (R() - 0.5) * 0.5, y: y + 0.4 + R() * 0.5, vy: 1 + R(), up: 2.5, k: 5, s: 0.05 + R() * 0.07, life: 1.2, sway: 0.7, c: '#e3f8ff' })); break; case 'throw': break; case 'sizzle': case 'ember': F.burst(9, () => ({ x: x + (R() - 0.5) * 0.6, y: y + 0.1, vx: (R() - 0.5) * 4, vy: 3 + R() * 5, k: 6, s: 0.1 + R() * 0.1, g: 14, life: 0.7, c: '#ff9a3a', b: 2 })); break;
      case 'drop': F.burst(5, () => ({ x: x + R(), y, vx: (R() - 0.5) * 2, vy: -R(), k: 2, s: 0.14, life: 0.5, c: dust, a: 0.6 })); break; case 'warp': this.jump(); break; case 'door': for (const d of this.doorV || []) if (Math.abs(d.x - x) < 0.4 && Math.abs(d.y - y) < 0.4) d.t = 0.75; break; case 'roar': this.cam.shake = 0.3; break; case 'crash': this.cam.shake = 0.36; F.burst(12, () => ({ x, y: y + (R() - 0.5) * 2, vx: (R() - 0.5) * 6, vy: R() * 6, k: 2, s: 0.3, grow: 1, drag: 2, life: 0.7, c: dust, a: 0.8 })); break; case 'kinghurt': case 'kingdown': this.cam.shake = 0.4; F.burst(26, () => ({ x, y, vx: (R() - 0.5) * 14, vy: R() * 12, k: 1, s: 0.4, drag: 2, life: 0.8, c: '#ffe27a', b: 2 })); break;
    }
  }
  king() { return makeFoe('king'); }
}
export { V3, place, tube, turned, rbox, egg, critterMats, paint, T };
