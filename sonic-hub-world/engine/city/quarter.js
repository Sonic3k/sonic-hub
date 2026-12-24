/* A quarter of its own: a piece of the city that was laid out by hand — its ground, its trees, its lamps, what stands on it — and
   that knows what it was in other years (README: "A quarter of its own"). The city leaves its own out there (city.js: give) and
   lays the quarter's ground in the same squares, in the same light; the rest of it is made here, part by part, as he comes near.

   A quarter is an object:
     id, name, at     its name, where it is
     reach            from how far off (metres, from its nearest ring) it is fetched
     file             its ground under world/<region>/ (data/khu/*.py): { rings, squares: { i_j: [[from, to, pieces], …] }, trees: rows of 7 }
     lay(D, when)     → what more the ground is told: { lamps: [x, y, z, strength], net, masses, plots: outlines of buildings whose place the city clears } (work.js: ground)
     parts            what stands on it: [{ id, at: [x, z], far, from, to, make(o) → an object or a promise of one, tick(dt, clock, cam, object, o), setHour(id, object) }];
                      from, to: the years it stood, as numbers (2009.46: the middle of June); o: { THREE, C, D, S (stuff.js), when }
     under            { thing: [wide, long, how dark] }: the shade that lies under what D.rows has standing (street.js draws it), and D.folk, D.walks: who sits and stands there, along what lines one strolls
     walk             { area, floor(x, z, y), shut(x, z, y, free) } where one stands on something that is not the ground: a bridge, a platform, a hall; shut: where he is stopped there (free(x, z): what the city's ground says)
     solids(when)     what stops him there

   asQuarter(quarter, city, base) → what a world's `sites` takes. */
import * as THREE from 'three';

export const yearly = s => { const [y, m, d] = String(s).split('-').map(Number); return y + ((m || 7) - 1) / 12 + ((d || 15) - 1) / 372; };
const unstep = r => { const o = new Array(r.length); let x = 0, z = 0; for (let i = 0; i < r.length; i += 2) { o[i] = x += r[i]; o[i + 1] = z += r[i + 1]; } return o; };

export function asQuarter(Q, city, base) {
  return {
    id: Q.id, name: Q.name, at: Q.at, reach: 1e9, walk: Q.walk,
    build({ scene, shared, ctx }) {
      let state = 'away', C = null, D = null, S = null, hour = ctx.hour, when = yearly(ctx.when ? ctx.when() : '2013-06-09'), laid = null, busy = null, met = false, near = false, turning = 0; const up = new Map(), box = Q.box;
      const off = (x, z) => Math.hypot(Math.max(box[0] - x, 0, x - box[2]), Math.max(box[1] - z, 0, z - box[3]));
      const stood = p => when >= (p.from ?? 0) && when < (p.to ?? 9999);
      if (Q.solids) shared.solids.push(...Q.solids(when));
      /** the squares whose houses are as old as the year says: the quarter's and those within three hundred metres of it */
      let about = null; const round = () => { if (!about) { const s = new Set(); for (const r of D.rings) { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (let i = 0; i < r.length; i += 2) { a = Math.min(a, r[i]); c = Math.max(c, r[i]); b = Math.min(b, r[i + 1]); d = Math.max(d, r[i + 1]); } for (let i = Math.floor((a - 300) / 200); i <= Math.floor((c + 300) / 200); i++) for (let j = Math.floor((b - 300) / 200); j <= Math.floor((d + 300) / 200); j++) s.add(i + '_' + j); } about = [...s]; } return about; };
      /** the ground as it was then */
      function ground() {
        const squares = {}; let sign = ''; for (const [k, runs] of Object.entries(D.squares)) { const i = Math.max(0, runs.findIndex(r => when >= r[0] && when < r[1])); squares[k] = runs[i][2]; sign += i + ','; }
        const more = Q.lay ? Q.lay(D, when, C) : {}, trees = []; for (let i = 0; i < D.trees.length; i += 7) if (when >= D.trees[i + 5] && when < D.trees[i + 6]) trees.push(...D.trees.slice(i, i + 5));
        const there = (l, a) => (l || []).filter(r => when >= r[a] && when < r[a + 1]).length; return { sign: [sign + trees.length, more.sign || '', there(D.rows, 7), there(D.folk, 6), there(D.stalls, 5), when < 2013.3 ? Math.floor(when) : 0].join('|'), own: { rings: D.rings, plots: more.plots || [], squares, trees, lamps: more.lamps || [], net: more.net || [], masses: more.masses || [], age: { year: when < 2013.3 ? when : 0, squares: round() } } };
      }
      async function lay() { const g = ground(); if (g.sign === laid) return; laid = g.sign; folk(); turning++; let once = false; const done = () => { if (!once) { once = true; turning--; } }; await C.give(Q.id, D.rings[0], g.own, done).finally(done); }
      /** who and what the streets' own hand (street.js) puts on this ground, square by square */
      function folk() {
        const by = new Map(), into = (x, z, v, m = by) => { const k = Math.floor(x / 200) + '_' + Math.floor(z / 200); let l = m.get(k); if (!l) m.set(k, l = []); l.push(v); }, ways = new Map(), stand = new Map(); for (const r of D.rows || []) { const s = Q.under && Q.under[r[0]]; if (s && when >= r[7] && when < r[8]) into(r[1], r[3], ['shade', r[1], r[3], r[4], r[2], { w: s[0], l: s[1], k: s[2] }]); }
        for (const [what, x, z, a, y, w, from, to, q] of D.folk || []) if (when >= from && when < to) into(x, z, [what, x, z, a, y, { when: w, ...(q || {}) }]);
        for (const [car, x, z, a, , from, to] of D.stalls || []) if (when >= from && when < to) into(x, z, [x, z, a, car], stand);
        for (const l of D.walks || []) { let run = null, key = ''; const end = () => { if (run && run.length > 8) into(run[1][0], run[1][1], run, ways); run = null; }; for (let i = 0; i + 3 < l.length; i += 2) { const dx = l[i + 2] - l[i], dz = l[i + 3] - l[i + 1], n = Math.max(1, Math.round(Math.hypot(dx, dz))); for (let k = 0; k < n; k++) { const x = l[i] + dx * k / n, z = l[i + 1] + dz * k / n, q = Math.floor(x / 200) + '_' + Math.floor(z / 200); if (q !== key) { end(); key = q; run = []; } run.push([x, z]); } } end(); key = ''; }
        const H = C.hosts = C.hosts || new Map(); H.set(Q.id, { by, ways, stand }); C.stalls = T => [...H.values()].flatMap(h => (h.stand.get(T.i + '_' + T.j) || []).flatMap(([x, z, a, car]) => { const u = Math.abs(Math.sin(x * 12.9898 + z * 78.233) * 43758.5453) % 1; return [x - T.i * 200, z - T.j * 200, a, (car ? 4 : 2) + u * 0.999]; })); C.guests = T => [...H.values()].flatMap(h => h.by.get(T.i + '_' + T.j) || []); C.lanes = T => [...H.values()].flatMap(h => h.ways.get(T.i + '_' + T.j) || []);
      }
      async function come() {
        state = 'coming'; C = C || await city(); C.year = when; if (!D) { D = await fetch(base + Q.file).then(r => { if (!r.ok) throw new Error(Q.file + ' ' + r.status); return r.json(); }); for (const runs of Object.values(D.squares)) for (const r of runs) for (const l of r[2]) for (let i = l[0] === 9 && l.length === 7 && l[3] > 1 ? 6 : 5; i < l.length; i++) l[i] = unstep(l[i]); }
        await Promise.all([C.wear(base + 'khu/ground.webp'), lay(), Q.stuff ? Q.stuff(C, base).then(s => { S = s; }) : null]); if (state !== 'coming') return; state = 'here'; look();
      }
      function part(p) {
        const e = { p, object: null, gone: false }; up.set(p.id, e);
        e.ready = (async () => { const o = await p.make({ THREE, C, D, S, when, hour }), g = o && (o.isObject3D ? o : o.group); if (!o) return; if (g) { if (!g.userData.lit) await C.dress(g); g.name = 'part ' + p.id; } if (e.gone) { away({ ...e, object: o }); return; } e.object = o; if (g) scene.add(g); if (p.setHour) p.setHour(hour, o); })().catch(err => { console.warn('part', p.id + ':', err && err.message || err); }).finally(() => { e.done = true; });
      }
      function away(e) { e.gone = true; if (up.get(e.p.id) === e) up.delete(e.p.id); const o = e.object, g = o && (o.isObject3D ? o : o.group); if (g) { g.removeFromParent(); g.traverse(q => { if (q.isMesh) q.geometry.dispose(); }); } }
      let eye = [1e9, 1e9], look = () => {
        if (state !== 'here') return; const want = Q.parts.filter(p => stood(p) && Math.hypot(p.at[0] - eye[0], p.at[1] - eye[1]) < (p.far || 700)).sort((a, b) => Math.hypot(a.at[0] - eye[0], a.at[1] - eye[1]) - Math.hypot(b.at[0] - eye[0], b.at[1] - eye[1]));
        for (const e of [...up.values()]) if (!stood(e.p) || (e.p.still && !e.p.still(when)) || Math.hypot(e.p.at[0] - eye[0], e.p.at[1] - eye[1]) > (e.p.far || 700) + 120) away(e);
        for (const p of want) if (!up.has(p.id)) { part(p); if (busy !== null && up.size > 6) break; }
      }, last = null, clock_ = 0;
      return {
        get state() { return state; }, up, get data() { return D; }, get stuff() { return S; },
        /** the page keeps its cover on till what is round him stands, when it is here that he arrives */
        get waiting() { return near && (state !== 'here' || turning > 0 || Q.parts.some(p => stood(p) && Math.hypot(p.at[0] - eye[0], p.at[1] - eye[1]) < Math.min(p.far || 700, 260) && !(up.get(p.id) && (up.get(p.id).object || up.get(p.id).done)))); },
        settled: async () => { while (state !== 'here') await new Promise(r => setTimeout(r, 60)); for (;;) { look(); const l = [...up.values()].map(e => e.ready); await Promise.all(l); if (l.length === up.size) return; } },
        setHour(id) { hour = id; for (const e of up.values()) if (e.p.setHour && e.object) e.p.setHour(id, e.object); },
        setWhen(d) { const w = yearly(d); if (w === when) return; when = w; if (C) C.year = w; if (Q.solids) { shared.solids.length = 0; shared.solids.push(...Q.solids(when)); } if (state !== 'here') return; lay().catch(e => console.warn('quarter', Q.id, e)); look(); for (const e of up.values()) if (e.p.setWhen && e.object) e.p.setWhen(when, e.object); },
        animate(dt, clock, cam) {
          if (!cam) return; const x = cam.position.x, z = cam.position.z, d = off(x, z); met = true; near = d < 60 && cam.position.y < 20; eye = [x, z];
          if (d < Q.reach && state === 'away') come().catch(e => { state = 'failed'; console.warn('quarter', Q.id + ':', e && e.message || e); }); else if (d > Q.reach + 200 && state === 'here') { state = 'away'; for (const e of [...up.values()]) away(e); laid = null; if (C.hosts) C.hosts.delete(Q.id); if (Q.leave) Q.leave(C); C.give(Q.id, null); }
          if (state !== 'here') return; if (!last || Math.hypot(last[0] - x, last[1] - z) > 12 || clock - clock_ > 1) { last = [x, z]; clock_ = clock; look(); }
          for (const e of up.values()) if (e.p.tick && e.object) e.p.tick(dt, clock, cam, e.object, { C, D, S, when, hour });
        },
      };
    },
  };
}
