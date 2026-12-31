// South Bay: opens the world the way a visitor would and checks that it holds — the page comes up, the car drives each
// route (to AT&T and back to the hotel; home to Anza two ways, to three places to park) by itself from end to end keeping the rules (the speed each street allows, no leaning in a bend, a full stop
// at a stop sign, never over a line on red) and driving like a car (on a straight street the wheel holds still, the
// body does not rock, the foot does not hunt between the pedals), it keeps off the kerbs, a hand on the wheel works and gives the wheel
// back, the screen shows his list, the way into the parking structure holds (the gate, the floors under the wheels,
// the stall on level 3, the cars standing there), on the freeways the wheels are on the decks and the slope comes and goes
// gently, at home the car stands parked by the kerb with him beside it (a tap on it and he is back at the wheel), and a
// frame never costs more than the ceiling measured on his telephone
// (claude/chuan-dung-the-gioi-3d.md: 460 draw calls, 1.2 M triangles in view; 160 MB of streamed ground).
// Run from the module's folder after a build: node places/south-bay/checks.mjs
import * as CARS from './traffic-checks.mjs';
import { launch, open as openPage } from '../../tools/lib.mjs';
import { SWEEP, tally, linesOf } from '../../tools/walksweep.mjs';
import { FLOOD, rowOf, ZONES_AT, SEEDS } from '../../tools/walkflood.mjs';
import { ROUTE } from '../../tools/walkroute.mjs';
import { straightOf } from '../../tools/route-feel.mjs';

const PLACE = 'south-bay';
const CEIL = { calls: 460, tris: 1.2e6, cabinCalls: 60, mb: 160, held: 49 };
const browser = await launch();
const results = []; const ok = (name, cond, extra = '') => { results.push(cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: PLACE, ...more });
// ROUTES=att-anza-1a,att-anza-2c node places/south-bay/checks.mjs drives only those routes (while one is being worked on:
// the whole set takes the better part of an hour); the checks that are not about one route run all the same
const ONLY = (process.env.ROUTES || '').split(',').filter(Boolean), wanted = id => !ONLY.length || ONLY.includes(id);
// PART=arrivals with ROUTES=…: of those routes only where each ends — the car parked, he beside it, the ground under both — without driving them
const ARRIVALS = process.env.PART === 'arrivals';
const WALKS = (process.env.WALKS || '').split(',').filter(Boolean);      // (WALKS=walk-rb-tea-gardena-le-duong: on foot, these areas alone — after a change that touches only them; the last line says so)

/* ── a wide screen: the routes, driven ── */
const AT_FS = await import('fs');
const ATL = JSON.parse(AT_FS.readFileSync(new URL('../../atlas/atlas.json', import.meta.url)));
// the limits of a driven route's motion: ONE place, read here and by the bake (tools/route-feel.json; worker feel, round 6)
const FEEL = JSON.parse(AT_FS.readFileSync(new URL('../../tools/route-feel.json', import.meta.url)));
{
  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  const routes = await page.evaluate(async () => { window.__world.leaveBy(() => {}); await window.__world.loadAll(); return window.__world.routes(); });   // (leaveBy: a drive out of the ground ends in another page — here it stays on this one)
  const home = routes.filter(r => /^att-anza-[12][abc]$/.test(r.id)), out = routes.filter(r => /^(att-amie|att-hueoi|anza-hueoi)$/.test(r.id)), hotel = routes.filter(r => /^(esa-att|att-esa)$/.test(r.id));   // (routes: the eleven made before round 5, by their ids; the routes from place to place are counted below)
  ok('the routes: to AT&T and back to the hotel; home to Anza by Inglewood Ave or Hawthorne Blvd, to three places to park; to Amie Ave; to Phở Huế Ơi from AT&T and from home', routes.length >= 11 && hotel.length === 2 && hotel.every(r => r.length > 1500 && r.length < 2200) && home.length === 6 && home.every(r => r.length > 12000 && r.length < 15000) && out.length === 3 && out.every(r => r.length > 5000 && r.length < 15000),
    routes.filter(r => [...hotel, ...home, ...out].includes(r)).map(r => `${r.id} ${Math.round(r.length)} m, ${r.ctl.length} signals and signs, ${r.turns.length} turns`).join(' · '));
  // routes: (worker `routes`, round 5) every route says what it joins — the atlas's place and spot ids, the words for the
  // way, the car's stall where it arrives (park: for every destination, the hotel's lot and the garage's stall too) and
  // where it stands where it leaves (start); the routes made from place to place are named by rule
  // (worker places, round 6: the places and the ids' keys are the atlas's and driving.json's, not a list here — a place at
  // level 1 comes with its routes by rule: <from>-<to>[-<via>][-<spot>], via a named way's first word, spot where the place has more than one)
  const rdj = f => JSON.parse((AT_FS).readFileSync(new URL(f, import.meta.url))), DRV = rdj('./data/driving.json');
  const KEYS = Object.fromEntries(ATL.places.filter(p => p.region === 'south-bay' && p.level >= 1).map(p => [p.id, (DRV.places[p.id] || {}).key || p.id]));
  const listed = JSON.parse((await import('fs')).readFileSync(new URL('./world/routes.json', import.meta.url))), PLACES = Object.keys(KEYS);
  // (B3) a route to a place outside the ground (atlas `far`) is `edge` 'out': no spot and no stall at its end, the road goes on; one from there is 'in': no spot and no stall at its beginning, he is on the road already
  const isFar = id => !!(ATL.places.find(p => p.id === id) || {}).far, ends = r => r.edge === 'out' ? isFar(r.toPlace) && !r.toSpot && !r.park : !isFar(r.toPlace) && r.toSpot && r.park && Number.isFinite(r.park.x) && Number.isFinite(r.park.a) && r.park.eye;
  const labelled = r => PLACES.includes(r.fromPlace) && PLACES.includes(r.toPlace) && r.fromPlace !== r.toPlace && (r.edge === 'in' ? isFar(r.fromPlace) && !r.fromSpot : !isFar(r.fromPlace) && r.fromSpot) && r.via && ends(r) && (r.edge === 'in' ? !r.start : r.start && Number.isFinite(r.start.x));
  const named = r => [...hotel, ...home, ...out].some(q => q.id === r.id) || new RegExp(`^${KEYS[r.fromPlace]}-${KEYS[r.toPlace]}(-[a-z]+)?(-${r.toSpot})?$`).test(r.id);
  // held (data/world.py audit): built but not offered — none of them in routes.json or routes/, each with why
  const held = JSON.parse((await import('fs')).readFileSync(new URL('./world/index.json', import.meta.url))).held || [];
  console.log(`held: ${held.length} — ${held.map(h => `${h.id} (${h.why.join('; ')})`).join(' · ') || 'none'}`);
  const fsx = await import('fs');
  ok('no held route is offered', held.every(h => !routes.some(r => r.id === h.id) && !(listed.some(r => r.id === h.id)) && !fsx.existsSync(new URL(`./world/routes/${h.id}.json`, import.meta.url))), `${held.length} held, none offered`);
  ok('every route says what it joins: places and spots, the way, the stall at its end, where it starts', listed.length === routes.length && listed.every(labelled) && listed.every(named),
    `${listed.length} routes; ${listed.filter(r => !labelled(r) || !named(r)).map(r => r.id).join(', ') || 'all labelled and named by rule'}`);
  // (B2, the conductor's ruling of 23/12/2026) where the test on a straight street is measured: every route with 400 m of straight in all on all of it, as before; the others on their longest, or named
  const strs = listed.map(q => [q.id, straightOf(JSON.parse(fsx.readFileSync(new URL(`./world/routes/${q.id}.json`, import.meta.url))).straight)]), few = strs.filter(([, q]) => q.by !== 'all');
  ok('the test on a straight street: a route with more than 400 m of straight is measured on all of it, one with less on its longest if that has 120 m, no other passes unnamed', FEEL.straight.metres === 400 && FEEL.straight.longestAtLeast === 120
    && strs.every(([, q]) => q.by === (q.total > 400 ? 'all' : q.longest >= 120 ? 'longest' : 'none') && q.on.length === (q.by === 'all' ? q.on.length : q.by === 'longest' ? 1 : 0)), `${strs.length - few.length} on all their straights${few.map(([i, q]) => ` · ${i}: ${q.by === 'longest' ? 'its longest,' : 'NOT measured: longest'} ${Math.round(q.longest)} m`).join('')}`);
  // (B2) no drive turns round on a street: nowhere does its line point back the way it came (150° and more) within 40 m of itself; the parking structure's own aisles, behind its gate, are no street
  const roundAt = q => { const J = JSON.parse(fsx.readFileSync(new URL(`./world/routes/${q.id}.json`, import.meta.url))), p = J.pts, gate = J.ctl.find(c => c[1] === 2), inside = s => gate && (gate[0] > J.length / 2 ? s > gate[0] - 5 : s < gate[0] + 5), n = p.length / 2, S = [0], H = []; for (let i = 1; i < n; i++) { const dx = p[2 * i] - p[2 * i - 2], dz = p[2 * i + 1] - p[2 * i - 1]; S.push(S[i - 1] + Math.hypot(dx, dz) / 1000); H.push(Math.atan2(dz, dx)); }
    const lot = s => { if (!(q.toSpot === 'bai-xe' && s > J.length / 2) && !(q.fromSpot === 'bai-xe' && s < J.length / 2)) return false; return !named(s); }, named = s => { let n = ''; for (const [a, v] of J.names) if (a <= s + 0.01) n = v; return n; };   // (E: in a place's own car park, where the way has no street's name: in from the street and back up an aisle is no turning round on a street)
    const byLight = (a, b) => named((a + b) / 2) !== named(a) && named((a + b) / 2) !== named(b) && J.ctl.some(c => c[1] === 0 && c[0] > a - 12 && c[0] < b);   // (E: from one roadway of a wide divided road into the other by the cross street's own piece between them, at its light: out of the plaza at Hawthorne Blvd and 154th St that is the way south)
    for (let i = 0, j = 0; i < H.length; i += 4) { while (j < H.length - 1 && S[j + 1] - S[i] <= 40) j++; if (inside(S[i])) continue; for (let k = i + 1; k <= j; k += 2) if (Math.cos(H[k] - H[i]) < -0.866 && !lot(S[i]) && !lot(S[k]) && !byLight(S[i], S[k])) return [Math.round(S[i]), Math.round(p[2 * i] / 1000), Math.round(p[2 * i + 1] / 1000)]; } return null; };
  const rounds = listed.map(q => [q.id, roundAt(q)]).filter(([, v]) => v);
  ok('no drive turns round on a street: its line never points back the way it came within 40 m, but in a car park or by a cross street at its light', !rounds.length, `${listed.length} routes; ${rounds.map(([i, v]) => `${i} at ${v[0]} m (${v[1]}, ${v[2]})`).join(' · ') || 'none'}; ${((JSON.parse(fsx.readFileSync(new URL('./world/index.json', import.meta.url))).route_lines || {}).no_turning_round || []).length} ways across a divided road's middle not taken`);
  for (const r of routes) {
    if (!wanted(r.id) || ARRIVALS) continue;
    const str = straightOf(JSON.parse(fsx.readFileSync(new URL(`./world/routes/${r.id}.json`, import.meta.url))).straight);
    const run = await page.evaluate(async ([id, ABOVE, LINE, strOn]) => {
      const W = window.__world, D = W.drive(); W.route(id); W.setView('cabin');
      const R = D.route, st = D.state, at = (arr, s) => { let i = 0; while (i < R.n - 2 && R.s[i + 1] <= s) i++; return arr[i]; };
      const out = { t: 0, over: 0, lean: 0, redRun: [], stopsMin: {}, waitsRed: 0, top: 0, arrived: false, calls: 0, tris: 0, cabinCalls: 0, worst: '', off: 0, grade: 0, push: 0, pushAt: '', yTop: 0 };
      let gPrev = st.grade;
      // where the street is straight is the map's word, not the path's (routes.json: straight — the lane's own line turns
      // by no more than 0.6° within 20 m either way): what the car does there is what is held to account
      const onStraight = s => strOn.some(([a, b]) => s >= a && s <= b);
      const deg = 180 / Math.PI, feel = { straightM: R.straight.reduce((a, [p, q]) => a + q - p, 0), wheelOnStraight: 0, rollOnStraight: 0, sideOnStraight: 0, yawOnStraight: 0, swings: 0, moving: 0, pedal: 0, jerk: 0, wheelRate: 0, wheelRateFast: 0, sideJerk: 0, sideJerkAt: '' };
      let pSide = st.v * st.v * Math.tan(st.wheel / 14.6) / 2.775;                  // (nought where it stands; a drive that begins on the move has it already)
      let wLast = 0, wDir = 0, wBase = 0, aSide = 0, pAcc = 0, pWheel = st.wheel * deg, pHead = st.heading;
      for (const c of R.ctl) if (c.kind === 1) out.stopsMin[c.at] = 99;
      let prev = st.s, red = false, nextCost = 0;
      // the parking structure: the gate (a full stop; the arm down when the car draws up, up when its bumper passes, down again
      // behind it), the slope under the car (how fast it changes), the cars standing in the stalls (how near the car's body comes)
      const G = W.site('garage-940-nash'), gar = { y0: st.y, yTop: 0, gradeRate: 0, grade: 0, gateMin: 99, armStop: -1, armPass: -1, armsUp: 0, clear: 99, clearAt: '', inside: 0 };
      const gate = R.ctl.find(c => c.kind === 2); let pGrade = st.grade, passedAt = -1;
      const arrives = !!gate && gate.at > R.length / 2;                        // (a route that ends up the structure meets its gate near its end; one from it, near its start — worker feel, round 6: by the gate, not by the id, which a place key with digits did not match)
      const inGarage = () => !gate || (arrives ? st.s > gate.at - 5 : st.s < gate.at + 5);   // (the slope in the structure is its own: the freeways' are checked below)
      const body = [[2.42, 0.915], [2.42, -0.915], [-2.42, 0.915], [-2.42, -0.915], [2.42, 0], [-2.42, 0], [0, 0.915], [0, -0.915], [1.2, 0.915], [1.2, -0.915], [-1.2, 0.915], [-1.2, -0.915]];
      /* (A3, the conductor's ruling of 23/12) another car is a reason to change pedals, as a signal is: one for each stretch in which the car ahead
         (W.lead(): what the drive itself follows) is what holds him — the speed the drive allows behind it (engine/world/drive.js `behind`) is
         under what the road and the next line would let him do, and no more than he does —, and in stop-and-go one for each standstill in it.
         A stretch is over when no car has held him for 2 s; half a second of it is none */
      const ahead = { n: 0, on: 0, off: 9, stands: 0, moved: false, open: false }, holds = () => {
        const L = W.lead(); if (!L) return false; const v = st.v, room = L.g - 2.1, may = L.most !== undefined ? L.most : room <= 0.02 ? Math.max(0, Math.min(L.v, v) - 0.6 - (room < 0 ? 0.6 : 0)) : Math.min(Math.sqrt(L.v * L.v + 2 * 1.7 * 0.9 * room), Math.max(0, L.v + (room - 1.4 * L.v) / 1.6 + (L.v < 1 ? 0.25 : 0)));
        return may < Math.min(D.speedAt(st.s), st.room < 160 ? Math.sqrt(2 * 1.7 * 0.92 * Math.max(0, st.room - 0.35)) : 1e9) && may < v + 0.3; };
      let stands = 0; for (let k = 0; k < 60000 && !out.arrived; k++) {
        W.step(0.05); out.t += 0.05;
        /* (27/12) between two frames of a page the squares come in; between two steps of this loop nothing does. The cars before him stand where their lane's next square is not in yet, he
           behind them, and the one place that waits for it comes only as he drives on: with the machine busy three drives of 27/12's long check stood so to the end (att-anza-2c on the ramp
           to I-405 S, 3794 m; four seconds of a page's own time, and they drove on). So where he stands for two seconds the squares round him are waited for, as at every place a frame is measured */
        if (st.v > 0.05) stands = 0; else if (++stands % 40 === 0) for (let w = 0; w < 60 && !W.settled(1); w++) await new Promise(f => setTimeout(f, 50));
        if (holds()) { ahead.on += 0.05; ahead.off = 0; if (!ahead.open && ahead.on > 0.5) { ahead.open = true; ahead.n++; ahead.stands = 0; } } else { ahead.off += 0.05; if (ahead.off > 2) { ahead.open = false; ahead.on = 0; } }
        if (st.v > 1) ahead.moved = true; else if (st.v < 0.05 && ahead.moved) { ahead.moved = false; if (ahead.open && ahead.off === 0 && ++ahead.stands > 1) ahead.n++; }
        if (st.v > 0.5) { const push = st.v * Math.abs(st.grade - gPrev) / 0.05; if (push > out.push) { out.push = push; out.pushAt = `${Math.round(st.s)} m at ${Math.round(st.v * 3.6)} km/h`; } }   // (the push up or down a change of slope gives: speed × how fast the slope turns)
        out.grade = Math.max(out.grade, Math.abs(st.grade)); out.yTop = Math.max(out.yTop, st.y); gPrev = st.grade;
        if (G) {
          if (inGarage()) { gar.yTop = Math.max(gar.yTop, st.y); gar.grade = Math.max(gar.grade, Math.abs(st.grade)); gar.gradeRate = Math.max(gar.gradeRate, Math.abs(st.grade - pGrade) / 0.05); } pGrade = st.grade;
          const arms = G.arms(), up = Math.max(...arms);
          if (gate) {
            if (st.s > gate.at - 2.5 && st.s < gate.at + 1) { gar.gateMin = Math.min(gar.gateMin, st.v); if (st.v < 0.05 && gar.armStop < 0) gar.armStop = up; }
            if (prev < gate.at + 0.5 && st.s >= gate.at + 0.5) { gar.armPass = up; gar.armsUp = arms.filter(a => a > 0.5).length; passedAt = out.t; }
            if (passedAt > 0 && out.t > passedAt + 8 && gar.armAfter == null) gar.armAfter = up;
          }
          const c = Math.cos(st.heading), s = Math.sin(st.heading);
          for (const [px, py, pz] of G.parked) {
            if (Math.abs(py - st.y) > 1.6 || Math.abs(px - st.x) > 6 || Math.abs(pz - st.z) > 7) continue;
            gar.inside++;
            for (const [f, l] of body) {                                             // points of the car's outline against the standing car's (0.89 × 2.28 m either way of its middle)
              const x = st.x + c * f - s * l, z = st.z + s * f + c * l, d = Math.hypot(Math.max(0, Math.abs(x - px) - 0.89), Math.max(0, Math.abs(z - pz) - 2.28));
              if (d < gar.clear) { gar.clear = d; gar.clearAt = `${Math.round(st.s)} m`; }
            }
          }
        }
        const v = st.v, cap = at(R.cap, st.s), kap = Math.abs(at(R.k, st.s));
        out.top = Math.max(out.top, v); out.over = Math.max(out.over, v - cap); out.lean = Math.max(out.lean, v * v * kap); out.off = Math.max(out.off, Math.abs(st.lat));
        // how it drives: the wheel's swings of 2° and more, what the wheel, the body and the sideways push do on a straight, the foot's changes of pedal
        const w = st.wheel * deg;
        if (wDir === 0) { if (Math.abs(w - wBase) > 2) { wDir = w > wBase ? 1 : -1; wLast = w; } }
        else if (wDir > 0) { if (w > wLast) wLast = w; else if (wLast - w > 2) { feel.swings++; wDir = -1; wLast = w; } }
        else { if (w < wLast) wLast = w; else if (w - wLast > 2) { feel.swings++; wDir = 1; wLast = w; } }
        if (v > 0.5) feel.moving += 0.05;
        if (onStraight(st.s)) {
          feel.wheelOnStraight = Math.max(feel.wheelOnStraight, Math.abs(w)); feel.rollOnStraight = Math.max(feel.rollOnStraight, Math.abs(st.roll) * deg);
          feel.sideOnStraight = Math.max(feel.sideOnStraight, v * v * kap); feel.yawOnStraight = Math.max(feel.yawOnStraight, Math.abs(st.heading - pHead) / 0.05 * deg);
        }
        const side = st.acc > 0.3 ? 1 : st.acc < -0.3 ? -1 : 0; if (side && side !== aSide) { if (aSide) feel.pedal++; aSide = side; }
        feel.jerk = Math.max(feel.jerk, Math.abs(st.acc - pAcc) / 0.05); pAcc = st.acc; pHead = st.heading;
        const wr = Math.abs(w - pWheel) / 0.05; feel.wheelRate = Math.max(feel.wheelRate, wr); if (v > 8) feel.wheelRateFast = Math.max(feel.wheelRateFast, wr); pWheel = w;
        // (how fast the sideways push grows as the wheel is turned — speed² × the bend's change: 40° a second of wheel is brisk at 30 km/h and violent at 100)
        const push = v * v * Math.tan(st.wheel / 14.6) / 2.775, sj = Math.abs(push - pSide) / 0.05; if (v > ABOVE && sj > feel.sideJerk) { feel.sideJerk = sj; feel.sideJerkAt = `${Math.round(st.s)} m at ${Math.round(v * 3.6)} km/h`; } pSide = push;
        for (const c of R.ctl) {
          if (c.kind === 1) { if (st.s > c.at - 2.5 && st.s < c.at + 1) out.stopsMin[c.at] = Math.min(out.stopsMin[c.at], v); }
          else if (c.kind === 0 && prev < c.at + LINE && st.s >= c.at + LINE && W.signal(c.junction, c.group, W.clock()) === 0) out.redRun.push(c.at);
        }
        if (st.waiting === 'red' && !red) out.waitsRed++; red = st.waiting === 'red';
        if (st.s >= nextCost) {                                                  // what a frame costs here, once the ground round the car is in place
          nextCost = st.s + (R.length > 5000 ? 150 : 40);                       // (on a route of 13 km, every 150 m)
          for (let w = 0; w < 60 && !W.settled(1); w++) await new Promise(f => setTimeout(f, 50));
          W.step(1e-6); const c = W.cost();
          if (c.world.calls > out.calls || c.world.tris > out.tris) out.worst = `${Math.round(st.s)} m: ${c.world.calls} calls, ${Math.round(c.world.tris / 1000)}k triangles`;
          out.calls = Math.max(out.calls, c.world.calls); out.tris = Math.max(out.tris, c.world.tris); out.cabinCalls = Math.max(out.cabinCalls, c.cabin.calls);
          if (c.shadow) { out.shadowN = (out.shadowN || 0) + 1; out.shadowCalls = Math.max(out.shadowCalls || 0, c.shadow.calls); out.shadowTris = Math.max(out.shadowTris || 0, c.shadow.tris); }   // (the sun's shadow, when a measure falls on a frame that draws it again)
        }
        prev = st.s; out.arrived = st.phase === 'arrived';
      }
      out.feel = feel; out.events = R.ctl.length + R.turns.length; out.ahead = ahead.n;
      if (G) { gar.arrives = arrives; for (let k = 0; k < 200; k++) W.step(0.05); gar.armEnd = Math.max(...G.arms()); gar.gates = st.gates; gar.yEnd = st.y; gar.head = st.heading; gar.gate = !!gate; out.gar = gar; }
      out.tiles = W.tiles(); out.end = [st.x, st.z]; if (!out.arrived) { const n = v => +(+v).toFixed(1), L = W.lead(), T = W.traffic(), c = L && T.cars.find(q => q.id === L.id); out.stuck = `at ${n(st.s)} m (${n(st.x)}, ${n(st.z)}), ${st.waiting || 'nothing said'}, room ${n(st.room)}; before it ${c ? `#${c.id} ${n(L.g)} m, stood ${n(c.stood)} s, ${c.why} ${c.no || ''}, head ${c.root ? `#${c.root.id} ${c.root.why} ${c.root.no || ''}` : 'itself'}` : 'nobody'}`; } return out;
    }, [r.id, FEEL.sideJerkAbove, FEEL.red.line, str.on]);
    // the same drive on an empty road (its cars taken off, and put on again after): the old sum, as it always was
    const alone = await page.evaluate(async id => {
      const W = window.__world, T = W.traffic(); if (!T) return null; const step = T.step, st = W.drive().state, out = { pedal: 0, jerk: 0, cars: 0, arrived: false }; T.step = () => {}; T.empty();
      await W.route(id); W.at(0); W.go(); W.step(1e-6); let side = 0, a = st.acc;
      for (let k = 0; k < 60000 && !out.arrived; k++) { W.step(0.05); const s = st.acc > 0.3 ? 1 : st.acc < -0.3 ? -1 : 0; if (s && s !== side) { if (side) out.pedal++; side = s; } out.jerk = Math.max(out.jerk, Math.abs(st.acc - a) / 0.05); a = st.acc; out.cars = Math.max(out.cars, T.cars.length); out.arrived = st.phase === 'arrived'; if (k % 2000 === 1999) await new Promise(f => setTimeout(f, 0)); }
      T.step = step; return out; }, r.id);
    const stops = Object.entries(run.stopsMin);
    ok(`${r.id}: the car arrives by itself`, run.arrived, `${Math.round(run.t)} s for ${Math.round(r.length)} m, at most ${(run.top * 2.237).toFixed(0)} mph; waited at ${run.waitsRed} red light(s)${run.stuck ? ' — it stands ' + run.stuck : ''}`);
    ok(`${r.id}: never faster than the street allows`, run.over < FEEL.over, `over by at most ${run.over.toFixed(2)} m/s`);
    ok(`${r.id}: no leaning in the bends`, run.lean < FEEL.lean, `${run.lean.toFixed(2)} m/s² sideways at most`);
    const f = run.feel;
    // (B2: a route without 400 m of straight in all is measured on its longest one, or named as not measured: tools/route-feel.mjs straightOf)
    if (str.by === 'none') console.log(`NOT MEASURED · ${r.id}: on a straight street the car goes straight — not measured: longest straight ${Math.round(str.longest)} m (${FEEL.straight.longestAtLeast} m asked)`);
    else ok(`${r.id}: on a straight street the car goes straight`, f.wheelOnStraight < FEEL.straight.wheel && f.rollOnStraight < FEEL.straight.roll && f.sideOnStraight < FEEL.straight.side && f.yawOnStraight < FEEL.straight.yaw,
      `${str.by === 'all' ? Math.round(str.total) : `its longest straight, ${Math.round(str.longest)}`} m of straight street: the wheel within ${f.wheelOnStraight.toFixed(1)}° of the middle, the body within ${f.rollOnStraight.toFixed(2)}°, the nose turning ${f.yawOnStraight.toFixed(2)}° a second at most, ${f.sideOnStraight.toFixed(2)} m/s² sideways`);
    const perMin = f.swings / (f.moving / 60);
    // (the sideways push may grow by 3 m/s³ at most: the brisk end of an ordinary change of lane — a hand sawing at the
    // wheel at speed gives far more; the hotel's streets stay under 1)
    ok(`${r.id}: the wheel is turned, not sawn at`, perMin < FEEL.swingsPerMin && f.wheelRate < FEEL.wheelRate && f.sideJerk < FEEL.sideJerk,
      `${f.swings} turns of the wheel's direction (2° and more) in ${Math.round(f.moving)} s of moving: ${perMin.toFixed(1)} a minute; the wheel never faster than ${Math.round(f.wheelRate)}° a second (${Math.round(f.wheelRateFast)}° a second above 18 mph); above it the sideways push grows by ${f.sideJerk.toFixed(2)} m/s³ at most (${f.sideJerkAt})`);
    ok(`${r.id}: the foot does not hunt between the pedals`, f.pedal <= FEEL.pedal.perEvent * (run.events + run.ahead) + FEEL.pedal.more && f.jerk < FEEL.jerk, `${f.pedal} changes of pedal for ${run.events} signals, signs and turns and ${run.ahead} cars ahead; the push never grows faster than ${f.jerk.toFixed(1)} m/s³`);
    if (alone) ok(`${r.id}: with the other cars taken off the road the foot does not hunt either, by the signals, signs and turns alone`, alone.arrived && alone.cars === 0 && alone.pedal <= FEEL.pedal.perEvent * run.events + FEEL.pedal.more && alone.jerk < FEEL.jerk, `${alone.pedal} changes of pedal for ${run.events} signals, signs and turns; the push never grows faster than ${alone.jerk.toFixed(1)} m/s³`);
    ok(`${r.id}: a full stop at every stop sign`, stops.every(([, v]) => v < FEEL.stop), stops.map(([at, v]) => `at ${Math.round(at)} m down to ${v.toFixed(2)} m/s`).join(', ') || 'no stop sign on this route');
    ok(`${r.id}: never over a line on red`, run.redRun.length === 0, run.redRun.join(', '));
    ok(`${r.id}: it keeps to its lane`, run.off < FEEL.lane);
    ok(`${r.id}: a frame stays under the ceiling`, run.calls <= CEIL.calls && run.tris <= CEIL.tris && run.cabinCalls <= CEIL.cabinCalls, `world ${run.calls} calls / ${Math.round(run.tris / 1000)}k triangles at most (${run.worst}); cabin ${run.cabinCalls} calls${run.shadowN ? `; the sun's shadow, drawn again on ${run.shadowN} of the frames measured: ${run.shadowCalls} calls / ${Math.round(run.shadowTris / 1000)}k triangles more at most` : ''}`);
    if (run.gar && run.gar.gate) {
      const g = run.gar, deg = 180 / Math.PI, up = g.arrives;
      ok(`${r.id}: a full stop at the parking structure's gate, and the arm answers`, g.gates === 1 && g.gateMin < 0.05 && g.armStop >= 0 && g.armStop < 0.35 && g.armPass > 0.9 && g.armsUp === 1 && g.armEnd < 0.02,
        `down to ${g.gateMin.toFixed(2)} m/s; the arm ${Math.round(g.armStop * 100)}% up as the car stops, ${Math.round(g.armPass * 100)}% as its bumper passes (${g.armsUp} arm up), ${Math.round(g.armEnd * 100)}% afterwards`);
      ok(`${r.id}: ${up ? 'up to level 3' : 'down from level 3'} on a slope that comes and goes gently`, Math.abs((up ? g.yEnd : g.y0) - 7.6) < 0.03 && Math.abs(up ? g.y0 : g.yEnd) < 0.03 && Math.abs(g.yTop - 7.6) < 0.03 && g.grade * deg < FEEL.garage.grade && g.gradeRate * deg < FEEL.garage.gradeRate,
        `from ${g.y0.toFixed(2)} m to ${g.yEnd.toFixed(2)} m; ${(g.grade * deg).toFixed(2)}° at the steepest, changing by ${(g.gradeRate * deg).toFixed(2)}° a second at most`);
      ok(`${r.id}: clear of the cars standing in the stalls`, g.inside > 500 && g.clear > 0.3, `${g.clear.toFixed(2)} m at the nearest (${g.clearAt})`);
    }
    if (/^att-anza-/.test(r.id) || run.yTop > FEEL.freeways.above) {                              // (the routes home, and any other that goes over the freeways' bridges)
      const deg = 180 / Math.PI;
      // (no steeper than a ramp is built, 9.8 %; a crest or a dip pushes the car up or down no more than 1.5 m/s² —
      // the heights are rounded for 1 m/s² at the road's speed (data/heights.py); a roller coaster gives 3 and more)
      ok(`${r.id}: over the freeways' bridges and ramps the slope comes and goes gently`, run.yTop > FEEL.freeways.above && run.grade * deg < FEEL.freeways.grade && run.push < FEEL.freeways.push,
        `up to ${run.yTop.toFixed(1)} m above the ground; ${(run.grade * deg).toFixed(2)}° (${(Math.tan(run.grade) * 100).toFixed(1)} %) at the steepest; a change of slope pushes ${run.push.toFixed(2)} m/s² at most (${run.pushAt})`);
    }
    ok(`${r.id}: the ground streams without a failure`, run.tiles.failed === 0 && run.tiles.worker && run.tiles.held <= CEIL.held && run.tiles.mb <= CEIL.mb, `${run.tiles.built} squares built (${run.tiles.msAvg} ms each, ${run.tiles.msMax.toFixed(0)} ms at most), ${run.tiles.held} held, ${run.tiles.mb} MB`);
  }

  /* the wheels never climb a kerb: looking straight down under the car's middle and both sides, along the first route */
  for (const id of routes.map(r => r.id).filter(id => wanted(id) && !ARRIVALS)) {
  const kerb = await page.evaluate(async ([id, K]) => {                                            // (K: the wheels' numbers, tools/route-feel.json `wheels` — the bake's audit reads the same)
    const far = ((window.__world.routes().find(r => r.id === id) || {}).length || 0) > K.far, every = far ? K.everyFar : K.every, settle = far ? 240 : 120;   // (a route of more than 5 km is looked at every 6 m)
    const W = window.__world, D = W.drive(); W.route(id);
    const T = await import(document.querySelector('script[type=module]') ? 'https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js' : '');
    const ray = new T.Raycaster(), down = new T.Vector3(0, -1, 0), bad = [], air = [], st = D.state, R = D.route; let n = 0, decks = 0;
    const shown = o => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
    for (let s = 2; s < R.length - 1; s += every) {
      const ground = async () => { for (let w = 0; w < 80 && !W.settled(1); w++) await new Promise(f => setTimeout(f, 50)); W.step(1e-6); };
      W.at(s); if (Math.round(s) % settle < every) await ground();
      const cast = () => {
        const nx = -Math.sin(st.heading), nz = Math.cos(st.heading), fx = Math.cos(st.heading), fz = Math.sin(st.heading), got = [];
        for (const along of K.along) for (const off of K.off) {                          // under the back wheels and the front ones
          const floor = st.y + Math.tan(st.grade) * (along - 1.3875);                                // where the path has these wheels (the car's middle, st.x/z/y, is 1.39 m ahead of its back axle)
          ray.set(new T.Vector3(st.x + fx * (along - 1.3875) + nx * off, floor + K.from, st.z + fz * (along - 1.3875) + nz * off), down); ray.far = K.reach;      // from the height of the car's roof down
          got.push([along, off, floor, ray.intersectObjects(W.scene().children.filter(c => c.name === 'tiles' || c.name.startsWith('site')), true).find(h => shown(h.object) && !h.object.isInstancedMesh && !h.object.isSprite)]);
        }
        return got;
      };
      // (decks, round 6: off the ground, where a ray finds no deck the ground may not have streamed yet — this loop waits
      // for it only every `settle` m: at 224 m of hueoi-att nothing was there, and the same rays once it had come found
      // the deck 1 cm under every wheel. So there it waits for the ground as at `settle`, and casts again: what is still
      // missing then is a hole)
      let got = cast();
      if (got.some(([, , floor, hit]) => floor > 0.3 && (!hit || hit.point.y - floor < -0.09))) { await ground(); got = cast(); }
      for (const [along, off, floor, hit] of got) {
        n++; if (hit && hit.point.y - floor > K.rise) bad.push(`${Math.round(s)} m (${along ? 'front' : 'back'} ${off}): ${(hit.point.y - floor).toFixed(2)} m, ${hit.object.name || hit.object.parent.name}`);
        if (floor > 0.3) { decks++; if (!hit || hit.point.y - floor < -0.09) air.push(`${Math.round(s)} m (${along ? 'front' : 'back'} ${off}): ${hit ? (hit.point.y - floor).toFixed(2) + ' m' : 'nothing under it'}`); }   // off the ground: a deck must be there
      }
    }
    return { n, bad, air, decks };
  }, [id, FEEL.wheels]);
  ok(`${id}: the wheels keep off the kerbs and the islands`, kerb.bad.length === 0, kerb.bad.length ? kerb.bad.slice(0, 6).join(' · ') + (kerb.bad.length > 6 ? ` … ${kerb.bad.length} in all` : '') : `${kerb.n} points looked at`);
  // (asked of a route that leaves the ground — through the parking structure, over the freeways — as its baked path says
  // by carrying heights; one that keeps to the streets, as from home to the centre on Inglewood Ave, has no deck to be on)
  const ys = JSON.parse((await import('fs')).readFileSync(new URL(`./world/routes/${id}.json`, import.meta.url))).y, leaves = !!ys, up = leaves ? ys.filter(v => v > 300).length / ys.length * kerb.n : 0;   // (up: of the points looked at, how many that path has above the ground — all of them must have been asked for a deck: 900 was the least of the drives there were when this was written, and a drive that climbs a ramp to where the ground ends has 835)
  if (leaves) ok(`${id}: ${/^att-anza-/.test(id) ? 'in the parking structure and on the freeways\' bridges' : 'in the parking structure'} the wheels are on its decks`, up > 100 && kerb.decks > 0.98 * up && kerb.air.length === 0, kerb.air.length ? kerb.air.slice(0, 6).join(' · ') + (kerb.air.length > 6 ? ` … ${kerb.air.length} in all` : '') : `${kerb.decks} points above the ground (${Math.round(up)} by its path), a deck within 9 cm under each`);
  else ok(`${id}: the route keeps to the ground, and so does the car`, kerb.decks === 0, `${kerb.decks} points above the ground`);
  }

  { // (B1) a deck cut at a tile's edge is one deck: over I-405, where the drive from Gardena to the garage goes from one tile to the next, rays 0.02 mm apart, 0.6 mm either way,
    // at seven places across the road — none falls between the two (before: a crack of 0.04–0.17 mm; the wheel's ray at 9044 m of gardena-2112-att fell through it)
    // (w41: the place is found in the tiles: the ramps drawn anew led that drive off the seam that was written here)
    const fs = await import('fs'), at = f => new URL('./world/' + f, import.meta.url), R = JSON.parse(fs.readFileSync(at('routes/gardena-2112-att.json'))), T5 = v => Math.floor(v / 500), ends = (i, j) => { const f = at(`tiles/${i}_${j}.json`); if (!fs.existsSync(f)) return []; const o = [];
      for (const e of JSON.parse(fs.readFileSync(f)).f || []) { const n = (e.length - 6) >> 2; if (e[0] !== 0 || n < 2) continue; const P = k => [i * 500 + e[6 + 4 * k] / 10, j * 500 + e[7 + 4 * k] / 10]; for (const [k, q] of [[0, 1], [n - 1, n - 2]]) { const a = P(k), b = P(q), l = Math.hypot(a[0] - b[0], a[1] - b[1]), s = k ? 1 : -1; o.push({ x: a[0], z: a[1], y: e[8 + 4 * k] / 100, fx: s * (a[0] - b[0]) / l, fz: s * (a[1] - b[1]) / l, l: e[2] / 10, r: e[3] / 10 }); } } return o; };
    const SEAM = (() => { let best = null; for (let i = 0; i + 1 < R.y.length; i++) { const x = R.pts[2 * i] / 1000, z = R.pts[2 * i + 1] / 1000, x2 = R.pts[2 * i + 2] / 1000, z2 = R.pts[2 * i + 3] / 1000, y = R.y[i] / 1000; if (y < 3 || (T5(x) === T5(x2) && T5(z) === T5(z2))) continue;
      for (const a of ends(T5(x), T5(z))) for (const b of ends(T5(x2), T5(z2))) if (Math.hypot(a.x - b.x, a.z - b.z) < 0.06 && Math.abs(a.y - y) < 1 && Math.hypot(a.x - x, a.z - z) < 14 && (!best || Math.min(a.l + a.r, b.l + b.r) > best.w)) best = { x: a.x, z: a.z, fx: a.fx, fz: a.fz, s: i / 2 + (a.x - x) * a.fx + (a.z - z) * a.fz, l: Math.min(a.l, b.l), r: Math.min(a.r, b.r), w: Math.min(a.l + a.r, b.l + b.r) }; } return best; })();
    const seam = await page.evaluate(async Q => {
      const W = window.__world, T = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js'), ray = new T.Raycaster(), down = new T.Vector3(0, -1, 0);
      W.route('gardena-2112-att'); const st = W.drive().state;
      for (const s of [Q.s - 44, Q.s]) { W.at(s); for (let w = 0; w < 200 && !W.settled(1); w++) await new Promise(f => setTimeout(f, 50)); W.step(1e-6); }
      const y = st.y + 1.5, P = (u, v) => [Q.x + Q.fx * u - Q.fz * v, Q.z + Q.fz * u + Q.fx * v], decks = new Set();
      const hit = (u, v, o, deep) => { const [x, z] = P(u, v); ray.set(new T.Vector3(x, y, z), down); ray.far = 2.2; return ray.intersectObjects(o, deep).filter(h => h.object.name === 'conc' || h.object.name === 'road'); };   // (road: a deck's asphalt — its shoulder here since 27/12, as in the picture from above; the streets' own ground lies 4 m lower, past the ray's reach)
      // (both tiles in place first: the ground streams as the car comes by)
      const V = [0, 1, 2, 3, 4, 5, 6].map(k => -Q.l + 1.5 + (Q.l + Q.r - 3) * k / 6); let sides = 0;
      for (let w = 0; w < 40 && sides < 2 * V.length; w++) { W.at([Q.s - 14, Q.s + 16, Q.s][w % 3]); W.step(1e-6); await new Promise(f => setTimeout(f, 500)); W.step(1e-6); decks.clear(); sides = 0; const tiles = W.scene().children.filter(c => c.name === 'tiles'); for (const u of [-.5, .5]) for (const v of V) { const h = hit(u, v, tiles, true); if (h.length) sides++; for (const q of h) decks.add(q.object); } }
      const O = [...decks]; let n = 0, miss = 0; for (const v of V) for (let k = -30; k <= 30; k++) { n++; if (!hit(k * 2e-5, v, O, false).length) miss++; }
      return { n, miss, sides, of: 2 * V.length };
    }, SEAM);
    ok("a freeway's deck cut at a tile's edge is one deck: no ray falls between its two halves", seam.sides === seam.of && seam.n > 400 && seam.miss === 0, `${seam.n} rays across the seam, ${seam.miss} through it; half a metre to either side the deck is there at ${seam.sides} of ${seam.of} places`);
  }

  /* home: at the end of a route home the page fades, the car stands parked (none is driven: he asked for that,
     27/11/2026), he stands by it looking at it; a tap on it and he is back at the wheel. Behind the building, at
     Spencer St by Earl St, at Emerald St by the park — the same three for either way home. */
  for (const id of ['att-anza-1a', 'att-anza-1b', 'att-anza-1c', 'att-hueoi', 'anza-hueoi', ...routes.map(r => r.id).filter(id => wanted(id) && /^(esa|att|amie|hueoi)-anza(-[a-z]+)?-(sau-nha|spencer-earl|emerald)$|^(esa|amie)-hueoi$/.test(id))].filter(id => routes.some(r => r.id === id))) {
    const a = await page.evaluate(async id => {
      const W = window.__world, T = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js');
      W.route(id); W.go(); document.getElementById('b-skip').click(); await new Promise(f => setTimeout(f, 1300));
      // (the page's frames are stopped here and the ground streams only as they run: the wait steps, as the page's own
      //  loop would — waiting still, the ground under an arrival was whatever an earlier check had left in memory)
      for (let w = 0; w < 160 && !W.settled(1); w++) { W.step(1 / 60); await new Promise(f => setTimeout(f, 50)); } W.step(1 / 60); W.draw();
      const f = W.foot(), c = W.myCar(), R = W.drive().route, P = R.park, other = R.id.replace('-1', '-2');
      const solid = W.scene().children.filter(o => o.name === 'tiles' || o.name.startsWith('site')), shown = o => { for (let q = o; q; q = q.parent) if (!q.visible) return false; return true; };
      const ray = new T.Raycaster(), down = new T.Vector3(0, -1, 0), a = P.a, under = [];
      for (const [lx, lz] of [[2.2, 0.8], [2.2, -0.8], [-2.2, 0.8], [-2.2, -0.8], [0, 0]]) {   // under the car's corners and its middle: the street's own surface
        ray.set(new T.Vector3(c.position.x + lx * Math.cos(a) - lz * Math.sin(a), 1.6, c.position.z + lx * Math.sin(a) + lz * Math.cos(a)), down); ray.far = 2.2;
        const hit = ray.intersectObjects(solid, true).find(h => shown(h.object) && !h.object.isInstancedMesh && !h.object.isSprite); under.push(hit ? +hit.point.y.toFixed(3) : null);
      }
      const eye = new T.Vector3(f.x, f.y, f.z), mid = new T.Vector3(c.position.x, 0.75, c.position.z), d = mid.clone().sub(eye), dist = d.length();   // (the eye: a walker's, engine/nav.js)
      ray.set(eye, d.normalize()); ray.far = dist + 3;
      const first = ray.intersectObjects([...c.userData.pick, ...solid], true).find(h => shown(h.object) && !h.object.isSprite);
      ray.set(eye, down); ray.far = 2.5; const feet = ray.intersectObjects(solid, true).find(h => shown(h.object) && !h.object.isInstancedMesh && !h.object.isSprite);
      let look = Math.atan2(c.position.z - f.z, c.position.x - f.x) - f.yaw; look = Math.atan2(Math.sin(look), Math.cos(look));
      // where the car's middle is on the screen (the eye looks at it, tilted down by its pitch), then a tap on the sky and one on the car
      const fov = 62 * Math.PI / 180, sx = Math.tan(look) / (Math.tan(fov / 2) * innerWidth / innerHeight), sy = Math.tan(Math.atan2(0.75 - f.y, Math.hypot(c.position.x - f.x, c.position.z - f.z)) - f.pitch) / Math.tan(fov / 2);
      return { foot: !!f, view: document.documentElement.dataset.view, shown: c.visible, under, dist: +dist.toFixed(2), look: +(look * 180 / Math.PI).toFixed(1), seesCar: !!first && c.userData.pick.includes(first.object), feet: feet ? +feet.point.y.toFixed(3) : null,
        at: [Math.round((1 + sx) / 2 * innerWidth), Math.round((1 - sy) / 2 * innerHeight)], to: R.to, said: document.getElementById('arrive-b').textContent };
    }, id);
    await page.mouse.click(Math.round(page.viewportSize().width / 2), 30); await new Promise(f => setTimeout(f, 1200));
    const sky = await page.evaluate(() => !!window.__world.foot());
    await page.mouse.click(a.at[0], a.at[1]); await new Promise(f => setTimeout(f, 1400));
    const tap = await page.evaluate(() => ({ foot: !!window.__world.foot(), view: document.documentElement.dataset.view, unit: document.getElementById('panel').classList.contains('open'), tab: String(window.__world.panelState().tab === 'near'), car: window.__world.myCar().visible }));   // (round 5: getting in opens the panel Đi đâu on "Quanh đây", where the car screen's list of routes opened before)
    await page.evaluate(() => window.__world.panel(false));
    ok(`${id}: arrived, the car stands parked and he stands by it, looking at it`, a.foot && a.view === 'foot' && a.shown && a.dist > 2.5 && a.dist < 7 && Math.abs(a.look) < 2 && a.seesCar,
      `${a.to}: the car ${a.dist} m off, ${a.look}° from straight ahead, ${a.seesCar ? 'nothing between' : 'something in between'}; "${a.said}"`);
    ok(`${id}: the car stands on the street, and he on the ground`, a.under.every(y => y !== null && y < 0.09) && a.feet !== null && a.feet < 0.3,
      `under its corners and middle at ${a.under.map(y => y === null ? '—' : y.toFixed(2)).join(', ')} m; under his feet ${a.feet === null ? 'nothing' : a.feet.toFixed(2) + ' m'}`);
    ok(`${id}: a tap on the sky leaves him standing; a tap on the car and he is at the wheel`, sky && !tap.foot && tap.view === 'cabin' && !tap.car && tap.unit && tap.tab === 'true',
      `${sky ? 'still standing after the sky' : 'NOT standing after the sky'}; after the car: ${tap.view}, the panel Đi đâu ${tap.unit ? 'open on the places near by' : 'shut'}`);
  }


  /* the plants (engine/plants.js): near the car a tree is drawn leaf by leaf and a palm has its head of leaves, each
     of them once (its far shape put away meanwhile); the leaf pictures keep their cover in their smaller copies; the
     wind's clock runs with the world's */
  const plants = await page.evaluate(async () => {
    const W = window.__world; await W.route('esa-att'); const out = { spots: [] };   // (a route is loaded when chosen: wait for it)
    for (const s of [1330, 330, 1020]) {                                             // (B2: the same three places, in the order of what stands there since the roadside is as it was SEEN: the first of the many trees, the last of the palms — Mariposa's north side and Lairport have no street trees; 1/1/2027: the last at 1,020 m, it was 900: since they stand where the survey has them twelve palms stand there, and five where it was)
      W.at(s); for (let w = 0; w < 120 && (w < 10 || !W.settled(1)); w++) { W.step(1e-6); await new Promise(f => setTimeout(f, 50)); } W.step(0.05); W.step(0.05);   // (the ground streams as the world steps: waited for without a step, nothing came near a spot two squares from the start)
      const near = W.near(), tiles = W.scene().getObjectByName('tiles'), e = W.eye(); let hidden = 0, pooled = 0, far = 0, nearest = 1e9, heads = 0, bare = 0;
      for (const g of tiles.children) {
        if (g.name.startsWith('near trees')) { pooled += g.count; continue; }
        if (g.name.startsWith('near palms')) { heads += g.count; continue; }
        const m = g.children.find(c => c.name === 'trees'); if (!m) continue;
        for (let k = 0; k < m.count; k++) { const a = m.instanceMatrix.array, o = 16 * k, palm = !!m.kinds && m.kinds[k] > 12; if (a[o] === 0 && a[o + 5] === 0) { if (palm) bare++; else hidden++; } else if (palm) continue; else {   /* (31/12/2026: a square's far mesh holds its palms' heads after its trees) */ far++; nearest = Math.min(nearest, Math.hypot(g.position.x + a[o + 12] - e[0], g.position.z + a[o + 14] - e[2])); } }
      }
      out.spots.push({ s, ...near, hidden, pooled, heads, bare, far, nearest: Math.round(nearest) });
    }
    const t0 = W.plantTime(); for (let k = 0; k < 20; k++) W.step(0.05); out.wind = W.plantTime() - t0; out.cover = { ...W.plantCover(), ...W.woods().cover() };
    // nothing solid inside a crown, near or far: no face of a tree wears the leaves' solid picture (the atlas's sixth cell), and a far tree is leaves too
    // (31/12/2026: the trees are grown beforehand, engine/world/woods.js, on a sheet of their own: its twelfth picture is bark, the one with no air in it. What wears it are trunks and limbs, pipes a few inches through: a face of it with no side shorter than a fifth of the crown's reach would be a lump)
    const grown = g => !!g.attributes.uv && g.attributes.uv.normalized, bark = (g, i) => g.attributes.uv.getX(i) > 0.75 && g.attributes.uv.getY(i) < 1 / 3;
    const lump = g => { if (grown(g)) { const x = g.index.array, p = g.attributes.position; let n = 0; for (let t = 0; t < x.length; t += 3) { const v = [x[t], x[t + 1], x[t + 2]]; if (v.every(i => bark(g, i)) && Math.min(...[0, 1, 2].map(k => { const a = v[k], b = v[(k + 1) % 3]; return Math.hypot(p.getX(a) - p.getX(b), p.getY(a) - p.getY(b), p.getZ(a) - p.getZ(b)); })) > 0.2) n++; } return n; }
      const uv = g.attributes.uv ? g.attributes.uv.array : [1 / 3, 0.75]; let n = 0; for (let i = 0; i < uv.length; i += 2) if (uv[i] > 0.25 && uv[i] < 0.5 && uv[i + 1] > 0.5) n++; return n; };
    // (w28: a shrub on the ground has no crown to see through: a body that wears that picture, and none of it shows — over every point of it, whichever way it faces, a spray of leaves stands further out)
    const bare = g => { const p = g.attributes.position.array, uv = g.attributes.uv.array, B = [], S = []; for (let i = 0; 3 * i < p.length; i++) ((grown(g) ? bark(g, i) : uv[2 * i] > 0.25 && uv[2 * i] < 0.5 && uv[2 * i + 1] > 0.5) ? B : S).push([p[3 * i], p[3 * i + 1], p[3 * i + 2]]); let n = 0; for (const b of B) { const r = Math.hypot(b[0], b[2]), t = r > 0.05 ? [b[0] / r, b[2] / r] : null; if (!S.some(q => (t ? q[0] * t[0] + q[2] * t[1] > r + 0.03 && Math.abs(q[1] - b[1]) < 0.45 && Math.abs(q[0] * t[1] - q[2] * t[0]) < 0.45 : q[1] > b[1] + 0.03 && Math.hypot(q[0] - b[0], q[2] - b[2]) < 0.45))) n++; } return [B.length, n]; };
    out.lumps = 0; out.farLeaves = true; out.farN = 0; out.shrubs = [];
    for (const g of W.scene().getObjectByName('tiles').children) { if (g.name.startsWith('near trees shrub')) out.shrubs.push(bare(g.geometry)); else if (g.name.startsWith('near trees')) out.lumps += lump(g.geometry); const m = g.children.find(c => c.name === 'trees'); if (m) { out.farN++; out.lumps += lump(m.geometry); if (!(m.material.userData.plants && m.material.alphaTest > 0)) out.farLeaves = false; } }
    if (!out.shrubs.length) for (const whole of [true, false]) out.shrubs.push(bare(W.woods().unit(12, whole)));   // (none stood within reach: its shapes themselves)
    const leaf = tiles => tiles.children.filter(c => c.name.startsWith('near')).every(c => c.material.userData.plants && c.material.alphaTest > 0 && c.geometry.attributes.sway);
    out.cards = leaf(W.scene().getObjectByName('tiles')); return out;
  });
  ok('near the car the trees are drawn leaf by leaf and the palms have their heads, each once', plants.cards && plants.spots.every(p => p.hidden === p.trees && p.pooled === p.trees && p.heads === p.palms && p.bare === p.palms && p.nearest >= 100) && plants.spots[0].trees >= 8 && plants.spots[2].palms >= 6,
    plants.spots.map(p => `at ${p.s} m: ${p.trees} trees and ${p.palms} palms leaf by leaf, ${p.far} trees as far shapes (the nearest ${p.nearest} m off)`).join(' · '));
  const cov = Object.entries(plants.cover).map(([k, v]) => [k, v[0], Math.max(...v.map(c => Math.abs(c - v[0])))]);
  ok('the leaf pictures keep their cover from far (their smaller copies pass as much of a spray as the full one)', cov.length === 5 + 11 + 15 && cov.every(([, c0, off]) => c0 > 0.15 && c0 < 0.8 && off < 0.05), cov.map(([k, c0, off]) => `${k} ${Math.round(c0 * 100)}% (±${(off * 100).toFixed(1)})`).join(', '));
  ok('a tree is leaves all the way in, near and far: no lump inside a crown, no ball for a far tree', plants.lumps === 0 && plants.farLeaves && plants.farN > 0, `${plants.lumps} solid faces in the trees' crowns; ${plants.farN} tiles' far trees ${plants.farLeaves ? 'drawn with leaves' : 'NOT drawn with leaves'}`);
  ok('a shrub on the ground: over every point of its body a spray of leaves stands further out', plants.shrubs.length > 0 && plants.shrubs.every(([n, b]) => n > 0 && b === 0), plants.shrubs.map(([n, b]) => `${n} points of its body, ${b} of them bare`).join(' · ') || 'no shrub near any of the three places');
  ok('the wind\'s clock runs with the world\'s', Math.abs(plants.wind - 1) < 0.01, `${plants.wind.toFixed(2)} s in 1 s`);

  /* a hand on the wheel */
  const hand = await page.evaluate(() => {
    const W = window.__world, D = W.drive(), st = D.state; W.route('esa-att'); W.at(140); W.go(); W.setAuto(false);
    const R = D.route, band = () => { let i = 0; while (i < R.n - 2 && R.s[i + 1] <= st.s) i++; return [R.lo[i], R.hi[i]]; }; let out = 0;
    const run = n => { for (let k = 0; k < n; k++) { W.step(0.05); const [lo, hi] = band(); out = Math.max(out, st.lat - hi, lo - st.lat); } };
    W.input.gas = 1; run(60); const v1 = st.v; W.input.gas = 0.25;
    W.input.steer = 1; run(40); const right = st.lat;
    W.input.steer = -1; run(90); const left = st.lat;
    W.input.steer = 0; W.input.gas = 0; W.input.brake = 1; run(120); const v2 = st.v;
    W.input.brake = 0; W.setAuto(true); for (let k = 0; k < 200; k++) W.step(0.05);
    return { v1, right, left, v2, back: st.lat, out, manual: document.documentElement.classList.contains('manual') };
  });
  ok('a hand on the wheel: the pedals answer', hand.v1 > 6 && hand.v2 < 0.2, `up to ${hand.v1.toFixed(1)} m/s, then stopped`);
  ok('a hand on the wheel: left and right, but not off the road', hand.right > 0.15 && hand.left < hand.right - 0.3 && hand.out < 0.4, `right to ${hand.right.toFixed(2)} m, left to ${hand.left.toFixed(2)} m of the lane's line; over the edge by ${Math.max(0, hand.out).toFixed(2)} m at most`);
  ok('the car takes the wheel back', Math.abs(hand.back) < 0.05 && !hand.manual);

  /* the two views, the hours, the screen */
  const ui = await page.evaluate(async () => {
    const W = window.__world, click = id => document.getElementById(id).click();
    click('b-view'); const road = document.documentElement.dataset.view; W.step(0.016); const c1 = W.cost(); click('b-view');
    click('h-toi'); W.step(0.016); W.renderOnce(); const night = document.getElementById('h-toi').getAttribute('aria-pressed'); click('h-sang');
    click('b-music'); await new Promise(f => setTimeout(f, 600));
    const u = W.unit.state, open = document.getElementById('unit').classList.contains('open'), rows = document.querySelectorAll('.unit-tracks li').length;
    document.querySelector('.unit-tracks button').click(); await new Promise(f => setTimeout(f, 100));
    const said = document.querySelector('.unit-say').textContent, title = document.querySelector('.unit-title').textContent;
    // (round 5: the car screen's "Điểm đến" opens the one panel Đi đâu — one row a place — where it listed the 11 routes)
    document.querySelector('[data-go]').click(); const S = W.panelState(), places = new Set(S.rows.map(r => r.id)).size, rowsN = S.rows.length, tab = S.tab, panelOpen = S.open; W.panel(false);
    return { road, cabinOff: c1.cabin.calls, night, open, rows, online: u.online, list: u.list && u.list.title, said, title, places, rowsN, tab, panelOpen, shut: !document.getElementById('unit').classList.contains('open') && !document.getElementById('panel').classList.contains('open') };
  });
  ok('the view from the road: no cabin drawn', ui.road === 'road' && ui.cabinOff === 0);
  ok('the hours switch', ui.night === 'true');
  ok('the screen opens on his list', ui.open && ui.rows > 100 && /driving/i.test(ui.list || ''), `${ui.list}: ${ui.rows} songs${ui.online ? '' : ' (from the copy in the page: the hub is out of reach here)'}`);
  ok('a song chosen shows on the screen', ui.title.length > 0 && (ui.online || /không phát được tiếng/.test(ui.said)), ui.title);
  const BUILT = ATL.places.filter(p => p.region === 'south-bay' && p.level >= 1).length;   // (worker places, round 6: as many rows as the atlas has built places — 5 before 2112 W 157th St came at level 1)
  ok('the car screen\'s "Điểm đến" opens the panel Đi đâu on the places near by, one row a place', ui.panelOpen && ui.tab === 'near' && ui.places === BUILT && ui.rowsN === BUILT && ui.shut, `${ui.rowsN} rows, ${ui.places} places`);
  ok('no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}

// PART=routes with ROUTES=…: the routes driven and nothing after them — the whole set in pieces, each piece a run of
// its own (thirty routes are hours in one run, and a run that is cut short is lost whole); everything that is not
// about one route is then run once, by a run without PART that drives one route.
if (process.env.PART === 'routes' || ARRIVALS) {
  await browser.close();
  const bad = results.filter(r => !r).length;
  console.log((bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`) + ` (PART=${process.env.PART}: only the routes ${ONLY.join(', ') || '— all'} ${ARRIVALS ? 'arrived at' : 'driven'}, the checks after them left out)`);
  process.exit(bad ? 1 : 0);
}

/* ── places (worker places, round 6): a place is a line of data. Expected, stated before measuring: every place of the
   atlas at level 1 or more has a spot (the atlas's or the bake's, world/places.json); every ordered pair of car spots
   (a place's way out → every car spot of every other place) has a route in routes.json or is held with why; at a place
   the bake gave a kerb spot (2112 W 157th St), on foot he has walk under his feet and is inside its piece of walk, the
   car stands on the roadway at the kerb, 0.3–0.6 m from it (its side, 0.915 m from its middle, to the kerb's face found
   by rays down), its ends 6 m and more from where the kerb ends at a crossing; from there the panel opens and offers a
   way on. PART=places (with ROUTES=none) runs this block alone. ── */
{
  const rd = f => JSON.parse(AT_FS.readFileSync(new URL(f, import.meta.url))), DRV = rd('./data/driving.json'), RJ = rd('./world/routes.json'), IX = rd('./world/index.json');
  const BK = AT_FS.existsSync(new URL('./world/places.json', import.meta.url)) ? rd('./world/places.json') : { places: {} };
  const PL = ATL.places.filter(p => p.region === 'south-bay' && p.level >= 1).map(p => ({ ...p, spots: (p.spots && p.spots.length ? p.spots : (BK.places[p.id] || {}).spots) || [] }));
  const { insideOnly } = await import('../../engine/atlas.js');   // (a place that is only its inside for now: no spot and no point, so none can be asked of it; with a point it must have its spot like the rest)
  ok('places · every place of the atlas at level 1 or more has a spot (the atlas\'s or the bake\'s), but one that is only its inside for now', PL.every(p => p.spots.length > 0 || insideOnly(p)) && PL.filter(p => p.spots.length).length >= 6, PL.map(p => `${p.id}: ${p.spots.map(s => s.id).join(', ') || (insideOnly(p) ? 'only its inside' : 'NONE')}`).join(' · '));
  const cars = PL.filter(p => p.spots.some(s => s.car)), pairs = [];
  // (B2) a place whose row says `routes: homes` is joined only with the home he lived in at the time (world.py paired): the same rule, asked of the atlas here
  const day = (d, end) => d.length === 4 ? d + (end ? '-12-31' : '-01-01') : d.length === 7 ? d + (end ? '-31' : '-01') : d, then = (a, b) => a.times.some(p => b.times.some(q => day(p.from) <= day(q.to, 1) && day(q.from) <= day(p.to, 1)));
  // (B3) a place outside the ground is joined with the homes its row names, on days a car was his (world.py paired)
  const drove = { times: ATL.ways.filter(w => w.kind === 'car').flatMap(w => w.times).filter(t => !t.regions || t.regions.includes('south-bay')) };
  const farPair = (a, b) => { const p = a.far ? a : b, home = a.far ? b : a; return !home.far && [].concat(p.far.from).includes(home.id) && p.times.some(t => then({ times: [t] }, home) && then({ times: [t] }, drove)); };
  const joined = (a, b) => { if (a.far || b.far) return farPair(a, b); if (a.routes !== 'homes' && b.routes !== 'homes') return true; const home = a.routes === 'homes' ? b : a; return ['nhà', 'chỗ ở tạm', 'khách sạn'].includes(home.kind) && home.routes !== 'homes' && then(a, b); };
  for (const f of cars) for (const t of cars) if (f !== t && joined(f, t)) for (const sp of t.spots.filter(s => s.car)) pairs.push([f.id, t.id, sp.id]);
  for (const p of PL.filter(p => p.far)) for (const h of cars) if (joined(p, h)) pairs.push([h.id, p.id, null], [p.id, h.id, h.spots.find(s => s.car).id]);   // (there: a drive that goes on past its end; back: to the home's first spot)
  ok('places · a place he went to from home is joined with the home he lived in then, and with no other', RJ.every(r => joined(ATL.places.find(p => p.id === r.fromPlace), ATL.places.find(p => p.id === r.toPlace))), `${PL.filter(p => p.routes === 'homes').length} such places, ${RJ.filter(r => [r.fromPlace, r.toPlace].some(i => ATL.places.find(p => p.id === i).routes === 'homes')).length} routes`);
  const has = ([f, t, sp]) => RJ.some(r => r.fromPlace === f && r.toPlace === t && (r.toSpot || null) === sp) || (IX.held || []).some(h => h.fromPlace === f && h.toPlace === t && h.toSpot === sp && h.why && h.why.length);
  const miss = pairs.filter(q => !has(q));
  ok('places · every ordered pair of car spots has a route or is held with why', miss.length === 0, `${pairs.length} pairs, ${RJ.length} routes offered, ${(IX.held || []).length} held${miss.length ? '; MISSING: ' + miss.map(q => q.join('→')).join(', ') : ''}`);
  for (const p of PL.filter(p => (BK.places[p.id] || {}).spots)) {
    const t = p.times[0], when = t.from.length > 7 ? t.from : t.from + '-15';
    const { page, logs } = await open({ width: 390, height: 844 }, true);
    const r = await page.evaluate(async ({ id, when }) => {
      const W = window.__world; await W.goTo(id, { when });
      for (let k = 0; k < 600 && (document.getElementById('fade').classList.contains('on') || !W.settled(1)); k++) { W.step(1 / 30); await new Promise(f => setTimeout(f, 20)); }   // (the ground streams as the world steps)
      for (let k = 0; k < 300 && W.mode() === 'foot' && W.foot() && !W.foot().site && !W.foot().zone; k++) { W.step(1 / 30); await new Promise(f => setTimeout(f, 20)); }   // (E: in a car park the zone's ground takes him when it has come)
      for (let k = 0; k < 4; k++) W.step(1 / 30);
      const Th = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js'), ray = new Th.Raycaster(); ray.far = 6;
      const solid = W.scene().children.filter(o => o.name === 'tiles'), down = (x, z) => { ray.set(new Th.Vector3(x, 3, z), new Th.Vector3(0, -1, 0)); const h = ray.intersectObjects(solid, true).find(h => !h.object.isSprite && !h.object.isInstancedMesh); return h ? h.point.y : null; };
      const f = W.foot(), car = W.myCar(), w = W.walks().find(x => x.id === (f && f.site));
      const inA = !!(w && w.area.some(a => f.x >= a[0] && f.x <= a[2] && f.z >= a[1] && f.z <= a[3]));
      const cx = car.position.x, cz = car.position.z, hd = car.rotation.y, road = down(cx, cz);
      // across: from the car's middle towards him, the first point 6 cm and more above the road is the kerb's face
      const ux = f.x - cx, uz = f.z - cz, ul = Math.hypot(ux, uz) || 1; let kerb = null;
      // the car's axis: its nose direction from the spot's heading (the atlas's: degrees clockwise from north)
      const sp = W.atlas().places.find(q => q.id === id).spots[0], h = sp.car[2] * Math.PI / 180, dx = Math.sin(h), dz = -Math.cos(h);
      const nx = -dz, nz = dx, side = Math.sign(nx * ux + nz * uz) || 1;     // (across the car, towards the walk)
      for (let d = 0; d < 4; d += 0.02) { const y = down(cx + nx * side * d, cz + nz * side * d); if (y !== null && road !== null && y > road + 0.06) { kerb = d; break; } }
      // along the kerb, on the walk 0.4 m in: from each end of the car outwards until the walk stops (a corner at a crossing, a driveway's apron)
      const ends = [];
      if (kerb !== null) for (const sg of [1, -1]) { let e = null; for (let d = 2.42; d < 80; d += 0.25) { const x = cx + dx * sg * d + nx * side * (kerb + 0.4), z = cz + dz * sg * d + nz * side * (kerb + 0.4), y = down(x, z); if (y === null || y < road + 0.08) { e = d - 2.42; break; } } ends.push(e); }
      const under = down(f.x, f.z);
      document.getElementById('b-where').click(); const P = W.panelState(); W.panel(false);
      return { mode: W.mode(), here: W.atlas().here, walk: f && f.walk, zone: !!(f && f.zone), at: [f.x, f.z], inA, under: under === null ? null : +(under - (f.feet ?? f.y - 1.6)).toFixed(3), feet: f.feet, car: car.visible, road, kerb, gap: kerb === null ? null : +(kerb - 0.915).toFixed(3), ends, open: P.open, ways: P.rows.reduce((n, q) => n + q.buttons.length, 0) };
    }, { id: p.id, when });
    const sp = BK.places[p.id].spots[0];
    if (sp.lot) {                                                                  // (E) a stall in the place's own car park (world.py lot_spot, data/lots.json)
      const T5 = 500, tl = (i, j) => { const f = new URL(`./world/tiles/${i}_${j}.json`, import.meta.url); return AT_FS.existsSync(f) ? { ...rd(`./world/tiles/${i}_${j}.json`), ox: i * T5, oz: j * T5 } : null; }, [cx, cz, h] = sp.car, near = [];
      for (let i = Math.floor((cx - 120) / T5); i <= Math.floor((cx + 120) / T5); i++) for (let j = Math.floor((cz - 120) / T5); j <= Math.floor((cz + 120) / T5); j++) { const t = tl(i, j); if (t) near.push(t); }   // (a run of stalls lies whole in the tile it starts in, and may reach a hundred metres into the next)
      let stall = 9, askew = 90, other = 99;                                          // from the car's middle to the nearest stall the tiles paint, how its nose lies to that stall's lines, and to the nearest parked car
      for (const t of near) {
        for (const q of t.sl || []) for (let k = 0; k + 1 < q[6]; k++) { const x = t.ox + (q[0] + q[2] * (k + 0.5) + q[4] / 2) / 100, z = t.oz + (q[1] + q[3] * (k + 0.5) + q[5] / 2) / 100, d = Math.hypot(x - cx, z - cz); if (d < stall) { stall = d; const n = h * Math.PI / 180, l = Math.hypot(q[4], q[5]); askew = Math.acos(Math.min(1, Math.abs((Math.sin(n) * q[4] - Math.cos(n) * q[5]) / l))) * 180 / Math.PI; } }
        for (const q of t.p || []) if (q[0] === 5) other = Math.min(other, Math.hypot(t.ox + q[1] / 10 - cx, t.oz + q[2] / 10 - cz));
      }
      ok(`places · ${p.id} (its own car park), on foot: on the lot's ground, free to walk`, r.mode === 'foot' && r.here === p.id && r.walk && r.zone && r.under !== null && Math.abs(r.under) < 0.10 /* (the walker's floor out here is the roadway's, -0.02; a lot's own asphalt is drawn 9 cm under it, its lanes 1.5: Mo-Mo-Paradise has no lane where he stands) */, `here ${r.here}, ${r.mode}, in a walk zone ${r.zone}, ground ${r.under} m from his feet`);
      ok(`places · ${p.id}: the car stands in a stall the tiles paint, along its lines, and nobody else's in it`, r.car && stall < 0.3 && askew < 3 && other > 2.4, `${stall.toFixed(2)} m from the stall's middle, ${askew.toFixed(1)}° off its lines; the next car ${other.toFixed(1)} m off`);
      ok(`places · ${p.id}: he gets out by it, his face to the door`, Math.hypot(r.at[0] - cx, r.at[1] - cz) < 4.6 && sp.door && Math.abs(((Math.atan2(sp.door[0] - r.at[0], r.at[1] - sp.door[1]) * 180 / Math.PI - sp.foot[2]) % 360 + 540) % 360 - 180) < 8, `${Math.hypot(r.at[0] - cx, r.at[1] - cz).toFixed(1)} m from the car's middle; the door ${Math.hypot(sp.door[0] - r.at[0], sp.door[1] - r.at[1]).toFixed(0)} m on`);
      ok(`places · ${p.id}: never shut in — the panel opens and offers a way on`, r.open && r.ways > 0, `${r.ways} ways`);
      ok(`places · ${p.id}: no errors`, logs.length === 0, logs.slice(0, 3).join(' | '));
      await page.context().close(); continue;
    }
    ok(`places · ${p.id} (bake's kerb spot), on foot: walk under his feet, inside its piece of walk`, r.mode === 'foot' && r.here === p.id && r.walk && r.inA && r.under !== null && Math.abs(r.under) < 0.08, `here ${r.here}, ${r.mode}, in its walk ${r.inA}, ground ${r.under} m from his feet`);
    ok(`places · ${p.id}: the car on the roadway at the kerb, 0.3–0.6 m from it, 6 m and more from where the kerb ends`, r.car && r.gap !== null && r.gap >= 0.3 && r.gap <= 0.6 && r.ends.every(e => e === null || e >= 6), `kerb ${r.kerb} m from its middle: ${r.gap} m from its side; the walk runs on ${r.ends.map(e => e === null ? '80+ m' : e.toFixed(1) + ' m').join(' and ')} past its ends`);
    ok(`places · ${p.id}: never shut in — the panel opens and offers a way on`, r.open && r.ways > 0, `${r.ways} ways`);
    ok(`places · ${p.id}: no errors`, logs.length === 0, logs.slice(0, 3).join(' | '));
    await page.context().close();
  }
}
if (process.env.PART === 'places') {
  await browser.close(); const bad = results.filter(r => !r).length;
  console.log((bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`) + ' (PART=places)'); process.exit(bad ? 1 : 0);
}

/* ── a telephone, upright and on its side ── */
for (const [name, vp] of [['upright', { width: 390, height: 743 }], ['on its side', { width: 844, height: 390 }]]) {
  const { page, logs } = await open(vp, true);
  const r = await page.evaluate(async () => {
    const W = window.__world; W.go(); for (let k = 0; k < 200; k++) W.step(0.05);
    for (let w = 0; w < 60 && !W.settled(1); w++) await new Promise(f => setTimeout(f, 50));
    W.step(1e-6); const c = W.cost(), box = id => { const b = document.getElementById(id).getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; };
    const cab = W.cabin(), v = new (cab.camera.position.constructor)(), seen = name => { const o = cab.scene.getObjectByName(name); o.getWorldPosition(v); v.project(cab.camera); return [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight, v.z]; };
    // the bar's words, in the cabin and from the road: none cut (five buttons since "Đi đâu")
    const cut = []; for (const view of ['cabin', 'road']) { W.setView(view); W.step(1e-6); for (const b of document.querySelectorAll('#bar b, #bar small')) if (getComputedStyle(b).display !== 'none' && b.scrollWidth > b.clientWidth + 0.5) cut.push(`${view}: "${b.textContent}" ${b.scrollWidth} in ${b.clientWidth}`); } W.setView('cabin');
    return { c, s: W.car().s, bar: box('bar'), road: box('road'), top: box('top'), screen: seen('screen'), w: innerWidth, h: innerHeight, fov: cab.camera.fov, cut, words: [...document.querySelectorAll('#bar b')].map(b => b.textContent) };
  });
  const inside = r.screen[0] > 4 && r.screen[0] < r.w - 4 && r.screen[1] > 4 && r.screen[1] < r.h - 4 && r.screen[2] < 1;
  const under = (b, p) => p[0] > b[0] && p[0] < b[2] && p[1] > b[1] && p[1] < b[3];
  ok(`telephone ${name}: it drives`, r.s > 20, `${Math.round(r.s)} m in 10 s; ${r.c.world.calls} + ${r.c.cabin.calls} calls`);
  ok(`telephone ${name}: the car's screen is in the picture, clear of the buttons`, inside && !under(r.bar, r.screen) && !under(r.road, r.screen) && !under(r.top, r.screen), `at ${Math.round(r.screen[0])}, ${Math.round(r.screen[1])} of ${r.w} × ${r.h}`);
  ok(`telephone ${name}: every word of the bar is whole, in the cabin and from the road`, r.cut.length === 0, r.cut.length ? r.cut.join(' · ') : r.words.join(' · '));
  // the notice "this browser cannot draw 3D, or the data did not come" is put up when a page is not ready after 45 s
  // (page.html). A page that was only late must not stay under it: it covered a world that had come, and took every
  // tap (seen 2/12 on this machine under load: "a tap on the car" did nothing). Only a failure keeps it.
  const notice = await page.evaluate(() => { const f = document.getElementById('fail'); f.style.display = 'flex'; const late = getComputedStyle(f).display; f.classList.add('err'); const err = getComputedStyle(f).display; f.classList.remove('err'); f.style.display = ''; return { late, err, ready: document.documentElement.classList.contains('ready') }; });
  ok(`telephone ${name}: a page that was late and then came is not left under its notice; a failure keeps it`, notice.ready && notice.late === 'none' && notice.err === 'flex', `late: ${notice.late}; failed: ${notice.err}`);
  ok(`telephone ${name}: no errors`, logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}

/* ── on foot round a site, and through a door into a place and back (engine/world/foot.js; engine/nav.js is the one
   walker). Nothing is named here: whatever sites say where he may walk (`walk`) and whatever doors the world lists
   (`interiors`) are gone through. What is new moves, so it is held to numbers taken step by step: a place's pace
   (1.75 m/s, 2.6 times that hurrying), the eye 1.52 m over the floor and still on level ground, never nearer a solid
   than the walker's own radius, never out of the area, a tap on the ground walked to within 15 cm; a frame under the
   world's ceiling on foot and under a place's inside; in by a door and out again with the hour, the car and the drive
   as they were, the place given back to the card, nothing of the world drawn or stepped meanwhile. ── */
const FOOT = { pace: 1.75, hurry: 2.6, eye: 1.52, place: { calls: 300, tris: 0.9e6 } };
const STANDS = Object.fromEntries(ATL.places.filter(p => p.site && p.afoot).map(p => [p.site, p.afoot[0].foot]));      // (a site no drive ends at: where he stands there on foot)
const footHelpers = STANDS => {
  const W = window.__world, T = {};
  T.key = (code, down) => dispatchEvent(new KeyboardEvent(down ? 'keydown' : 'keyup', { code, key: code.replace(/^Key/, '').toLowerCase(), bubbles: true }));
  T.at = () => { const a = W.walker().at(); return [a[0], a[1], a[2]]; };
  /** holds the keys for n steps and gives back where he was after each */
  T.run = (codes, n, dt = 1 / 60) => { const tr = []; for (const c of codes) T.key(c, true); for (let k = 0; k < n; k++) { W.step(dt); tr.push(T.at()); } for (const c of codes) T.key(c, false); W.step(dt); return tr; };
  T.blocks = (s, feet = T.feet || 0) =>   /* (round 5: T.feet — a site on a deck, the garage's third floor, stands above 0) */ s.y1 - s.y0 >= 0.02 && s.y0 < feet + 1.45 && s.y1 > feet + 0.3;
  T.gap = (x, z, s) => Math.hypot(Math.max(s.x0 - x, 0, x - s.x1), Math.max(s.z0 - z, 0, z - s.z1));             // from a point to a box, on the ground
  T.segGap = (p, q, s) => { let m = 1e9; const n = Math.max(1, Math.ceil(Math.hypot(q[0] - p[0], q[1] - p[1]) / 0.1)); for (let k = 0; k <= n; k++) m = Math.min(m, T.gap(p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n, s)); return m; };
  T.inArea = (area, x, z, e = 1e-6) => area.some(a => x >= a[0] - e && x <= a[2] + e && z >= a[1] - e && z <= a[3] + e);
  /** a straight stretch of `len` metres inside the area with nothing solid within 45 cm of it: { p0, p1, heading } */
  T.freeRun = (area, solids, len) => {
    const hard = solids.filter(s => T.blocks(s));
    for (const a of [...area].sort((p, q) => (q[2] - q[0]) * (q[3] - q[1]) - (p[2] - p[0]) * (p[3] - p[1]))) {
      const wx = a[2] - a[0], wz = a[3] - a[1], alongZ = wz >= wx, L = alongZ ? wz : wx; if (L < len + 1) continue;
      for (const f of [0.5, 0.3, 0.7, 0.15, 0.85]) for (let t = 0.5; t + len <= L - 0.5; t += 1) {
        const p0 = alongZ ? [a[0] + wx * f, a[1] + t] : [a[0] + t, a[1] + wz * f], p1 = alongZ ? [p0[0], p0[1] + len] : [p0[0] + len, p0[1]];
        if (hard.every(s => T.segGap(p0, p1, s) > 0.45)) return { p0, p1, heading: alongZ ? 180 : 90 };
      }
    }
    // (a walk askew to the axes is a row of small rectangles, none of them that long: a stretch over several of them, inside them all the way)
    for (const a of area) for (let h = 0; h < 360; h += 3) {
      const p0 = [(a[0] + a[2]) / 2, (a[1] + a[3]) / 2], d = [Math.sin(h * Math.PI / 180), -Math.cos(h * Math.PI / 180)], p1 = [p0[0] + d[0] * len, p0[1] + d[1] * len]; let inside = true;
      for (let t = 0; t <= len + 0.5 && inside; t += 0.1) inside = T.inArea(area, p0[0] + d[0] * t, p0[1] + d[1] * t, 0);
      if (inside && hard.every(s => T.segGap(p0, p1, s) > 0.45)) return { p0, p1, heading: h };
    }
    return null;
  };
  /** a solid he can walk straight at from 1.5 m off, inside the area all the way: { from, heading, solid } */
  T.wallRun = (area, solids, R) => {
    const hard = solids.filter(s => T.blocks(s));
    for (const s of hard) { if (s.car) continue;
      for (const [nx, nz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) for (const f of [0.5, 0.3, 0.7, 0.1, 0.9]) {
        const fx = nx ? (nx > 0 ? s.x1 : s.x0) : s.x0 + (s.x1 - s.x0) * f, fz = nz ? (nz > 0 ? s.z1 : s.z0) : s.z0 + (s.z1 - s.z0) * f;   // a point of that face
        const from = [fx + nx * 1.5, fz + nz * 1.5], touch = [fx + nx * (R + 0.02), fz + nz * (R + 0.02)];
        if (!T.inArea(area, from[0], from[1], 0) || !T.inArea(area, touch[0], touch[1], 0)) continue;
        if (!hard.every(o => o === s || T.segGap(from, touch, o) > R + 0.1)) continue;
        return { from, heading: nx > 0 ? 270 : nx < 0 ? 90 : nz > 0 ? 0 : 180, solid: s };
      }
    }
    return null;
  };
  /** where his middle can get to from a point, on a grid of 20 cm: the area, less whatever a solid keeps him out of */
  T.reach = (area, solids, R, from) => {
    const hard = solids.filter(s => T.blocks(s)), C = 0.2, x0 = Math.min(...area.map(a => a[0])), z0 = Math.min(...area.map(a => a[1])), nx = Math.ceil((Math.max(...area.map(a => a[2])) - x0) / C) + 1, nz = Math.ceil((Math.max(...area.map(a => a[3])) - z0) / C) + 1;
    const free = new Uint8Array(nx * nz);
    for (const a of area) for (let i = Math.max(0, Math.ceil((a[0] - x0) / C)); i <= Math.min(nx - 1, Math.floor((a[2] - x0) / C)); i++) for (let j = Math.max(0, Math.ceil((a[1] - z0) / C)); j <= Math.min(nz - 1, Math.floor((a[3] - z0) / C)); j++) free[j * nx + i] = 1;
    for (const s of hard) for (let i = Math.max(0, Math.floor((s.x0 - R - x0) / C)); i <= Math.min(nx - 1, Math.ceil((s.x1 + R - x0) / C)); i++) for (let j = Math.max(0, Math.floor((s.z0 - R - z0) / C)); j <= Math.min(nz - 1, Math.ceil((s.z1 + R - z0) / C)); j++) if (T.gap(x0 + i * C, z0 + j * C, s) < R) free[j * nx + i] = 0;
    const cell = (x, z) => { let best = -1, bd = 1e9; const ci = Math.round((x - x0) / C), cj = Math.round((z - z0) / C); for (let i = ci - 3; i <= ci + 3; i++) for (let j = cj - 3; j <= cj + 3; j++) if (i >= 0 && j >= 0 && i < nx && j < nz && free[j * nx + i]) { const d = Math.hypot(x0 + i * C - x, z0 + j * C - z); if (d < bd) { bd = d; best = j * nx + i; } } return best; };
    const seen = new Uint8Array(nx * nz), q = [cell(from[0], from[1])]; if (q[0] < 0) return { got: () => false, share: () => 0 }; seen[q[0]] = 1;
    while (q.length) { const k = q.pop(), i = k % nx, j = (k - i) / nx; for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = i + di, b = j + dj; if (a < 0 || b < 0 || a >= nx || b >= nz) continue; const m = b * nx + a; if (free[m] && !seen[m]) { seen[m] = 1; q.push(m); } } }
    return { got: (x, z) => { const k = cell(x, z); return k >= 0 && !!seen[k]; },
      share: a => { let f = 0, g = 0; for (let i = Math.max(0, Math.ceil((a[0] - x0) / C)); i <= Math.min(nx - 1, Math.floor((a[2] - x0) / C)); i++) for (let j = Math.max(0, Math.ceil((a[1] - z0) / C)); j <= Math.min(nz - 1, Math.floor((a[3] - z0) / C)); j++) { if (free[j * nx + i]) f++; if (seen[j * nx + i]) g++; } return f ? g / f : 0; } };
  };
  T.box = id => { const e = document.getElementById(id); if (!e) return null; const st = getComputedStyle(e); if (st.display === 'none' || st.visibility === 'hidden' || e.hidden) return null; const b = e.getBoundingClientRect(); return b.width && b.height ? [b.left, b.top, b.right, b.bottom] : null; };
  T.touch = (type, id, x, y) => document.getElementById('scene').dispatchEvent(new PointerEvent(type, { pointerId: id, pointerType: 'touch', isPrimary: true, clientX: x, clientY: y, bubbles: true, cancelable: true, button: 0 }));
  /** the ground streams in as the world is stepped (a square a step at most): step until the squares round him are all there */
  T.settle = async (reach = 2) => { for (let w = 0; w < 500; w++) { W.step(1 / 60); if (w > 4 && W.settled(reach)) break; await new Promise(f => setTimeout(f, 20)); } W.step(1 / 60); W.draw(); };
  /** stand somewhere of a walk area: at the end of a drive that ends there, else where the atlas puts him on foot (a spot of its place, `T.stands`), else in the middle of its biggest rectangle (a kerb's piece of walk: its own
      place's drive — Sushi Sumo's and R&B Tea's lie side by side, ten metres apart, and the first drive found by where it ends was the other's) */
  T.arrive = async w => {
    await W.loadAll(); await W.loadZones();
    const own = T.own || (T.own = await fetch(new URL('../world/' + W.place + '/routes.json', location.href)).then(r => r.json()).then(l => new Map(l.map(r => [r.id, `walk-${r.toPlace}-${r.toSpot}`]))));
    const all = W.routes().filter(r => r.park), r = all.find(r => own.get(r.id) === w.id) || all.find(r => T.inArea(w.area, r.park.eye[0], r.park.eye[1], 4));
    const wheel = async () => { if (!W.mode()) { const any = W.routes().find(r => r.park); W.route(any.id); W.go(); document.getElementById('b-skip').click(); await new Promise(f => setTimeout(f, 1300)); } };
    if (r) { W.route(r.id); W.go(); document.getElementById('b-skip').click(); await new Promise(f => setTimeout(f, 1300)); }
    else if (w.apart != null && w.stand) { await wheel(); W.footTo(...w.stand); }                 // (a floor high up in a tower: where its door puts him, at that floor's height)
    else if (T.stands && T.stands[w.id]) { if (!W.mode()) { const any = W.routes().find(r => r.park); W.route(any.id); W.go(); document.getElementById('b-skip').click(); await new Promise(f => setTimeout(f, 1300)); } W.footTo(...T.stands[w.id], -4); }
    else { const a = [...w.area].sort((p, q) => (q[2] - q[0]) * (q[3] - q[1]) - (p[2] - p[0]) * (p[3] - p[1]))[0]; if (!W.mode()) { const any = W.routes().find(r => r.park); W.route(any.id); W.go(); document.getElementById('b-skip').click(); await new Promise(f => setTimeout(f, 1300)); } W.footTo((a[0] + a[2]) / 2, (a[1] + a[3]) / 2, 0, -4); }
    await T.settle(); return r ? r.id : null;
  };
  T.stands = STANDS; window.__t = T;
};
{
  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  await page.evaluate(footHelpers, STANDS);
  const W0 = await page.evaluate(async () => { const W = window.__world; await W.loadAll(); W.go(); W.setHour('sang'); return { walks: W.walks(), doors: W.doors(), hours: [...document.querySelectorAll('#hours button')].map(b => b.id.slice(2)) }; });
  ok('on foot: the world says where he may walk and which doors lead into a place', W0.walks.length > 0 && W0.walks.every(w => w.area.length && w.area.every(a => a[2] >= a[0] && a[3] >= a[1])) && W0.doors.every(d => d.door.length === 3 && d.cua.length === 5),
    `${W0.walks.map(w => `${w.id}: ${w.area.length} rectangle(s), ${w.solids} solid(s)`).join(' · ')}; doors: ${W0.doors.map(d => d.id).join(', ') || 'none'}`);
  for (const w of W0.walks.filter(w => !WALKS.length || WALKS.includes(w.id))) {
    const a = await page.evaluate(async ([w, F]) => {
      const W = window.__world, T = window.__t, by = await T.arrive(w), f0 = W.foot(), R = W.walker().radius, _f = (T.feet = f0 ? f0.feet : 0), out = { by, site: f0 && f0.site, walk: f0 && f0.walk, eye0: f0 && f0.y - f0.feet, said: document.getElementById('arrive-b').textContent, line: [document.getElementById('street').textContent, document.getElementById('say').textContent], view: document.documentElement.dataset.view };
      // what a frame costs there, looking every way
      out.cost = { calls: 0, tris: 0 }; for (let h = 0; h < 360; h += 45) { W.footTo(f0.x, f0.z, h, -4, window.__t.feet); W.step(1 / 60); W.draw(); const i = W.info(); out.cost.calls = Math.max(out.cost.calls, i.calls); out.cost.tris = Math.max(out.cost.tris, i.tris); }
      const solids = W.walker().solids(), hard = solids.filter(s => T.blocks(s));
      out.solids = solids.length; out.carBoxes = solids.filter(s => s.car).length;
      // the area is one piece: from where he stands his feet can take him into every rectangle of it, and to every door that lets out into it
      const reach = T.reach(w.area, solids.filter(s => !s.car), R, [f0.x, f0.z]);
      out.piece = { cut: w.area.map((r, i) => [i, reach.share(r)]).filter(([, sh]) => sh < 0.5), doors: W.doors().filter(d => d.out && T.inArea(w.area, d.out[0], d.out[1], 0)).map(d => [d.id, reach.got(d.out[0], d.out[1])]) };
      // the pace, walking and hurrying, and the eye's height on the way
      const run = T.freeRun(w.area, solids, 8) || T.freeRun(w.area, solids, 4);
      if (run) {
        const len = Math.hypot(run.p1[0] - run.p0[0], run.p1[1] - run.p0[1]);
        W.footTo(run.p0[0], run.p0[1], run.heading, -4, window.__t.feet); const p = T.at(), n1 = Math.floor((len - 0.6) / F.pace * 60), tr = T.run(['KeyW'], n1);
        out.pace = Math.hypot(tr[n1 - 1][0] - p[0], tr[n1 - 1][2] - p[2]) / (n1 / 60);
        W.footTo(run.p0[0], run.p0[1], run.heading, -4, window.__t.feet); const n2 = Math.floor((len - 0.6) / (F.pace * F.hurry) * 60), tr2 = T.run(['KeyW', 'ShiftLeft'], n2);
        out.hurry = Math.hypot(tr2[n2 - 1][0] - p[0], tr2[n2 - 1][2] - p[2]) / (n2 / 60);
        const ys = [p, ...tr, ...tr2].map(q => q[1]); out.eye = [Math.min(...ys), Math.max(...ys)]; out.bob = Math.max(...tr.map((q, i) => (i ? Math.abs(q[1] - tr[i - 1][1]) : 0)));
        const d = Math.min(5, len - 1); out.run = run; out.tapTo = [run.p0[0] + (run.p1[0] - run.p0[0]) * d / len, run.p0[1] + (run.p1[1] - run.p0[1]) * d / len];
      }
      // hurrying every way from the middle of each rectangle: held in the area, and off every solid by the walker's radius
      let worstOut = 0, worstIn = 9, steps = 0; const zoned = W.zones().some(z => W.zone(z.id).sites.includes(w.id));
      for (const r of [...w.area.slice(0, 6), ...(w.stand ? [[w.stand[0], w.stand[1], w.stand[0], w.stand[1]]] : [])]) {   // (a floor whose middle is its core: from where its door puts him, too)
        const cx = (r[0] + r[2]) / 2, cz = (r[1] + r[3]) / 2; if (hard.some(s => T.gap(cx, cz, s) < R + 0.05)) continue;
        for (let h = 0; h < 360; h += 45) {
          W.footTo(cx, cz, h, -4, window.__t.feet); const its = (W.walks().find(q => q.id === (W.foot() || {}).site) || w).area;   // (two kerbs' pieces of walk may lie over one another: he is held in the one the page has him in there)
          for (const q of T.run(['KeyW', 'ShiftLeft'], 300)) { steps++; if (!T.inArea(its, q[0], q[2]) && !(zoned && W.zoneFree(q[0], q[2]))) worstOut = Math.max(worstOut, 1);   /* (run 10: a site in the walk zone joins it — out of its area he is on the zone's free ground, or he is out) */ for (const s of hard) worstIn = Math.min(worstIn, T.gap(q[0], q[2], s)); }
        }
      }
      out.held = { steps, worstOut, nearest: worstIn, R };
      // straight at a solid for five seconds: stopped at it, outside it
      const wall = T.wallRun(w.area, solids, R);
      if (wall) { W.footTo(wall.from[0], wall.from[1], wall.heading, -4, window.__t.feet); const tr = T.run(['KeyW'], 300), q = tr[tr.length - 1]; out.wall = { gap: T.gap(q[0], q[2], wall.solid), min: Math.min(...tr.map(q => T.gap(q[0], q[2], wall.solid))), from: wall.from }; }
      // and at his own car, if it stands in reach
      const car = W.myCar();
      if (car.visible && solids.some(s => s.car)) {
        const boxes = solids.filter(s => s.car); let best = null;
        for (let h = 0; h < 360; h += 30) { const fx = car.position.x + Math.sin(h * Math.PI / 180) * 4.2, fz = car.position.z - Math.cos(h * Math.PI / 180) * 4.2; if (T.inArea(w.area, fx, fz, 0) && hard.every(s => T.gap(fx, fz, s) > R + 0.05)) { best = [fx, fz, (h + 180) % 360]; break; } }
        if (best) { W.footTo(best[0], best[1], best[2], -4, window.__t.feet); const tr = T.run(['KeyW'], 300); out.car = { min: Math.min(...tr.map(q => Math.min(...boxes.map(s => T.gap(q[0], q[2], s))))), moved: Math.hypot(tr[299][0] - best[0], tr[299][2] - best[1]) }; }
      }
      return out;
    }, [w, { ...FOOT, pace: w.speed || FOOT.pace }]), pace = w.speed || FOOT.pace;                  // (a site may have a pace of its own: indoors one walks slower)
    ok(`on foot · ${w.id}: he stands there and may walk; the slip and the line under the name say so`, a.view === 'foot' && a.site === w.id && a.walk && Math.abs(a.eye0 - FOOT.eye) < 1e-6 && (!a.by || /đi bộ được/.test(a.said)) && /Đi bộ/.test(a.line[1]),
      `${a.by ? 'at the end of ' + a.by : 'put there (no drive ends in this area)'}; "${a.line[0]}" · "${a.line[1]}"${a.by ? ' · "' + a.said + '"' : ''}`);
    ok(`on foot · ${w.id}: its area is one piece: his feet can take him from where he stands into every part of it, and to every door that lets him out into it`, a.piece.cut.length === 0 && a.piece.doors.every(([, got]) => got),
      a.piece.cut.length ? `NOT reached: ${a.piece.cut.map(([i, sh]) => `rectangle ${i} [${w.area[i].join(', ')}] (${Math.round(sh * 100)}% of it)`).join('; ')}` : `${w.area.length} rectangle(s) reached; doors: ${a.piece.doors.map(([id, got]) => id + (got ? ' reached' : ' NOT reached')).join(', ') || 'none lets out here'}`);
    ok(`on foot · ${w.id}: a place's pace, the eye ${FOOT.eye} m over the ground and still`, a.pace > pace * 0.97 && a.pace < pace * 1.03 && a.hurry > pace * FOOT.hurry * 0.95 && a.hurry < pace * FOOT.hurry * 1.03 && a.eye && a.eye[1] - a.eye[0] < 0.01 && a.bob < 0.01,
      a.pace ? `${a.pace.toFixed(2)} m/s walking, ${a.hurry.toFixed(2)} m/s hurrying; the eye between ${a.eye[0].toFixed(3)} and ${a.eye[1].toFixed(3)} m, ${(a.bob * 1000).toFixed(1)} mm from one frame to the next at most` : 'no free stretch of 4 m found in its area');
    if (a.run) {                                                                   // a tap on the ground some metres ahead: walked to
      const at = await page.evaluate(([run, to]) => { const W = window.__world; document.getElementById('arrive').classList.remove('on'); W.footTo(run.p0[0], run.p0[1], run.heading, -4, window.__t.feet); W.step(1 / 60); W.draw(); return W.walker().project(to[0], W.foot().feet, to[1]); }, [a.run, a.tapTo]);
      await page.mouse.click(at[0], at[1]);
      const t = await page.evaluate(async to => { const W = window.__world, T = window.__t; let n = 0; W.step(1 / 60); while (W.walker().busy && n++ < 900) W.step(1 / 60); const q = T.at(); return { d: Math.hypot(q[0] - to[0], q[2] - to[1]), s: n / 60 }; }, a.tapTo);
      ok(`on foot · ${w.id}: a tap on the ground and he walks there`, t.d < 0.15, `${t.d.toFixed(2)} m from where the tap fell, after ${t.s.toFixed(1)} s`);
    }
    ok(`on foot · ${w.id}: held inside the area, and never nearer a solid than his own radius`, a.held.steps > 1000 && a.held.worstOut === 0 && a.held.nearest > a.held.R - 0.002,
      `${a.held.steps} steps hurrying eight ways from the middle of each rectangle: ${a.held.worstOut ? 'OUT of the area' : 'always inside'}; nearest to a solid ${a.held.nearest > 8 ? '(none near)' : a.held.nearest.toFixed(3) + ' m'} (radius ${a.held.R} m)`);
    // (round 5: a piece of a street's walk has no solid of its own — the kerb and the building's line are its area's edges — so there it is not asked)
    if (w.solids || a.wall) ok(`on foot · ${w.id}: straight at a wall for five seconds he stands at it, outside it`, !!a.wall && a.wall.min > a.held.R - 0.002 && a.wall.gap < a.held.R + 0.03,
      a.wall ? `${a.wall.gap.toFixed(3)} m from it at the end, never nearer than ${a.wall.min.toFixed(3)} m` : `no solid to walk at inside the area (${a.solids} solids)`);
    if (a.car) ok(`on foot · ${w.id}: his own car stands in his way`, a.carBoxes > 0 && a.car.min > a.held.R - 0.002 && a.car.moved > 1, `straight at it from 4.2 m: stopped ${a.car.min.toFixed(3)} m from it after ${a.car.moved.toFixed(2)} m`);
    ok(`on foot · ${w.id}: a frame stays under the world's ceiling`, a.cost.calls <= CEIL.calls && a.cost.tris <= CEIL.tris, `${a.cost.calls} calls, ${Math.round(a.cost.tris / 1000)}k triangles`);
  }
  /* (run 10) a walk area JOINS UP, and its ways out reach the street — over every site that has a walk area. The checks
     above walk a 20 cm grid, which stepped over a 15 cm gap between the Amie entry's last piece and Amie's walk (the
     round-9 re-lay of the front made it, and a 3.3 m one at the north drive's mouth): these take the pieces themselves.
     a. one piece for a walker: pieces join where they touch along a span at least his body's width (2 × radius); every
        piece of the area joined to every other through such joins;
     b. from where he stands at arrival he reaches, by walking (a 5 cm grid over the area, round what is solid at his
        height, up and down no more than the walker steps), the public walk of each street the site lists (`streets`);
     c. out of each way out the site lists (`outs`), straight on with the key held, he arrives on that street's walk and
        goes on to its kerb. A site that lists no streets or ways out: told, not failed. */
  for (const w of W0.walks) {
    const j = await page.evaluate(async w => {
      const W = window.__world, T = window.__t, R = W.walker().radius, A = w.area, n = A.length, out = { n, R };
      const comp = A.map((_, i) => i), find = i => (comp[i] === i ? i : (comp[i] = find(comp[i])));
      for (let i = 0; i < n; i++) for (let k = i + 1; k < n; k++) { const a = A[i], b = A[k], ox = Math.min(a[2], b[2]) - Math.max(a[0], b[0]), oz = Math.min(a[3], b[3]) - Math.max(a[1], b[1]);
        if (Math.min(ox, oz) >= -0.005 && Math.max(ox, oz) >= 2 * R) comp[find(i)] = find(k); }
      const groups = {}; A.forEach((_, i) => (groups[find(i)] ||= []).push(i)); out.groups = Object.values(groups).sort((p, q) => q.length - p.length);
      if (!w.streets && !w.outs) return out;
      await T.arrive(w); const f0 = W.foot(), S = W.walkSite(w.id), F = S.floor || (() => 0.12), sol = S.solids.filter(s => s.y1 - s.y0 >= 0.02);
      // b: the 5 cm grid
      const C = 0.05, x0 = Math.min(...A.map(a => a[0])), z0 = Math.min(...A.map(a => a[1])), nx = Math.ceil((Math.max(...A.map(a => a[2])) - x0) / C) + 1, nz = Math.ceil((Math.max(...A.map(a => a[3])) - z0) / C) + 1;
      const inA = (x, z) => A.some(a => x >= a[0] && x <= a[2] && z >= a[1] && z <= a[3]);
      const fl = new Float32Array(nx * nz).fill(NaN);
      for (let jj = 0; jj < nz; jj++) for (let i = 0; i < nx; i++) { const x = x0 + i * C, z = z0 + jj * C; if (!inA(x, z)) continue; const f = F(x, z, 0);
        if (sol.some(s => s.y0 < f + 1.45 && s.y1 > f + 0.3 && x > s.x0 - R && x < s.x1 + R && z > s.z0 - R && z < s.z1 + R)) continue; fl[jj * nx + i] = f; }
      const ci = (x, z) => Math.round((x - x0) / C) + Math.round((z - z0) / C) * nx, seen = new Uint8Array(nx * nz);
      let s0 = ci(f0.x, f0.z); if (Number.isNaN(fl[s0])) { for (let d = 1; d < 8 && Number.isNaN(fl[s0]); d++) for (const [di, dj] of [[d, 0], [-d, 0], [0, d], [0, -d]]) { const k = s0 + di + dj * nx; if (!Number.isNaN(fl[k])) { s0 = k; break; } } }
      const q = [s0]; seen[s0] = 1;
      while (q.length) { const k = q.pop(), i = k % nx, jj = (k - i) / nx, f = fl[k]; for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = i + di, b = jj + dj; if (a < 0 || b < 0 || a >= nx || b >= nz) continue; const m = b * nx + a, g = fl[m]; if (seen[m] || Number.isNaN(g) || g > f + 0.5 || g < f - 0.6) continue; seen[m] = 1; q.push(m); } }
      out.reach = Object.entries(w.streets || {}).map(([st, P]) => { let got = 0, all = 0; for (const p of P.pieces) { const a = A[p]; for (let x = a[0]; x <= a[2]; x += 0.5) for (let z = a[1]; z <= a[3]; z += 0.5) { const k = ci(x, z); if (Number.isNaN(fl[k])) continue; all++; if (seen[k]) got++; } } return [st, got, all]; });
      // c: out of each way out, key held
      out.outs = (w.outs || []).map(o => { W.footTo(o.from[0], o.from[1], o.heading, -4); const tr = T.run(['KeyW'], 1800), P = (w.streets || {})[o.street];
        const onAt = q => (P ? P.pieces.find(p => { const a = A[p]; return q[0] >= a[0] - 1e-6 && q[0] <= a[2] + 1e-6 && q[2] >= a[1] - 1e-6 && q[2] <= a[3] + 1e-6; }) : undefined);
        let e = tr[tr.length - 1]; for (let k = tr.length - 1; k >= 0; k--) if (onAt(tr[k]) !== undefined) { e = tr[k]; break; }   // (run 10: in the walk zone he goes on across the street — the last of him on its walk)
        const on = onAt(e);
        const kerb = on === undefined ? null : (P.road === 'w' ? e[0] - A[on][0] : P.road === 'e' ? A[on][2] - e[0] : P.road === 'n' ? e[2] - A[on][1] : A[on][3] - e[2]);
        return { id: o.id, end: [+e[0].toFixed(2), +e[2].toFixed(2)], on: on !== undefined, kerb: kerb === null ? null : +kerb.toFixed(3) }; });
      return out;
    }, w);
    ok(`on foot · ${w.id}: its area is one piece for a walker — every piece joined to the rest along at least his body's width (${(2 * j.R).toFixed(2)} m)`, j.groups.length === 1,
      `${j.n} pieces in ${j.groups.length} group(s)${j.groups.length > 1 ? ': ' + j.groups.map(g => '[' + g.join(', ') + ']').join(' ') : ''}`);
    if (!j.reach) { ok(`on foot · ${w.id}: (it lists no street and no way out: not asked whether he reaches a street)`, true, 'told'); continue; }
    ok(`on foot · ${w.id}: from where he stands at arrival he walks to the public walk of each street it fronts`, j.reach.every(([, got, all]) => all > 0 && got === all),
      j.reach.map(([st, got, all]) => `${st}: ${got} of ${all} points of its walk`).join(' · '));
    ok(`on foot · ${w.id}: out of each way out, straight on with the key held, he arrives on the street's walk and goes on to its kerb`, j.outs.length > 0 && j.outs.every(o => o.on && o.kerb !== null && o.kerb < j.R + 0.05),
      j.outs.map(o => `${o.id}: ends (${o.end.join(', ')}), ${o.on ? `on the walk, ${o.kerb.toFixed(2)} m from the kerb` : 'NOT on the walk'}`).join(' · '));
  }
  /* (run 10, part 2) THE WALK ZONE (world/zones.json, world/zones/anza.json, data/walkzone.py): from the Amie stall he walks — the key held, and by
     presses on the ground — out of the north drive, north up Amie's east walk to Garnet, across Amie, down its west walk to
     Emerald, west along Emerald past Hawthorne to the Anza alley and up it to the house's back gate; on all of it his middle
     never enters a building's outline (the tiles' own, unbuffered, and the hand-built sites': every metre of the way), the
     tiles stream round him, and he stands on what is drawn. At the zone's edge he is held. The zone was written from the
     tiles as they are (its fingerprint). */
  {
    const rdj = f => JSON.parse(AT_FS.readFileSync(new URL(f, import.meta.url))), zi = rdj('./world/zones.json').find(z => z.id === 'anza'), ZJ = { ...zi, ...rdj('./world/' + zi.file) }, crypto = await import('crypto'), fp = crypto.createHash('sha1');
    const TD = new URL('./world/tiles/', import.meta.url), outl = [];
    const zx = ZJ.ring.filter((_, i) => i % 2 === 0), zz = ZJ.ring.filter((_, i) => i % 2 === 1), zb = [Math.min(...zx), Math.min(...zz), Math.max(...zx), Math.max(...zz)];
    for (const f of ZJ.tile_list) {
      const [ti, tj] = f.slice(0, -5).split('_').map(Number);
      const raw = AT_FS.readFileSync(new URL(f, TD)); fp.update(Buffer.concat([Buffer.from(f), raw]));
      for (const b of JSON.parse(raw).b || []) { const P = []; for (let k = 2; k + 1 < b.length; k += 2) P.push([ti * 500 + b[k] / 10, tj * 500 + b[k + 1] / 10]); if (P.length >= 3) outl.push(P); }
    }
    const AMJ = JSON.parse(AT_FS.readFileSync(new URL('./amie.json', import.meta.url))), AZJ = JSON.parse(AT_FS.readFileSync(new URL('./anza.json', import.meta.url)));
    outl.push(AMJ.building.outer, AZJ.house.outline);
    const ob = outl.map(P => [Math.min(...P.map(p => p[0])), Math.min(...P.map(p => p[1])), Math.max(...P.map(p => p[0])), Math.max(...P.map(p => p[1]))]);
    const inPoly = ([x, z], P) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [xi, zi] = P[i], [xj, zj] = P[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / ((zj - zi) || 1e-9) + xi) c = !c; } return c; };
    const inside = p => outl.findIndex((P, i) => p[0] > ob[i][0] && p[0] < ob[i][2] && p[1] > ob[i][1] && p[1] < ob[i][3] && inPoly(p, P));
    ok('walk zone: written from the tiles as they are (its fingerprint), the zone the map gives — its four streets and the shops\' block', fp.digest('hex') === ZJ.tiles && ZJ.block && ZJ.counts.buildings > 1000,
      `${(zb[2] - zb[0]).toFixed(0)} × ${(zb[3] - zb[1]).toFixed(0)} m, x ${zb[0].toFixed(0)}…${zb[2].toFixed(0)}, z ${zb[1].toFixed(0)}…${zb[3].toFixed(0)}; the block: ${ZJ.block ? ZJ.block.name + ' (way ' + ZJ.block.way + ')' : 'NONE'}; ${ZJ.counts.buildings} outlines, ${ZJ.counts.open_roofs} open roofs on posts left open, ${ZJ.counts.cells} cells of ${ZJ.cell} m`);
    const legs = [['out of the north drive', [4250.0, 8921.2], [4224.9, 8921.2]], ['north up Amie\'s east walk to Garnet', null, [4224.9, 8822.0]], ['across Amie', null, [4209.0, 8822.0]],
      ['down Amie\'s west walk to Emerald', null, [4209.0, 9008.4]], ['west along Emerald to Hawthorne', null, [3826.0, 9008.4]], ['on along Emerald to the Anza alley', null, [3112.5, 9008.4]], ['up the alley to the house\'s back gate', null, [3112.5, 8846.0]]];
    const Z = await page.evaluate(async legs => {
      const W = window.__world, T = window.__t, w = W.walks().find(x => x.id === 'amie-20710'); await T.arrive(w);
      const f0 = W.foot(), out = { start: [f0.x, f0.z], site: f0.site, legs: [], trace: [], feet: [] };
      for (const [name, from, to] of legs) {
        if (from) W.footTo(from[0], from[1], 0, -4);
        const p = T.at(), d = Math.hypot(to[0] - p[0], to[1] - p[2]), h = Math.atan2(to[0] - p[0], -(to[1] - p[2])) * 180 / Math.PI;
        W.walker().setPose(p[0], p[1], p[2], h, -4); const n = Math.ceil(d / 1.75 * 60) + 30, tr = T.run(['KeyW'], n);
        let e = tr[tr.length - 1]; for (const q of tr) if (Math.hypot(q[0] - to[0], q[2] - to[1]) < Math.hypot(e[0] - to[0], e[2] - to[1])) e = q;
        W.walker().setPose(e[0], e[1], e[2], h, -4);
        for (const q of tr) { out.trace.push([+q[0].toFixed(2), +q[2].toFixed(2)]); }
        out.legs.push([name, +Math.hypot(e[0] - to[0], e[2] - to[1]).toFixed(2), +d.toFixed(1)]);
      }
      // where he stands: on Amie's east walk, in the roadway, on the Amie site's court
      out.ground = [[4224.9, 8960], [4216.8, 8960], [4262.6, 8960.0]].map(([x, z]) => [x, z, W.zoneFloor(x, z), W.zoneFree(x, z)]);
      await T.settle(); out.settled = W.settled(1);
      // the zone's edge: walking south out of it from Torrance's far walk, and west past Victor
      out.edge = [[3500, 9440, 180], [2630, 8800, 270]].map(([x, z, h]) => { W.footTo(x, z, h, -4); const tr = T.run(['KeyW'], 1200), e = tr[tr.length - 1]; return [x, z, +e[0].toFixed(2), +e[2].toFixed(2), tr.every(q => W.zoneHas(q[0], q[2]))]; });
      out.zone = W.zone();
      return out;
    }, legs);
    // the presses, each in turn: the mouse on the ground ahead, then he walks there
    const tapRes = [];
    await page.evaluate(async () => { const W = window.__world, T = window.__t; W.footTo(4209.0, 8900, 0, -10); await T.settle(); document.getElementById('arrive').classList.remove('on'); });
    for (let k = 0; k < 3; k++) {
      const t0 = await page.evaluate(() => { const W = window.__world, T = window.__t, p = T.at(), s = W.walker().project(p[0], 0.12, p[2] - 8); return { from: [p[0], p[2]], s }; });
      await page.mouse.click(t0.s[0], t0.s[1]);
      const t1 = await page.evaluate(() => { const W = window.__world, T = window.__t; let n = 0; W.step(1 / 60); while (W.walker().busy && n++ < 900) W.step(1 / 60); const p = T.at(); return [p[0], p[2]]; });
      tapRes.push(+Math.hypot(t1[0] - t0.from[0], t1[1] - t0.from[1]).toFixed(2));
    }
    const pts = []; let last = null; for (const q of Z.trace) if (!last || Math.hypot(q[0] - last[0], q[1] - last[1]) >= 1) { pts.push(q); last = q; }
    const intoB = pts.map(p => [p, inside(p)]).filter(([, i]) => i >= 0);
    ok('walk zone: from the Amie stall he walks out of the drive, up Amie to Garnet, across it, down to Emerald, west past Hawthorne and up the Anza alley to its back gate — the key held', Z.site === 'amie-20710' && Z.legs.every(([, d]) => d < 1.0),
      Z.legs.map(([n, d, L]) => `${n} (${L} m): ${d < 1 ? 'there' : 'STOPPED ' + d + ' m short'}`).join(' · '));
    ok('walk zone: on all that way his middle never enters a building\'s outline (every metre of it)', intoB.length === 0 && pts.length > 1500,
      `${pts.length} points a metre apart; inside an outline: ${intoB.length}${intoB.length ? ' (' + intoB.slice(0, 4).map(([p]) => p.join(', ')).join('; ') + ')' : ''}`);
    ok('walk zone: a press on the ground ahead and he walks there (three in turn, up Amie\'s west walk)', tapRes.every(d => d > 6), tapRes.map(d => d + ' m').join(', '));
    ok('walk zone: he stands on what is drawn — the walk at the kerb\'s height, the roadway, the site\'s own court is the site\'s', Math.abs(Z.ground[0][2] - 0.12) < 0.01 && Math.abs(Z.ground[1][2] + 0.02) < 0.01 && !Z.ground[2][3],
      Z.ground.map(([x, z, y, fr]) => `(${x}, ${z}) ${y} m${fr ? '' : ' (the zone shut there: the site\'s own)'}`).join(' · '));
    ok('walk zone: the tiles round him are in place where the walk ends (they stream as for the car)', Z.settled, Z.settled ? 'settled' : 'NOT settled');
    ok('walk zone: at its edge he is held, unseen, inside it', Z.edge.every(e => e[4]), Z.edge.map(([x, z, ex, ez, held]) => `from (${x}, ${z}) out: stopped at (${ex}, ${ez}), ${held ? 'inside all the way' : 'OUT of it'}`).join(' · '));
    /* (run 10, part 3) THE SCOOTER: out in the zone, one control ("Scooter" / "Đi bộ", the atlas's way `scooter` — its
       speed and times are data); on it the same ways at 40 km/h, ridden with the key held and steered leg by leg, braking
       before each turn; never into an outline, never out of the zone; the line says what he is on, in his words. Not up
       on a site's floor or its steps (the court of the Amie house: no control); off it again with the same control. */
    const SC = await page.evaluate(async legs => {
      const W = window.__world, T = window.__t, el = document.getElementById('f-ride'), say = () => document.getElementById('say').textContent, out = { legs: [], trace: [], vmax: 0 };
      W.footTo(4262.6, 8953.0, 0, -4); await T.settle(); W.step(1 / 60); out.court = { shown: !el.hidden };   // (on the Amie court, a metre up)
      W.footTo(legs[0][1][0], legs[0][1][1], 270, -4); W.step(1 / 60); W.step(1 / 60);
      out.before = { shown: !el.hidden, text: el.textContent, say: say(), way: (W.atlas().ways.find(w => w.kind === 'scooter') || {}).id || null };
      el.click(); W.step(1 / 60); out.on = { text: el.textContent, say: say(), riding: W.walker().cam && document.getElementById('f-ride').textContent };
      for (const [name, from, to] of legs) {
        let p = T.at(); const h = Math.atan2(to[0] - p[0], -(to[1] - p[2])) * 180 / Math.PI; W.walker().setPose(p[0], p[1], p[2], h, -4); el.textContent === 'Đi bộ' || el.click();
        let best = 1e9, n = 0, held = true; T.key('KeyW', true);
        while (n++ < 60 * 400) {
          W.step(1 / 60); const q = T.at(), d = Math.hypot(q[0] - to[0], q[2] - to[1]), v = (W.foot().riding || {}).v || 0; out.vmax = Math.max(out.vmax, v);
          if (n % 6 === 0) out.trace.push([+q[0].toFixed(2), +q[2].toFixed(2), W.zoneHas(q[0], q[2])]);
          if (held && d < v * v / (2 * 6.0) + 0.8) { T.key('KeyW', false); T.key('KeyS', true); held = false; }
          if (!held && v < 0.05) break; if (held && d > best + 3) break; best = Math.min(best, d);
        }
        T.key('KeyW', false); T.key('KeyS', false); W.step(1 / 60); const e = T.at();
        out.legs.push([name, +Math.hypot(e[0] - to[0], e[2] - to[1]).toFixed(2), +(n / 60).toFixed(1)]);
      }
      el.click(); W.step(1 / 60); out.off = { text: el.textContent, say: say() };
      return out;
    }, legs.slice(0, 6).map((l, i) => (i === 0 ? ['from the drive\'s mouth out across Amie\'s walk', [4235.0, 8921.2], l[2]] : l)));
    const sp = []; let sl = null; for (const q of SC.trace) if (!sl || Math.hypot(q[0] - sl[0], q[1] - sl[1]) >= 1) { sp.push(q); sl = q; }
    const sIn = sp.filter(q => inside(q) >= 0), sOut = sp.filter(q => !q[2]);
    ok('scooter: out in the walk zone one control gets him on it — "Scooter", then "Đi bộ" to get off — its way in the atlas; not on the Amie court a metre up', SC.before.shown && SC.before.text === 'Scooter' && SC.on.text === 'Đi bộ' && SC.off.text === 'Scooter' && SC.before.way === 'scooter' && !SC.court.shown,
      `on the street: "${SC.before.text}" → "${SC.on.text}" → "${SC.off.text}"; the atlas's way: ${SC.before.way}; on the court: ${SC.court.shown ? 'SHOWN' : 'not shown'}`);
    ok('scooter: on it the same ways at 40 km/h, out of the drive to Garnet, across Amie, down to Emerald, west past Hawthorne to the Anza alley', SC.legs.every(([, d]) => d < 3.0) && Math.abs(SC.vmax * 3.6 - 40) < 1,
      `top speed ${(SC.vmax * 3.6).toFixed(1)} km/h; ` + SC.legs.map(([n, d, t]) => `${n}: ${d < 3 ? 'there' : 'STOPPED ' + d + ' m off'} in ${t} s`).join(' · '));
    ok('scooter: never into a building\'s outline, never out of the zone (every metre)', sIn.length === 0 && sOut.length === 0 && sp.length > 1200, `${sp.length} points; in an outline ${sIn.length}, out of the zone ${sOut.length}`);
    ok('the line says how he goes, in his words and no more: "Đi bộ · bấm vào chỗ muốn tới", on the scooter "Scooter · bấm vào chỗ muốn tới"', SC.before.say === 'Đi bộ · bấm vào chỗ muốn tới' && SC.on.say === 'Scooter · bấm vào chỗ muốn tới' && SC.off.say === 'Đi bộ · bấm vào chỗ muốn tới', `"${SC.before.say}" · "${SC.on.say}" · "${SC.off.say}"`);
    /* (A1) WHAT IS DRAWN SOLID STOPS HIM, on foot and on the scooter: three known places of each kind, walked straight at from
       two metres off, the key held — measured against what is DRAWN there (tools/walksweep.mjs: the meshes' own triangles),
       never the walker's solids. Broad things (a wall, a fence, a hedge, a car's flank) he stands before; slim ones (a trunk,
       a palm, a pole, a post, a cabinet, a hydrant) he comes up against and goes round, on past them. His body never enters
       either. Then a sample of the zone's sweep: every other line of 50 m on foot, every third on the scooter, each way —
       into nothing drawn, stopped by nothing unseen, never wedged with a way open within a metre. */
    const STAND = {
      'block wall': [[3974.5, 9004.37, 180], [4228.53, 8640.2, 270], [3720.51, 9051.92, 181]], 'stucco wall': [[4101.1, 9024.46, 180], [4069.16, 9030.15, 90], [4030.99, 9024.51, 180]],
      'chain link': [[3945.8, 8325, 90], [3940.5, 8482, 180], [2725, 8805.2, 180]], 'steel pickets': [[3919.4, 9001.47, 180], [3879.2, 9030.6, 0], [3032.95, 9026.9, 180]],
      'board fence': [[4209.6, 8783.9, 270], [4063.5, 8606.23, 0], [3763.7, 9024.62, 180]], hedge: [[4125, 9003.95, 180], [3899.95, 9024.45, 180], [3857.5, 9023.45, 180]],   // (w31: the third 2.5 m along the same hedge from where it was — since the drives were measured again it ends there, and its end tapers by a hand's breadth)
      'parked car': [[4219.2, 8944.6, 90], [4218.9, 9074.9, 90], [4215.5, 9141.3, 270]] };
    // (1/1/2027: a tree and a palm stand where the survey has them, and move by a metre when it is read better: 2.2 m before the one nearest the place given. The three palms on 208th Street the rule had set are trees)
    const before = (k, x, z, h) => { let b = null; for (const a of [-1, 0, 1]) for (const c of [-1, 0, 1]) { const f = new URL(`world/tiles/${Math.floor(x / 500) + a}_${Math.floor(z / 500) + c}.json`, import.meta.url); if (!AT_FS.existsSync(f)) continue; const t = JSON.parse(AT_FS.readFileSync(f)); for (const p of t.p || []) { if (p[0] !== k || k === 0 && p[3] === 12) continue; const X = p[1] / 10 + t.i * 500, Z = p[2] / 10 + t.j * 500, d = Math.hypot(X - x, Z - z); if (d < 4 && (!b || d < b[0])) b = [d, X, Z]; } } const r = h * Math.PI / 180; return b ? [+(b[1] - Math.sin(r) * 2.2).toFixed(2), +(b[2] + Math.cos(r) * 2.2).toFixed(2), h] : [x, z, h]; };
    const ROUND = {
      'tree trunk': [[4178, 9027, 90], [4224.3, 8927, 180], [4269, 9028.6, 180]].map(q => before(0, ...q)), palm: [[3981.9, 8760.7, 0], [3752.3, 9231.5, 0], [3196.5, 9160.3, 270]].map(q => before(1, ...q)),
      'power pole': [[4225.86, 9001.85, 254], [4212.55, 8895.8, 270], [3922.66, 9029, 90]], 'street light': [[3849.72, 8982, 90], [3827.7, 8912.7, 0], [3793.96, 8891.52, 180]],
      'signal pole': [[3827.4, 9003.3, 90], [3794.04, 9030.38, 272], [3600.7, 9420.3, 90]], 'stop sign post': [[4226.6, 9027.5, 270], [4207.47, 8805.6, 90], [4288.98, 8807.64, 65]],   // (w46: the third mast and the third post where the streets' measured kerbs put them; the first post stands by itself: the one it was has the street's name on a post of its own beside it now)
      'cabinet|pedestal': [[4212.25, 8779, 270], [4158.5, 9011.45, 0], [3850, 9009.4, 0]], hydrant: [[4212.03, 9031.7, 270], [3669.83, 9009.4, 270], [4065, 9011.4, 0]] };
    await page.evaluate(SWEEP);
    const met = await page.evaluate(async ([stand, round]) => {
      const W = window.__world, S = window.__sweep, T = window.__t, button = document.getElementById('f-ride'), out = [], R = W.walker().radius;
      for (const ride of [false, true]) for (const [set, on] of [[stand, false], [round, true]]) for (const [kind, spots] of Object.entries(set)) for (const [x, z, h] of spots) {
        W.footTo(x, z, h, -4); await S.settle(x, z); W.footTo(x, z, h, -4); W.step(1 / 60); if (ride) { button.click(); W.step(1 / 60); }
        const a = h * Math.PI / 180, ux = Math.sin(a), uz = -Math.cos(a), tr = T.run(['KeyW'], ride ? 200 : 210); let near = 9, what = null, far = 0;
        for (const q of tr) { const f = (q[0] - x) * ux + (q[2] - z) * uz; far = Math.max(far, f); if (f > 4.5) continue; const d = S.drawn(q[0], q[2], W.walker().feet, 0.4); if (d.d < near) { near = d.d; what = d.what(); } }
        const e = tr[tr.length - 1], end = S.drawn(e[0] + ux * 0.1, e[2] + uz * 0.1, W.walker().feet, 0.4).d;
        out.push({ ride, kind, x, z, near: +near.toFixed(3), what, far: +far.toFixed(2), riding: !!W.foot().riding, ok: near > R - 0.03 && near < R + 0.05 && !!what && kind.split('|').includes(what) && (!!W.foot().riding === ride) && (on ? far > 3.2 : far < 3.2 && end < R) });
        if (ride) { button.click(); W.step(1 / 60); }
      }
      return out;
    }, [STAND, ROUND]);
    for (const ride of [false, true]) { const m = met.filter(q => q.ride === ride), bad = m.filter(q => !q.ok);
      ok(`${ride ? 'scooter' : 'walk zone'}: what is drawn solid stops him — ${Object.keys(STAND).join(', ')}: he stands before it; ${Object.keys(ROUND).join(', ').replace(/\|/g, ' / ')}: he goes round it; three places each, his body in none`, m.length === 45 && bad.length === 0,
        bad.length ? bad.map(q => `${q.kind} (${q.x}, ${q.z}): nearest ${q.near} m to ${q.what}, ${q.far} m on`).join(' · ') : `${m.length} places; nearest to what is drawn ${Math.min(...m.map(q => q.near)).toFixed(3)} m from his middle (his body ${0.19})`); }
    /* (which lines: by where they lie, not by their number in the list — the zone's box grew by 11 m to the south when more of the map lay beside it, one line came to the list, and
       every other line after it was the other half's) */
    const all = linesOf(zb), swept = {}, pick = every => all.filter(l => (Math.floor(l.c / 50) + (l.axis === 'x' ? 1 : 0)) % every === 0);
    for (const [how, ride, every] of [['on foot', false, 2], ['on the scooter', true, 3]]) {
      const done = []; for (const l of pick(every)) done.push(await page.evaluate(l => window.__sweep.line(l), { ...l, ride }));
      const t = swept[how] = tally(done);
      ok(`walk zone, the machine's walk ${how}: ${t.lines} straight lines across it, ${t.km.toFixed(1)} km — into nothing drawn solid, stopped by nothing unseen, never wedged where a way lies open within a metre`, t.km > (ride ? 15 : 25) && t.passes === 0 && t.unseen.length === 0 && t.wedged.length === 0 && t.stops > 100,
        `through ${t.passes} ${JSON.stringify(t.through)}, unseen ${t.unseen.length}, wedged ${t.wedged.length}${[...t.unseen, ...t.wedged].slice(0, 4).map(q => ` (${q.x}, ${q.z})`).join('')}; stopped by what is drawn ${t.stops}; the edge ${t.edge}, water ${t.water}, a drop ${t.drop}; a step ${(t.ms / t.steps).toFixed(3)} ms`);
    }
    /* (A1e) what is drawn is what is walked: a gate drawn shut across a drive stops him, on foot and on the scooter, and each
       is a row's that says a gate stands there; where a fence's end lay over a way nothing is drawn and he walks */
    const closes = JSON.parse(AT_FS.readFileSync(new URL('./data/frontage_seen.json', import.meta.url))).closes;
    const G = await page.evaluate(async () => {
      const W = window.__world, S = window.__sweep, T = window.__t, button = document.getElementById('f-ride'), out = { gates: [], cuts: [] }; W.footTo(4150, 9009, 90, 0); await S.settle(4150, 9009);
      const gs = W.gates().filter(g => W.zoneHas((g.x0 + g.x1) / 2, (g.z0 + g.z1) / 2)), cs = W.cuts().filter(c => W.zoneHas(c.x, c.z));
      for (const g of gs) { const x = (g.x0 + g.x1) / 2, z = (g.z0 + g.z1) / 2, l = Math.hypot(g.x1 - g.x0, g.z1 - g.z0), ux = -(g.z1 - g.z0) / l, uz = (g.x1 - g.x0) / l;
        for (const ride of [false, true]) for (const s of [1, -1]) { const h = Math.atan2(ux * s, -uz * s) * 180 / Math.PI; W.footTo(x - ux * s * 2, z - uz * s * 2, h, -4); await S.hold(x, z); if (ride) { button.click(); W.step(1 / 60); }
          const e = T.run(['KeyW'], 200).at(-1), end = (e[0] - x) * ux * s + (e[2] - z) * uz * s, d = S.drawn(e[0] + ux * s * 0.12, e[2] + uz * s * 0.12, W.walker().feet, 0.4), riding = !!W.foot().riding; if (ride) { button.click(); W.step(1 / 60); }
          out.gates.push({ x0: g.x0, z0: g.z0, x1: g.x1, z1: g.z1, l: +l.toFixed(1), ride, end: +end.toFixed(2), what: d.what(), ok: end < -0.19 && end > -0.35 && d.d < 0.19 && riding === ride }); } }
      for (const c of cs) { W.footTo(c.x, c.z, 0, 0); await S.settle(c.x, c.z); const d = S.drawn(c.x, c.z, W.zoneFloor(c.x, c.z), 1); out.cuts.push({ x: +c.x.toFixed(1), z: +c.z.toFixed(1), m: +c.m.toFixed(2), d: +d.d.toFixed(2), ok: d.d > 0 && d.d >= c.m / 2 - 0.03 /* (E5: the probe has the rails' own ends; a post is drawn 2 cm into the way) */ && (c.m < 0.5 || W.standable(c.x, c.z)) }); }
      return out; });
    ok('walk zone: a gate drawn shut across a drive is shut — from both sides, on foot and on the scooter, he stands before it; each is a row that says a gate stands there', G.gates.length >= 16 && G.gates.every(g => g.ok && g.what === 'gate over a way' && /gate/i.test(rowOf(g, closes) || '')),
      G.gates.filter(g => !g.ride).map(g => `(${((g.x0 + g.x1) / 2).toFixed(1)}, ${g.z0.toFixed(1)}) ${g.l} m: stands ${-g.end} m from it (${g.what})`).join(' · '));
    ok('walk zone: where a fence\'s end lay over a way it is cut at the way\'s edge — nothing is drawn there, and he walks there', G.cuts.length >= 4 && G.cuts.every(c => c.ok), G.cuts.map(c => `(${c.x}, ${c.z}) ${c.m} m cut: nearest drawn ${c.d} m`).join(' · '));
    /* (A2e) the line above the picture says where he IS, by the same rule: from the Amie home to the Anza house */
    { const r = await page.evaluate(ROUTE, { zone: 'anza', from: [4250, 8921.2], to: [3091.15, 8844.85] }), names = r.found ? r.said.map(q => q[0]) : [];
      ok('walk zone, the line above the picture: from the Amie home to the Anza house on foot it says the one until he is at the next, and between them the last he was in, never one before it', r.found && r.end < 1 && names.join('|') === 'Emerald Victoria · 20710 Amie Ave|Emerald St|Sau nhà 20606 Anza', r.found ? `${r.m} m; ` + r.said.map(q => `"${q[0]}" from (${q[1]}, ${q[2]})`).join(' → ') : 'NO WAY'); }
    /* (A1e) THE FLOOD (tools/walkflood.mjs): the whole zone from a point of Hawthorne and Emerald, as he steps, in cells of 0.25 m */
    const F = await page.evaluate(FLOOD, { seed: SEEDS.anza.split(',').map(Number) }), W4 = ['roadway', 'walk', 'corner', 'apron'];
    ok('walk zone: every place the page puts him — the spots of the atlas, his homes\' ways out, the doors — lies in the one region of the zone he can walk all of', F.points.length >= 8 && F.points.every(p => p.main), F.points.map(p => `${p.what} (${p.x}, ${p.z}) ${p.main ? 'in' : 'CUT OFF'}`).join(' · ') + `; the region ${F.main} m²`);
    ok('walk zone: no roadway, walk, corner or drive\'s apron the tiles lay is cut off from it, but behind a gate drawn shut', W4.every(k => F.ways[k] && F.ways[k].m2 > 3000 && F.ways[k].lost === 0) && F.main > 1.6e6,
      W4.map(k => `${k} ${F.ways[k].m2} m²: ${F.ways[k].main} in it, ${F.ways[k].gate} behind a gate, ${F.ways[k].held} under something that stands there, ${F.ways[k].lost} cut off`).join(' · ') + `; pockets of 4 m² and more: ${F.pockets.length}, ${Math.round(F.pockets.reduce((a, p) => a + p.m2, 0))} m²`);
    ok('the tiles no walk zone touches note no solids', await page.evaluate(n => { const s = window.__world.tileSolids().stats(); return s.n > 10000 && s.tiles <= n && window.__world.tiles().live > 0; }, new Set(rdj('./world/zones.json').flatMap(z => z.tile_list)).size));
  }
  /* (A2e) what the sweep and the flood held — the drawn triangles of the tiles, some hundreds of MB — is given back before the page goes on (a run died of it, 22/12) */
  { const cdp = await page.context().newCDPSession(page); await page.evaluate(() => { window.__sweep = null; }); await cdp.send('HeapProfiler.collectGarbage'); await cdp.detach(); }
  /* the doors */
  for (const d of W0.doors) {
    const pre = await page.evaluate(async ([d, hours]) => {
      const W = window.__world, T = window.__t, ex = {}; T.feet = 0;
      if (!W.mode()) { const any = W.routes().find(r => r.park); W.route(any.id); W.go(); document.getElementById('b-skip').click(); await new Promise(f => setTimeout(f, 1300)); }
      if (d.from && !W.doors().find(x => x.id === d.id).open) W.setWhen(String(d.from));   // (a door is there in its own times only — the atlas; round 6: asked of a date, so its first day)
      const at = d.out || [d.door[0], d.door[2] + 3, 0]; W.footTo(at[0], at[1], Math.atan2(d.door[0] - at[0], at[1] - d.door[2]) * 180 / Math.PI, 0); await T.settle();   // (he comes out with his back to the door: turned round to it here)
      for (const h of hours) { W.setHour(h); ex[h] = W.info().exposure; }             // what the world's own light sets, hour by hour
      W.setHour(hours[hours.length - 1]); document.getElementById('arrive').classList.remove('on');
      for (let k = 0; k < 20; k++) W.step(1 / 60); W.draw();
      const f = W.foot(), hot = W.walker().hot().find(h => h.id === 'door:' + d.id), p = W.walker().project(...d.door), car = W.myCar(), c = W.car();
      window.__t.black = { on: 0, off: 0 }; new MutationObserver(() => { const on = document.getElementById('fade').classList.contains('on'); if (on && !window.__t.black.on) window.__t.black.on = performance.now(); if (!on && window.__t.black.on && !window.__t.black.off) window.__t.black.off = performance.now(); }).observe(document.getElementById('fade'), { attributes: true });
      return { f, hot, p, w: innerWidth, h: innerHeight, mem: W.info(), ex, hour: hours[hours.length - 1], car: [car.position.x, car.position.y, car.position.z, car.visible], drive: [c.s, c.phase, c.x, c.z], dist: Math.hypot(d.door[0] - f.x, d.door[2] - f.z), wind: W.plantTime() };
    }, [d, W0.hours]);
    ok(`door · ${d.id}: from where he comes out, turned round to it, its bright dot is in the picture`, !!pre.hot && pre.hot.shown && pre.p[0] > 8 && pre.p[0] < pre.w - 8 && pre.p[1] > 8 && pre.p[1] < pre.h - 8 && pre.p[2] < 1,
      `${pre.dist.toFixed(1)} m off, at ${Math.round(pre.p[0])}, ${Math.round(pre.p[1])} of ${pre.w} × ${pre.h}`);
    await page.mouse.click(pre.p[0], pre.p[1]);
    await page.waitForFunction(() => window.__world.mode() === 'inside' && window.__t.black.off, null, { timeout: 60000 }).catch(() => {});
    const inn = await page.evaluate(async ([d, P]) => {
      const W = window.__world, T = window.__t, I = W.inside(); if (!I) return null;
      const out = { I, view: document.documentElement.dataset.view, line: [document.getElementById('street').textContent, document.getElementById('say').textContent], black: T.black.off - T.black.on, at0: W.walker().at() };
      // nothing of the world is drawn or stepped while he is inside
      let drawn = 0; const sc = W.scene(), was = sc.onBeforeRender, c0 = JSON.stringify([W.car().s, W.car().phase]), wind0 = W.plantTime(); sc.onBeforeRender = () => { drawn++; };
      for (let k = 0; k < 30; k++) { W.step(1 / 60); if (k % 10 === 0) W.draw(); } sc.onBeforeRender = was;
      out.world = { drawn, same: c0 === JSON.stringify([W.car().s, W.car().phase]), wind: W.plantTime() - wind0 };
      // what a frame costs from each of the place's views
      let calls = 0, tris = 0, worst = '';
      for (const [k, pose] of I.views) { W.walker().setPose(...pose); W.step(1 / 60); W.draw(); const i = W.info(); if (i.calls > calls) { calls = i.calls; worst = k; } tris = Math.max(tris, i.tris); }
      out.cost = { calls, tris, worst, views: I.views.length };
      // the walker inside: the place's own pace, held by its walls and bounds
      const B = I.bounds, R = W.walker().radius; W.walker().setPose(...d.cua); const p = T.at(); let outB = 0, near = 9; const solids = W.walker().solids().filter(s => T.blocks(s, W.walker().feet));
      for (let h = 0; h < 360; h += 45) { W.walker().setPose(d.cua[0], d.cua[1], d.cua[2], h, 0); for (const q of T.run(['KeyW', 'ShiftLeft'], 240)) { if (B && (q[0] < B.x0 - 1e-6 || q[0] > B.x1 + 1e-6 || q[2] < B.z0 - 1e-6 || q[2] > B.z1 + 1e-6)) outB = 1; if (!I.floor) for (const s of solids) near = Math.min(near, T.gap(q[0], q[2], s)); } }
      W.walker().setPose(...d.cua); const tr = T.run(['KeyW'], 30); out.walk = { outB, near, R, moved: Math.hypot(tr[29][0] - p[0], tr[29][2] - p[2]), floor: I.floor };
      // its bright dots: one opens a card, which closes when he walks on; the hours are the place's to show
      const dot = I.dots.find(x => x.id !== 'ra-ngoai'); W.walker().setPose(...d.cua);
      if (dot) { W.walker().touch(dot.id); out.card = W.walker().card(); out.cardBox = T.box('card'); T.run(['KeyW'], 12); T.run(['KeyS'], 12); out.cardAfter = W.walker().card(); }
      out.hours = {}; for (const b of document.querySelectorAll('#hours button')) { b.click(); W.step(1 / 60); W.draw(); out.hours[b.id.slice(2)] = [W.inside().hour, W.info().exposure]; }
      out.exit = I.dots.find(x => x.id === 'ra-ngoai') || null;
      // turned to the door from where he came in: where its dot is on the screen
      if (out.exit) { const e = out.exit.pos, dx = e[0] - d.cua[0], dz = e[2] - d.cua[2], hd = Math.atan2(dx, -dz) * 180 / Math.PI, pt = Math.atan2(e[1] - d.cua[1], Math.hypot(dx, dz)) * 180 / Math.PI; W.walker().setPose(d.cua[0], d.cua[1], d.cua[2], hd, pt); W.step(1 / 60); W.draw(); out.exitAt = W.walker().project(...e); out.exitDist = Math.hypot(dx, dz); }
      T.black = { on: 0, off: 0 }; new MutationObserver(() => { const on = document.getElementById('fade').classList.contains('on'); if (on && !T.black.on) T.black.on = performance.now(); if (!on && T.black.on && !T.black.off) T.black.off = performance.now(); }).observe(document.getElementById('fade'), { attributes: true });
      return out;
    }, [d, pre]);
    ok(`door · ${d.id}: a tap on its dot and he stands inside, at the place's door`, !!inn && inn.view === 'inside' && inn.I.id === d.id && [0, 1, 2].every(k => Math.abs(inn.at0[k] - d.cua[k]) < 0.02) && d.exit && !!inn.exit,
      inn ? `"${inn.line[0]}" · "${inn.line[1]}"; ${inn.I.meshes} meshes, ${inn.I.solids} solids, ${inn.I.dots.length} bright dots${d.exit ? '' : '; the place has NO view named cua'}${inn.exit ? '' : '; NO dot named ra-ngoai'}` : 'NOT inside after the tap');
    if (!inn) continue;
    ok(`door · ${d.id}: the place is built in the dark`, inn.I.builtMs < 6000 && inn.black > 900 && inn.black < 9000, `built and first drawn in ${inn.I.builtMs} ms; the page black for ${Math.round(inn.black)} ms from the first darkening to the picture back (software drawing here: a telephone's own time is to be measured on it)`);
    ok(`door · ${d.id}: inside, nothing of the world is drawn or stepped`, inn.world.drawn === 0 && inn.world.same, `${inn.world.drawn} frames of the world in 30 steps; the drive ${inn.world.same ? 'as it was' : 'MOVED'}; the plants' clock ${inn.world.wind === 0 ? 'stood' : 'ran with the place (it has trees of its own outside its glass)'}`);
    ok(`door · ${d.id}: a frame inside stays under a place's ceiling`, inn.cost.calls <= FOOT.place.calls && inn.cost.tris <= FOOT.place.tris, `${inn.cost.calls} calls (from "${inn.cost.worst}"), ${Math.round(inn.cost.tris / 1000)}k triangles at most, over its ${inn.cost.views} views`);
    ok(`door · ${d.id}: he walks in it as in a place: held by its bounds${inn.walk.floor ? '' : ' and off its solids by his own radius (to a centimetre)'}`, inn.walk.outB === 0 && inn.walk.moved > 0.02 && (inn.walk.floor || inn.walk.near > inn.walk.R - 0.01),
      `eight ways from the door, hurrying: ${inn.walk.outB ? 'OUT of its bounds' : 'inside its bounds'}; ${inn.walk.floor ? 'a place of more than one floor: its solids are not measured here' : 'nearest to a solid ' + (inn.walk.near > 8 ? '(none near)' : inn.walk.near.toFixed(3) + ' m')}; ${inn.walk.moved.toFixed(2)} m in half a second from the door`);
    if (inn.card !== undefined) ok(`door · ${d.id}: a bright dot inside opens its card; the card closes when he walks on`, !!inn.card && !!inn.cardBox && inn.cardAfter === null, inn.card ? `"${inn.card.title}"` : 'no card opened');
    const hrs = Object.entries(inn.hours);
    ok(`door · ${d.id}: the hour comes in with him and the buttons turn the place's own`, inn.I.hour === (d.hours.includes(pre.hour) ? pre.hour : inn.I.hour) && hrs.every(([h, [got]]) => !d.hours.includes(h) || got === h) && new Set(hrs.map(([, [got]]) => got)).size >= Math.min(2, d.hours.length),
      `came in at "${pre.hour}": the place at "${inn.I.hour}"; ${hrs.map(([h, [got, e]]) => `${h} → ${got} (exposure ${e})`).join(', ')}${d.hours.length < W0.hours.length ? ` — the place has only ${d.hours.join(', ')}` : ''}`);
    // out by the door's own dot
    if (inn.exitAt && inn.exitDist < 6.5 && inn.exitAt[2] < 1) await page.mouse.click(inn.exitAt[0], inn.exitAt[1]); else await page.evaluate(() => document.getElementById('f-out').click());
    await page.waitForFunction(() => window.__world.mode() === 'foot' && window.__t.black.off, null, { timeout: 60000 }).catch(() => {});
    const back = await page.evaluate(async ([d, P, hours]) => {
      const W = window.__world, T = window.__t; await T.settle(); const f = W.foot(), car = W.myCar(), c = W.car(), now = hours[hours.length - 1];
      const out = { f, view: document.documentElement.dataset.view, car: [car.position.x, car.position.y, car.position.z, car.visible], drive: [c.s, c.phase, c.x, c.z], exposure: W.info().exposure, pressed: (document.querySelector('#hours button[aria-pressed="true"]') || {}).id, now, black: T.black.off - T.black.on };
      // three more rounds, without the fade: what the card holds comes back to what it held
      W.step(1 / 60); W.draw(); const m0 = W.info(); const rounds = [];
      for (let k = 0; k < 3; k++) { await W.enter(d.id, true); for (let j = 0; j < 4; j++) W.step(1 / 60); W.draw(); const mi = W.info(); await W.leave(true); await T.settle(); W.step(1 / 60); W.draw(); const mo = W.info(); rounds.push([mi.geoms, mi.tex, mo.geoms, mo.tex]); }
      out.mem = { before: [m0.geoms, m0.tex], rounds };
      // the two buttons: out of a place, and back into the car
      await W.enter(d.id, true); W.step(1 / 60); out.btnOut = !!T.box('f-out') && !T.box('f-car'); await W.leave(true); await T.settle(); out.btnCar = (W.myCar().visible ? !!T.box('f-car') : !T.box('f-car')) && !T.box('f-out');   // (round 5: "Lên xe" only where his car stands — none in 2015)
      return out;
    }, [d, pre, W0.hours]);
    const want = d.out || null;
    ok(`door · ${d.id}: a touch on the door inside and he is out again where the door lets him out, the car and the drive as they were`, back.view === 'foot' && !!back.f && (!want || (Math.hypot(back.f.x - want[0], back.f.z - want[1]) < 0.3 && Math.abs(((back.f.heading - want[2] + 540) % 360) - 180) < 1)) && JSON.stringify(back.car) === JSON.stringify(pre.car) && JSON.stringify(back.drive) === JSON.stringify(pre.drive),
      `${inn.exitAt && inn.exitDist < 6.5 && inn.exitAt[2] < 1 ? 'by a tap on its dot' : 'by the button (its dot was not in reach of a tap from the door)'}; at ${back.f ? back.f.x.toFixed(1) + ', ' + back.f.z.toFixed(1) + ' facing ' + Math.round(back.f.heading) + '°' : '—'}${want ? ` (the door lets out at ${want.join(', ')})` : ''}; black for ${Math.round(back.black)} ms`);
    ok(`door · ${d.id}: out again the hour is the one it became inside, and the light is the world's own`, back.pressed === 'h-' + back.now && Math.abs(back.exposure - pre.ex[back.now]) < 1e-9, `"${back.now}": exposure ${back.exposure} (the world's ${pre.ex[back.now]})`);
    const last = back.mem.rounds[2];
    ok(`door · ${d.id}: in and out three times more, and the card holds what it held`, Math.abs(last[2] - back.mem.before[0]) <= 4 && Math.abs(last[3] - back.mem.before[1]) <= 4 && back.btnOut && back.btnCar,
      `geometries ${back.mem.before[0]} → ${back.mem.rounds.map(r => r[0] + ' inside, ' + r[2] + ' out').join(' → ')}; pictures ${back.mem.before[1]} → ${back.mem.rounds.map(r => r[1] + ' inside, ' + r[3] + ' out').join(' → ')}`);
  }
  if (W0.walks.length) {
    // the button under the name: back at the wheel
    const b = await page.evaluate(async () => { const W = window.__world; document.getElementById('f-car').click(); await new Promise(f => setTimeout(f, 1300)); W.step(1 / 60); return { mode: W.mode(), view: document.documentElement.dataset.view, car: W.myCar().visible, unit: document.getElementById('panel').classList.contains('open') }; });   // (round 5: at the wheel the panel Đi đâu opens, where the car screen's list did)
    ok('on foot: the button under the name puts him back at the wheel', b.mode === null && b.view === 'cabin' && !b.car && b.unit);
  }
  ok('on foot and through doors: no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}
/* a telephone, upright and on its side: the left thumb's ring, a card and the buttons keep clear of one another */
for (const [name, vp] of [['upright', { width: 390, height: 743 }], ['on its side', { width: 844, height: 390 }]]) {
  const { page, logs } = await open(vp, true);
  await page.evaluate(footHelpers, STANDS);
  const r = await page.evaluate(async () => {
    const W = window.__world, T = window.__t; await W.loadAll(); W.go(); const w = W.walks()[0], d = W.doors().find(x => x.open); if (!w) return null;   // (round 5: a door there in this year)
    await T.arrive(w); const out = { slip: !!T.box('arrive') && document.getElementById('arrive').classList.contains('on'), w: innerWidth, h: innerHeight };
    T.touch('pointerdown', 5, innerWidth * 0.7, innerHeight * 0.3); T.touch('pointerup', 5, innerWidth * 0.7, innerHeight * 0.3); W.step(1 / 60);   // a touch on the picture puts the slip about the arrival away
    out.slipAfter = document.getElementById('arrive').classList.contains('on');
    const run = T.freeRun(w.area, W.walker().solids(), 4); if (run) W.footTo(run.p0[0], run.p0[1], run.heading, -4);
    const p0 = T.at(), sx = innerWidth * 0.2, sy = innerHeight * 0.75;
    T.touch('pointerdown', 7, sx, sy); T.touch('pointermove', 7, sx, sy - 60); for (let k = 0; k < 60; k++) W.step(1 / 60); W.draw();
    out.ring = T.box('stick'); out.moved = Math.hypot(T.at()[0] - p0[0], T.at()[2] - p0[2]); out.boxes = { name: T.box('name'), hours: T.box('hours'), say: T.box('say'), car: T.box('f-car') }; out.cost = W.info();
    T.touch('pointerup', 7, sx, sy - 60); W.step(1 / 60); out.ringAfter = T.box('stick');
    if (d) {
      await W.enter(d.id, true); W.step(1 / 60); W.draw(); const I = W.inside(), dot = I.dots.find(x => x.id !== 'ra-ngoai');
      if (dot) { W.walker().touch(dot.id); W.step(1 / 60); out.card = T.box('card'); out.in = { name: T.box('name'), hours: T.box('hours'), say: T.box('say'), out: T.box('f-out') };
        T.touch('pointerdown', 9, sx, Math.max(innerHeight * 0.4, Math.min(sy, (out.card ? out.card[1] : innerHeight) - 8))); out.cardWithRing = T.box('card'); out.ring2 = T.box('stick'); T.touch('pointerup', 9, sx, sy); }
      out.inside = W.info(); await W.leave(true);
    }
    return out;
  });
  const hit = (a, b) => a && b && a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
  if (r) {
    ok(`telephone ${name}, on foot: the slip about the arrival goes at a touch, the left thumb's ring walks him`, r.slip && !r.slipAfter && !!r.ring && r.moved > 1 && !r.ringAfter, `${r.moved.toFixed(2)} m in a second with the thumb pushed up`);
    ok(`telephone ${name}, on foot: the ring, the name, the hours and the line under the name keep clear of one another`, !!r.ring && Object.values(r.boxes).every(b => !hit(r.ring, b)) && !hit(r.boxes.say, r.boxes.name) && !hit(r.boxes.say, r.boxes.hours) && !hit(r.boxes.car, r.boxes.name) && !hit(r.boxes.car, r.boxes.hours) && !!r.boxes.car,
      `ring ${r.ring ? r.ring.map(Math.round).join(',') : '—'}; "Lên xe" ${r.boxes.car ? r.boxes.car.map(Math.round).join(',') : '—'}; ${r.cost.calls} calls`);
    if (r.card !== undefined) ok(`telephone ${name}, inside: a card keeps clear of the name, the hours and the line under the name, and goes when the thumb takes the stick`, !!r.card && Object.values(r.in).every(b => !hit(r.card, b)) && !!r.in.out && r.cardWithRing === null && !!r.ring2,
      `card ${r.card ? r.card.map(Math.round).join(',') : '—'} of ${r.w} × ${r.h}; "Ra ngoài" ${r.in.out ? r.in.out.map(Math.round).join(',') : '—'}`);
  }
  ok(`telephone ${name}, on foot: no errors`, logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}

/* ── (A2) THE SECOND WALK ZONE: El Segundo as he walked it in 2015, from the hotel's door to the DirecTV building and to the FPT
   office. The same rule and the same code as round Anza, one more row of data/walkzones.json; the same proofs, and his two walks
   themselves, door to door along the sidewalks. The page opens as the address gives it: at the hotel, on foot, 10/9/2015. ── */
{
  const rdj = f => JSON.parse(AT_FS.readFileSync(new URL(f, import.meta.url))), ZI = rdj('./world/zones.json'), zi = ZI.find(z => z.id === 'el-segundo'), ZJ = { ...zi, ...rdj('./world/' + zi.file) }, crypto = await import('crypto'), ground = r => { let a = 0; for (let i = 0, n = r.length; i < n; i += 2) a += r[i] * r[(i + 3) % n] - r[(i + 2) % n] * r[i + 1]; return Math.abs(a) / 2; };   // (m² within a ring)
  const { page, logs } = await open({ width: 390, height: 743 }, true, { query: ZONES_AT['el-segundo'] }); page.setDefaultTimeout(0);
  const asked = () => page.evaluate(() => performance.getEntriesByType('resource').map(e => e.name).filter(n => /zones/.test(n)).map(n => n.split('/world/south-bay/')[1]));
  await page.evaluate(footHelpers, STANDS); const at0 = await page.evaluate(async () => { const W = window.__world; await window.__t.settle(); const f = W.foot(); return { f, when: W.atlas().when, zones: W.zones().map(z => [z.id, z.loaded]), ride: !document.getElementById('f-ride').hidden && document.getElementById('f-ride').textContent }; }), net0 = await asked();
  ok('El Segundo 2015: opened at the hotel on foot he stands in its walk zone; of the zones\' ground only this one is fetched', at0.f.zone && at0.f.walk && net0.includes('zones.json') && net0.includes('zones/el-segundo.json') && !net0.includes('zones/anza.json') && at0.zones.every(([id, on]) => on === (id === 'el-segundo')), `fetched: ${net0.join(', ')}`);
  for (const z of ZI) { const fp = crypto.createHash('sha1'); for (const f of z.tile_list) fp.update(Buffer.concat([Buffer.from(f), AT_FS.readFileSync(new URL('./world/tiles/' + f, import.meta.url))])); const g = rdj('./world/' + z.file); ok(`walk zones · ${z.id}: written from the tiles as they are (its fingerprint)`, fp.digest('hex') === g.tiles && g.counts.cells >= Math.floor(ground(z.ring) / 2500), `${z.tile_list.length} tiles, ${g.counts.cells} cells of 50 m on ${(ground(z.ring) / 1e4).toFixed(1)} ha, ${g.counts.buildings} outlines`); }
  await page.evaluate(SWEEP); const xs = ZJ.ring.filter((_, i) => i % 2 === 0), zs = ZJ.ring.filter((_, i) => i % 2), all = linesOf([Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)]);
  for (const [how, ride, every] of [['on foot', false, 2], ['on the scooter', true, 3]]) {
    const done = []; for (let k = 0; k < all.length; k += every) done.push(await page.evaluate(l => window.__sweep.line(l), { ...all[k], ride })); const t = tally(done);
    ok(`El Segundo, the machine's walk ${how}: ${t.lines} straight lines across it, ${t.km.toFixed(1)} km — into nothing drawn solid, stopped by nothing unseen, never wedged where a way lies open within a metre`, t.km > (ride ? 9 : 14) && t.passes === 0 && t.unseen.length === 0 && t.wedged.length === 0 && t.stops > 60,
      `through ${t.passes} ${JSON.stringify(t.through)}, unseen ${t.unseen.length}, wedged ${t.wedged.length}${[...t.unseen, ...t.wedged].slice(0, 4).map(q => ` (${q.x}, ${q.z})`).join('')}; stopped by what is drawn ${t.stops}; the edge ${t.edge}, water ${t.water}, a drop ${t.drop}`);
  }
  const F = await page.evaluate(FLOOD, { zone: 'el-segundo', seed: SEEDS['el-segundo'].split(',').map(Number) }), W4 = ['roadway', 'walk', 'corner', 'apron'];
  ok('El Segundo: every place the page puts him — the hotel\'s door and lot, before the DirecTV building, before the FPT office, his stall on the structure\'s third floor — lies in the one region he can walk all of', F.points.length >= 5 && F.points.every(p => p.main) && F.points.some(p => p.y > 7), F.points.map(p => `${p.what} (${p.x}, ${p.z}${p.y > 1 ? ', ' + p.y + ' m up' : ''}) ${p.main ? 'in' : 'CUT OFF'}`).join(' · ') + `; the region ${F.main} m², and ${F.above} m² of the structure's upper floors`);
  ok('El Segundo: no roadway, walk, corner or drive\'s apron the tiles lay is cut off from it', W4.every(k => F.ways[k] && F.ways[k].m2 > 1500 && F.ways[k].lost === 0) && F.main > 1.0e6, W4.map(k => `${k} ${F.ways[k].m2} m²: ${F.ways[k].main} in it, ${F.ways[k].held} under something that stands there, ${F.ways[k].lost} cut off`).join(' · ') + `; pockets of 4 m² and more: ${F.pockets.length}`);
  /* his two walks */
  const spot = (id, s) => ATL.places.find(p => p.id === id).spots.find(q => q.id === s).foot, door = await page.evaluate(() => window.__world.doors().find(d => d.place === 'esa-el-segundo-2015' || d.id === 'esa-el-segundo-2015').out);
  const walked = [];
  for (const [name, to] of [['the DirecTV building', spot('att', 'cua-toa-nha')], ['the FPT office', spot('fpt-usa', 'truoc-cua')]]) for (const ride of [false, true]) {
    const r = await page.evaluate(ROUTE, { zone: 'el-segundo', from: door.slice(0, 2), to: to.slice(0, 2), ride }); walked.push(r);
    ok(`El Segundo, his walk ${ride ? 'on the scooter' : 'on foot'}: from the hotel's door to ${name}, along the sidewalks, never standing still for a second`, r.found && r.m > 1000 && r.missed === 0 && r.still < 1 && r.end < 1 && (r.on.walk + r.on.crossing) / r.m > 0.8,
      r.found ? `${r.m} m in ${(r.s / 60).toFixed(1)} minutes; ${r.on.walk} m on sidewalks and corners, ${r.on.crossing} on painted crossings, ${r.on.road} on roadway, ${r.on.other} on the hotel's lot and other ground; longest standstill ${r.still} s; ends ${r.end} m from it` : 'NO WAY');
  }
  /* (A2e) the line above the picture says where he IS: the site whose own area his feet are in; between sites the last he was in */
  { const [a, , f] = walked, short = id => ATL.places.find(p => p.id === id).short, only = (r, id) => r.said.map(q => q[0]).join('|') === 'Extended Stay America|' + short(id);
    ok('El Segundo, the line above the picture: it leaves the hotel with the hotel\'s name, keeps it between sites as the last he was in, and says where he is when he is there — before the DirecTV building and before the FPT office, each by the atlas\'s own name', only(a, 'att') && only(f, 'fpt-usa'), [a, f].map(r => r.said.map(q => `"${q[0]}" from (${q[1]}, ${q[2]})`).join(' → ')).join(' · ')); }
  /* the structure: from the mouth on Nash up its runs to his stall, on what is drawn */
  const up = await page.evaluate(async ([stall]) => {
    const W = window.__world, T = window.__t, button = document.getElementById('f-ride'), out = [];
    for (const ride of [false, true]) {
      W.footTo(702.15, -770.25, 90, -4); await T.settle(); if (ride) { button.click(); W.step(1 / 60); } let m = 0, s = 0, still = 0, most = 0, jump = 0; const lines = [document.getElementById('street').textContent], ways = [[706.5, -770.25], [709, -768.9], [714, -768.9], [714, -752.4], [872, -752.4], [872, -774.6], [714, -774.6], [714, -752.4], [872, -752.4], [872, -774.6], [stall[0] + 5, -774.6], [stall[0], stall[1]]], short = [];
      for (const p of ways) { let d = 9; T.key('KeyW', true); for (let n = 0; n < 60 * 150; n++) { const a = W.walker().at(), y = W.walker().feet; d = Math.hypot(p[0] - a[0], p[1] - a[2]); if (d < (ride ? 0.9 : 0.3)) break; W.walker().setPose(a[0], a[1], a[2], Math.atan2(p[0] - a[0], -(p[1] - a[2])) * 180 / Math.PI, -4); const v = (W.foot().riding || {}).v || 0; if (v > 3 && d < v * v / 12 + 1) { T.key('KeyW', false); T.key('KeyS', true); } else { T.key('KeyS', false); T.key('KeyW', true); } W.step(1 / 60); s += 1 / 60; const b = W.walker().at(), L = Math.hypot(b[0] - a[0], b[2] - a[2]); m += L; jump = Math.max(jump, Math.abs(W.walker().feet - y)); still = L < 0.006 ? still + 1 / 60 : 0; most = Math.max(most, still); } T.key('KeyW', false); T.key('KeyS', false); if (d > 1) short.push(p); for (let k = 0; k < 15; k++) W.step(1 / 60); lines.push(document.getElementById('street').textContent); }
      out.push({ ride, riding: !!W.foot().riding, m: Math.round(m), s: Math.round(s), most: +most.toFixed(2), jump: +jump.toFixed(3), feet: +W.walker().feet.toFixed(2), short, lines }); if (ride && W.foot().riding) { button.click(); W.step(1 / 60); }
    } return out; }, [spot('att', 'nha-de-xe')]);
  ok('El Segundo, the parking structure: in from Nash, round the arms\' end, and up two runs to his stall on the third floor, on foot and on the scooter — the floor under him never jumps', up.every(u => u.short.length === 0 && Math.abs(u.feet - 7.6) < 0.05 && u.most < 1 && u.jump < 0.25 && u.riding === u.ride), up.map(u => `${u.ride ? 'scooter' : 'on foot'}: ${u.m} m in ${(u.s / 60).toFixed(1)} minutes, ${u.feet} m up, longest standstill ${u.most} s, greatest step ${u.jump} m${u.short.length ? '; NOT REACHED ' + JSON.stringify(u.short) : ''}`).join(' · '));
  ok('El Segundo, the line above the picture: on the street the place he chose, in the structure the structure — by the atlas\'s name on its ground floor and its second, at his stall as before "Nhà để xe 940 N Nash · tầng 3"', up.every(u => u.lines[0] === 'Extended Stay' && u.lines[3] === 'Khu AT&T' && u.lines[6] === 'Khu AT&T' && u.lines[u.lines.length - 1] === 'Nhà để xe 940 N Nash · tầng 3'), up.map(u => u.lines.filter((l, i) => !i || l !== u.lines[i - 1]).join(' → ')).join(' · '));
  /* the fast way, in every year of the region */
  const yr = await page.evaluate(async () => { const W = window.__world, el = document.getElementById('f-ride'), out = []; for (let y = 2015; y <= 2022; y++) for (const [x, z] of [[600, -90.8], [4224.9, 8960]]) { W.setWhen(y + '-09-10'); for (let k = 0; k < 100 && document.getElementById('fade').classList.contains('on'); k++) { W.step(1 / 30); await new Promise(f => setTimeout(f, 20)); } await W.loadZones(); W.footTo(x, z, 90, -4); await window.__t.settle(1); out.push([y, x < 2000 ? 'El Segundo' : 'Anza', el.hidden ? null : el.textContent]); } return out; });
  ok('the scooter is there in both walk zones in every year of the region, 2015 to 2022', at0.ride === 'Scooter' && yr.length === 16 && yr.every(q => q[2] === 'Scooter'), yr.map(q => `${q[0]} ${q[1]}: ${q[2] || 'NOT THERE'}`).join(' · '));
  ok('El Segundo 2015: no errors', logs.length === 0, logs.slice(0, 3).join(' | ')); await page.context().close();
  /* a drive past fetches no zone's ground */
  { const { page, logs } = await open({ width: 390, height: 743 }, true); const net = await page.evaluate(async () => { const W = window.__world; await W.route('att-hueoi'); W.go(); W.at(300); for (let k = 0; k < 200; k++) { W.step(0.05); if (k % 20 === 0) await new Promise(f => setTimeout(f, 20)); } return performance.getEntriesByType('resource').map(e => e.name).filter(n => /zones/.test(n)).map(n => n.split('/').pop()); });
    ok('at the wheel no walk zone\'s ground is fetched, only the list of them', net.length === 1 && net[0] === 'zones.json' && logs.length === 0, net.join(', ')); await page.context().close(); }
}

{
  /* his two rooms behind their doors (C8): the world's day says how each stands, in every state its rows give; the panel has their stretches */
  for (const id of ['anza-20606', 'gardena-2112']) {
    const TH = await import(`../${id}/things.js`), M = (await import(`../${id}/meta.js`)).default, { phaseAt } = await import('../../engine/dates.js'), T = TH.THINGS, first = id === 'anza-20606' ? '2019-04-28' : '2022-03-31', states = [first, ...new Set(TH.CHANGES.map(c => c.slice(0, 10)))].filter(d => d <= M.phases[M.phases.length - 1].to);
    const { page, logs } = await open({ width: 390, height: 844 }, true, { query: '?at=2021-06-10T08:00' }); await page.evaluate(() => { document.getElementById('go').click(); window.__world.pause(true); });
    const got = await page.evaluate(async ([id, days]) => {
      const W = window.__world, out = [], names = () => { const a = []; W.walker().scene().traverse(o => { if (o.name && /^(room |piano )/.test(o.name) && o.visible) a.push(o.name.replace(/^(room|piano) /, '')); }); return [...new Set(a)].sort().join(); };
      await W.goTo(id, { when: days[0] }); await W.enter(id, true); let solids = null;
      for (const d of days) { W.setWhen(d); for (let k = 0; k < 300 && (!W.inside() || document.getElementById('fade').classList.contains('on')); k++) await new Promise(f => setTimeout(f, 50)); await new Promise(f => setTimeout(f, 350)); for (let k = 0; k < 300 && document.getElementById('fade').classList.contains('on'); k++) await new Promise(f => setTimeout(f, 50)); const I = W.inside(); out.push([d, I && I.id, I && I.phase, I ? names() : null, new URLSearchParams(location.search).get('at'), W.moment()]); }
      await W.leave(true); await W.goTo(id, { when: days[days.length - 2] }); await W.enter(id, true); out.push([days[days.length - 2], W.inside().id, W.inside().phase, names(), '', '']); await W.leave(true);
      W.panel(true, 'time'); const rows = [...document.querySelectorAll('#panel .go-time .go-name b')].map(b => b.textContent), what = [...new Set([...document.querySelectorAll('#panel .go-time .go-what')].map(b => b.firstChild.textContent))]; await W.goTo('att', { when: '2015-09-01' }); W.panel(true, 'near'); const near = document.querySelector(`#panel .go-row[data-place="${id}"]`).textContent; W.setWhen('2022-12-30'); const late = W.panelState().rows.find(r => r.id === id); W.panel(false); return { out, rows, what, near, late, solids };
    }, [id, states]);
    const hour = o => { const m = o[4] ? new Date(Date.parse(o[4] + 'Z') + M.tz * 3600e3).toISOString().slice(0, 16) : o[0] + 'T09:00'; return m; }, floor = d => (id === 'gardena-2112' && d.startsWith('2022-04-09') && d < '2022-04-09T12' ? '2022-04-09T12' : d), want = d => [...new Set(T.filter(t => TH.there(t, d)).map(t => `${t.from ?? ''}…${t.to ?? ''}`))].sort().join();
    const bad = got.out.filter(o => o[1] !== id || o[2] !== phaseAt(M.phases, o[0]).id || o[3] !== want(floor(hour(o))));
    ok(`door · ${id}: the world's day says how his room stands: ${states.length} states, one after another while he is inside and once more by the door`, bad.length === 0 && got.out.slice(0, -1).every((o, i, a) => !i || o[3] !== a[i - 1][3]) && logs.length === 0, bad.map(o => o.slice(0, 3).join(' ')).join(' | ') || states.join(' ') + logs.slice(0, 2).join(' '));
    ok(`panel · ${id}: "Lúc khác" has a row for each stretch, called by its days, with the words the place had; "Quanh đây" says its whole span in one line; from a later day the nearest stretch is offered`, got.rows.join() === M.phases.map(p => p.name).join() && got.what.length === 1 && /^nhà/.test(got.what[0]) && got.near.includes(id === 'anza-20606' ? '4/2019–3/2022' : '3–12/2022') && !got.near.includes(M.phases[1].name) && got.late.buttons.join() === (id === 'anza-20606' ? 'Sang 3/2022 ở đó' : 'Sang 5/2022 ở đó'), JSON.stringify([got.rows, got.what, got.near, got.late && got.late.buttons]));
    await page.context().close();
  }
}
if (process.env.PART === 'foot') {     // (PART=foot with ROUTES=none: the telephone's block and this one alone — the doors' times are wall-clock here, and are read again on a quiet machine)
  await browser.close(); const bad = results.filter(r => !r).length;
  console.log((bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`) + ` (PART=foot${WALKS.length ? ': of the areas only ' + WALKS.join(', ') : ''})`); process.exit(bad ? 1 : 0);
}

/* ── the streets themselves: what the tiles hold, read here as the page's worker reads it ── */
{
  const fs = await import('fs'), dir = new URL('./world/', import.meta.url);
  const index = JSON.parse(fs.readFileSync(new URL('index.json', dir))), A = index.streets || {};
  const routes = JSON.parse(fs.readFileSync(new URL('routes.json', dir))).map(r => JSON.parse(fs.readFileSync(new URL(`routes/${r.id}.json`, dir))));
  // (a signal has crosswalks but where the aerial picture shows none: the rows `none` of data/cross_seen.json and cross_read.json, each with its place)
  const noneThere = [...JSON.parse(fs.readFileSync(new URL('data/cross_seen.json', import.meta.url))).rows, ...JSON.parse(fs.readFileSync(new URL('data/cross_read.json', import.meta.url))).cross].filter(q => q.way === 'none'), bare = A['signals without a crosswalk, at'] || [];
  ok('the streets keep their own rules: no limit line inside a crosswalk, no crosswalk where nobody stops, every signal with crosswalks but where the aerial picture shows none, STOP on the road at every stop sign, no corner that crosses itself',
    A['limit lines inside a crosswalk'] === 0 && A['crosswalks at a crossing nobody stops at'] === 0 && bare.every(([x, z]) => noneThere.some(q => Math.hypot(q.at[0] - x, q.at[1] - z) < 30)) && bare.length === A['signals without a crosswalk'] && A['STOP on the road'] >= A.stops && A.stops > 100 && A['corners whose outline crosses itself'] === 0,
    `${A.crossings} crossings (${A.signals} with signals), ${A['crosswalks the map has']} crosswalks from the map and ${A['crosswalks by the rule']} by the rule, ${bare.length} signals with none, as the picture shows them, ${A['limit lines']} limit lines, ${A.corners} round corners, ${Math.round(A['kerb m'] / 1000)} km of kerb`);
  // the roadway comes first (streets.py, roadway_first): nothing that is not roadway lies on a roadway of its own layer — no
  // walk, kerb, apron, median or island (what lay there was cut from it), no parked car on a crossing or on another street's
  // roadway; a crossing is paved as what is road there, never as the hull of its points
  ok('the roadway comes first: no walk, kerb, median or island on a roadway, no parked car on a crossing or another street\'s roadway, no crossing paved by the hull of its points',
    A['m2 of walk, kerb, median on a roadway'] === 0 && A["parked cars on a crossing or another street's roadway"] === 0 && A['crossings paved out to their outermost points'] === 0 && A['m2 of walk, kerb, median on a roadway, found'] > 0
      // (streets2, round 6: the roadway is also the way a car turns onto or off a ramp at ground level — streets.py ramp_foot)
      && A['turns onto or off a ramp at ground level that run over a walk, kerb or island'] === 0 && A['turns onto or off a ramp at ground level looked at'] > 0,
    `${A['turns onto or off a ramp at ground level that run over a walk, kerb or island']} of ${A['turns onto or off a ramp at ground level looked at']} turns onto or off a ramp run over a walk, kerb or island (${A['m2 of walk, kerb or island under a turn onto or off a ramp at ground level']} m²); ${A['m2 of walk, kerb, median on a roadway']} m² on a roadway (of ${A['m2 of walk, kerb, median on a roadway, found']} m² the rules laid there, cut: ${A['strips cut where they lay on a roadway']} stretches of walk, ${A['medians cut where they lay on a roadway']} medians, ${A['corners cut where they lay on a roadway']} corners); ${A["parked cars on a crossing or another street's roadway"]} parked cars on a roadway not theirs (${A["parked cars kept off a crossing or another street's roadway"]} kept off); ${A['crossings paved out to their outermost points']} crossings paved by their hull, ${A['crossings paved as the union of their roadways']} as the union of their roadways; ${A["streets joined across a divided road's middle"]} streets joined across a divided road's middle`);
  // ── worker median (round 5): the middle of a divided road — opened at a crossing only where a way runs across it ──
  ok('a divided road\'s middle is opened at a crossing only where a way runs across it (two streets facing each other keep the median between them)',
    A['crossings whose middle is opened with no way across'] === 0,
    `${A['crossings whose middle is opened with no way across']} crossings opened with no way across; ${A['crossings of streets facing across a middle, paved each on its own'] || 0} crossings of streets facing across a middle, each paved on its own`);
  ok('a lot between a divided road\'s roadways is that lot: no planted bed inside a mapped lot, no parked car on a planted bed',
    A['m2 of planted bed inside a mapped lot'] === 0 && A['parked cars standing on a planted bed'] === 0,
    `${A['m2 of planted bed inside a mapped lot']} m² of bed in a lot, ${A['parked cars standing on a planted bed']} parked cars on a bed (${A['lot cars kept off a planted bed'] || 0} lot cars kept off one); ${A['medians cut where a lot is in the middle'] || 0} medians cut round a lot`);
  ok('no bed or kerb across a marked crosswalk: a median or island it crosses is open for it, as in mid-block',
    A['marked crosswalks with a bed or a kerb across them'] === 0,
    `${A['marked crosswalks with a bed or a kerb across them']} crosswalks blocked; ${A['medians opened for a crosswalk across them'] || 0} medians opened, ${A['medians and islands cut for a crosswalk across them'] || 0} outlines cut for one`);
  // ── (26/12) a car park is paved: no stall of the tiles lies on yard ground or on a green (world.py lot_ground) ──
  {
    const inP = (x, z, P) => { let c = false; for (let i = 0, n = P.length, j = n - 1; i < n; j = i++) if ((P[i][1] > z) !== (P[j][1] > z) && x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; }, ring = q => { const P = []; for (let k = 1; k + 1 < q.length; k += 2) P.push([q[k] / 10, q[k + 1] / 10]); return P; };
    let all = 0, over = 0; const grass = [], land = new Map(), runs = [];
    for (const f of fs.readdirSync(new URL('tiles/', dir))) { const t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir))); land.set(t.i + '_' + t.j, [!!t.g, (t.u || []).map(q => [q[0], ring(q)]), (t.a || []).map(q => [q[0], ring(q)])]); for (const s of t.sl || []) { const n = s[6] - 1; runs.push([n, t.i * 500 + (s[0] + s[2] * n / 2 + s[4] / 2) / 100, t.j * 500 + (s[1] + s[3] * n / 2 + s[5] / 2) / 100]); } }
    for (const [n, x, z] of runs) {                                                // (each by its middle, on the ground of the square that lies in)
      const i = Math.floor(x / 500), j = Math.floor(z / 500), L = land.get(i + '_' + j); all += n; if (!L) continue; let [yard, U, A_] = L, lot = false;
      for (const [k, P] of U) if (inP(x - i * 500, z - j * 500, P)) yard = k === 1; for (const [k, P] of A_) if (inP(x - i * 500, z - j * 500, P)) { if (k & 32) lot = true; else yard = (k & 15) === 1; } if (lot) over += n; else if (yard) grass.push([Math.round(x), Math.round(z)]);
    }
    ok('a car park is paved: no stall lies on grass, whatever the ground round it', all > 1e5 && !grass.length, `${all} stalls, ${over} of them on a lot's ground laid over yards or a green` + (grass.length ? `; on grass: ${grass.length} runs, ${JSON.stringify(grass.slice(0, 5))}` : ''));
  }
  // ── (28/12) the railways (data/rails.py): what a drive meets of them — a track let into the paving where it goes over one, room under a bridge, and nothing of a bank, an abutment, a pier or a signal in its way ──
  {
    const G = new Map(), put = (x, z, o) => { const k = Math.floor(x / 40) + '_' + Math.floor(z / 40); if (!G.has(k)) G.set(k, []); G.get(k).push(o); }; let km = 0; const n = { crossing: 0, span: 0, signal: 0 };
    for (const f of fs.readdirSync(new URL('tiles/', dir))) { const t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir))), ox = t.i * 500, oz = t.j * 500;
      for (const r of t.rl || []) {
        const along = (step, w, each) => { for (let k = 2; k + step + 1 < r.length; k += step) { const a = [ox + r[k] / 10, oz + r[k + 1] / 10], b = [ox + r[k + step] / 10, oz + r[k + step + 1] / 10], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 0.05) continue; const o = each(k, a, b, L); if (!o) continue; for (let s = 0; s <= L + 20; s += 20) put(a[0] + (b[0] - a[0]) * Math.min(1, s / L), a[1] + (b[1] - a[1]) * Math.min(1, s / L), o); } };
        if (r[0] === 0) along(3, 3, (k, a, b, L) => { km += L / 1000; return r[1] & 2 ? null : { kind: r[1] & 4 ? 'let in' : 'track', a, b, w: 1.55, y: r[k + 2] / 100 }; });
        else if (r[0] === 1) along(5, 5, (k, a, b) => ({ kind: 'bank', a, b, w: 3.2 }));
        else if (r[0] === 2) { n.span++; along(2, 2, (k, a, b) => k === 2 ? { kind: 'span', a, b, w: 3.6, y: r[6] / 100 - 1.35 } : null); }
        else if (r[0] === 4) { n.signal++; put(ox + r[2] / 10, oz + r[3] / 10, { kind: 'signal', a: [ox + r[2] / 10, oz + r[3] / 10], w: 0.35 }); }
        else if (r[0] === 6) put(ox + r[2] / 10, oz + r[3] / 10, { kind: 'pier', a: [ox + r[2] / 10, oz + r[3] / 10], b: [ox + r[2] / 10 + 0.01, oz + r[3] / 10], w: 3 });
      } }
    const bad = [], met = { over: new Set(), under: new Set() }; let low = 99;
    for (const f of fs.readdirSync(new URL('routes/', dir))) { const r = JSON.parse(fs.readFileSync(new URL('routes/' + f, dir)));
      for (let k = 0; k + 1 < r.pts.length; k += 2) { const x = r.pts[k] / 1000, z = r.pts[k + 1] / 1000, h = r.y ? r.y[k / 2] / 1000 : 0; if (h > 2) continue; const seen = new Set();
        for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (const o of G.get((Math.floor(x / 40) + i) + '_' + (Math.floor(z / 40) + j)) || []) { if (seen.has(o)) continue; seen.add(o);
          const b = o.b || o.a, dx = b[0] - o.a[0], dz = b[1] - o.a[1], L2 = dx * dx + dz * dz, u = L2 ? ((x - o.a[0]) * dx + (z - o.a[1]) * dz) / L2 : 0; if (o.kind !== 'pier' && L2 && (u < 0 || u > 1)) continue; const v = Math.max(0, Math.min(1, u)), d = Math.hypot(x - o.a[0] - dx * v, z - o.a[1] - dz * v);
          if (o.kind === 'let in') { if (d < 1) met.over.add(Math.round(o.a[0] / 60) + ' ' + Math.round(o.a[1] / 60)); } else if (o.kind === 'span') { if (d < 3.6) { met.under.add(Math.round(o.a[0]) + ' ' + Math.round(o.a[1])); low = Math.min(low, o.y - h); } }
          else if (d < o.w + 0.9) bad.push(`${r.id} at (${x.toFixed(0)}, ${z.toFixed(0)}): ${o.kind}`); } } }
    n.crossing = met.over.size;
    ok('a drive goes over a railway only where the track is let into the paving, and under its bridges with room: 4.6 m and more, no bank, pier or signal in its way', km > 30 && !bad.length && n.crossing > 3 && met.under.size > 1 && low >= 4.6, `${km.toFixed(1)} km of track, ${n.span} spans, ${n.signal} signals; drives cross ${n.crossing} level crossings and pass under ${met.under.size} spans, ${low.toFixed(2)} m over the road at the lowest` + (bad.length ? `; in the way: ${bad.length}, ${[...new Set(bad)].slice(0, 6).join(' · ')}` : ''));
  }
  // ── worker streets (round 6): two yellow lines never cross (streets.py: the left edge open where the median is,
  // edges_meet, a crossover's centre line; the bake's audit counts each kind over the whole map, the faults at 0). And,
  // read from the tiles themselves: no two yellow lines cross each other (an X, each going on past the other) anywhere ──
  {
    const Y = Object.keys(A).filter(k => k.startsWith('yellow lines that cross: ')), bad = Y.filter(k => !k.startsWith('yellow lines that cross: right: ') && A[k] !== 0);
    const segs = [], grid = new Map(), C = 20, put = (k, v) => { if (!grid.has(k)) grid.set(k, []); grid.get(k).push(v); };
    for (const f of fs.readdirSync(new URL('tiles/', dir))) {
      const [ti, tj] = f.replace('.json', '').split('_').map(Number), t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir)));
      for (const m of t.m || []) if ((m[0] === 0 || m[0] === 4 || m[0] === 6) && m[1] < 25) {        // (YEL, YEL_LONG, YEL_DASH: a line's points in centimetres in its square; the 0.3 m lines of a crosswalk by a school are yellow too and lie across the road's own)
        const P = []; for (let i = 2; i + 1 < m.length; i += 2) P.push([m[i] / 100 + ti * 500, m[i + 1] / 100 + tj * 500]);
        const L = [0]; for (let i = 1; i < P.length; i++) L.push(L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
        for (let i = 0; i + 1 < P.length; i++) { const s = { a: P[i], b: P[i + 1], l0: L[i], l1: L[i + 1], len: L[L.length - 1], line: segs.length ? segs[segs.length - 1].line + (i === 0 ? 1 : 0) : 0 }; segs.push(s);
          for (let gx = Math.floor(Math.min(s.a[0], s.b[0]) / C); gx <= Math.floor(Math.max(s.a[0], s.b[0]) / C); gx++) for (let gz = Math.floor(Math.min(s.a[1], s.b[1]) / C); gz <= Math.floor(Math.max(s.a[1], s.b[1]) / C); gz++) put(gx + ':' + gz, segs.length - 1); }
      }
    }
    const crossed = new Set();
    for (const ids of grid.values()) for (let p = 0; p < ids.length; p++) for (let q = p + 1; q < ids.length; q++) {
      const s = segs[ids[p]], t = segs[ids[q]]; if (s.line === t.line) continue;
      const d = [s.b[0] - s.a[0], s.b[1] - s.a[1]], e = [t.b[0] - t.a[0], t.b[1] - t.a[1]], den = d[0] * e[1] - d[1] * e[0]; if (Math.abs(den) < 1e-9) continue;
      const w = [t.a[0] - s.a[0], t.a[1] - s.a[1]], u = (w[0] * e[1] - w[1] * e[0]) / den, v = (w[0] * d[1] - w[1] * d[0]) / den; if (u < 0 || u > 1 || v < 0 || v > 1) continue;
      const at = (g, k) => g.l0 + (g.l1 - g.l0) * k, ls = at(s, u), lt = at(t, v);                     // (an X: each line goes on at least 0.3 m past the other on both sides)
      if (ls > 0.3 && ls < s.len - 0.3 && lt > 0.3 && lt < t.len - 0.3) crossed.add(Math.round(s.a[0] + d[0] * u) + ',' + Math.round(s.a[1] + d[1] * u));
    }
    ok('two yellow lines never cross: a divided road\'s left edge is open where its median is and meets the other roadway\'s only as one double line, a crossover has no centre line — each kind 0 over the whole map (what is right listed with its reason), and no X of two yellow lines in the tiles',
      Y.length >= 4 && bad.length === 0 && crossed.size === 0,
      `${Y.map(k => `${k.slice(25)}: ${A[k]}`).join(' · ')}; in the tiles ${crossed.size} X of two yellow lines${crossed.size ? ' at ' + [...crossed].slice(0, 8).join(' ') : ''} (of ${segs.length} pieces of yellow line)`);
  }
  const { builderOfText } = await import('../../engine/world/tilework.js'), build = builderOfText();   // (1/1/2027: as the page builds them, from the builder's text: a name of the module's own had the page leave 26 squares out while these passed)
  { const { flicker } = await import('../../tools/flicker.mjs'), { count, spots } = flicker(dir, build.build), low = Object.entries(count).filter(([k]) => k.startsWith('road+road at')), sum = low.reduce((s, [, v]) => s + v, 0);
    ok('no two pieces of paving on the ground lie open over one another at one height in two tones (they would flicker): streets, crossings, service ways and car parks over the whole map', sum <= 20, `${sum} m²${sum > 20 ? ': ' + spots.filter(q => q[1].startsWith('road+road at')).slice(0, 6).map(q => q.join(' ')).join(' · ') : ''}`);
    const deck = q => q.endsWith(' up') && !q.includes('plain'), high = Object.entries(count).filter(([k]) => deck(k)).reduce((s, [, v]) => s + v, 0);
    ok('no two decks that run together lie at one height in two looks but in scraps (data/levels.py `tn.lf`): the ramps, the freeways and what is painted on them', high <= 250, `${high} m²${high > 250 ? ': ' + spots.filter(q => deck(q[1])).slice(0, 8).map(q => q.join(' ')).join(' · ') : ''}`); }
  // (where a walk's width is known: Continental's flag of 5 ft in his photographs of 2015, Sepulveda's 3 m and Mariposa's 6 ft in Street View, Nash's west walk under the Green Line in IMG_1787)
  const WALKS = [{ name: 'Continental', at: [331, 89], r: 40, want: 1.5 }, { name: 'Sepulveda by the shops', at: [-100, 20], r: 40, want: 3.0 }, { name: 'Mariposa by the hotel', at: [40, -79], r: 40, want: 1.8 },
    { name: "Nash's west walk under the Green Line", at: [700, 200], r: 60, want: 2.5, side: x => x < 700 }, { name: "Nash's east walk there", at: [700, 200], r: 60, want: 1.8, side: x => x > 700 }].map(q => ({ ...q, w: [] }));
  // (round home, kerb to kerb as the satellite picture has it, 28/11/2026: data/world.py WIDTHS; Anza read again 30/12/2026 on the aerial picture straightened along it: its kerbs 11.8 m to the left of the map's line and 12.1 to the right) — ew: the street runs east–west
  const WIDE = [{ name: 'Emerald by the church\'s lawn', at: [3288, 9017], ew: true, want: 15.1 }, { name: 'Emerald from the lawn to Earl', at: [3365, 9017], ew: true, want: 16.5 },
    { name: 'Spencer by the business park at Earl', at: [3380, 8615.7], ew: true, want: 15.1 }, { name: 'Spencer by the alley', at: [3140, 8616], ew: true, want: 16.2 },
    { name: 'Anza by number 20606', at: [3013, 8839], ew: false, want: 23.9 }].map(q => ({ ...q, k: [] }));
  const mulch = [], beds = [], figs = [], aslant = { n: 0, across: 0 }, decks = [], growing = [], walls = [];
  const KIT = { grass: [], walk: [], apron: [], ribbons: [], things: [], pads: [] };   // (round 9, sides)
  const SEEN4 = { p: [], pw: [], sk: [], bl: [], l: [], b: [] };                                    // (run 4, sides) what the SEEN rows stand: trees and palms (p 0 1), poles (pw), small things (sk), closings (bl)
  let faces = 0, wrong = 0; const ends = new Map(), corners = [], parked = new Map(), key = (x, z) => Math.round(x * 20) + ':' + Math.round(z * 20);
  for (const f of fs.readdirSync(new URL('tiles/', dir))) {
    const [ti, tj] = f.replace('.json', '').split('_').map(Number), t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir))), o = build.build(t).tile;
    // every face of the streets turns the way its normal says (one that does not is not drawn: a hole). The lots' own ways (y −0.0375 and less) are not the streets'.
    for (const g of [o.road, o.marks, o.conc, o.plain]) for (let i = 0; g && i < g.n; i += 3) {
      const P = k => [g.pos[3 * (i + k)], g.pos[3 * (i + k) + 1], g.pos[3 * (i + k) + 2]], a = P(0), b = P(1), c = P(2), u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], v = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
      const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...n); if (l < 1e-4 || (a[1] < -0.0365 && a[1] > -0.0495)) continue;
      faces++; if ((n[0] * g.nor[3 * i] + n[1] * g.nor[3 * i + 1] + n[2] * g.nor[3 * i + 2]) / l / 127 < 0.3) wrong++;
    }
    // the kerbs round home: how far each lies from the street's middle where it is measured
    for (const k of t.k || []) if (k[0] === 3) { let x = 0, z = 0, pa = null; const n = (k.length - 1) >> 2; for (let i = 0; i < n; i++) { x += k[1 + 4 * i]; z += k[2 + 4 * i]; const X = x / 100 + ti * 500, Z = z / 100 + tj * 500;
      if (pa) for (const q of WIDE) {                                                  // where the kerb crosses the line across the street at the place measured
        const al0 = q.ew ? pa[0] - q.at[0] : pa[1] - q.at[1], al1 = q.ew ? X - q.at[0] : Z - q.at[1];
        if (al0 * al1 > 0 || al0 === al1) continue;
        const u = al0 / (al0 - al1), ac = (q.ew ? pa[1] + (Z - pa[1]) * u - q.at[1] : pa[0] + (X - pa[0]) * u - q.at[0]);
        if (Math.abs(ac) < q.want / 2 + 3) q.k.push(ac);
      }
      pa = [X, Z]; } }
    // where each walk's kerb ends; where each round corner's kerb begins and ends
    for (const k of t.k || []) if (k[0] === 3 || k[0] === 5) { let x = 0, z = 0; const n = (k.length - 1) >> 2; for (let i = 0; i < n; i++) { x += k[1 + 4 * i]; z += k[2 + 4 * i]; if (i === 0 || i === n - 1) ends.set(key(x / 100 + ti * 500, z / 100 + tj * 500), 1); } }
    // (… and the points of what of a walk was cut where it lay on a roadway: an outline, whose kerb a corner may meet)
    for (const w of t.w || []) if (w[0] === 3 || w[0] === 5) { const at0 = 2 + 2 * w[1]; let x = 0, z = 0; for (let i = at0; i + 1 < w.length; i += 2) { x += w[i]; z += w[i + 1]; ends.set(key(x / 100 + ti * 500, z / 100 + tj * 500), 1); } }
    // the walks: how wide each is where a place is known; the mulch median's middle line and the figs in it; how a walk is scored
    for (const k of t.k || []) if (k[0] === 3 || k[0] === 8) { let x = 0, z = 0, last = null; const n = (k.length - 1) >> 2; for (let i = 0; i < n; i++) { x += k[1 + 4 * i]; z += k[2 + 4 * i]; const X = x / 100 + ti * 500, Z = z / 100 + tj * 500, w = Math.hypot(k[3 + 4 * i], k[4 + 4 * i]) / 100;
      if (k[0] === 8) { const m = [X + k[3 + 4 * i] / 100, Z + k[4 + 4 * i] / 100]; if (i) mulch.push([...last, ...m]); last = m; } else if (w >= 1.2) for (const q of WALKS) if (Math.hypot(X - q.at[0], Z - q.at[1]) < q.r && (!q.side || q.side(X, Z))) q.w.push(w); } }
    for (const q of t.p || []) if (q[0] === 0 && (q[3] | 0) === 0) figs.push([q[1] / 10 + ti * 500, q[2] / 10 + tj * 500]);
    for (const w of t.w || []) if (w[0] === 18) { const P = []; let x = 0, z = 0; for (let i = 2; i + 1 < w.length; i += 2) { x += w[i]; z += w[i + 1]; P.push([x / 100 + ti * 500, z / 100 + tj * 500]); } beds.push(P); }   // (a mulched median cut where it lay on a roadway: its bed as an outline)
    for (let i = 0; i < o.conc.n; i += 3) {
      const g = o.conc, V = k => [g.pos[3 * (i + k)] + ti * 500, g.pos[3 * (i + k) + 1], g.pos[3 * (i + k) + 2] + tj * 500, g.uv[2 * (i + k)]], T = [V(0), V(1), V(2)];
      if (Math.abs(T[0][1] - 0.12) > 1e-3 || !T.some(v => Math.hypot(v[0] - 331, v[2] - 89) < 60)) continue;
      aslant.n++; if ([[0, 1], [1, 2], [0, 2]].some(([a, b]) => Math.abs(T[a][3] - T[b][3]) < 1e-4 && Math.hypot(T[a][0] - T[b][0], T[a][2] - T[b][2]) > 1.2)) aslant.across++;
    }
    for (const c of t.c || []) { let x = 0, z = 0; for (let i = 0; i < c[0]; i++) { x += c[1 + 2 * i]; z += c[2 + 2 * i]; if (i === 0 || i === c[0] - 1) corners.push([x / 100 + ti * 500, z / 100 + tj * 500]); } }
    for (const p of t.p || []) if (p[0] === 5) { const x = p[1] / 10 + ti * 500, z = p[2] / 10 + tj * 500, k = Math.floor(x / 20) + ':' + Math.floor(z / 20); (parked.get(k) || parked.set(k, []).get(k)).push([x, z]); }
    // the freeways' decks (their lines, how wide either side, how high) and what grows or stands by them: trees, palms, lights
    for (const f of t.f || []) { const n = (f.length - 6) >> 2; for (let i = 0; i + 1 < n; i++) decks.push([f[6 + 4 * i] / 10 + ti * 500, f[7 + 4 * i] / 10 + tj * 500, f[10 + 4 * i] / 10 + ti * 500, f[11 + 4 * i] / 10 + tj * 500, Math.max(f[2], f[3]) / 10, Math.max(f[8 + 4 * i], f[12 + 4 * i]) / 100, f[2] / 10, f[3] / 10]); }
    for (const p of t.p || []) if (p[0] <= 2) growing.push([p[1] / 10 + ti * 500, p[2] / 10 + tj * 500, p[0]]);
    // (round 9, sides) the kit's checks read: the grass strips (`ks`), walks and aprons (`k` 3, 5) as quads, the service ways (`r` kind 1), what stands (`p` 0 1 2 4), the corners' ramp pads (`y` 8)
    for (const [key, dst] of [['ks', KIT.grass], ['k', null]]) for (const k of t[key] || []) { if (key === 'k' && k[0] !== 3 && k[0] !== 5) continue; const n = (k.length - 1) >> 2; let x = 0, z = 0, pa = null;
      for (let i = 0; i < n; i++) { x += k[1 + 4 * i]; z += k[2 + 4 * i]; const A = [x / 100 + ti * 500, z / 100 + tj * 500], B = [(x + k[3 + 4 * i]) / 100 + ti * 500, (z + k[4 + 4 * i]) / 100 + tj * 500];
        if (pa) { const q = [pa[0], A, B, pa[1]]; (dst || (k[0] === 3 ? KIT.walk : KIT.apron)).push(q); } pa = [A, B]; } }
    for (const r of t.r || []) if (r[1] === 1) { const P = []; for (let i = 2; i + 1 < r.length; i += 2) P.push([r[i] / 10 + ti * 500, r[i + 1] / 10 + tj * 500]); KIT.ribbons.push(P); }
    for (const p of t.p || []) if ([0, 1, 2, 4].includes(p[0])) KIT.things.push([p[0], p[1] / 10 + ti * 500, p[2] / 10 + tj * 500]);
    for (const y of t.y || []) if (y[0] === 8) KIT.pads.push([y[1] / 100 + ti * 500, y[2] / 100 + tj * 500]);
    for (const p of t.p || []) if (p[0] <= 1) SEEN4.p.push([p[0], p[1] / 10 + ti * 500, p[2] / 10 + tj * 500, p[3] | 0]);
    for (const p of t.p || []) if (p[0] === 2) SEEN4.l.push([p[0], p[1] / 10 + ti * 500, p[2] / 10 + tj * 500]);
    for (const q of t.pw || []) SEEN4.pw.push([q[0], q[1] / 10 + ti * 500, q[2] / 10 + tj * 500]);
    for (const q of t.sk || []) SEEN4.sk.push([q[0], q[1] / 10 + ti * 500, q[2] / 10 + tj * 500]);
    for (const b of t.b || []) { const P = []; for (let i = 2; i + 1 < b.length; i += 2) P.push([b[i] / 10 + ti * 500, b[i + 1] / 10 + tj * 500]); if (P.length >= 3) SEEN4.b.push(P); }   // (run 6) the buildings' outlines
    for (const w of t.bl || []) for (let i = 2; i + 3 < w.length; i += 2) SEEN4.bl.push([w[0] & 15, w[i] / 10 + ti * 500, w[i + 1] / 10 + tj * 500, w[i + 2] / 10 + ti * 500, w[i + 3] / 10 + tj * 500]);
    // the decks' parapets, where tilework.js stands them: a side's bit set at both ends of a piece, the deck up 0.25 m
    for (const f of t.f || []) {
      const n = (f.length - 6) >> 2, X = i => f[6 + 4 * i] / 10 + ti * 500, Z = i => f[7 + 4 * i] / 10 + tj * 500, H = i => f[8 + 4 * i] / 100, F = i => f[9 + 4 * i];
      const R = i => { const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1), l = Math.hypot(X(b) - X(a), Z(b) - Z(a)) || 1; return [-(Z(b) - Z(a)) / l, (X(b) - X(a)) / l]; };
      const E = (i, bit) => bit === 1 ? -(f[2] - ((F(i) >> 8) & 255)) / 10 : (f[3] - ((F(i) >> 16) & 255)) / 10;   // (the edge as drawn: the header's width less the point's drawn-in — bits 8–23, as tilework.js)
      for (let i = 0; i + 1 < n; i++) for (const bit of [1, 2]) {
        if (!(((F(i) & bit) && (F(i + 1) & bit)) || ((F(i) >> (bit === 1 ? 28 : 29)) & 1)) || !(H(i) > 0.25 || H(i + 1) > 0.25)) continue;   // (a rail on a deck's outer edge too: world.py rails_on_outer_edges)
        const o = E(i, bit), oj = E(i + 1, bit), [ra, rb] = R(i), [sa, sb] = R(i + 1); walls.push([X(i) + ra * o, Z(i) + rb * o, X(i + 1) + sa * oj, Z(i + 1) + sb * oj, H(i), H(i + 1)]);
      }
    }
    for (const d of t.d || []) for (let q = 1; q + 1 < d.length; q += 2) { const x = d[q] / 10 + ti * 500, z = d[q + 1] / 10 + tj * 500; walls.push([x - 0.45, z - 0.45, x + 0.45, z + 0.45, d[0] / 100, d[0] / 100], [x - 0.45, z + 0.45, x + 0.45, z - 0.45, d[0] / 100, d[0] / 100]); }   // (a crash cushion's barrels at a rail's end)
    for (const e of t.x || []) if (e[4] > 25) walls.push([e[0] / 10 + ti * 500, e[1] / 10 + tj * 500, e[2] / 10 + ti * 500, e[3] / 10 + tj * 500, e[4] / 100, e[4] / 100]);   // (a rail across a piece's end open to a drop)
  }
  ok('between crossings a street\'s centre line runs on from one way to the next: led across where the next has a lane more on one side, never stepping', A['centre lines that step between two ways'] === 0 && A['ways joined between crossings'] > 100 && A["centre lines led across to the next way's"] > 40,
    `${A['ways joined between crossings']} joints between crossings, the lines led across at ${A["centre lines led across to the next way's"]} ends, ${A['centre lines that step between two ways']} steps left`);
  ok('no face of the streets is inside out', faces > 100000 && wrong === 0, `${faces} faces, ${wrong} wrong`);
  const near = ([x, z]) => { for (const dx of [-0.05, 0, 0.05]) for (const dz of [-0.05, 0, 0.05]) if (ends.has(key(x + dx, z + dz))) return true; return false; }, met = corners.filter(near).length;
  { const med = q => q.w.slice().sort((a, b) => a - b)[q.w.length >> 1], seg = (x, z, [a, b, c, d]) => { const l = (c - a) ** 2 + (d - b) ** 2 || 1, u = Math.max(0, Math.min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / l)); return Math.hypot(x - a - (c - a) * u, z - b - (d - b) * u); }, inBed = ([x, z]) => beds.some(P => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [xi, zi] = P[i], [xj, zj] = P[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / (zj - zi) + xi) c = !c; } return c; }),
      inMedian = figs.filter(([x, z]) => mulch.some(s => seg(x, z, s) < 1.0) || inBed([x, z])).length;
    ok('a walk is as wide as its street has it: 6 ft at the kerb by the city\'s rule, the big roads\' wider, and what the photographs show where they show it',
      WALKS.every(q => q.w.length >= 2 && Math.abs(med(q) - q.want) < 0.12), WALKS.map(q => `${q.name} ${q.w.length ? med(q).toFixed(2) : '—'} m (${q.want}; ${q.w.length} points)`).join(' · '));
    { // (round 9, sides) the cross-section's kit, where a row lays it (frontage_seen.json `walks` with a strip): a grass strip of the row's width;
      // an apron wherever a drive crosses the walk; nothing standing on an apron, on a corner's ramp pad (1 m), or on the walk behind a strip leaving < 1.2 m.
      // Within the rows' boxes these must be 0; over the whole map the same counts are shown (main 985d82ca: 218 drives with no apron — service ways that cross a walk at a corner or along it —, 8 things on an apron, 3 by a pad)
      const SEENJ = JSON.parse(fs.readFileSync(new URL('./data/frontage_seen.json', import.meta.url))), rows = (SEENJ.walks || []).filter(q => q.strip);
      const inBox = ([x, z], b) => !b || ((b[0] == null || x >= b[0]) && (b[1] == null || x <= b[1]) && (b[2] == null || z >= b[2]) && (b[3] == null || z <= b[3])), inRows = p => rows.some(q => inBox(p, q.box));
      const faces = q => { const nx = q[3][0] - q[0][0], nz = q[3][1] - q[0][1], l = Math.hypot(nx, nz) || 1; return nx / l > 0.7 ? 'e' : nx / l < -0.7 ? 'w' : nz / l > 0.7 ? 's' : 'n'; };
      const per = rows.map(q => { const g = KIT.grass.filter(g => inBox([(g[0][0] + g[2][0]) / 2, (g[0][1] + g[2][1]) / 2], q.box) && (!q.side || faces(g) === q.side)); const m = g.reduce((s, g) => s + Math.hypot(g[1][0] - g[0][0], g[1][1] - g[0][1]), 0), w = g.map(g => Math.hypot(g[3][0] - g[0][0], g[3][1] - g[0][1])).sort((a, b) => a - b)[g.length >> 1];
        return { q, m, w }; });
      ok('a grass strip lies between kerb and walk wherever a row says one, as wide as the row says', per.every(e => e.m >= 20 && Math.abs(e.w - e.q.strip) < 0.12), per.map(e => `${e.q.street} ${e.q.side || 'both'} ${e.m.toFixed(0)} m, ${e.w ? e.w.toFixed(2) : '—'} (${e.q.strip})`).join(' · ') || 'no row');
      const inQ = ([x, z], q) => { let c = false; for (let i = 0, j = 3; i < 4; j = i++) { const [xi, zi] = q[i], [xj, zj] = q[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / ((zj - zi) || 1e-9) + xi) c = !c; } return c; };
      const grid = new Map(), cell = 10, put = (q, kind) => { const xs = q.map(p => p[0]), zs = q.map(p => p[1]); for (let gx = Math.floor(Math.min(...xs) / cell); gx <= Math.floor(Math.max(...xs) / cell); gx++) for (let gz = Math.floor(Math.min(...zs) / cell); gz <= Math.floor(Math.max(...zs) / cell); gz++) { const k = gx + ':' + gz; (grid.get(k) || grid.set(k, []).get(k)).push([q, kind]); } };
      for (const q of KIT.walk) put(q, 'w'); for (const q of KIT.apron) put(q, 'a'); for (const q of KIT.grass) put(q, 'g');
      const at = (p, kind) => (grid.get(Math.floor(p[0] / cell) + ':' + Math.floor(p[1] / cell)) || []).filter(([q, k]) => k === kind && inQ(p, q)).map(([q]) => q);
      let noApron = 0, noApronIn = 0; const seen2 = new Set();
      for (const P of KIT.ribbons) for (let i = 0; i + 1 < P.length; i++) { const L = Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]), n = Math.max(1, Math.ceil(L / 0.5));
        for (let s = 0; s <= n; s++) { const p = [P[i][0] + (P[i + 1][0] - P[i][0]) * s / n, P[i][1] + (P[i + 1][1] - P[i][1]) * s / n]; if (!at(p, 'w').length) continue;
          const key = Math.round(p[0]) + ':' + Math.round(p[1]); if (seen2.has(key)) continue; seen2.add(key);
          let ap = false; for (const dx of [-1, 0, 1]) for (const dz of [-1, 0, 1]) if (at([p[0] + dx, p[1] + dz], 'a').length) ap = true;
          if (!ap) { noApron++; if (inRows(p)) noApronIn++; } } }
      const R = { 0: 0.2, 1: 0.25, 2: 0.08, 4: 0.03 }; let onApron = 0, onApronIn = 0, byPad = 0, byPadIn = 0, behind = 0;
      for (const [k, x, z] of KIT.things) { const r = R[k], ring = [[x, z], [x + r, z], [x - r, z], [x, z + r], [x, z - r]];
        if (ring.some(p => at(p, 'a').length)) { onApron++; if (inRows([x, z])) onApronIn++; }
        if (KIT.pads.some(([px, pz]) => Math.hypot(px - x, pz - z) < 1 + r)) { byPad++; if (inRows([x, z])) byPadIn++; }
        if (!at([x, z], 'g').length) { const w = at([x, z], 'w')[0]; if (w && (grid.get(Math.floor(x / cell) + ':' + Math.floor(z / cell)) || []).some(([q, kk]) => kk === 'g' && Math.min(...q.map(p => Math.hypot(p[0] - x, p[1] - z))) < 4)) {   // on the walk behind a strip: the room left beside it, before it or behind it, whichever is more
          const bx = (w[2][0] + w[3][0]) / 2, bz = (w[2][1] + w[3][1]) / 2, ax = (w[0][0] + w[1][0]) / 2, az = (w[0][1] + w[1][1]) / 2, l = Math.hypot(bx - ax, bz - az) || 1, o = ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / l;
          if (Math.max(o, l - o) - r < 1.2) behind++; } } }
      ok('where a row lays a strip: an apron wherever a drive crosses the walk', noApronIn === 0, `${noApronIn} in the rows' stretches; over the map ${noApron}`);
      ok('where a row lays a strip: no tree, palm, light or sign post on a drive\'s apron or by a corner\'s ramp pad, none on the walk behind a strip leaving less than 1.2 m', onApronIn === 0 && byPadIn === 0 && behind === 0,
        `on an apron ${onApronIn} (map ${onApron}), by a pad ${byPadIn} (map ${byPad}), on the walk behind a strip ${behind}`);
    }
    { // (run 4, sides) the SEEN rows stand where they say (frontage_seen.json `trees`, street_trees `at`, `poles`, `things`, `closes`): each tree or palm,
      // pole and small thing within 1.5 m of its row's point (2.5 m for a strip tree: it is taken to the strip's middle) and of its kind; none on a drive's apron;
      // each closing laid along at least half its row's length (it is open at aprons and crossings)
      const SJ = JSON.parse(fs.readFileSync(new URL('./data/frontage_seen.json', import.meta.url))), TK = { fig: 0, round: 1, gum: 2, upright: 3, cypress: 4, flowering: 5, pine: 6, umbrella: 7, lollipop: 8, glossy: 9, weeping: 10, pollard: 11, shrub: 12 }, PK = { palm: 0, 'fan palm': 0, 'queen palm': 1 };
      const want = [...(SJ.trees || []).map(q => [q.kind, q.at, 1.5]), ...(SJ.street_trees || []).flatMap(r => (r.at || []).filter(e => e && e.at).map(e => [e.kind || r.kind, e.at, 2.5]))];
      const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]), inQ2 = ([x, z], q) => { let c = false; for (let i = 0, j = 3; i < 4; j = i++) { const [xi, zi] = q[i], [xj, zj] = q[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / ((zj - zi) || 1e-9) + xi) c = !c; } return c; };
      const trees = want.filter(([k, at, r]) => SEEN4.p.some(([ty, x, z, kk]) => (k in PK ? ty === 1 && kk === PK[k] : ty === 0 && kk === TK[k]) && dist([x, z], at) <= r)).length;
      const poles = (SJ.poles || []).filter(q => SEEN4.pw.some(([k, x, z]) => dist([x, z], q.at) <= 1.5)).length, SKK = { 'parking sign': 0, 'speed limit': 1, hydrant: 2, cabinet: 3, mailbox: 4, 'name board': 5, pedestal: 6, 'pole sign': 7, pier: 9, monument: 10, 'kerb inlet': 11, 'wall text': 14, disc: 15, cover: 16, bollard: 17, 'name post': 18, 'warning sign': 19, arbor: 20, dormer: 21 };
      const things = (SJ.things || []).filter(q => (q.kind === 'street light' ? SEEN4.l : SEEN4.sk).some(([k, x, z]) => (q.kind === 'street light' || k === SKK[q.kind]) && dist([x, z], q.at) <= 1.5)).length;
      const rowPts = [...(SJ.poles || []), ...(SJ.things || [])].map(q => q.at), ofRow = ([, x, z]) => rowPts.some(at => dist([x, z], at) <= 1.5);   // (the rows' own: the map's poles are the map audit's)
      const onApron = [...SEEN4.pw, ...SEEN4.sk].filter(ofRow).filter(([, x, z]) => KIT.apron.some(q => inQ2([x, z], q))).length;
      const CK = { 'block wall': 0, 'chain link': 1, 'steel pickets': 2, 'board fence': 3, hedge: 4, 'ivy wall': 5, 'white pickets': 6, 'stucco wall': 7, 'split-face wall': 8, 'breeze block': 9, 'cable rail': 10, 'screened chain link': 11 }, SD = { n: [0, -1], s: [0, 1], e: [1, 0], w: [-1, 0] };
      const closes = (SJ.closes || []).filter(q => !q.line && !q.lines).map(q => { const L = dist(q.from, q.to), ux = (q.to[0] - q.from[0]) / L, uz = (q.to[1] - q.from[1]) / L, [nx, nz] = SD[q.side]; let m = 0; for (const [k, ax, az, bx, bz] of SEEN4.bl) { if (k !== CK[q.kind]) continue; const t0 = ((ax - q.from[0]) * ux + (az - q.from[1]) * uz), t1 = ((bx - q.from[0]) * ux + (bz - q.from[1]) * uz), o0 = (ax - q.from[0]) * nx + (az - q.from[1]) * nz; if (o0 > 0 && o0 < 25 && Math.min(t0, t1) > -1 && Math.max(t0, t1) < L + 1) m += Math.abs(t1 - t0); } return [q, m, L]; });
      const short = closes.filter(([q, m, L]) => m < 0.5 * L);
      // (run 5; 28/12) a closing at given points — a gate, a return, a wall or a hedge measured in a picture — along its own line, every half metre: a piece of its kind within 0.6 m
      // (`behind`: it stands behind the walk as the world has it, within the 4 m frontage.py looks for one)
      const own = (SJ.closes || []).filter(q => q.line || q.lines), segD2 = ([x, z], ax, az, bx, bz) => { const l2 = (bx - ax) ** 2 + (bz - az) ** 2 || 1e-9, t = Math.max(0, Math.min(1, ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / l2)); return Math.hypot(ax + (bx - ax) * t - x, az + (bz - az) * t - z); };
      for (const q of own) {
        const Ls = q.lines || [q.line], far = q.behind ? 4 : 0.6, P = Ls.flat(), x0 = Math.min(...P.map(p => p[0])) - 9, x1 = Math.max(...P.map(p => p[0])) + 9, z0 = Math.min(...P.map(p => p[1])) - 9, z1 = Math.max(...P.map(p => p[1])) + 9;
        const near = SEEN4.bl.filter(([k, ax, az]) => k === CK[q.kind] && ax > x0 && ax < x1 && az > z0 && az < z1); let all = 0, on = 0;
        for (const L of Ls) for (let i = 0; i + 1 < L.length; i++) { const n = Math.max(1, Math.round(dist(L[i], L[i + 1]) / 0.5)); for (let u = 0; u < n; u++) { const f = (u + 0.5) / n, p = [L[i][0] + (L[i + 1][0] - L[i][0]) * f, L[i][1] + (L[i + 1][1] - L[i][1]) * f]; all++; if (near.some(([, ax, az, bx, bz]) => segD2(p, ax, az, bx, bz) <= far)) on++; } }
        if (on < 0.5 * all) short.push([q, on / 2, all / 2]);
      }
      ok('the SEEN rows stand where they say: every tree and palm, pole and small thing of a row within 1.5 m of its point (a strip tree 2.5 m) and of its kind, none on an apron; every closing laid along half its row or more',
        trees === want.length && poles === (SJ.poles || []).length && things === (SJ.things || []).length && onApron === 0 && short.length === 0,
        `trees and palms ${trees} of ${want.length}, poles ${poles} of ${(SJ.poles || []).length}, small things ${things} of ${(SJ.things || []).length}, on an apron ${onApron}, closings short ${short.length} of ${closes.length + own.length}${short.length ? ' (' + short.slice(0, 4).map(([q, m, L]) => `${q.kind} from (${(q.from || (q.lines || [q.line])[0][0]).join(', ')}): ${m.toFixed(1)} of ${L.toFixed(1)} m`).join('; ') + ')' : ''}`);
    }
    { // (run 6, sides) no SEEN tree, palm, pole or small thing stands INSIDE a building: each row's own as the tiles stand it (the nearest of its kind
      // within 2.5 m of its point; the row's point where none is) tested against every building's outline — the tiles' (`b`) and the hand-built places'
      // (amie.json building.outer, anza.json house.outline)
      const SJ = JSON.parse(fs.readFileSync(new URL('./data/frontage_seen.json', import.meta.url))), AM = JSON.parse(fs.readFileSync(new URL('./amie.json', import.meta.url))), AZ6 = JSON.parse(fs.readFileSync(new URL('./anza.json', import.meta.url)));
      const outl = [...SEEN4.b, AM.building.outer, AZ6.house.outline].map(P => ({ P, x0: Math.min(...P.map(p => p[0])), x1: Math.max(...P.map(p => p[0])), z0: Math.min(...P.map(p => p[1])), z1: Math.max(...P.map(p => p[1])) }));
      const inPoly = ([x, z], P) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [xi, zi] = P[i], [xj, zj] = P[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / ((zj - zi) || 1e-9) + xi) c = !c; } return c; };
      const inside = p => outl.some(o => p[0] > o.x0 && p[0] < o.x1 && p[1] > o.z0 && p[1] < o.z1 && inPoly(p, o.P));
      const stood = (at, pool) => { let best = null, d0 = 2.5; for (const q of pool) { const d = Math.hypot(q[1] - at[0], q[2] - at[1]); if (d <= d0) { d0 = d; best = [q[1], q[2]]; } } return best || at; };
      const rows6 = [...(SJ.trees || []).map(q => ['tree', q.at, SEEN4.p]), ...(SJ.street_trees || []).flatMap(r => (r.at || []).filter(e => e && e.at).map(e => ['strip tree', e.at, SEEN4.p])),
        ...(SJ.poles || []).map(q => ['pole', q.at, SEEN4.pw]), ...(SJ.things || []).map(q => [q.kind, q.at, q.kind === 'street light' ? SEEN4.l : SEEN4.sk])];
      const caught = rows6.map(([k, at, pool]) => [k, at, stood(at, pool)]).filter(([, , p]) => inside(p));
      ok('no SEEN tree, palm, pole or small thing stands inside a building\'s outline (the tiles\' buildings and the hand-built places\')', caught.length === 0,
        `${caught.length} of ${rows6.length} rows inside one${caught.length ? ' (' + caught.slice(0, 6).map(([k, at, p]) => `${k} at (${at[0]}, ${at[1]}) stands (${p[0].toFixed(1)}, ${p[1].toFixed(1)})`).join('; ') + ')' : ''}; ${outl.length} outlines`);
    }
    { // (run 6, sides) where a street_trees row says `none` (seen, no tree there), the street's own rule stands no tree in its box
      const SJ = JSON.parse(fs.readFileSync(new URL('./data/frontage_seen.json', import.meta.url))), none = (SJ.street_trees || []).filter(r => r.none && r.box);
      const inB = (x, z, b) => x >= b[0] && x <= b[1] && z >= b[2] && z <= b[3], left = none.map(r => SEEN4.p.filter(([ty, x, z]) => ty <= 1 && inB(x, z, r.box)).length);
      // (B2) … and where it says `rows` (the trees seen there have rows of their own), every tree in its box is one of those rows'
      const PL = JSON.parse(fs.readFileSync(new URL('./data/planted.json', import.meta.url))).rows, mine = [...(SJ.trees || []).map(q => q.at), ...(SJ.street_trees || []).flatMap(r => (r.at || []).filter(e => e && e.at).map(e => e.at)), ...PL.flatMap(r => [...(r.palms || []), ...(r.trees || [])])] /* (w41: … or of data/planted.json, seen one by one in his own pictures) */, byRows = (SJ.street_trees || []).filter(r => r.rows && r.box),
        extra = byRows.flatMap(r => SEEN4.p.filter(([ty, x, z]) => ty <= 1 && inB(x, z, r.box) && !mine.some(at => Math.hypot(at[0] - x, at[1] - z) <= 2.5)).map(([, x, z]) => `${r.street} (${x.toFixed(0)}, ${z.toFixed(0)})`));
      ok('where a row says the trees seen have rows of their own, no other tree stands', byRows.length >= 8 && extra.length === 0, `${byRows.length} stretches; other trees: ${extra.slice(0, 8).join(', ') || 'none'}`);
      ok('where a row says no street tree was seen, none stands', left.every(n => n === 0), none.map((r, i) => `${r.street} ${r.side} x ${r.box[0]}…${r.box[1]}: ${left[i]}`).join(' · ') || 'no such row');
    }
    { // (B1) every way between two of his places can be driven; and where a street splits into a pair of roadways (or a pair joins again) the car goes straight on:
      // over 50 m either side of the split its heading turns back and forth by no more than 30° beyond what the street itself turns (before the rule: 309° at
      // W Imperial Hwy, 57° at La Cienega Blvd; the most now is Prairie Ave's own S-bend, 24°)
      const IX1 = JSON.parse(fs.readFileSync(new URL('./world/index.json', import.meta.url))), RL = JSON.parse(fs.readFileSync(new URL('./world/routes.json', import.meta.url))), SP = (IX1.route_lines || {}).splits || [];
      ok('no way between two of his places is held back', (IX1.held || []).length === 0 && RL.length > 0, `${RL.length} offered, ${(IX1.held || []).length} held${(IX1.held || []).map(h => ' · ' + h.id).join('')}`);
      let worst = [0, ''], n = 0;
      for (const q of RL) {
        const r = JSON.parse(fs.readFileSync(new URL(`./world/routes/${q.id}.json`, import.meta.url))), N = r.pts.length >> 1;
        for (const [x, z] of SP) {
          let j = 0, d = 1e9; for (let i = 0; i < N; i++) { const e = Math.hypot(r.pts[2 * i] / 1000 - x, r.pts[2 * i + 1] / 1000 - z); if (e < d) { d = e; j = i; } }
          if (d > 14) continue;
          const a = Math.max(0, j - 100), b = Math.min(N - 1, j + 100); let tv = 0, last = r.hd[a], end = r.hd[a]; for (let i = a + 4; i <= b; i += 4) { tv += Math.abs(r.hd[i] - last); last = end = r.hd[i]; }
          const net = Math.abs(end - r.hd[a]) / 1e5 * 180 / Math.PI, sw = tv / 1e5 * 180 / Math.PI - net; if (net > 30) continue;      // (a turn at the crossing: its own checks)
          n++; if (sw > worst[0]) worst = [sw, `${q.id} at (${x}, ${z})`];
        }
      }
      ok('where a street splits into two roadways, or they join again, the car goes straight on: it does not swing out and back', SP.length >= 10 && n > 20 && worst[0] <= 30, `${SP.length} splits, passed ${n} times; the most ${worst[0].toFixed(1)}° (${worst[1]})`);
    }
    { // (B1) no two of his ways run against each other in one lane: where two routes pass in opposite directions on one level, the cars' middles are 2 m apart or more
      // (away from their turns, 45 m either side, and from their ends, 60 m). Before: 0.7 m at Inglewood Ave and Ripley Ave; 0.6 m at E Maple Ave while a middle lane was taken for a turn bay
      const G = new Map(), all = [];
      for (const q of JSON.parse(fs.readFileSync(new URL('./world/routes.json', import.meta.url)))) {
        const r = JSON.parse(fs.readFileSync(new URL(`./world/routes/${q.id}.json`, import.meta.url))), N = r.pts.length >> 1, X = i => r.pts[2 * i] / 1000, Z = i => r.pts[2 * i + 1] / 1000, S = [0], H = [];
        for (let i = 1; i < N; i++) { S.push(S[i - 1] + Math.hypot(X(i) - X(i - 1), Z(i) - Z(i - 1))); H.push(Math.atan2(Z(i) - Z(i - 1), X(i) - X(i - 1))); }
        const bend = (a, b) => { const d = Math.abs(H[a] - H[b]) % (2 * Math.PI); return d > Math.PI ? 2 * Math.PI - d : d; };
        for (let i = 0, lo = 0, hi = 0; i < N - 1; i += 2) {
          while (S[i] - S[lo] > 45) lo++; while (hi < N - 2 && S[hi] - S[i] < 45) hi++;
          if (S[i] < 60 || S[N - 1] - S[i] < 60 || bend(i, lo) > .5 || bend(i, hi) > .5) continue;
          const p = [X(i), Z(i), Math.cos(H[i]), Math.sin(H[i]), q.id, (r.y ? r.y[i] : 0) / 1000], k = `${Math.floor(p[0] / 6)},${Math.floor(p[1] / 6)}`; all.push(p); if (!G.has(k)) G.set(k, []); G.get(k).push(p);
        }
      }
      let least = [1e9, ''], met = 0;
      for (const [x, z, ux, uz, id, y] of all) for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) for (const q of G.get(`${Math.floor(x / 6) + a},${Math.floor(z / 6) + b}`) || []) {
        if (id >= q[4] || ux * q[2] + uz * q[3] > -.95 || Math.abs(y - q[5]) > 2 || Math.abs((q[0] - x) * ux + (q[1] - z) * uz) > 1.5) continue;
        met++; const d = Math.abs((q[1] - z) * ux - (q[0] - x) * uz); if (d < least[0]) least = [d, `${id} and ${q[4]} at (${Math.round(x)}, ${Math.round(z)})`];
      }
      ok('no two of his ways run against each other in one lane: passing in opposite directions the cars\' middles are 2 m apart or more', met > 1000 && least[0] >= 2, `${met} meetings; the least ${least[0].toFixed(2)} m (${least[1]})`);
    }
    { // (B2) A BUILDING OF THE HOTEL PLACE'S BOX IS DRAWN ONCE: that place builds its own as plain blocks, but one with a row of what was SEEN is the tiles', and
      // the place leaves out the ids the bake lists (streets.js HELD). So: each id listed has its outline in the tiles, no other of that place's buildings has, and each listed one has a row
      const OSM = await import('../esa-el-segundo-2015/osm.js'), HELD = (await import('../esa-el-segundo-2015/streets.js')).HELD || [], ROWS = JSON.parse(fs.readFileSync(new URL('./data/frontage_seen.json', import.meta.url))).buildings;
      const mids = []; for (const f of fs.readdirSync(new URL('./world/tiles/', import.meta.url))) { const [ti, tj] = f.replace('.json', '').split('_').map(Number); if (ti < -1 || ti > 1 || tj < -1 || tj > 0) continue;
        for (const b of JSON.parse(fs.readFileSync(new URL('./world/tiles/' + f, import.meta.url))).b || []) { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (let i = 2; i + 1 < b.length; i += 2) { const x = ti * 500 + b[i] / 10, z = tj * 500 + b[i + 1] / 10; x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); } mids.push([x0, x1, z0, z1]); } }
      const inTiles = o => { const X = o.filter((v, i) => !(i % 2)), Z = o.filter((v, i) => i % 2), q = [Math.min(...X), Math.max(...X), Math.min(...Z), Math.max(...Z)]; return mids.some(m => m.every((v, i) => Math.abs(v - q[i]) < 0.8)); };
      const twice = OSM.BUILDINGS.filter(([id, , , , o]) => !HELD.includes(id) && inTiles(o)).map(b => b[0]), gone = OSM.BUILDINGS.filter(([id, , , , o]) => HELD.includes(id) && !inTiles(o)).map(b => b[0]), bare = HELD.filter(id => !ROWS[id]);
      ok('the hotel place\'s streets: a building SEEN from the street is drawn once, by the tiles, from its row; the others once, by that place', HELD.length >= 10 && !twice.length && !gone.length && !bare.length, `${HELD.length} of ${OSM.BUILDINGS.length} the tiles'; twice: ${twice.join(', ') || 'none'}; in neither: ${gone.join(', ') || 'none'}; without a row: ${bare.join(', ') || 'none'}`);
    }
    { // (B0c) THE CENSUS (tools/census.mjs): what the committed world holds, counted from its tiles, against the last accepted world's (data/census-base.json):
      // whatever fell has its cause and its source written (data/census-falls.json), down to the figure it fell to — or this fails. So nothing he had is lost without a word
      const CN = await import('../../tools/census.mjs'), now = CN.census(decodeURIComponent(new URL('./world', import.meta.url).pathname)), kept = CN.read(CN.FILES.census), base = CN.read(CN.FILES.base), notes = CN.read(CN.FILES.falls).falls;
      const off = ['tiles', 'streets', 'cells'].flatMap(g => [...new Set([...Object.keys(now[g]), ...Object.keys(kept[g])])].filter(k => JSON.stringify(now[g][k]) !== JSON.stringify(kept[g][k])).map(k => `${g} ${k}`));
      ok('census: data/census.json is the count of the tiles as they are', off.length === 0 && JSON.stringify(now.fronts) === JSON.stringify(kept.fronts), `${Object.keys(now.tiles).length} tiles, ${Object.keys(now.streets).length} streets by tile, ${Object.keys(now.cells).length} cells of the walk zone${off.length ? '; differ: ' + off.slice(0, 5).join(', ') : ''}`);
      const F = CN.falls(base, now), J = CN.judge(F, notes, now);
      ok('census: whatever fell since the last accepted world has its cause and source written (data/census-falls.json)', J.bare.length === 0, `${F.length} falls, ${J.noted.length} with a cause${J.bare.length ? '; WITHOUT: ' + J.bare.slice(0, 8).map(f => `${f.grain} ${f.at} · ${f.kind} ${f.was} → ${f.now}`).join(' · ') : ''}`);
      const RC = CN.read(decodeURIComponent(new URL('./data/road_class.json', import.meta.url).pathname)).rows, RA = CN.read(decodeURIComponent(new URL('./world/index.json', import.meta.url).pathname)).road_class || {};
      ok('the roads whose class a row holds (data/road_class.json) were laid by it: each found in the map as the row says', RC.length > 0 && RC.every(q => q.src && (RA.held || []).includes(q.way)) && !(RA['out of date'] || []).length && !(RA['not in the map'] || []).length, `${(RA.held || []).length} of ${RC.length} rows`);
    }
    { // (run 6, sides) the page reads the rows file through the bake's projection (frontage.py walks_projection → data/frontage_walks.json): the two agree
      // key for key, and the built page does not carry the rows file — its own note is not in dist/places/south-bay.html, and no module of the engine or of
      // this place imports data/frontage_seen.json
      const SJ = JSON.parse(fs.readFileSync(new URL('./data/frontage_seen.json', import.meta.url))), PJ = JSON.parse(fs.readFileSync(new URL('./data/frontage_walks.json', import.meta.url)));
      const want = (SJ.walks || []).map(q => Object.fromEntries(Object.entries(q).filter(([k]) => k !== 'src' && !k.endsWith('note'))));
      const same = (a, b) => JSON.stringify(a) === JSON.stringify(b), bad = want.map((q, i) => same(q, (PJ.walks || [])[i]) ? null : i).filter(i => i !== null);
      ok('the page\'s walks (data/frontage_walks.json) are the rows file\'s walks without their notes, key for key', (PJ.walks || []).length === want.length && bad.length === 0, `${(PJ.walks || []).length} of ${want.length} rows${bad.length ? '; differ: ' + bad.slice(0, 5).join(', ') : ''}`);
      const html = new URL('../../dist/places/south-bay.html', import.meta.url), page = fs.existsSync(html) ? fs.readFileSync(html, 'utf8') : '';
      const probe = String(SJ.note || '').slice(0, 120), mods = [];
      const scan = d => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const f = new URL(e.name + (e.isDirectory() ? '/' : ''), d); if (e.isDirectory()) scan(f); else if (/\.(m?js)$/.test(e.name) && /import[^;]*['"][^'"]*data\/frontage_seen\.json['"]/.test(fs.readFileSync(f, 'utf8'))) mods.push(f.pathname.split('/sonic-hub-world/')[1]); } };
      scan(new URL('../../engine/', import.meta.url));
      for (const e of fs.readdirSync(new URL('./', import.meta.url))) if (/\.js$/.test(e) && /import[^;]*['"][^'"]*data\/frontage_seen\.json['"]/.test(fs.readFileSync(new URL('./' + e, import.meta.url), 'utf8'))) mods.push('places/south-bay/' + e);
      ok('the built page does not carry the rows file: its note is not in dist/places/south-bay.html, and no module under engine/ or places/south-bay/*.js imports data/frontage_seen.json',
        page.length > 0 && probe.length > 40 && !page.includes(probe) && mods.length === 0, `page ${page.length ? (page.length / 1e6).toFixed(2) + ' MB' : 'NOT BUILT'}, the rows file's note ${page.includes(probe) ? 'IN it' : 'not in it'}; modules importing it: ${mods.length ? mods.join(', ') : 'none'}`);
    }
    ok('a walk is scored across its own line, also on a street that runs aslant on the map', aslant.n >= 12 && aslant.across >= 0.95 * aslant.n, `${aslant.across} of ${aslant.n} faces of Continental's walks have a joint running straight across`);
    ok('Continental\'s figs stand in its median, in a bed of mulch (his photographs of 2015)', (mulch.length > 20 || beds.length > 0) && inMedian >= 15, `${inMedian} figs down the median's ${mulch.length} points and in ${beds.length} beds of it cut where it met a roadway`); }
  { const width = q => { const a = q.k.filter(v => v < 0), b = q.k.filter(v => v > 0); return a.length && b.length ? b.reduce((s, v) => s + v, 0) / b.length - a.reduce((s, v) => s + v, 0) / a.length : NaN; };
    ok('round home the streets are as wide as the satellite picture has them, kerb to kerb (Emerald wider by the church\'s lawn and wider still towards Earl)', WIDE.every(q => Math.abs(width(q) - q.want) < 0.35),
      WIDE.map(q => `${q.name} ${width(q).toFixed(2)} m (${q.want})`).join(' · ')); }
  /* the alley behind 20606 Anza (anza.json): walled on its east, the buildings' backs on its west; the car stands in his stall */
  { const AZ = JSON.parse(fs.readFileSync(new URL('./anza.json', import.meta.url))), al = AZ.alley, xAt = (line, z) => { for (let i = 0; i + 1 < line.length; i++) { const [ax, az] = line[i], [bx, bz] = line[i + 1]; if ((z - az) * (z - bz) <= 0 && az !== bz) return ax + (bx - ax) * (z - az) / (bz - az); } return NaN; };
    const ra = routes.find(r => r.id === 'att-anza-1a'), east = [], west = [];
    for (let i = 0; i < ra.pts.length; i += 2) { const x = ra.pts[i] / 1000, z = ra.pts[i + 1] / 1000; if (x > 3105 && x < 3120 && z > 8632 && z < 8836) { east.push(xAt(al.wall, z) - x); west.push(x - xAt(al.west, z)); } }
    ok('home: the alley is walled on its east and the buildings\' backs close it on its west — under 9 m between them — and the car passes with a metre clear of either', east.length > 50 && east.every((d, i) => d > 1.91 && west[i] > 1.91 && d + west[i] < 9.0),
      `${east.length} points of the way in: the wall ${Math.min(...east).toFixed(1)}–${Math.max(...east).toFixed(1)} m to the east of the car's middle, the buildings ${Math.min(...west).toFixed(1)}–${Math.max(...west).toFixed(1)} m to the west, ${Math.min(...east.map((d, i) => d + west[i])).toFixed(1)}–${Math.max(...east.map((d, i) => d + west[i])).toFixed(1)} m between them`);
    // his space is inside the way in with the bins (his words, 29/11/2026): the drive ends on the alley at that way in, and the
    // car stands under the south wing behind it — its stall, the slab he stands on and the way in are the plan's (anza.json: house, home)
    const HS = AZ.house, cp = HS.carports[AZ.home.carport], e0 = HS.outline[cp.edge], e1 = HS.outline[(cp.edge + 1) % HS.outline.length], EL = Math.hypot(e1[0] - e0[0], e1[1] - e0[1]), eu = [(e1[0] - e0[0]) / EL, (e1[1] - e0[1]) / EL], en = [eu[1], -eu[0]];
    const sw = EL / cp.stalls, s0 = (AZ.home.stall + 0.5) * sw, mid = [e0[0] + eu[0] * s0 - en[0] * 2.9, e0[1] + eu[1] * s0 - en[1] * 2.9], P = ra.park, end = [ra.pts[ra.pts.length - 2] / 1000, ra.pts[ra.pts.length - 1] / 1000];
    const inside = (poly, [x, z]) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const [xi, zi] = poly[i], [xj, zj] = poly[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / (zj - zi) + xi) c = !c; } return c; };
    ok('home: the drive ends on the alley at the way in with the bins; the car stands nose in under the south wing behind it, in a stall, clear of the posts either side, and he on the slab before it',
      Math.hypot(end[0] - AZ.home.gate[0], end[1] - AZ.home.gate[1]) < 3.0 && Math.hypot(P.x - mid[0], P.z - mid[1]) < 0.05 && Math.abs(Math.cos(P.a) + en[0]) < 0.01 && Math.abs(Math.sin(P.a) + en[1]) < 0.01 && sw / 2 - 0.08 - 0.91 > 0.3 && inside(HS.slab, P.eye),
      `the drive's end ${Math.hypot(end[0] - AZ.home.gate[0], end[1] - AZ.home.gate[1]).toFixed(2)} m from the way in; the car ${Math.hypot(P.x - mid[0], P.z - mid[1]).toFixed(2)} m off its stall's middle (stall ${AZ.home.stall + 1} of ${cp.stalls} from the alley: GUESSED), the posts ${(sw / 2 - 0.08 - 0.91).toFixed(2)} m from its sides; he ${inside(HS.slab, P.eye) ? 'on' : 'OFF'} the slab`);
    const rc = routes.find(r => r.id === 'att-anza-1c'), near = [...AZ.park.row, ...AZ.park.trees.map(t => t.slice(1))].filter(([x, z]) => Math.hypot(x - rc.park.x, z - rc.park.z) < 15).length;
    // (w25: the row has the five pepper trees of Street View 12/2020 and 7/2022, 8 to 18 m apart; the rule asked for four within 15 m of the car, written when the row was guessed at six, every 7 m)
    const over = AZ.park.row.filter(([x, z, h, r]) => Math.hypot(x - rc.park.x, z - rc.park.z) < r + 2.4).length;
    ok('home: at Emerald the car stands under the trees along the church\'s lawn: a crown of the row over it, and more of them within 15 m', over >= 1 && near >= 3, `${over} over it, ${near} trees within 15 m of it`); }
  ok('the kerbs close up: a round corner begins where a walk\'s kerb ends', corners.length > 800 && met >= 0.97 * corners.length, `${met} of ${corners.length} corner ends meet a kerb's end (the others: a side with no kerb of its own)`);
  // no parked car stands in the car's way: none with its middle within 2.2 m of the path's (a car and a half's width)
  // where the path is on the ground (on a bridge it passes over the streets' parked cars, not by them)
  let nearest = 99, where = '';
  for (const r of routes) for (let i = 0; i < r.pts.length; i += 4) {
    if (r.y && r.y[i >> 1] > 1000) continue;
    const x = r.pts[i] / 1000, z = r.pts[i + 1] / 1000;
    for (let gx = -1; gx <= 1; gx++) for (let gz = -1; gz <= 1; gz++) for (const [px, pz] of parked.get((Math.floor(x / 20) + gx) + ':' + (Math.floor(z / 20) + gz)) || []) { const d = Math.hypot(px - x, pz - z); if (d < nearest) { nearest = d; where = `${r.id} at ${Math.round(i / 4)} m`; } }
  }
  ok('no parked car stands in the car\'s way', nearest >= 2.2, `the nearest one's middle is ${nearest.toFixed(2)} m from the path's (${where}); ${index.counts ? index.counts['cars at the kerb'] : '?'} cars parked along kerbs`);
  // the line the car follows keeps to the streets' pavement (the baker measures it: each street's half width from its
  // middle line, by the map, of the streets it goes along and those joining them at their ends): 1 m outside at most
  ok('the car\'s line keeps to the pavement of the streets it goes along', routes.every(r => r.outside && r.outside[0] <= 1.0),
    routes.map(r => `${r.id} ${r.outside ? `${r.outside[0].toFixed(2)} m (at ${Math.round(r.outside[1])} m)` : '—'}`).join(' · '));
  const homeEnds = ['a', 'b', 'c'].map(e => [e, routes.find(r => r.id === `att-anza-1${e}`), routes.find(r => r.id === `att-anza-2${e}`)]);
  ok('either way home ends at the same three places to park', homeEnds.every(([, a, b]) => a && b && a.park && JSON.stringify(a.park) === JSON.stringify(b.park)),
    homeEnds.map(([e, a, b]) => `${e}: ${a && a.park ? `${a.park.x.toFixed(1)}, ${a.park.z.toFixed(1)}` : '—'} by Inglewood, ${b && b.park ? `${b.park.x.toFixed(1)}, ${b.park.z.toFixed(1)}` : '—'} by Hawthorne`).join(' · '));
  // where his car is put at home no car of the street's stands: none within a car's length and a metre, front or back, in its lane of parking
  let crowd = 99, crowdAt = '';
  for (const r of routes) if (r.park) { const P = r.park, ca = Math.cos(P.a), sa = Math.sin(P.a);
    for (let gx = -1; gx <= 1; gx++) for (let gz = -1; gz <= 1; gz++) for (const [px, pz] of parked.get((Math.floor(P.x / 20) + gx) + ':' + (Math.floor(P.z / 20) + gz)) || []) {
      const al = (px - P.x) * ca + (pz - P.z) * sa, ac = (pz - P.z) * ca - (px - P.x) * sa; if (Math.abs(ac) < 2.4 && Math.abs(al) < crowd) { crowd = Math.abs(al); crowdAt = r.id; } } }
  ok('where his car is put at home the kerb is free for it', crowd >= 5.8, crowd < 99 ? `the nearest car in its lane of parking ${crowd.toFixed(2)} m from its middle (${crowdAt})` : 'no other car in its lane of parking nearby');
  // nothing grows through a deck: no tree, palm or light within 2 m of a deck's edge (where it is up more than half a metre; the baker keeps 2.5 m)
  const seg = (x, z, a, b, c, d) => { const l = (c - a) ** 2 + (d - b) ** 2 || 1, u = Math.max(0, Math.min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / l)); return Math.hypot(x - a - (c - a) * u, z - b - (d - b) * u); };
  const dgrid = new Map(); for (const q of decks) if (q[5] > 0.5) for (let gx = Math.floor((Math.min(q[0], q[2]) - 30) / 50); gx <= Math.floor((Math.max(q[0], q[2]) + 30) / 50); gx++) for (let gz = Math.floor((Math.min(q[1], q[3]) - 30) / 50); gz <= Math.floor((Math.max(q[1], q[3]) + 30) / 50); gz++) (dgrid.get(gx + ':' + gz) || dgrid.set(gx + ':' + gz, []).get(gx + ':' + gz)).push(q);
  const through = growing.filter(([x, z]) => (dgrid.get(Math.floor(x / 50) + ':' + Math.floor(z / 50)) || []).some(q => seg(x, z, q[0], q[1], q[2], q[3]) < ((z - q[1]) * (q[2] - q[0]) - (x - q[0]) * (q[3] - q[1]) > 0 ? q[7] : q[6]) + 2.0));   // (each side of a deck as wide as it is: since w25 its lanes lie where the picture has them, the two are not alike)
  ok('nothing grows through the freeways\' decks: no tree, palm or light within 2 m of a raised deck', decks.length > 1000 && through.length === 0,
    `${decks.length} pieces of deck, ${growing.length} trees, palms and lights${through.length ? '; ' + through.slice(0, 4).map(([x, z, k]) => `${['tree', 'palm', 'light'][k]} at ${x.toFixed(0)}, ${z.toFixed(0)}`).join(', ') : ''}`);
  // the car never goes through a parapet: its path crosses none standing at its own height (within 1.2 m)
  { const wgrid = new Map(); for (const w of walls) for (let gx = Math.floor(Math.min(w[0], w[2]) / 25); gx <= Math.floor(Math.max(w[0], w[2]) / 25); gx++) for (let gz = Math.floor(Math.min(w[1], w[3]) / 25); gz <= Math.floor(Math.max(w[1], w[3]) / 25); gz++) (wgrid.get(gx + ':' + gz) || wgrid.set(gx + ':' + gz, []).get(gx + ':' + gz)).push(w);
    const crosses = [];
    for (const r of routes) {
      const Y = i => r.y ? r.y[i] / 1000 : 0;
      for (let i = 0; i + 2 < r.pts.length; i += 2) {
        const ax = r.pts[i] / 1000, az = r.pts[i + 1] / 1000, bx = r.pts[i + 2] / 1000, bz = r.pts[i + 3] / 1000;
        for (const w of wgrid.get(Math.floor(ax / 25) + ':' + Math.floor(az / 25)) || []) {
          const dx = bx - ax, dz = bz - az, ex = w[2] - w[0], ez = w[3] - w[1], den = dx * ez - dz * ex; if (Math.abs(den) < 1e-9) continue;
          const t = ((w[0] - ax) * ez - (w[1] - az) * ex) / den, u = ((w[0] - ax) * dz - (w[1] - az) * dx) / den;
          if (t < 0 || t > 1 || u < 0 || u > 1) continue;
          const y = Y(i >> 1) + (Y((i >> 1) + 1) - Y(i >> 1)) * t, h = w[4] + (w[5] - w[4]) * u;
          if (Math.abs(y - h) < 1.2) crosses.push(`${r.id} ${(ax).toFixed(0)}, ${(az).toFixed(0)}`);
        }
      }
    }
    ok('the car goes through no parapet: its path crosses none standing where it drives', walls.length > 1000 && crosses.length === 0, `${walls.length} pieces of parapet; ${crosses.length ? crosses.length + ' crossed: ' + [...new Set(crosses)].slice(0, 6).join(' · ') : 'none crossed'}`); }
  // the hotel's way in: its white line is where places/esa-el-segundo-2015 paints it; the car leaves on its east, comes in on its west
  const { LOT } = await import('../esa-el-segundo-2015/plan.js'), half = 0.92, inDrive = r => { const xs = []; for (let i = 0; i < r.pts.length; i += 2) { const x = r.pts[i] / 1000, z = r.pts[i + 1] / 1000; if (z > -67.5 && z < -59 && x > LOT.drive[0] - 3 && x < LOT.drive[1] + 3) xs.push(x); } return xs; };
  const out = inDrive(routes.find(r => r.id === 'esa-att')), back = inDrive(routes.find(r => r.id === 'att-esa'));
  ok('at the hotel\'s way in the car keeps to the right of the line: out by the east lane, in by the west', out.length > 5 && back.length > 5 && Math.min(...out) - half > LOT.driveLine && Math.max(...out) + half < LOT.drive[1] && Math.max(...back) + half < LOT.driveLine && Math.min(...back) - half > LOT.drive[0],
    `line at x ${LOT.driveLine}; out at x ${Math.min(...out).toFixed(1)}…${Math.max(...out).toFixed(1)}, in at x ${Math.min(...back).toFixed(1)}…${Math.max(...back).toFixed(1)}`);
}

/* ── amie: 20710 Amie Ave, "Emerald Victoria" (amie.json, amie.js) — the site held to its plan and to the tiles, the car in its
   stall, the pool in the court, the way on foot from the car to the pool and out to the two streets, what a frame costs ── */
{
  const fs = await import('fs'), dir = new URL('./world/', import.meta.url), AM = JSON.parse(fs.readFileSync(new URL('./amie.json', import.meta.url))), B = AM.building;
  const inside = (pts, x, z) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, zi] = pts[i], [xj, zj] = pts[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / (zj - zi) + xi) c = !c; } return c; };
  // the map's own blocks for the house, the small building in its court and the carports are out of the tiles
  const boxes = [[Math.min(...B.outer.map(p => p[0])), Math.min(...B.outer.map(p => p[1])), Math.max(...B.outer.map(p => p[0])), Math.max(...B.outer.map(p => p[1]))], ...AM.carports.map(c => c.box)]; let left = 0, seen = 0;
  for (const [ti, tj] of [[8, 17], [8, 18]]) {
    const f = new URL(`tiles/${ti}_${tj}.json`, dir); if (!fs.existsSync(f)) continue;
    for (const b of JSON.parse(fs.readFileSync(f)).b || []) { let cx = 0, cz = 0, n = 0; for (let i = 2; i + 1 < b.length; i += 2) { cx += b[i] / 10 + ti * 500; cz += b[i + 1] / 10 + tj * 500; n++; } cx /= n; cz /= n; seen++; if (boxes.some(([x0, z0, x1, z1]) => cx > x0 && cx < x1 && cz > z0 && cz < z1)) left++; }
  }
  ok('amie: where the site builds the house and its carports the tiles build none of the map\'s blocks', seen > 50 && left === 0, `${seen} buildings in the two squares, ${left} of them inside the complex`);
  const R = JSON.parse(fs.readFileSync(new URL('routes/att-amie.json', dir))), P = R.park, pk = AM.arrive.park;
  ok('amie: the way there ends at the mouth of the drive from Emerald St, and the car is put in the plan\'s stall', Math.hypot(R.pts[R.pts.length - 2] / 1000 - AM.arrive.gate[0], R.pts[R.pts.length - 1] / 1000 - AM.arrive.gate[1]) < 6 && Math.abs(P.x - pk.x) < 0.02 && Math.abs(P.z - pk.z) < 0.02 && R.length > 13000 && R.length < 15500,
    `${Math.round(R.length)} m; it ends ${Math.hypot(R.pts[R.pts.length - 2] / 1000 - AM.arrive.gate[0], R.pts[R.pts.length - 1] / 1000 - AM.arrive.gate[1]).toFixed(1)} m from the gate; the car at ${P.x}, ${P.z}`);
  // the pool lies where the satellite picture has it, in the court, on its deck, clear of the small house; the spa beside it
  { const o = AM.pool.outline, xs = o.map(p => p[0]), zs = o.map(p => p[1]), [dx0, dz0, dx1, dz1] = AM.pool.deck, hb = AM.hut.box, cw = AM.pool.coping, [sx, sz] = AM.pool.spa.at, so = AM.pool.spa.r + AM.pool.spa.rim;
    const ext = [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)], seen = [4263.5, 8945.6, 4272.9, 8957.0], off = Math.max(...ext.map((v, i) => Math.abs(v - seen[i])));
    ok('amie: the pool lies where the satellite picture has it — in the court, on its brick deck, clear of the small house, the spa beside it', off < 0.25 && o.every(([x, z]) => inside(B.court, x, z) && x - cw > dx0 && x + cw < dx1 && z - cw > dz0 && z + cw < dz1) && ext[3] + cw < hb[1] - 1.5 && Math.hypot(sx - 4266.8, sz - 8959.4) < 0.1 && sz + so < dz1 && sz - so > ext[3] + cw,
      `water x ${ext[0]}…${ext[2]}, z ${ext[1]}…${ext[3]} (seen: ${seen.join(', ')}; ${off.toFixed(2)} m off at most); the deck x ${dx0}…${dx1}, z ${dz0}…${dz1}; ${(hb[1] - ext[3] - cw).toFixed(1)} m between the coping and the small house; the spa at ${sx}, ${sz}, ${(sz - so - ext[3] - cw).toFixed(2)} m clear of the pool`); }

  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  const site = await page.evaluate(async AM => {
    const W = window.__world, T = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js'), live = W.site('amie-20710');
    W.go(); W.pause(true); W.setView('road'); W.setHour('sang');
    const settle = async () => { for (let k = 0; k < 400 && !W.settled(1); k++) { W.step(1 / 30); if (k % 10 === 0) await new Promise(f => setTimeout(f, 30)); } for (let k = 0; k < 20; k++) W.step(1 / 30); W.draw(); };
    const look = async (eye, at, fov = 62) => { W.from(eye, at, fov); await settle(); W.draw(); const i = W.info(); return { calls: i.calls, tris: i.tris }; };
    const out = { live: !!live };
    if (!live) return out;
    // what a frame costs at the heaviest spots, by day and by night
    const views = { 'from the aisle by the stall': [[4308.7, 1.52, 8980.6], [4270, 4, 8950]], 'across the court from its south end': [[4263.0, 2.52, 8977.0], [4263.5, 3.5, 8940.0]], 'up the steps from Amie Ave': [[4222.6, 1.64, 8942.6], [4240.0, 2.5, 8938.0]], 'from the corner of Amie and Emerald': [[4219.0, 1.52, 9013.0], [4262.0, 5.0, 8962.0]], 'from above': [[4320.0, 60.0, 9030.0], [4262.0, 0.0, 8960.0]] };
    out.cost = {};
    for (const hour of ['sang', 'toi']) { W.setHour(hour); for (const [name, [eye, at]] of Object.entries(views)) out.cost[`${name}, ${hour === 'sang' ? 'by day' : 'at night'}`] = await look(eye, at); }
    W.setHour('sang');
    // the house's walls stand where the plan has them: looked at from the streets, from the cars and from the court
    const grp = W.scene().children.find(o => o.name === 'site amie-20710'), wallsM = grp.children.filter(o => o.name === 'amie walls'), ray = new T.Raycaster();
    const hit = (from, dir, meshes = wallsM) => { ray.set(new T.Vector3(...from), new T.Vector3(...dir).normalize()); ray.far = 80; const h = ray.intersectObjects(meshes, false)[0]; return h ? +h.distance.toFixed(3) : null; };
    const o = AM.building.outer, xs = o.map(p => p[0]), zs = o.map(p => p[1]), west = Math.min(...xs), south = Math.max(...zs), east = Math.max(...xs), north = Math.min(...zs);
    const yw = AM.G + 0.5; out.walls = { west: [hit([west - 10, yw, 8975.0], [1, 0, 0]), 4228.4 - (west - 10)], south: [hit([4275.0, yw, south + 10], [0, 0, -1]), south + 10 - 9001.2], east: [hit([east + 10, yw, 8990.0], [-1, 0, 0]), east + 10 - 4297.35], north: [hit([4260.0, yw, north - 10], [0, 0, 1]), 8923.25 - (north - 10)],
      'court, west side': [hit([4263.0, yw, 8955.0], [-1, 0, 0]), 4263.0 - 4251.3], 'court, east side': [hit([4263.0, yw, 8945.0], [1, 0, 0]), 4275.4 - 4263.0] };
    // the pool's water under its coping, the deck round it
    const fine = grp.children; const prev = fine.map(c => c.visible); fine.forEach(c => { c.visible = true; });
    const down = (x, z, name) => { ray.set(new T.Vector3(x, 4, z), new T.Vector3(0, -1, 0)); ray.far = 6; const h = ray.intersectObjects(grp.children.filter(c => c.name === name), false)[0]; return h ? +h.point.y.toFixed(3) : null; };
    const pl = live.pool, pc = [pl.reduce((s, p) => s + p[0], 0) / pl.length, pl.reduce((s, p) => s + p[1], 0) / pl.length], e0 = pl.reduce((a, p) => (p[0] < a[0] ? p : a), pl[0]), [px0, pz0, px1, pz1] = [Math.min(...pl.map(p => p[0])), Math.min(...pl.map(p => p[1])), Math.max(...pl.map(p => p[0])), Math.max(...pl.map(p => p[1]))];
    out.pool = { water: down(pc[0], pc[1], 'amie fine water'), deck: down(4261.0, 8956.0, 'amie ground deck'), coping: down(e0[0] - AM.pool.coping / 2, e0[1], 'amie ground concrete'), spa: down(AM.pool.spa.at[0], AM.pool.spa.at[1], 'amie fine water'), at: pc };
    // the plan held to the tiles: where amieFloor() puts him on a public walk the tiles have their walk, and the street beside it
    const tiles = W.scene().children.filter(o => o.name === 'tiles'), shown = q => { for (; q; q = q.parent) if (!q.visible) return false; return true; };
    const ground = (x, z) => { ray.set(new T.Vector3(x, 3, z), new T.Vector3(0, -1, 0)); ray.far = 4; const h = ray.intersectObjects(tiles, true).find(h => shown(h.object) && !h.object.isInstancedMesh && !h.object.isSprite && h.point.y < 0.4); return h ? +h.point.y.toFixed(3) : null; };
    out.held = [[4224.1, 8960.0], [4224.1, 8995.0], [4240.0, 9009.0], [4290.0, 9009.0], [4221.5, 8960.0], [4240.0, 9012.6]].map(([x, z]) => [x, z, ground(x, z), live.floor(x, z)]);
    // the streets kerb to kerb, from the tiles: across Amie Ave by the house, across Emerald St by it and east of Hawthorne
    const across = (c, d) => { let w = 0; for (const sg of [1, -1]) { let t = 0; while (t < 20) { const y = ground(c[0] + d[0] * sg * t, c[1] + d[1] * sg * t); if (y === null || y > 0.05) break; t += 0.05; } w += t; } return +w.toFixed(2); };   // (from the middle out to each kerb)
    out.widths = { 'Amie Ave by the house (z 8960)': across([4216.8, 8960.0], [1, 0]), 'Emerald St by the house (x 4270)': across([4270.0, 9016.3], [0, 1]), 'Emerald St east of Hawthorne (x 4100)': across([4100.0, 9016.3], [0, 1]) };
    fine.forEach((c, i) => { c.visible = prev[i]; });
    // the stall: its middle, the cars the site stands near it, the posts either side
    const [ci, k] = AM.arrive.stall, st = live.stalls[ci + ':' + k], cp = AM.carports[ci], sw = (cp.box[3] - cp.box[1]) / cp.stalls;
    out.stall = { at: st, nearest: Math.min(...live.cars.map(([x, z]) => Math.hypot(x - st[0], z - st[1]))), side: sw / 2 - 0.06 - 0.915, cars: live.cars.length, stalls: Object.keys(live.stalls).length };
    // on foot: from where he stands by the car to the pool and out to both streets, through the plan's walk area and round what is solid
    { const area = (live.plan && live.plan.walk ? live.plan.walk.area : AM.walk.area), F = live.floor,   // (round 9, sides: the plan as the page holds it — amie.js lays its front from the street's row)
      sol = live.solids.filter(s => s.y1 - s.y0 >= 0.02), r = 0.19, g = 0.25;
      const free = (x, z) => { if (!area.some(([x0, z0, x1, z1]) => x >= x0 && x <= x1 && z >= z0 && z <= z1)) return false; const f = F(x, z); return !sol.some(s => s.y0 < f + 1.45 && s.y1 > f + 0.3 && x > s.x0 - r && x < s.x1 + r && z > s.z0 - r && z < s.z1 + r); };
      const key = (i, j) => i * 100000 + j, start = AM.arrive.park.eye, q = [[Math.round(start[0] / g), Math.round(start[1] / g)]], seen = new Set([key(...q[0])]);
      while (q.length) { const [i, j] = q.pop(), f0 = F(i * g, j * g); for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = i + di, b = j + dj, kk = key(a, b); if (seen.has(kk) || !free(a * g, b * g)) continue; const f1 = F(a * g, b * g); if (f1 > f0 + 0.5 || f1 < f0 - 0.6) continue; seen.add(kk); q.push([a, b]); } }
      const reach = (x, z) => { for (let di = -2; di <= 2; di++) for (let dj = -2; dj <= 2; dj++) if (seen.has(key(Math.round(x / g) + di, Math.round(z / g) + dj))) return true; return false; };
      out.foot = { start: free(start[0], start[1]), cells: seen.size, pool: reach(4262.6, 8953.6), court: reach(4262.0, 8962.4), garden: reach(4264.0, 8976.5), gate: reach(4230.2, 8942.0), amie: reach(4224.1, 8970), emerald: reach(4275, 9009.0), aisle: reach(4306, 8950), solids: sol.length };
      // the floor under him: the steps up from Amie, tread by tread
      out.treads = []; for (let x = 4224.0; x <= 4229.5; x += 0.1) out.treads.push(+F(x, 8942.6).toFixed(3));
    }
    W.from();
    return out;
  }, AM);
  ok('amie: the site stands in the world', site.live === true);
  if (site.live) {
    const w = Object.entries(site.walls), offW = w.map(([, [got, want]]) => (got === null ? 99 : Math.abs(got - want)));
    ok('amie: the house\'s walls stand where the plan has them, on the streets, on the cars\' side and on the court', offW.every(d => d < 0.08), w.map(([n, [got, want]]) => `${n} ${got === null ? 'nothing hit' : got.toFixed(2)} m (${want.toFixed(2)})`).join(' · '));
    ok('amie: the pool\'s water lies a hand under its coping, the brick deck round it at the house\'s floor, the spa\'s water over the deck', site.pool.water !== null && site.pool.water < AM.G - 0.03 && site.pool.water > AM.G - 0.4 && site.pool.deck !== null && Math.abs(site.pool.deck - AM.G) < 0.08 && site.pool.coping > site.pool.deck && site.pool.spa > site.pool.deck,
      `water at ${site.pool.water} m, the deck at ${site.pool.deck} m, the coping at ${site.pool.coping} m, the spa's water at ${site.pool.spa} m (the floor at ${AM.G} m)`);
    const held = site.held, walkOk = held.slice(0, 4).every(([, , y, f]) => y !== null && Math.abs(y - 0.12) < 0.04 && Math.abs(f - 0.12) < 0.01), streetOk = held.slice(4).every(([, , y, f]) => y !== null && Math.abs(y + 0.02) < 0.04 && Math.abs(f + 0.02) < 0.01);
    ok('amie: the plan is held to the tiles — where it puts him on a public walk the tiles have their walk, beside it their street', walkOk && streetOk, held.map(([x, z, y, f]) => `(${x}, ${z}) tiles ${y === null ? '—' : y.toFixed(2)}, plan ${f.toFixed(2)}`).join(' · '));
    const tr = site.treads, rises = tr.slice(1).map((v, i) => +(v - tr[i]).toFixed(3)).filter(d => Math.abs(d) > 0.001);
    ok('amie: up from Amie Ave six even steps to the house\'s floor', rises.length >= 6 && rises.length <= 7 && rises.every(d => d > 0 && d < 0.19) && Math.abs(tr[tr.length - 1] - AM.G) < 0.01 && Math.abs(tr[0] - 0.12) < 0.01, `${rises.length} rises (${[...new Set(rises)].join(', ')} m) from ${tr[0]} to ${tr[tr.length - 1]} m`);
    const want = { 'Amie Ave by the house (z 8960)': 12.3, 'Emerald St by the house (x 4270)': 12.9, 'Emerald St east of Hawthorne (x 4100)': 12.9 };   // (the satellite picture, 30/11/2026: the conductor; west of Amie GUESSED the same)
    ok('amie: Amie Ave and Emerald St round the house kerb to kerb as measured', Object.entries(site.widths).every(([n, w]) => w !== null && (want[n] === null || Math.abs(w - want[n]) < 0.3)), Object.entries(site.widths).map(([n, w]) => `${n} ${w} m${want[n] ? ` (measured ${want[n]})` : ''}`).join(' · '));
    ok('amie: his stall under the east carport is free — no car of the site\'s in it, the posts clear of his car\'s sides', Math.hypot(site.stall.at[0] - pk.x, site.stall.at[1] - pk.z) < 0.05 && site.stall.nearest > 2.5 && site.stall.side > 0.3,
      `the nearest car ${site.stall.nearest.toFixed(2)} m from the stall's middle, the posts ${site.stall.side.toFixed(2)} m from his car's sides; ${site.stall.cars} cars in ${site.stall.stalls} stalls`);
    ok('amie: on foot from the car he can reach the pool, the court, the garden, the gate on Amie, the aisle and both streets — inside the walk area, round what is solid, up and down the steps', ['start', 'pool', 'court', 'garden', 'gate', 'amie', 'emerald', 'aisle'].every(k => site.foot[k]),
      `${Math.round(site.foot.cells * 0.0625)} m² within reach of where he stands; ` + ['pool', 'court', 'garden', 'gate', 'amie', 'emerald', 'aisle'].map(k => `${k} ${site.foot[k] ? 'yes' : 'NO'}`).join(', ') + `; ${site.foot.solids} solids`);
    const worst = Object.entries(site.cost).sort((a, b) => b[1].calls - a[1].calls)[0], most = Object.entries(site.cost).sort((a, b) => b[1].tris - a[1].tris)[0];
    ok('amie: a frame there stays under the ceiling, by day and at night', Object.values(site.cost).every(c => c.calls <= CEIL.calls && c.tris <= CEIL.tris),
      `at most ${worst[1].calls} calls (${worst[0]}) and ${Math.round(most[1].tris / 1000)}k triangles (${most[0]}); ` + Object.entries(site.cost).map(([n, c]) => `${n}: ${c.calls} / ${Math.round(c.tris / 1000)}k`).join(' · '));
  }
  // arrived by the way from AT&T: the page fades, the car stands in its stall, he stands in the aisle looking at it; a tap on it and he is at the wheel
  const a = await page.evaluate(async () => {
    const W = window.__world, T = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js');
    await W.route('att-amie'); W.go(); document.getElementById('b-skip').click(); await new Promise(f => setTimeout(f, 1300));
    for (let w = 0; w < 120 && !W.settled(1); w++) await new Promise(f => setTimeout(f, 50)); W.step(1 / 60); W.draw();
    const f = W.foot(), c = W.myCar(), R = W.drive().route, P = R.park; if (!f) return { foot: false };
    const solid = W.scene().children.filter(o => o.name === 'tiles' || o.name.startsWith('site')), shown = o => { for (let q = o; q; q = q.parent) if (!q.visible) return false; return true; };
    const ray = new T.Raycaster(), down = new T.Vector3(0, -1, 0), al = P.a, under = [];
    for (const [lx, lz] of [[2.2, 0.8], [2.2, -0.8], [-2.2, 0.8], [-2.2, -0.8], [0, 0]]) { ray.set(new T.Vector3(c.position.x + lx * Math.cos(al) - lz * Math.sin(al), 1.2, c.position.z + lx * Math.sin(al) + lz * Math.cos(al)), down); ray.far = 1.8; const h = ray.intersectObjects(solid, true).find(h => shown(h.object) && !h.object.isInstancedMesh && !h.object.isSprite); under.push(h ? +h.point.y.toFixed(3) : null); }
    const ey = f.y || 1.62, eye = new T.Vector3(f.x, ey, f.z), mid = new T.Vector3(c.position.x, 0.75, c.position.z), d = mid.clone().sub(eye), dist = d.length();
    ray.set(eye, d.normalize()); ray.far = dist + 3; const first = ray.intersectObjects([...c.userData.pick, ...solid], true).find(h => shown(h.object) && !h.object.isSprite);
    ray.set(eye, down); ray.far = 2.5; const feet = ray.intersectObjects(solid, true).find(h => shown(h.object) && !h.object.isInstancedMesh && !h.object.isSprite);
    let look = Math.atan2(c.position.z - f.z, c.position.x - f.x) - f.yaw; look = Math.atan2(Math.sin(look), Math.cos(look));
    return { foot: true, view: document.documentElement.dataset.view, shown: c.visible, under, dist: +dist.toFixed(2), look: +(look * 180 / Math.PI).toFixed(1), seesCar: !!first && c.userData.pick.includes(first.object), feet: feet ? +feet.point.y.toFixed(3) : null, to: R.to, said: document.getElementById('arrive-b').textContent, car: [c.position.x, c.position.z] };
  });
  ok('amie: arrived, the car stands in its stall and he stands in the aisle, looking at it', a.foot && a.view === 'foot' && a.shown && a.dist > 2.5 && a.dist < 7 && Math.abs(a.look) < 2 && a.seesCar && Math.hypot(a.car[0] - pk.x, a.car[1] - pk.z) < 0.05,
    a.foot ? `${a.to}: the car ${a.dist} m off, ${a.look}° from straight ahead, ${a.seesCar ? 'nothing between' : 'something in between'}; "${a.said}"` : 'he is not on foot');
  if (a.foot) ok('amie: the car stands on the stall\'s floor, and he on the lot', a.under.every(y => y !== null && y < 0.09 && y > -0.2) && a.feet !== null && a.feet < 0.3, `under its corners and middle at ${a.under.map(y => (y === null ? '—' : y.toFixed(2))).join(', ')} m; under his feet ${a.feet === null ? 'nothing' : a.feet.toFixed(2) + ' m'}`);
  ok('amie: no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}

/* ── the centre of shops on Inglewood Ave (Vons, Phở Huế Ơi; hueoi.json): the plan held to the tiles and to what the site builds ── */
{
  const fs = await import('fs'), dir = new URL('./world/', import.meta.url), HP = JSON.parse(fs.readFileSync(new URL('./hueoi.json', import.meta.url)));
  const T = 500, inPoly = (o, x, z) => { let ins = false; for (let a = 0; a < o.length; a++) { const [x0, z0] = o[a], [x1, z1] = o[(a + 1) % o.length]; if ((z0 > z) !== (z1 > z) && x < x0 + (z - z0) / (z1 - z0) * (x1 - x0)) ins = !ins; } return ins; };
  const inRect = ([x0, z0, x1, z1], x, z) => x > x0 && x < x1 && z > z0 && z < z1;
  let inside = 0, lotCars = 0, seen = 0;
  for (const [i, j] of [[5, 6], [6, 6]]) {
    const t = JSON.parse(fs.readFileSync(new URL(`tiles/${i}_${j}.json`, dir)));
    for (const b of t.b || []) { let sx = 0, sz = 0, n = 0; for (let k = 2; k < b.length; k += 2) { sx += b[k] / 10 + i * T; sz += b[k + 1] / 10 + j * T; n++; } seen++; if (HP.blocks.some(B => inPoly(B.outline, sx / n, sz / n)) || inRect(HP.canopy.rect, sx / n, sz / n)) inside++; }
    for (const q of t.p || []) if (q[0] === 5 && inPoly(HP.lot.outline, q[1] / 10 + i * T, q[2] / 10 + j * T)) lotCars++;
  }
  ok('the centre on Inglewood Ave: the map\'s own blocks for its buildings are out of the tiles, and the tiles park no car in its lot (the site lays out its own stalls)', seen > 300 && inside === 0 && lotCars === 0,
    `${inside} of the two squares' ${seen} buildings inside the plan's blocks; ${lotCars} of the tiles' cars in the lot`);
  const routes = ['att-hueoi', 'anza-hueoi'].map(id => JSON.parse(fs.readFileSync(new URL(`routes/${id}.json`, dir))));
  { const [a, b] = routes, end = r => [r.pts[r.pts.length - 2] / 1000, r.pts[r.pts.length - 1] / 1000], ea = end(a), eb = end(b), sig = r => r.ctl.filter(c => c[1] === 0).map(c => c[0]), last = HP.arrive.tail[HP.arrive.tail.length - 1];
    ok('the centre: both routes end in its way in from Inglewood Ave at W 152nd St, each stopping on red at the crossing\'s limit line before turning in, and show the car in the same stall',
      Math.hypot(ea[0] - last[0], ea[1] - last[1]) < 2 && Math.hypot(eb[0] - ea[0], eb[1] - ea[1]) < 0.5 && JSON.stringify(a.park) === JSON.stringify(b.park) && Math.abs(a.park.x - HP.park.x) < 0.01 && Math.abs(a.park.z - HP.park.z) < 0.01
      && [a, b].every(r => { const s = sig(r).pop(); return r.length - s > 30 && r.length - s < 60; }) && a.ctl.some(c => c[1] === 0 && Math.abs(a.length - c[0] - 380) < 25),
      `ends at ${ea.map(v => v.toFixed(1)).join(', ')} and ${eb.map(v => v.toFixed(1)).join(', ')}; the last signal ${(a.length - sig(a).pop()).toFixed(0)} m and ${(b.length - sig(b).pop()).toFixed(0)} m before the end; from the freeway also at the ramp's end, ${(a.length - (a.ctl.find(c => c[1] === 0 && Math.abs(a.length - c[0] - 380) < 25) || [NaN])[0]).toFixed(0)} m before the end`); }
  { // the way in drawn by hand (the map has none): where the car's path is in the lot, half a car's width and more clear of every stall and bed of the plan
    const boxes = [];
    for (const r of HP.rows) { const nx = Math.cos(r.nose), nz = Math.sin(r.nose), sl = Math.hypot(...r.step), ux = r.step[0] / sl, uz = r.step[1] / sl;
      for (let k = 0; k < r.n; k++) boxes.push({ c: [r.at[0] + r.step[0] * k, r.at[1] + r.step[1] * k], u: [ux, uz], n: [nx, nz], hu: r.width / 2, hn: r.depth / 2 }); }
    for (const q of HP.beds) boxes.push({ c: [(q.rect[0] + q.rect[2]) / 2, (q.rect[1] + q.rect[3]) / 2], u: [1, 0], n: [0, 1], hu: (q.rect[2] - q.rect[0]) / 2, hn: (q.rect[3] - q.rect[1]) / 2 });
    const off = ([x, z], b) => { const dx = x - b.c[0], dz = z - b.c[1], a = Math.abs(dx * b.u[0] + dz * b.u[1]) - b.hu, c = Math.abs(dx * b.n[0] + dz * b.n[1]) - b.hn; return a > 0 || c > 0 ? Math.hypot(Math.max(a, 0), Math.max(c, 0)) : Math.max(a, c); };
    let least = 99, n = 0;
    for (const r of routes) for (let i = 0; i < r.pts.length; i += 2) { const pt = [r.pts[i] / 1000, r.pts[i + 1] / 1000]; if (pt[0] > HP.wayIn.x1 || pt[0] < HP.wayIn.x0 - 50 || pt[1] < HP.wayIn.z0 - 20 || pt[1] > HP.wayIn.z1 + 20) continue; n++; for (const b of boxes) least = Math.min(least, off(pt, b)); }
    ok('the centre: the way in, drawn by hand where the map has no way, crosses no stall and no bed of the lot', n > 10 && least > 1.0, `${n} points of the two paths in the lot; the nearest stall or bed ${least.toFixed(2)} m from the path's line`); }
  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  const S = await page.evaluate(async HP => {
    const W = window.__world, T3 = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js'), L = W.site('hueoi-2021');
    W.go(); W.pause(true); W.setView('road'); W.setHour('sang');
    const settle = async () => { for (let k = 0; k < 400; k++) { W.step(1 / 60); if (k % 8 === 0) await new Promise(r => setTimeout(r, 30)); if (k > 40 && W.settled(1)) break; } W.draw(); };
    const site = W.scene().children.find(o => o.name === 'site hueoi-2021'), ray = new T3.Raycaster(), meshes = site.children.filter(o => /^hueoi walls/.test(o.name));
    // each front: from 12 m before its middle, at the height of the band that carries the shops' names, the first wall met is the site's, on the plan's line
    const fronts = [];
    for (const b of HP.blocks) for (const f of b.fronts || []) {
      const xs = b.outline.map(p => p[0]), zs = b.outline.map(p => p[1]), line = f.line ?? (f.side === 's' ? Math.max(...zs) : f.side === 'n' ? Math.min(...zs) : f.side === 'e' ? Math.max(...xs) : Math.min(...xs));
      const n = { s: [0, 1], n: [0, -1], e: [1, 0], w: [-1, 0] }[f.side], mid = (b.bay ? (f.units[0].a + f.units[0].b) / 2 : (f.a + f.b) / 2) + 1.3, at = f.side === 's' || f.side === 'n' ? [mid, line] : [line, mid], y = f.depth > 0 ? b.eave + 0.2 : 1.6;
      ray.set(new T3.Vector3(at[0] + n[0] * 12, y, at[1] + n[1] * 12), new T3.Vector3(-n[0], 0, -n[1])); ray.far = 30;
      const hit = ray.intersectObjects(meshes, false)[0]; fronts.push([b.id + ' ' + f.side, hit ? +(hit.distance - 12).toFixed(2) : null]);
    }
    // the stall his car is shown in: no car of the lot's in it; where he stands and where he comes out of the restaurant: on the ground he may walk, in nothing solid
    const P = HP.park, ca = Math.cos(P.a), sa = Math.sin(P.a), near = L.cars().filter(([x, z]) => Math.abs((x - P.x) * ca + (z - P.z) * sa) < 3.4 && Math.abs((z - P.z) * ca - (x - P.x) * sa) < 1.9).length;
    const inArea = (x, z) => HP.walk.area.some(([x0, z0, x1, z1]) => x >= x0 && x <= x1 && z >= z0 && z <= z1), inSolid = (x, z) => L.solids().some(s => x > s.x0 - 0.19 && x < s.x1 + 0.19 && z > s.z0 - 0.19 && z < s.z1 + 0.19 && s.y1 > 0.3);
    const D = HP.doors[0], dot = L.hot().find(h => h.id === 'door:' + D.id);
    const stand = { eye: [inArea(...P.eye), inSolid(...P.eye)], out: [inArea(D.out[0], D.out[1]), inSolid(D.out[0], D.out[1])], door: inSolid(D.door[0], D.door[2]) };
    // … and from where he comes out, straight at the door's dot: the first thing met is the door's glass
    const dv = new T3.Vector3(D.door[0] - D.out[0], 0, D.door[2] - D.out[1]), dl = dv.length(); ray.set(new T3.Vector3(D.out[0], 1.25, D.out[1]), dv.normalize()); ray.far = 6;
    const dh = ray.intersectObjects(site.children.filter(o => o.isMesh && !o.isInstancedMesh), false)[0];
    // what a frame costs where the lot is fullest in view, by day and by night; the lamps, the names and the glass lit at night only
    const cost = {}, lit = {}, neon = {};
    for (const hour of ['sang', 'toi']) {
      W.setHour(hour); cost[hour] = [];
      for (const [eye, look] of [[[P.eye[0], 1.6, P.eye[1]], [P.x, 1.2, P.z - 6]], [[3090, 1.6, 3262], [3030, 1.5, 3215]], [[3046, 1.6, 3262], [3000, 2, 3200]], [[3112, 1.3, 3300], [3085, 2, 3240]]]) {
        W.from(eye, look, 62); await settle(); const i = W.info(); cost[hour].push([i.calls, i.tris]);
      }
      const m = n => site.children.find(o => o.name === n).material.emissiveIntensity; lit[hour] = [m('hueoi fine lamps'), m('hueoi walls signs'), m('hueoi walls glass'), m('hueoi walls letters')]; neon[hour] = m('hueoi fine neon');
    }
    // the restaurant's front, met from straight before it
    const meet = (x, y, z0, len = 6) => { ray.set(new T3.Vector3(x, y, z0), new T3.Vector3(0, 0, -1)); ray.far = len; const h = ray.intersectObjects(site.children.filter(o => o.isMesh && !o.isInstancedMesh), false)[0]; return h ? [+h.point.z.toFixed(2), h.object.name] : [null, null]; };
    const U = HP.blocks[0].fronts[0].units[0], [glassW] = meet(U.glass[0] + 0.9, 1.4, 3202.5), [glassE] = meet(U.glass[1] - 0.7, 1.4, 3202.5), [leaf, leafName] = meet(U.door, 1.0, 3202.5);
    const [corner, cornerName] = meet(3054.1, 0.8, 3208), [, tealName] = meet(3057.0, 3.3, 3208), [, nameName] = meet((U.a + U.b) / 2, 4.6, 3208);
    const front = { glassW, glassE, leaf, leafName, corner, cornerName, tealName, nameName };
    // on foot: from beside his car to the door's dot, over the walk area, round every solid (as a walker's middle: 0.19 m off them) — a search over 0.25 m cells
    const g = 0.25, sol = L.solids().filter(q => q.y0 < 1.45 && q.y1 > 0.3), free = (x, z) => HP.walk.area.some(([x0, z0, x1, z1]) => x >= x0 && x <= x1 && z >= z0 && z <= z1) && !sol.some(q => x > q.x0 - 0.19 && x < q.x1 + 0.19 && z > q.z0 - 0.19 && z < q.z1 + 0.19);
    const key = (i, j) => i + ',' + j, s0 = [Math.round(P.eye[0] / g), Math.round(P.eye[1] / g)], goal = [Math.round(D.out[0] / g), Math.round(D.out[1] / g)], dist = new Map([[key(...s0), 0]]), q = [s0];
    let path = 0;
    for (let h = 0; h < q.length && q.length < 200000; h++) { const [i, j] = q[h], dd = dist.get(key(i, j)); if (i === goal[0] && j === goal[1]) { path = dd * g; break; }
      for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = key(i + di, j + dj); if (!dist.has(k) && Math.abs(i + di - s0[0]) < 200 && Math.abs(j + dj - s0[1]) < 200 && free((i + di) * g, (j + dj) * g)) { dist.set(k, dd + 1); q.push([i + di, j + dj]); } } }
    W.from(); W.setHour('sang');
    return { front, path, fronts, near, stand, dot: dot ? dot.pos : null, door: D.door, doorHit: dh ? [dh.object.name, +dh.distance.toFixed(2), +dl.toFixed(2)] : null, cost, lit, neon, cars: L.cars().length, stalls: L.stalls };
  }, HP);
  ok('the centre: every front of its buildings stands on the plan\'s line (the band that carries the shops\' names, met from 12 m before it)', S.fronts.length >= 6 && S.fronts.every(([, d]) => d !== null && Math.abs(d) < 0.3),
    S.fronts.map(([n, d]) => `${n} ${d === null ? '—' : d.toFixed(2)} m`).join(' · '));
  ok('the centre: the stall his car is shown in is free of the lot\'s own cars; where he stands by it and where he comes out of the restaurant is ground he may walk on, in nothing solid',
    S.near === 0 && S.stand.eye[0] && !S.stand.eye[1] && S.stand.out[0] && !S.stand.out[1] && S.cars > 100 && S.cars < 0.75 * S.stalls,
    `${S.near} cars in his stall; ${S.cars} cars in ${S.stalls} stalls; standing by the car ${S.stand.eye[0] ? 'on' : 'OFF'} the ground to walk on${S.stand.eye[1] ? ', IN something solid' : ''}; out of the door ${S.stand.out[0] ? 'on' : 'OFF'} it${S.stand.out[1] ? ', IN something solid' : ''}`);
  ok('the centre: Phở Huế Ơi\'s door has its bright dot where the plan says, and from where he comes out the first thing before him is the door\'s glass',
    S.dot && Math.hypot(S.dot[0] - S.door[0], S.dot[2] - S.door[2]) < 0.4 && Math.abs(S.dot[1] - S.door[1]) < 0.3 && S.doorHit && /glass/.test(S.doorHit[0]) && Math.abs(S.doorHit[1] - S.doorHit[2]) < 0.4,
    S.dot ? `the dot at ${S.dot.map(v => v.toFixed(1)).join(', ')} (plan ${S.door.join(', ')}); ${S.doorHit ? `${S.doorHit[0]} ${S.doorHit[1]} m ahead (the dot ${S.doorHit[2]} m)` : 'nothing ahead'}` : 'no dot');
  { const all = [...S.cost.sang, ...S.cost.toi], worst = all.reduce((a, b) => (b[0] > a[0] ? b : a)), most = all.reduce((a, b) => (b[1] > a[1] ? b : a));
    ok('the centre: a frame over its lot stays under the ceiling by day and by night; its lamps, the shops\' names and their glass are lit at night only',
      all.every(([c, t]) => c <= CEIL.calls && t <= CEIL.tris) && S.lit.sang.every(v => v === 0) && S.lit.toi.every(v => v > 0.5) && S.neon.sang > 0.5 && S.neon.toi > S.neon.sang,
      `at most ${worst[0]} calls and ${Math.round(most[1] / 1000)}k triangles over four views by day and by night; lit ${S.lit.sang.join('/')} by day, ${S.lit.toi.join('/')} at night (lamps/boards/glass/the restaurant's letters); its OPEN ${S.neon.sang} by day, ${S.neon.toi} at night`); }
  { const F = S.front, near = (v, w, e) => v !== null && Math.abs(v - w) <= e;
    ok('the centre: Phở Huế Ơi\'s front as surveyed — its glass on z 3200.9 either side of the door, the leaf at the door\'s middle, the corner pier of block on the arcade\'s line, the teal band over the arcade, its name in letters on the wall above (BOARD 30/11)',
      near(F.glassW, 3200.9, 0.06) && near(F.glassE, 3200.9, 0.06) && near(F.leaf, 3200.93, 0.06) && /glass/.test(F.leafName || '') && near(F.corner, 3203.36, 0.08) && /block/.test(F.cornerName || '') && /teal/.test(F.tealName || '') && /letters/.test(F.nameName || ''),
      `glass at z ${F.glassW} and ${F.glassE}; the leaf at ${F.leaf} (${F.leafName}); the corner pier at ${F.corner} (${F.cornerName}); at 3.3 m ${F.tealName}; at 4.6 m ${F.nameName}`); }
  ok('the centre on foot: from where he stands by his car to the restaurant\'s door he can walk, round the cars, the beds and the tables', S.path > 0 && S.path < 40,
    S.path > 0 ? `${S.path.toFixed(1)} m on foot from beside the car to the door (as a walker's middle goes, 0.25 m cells)` : 'no way through');
  ok('the centre: no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.close();
}

/* ── bridges: how a bridge meets what is under it and the ground (world.py: bent_at, place_piers; PIER_*) — read from
   the tiles as the page's worker reads them, not from the baker's own counts ── */
{
  const fs = await import('fs'), dir = new URL('./world/', import.meta.url), index = JSON.parse(fs.readFileSync(new URL('index.json', dir))), C = index.counts || {};
  const cells = new Map(), put = (g, x0, z0, x1, z1, item) => { for (let gx = Math.floor(x0 / 20); gx <= Math.floor(x1 / 20); gx++) for (let gz = Math.floor(z0 / 20); gz <= Math.floor(z1 / 20); gz++) (g.get(gx + ':' + gz) || g.set(gx + ':' + gz, []).get(gx + ':' + gz)).push(item); };
  const inside = (P, x, z) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [xi, zi] = P[i], [xj, zj] = P[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / (zj - zi) + xi) c = !c; } return c; };
  const add = (P, what) => put(cells, Math.min(...P.map(p => p[0])), Math.min(...P.map(p => p[1])), Math.max(...P.map(p => p[0])), Math.max(...P.map(p => p[1])), [P, what]);
  const cols = [], decks = new Map(), bents = [];
  for (const f of fs.readdirSync(new URL('tiles/', dir))) {
    const [ti, tj] = f.replace('.json', '').split('_').map(Number), t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir))), X = v => v + ti * 500, Z = v => v + tj * 500;
    // the paving that is not a pier's: a street's, a gutter, a walk, an apron (bands), where streets meet (outlines), the walks' round corners
    for (const k of t.k || []) if ([0, 1, 2, 3, 5].includes(k[0])) { let x = 0, z = 0, a = null; for (let i = 1; i < k.length; i += 4) { x += k[i]; z += k[i + 1]; const L = [X(x / 100), Z(z / 100)], R = [X((x + k[i + 2]) / 100), Z((z + k[i + 3]) / 100)]; if (a) add([a[0], L, R, a[1]], ['street', 'street', 'gutter', 'walk', '', 'apron'][k[0]]); a = [L, R]; } }
    for (const o of t.o || []) if (o[0] <= 1) { const P = []; for (let i = 1; i < o.length; i += 2) P.push([X(o[i] / 10), Z(o[i + 1] / 10)]); add(P, 'crossing'); }
    for (const c of t.c || []) { let x = c[1], z = c[2]; const P = [[X(x / 100), Z(z / 100)]]; for (let i = 3; i < c.length; i += 2) { x += c[i]; z += c[i + 1]; P.push([X(x / 100), Z(z / 100)]); } add(P, 'walk'); }
    for (const w of t.w || []) if (w[0] === 3 || w[0] === 5) { const a0 = 2 + 2 * w[1]; let x = 0, z = 0; const P = []; for (let i = a0; i + 1 < w.length; i += 2) { x += w[i]; z += w[i + 1]; P.push([X(x / 100), Z(z / 100)]); } if (P.length >= 3) add(P, w[0] === 3 ? 'walk' : 'apron'); }   // (a walk or apron cut where it lay on a roadway: its outline)
    // the decks, each piece with its height and whether it is a bridge (a slab 1.6 m deep) or fill (down to the ground)
    for (const f of t.f || []) { const n = (f.length - 6) >> 2; for (let i = 0; i + 1 < n; i++) { const a = [X(f[6 + 4 * i] / 10), Z(f[7 + 4 * i] / 10)], b = [X(f[10 + 4 * i] / 10), Z(f[11 + 4 * i] / 10)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, rx = -(b[1] - a[1]) / l, rz = (b[0] - a[0]) / l, wl = f[2] / 10, wr = f[3] / 10;
      // (the conductor, 10/12/2026: a deck's edges as the page draws them — tilework.js WL, WR: its width less what each point is drawn in,
      // bits 8–15 and 16–23 — not its full width: with the freeway's cross-section rule on a deck is drawn in to a rail viaduct's line over its
      // shoulder, and nine of that viaduct's columns, standing 0.62–1.20 m clear of the deck as drawn, were read as passing through it.
      // On main's tiles (687f1464) both readings give the same: 1134 columns, none on paving, none through a deck)
      const tl = k => ((f[9 + 4 * k] >> 8) & 255) / 10, tr = k => ((f[9 + 4 * k] >> 16) & 255) / 10;
      const P = [[a[0] - rx * (wl - tl(i)), a[1] - rz * (wl - tl(i))], [b[0] - rx * (wl - tl(i + 1)), b[1] - rz * (wl - tl(i + 1))], [b[0] + rx * (wr - tr(i + 1)), b[1] + rz * (wr - tr(i + 1))], [a[0] + rx * (wr - tr(i)), a[1] + rz * (wr - tr(i))]];
      put(decks, Math.min(...P.map(p => p[0])), Math.min(...P.map(p => p[1])), Math.max(...P.map(p => p[0])), Math.max(...P.map(p => p[1])), [P, Math.min(f[8 + 4 * i], f[12 + 4 * i]) / 100 - ((f[9 + 4 * i] & 32) && (f[13 + 4 * i] & 32) ? 1.6 : 99)]); } }   // (bit 5: drawn as a bridge there)
    // the piers' columns, where tilework.js stands them, and how high each one's top is
    for (const q of t.q || []) { const x = X(q[0] / 10), z = Z(q[1] / 10), a = q[2] * Math.PI / 180, h = q[3] / 10, s = Math.sin(a), c = Math.cos(a); let O, top;
      if (q[4] === 2) { const w = q[5] / 10, m = w <= 11 ? 1 : w <= 24 ? 2 : 3; O = q.length > 7 ? q.slice(7).map(v => v / 10) : [...Array(m).keys()].map(k => q[6] / 10 + (m === 1 ? 0 : (k / (m - 1) - 0.5) * w * 0.62)); top = h - 2.9; }
      else if (q[4] === 1) { O = [-4.2, 4.2]; top = h - 1.3; } else { O = q.length > 5 ? q.slice(5).map(v => v / 10) : [0]; top = h - 2.7; }
      for (const o of O) cols.push([x - s * o, z + c * o, top]); bents.push([x, z, O.map(o => [x - s * o, z + c * o])]); }
  }
  const foot = 0.8, on = []; let nDeck = 0;                                     // (a column is 1.6 m square: tilework.js's box takes half sizes)
  // (w41: a pier of the light rail that he photographed stands where it stands (data/stations.json), and Nash Street's walk goes round it: of these it is asked, as of all, that none stands on a roadway)
  const seenPiers = (JSON.parse(fs.readFileSync(new URL('./data/stations.json', import.meta.url))).viaducts || []).flatMap(v => v.piers), wasSeen = (x, z) => seenPiers.some(([a, b]) => Math.hypot(a - x, b - z) < 0.3); let ofSeen = 0;
  for (const [x, z, top] of cols) {
    const own = wasSeen(x, z), f = foot, pts = [[x, z], [x - f, z - f], [x + f, z - f], [x + f, z + f], [x - f, z + f]], k = Math.floor(x / 20) + ':' + Math.floor(z / 20); ofSeen += own;
    const hit = (cells.get(k) || []).find(([P, what]) => !(own && (what === 'walk' || what === 'apron')) && pts.some(([px, pz]) => inside(P, px, pz)));
    const low = (decks.get(k) || []).find(([P, under]) => under < top && inside(P, x, z));
    if (hit || low) on.push(`(${x.toFixed(0)}, ${z.toFixed(0)}) ${hit ? 'on a ' + hit[1] : 'through a deck below'}`);
    if (low) nDeck++;
  }
  // a deck on fill (a quarter metre to 4 m up) has no walk or apron under it: the walk stops WALK_CLEAR short of its
  // wall (world.py: cut_walks_under_fill); from 4 m up the deck is a bridge and a walk passes under it
  { const under = []; let nw = 0;
    for (const items of cells.values()) for (const [P, what] of items) { if (what !== 'walk' && what !== 'apron') continue; nw++;
      const pts = P.flatMap((p, i) => { const q = P[(i + 1) % P.length]; return [p, [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]]; });
      for (const [x, z] of pts) { const d = (decks.get(Math.floor(x / 20) + ':' + Math.floor(z / 20)) || []).find(([Q, u]) => u < -50 && u + 99 > 0.25 && u + 99 < 4 && inside(Q, x, z));
        if (d) { under.push(`(${x.toFixed(0)}, ${z.toFixed(0)}) a ${what} under a deck ${(d[1] + 99).toFixed(2)} m up`); break; } } }
    ok('bridges: no deck on fill hangs over a walk or an apron — the walk stops half a metre short of the deck\'s wall, which stands on the ground (from 4 m up the deck is a bridge, and a walk passes under it)',
      under.length === 0 && (C['bridges: deck edge on fill over a walk or apron, no wall'] ?? 1) === 0 && (index.over_walk || []).length === 0,
      `${nw} pieces of walk and apron looked at${under.length ? '; ' + [...new Set(under)].slice(0, 5).join(' · ') : ''}; the bake: ${C['bridges: deck edge on fill over a walk or apron, no wall'] ?? '—'} points of deck edge over a walk without a wall, ${C['bridges: walks and aprons cut short of a deck on fill'] || 0} walks and aprons cut short (${C['bridges: walk and apron taken back from under a deck on fill, m2'] || 0} m²), ${C["bridges: points put where a wall's foot leaves paving"] || 0} points put where a wall's foot leaves paving`); }
  // where a deck runs on, end to end, into one of another width, its edges go on without a step: the wider is drawn in
  // to the other's edges there (a point's flag bits 8–15, 16–23; world.py DECK_TAPER) — read from the tiles. The two
  // pieces of a joint: two ends at one point (a piece's end and the next one's start), or — the freeway's cross-section
  // rule on (world.py flush: each end reaches 0.3 m past the joint, so the two never share a point) — an end and a start
  // within 0.8 m of each other with no third end within 1.5 m; their edges are then compared across the end's own line
  // (conductor, 10/12 06:53: on main's tiles this pairs the same 79 joints, 0 steps; a decimetre is what the tiles are written in: 3.1 − 3.0 is no step, though in binary it is a hair over 0.1)
  // (30/12: a paved shoulder that begins all at once behind a bridge's end is a step on the ground too — I-405 north past Manhattan Beach Boulevard, eight metres of it to the wall. Such a one is no fault where
  // the aerial picture has it — a row of freeway.json `edges` that begins or ends within 8 m of the wider's corner, of that side — and a rail stands across the open part, from the one's corner to the other's)
  { const ends = new Map(), key = (x, z) => `${Math.round(x * 10)}:${Math.round(z * 10)}`, joints = [], steps = [], all = [], seen = [], rails = [], EDGE = (JSON.parse(fs.readFileSync(new URL('data/freeway.json', import.meta.url))).edges || {}).rows || [];
    for (const f of fs.readdirSync(new URL('tiles/', dir))) { const [ti, tj] = f.replace('.json', '').split('_').map(Number), t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir)));
      for (const e of t.x || []) if (e[4] > 25) rails.push([[e[0] / 10 + ti * 500, e[1] / 10 + tj * 500], [e[2] / 10 + ti * 500, e[3] / 10 + tj * 500]]);
      for (const e of t.f || []) { const n = (e.length - 6) >> 2; if (n < 2) continue;
        const pt = i => ({ x: e[6 + 4 * i] / 10 + ti * 500, z: e[7 + 4 * i] / 10 + tj * 500, y: e[8 + 4 * i] / 100, l: e[2] / 10 - ((e[9 + 4 * i] >> 8) & 255) / 10, r: e[3] / 10 - ((e[9 + 4 * i] >> 16) & 255) / 10, w: e[2] + ':' + e[3] });
        for (const [i, end, j] of [[0, 'start', 1], [n - 1, 'end', n - 2]]) { const p = pt(i), q = pt(j), L = Math.hypot(p.x - q.x, p.z - q.z) || 1, s = end === 'end' ? 1 : -1, k = key(p.x, p.z);
          const E = { ...p, end, ux: s * (p.x - q.x) / L, uz: s * (p.z - q.z) / L }; all.push(E); (ends.get(k) || ends.set(k, []).get(k)).push(E); } } }
    const join = (a, b, o) => { if (a.w === b.w || Math.abs(a.y - b.y) > 0.15) return; joints.push(a);   // (o: b's point across a's line, + right; 0 where the two share a point)
      let d = Math.max(Math.abs(a.l - (b.l - o)), Math.abs(a.r - (b.r + o)));
      { const at = c => (c.x - b.x) * -b.uz + (c.z - b.z) * b.ux, more = all.filter(c => c !== a && c !== b && c.end === 'end' && Math.abs(c.y - b.y) < 0.15 && Math.hypot(c.x - b.x, c.z - b.z) < b.l + b.r && c.ux * b.ux + c.uz * b.uz > 0.9 && Math.abs((c.x - b.x) * b.ux + (c.z - b.z) * b.uz) < 1.5 && !all.some(q => q !== b && q.end === 'start' && Math.hypot(q.x - c.x, q.z - c.z) < 0.8));
        if (more.length) d = Math.max(Math.abs(Math.min(...[a, ...more].map(c => at(c) - c.l)) + b.l), Math.abs(Math.max(...[a, ...more].map(c => at(c) + c.r)) - b.r)); }   // (w28: where another way comes in beside it — a ramp of one lane at one of three, (2521, -1290) — the deck they run on into goes on from the outer edges of the two)
      if (d > 0.1001) { const at = (p, w) => [p.x - p.uz * w, p.z + p.ux * w], near = (p, q, m) => Math.hypot(p[0] - q[0], p[1] - q[1]) < m;
        const open = [['L', at(a, -a.l), at(b, -b.l), a.l > b.l], ['R', at(a, a.r), at(b, b.r), a.r > b.r]].filter(([, p, q]) => !near(p, q, 0.35));
        const known = open.length && open.every(([side, p, q, first]) => rails.some(([u, v]) => (near(u, p, 0.9) && near(v, q, 0.9)) || (near(u, q, 0.9) && near(v, p, 0.9))) /* (the two ends may lie 0.8 m apart, above) */ && EDGE.some(r => r.side === side && [r.line[0], r.line[r.line.length - 1]].some(c => near(c, first ? p : q, 8))));
        (known ? seen : steps).push(`(${a.x.toFixed(0)}, ${a.z.toFixed(0)}) ${d.toFixed(2)} m`); } };
    const cell = new Map(), ck = (x, z) => `${Math.floor(x / 5)}:${Math.floor(z / 5)}`; for (const p of all) (cell.get(ck(p.x, p.z)) || cell.set(ck(p.x, p.z), []).get(ck(p.x, p.z))).push(p);
    const around = p => { const out = []; for (let gx = -1; gx <= 1; gx++) for (let gz = -1; gz <= 1; gz++) for (const q of cell.get(`${Math.floor(p.x / 5) + gx}:${Math.floor(p.z / 5) + gz}`) || []) if (q !== p && Math.hypot(q.x - p.x, q.z - p.z) < 1.5) out.push(q); return out; };
    for (const list of ends.values()) { if (list.length === 1) { const a = list[0]; if (a.end !== 'end') continue; const nb = around(a); if (nb.length !== 1) continue; const b = nb[0];
        if (b.end !== 'start' || Math.hypot(b.x - a.x, b.z - a.z) > 0.8 || ends.get(key(b.x, b.z)).length !== 1) continue; join(a, b, (b.x - a.x) * -a.uz + (b.z - a.z) * a.ux); continue; }
      if (list.length !== 2) continue; const a = list.find(p => p.end === 'end'), b = list.find(p => p.end === 'start');
      if (!a || !b) continue; join(a, b, 0); }
    ok('bridges: where a deck runs on into one of another width (the lanes change) its edges and parapets go on without a step: the wider is drawn in to the other\'s edges there and widens out along it', joints.length > 50 && steps.length === 0,
      `${joints.length} such joints in the tiles (two ends at one point, or an end and a start within 0.8 m with no third end within 1.5 m)${steps.length ? '; ' + steps.length + ' with a step: ' + steps.slice(0, 6).join(' · ') : ''}; ${seen.length} where the paving begins all at once as seen, a rail across it${seen.length ? ': ' + seen.slice(0, 4).join(' · ') : ''}; the bake narrowed ${C['bridges: decks narrowed where they run on into a narrower one'] || 0} ends`); }
  const L = index.long_spans || [], spanKey = Object.keys(C).find(k => /^piers: spans longer than/.test(k));
  ok('bridges: no pier stands on a street, a walk, an apron, where streets meet, or through a deck below it — each column with its footing on free ground', cols.length > 800 && on.length === 0,
    `${cols.length} columns of ${C.piers} piers (${C['piers: bents with their columns moved across to free ground'] || 0} bents moved across or straddling); ${ofSeen} of the light rail's as he photographed them, clear of the roadway${on.length ? '; ' + on.length + ': ' + on.slice(0, 6).join(' · ') : ''}`);
  // where a deck comes down to the ground, as tilework.js builds it: no parapet left standing where the deck is a
  // quarter metre up or less, no underside within 2.4 m of the ground (a deck that low is on fill, not a bridge), no wall
  // (fill's, or an abutment's) whose foot stands on paving; and the routes' roads have no step
  { // (round 7, freeway) the deck points' flags above bit 30 read in the page as the bake wrote them: index.json
    // xsec_probe lists a point the bake found for each kind it uses — a lane's edge drawn in (bits 32–39, 40–47), a median
    // barrier (bit 31), a slope (48/49) — with the values Python read; the page's decoder (tilework.js deckBits) must
    // read the same (JavaScript's bit operators see 32 bits only)
    const { deckBits } = await import('../../engine/world/tilework.js'), probe = index.xsec_probe || [], bad = [];
    for (const [name, fi, k, ll, lr, med, slope] of probe) { const t = JSON.parse(fs.readFileSync(new URL('tiles/' + name + '.json', dir))), b = deckBits(t.f[fi][9 + 4 * k]);
      if (Math.abs(b.ll - ll) > 1e-9 || Math.abs(b.lr - lr) > 1e-9 || b.med !== med || b.slope !== slope) bad.push(`${name} f${fi} p${k}: page ${JSON.stringify(b)} · bake ${[ll, lr, med, slope]}`); }
    ok('bridges: a deck point\'s flags above bit 30 (lanes drawn in, a median barrier, a slope) read in the page as the bake wrote them', probe.length >= 1 && bad.length === 0,
      `${probe.length} points probed (${probe.map(q => `${q[0]} f${q[1]} p${q[2]}: lanes in ${q[3]} / ${q[4]} m, median ${q[5]}, slope ${q[6]}`).join(' · ')})${bad.length ? '; ' + bad.join(' · ') : ''}`); }
  { // (round 7, paint) the paint of entrances, exits and joins of ramps (data/paint.py → index.json `paint`, tiles' `fp`,
    // the deck points' bits 51 / 52): no deck line on another road's lanes, no edge line across a ramp's mouth; the
    // terminals' paint in the tiles; the flags read in the page (deckBits) as the bake wrote them
    const { deckBits } = await import('../../engine/world/tilework.js'), P = index.paint || {}; let fp = 0, flags = 0, misread = 0;
    for (const [i, j] of index.tiles) { const t = JSON.parse(fs.readFileSync(new URL(`tiles/${i}_${j}.json`, dir)));
      for (const q of t.fp || []) fp += (q.length - 1) / 9;
      for (const f of t.f || []) for (let k = 9; k < f.length; k += 4) { const v = f[k], b = deckBits(v), nl = Number((BigInt(v) >> 51n) & 1n), nr = Number((BigInt(v) >> 52n) & 1n); if (nl || nr) flags++; if (b.nol !== nl || b.nor !== nr) misread++; } }
    const ln = P['deck lines on another road\'s lanes (m)'], mo = P['edge lines across a ramp\'s mouth (m)'];
    ok('paint: no deck line on another road\'s lanes and no edge line across a ramp\'s mouth; the terminals\' paint in the tiles, its flags read by the page as baked',
      ln === 0 && mo === 0 && fp > 1000 && flags > 100 && misread === 0,
      `lines on another road's lanes ${ln} m (before ${P['deck lines on another road\'s lanes, before the rule (m)']}), across a mouth ${mo} m (before ${P['edge lines across a ramp\'s mouth, before the rule (m)']}); ${P['terminals painted (channelizing lines and the neutral area)']} of ${P.terminals} terminals painted, ${Math.round(fp)} triangles; ${flags} points flagged, ${misread} misread`); }
  { const { builderOfText, deckBits } = await import('../../engine/world/tilework.js'), B = builderOfText(), Ys = -0.02;
    const near = (a, b) => Math.abs(a - b) < 2e-3, isC = (g, k, c) => near(g.col[3 * k], c[0]) && near(g.col[3 * k + 1], c[1]) && near(g.col[3 * k + 2], c[2]);
    const RAIL = B.CONC.rail, PIER = B.CONC.pier, UNDER = B.CONC.under, WALL = B.CONC.wall;   // (as tilework.js has them)
    const lowRail = [], lowSoffit = [], wallOn = []; let rails = 0, walls = 0, barriers = 0;
    // (w28: how high the deck is that a parapet stands on is read from the tile's own deck beside it: where a bank comes down from the deck its barrier's outer face goes 0.4 m into the earth — the foot of the face says nothing of the deck. No deck found: the foot, as before)
    const deckG = new Map(), deckBy = (x, z, top) => { let best = null; for (const [a, b, l, r] of deckG.get(Math.floor(x / 10) + ':' + Math.floor(z / 10)) || []) { const dx = b[0] - a[0], dz = b[1] - a[1], L = Math.hypot(dx, dz) || 1e-9, s = Math.max(0, Math.min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / L / L)), d = Math.hypot(x - a[0] - dx * s, z - a[1] - dz * s), R_ = (z - a[1]) * dx - (x - a[0]) * dz > 0, in_ = R_ ? 4 : 3, e = (R_ ? r : l) - a[in_] - (b[in_] - a[in_]) * s, h = a[2] + (b[2] - a[2]) * s; if (Math.abs(d - e) < 0.8 && h <= top + 0.02 && (best === null || h > best)) best = h; } return best; };
    // (tunnel, round 6: this check assumed every concrete rail stands on a deck. Since the world has ground below 0 a
    // rail also stands on the ground, on the top of an open cut's retaining wall — the barrier that keeps the ground from
    // ending in a drop. The true statement: no parapet is left standing on a DECK a quarter metre up or less; a rail whose
    // foot is the ground's top (y 0) at the edge of an open cut is that barrier, counted apart)
    const cutEdge = new Set();
    for (const f of fs.readdirSync(new URL('tiles/', dir))) { const [ti, tj] = f.replace('.json', '').split('_').map(Number), t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir)));
      for (const e of t.f || []) { const n = (e.length - 6) >> 2; for (let i = 0; i < n; i++) if (e[8 + 4 * i] < -5) { const x = e[6 + 4 * i] / 10 + ti * 500, z = e[7 + 4 * i] / 10 + tj * 500; for (let gx = -2; gx <= 2; gx++) for (let gz = -2; gz <= 2; gz++) cutEdge.add(Math.floor(x / 10 + gx) + ':' + Math.floor(z / 10 + gz)); } } }
    for (const f of fs.readdirSync(new URL('tiles/', dir))) { const [ti, tj] = f.replace('.json', '').split('_').map(Number), t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir)));
      for (const e of t.f || []) { const n = (e.length - 6) >> 2, P = i => [e[6 + 4 * i] / 10 + ti * 500, e[7 + 4 * i] / 10 + tj * 500, e[8 + 4 * i] / 100, (Math.floor(e[9 + 4 * i] / 256) & 255) / 10, (Math.floor(e[9 + 4 * i] / 65536) & 255) / 10]; for (let i = 0; i + 1 < n; i++) { const a = P(i), b = P(i + 1), q = [a, b, e[2] / 10, e[3] / 10], m = Math.max(q[2], q[3]) + 2; for (let gx = Math.floor((Math.min(a[0], b[0]) - m) / 10); gx <= Math.floor((Math.max(a[0], b[0]) + m) / 10); gx++) for (let gz = Math.floor((Math.min(a[1], b[1]) - m) / 10); gz <= Math.floor((Math.max(a[1], b[1]) + m) / 10); gz++) { const k = gx + ':' + gz; (deckG.get(k) || deckG.set(k, []).get(k)).push(q); } } } }
    const onCutEdge = a => (Math.abs(a[1]) < 1e-3 || Math.abs(a[1] + 0.14) < 1e-3) && cutEdge.has(Math.floor(a[0] / 10) + ':' + Math.floor(a[2] / 10));
    for (const f of fs.readdirSync(new URL('tiles/', dir))) {
      const t = JSON.parse(fs.readFileSync(new URL('tiles/' + f, dir))); if (!(t.f || []).length) continue;
      const [ti, tj] = f.replace('.json', '').split('_').map(Number), g = B.build(t).tile.conc, P = k => [g.pos[3 * k] + ti * 500, g.pos[3 * k + 1], g.pos[3 * k + 2] + tj * 500];
      for (let i = 0; i < g.n; i += 3) {
        const V = [P(i), P(i + 1), P(i + 2)], ny = g.nor[3 * i + 1];
        if (isC(g, i, RAIL) && Math.abs(ny) < 20) { rails++;                         // a parapet's upright face (or its end): its foot and its top over one place
          if (V.some(onCutEdge)) { barriers++; continue; }
          for (const a of V) for (const b of V) if (a !== b && Math.hypot(a[0] - b[0], a[2] - b[2]) < 1e-3 && b[1] - a[1] > 0.02 && a[1] < Ys + 0.25) { const h = deckBy(a[0], a[2], b[1] - Ys) ?? a[1] - Ys; if (h < 0.25) lowRail.push(`(${a[0].toFixed(0)}, ${a[2].toFixed(0)}) ${(b[1] - Ys - h).toFixed(2)} m on a deck ${h.toFixed(2)} m up`); } }
        if ((isC(g, i, PIER) || isC(g, i, UNDER)) && ny < -120) { const e = [0, 1, 2].map(k => Math.hypot(V[k][0] - V[(k + 1) % 3][0], V[k][2] - V[(k + 1) % 3][2]));
          if (Math.min(...e) > 1.85 && V.every(v => v[1] > 0.3 && v[1] < 2.35)) lowSoffit.push(`(${V[0][0].toFixed(0)}, ${V[0][2].toFixed(0)}) at ${V[0][1].toFixed(2)} m`); }
        if (isC(g, i, WALL) && Math.abs(ny) < 20) { const foot = V.filter(v => v[1] < 0); if (foot.length === 2) { walls++;   // a wall's foot: its two points at the base
          const [a, b] = foot, k = Math.floor((a[0] + b[0]) / 40) + ':' + Math.floor((a[2] + b[2]) / 40), m = [(a[0] + b[0]) / 2, (a[2] + b[2]) / 2];
          // (31/12/2026: a street's strip begins where its deck ends, at one line: the wall that ends there touches it — (-110.73, -1048.26), 4 mm. On it is what lies more than 3 cm within: the tiles' own step is a decimetre for a deck)
          const within = (Q, x, z) => inside(Q, x, z) && Q.every((p, i) => { const q = Q[(i + 1) % Q.length], dx = q[0] - p[0], dz = q[1] - p[1], t = Math.max(0, Math.min(1, ((x - p[0]) * dx + (z - p[1]) * dz) / (dx * dx + dz * dz || 1e-9))); return Math.hypot(x - p[0] - dx * t, z - p[1] - dz * t) > 0.03; });
          const hit = (cells.get(k) || []).find(([Q]) => [[a[0], a[2]], m, [b[0], b[2]]].some(([x, z]) => within(Q, x, z)));
          if (hit) wallOn.push(`(${m[0].toFixed(0)}, ${m[1].toFixed(0)}) on a ${hit[1]}`); } }
      }
    }
    ok('bridges: where a deck comes down to the ground no parapet is left standing: it comes down with the deck to nothing at a quarter metre', rails > 10000 && lowRail.length === 0,
      `${rails} faces of parapet${lowRail.length ? '; ' + lowRail.length + ' low: ' + [...new Set(lowRail)].slice(0, 5).join(' · ') : ''}; ${barriers} faces of barrier on an open cut's wall, counted apart`);
    ok('bridges: no underside nearer the ground than 2.4 m — a deck lower than 4 m stands on fill held by walls', lowSoffit.length === 0, `${lowSoffit.length ? lowSoffit.slice(0, 5).join(' · ') : 'none'}; ${C['bridges: abutments']} abutments where the one meets the other`);
    ok('bridges: no wall of a ramp\'s fill or of an abutment stands on a street, a walk, an apron or where streets meet', walls > 2000 && wallOn.length === 0,
      `${walls} pieces of wall${wallOn.length ? '; ' + wallOn.length + ' on paving: ' + wallOn.slice(0, 6).join(' · ') : ''}; ${C['bridges: points where a wall would stand on paving (none stands)']} points of deck edge over paving left without one, ${C['bridges: abutments left out, their foot on paving'] || 0} abutments left out (${(index.abutments_out || []).slice(0, 4).map(([x, z, y]) => `(${x}, ${z}) ${y} m up`).join(' · ')})`);
    const steps = [];
    for (const r of fs.readdirSync(new URL('routes/', dir))) { const R = JSON.parse(fs.readFileSync(new URL('routes/' + r, dir))); if (!R.y) continue;
      for (let i = 0; i + 1 < R.y.length; i++) if (Math.abs(R.y[i + 1] - R.y[i]) > 60) steps.push(`${R.id} ${i / 2} m: ${((R.y[i + 1] - R.y[i]) / 1000).toFixed(2)} m`); }
    ok('bridges: a deck meets the way on the ground it runs into at the ground\'s level — no step on any route (under 6 cm in half a metre), none over 5 cm in the bake', steps.length === 0 && (C['bridges: decks meeting the ground with a step over 5 cm'] || 0) === 0,
      `${steps.length ? steps.slice(0, 5).join(' · ') : 'no step on a route'}; the bake: ${(index.steps || []).map(([x, z, m]) => `${m} m at (${x}, ${z})`).join(' · ') || 'none'}`);
    // (heights2: the ORDER at every crossing of two ways the map puts at two layers — the upper's deck over the lower's
    // surface, never through it — counted by the bake over the whole map. A street on the ground over a tunnel, and a
    // ramp's foot over one, are set apart: this world has nothing below 0, so a tunnel lies on the ground)
    const ORD = 'heights: audit: order wrong at a crossing (the upper not over the lower)';
    ok('bridges: at every crossing of two layers the upper lies over the lower — none the wrong way round over the whole map (the bake); those whose clearance alone is short are listed apart',
      C[ORD] === 0, `the bake: ${C[ORD] ?? '—'} the wrong way round; ${C['heights: audit: clearance short'] ?? '—'} with the clearance short (no room); set apart: ${C['heights: audit: over a tunnel by a street on the ground (no room below 0, set apart)'] ?? '—'} crossings of a street on the ground over a tunnel, ${C["heights: audit: over a tunnel on the ground at grade (a ramp's foot: no room below 0, set apart)"] ?? '—'} of a ramp's foot over one`);
    /* ── tunnel (round 6): the world has ground below 0 — a tunnel lies under the ground, its approaches are open cuts
       between retaining walls (a depressed roadway: cut-and-cover with open-cut approaches; world.py ground_with_cuts,
       heights_sys.py, tilework.js). Expected, stated before measuring: no crossing set apart for want of room below 0;
       over the whole map 0 m² of surface over an open cut, 0 things standing in one, 0 m of a cut's side without a wall,
       0 m of a covered stretch without a ceiling, 0 m of a street broken over a covered tunnel; and on every route that
       passes below −0.5 m, every 2 m there: (a) both wheels on the cut's roadway (a deck within 9 cm under each); (b) a
       wall each side within 1.5 m beyond the deck's edge; (c) under cover a ceiling over the car 4.5–7.5 m above the road,
       in an open cut nothing over it; (d) from the driver's eye, rays every 15° of heading at 0°, 20°, 45°, 80° up meet a
       face from its front or leave through the open top — never a face from behind, never out through the ground over a
       covered stretch: 0 ── */
    // (worker parapet, round 7) a paved surface's outer edge carries the barrier: the bake's audit over the whole map
    // (world.py edges_audit, index.json edge_audit) — no metre of a deck's edge over a drop of more than a kerb with
    // neither a rail nor another deck joining it at its height, and no end of a piece open to a drop but at the data's edge
    { const E = index.edge_audit || {}, m = E["a deck's edge over a drop of more than a kerb with no rail and no deck joining it at its height, m"], ends = E["ends of a piece open to a drop, not at the data's edge"];
      ok('bridges: every deck\'s outer edge over a drop has its rail, where two decks part too, and every end of a piece off the ground meets a surface, is closed, or is the data\'s edge (the bake, over the whole map)',
        m === 0 && ends === 0 && Array.isArray(index.edge_open) && index.edge_open.length === 0,
        `open edge ${m ?? '—'} m in ${E['places of it (within 20 m one)'] ?? '—'} places (the corridor ${E['corridor: places of an open edge'] ?? '—'}); ends open ${ends ?? '—'}, at the data's edge ${E["ends of a piece open to a drop at the data's edge (left: the map goes on beyond it)"] ?? '—'}; rails on outer edges ${C["bridges: rails on a deck's outer edge where it parts from another, m"] ?? '—'} m, ends closed ${C['bridges: ends of a piece closed (a wall and a rail across the open stretch)'] ?? '—'}, crash cushions ${C['bridges: crash cushions at their ends (noses)'] ?? '—'}`); }
    // (worker poles, round 7) what stands along the streets is placed from the drawn kerb and tested (standing.py): the
    // bake's audit of every street light, STOP post, signal pole, tree and palm against every surface a car is driven on
    // at its height (index.json standing) — none IN a roadway or a deck, none within 0.45 m of a roadway's edge (AASHTO),
    // none leaving less than 1.2 m of a walk (PROWAG R302.3). Expected: 0 of each, whole map.
    { const K = (index.standing || {}).kinds || {}, kinds = ['street light', 'sign post', 'signal pole', 'tree', 'palm'];
      const bad = kinds.map(k => [k, K[k]]).filter(([, v]) => !v || v.IN[0] || v.EDGE[0] || v.WALK[0]);
      ok('streets: no light, STOP post, signal pole, tree or palm stands in a roadway, at its edge or on a walk\'s clear width (the bake, over the whole map)',
        bad.length === 0, kinds.map(k => K[k] ? `${k} ${K[k].n[0]}: in ${K[k].IN[0]}, edge ${K[k].EDGE[0]}, walk ${K[k].WALK[0]}` : `${k}: —`).join(' · ') + ` · not built ${JSON.stringify((index.standing || {}).placing || {})}`); }
    {
      const K = index.cuts || {};
      // (w28: the bake's audit counted a bent by the middle of its beam; a bent astride a ramp in a cut has that over the ramp and its columns on the ground beside it, (2550, -1071) and (2514, -1051). Counted here by the columns; world.py's own audit does so from the next bake)
      const sunk = (x, z) => (decks.get(Math.floor(x / 20) + ':' + Math.floor(z / 20)) || []).some(([P, u]) => (u < -50 ? u + 99 : u + 1.6) < -0.05 && inside(P, x, z)), astride = bents.filter(([x, z, F]) => sunk(x, z) && !F.some(([a, b]) => sunk(a, b))).length, things = K['audit: things standing in an open cut'];
      ok('bridges: a tunnel lies under the ground — no crossing over one set apart for want of room below 0 (streets on the ground, ramps\' feet), its cover short only where listed',
        (C['heights: audit: over a tunnel by a street on the ground (no room below 0, set apart)'] ?? 1) === 0 && (C["heights: audit: over a tunnel on the ground at grade (a ramp's foot: no room below 0, set apart)"] ?? 1) === 0 && (C['heights: audit: below 0 outside a tunnel and its approaches'] ?? 1) === 0,
        `the bake: ${C['heights: crossings over a tunnel (it passes under, below 0)']} crossings over a tunnel, all kept; ${C['heights: audit: tunnel: samples not covered (cover short: open to the sky)']} samples of a tunnel with its cover short (open: the no-room list); ${C['heights: roads below the ground somewhere'] ?? '—'} roads below 0, the lowest ${C['heights: lowest m']} m`);
      ok('bridges: over an open cut nothing of the surface is left and nothing stands; its sides have walls; a covered stretch has its ceiling; a street over a covered tunnel runs on unbroken (the bake, over the whole map)',
        K['audit: surface left over an open cut, m2'] <= 0.02 /* (31/12/2026: a square decimetre over the whole map: the outlines are kept to the decimetre) */ && (things === 0 || things === astride) && K["audit: an open cut's side without a wall, m"] === 0 && K['audit: a covered stretch without a ceiling, m'] === 0 && K['audit: a street broken over a covered tunnel (metres)'] === 0 && K["audit: places' walking ground over an open cut"] === 0,
        Object.entries(K).map(([k, v]) => `${k.replace(/^audit: /, '')} ${v}`).join(' · ') + ` · bents astride a cut, their columns beside it ${astride}`);
      const { fwy: DECK, asph: ASPH, earth: EARTH, metal: METAL, dark: DARK } = B.CONC;   // (a deck's lanes, its asphalt shoulders — round 7, freeway)
      const want = new Set(), segs = new Map(), put2 = (k, v) => (segs.get(k) || segs.set(k, []).get(k)).push(v), lines = [];
      for (const r of fs.readdirSync(new URL('routes/', dir))) { const R = JSON.parse(fs.readFileSync(new URL('routes/' + r, dir))); if (!R.y || Math.min(...R.y) > -500) continue; lines.push(R);
        for (let i = 0; i < R.y.length; i++) if (R.y[i] < -500) { const x = R.pts[2 * i] / 1000, z = R.pts[2 * i + 1] / 1000; for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) want.add(`${Math.floor(x / 500) + a}_${Math.floor(z / 500) + b}`); } }
      // the cut's decks as the tiles have them: each segment with its edges and whether it is covered (bit 24)
      const G = 4, cells = new Map(), tris = [];                                       // (the faces of the tiles round the cuts, in 4 m squares)
      for (const name of want) { if (!fs.existsSync(new URL('tiles/' + name + '.json', dir))) continue; const t = JSON.parse(fs.readFileSync(new URL('tiles/' + name + '.json', dir))), [ti, tj] = name.split('_').map(Number), out = B.build(t).tile;
        for (const e of t.f || []) { const n = (e.length - 6) >> 2; for (let i = 0; i + 1 < n; i++) { if (e[8 + 4 * i] > -5 && e[12 + 4 * i] > -5) continue; const x0 = e[6 + 4 * i] / 10 + ti * 500, z0 = e[7 + 4 * i] / 10 + tj * 500, x1 = e[10 + 4 * i] / 10 + ti * 500, z1 = e[11 + 4 * i] / 10 + tj * 500;
          const wl = e[2] / 10 - ((e[9 + 4 * i] >> 8) & 255) / 10, wr = e[3] / 10 - ((e[9 + 4 * i] >> 16) & 255) / 10, wl2 = e[2] / 10 - ((e[13 + 4 * i] >> 8) & 255) / 10, wr2 = e[3] / 10 - ((e[13 + 4 * i] >> 16) & 255) / 10;   // (w46: its width at either end: where the paving opens fast the one end's alone was up to half a metre out)
          const sg = { x0, z0, x1, z1, wl, wr, wl2, wr2, cov: ((e[9 + 4 * i] >> 24) & 1) && ((e[13 + 4 * i] >> 24) & 1), sides: e[9 + 4 * i] & e[13 + 4 * i] & 3, slope: deckBits(e[9 + 4 * i]).slope };   // (slope: bits 48/49 — world.py slopes_in_cuts, round 7 freeway: that side a planted slope with a guardrail)
          for (let gx = Math.floor(Math.min(x0, x1) / 20) - 1; gx <= Math.floor(Math.max(x0, x1) / 20) + 1; gx++) for (let gz = Math.floor(Math.min(z0, z1) / 20) - 1; gz <= Math.floor(Math.max(z0, z1) / 20) + 1; gz++) put2(gx + ':' + gz, sg); } }
        for (const k of ['plain', 'road', 'marks', 'conc', 'walls']) { const g = out[k];
          for (let v = 0; v + 2 < g.n; v += 3) { const P = [0, 1, 2].map(q => [g.pos[3 * (v + q)] + ti * 500, g.pos[3 * (v + q) + 1], g.pos[3 * (v + q) + 2] + tj * 500]);
            const T = { P, n: [g.nor[3 * v] / 127, g.nor[3 * v + 1] / 127, g.nor[3 * v + 2] / 127], deck: k === 'conc' && (isC(g, v, DECK) || isC(g, v, ASPH) || (g.nor[3 * v + 1] > 114 && P.some(p => p[1] < -0.3) && P.every(p => p[1] < 0.05))) /* (w41: each deck is as light as it is in the aerial picture: what lies level under the ground, and what goes down there from it, is a cut's roadway) */ || (k === 'road' || k === 'marks') && (P.every(p => p[1] < -0.3) || g.nor[3 * v + 1] > 114 && P.some(p => p[1] < -0.2) && P.every(p => p[1] < (k === 'marks' ? 0.1 : 0.05))) /* (1/1/2027: −0.2, it was −0.3: the ground's own lies between −0.14 and 0; a line of paint on the ramp beside him, where that one comes up, went from −0.28 to 0.07: paint lies up to 4 cm over its deck, and the deck up to 3 over the street) */ /* (31/12/2026: a fork's paved wedge that goes down into the cut with its two ramps is of asphalt where they are: the same rule as the concrete's, above) */, /* (w28: a deck's asphalt is drawn with the streets' own, and a line of paint lies on the deck; under the ground only a cut's roadway has either) */ dark: k === 'conc' && isC(g, v, DARK), wall: k === 'conc' && (isC(g, v, WALL) || isC(g, v, DARK) || isC(g, v, RAIL)), med: k === 'conc' && isC(g, v, [0.607, 0.607, 0.6]) /* (1/1/2027: the upright face of the barrier between him and those who come the other way, tilework.js MEDBACK) */, bank: k === 'conc' && (isC(g, v, EARTH) || isC(g, v, METAL)) || k === 'plain' && P.every(p => p[1] < 0.05) && P.some(p => p[1] < -0.3) /* (w28: a cut's planted slopes are drawn with the ground's own grain, in the plain mesh: of that mesh nothing else reaches under the ground) */ }, id = tris.push(T) - 1;
            const xs = P.map(p => p[0]), zs = P.map(p => p[2]);
            for (let gx = Math.floor(Math.min(...xs) / G); gx <= Math.floor(Math.max(...xs) / G); gx++) for (let gz = Math.floor(Math.min(...zs) / G); gz <= Math.floor(Math.max(...zs) / G); gz++) (cells.get(gx * 100003 + gz) || cells.set(gx * 100003 + gz, []).get(gx * 100003 + gz)).push(id); } } }
      const hitTri = (o, d, T) => { const [a, b, c] = T.P, e1 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], e2 = [c[0] - a[0], c[1] - a[1], c[2] - a[2]], p = [d[1] * e2[2] - d[2] * e2[1], d[2] * e2[0] - d[0] * e2[2], d[0] * e2[1] - d[1] * e2[0]], det = e1[0] * p[0] + e1[1] * p[1] + e1[2] * p[2];
        if (Math.abs(det) < 1e-12) return null; const s = [o[0] - a[0], o[1] - a[1], o[2] - a[2]], u = (s[0] * p[0] + s[1] * p[1] + s[2] * p[2]) / det; if (u < -1e-7 || u > 1 + 1e-7) return null; const q = [s[1] * e1[2] - s[2] * e1[1], s[2] * e1[0] - s[0] * e1[2], s[0] * e1[1] - s[1] * e1[0]], v = (d[0] * q[0] + d[1] * q[1] + d[2] * q[2]) / det;
        if (v < -1e-7 || u + v > 1 + 1e-7) return null;   /* (w28: a ray along the very edge two triangles share met neither, by the last digit) */ const t = (e2[0] * q[0] + e2[1] * q[1] + e2[2] * q[2]) / det; return t > 1e-4 ? t : null; };
      const cast = (o, d, far) => { const seen = new Set(); let best = null; const hx = Math.hypot(d[0], d[2]), step = G / 2;
        for (let s = 0; s <= far + G; s += step) { if (best && best.t < s - G) break; const x = o[0] + d[0] * s, z = o[2] + d[2] * s; if (o[1] + d[1] * s > 80) break;
          for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (const id of cells.get((Math.floor(x / G) + a) * 100003 + Math.floor(z / G) + b) || []) { if (seen.has(id)) continue; seen.add(id); const t = hitTri(o, d, tris[id]); if (t !== null && t <= far && (!best || t < best.t)) best = { t, T: tris[id] }; }
          if (hx < 1e-6 && s > 0) { if (s > far) break; } }
        return best; };
      const segAt = (x, z) => { let best = null; for (const sg of segs.get(Math.floor(x / 20) + ':' + Math.floor(z / 20)) || []) { const dx = sg.x1 - sg.x0, dz = sg.z1 - sg.z0, L = Math.hypot(dx, dz) || 1, t = ((x - sg.x0) * dx + (z - sg.z0) * dz) / (L * L), o = ((x - sg.x0) * -dz + (z - sg.z0) * dx) / L, along = Math.max(0, -t, t - 1) * L, tc = Math.max(0, Math.min(1, t)), wl = sg.wl + (sg.wl2 - sg.wl) * tc, wr = sg.wr + (sg.wr2 - sg.wr) * tc;   // (w28: how far past the piece's ends; it was how far from its middle line, which held on a ramp of one lane alone — in the outer lane of I-405, below the ground since its heights are measured, he was "on no deck")
        if (o >= -wl - 0.05 && o <= wr + 0.05 && along < 0.5 && (!best || along < best.along - 1e-6 || along < best.along + 1e-6 && Math.abs(o) < Math.abs(best.o))) best = { ...sg, wl, wr, o, along, ux: dx / L, uz: dz / L }; } return best; };
      const segsAt = (x, z, r) => (segs.get(Math.floor(x / 20) + ':' + Math.floor(z / 20)) || []).filter(sg => { const dx = sg.x1 - sg.x0, dz = sg.z1 - sg.z0, L = Math.hypot(dx, dz) || 1, t = Math.max(0, Math.min(1, ((x - sg.x0) * dx + (z - sg.z0) * dz) / (L * L))), o = ((x - sg.x0) * -dz + (z - sg.z0) * dx) / L;
        return o >= -sg.wl - r && o <= sg.wr + r && Math.hypot(sg.x0 + dx * t - x, sg.z0 + dz * t - z) < Math.max(sg.wl, sg.wr) + r && ((x - sg.x0) * dx + (z - sg.z0) * dz) / L > -r && ((x - sg.x0) * dx + (z - sg.z0) * dz) / L < L + r; });   // (every deck of a cut within r of the point: one that is over a covered stretch only where all are)
      const A = [], Bw = [], Cc = [], Dd = []; let n = 0, nCov = 0, rays = 0;
      for (const R of lines) for (let i = 0; i + 4 < R.y.length; i += 1) { if (R.y[i] >= -500) continue; n++;   // (B1: every half metre — at every 2 m a gap of centimetres was met or missed as the points happened to fall: main's own world held 16 such rays)
       
        const x = R.pts[2 * i] / 1000, z = R.pts[2 * i + 1] / 1000, y = R.y[i] / 1000 - 0.008, hx = R.pts[2 * i + 8] / 1000 - x, hz = R.pts[2 * i + 9] / 1000 - z, hl = Math.hypot(hx, hz) || 1, ux = hx / hl, uz = hz / hl, at = `${R.id} ${(i / 2).toFixed(0)} m (${x.toFixed(0)}, ${z.toFixed(0)})`;
        const sg = segAt(x, z); if (sg && sg.cov) nCov++;
        for (const s of [-0.8, 0.8]) { const w = [x - uz * s, y + 0.5, z + ux * s], h = cast(w, [0, -1, 0], 1.0); if (!h || !h.T.deck || Math.abs(h.t - 0.5) > 0.09) A.push(`${at}: ${h ? (h.T.deck ? `the deck ${(0.5 - h.t).toFixed(2)} m off` : 'not the deck') : 'nothing'} under the ${s < 0 ? 'left' : 'right'} wheel`); }
        if (!sg) { A.push(`${at}: on no deck of a cut`); continue; }
        for (const [s, lim] of [[-1, sg.wl + sg.o + 1.5], [1, sg.wr - sg.o + 1.5]]) { const open = !(sg.sides & (s < 0 ? 1 : 2)), h = cast([x, y + Math.min(1.0, -y / 2), z], /* (half way up the wall where the cut is shallower than 2 m) */ [-uz * s, 0, ux * s], open ? 60 /* (31/12/2026: over the floor between two ramps, 25 m wide, the other ramp and up its bank it is 41 m to the first face) */ : lim + 0.5 + ((sg.slope & (s < 0 ? 1 : 2)) ? 2.0 * Math.min(1.0, -y / 2) + 0.5 : 0));
          const bank = !open && (sg.slope & (s < 0 ? 1 : 2)), lim2 = bank ? lim + 2.0 * Math.min(1.0, -y / 2) + 0.5 : lim;   // (a side that is a planted slope with its guardrail closes the cut as a wall does: the ray meets the guardrail or the slope within its run)
          if (!h || !(h.T.wall || ((bank || open) && h.T.bank) || (open && (h.T.deck || h.T.med) && h.T.n[0] * -uz * s + h.T.n[2] * ux * s <= 0)) /* (w46: where the side is open to another deck that lies a little higher — a fork's beginning — the ray meets that one's own paving, from its front) */ || (!open && h.t > lim2)) Bw.push(`${at}: ${s < 0 ? 'left' : 'right'} ${h ? (h.T.wall || h.T.bank ? `a ${h.T.wall ? 'wall' : 'slope'} ${h.t.toFixed(1)} m off (most ${lim2.toFixed(1)})` : 'not a wall') : 'no wall'}${open ? ' (side open to another deck)' : ''}`); }
        { const h = cast([x, y + 0.1, z], [0, 1, 0], 120);
          if (sg.cov ? !(h && h.T.dark && h.T.n[1] < -0.9 && h.t + 0.1 >= 4.5 && h.t + 0.1 <= 7.5) : h) Cc.push(`${at}: ${sg.cov ? 'covered' : 'open'}, over the car ${h ? `${(h.t + 0.1).toFixed(2)} m up (${h.T.dark ? 'ceiling' : 'another face'})` : 'nothing'}`); }
        for (let hd = 0; hd < 360; hd += 15) for (const el of [0, 20, 45, 80]) { if (el === 0 && y + 1.2 > -0.15) continue; /* (w28: an eye over the ground, on a road a metre under it, looks along the streets as from any street; the surface itself is drawn between -0.14 and 0) */ rays++; const a = hd * Math.PI / 180, e = el * Math.PI / 180, d = [Math.cos(a) * Math.cos(e), Math.sin(e), Math.sin(a) * Math.cos(e)], o = [x, y + 1.2, z]; let h = cast(o, d, 300), gone = 0;
          for (let q = 0; q < 6 && h && h.T.bank && h.T.n[0] * d[0] + h.T.n[1] * d[1] + h.T.n[2] * d[2] > 1e-3; q++) { gone += h.t + 1e-3; h = cast([o[0] + d[0] * gone, o[1] + d[1] * gone, o[2] + d[2] * gone], d, 300 - gone); if (h) h.t += gone; }   // (w28: between two cuts side by side their slopes cross, a ridge of earth below the ground's level; past it the other one's slope runs on, seen from its back, and is not drawn: what is seen is what lies beyond it)
          if (h && h.T.n[0] * d[0] + h.T.n[1] * d[1] + h.T.n[2] * d[2] > 1e-3) { Dd.push(`${at}: ${hd}° ${el}° up meets a face from behind ${h.t.toFixed(1)} m off at y ${(o[1] + d[1] * h.t).toFixed(2)}`); continue; }
          if (!h && d[1] > 0) { const t0 = (0 - o[1]) / d[1], gx = o[0] + d[0] * t0, gz = o[2] + d[2] * t0, g = segsAt(gx, gz, 0.3); if (g.length && g.every(q => q.cov)) Dd.push(`${at}: ${hd}° ${el}° up leaves through the ground over a covered stretch at (${gx.toFixed(0)}, ${gz.toFixed(0)})`); } } }
      const L = (l, k = 4) => l.length ? `; ${l.length}: ` + l.slice(0, k).join(' · ') : '';
      ok('bridges: below the ground (a route below −0.5 m, every 0.5 m) both wheels are on the cut\'s roadway', lines.length > 0 && n > 50 && A.length === 0, `${lines.length} routes, ${n} points below −0.5 m (${nCov} under cover)${L(A)}`);
      ok('bridges: below the ground a wall stands each side within 1.5 m beyond the deck\'s edge', n > 50 && Bw.length === 0, `${n} points${L(Bw)}`);
      ok('bridges: under cover a ceiling is over the car 4.5–7.5 m above the road; in an open cut nothing is over it', n > 50 && nCov > 10 && Cc.length === 0, `${nCov} points under cover, ${n - nCov} in the open${L(Cc)}`);
      ok('bridges: below the ground, from the driver\'s eye, every ray meets a face from its front or leaves through the open top — nothing of the world above seen from below or behind', rays > 1000 && Dd.length === 0, `${rays} rays from ${n} points${L(Dd)}`);
    }
  }
  ok('bridges: a span is 60 m at most where the ground under it has room for a pier; the spans left longer are the bake\'s list, each over ground with none', L.length === (C[spanKey] || 0) && L.every(([, , m]) => m <= 240),
    `${L.length} spans over 60 m, the longest ${C['piers: longest span m']} m: ${L.slice().sort((a, b) => b[2] - a[2]).slice(0, 5).map(([x, z, m]) => `${m} m at (${x}, ${z})`).join(' · ')}`);
}

/* ── atlas (worker atlas, round 5): the panel Đi đâu, the moment's year, straight there, the room of 2015, the address,
   fast-forward. One organisation for the whole world (README: Atlas): from every screen there is a way on; one row a
   place; the words are fixed. The jump is motion, so it is held to numbers stated here BEFORE measuring: for 5 s after
   a jump the car's braking and pulling away within 3 m/s², the sideways push growing by 3 m/s³ at most (the wheel
   check's own figure), the car within its lane's band (no kerb), no red light and no stop sign passed without stopping. ── */
{
  { // the atlas against what is built: each route's end is its spot's stall (within a metre); a door a site's plan knows too is the same door
    const fs = await import('fs'), rd = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url))), AT = rd('../../atlas/atlas.json'), H = rd('./hueoi.json'), off = [];
    for (const [id, r] of Object.entries(AT.routes)) {
      const R = rd(`./world/routes/${id}.json`), p = AT.places.find(x => x.id === r.to), sp = p && p.spots.find(x => x.id === r.spot), n = R.pts.length / 2;
      const hd = R.hd[n - 1] / 1e5, end = R.park ? [R.park.x, R.park.z] : [R.pts[2 * n - 2] / 1000 + Math.cos(hd) * 1.3875, R.pts[2 * n - 1] / 1000 + Math.sin(hd) * 1.3875];
      const d = sp && sp.car ? Math.hypot(end[0] - sp.car[0], end[1] - sp.car[1]) : 99; if (d > 1) off.push(`${id} ${d.toFixed(2)} m`);
    }
    const pho = AT.places.find(x => x.id === 'pho-hue-oi').inside[0], same = JSON.stringify(pho.door) === JSON.stringify(H.doors[0].door) && JSON.stringify(pho.out) === JSON.stringify(H.doors[0].out);
    ok('atlas · its spots are where the baked routes end, and the restaurant\'s door is the centre plan\'s', off.length === 0 && same && Object.keys(AT.routes).length === 11, off.join(', ') || `${Object.keys(AT.routes).length} routes, each ending at its spot's stall`);
  }
  { // (worker feel, round 6) the routes' feel by the bake's own measure: every offered route was driven by the bake with the
    // page's own driving (tools/route-feel.mjs) and is within the limits the routes' checks above hold a driven route to
    // (tools/route-feel.json, the one place both read); every held route says why. Read from index.json: no driving here.
    const fs = await import('fs'), rd = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url))), IX = rd('./world/index.json'), RJ = rd('./world/routes.json');
    const { faults } = await import('../../tools/route-feel.mjs'), F = IX.feel || {};
    const unmeasured = RJ.filter(r => !F[r.id]).map(r => r.id), over = RJ.filter(r => F[r.id] && faults(r.id, F[r.id]).length).map(r => `${r.id}: ${faults(r.id, F[r.id]).join('; ')}`);
    const mute = (IX.held || []).filter(h => !(h.why && h.why.length)).map(h => h.id), most = k => Math.max(...RJ.filter(r => F[r.id]).map(r => F[r.id][k]));
    ok('atlas · every offered route drives within the checks\' limits by the bake\'s own measure, and every held route says why', RJ.length > 0 && !unmeasured.length && !over.length && !mute.length,
      [unmeasured.length ? `not measured: ${unmeasured.join(', ')}` : '', over.join(' · '), mute.length ? `held without a reason: ${mute.join(', ')}` : ''].filter(Boolean).join(' · ') ||
      `${RJ.length} offered, ${(IX.held || []).length} held; at most: side jerk ${most('sideJerk').toFixed(2)} m/s³, the wheel ${Math.round(most('wheelRate'))}°/s, ${most('perMin').toFixed(1)} swings a minute, over ${most('over').toFixed(2)} m/s, lean ${most('lean').toFixed(2)} m/s²`);
  }
  const JUMP = { acc: 3.0, sideJerk: 3.0, secs: 5 }, WORDS = /^(Lái tới|Tới ngay|Tới nơi|Mốc|Sang năm \d{4} ở đó|Vào .+|Ra ngoài|Sang .+)$/;
  const { page, logs } = await open({ width: 390, height: 844 }, true);
  await page.evaluate(footHelpers, STANDS);
  const { insideOnly } = await import('../../engine/atlas.js'), INNER0 = ATL.places.filter(p => p.region === 'south-bay' && insideOnly(p)).map(p => ({ id: p.id, scene: p.inside[0].scene, visits: [p.times[0], p.times[p.times.length - 1]].map(t => t.from) }));   // (its first visit and its last: asked for two days after each)
  const A = await page.evaluate(async inner => {
    const W = window.__world, T = window.__t, out = {}; await W.loadAll();
    document.getElementById('go').click(); for (let k = 0; k < 60; k++) W.step(0.05);
    W.panel(true, 'near'); const S = W.panelState();
    out.tabs = [...document.querySelectorAll('#panel [data-tab]')].map(b => b.textContent);
    out.rows = S.rows; out.built = W.atlas().places.filter(p => p.level >= 1).map(p => p.id); W.panel(false);
    out.inner = inner.map(q => ({ ...q, buttons: (out.rows.find(r => r.id === q.id) || { buttons: [] }).buttons, links: [] })); { const was = W.when(); for (const q of out.inner) for (const v of q.visits) { W.setWhen(new Date(Date.parse(v) + 2 * 864e5).toISOString().slice(0, 10)); W.panel(true, 'near'); { const a = document.querySelector(`#panel .go-row[data-place="${q.id}"] a.go-btn`); if (a) q.links.push(a.getAttribute('href')); } W.panel(false); } W.setWhen(was); }
    // never shut in: from each state the one button opens the panel, and it offers a way on (a button in a row; years to go to)
    const states = {
      'in the car, driving': async () => { W.route('esa-att'); W.go(); for (let k = 0; k < 100; k++) W.step(0.05); },
      'arrived, on foot': async () => { await W.goTo('att'); },
      'inside anza-20606': async () => { W.setYear(2021); await W.goTo('anza-20606'); await W.enter('anza-20606', true); },
      'inside pho-hue-oi': async () => { await W.leave(true); await W.goTo('pho-hue-oi'); await W.enter('pho-hue-oi', true); },
      'the year 2015, on foot': async () => { await W.leave(true); W.setYear(2015); await new Promise(f => setTimeout(f, 1300)); await W.goTo('att'); },
      'inside esa-el-segundo-2015 (2015)': async () => { await W.goTo('extended-stay', { when: '2015-09-12' }); await W.enter('esa-el-segundo-2015', true); },   // (round 6: the room's door is there 17/8–26/9/2015)
    };
    out.ways = [];
    for (const [name, put] of Object.entries(states)) {
      await put(); W.step(1 / 60);
      const btn = T.box('b-where'); document.getElementById('b-where').click(); const P = W.panelState();
      const ways = P.rows.reduce((n, r) => n + r.buttons.length, 0); W.panel(true, 'time'); const years = document.querySelectorAll('#panel .go-year').length; W.panel(false);
      out.ways.push({ name, button: !!btn && btn[2] <= innerWidth && btn[3] <= innerHeight, open: P.open, ways, years, mode: W.mode(), here: W.atlas().here });
    }
    await W.leave(true);
    // straight there, to every spot of every built place, in a year with a car and in 2015
    const Th = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js'), ray = new Th.Raycaster();
    out.now = [];
    for (const y of [2019, 2015]) {
      W.setYear(y); await new Promise(f => setTimeout(f, 1300));
      for (const p of W.atlas().places.filter(p => p.level >= 1 && p.spots.length)) for (const sp of p.spots) {
        await W.goTo(p.id, { spot: sp.id }); await T.settle(1);
        const f = W.foot(), w = W.walks().find(x => x.id === (f && f.site)), car = W.myCar();
        const solid = W.scene().children.filter(o => o.name === 'tiles' || o.name.startsWith('site')), shown = o => { for (let q = o; q; q = q.parent) if (!q.visible) return false; return true; };
        ray.set(new Th.Vector3(f.x, f.y, f.z), new Th.Vector3(0, -1, 0)); ray.far = 3;
        const hit = ray.intersectObjects(solid, true).find(h => shown(h.object) && !h.object.isSprite && !h.object.isInstancedMesh);
        out.now.push({ y, place: p.id, spot: sp.id, mode: W.mode(), here: W.atlas().here, walk: !!f && f.walk, inArea: !!(w && f && T.inArea(w.area, f.x, f.z)) || !!(f && f.zone),   /* (a stall in a place's own car park lies in the walk zone round it, in no site's area) */ ground: hit ? +(hit.point.y - f.feet).toFixed(3) : null,
          car: car.visible, placeCar: p.spots.some(q => q.car), carDist: car.visible ? +Math.hypot(car.position.x - f.x, car.position.z - f.z).toFixed(2) : null, spotCar: !!sp.car });
      }
    }
    // the room of 2015: its door at the hotel is there in 2015, in and out again at the same spot; in 2019 it is not there
    await W.goTo('extended-stay', { when: '2015-09-12' }); const d15 = W.doors().find(d => d.id === 'esa-el-segundo-2015');
    const inn = await W.enter('esa-el-segundo-2015', true), I = W.inside(); await W.leave(true); const back = W.foot();
    W.setYear(2019); await new Promise(f => setTimeout(f, 1300)); const d19 = W.doors().find(d => d.id === 'esa-el-segundo-2015'), in19 = await W.enter('esa-el-segundo-2015', true);
    out.door = { open15: d15.open, inn, id: I && I.id, year: I && I.year, out: d15.out, back: back && [back.x, back.z, back.heading], open19: d19.open, in19 };
    // the panel is read standing: on foot nothing of the world steps while it is open
    // (counted in the page's frames as well as seconds — frames, not seconds, where the machine's speed would decide: with the
    // panel shut a frame on foot at Anza takes ~0.45 s in this headless browser (round 6, main the same), so 0.6 s held one
    // or two steps whatever the panel did. Open: 0.6 s and at least 10 frames; shut: 6 frames. Measured on built ground.)
    await W.goTo('anza-20606'); W.pause(false);
    for (let k = 0; k < 200 && (document.getElementById('fade').classList.contains('on') || !W.settledWithin(150)); k++) await new Promise(f => setTimeout(f, 100));
    const frames = async (n, ms) => { let k = 0; const t = performance.now(); await new Promise(done => { const each = () => { k++; if (k >= n && performance.now() - t >= ms) done(); else requestAnimationFrame(each); }; requestAnimationFrame(each); }); return k; };
    W.panel(true, 'near'); const c0 = W.clock(), nOpen = await frames(10, 600), c1 = W.clock();
    W.panel(false); const nShut = await frames(6, 0), c2 = W.clock(); W.pause(true);
    out.still = { open: +(c1 - c0).toFixed(3), shut: +(c2 - c1).toFixed(3), nOpen, nShut };
    return out;
  }, INNER0);
  const ids = A.rows.map(r => r.id), INNER = INNER0.map(q => q.id);
  ok('atlas · a place that is only its inside has one button, "Tới đó", to its inside\'s own page on the visit nearest to the moment', INNER.length === A.inner.length && INNER.includes('long-beach') && A.inner.every(q => q.buttons.join() === 'Tới đó' && q.links.length === 2 && q.links.every(h => h.startsWith(`/places/${q.scene}?at=`)) && q.links.every((h, i) => h.includes(`?at=${q.visits[i].slice(0, 7)}`))), JSON.stringify(A.inner));
  ok('atlas · the panel: four tabs in their order, one row a place (each built place once), the words fixed', A.tabs.join('|') === 'Quanh đây|Lúc khác|Vùng khác|Ký ức' && new Set(ids).size === ids.length && A.built.every(id => ids.includes(id)) && ids.length === A.built.length && A.rows.every(r => r.buttons.every(w => (INNER.includes(r.id) ? w === 'Tới đó' : WORDS.test(w)))),
    `${A.tabs.join(' · ')}; rows: ${A.rows.map(r => `${r.name}${r.badge ? ' [' + r.badge + ']' : ''} (${r.buttons.join(', ') || '—'})`).join(' · ')}`);
  ok('atlas · never shut in: from the cabin, on foot, inside each scene and on foot in 2015 the one button opens the panel and it offers a way on', A.ways.length === 6 && A.ways.every(w => w.button && w.open && w.ways > 0 && w.years >= 2),
    A.ways.map(w => `${w.name}: ${w.open ? 'open' : 'SHUT'}, ${w.ways} ways, ${w.years} years`).join(' · '));
  const nowBad = A.now.filter(n => !(n.mode === 'foot' && n.walk && n.inArea && n.ground !== null && Math.abs(n.ground) < 0.08 && (n.y === 2015 || !n.placeCar ? !n.car : /* (A2: a place with no stall of his — the FPT office, walked to — has none beside him in any year) */ n.car && (!n.spotCar || (n.carDist > 2.5 && n.carDist < 8)))));
  ok('atlas · Tới ngay to every spot of every built place: on foot, on the ground, inside the walk area; the car beside him in a year with a car, none in 2015', A.now.length >= 16 && nowBad.length === 0,
    (nowBad.length ? 'NOT: ' + nowBad.map(n => `${n.y} ${n.place}/${n.spot} (${n.mode}, walk ${n.walk}, in area ${n.inArea}, ground ${n.ground}, car ${n.car} ${n.carDist ?? ''})`).join('; ') + ' · ' : '') + `${A.now.length} arrivals; car ${A.now.filter(n => n.y === 2019 && n.spotCar).map(n => n.carDist + ' m').join(', ')} off`);
  ok('atlas · the room of 2015: its door at the hotel is there in 2015 — in, and out again where it lets out; in 2019 it is not there', A.door.open15 && A.door.inn && A.door.id === 'esa-el-segundo-2015' && A.door.year === 2015 && Math.hypot(A.door.back[0] - A.door.out[0], A.door.back[1] - A.door.out[1]) < 0.3 && !A.door.open19 && !A.door.in19,
    `in: ${A.door.id} (${A.door.year}); out at ${A.door.back.map(v => v.toFixed(2)).join(', ')} for ${A.door.out.join(', ')}; 2019: ${A.door.open19 ? 'OPEN' : 'no door'}`);
  ok('atlas · while the panel is open on foot nothing of the world steps', A.still.open === 0 && A.still.shut > 0.1, `${A.still.open} s of the world's clock in ${A.still.nOpen} frames (0.6 s at least) with it open, ${A.still.shut} s in ${A.still.nShut} frames with it shut`);

  /* the tab Ký ức (C7): the hub's events of the year; one that was at a built place says where and has "Tới đó" */
  {
    const { memoriesOf, memoryDay } = await import('../../engine/memories.js'), { whenOf } = await import('../../engine/atlas.js'), placeOf = id => ATL.places.find(p => p.id === id), here = memoriesOf('south-bay'), inOnly = m => !(placeOf(m.place).spots || []).length && placeOf(m.place).id !== 'gardena-2112';
    const ev = memoriesOf('south-bay').find(m => m.hub === 'event' && m.place === 'pho-hue-oi'), hot = memoriesOf('south-bay').find(m => m.hub === 'event' && m.place === 'extended-stay'), cafe = memoriesOf('south-bay').find(m => m.place === 'seven-leaves-torrance');
    const { page, logs } = await open({ width: 390, height: 844 }, true, { query: '?at=2021-06-10T08:00' }); let asked = 0; const other = [];
    await page.route(/angels-islands-api/, r => { const u = r.request().url(); if (/\/api\/events$/.test(u)) { asked++; return r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify([{ id: ev.id, title: 'Sự kiện thử A', kind: 'TRIP', startAt: '2021-08-14T00:00:00', summary: 'KHÔNG ĐƯỢC HIỆN' }, { id: '00000000-0000-0000-0000-000000000001', title: 'Sự kiện thử B', kind: 'OTHER', startAt: '2021-07-03T00:00:00' }]) }); } other.push(u); return r.abort(); });
    await page.evaluate(() => { document.getElementById('go').click(); const W = window.__world; W.pause(true); W.panel(true, 'near'); W.panel(true, 'time'); }); const before = asked;
    await page.evaluate(() => window.__world.panel(true, 'memories')); await page.waitForFunction(() => document.querySelectorAll('#panel .go-mem').length > 0, null, { timeout: 20000 });
    const read = () => page.evaluate(() => ({ lead: document.querySelector('#panel .go-lead').textContent, text: document.querySelector('#panel .go-body').textContent, buttons: [...document.querySelectorAll('#panel .go-body button, #panel .go-body .go-btn')].map(b => b.textContent), rows: [...document.querySelectorAll('#panel .go-body .go-row')].map(li => ({ m: li.dataset.memory || null, name: li.querySelector('b').textContent, line: li.querySelector('.go-mem span').textContent, href: li.querySelector('.go-mem').getAttribute('href'), act: [...li.querySelectorAll('.go-btn')].map(b => [b.textContent, b.tagName]) })) }));
    const L = await read(); await page.evaluate(() => { const W = window.__world; W.panel(false); W.panel(true, 'memories'); W.panel(true, 'near'); W.panel(true, 'memories'); });
    const A = L.rows.find(r => r.name === 'Sự kiện thử A'), B = L.rows.find(r => r.name === 'Sự kiện thử B');
    ok('Ký ức: an event that was at a place says it and has "Tới đó"; one that is tied to none stays the link to the hub it was', !!A && A.m === ev.id && A.line.includes('Phở Huế Ơi') && A.act.length === 1 && A.act[0][0] === 'Tới đó' && !!B && !B.m && B.act.length === 0 && [A, B].every(r => /\/memories\/events\/[0-9a-f-]{36}$/.test(r.href)), JSON.stringify([A, B]));
    const others = here.filter(m => m.hub !== 'event' && memoryDay(m).startsWith('2021')), shown = L.rows.filter(r => r.m && r.m !== ev.id);   // (an album of several days may have been at two places: a row for each)
    ok('Ký ức: a tied episode or album that no event tells is a row by its place\'s name and its day, with "Tới đó" and its link; the rows stand by date', others.length > 0 && others.every(m => { const r = shown.find(q => q.m === m.id && q.name === placeOf(m.place).short); return r && r.line === memoryDay(m).split('-').reverse().join('/') && r.act.length === 1 && r.act[0][0] === 'Tới đó'; }) && L.rows.map(r => r.line.slice(0, 10).split('/').reverse().join('-')).every((d, i, a) => !i || a[i - 1] <= d), `${others.length} tied, ${shown.length} rows shown: ` + JSON.stringify(shown).slice(0, 400));
    ok('Ký ức: the line over the list is true and has no new word; the only buttons are "Ngẫu nhiên" and "Tới đó"; nothing of an event but its title, kind and day is shown', L.lead === 'Bấm để mở trong Sonic Hub' && L.buttons.every(b => b === 'Ngẫu nhiên' || b === 'Tới đó') && !L.text.includes('KHÔNG ĐƯỢC HIỆN'), L.lead);
    ok('Ký ức: the hub is asked for the list once, and only when the tab is opened; nothing else is asked of it', before === 0 && asked === 1 && other.length === 0, `before ${before}, after ${asked}; other ${other.slice(0, 2).join(' ')}`);
    const land = async tap => { await page.evaluate(tap); await page.waitForTimeout(1500); return page.evaluate(() => { const W = window.__world; return { mode: W.mode(), here: W.atlas().here, when: W.when(), hour: W.moment(), open: W.panelState().open, pressed: [...document.querySelectorAll('#hours button')].filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.id) }; }); };
    const a = await land(`document.querySelector('#panel [data-memory="${ev.id}"] .go-btn').click()`);
    ok('Ký ức: "Tới đó" puts him at that place on that day, in that part of the day (14/8/2021 14:36: before 16:00, the morning\'s light)', a.mode === 'foot' && a.here === 'pho-hue-oi' && a.when === '2021-08-14' && whenOf(ev.at, -14).hour === 14 && a.pressed.join() === 'h-sang' && !a.open, JSON.stringify(a));
    await page.evaluate(() => { const W = window.__world; W.setYear(2015); W.panel(true, 'memories'); });
    const h = await land(`document.querySelector('#panel [data-memory="${hot.id}"] .go-btn, #panel .go-body .go-acts .go-btn').click()`), tied15 = here.filter(m => m.place === 'extended-stay');
    ok('Ký ức: in 2015 the same, at the hotel, on a day of a memory of that place', h.mode === 'foot' && h.here === 'extended-stay' && tied15.some(m => memoryDay(m) === h.when), JSON.stringify(h));
    // an inside-only place: its own page, at that very moment
    await page.evaluate(() => { const W = window.__world; W.setYear(2020); W.panel(true, 'memories'); }); const C = (await read()).rows.find(r => r.m === cafe.id && r.name === placeOf(cafe.place).short);   // (an album of a day at two places is a row at each)
    ok('Ký ức: a memory at a place that is only its inside is listed there too', !!cafe && !!C && C.name === '7 Leaves Cafe', JSON.stringify(C));
    // Ngẫu nhiên: one of the tied ones, whichever the dice say
    const spots = here.filter(m => !inOnly(m)), out = [];
    for (let i = 0; i < 24 && out.length < 4; i++) { const q = ((i * 7) % 24 + 0.5) / 24, want = here[Math.floor(q * here.length)]; if (inOnly(want)) continue; await page.evaluate(q => { const W = window.__world; W.panel(true, 'memories'); window.__r = Math.random; Math.random = () => q; }, q); const g = await land(`document.querySelector('#panel .go-rand').click(); Math.random = window.__r`); out.push([want.place, memoryDay(want), g.here, g.when]); }
    ok('Ký ức: "Ngẫu nhiên" lands at a memory that was at a place, on its day', spots.length > 0 && out.length === 4 && out.every(o => o[0] === o[2] && o[1] === o[3]), JSON.stringify(out));
    // … and at a place that is only its inside it opens that page at the very moment (the café's album; the page itself is not fetched here)
    let went = null; await page.route(/\/places\/seven-leaves-torrance\?/, r => { went = r.request().url(); return r.abort(); });
    await page.evaluate(q => { const W = window.__world; W.panel(true, 'memories'); const was = Math.random; Math.random = () => q; document.querySelector('#panel .go-rand').click(); Math.random = was; }, (here.indexOf(cafe) + 0.5) / here.length); await page.waitForTimeout(800);
    ok('Ký ức: "Ngẫu nhiên" at a place that is only its inside opens its own page at the memory\'s moment', !!went && new URL(went).searchParams.get('at') === cafe.at, went);
    ok('Ký ức: no errors', logs.length === 0, logs.slice(0, 3).join(' | ')); await page.context().close();
  }
  /* fast-forward: 500 m at a time down the long way home, then every checkpoint of the route */
  const J = await page.evaluate(async JUMP => {
    const W = window.__world, D = W.drive(), st = D.state; await W.route('att-anza-1a'); W.go(); W.setView('cabin'); for (let k = 0; k < 60; k++) W.step(0.05);
    const R = D.route, idx = s => { let i = 0; while (i < R.n - 2 && R.s[i + 1] <= s) i++; return i; };
    const watch = from => {
      const o = { from: Math.round(from), land: Math.round(st.s), v: +st.v.toFixed(1), acc: 0, side: 0, band: 0, red: [], stop: [] };
      let pv = st.v, pSide = st.v * st.v * Math.tan(st.wheel / 14.6) / 2.775, prev = st.s; const stopMin = {};
      for (let k = 0; k < JUMP.secs / 0.05 && st.phase !== 'arrived'; k++) {
        W.step(0.05); const a = (st.v - pv) / 0.05; o.acc = Math.max(o.acc, Math.abs(a)); pv = st.v;
        const push = st.v * st.v * Math.tan(st.wheel / 14.6) / 2.775; if (st.v > 8) o.side = Math.max(o.side, Math.abs(push - pSide) / 0.05); pSide = push;
        const i = idx(st.s); o.band = Math.max(o.band, st.lat - R.hi[i], R.lo[i] - st.lat);
        for (const c of R.ctl) {
          if (c.kind === 1 && st.s > c.at - 2.5 && st.s < c.at + 1) stopMin[c.at] = Math.min(stopMin[c.at] ?? 99, st.v);
          if (c.kind === 0 && prev < c.at + 0.6 && st.s >= c.at + 0.6 && W.signal(c.junction, c.group, W.clock()) === 0) o.red.push(Math.round(c.at));
        }
        prev = st.s;
      }
      o.stop = Object.entries(stopMin).filter(([at, v]) => v > 0.3 && st.s > +at + 1).map(([at]) => Math.round(+at)); o.acc = +o.acc.toFixed(2); o.side = +o.side.toFixed(2); o.band = +o.band.toFixed(3);
      return o;
    };
    const jumps = [];
    for (let k = 0; k < 24 && st.s < R.length - 600; k++) { const from = st.s; await W.jump(500, true); jumps.push(watch(from)); }
    await W.route('att-anza-1a'); W.go(); for (let k = 0; k < 20; k++) W.step(0.05);
    const cps = W.checkpoints(), at = [];
    for (const c of cps) { await W.jumpTo(c.s, true); const landed = st.s; at.push({ name: c.name, end: !!c.end, s: Math.round(c.s), landed: +(landed - c.s).toFixed(2), ...watch(landed) }); if (st.phase === 'arrived') break; }
    // the buttons: shown while driving, and "Tua 500 m" moves the car on
    await W.route('esa-att'); W.go(); for (let k = 0; k < 40; k++) W.step(0.05); W.step(1 / 60);
    const shown = !document.getElementById('b-ff').hidden && !document.getElementById('b-marks').hidden, s0 = st.s; document.getElementById('b-ff').click(); await new Promise(f => setTimeout(f, 700));
    document.getElementById('b-marks').click(); const marks = [...document.querySelectorAll('#marks button')].map(b => b.textContent);
    return { jumps, cps, at, length: R.length, button: { shown, moved: Math.round(st.s - s0), marks } };
  }, JUMP);
  const all = [...J.jumps, ...J.at], badJ = all.filter(j => j.acc > JUMP.acc || j.side > JUMP.sideJerk || j.band > 0.01 || j.red.length || j.stop.length);
  ok(`atlas · fast-forward: for ${JUMP.secs} s after each jump the car drives as a car — braking and pulling away within ${JUMP.acc} m/s², the sideways push growing by ${JUMP.sideJerk} m/s³ at most, in its lane's band, no red light or stop sign passed`,
    J.jumps.length >= 15 && badJ.length === 0,
    (badJ.length ? 'NOT: ' + badJ.map(j => `from ${j.from} m to ${j.land} m at ${j.v} m/s: ${j.acc} m/s², ${j.side} m/s³, band ${j.band}${j.red.length ? ', red at ' + j.red : ''}${j.stop.length ? ', stop sign passed at ' + j.stop : ''}`).join('; ') + ' · ' : '') +
    `${J.jumps.length} jumps of 500 m and ${J.at.length} to checkpoints: at most ${Math.max(...all.map(j => j.acc)).toFixed(2)} m/s² and ${Math.max(...all.map(j => j.side)).toFixed(2)} m/s³`);
  const inOrder = J.cps.every((c, i) => !i || c.s > J.cps[i - 1].s) && J.cps.length >= 4 && J.cps[J.cps.length - 1].end && J.cps.every(c => c.name);
  ok('atlas · the checkpoints of a route: where the street\'s name changes, in order, and the end; a tap lands there and drives on', inOrder && J.at.every(a => Math.abs(a.landed) < 1 || a.end) && J.button.shown && J.button.moved > 400 && J.button.marks.length >= 1,
    `${J.cps.map(c => `${c.name} ${(c.s / 1000).toFixed(1)} km`).join(' → ')}; "Tua 500 m" moved the car ${J.button.moved} m; Mốc lists ${J.button.marks.length}`);
  ok('atlas · no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();

  /* the address: a place at a moment (README "Addresses") */
  for (const [q, want] of [['?at=2021-08-15T04:40&to=pho-hue-oi&spot=truoc-quan', { year: 2021, here: 'pho-hue-oi', spot: 'truoc-quan', car: true, site: 'hueoi-2021' }], ['?at=2015-09-12T23:47&to=att', { year: 2015, here: 'att', spot: 'cua-toa-nha', car: false, site: 'walk-imperial' }]]) {
    const { page: pg, logs: lg } = await open({ width: 390, height: 844 }, true, { query: q });
    const r = await pg.evaluate(() => { const W = window.__world, f = W.foot(); return { year: W.year(), here: W.atlas().here, mode: W.mode(), site: f && f.site, car: W.myCar().visible, intro: document.documentElement.classList.contains('intro') && getComputedStyle(document.getElementById('intro')).display !== 'none', at: location.search, era: document.documentElement.dataset.era, title: document.querySelector('#name h1').textContent, sub: document.querySelector('#name p').textContent }; });
    { const p = ATL.places.find(p => p.id === want.here), s = p.spots.find(s => s.id === want.spot); ok(`atlas · the address ${q}: the line under the title says the spot's own address, or the place's when it has none`, r.sub === (s.address || p.address) && (want.here !== 'att' || s.address !== p.address), `"${r.sub}"`); }
    ok(`atlas · the address ${q}: he stands there at that moment`, r.year === want.year && r.here === want.here && r.mode === 'foot' && r.site === want.site && r.car === want.car && !r.intro && /[?&]at=/.test(r.at) && r.title.includes(String(want.year)),
      `${r.title}; ${r.here} on foot at ${r.site}, car ${r.car ? 'beside him' : 'none'}, paper of ${r.era}; address now ${r.at}`);
    ok(`atlas · the address ${q}: no errors`, lg.length === 0, lg.slice(0, 3).join(' | '));
    await pg.context().close();
  }
}

/* ── moment (worker moment, round 6): the session's moment is a DATE, and how he goes is the atlas's `ways`. Expected,
   stated before measuring: at ?at=2019-04-10T08:00 (his day 9/4/2019) the hotel is of now and 20606 Anza is under
   "Lúc khác"; at ?at=2019-10-20T08:00 (19/10/2019) the other way round; the Camry is his at both — the first by the
   guessed time, said "(đoán)" — and in 2015 none; "Tới lúc đó" lands on that time's first day and the address says so;
   setYear goes to the first day in that year of the place he is at, else of any place of the region; a route is
   offered only when a way of its kind is his then. And the helpers' own test on a made-up atlas (tools/atlas-test.mjs). ── */
{
  const { runAtlasTest } = await import('../../tools/atlas-test.mjs'), AH = await import('../../engine/atlas.js');
  const T = await runAtlasTest();
  ok(`moment · the atlas's helpers on a made-up atlas (tools/atlas-test.mjs): ${T.total} cases`, T.failed.length === 0 && T.total >= 20, T.failed.length ? 'NOT: ' + T.failed.map(f => f.name).join(' · ') : `${T.pass}/${T.total}`);
  const look = () => {
    const W = window.__world, A = W.atlas(); W.panel(true, 'time');
    const times = [...document.querySelectorAll('#panel .go-time')].map(li => ({ when: li.dataset.when, on: li.classList.contains('on'), badge: (li.querySelector('.go-badge') || {}).textContent || '', btn: [...li.querySelectorAll('.go-btn')].map(b => b.textContent), small: (li.querySelector('.go-what small') || {}).textContent || '' }));
    const ways = [...document.querySelectorAll('#panel .go-car')].map(p => p.textContent), chips = document.querySelectorAll('#panel .go-year').length;
    W.panel(true, 'near'); const rows = W.panelState().rows, div = [...document.querySelectorAll('#panel .go-div')].map(p => p.textContent); W.panel(false);
    return { when: W.when(), year: W.year(), here: A.here, car: A.car, ways: A.ways, mode: W.mode(), carShown: W.myCar().visible, active: Object.fromEntries(A.places.map(p => [p.id, p.active])),
      routes: Object.fromEntries(A.places.map(p => [p.id, p.routes.map(r => r.kind + ':' + r.id)])), times, waysSaid: ways, chips, rows, div, title: document.querySelector('#name h1').textContent, at: new URLSearchParams(location.search).get('at') };
  };
  const row = (L, id) => L.rows.find(r => r.id === id) || {};
  // 4/2019, at the hotel, in the car at the start of the region's start route (read before he sets off: then he is at the hotel)
  const { page, logs } = await open({ width: 390, height: 844 }, true, { query: '?at=2019-04-10T08:00' });
  const apr = await page.evaluate(look);
  await page.evaluate(() => document.getElementById('go').click());
  ok('moment · 4/2019: the hotel is of now, 20606 Anza is under "Lúc khác" with "Sang 4/2019 ở đó" (he had the room from 28/4); the title says the month',
    apr.when === '2019-04-09' && apr.here === 'extended-stay' && apr.active['extended-stay'] && !apr.active['anza-20606'] && row(apr, 'anza-20606').dim && JSON.stringify(row(apr, 'anza-20606').buttons) === '["Sang 4/2019 ở đó"]' && apr.div.includes('Lúc khác') && apr.title === 'South Bay · 4/2019',
    `${apr.when}, ${apr.title}: ${apr.rows.map(r => `${r.name}${r.dim ? ' (lúc khác)' : ''} [${r.buttons.join(', ')}]`).join(' · ')}`);
  ok('moment · 4/2019: the Camry is his by the guessed time, said "(đoán)"; Lúc khác has the hotel\'s two times, the one of now marked, the other "Tới lúc đó"',
    apr.car && apr.ways.some(w => w.kind === 'car' && w.guess) && apr.waysSaid.join() === 'Camry đen · 3–9/2019 (đoán)' && apr.times.length === 2 && apr.times.filter(t => t.on).length === 1 && apr.times.find(t => t.on).badge === 'đang ở lúc này' && JSON.stringify(apr.times.find(t => !t.on).btn) === '["Tới lúc đó"]' && apr.times.find(t => t.on).small !== '' && apr.chips >= 2,
    `${apr.waysSaid.join(' / ')}; times: ${apr.times.map(t => `${t.when}${t.on ? ' [' + t.badge + ']' : ' [' + t.btn.join() + ']'}${t.small ? ' (' + t.small + ')' : ''}`).join(' · ')}`);
  ok('moment · 4/2019: routes are offered by the car that is his (the hotel → AT&T, a car\'s)', (apr.routes.att || []).includes('car:esa-att') && row(apr, 'att').buttons.includes('Lái tới'), JSON.stringify(apr.routes));
  // "Tới lúc đó" on the 2015 time: that time's first day, on foot (no car is his then), the address says so
  const jumped = await page.evaluate(async () => {
    const W = window.__world; W.panel(true, 'time'); const b = [...document.querySelectorAll('#panel .go-time')].find(li => !li.classList.contains('on')).querySelector('[data-do="when"]'); b.click();
    for (let k = 0; k < 80 && (document.getElementById('fade').classList.contains('on') || W.mode() !== 'foot'); k++) await new Promise(f => setTimeout(f, 100));
    W.panel(false); return true;
  });
  const y15 = await page.evaluate(look), back15 = AH.whenOf(y15.at, -14);
  ok('moment · "Tới lúc đó": on 17/8/2015, the address says so, he stands on foot at the hotel (no car is his then), no route offered, "Lúc này chưa có xe: đi bộ"',
    jumped && y15.when === '2015-08-17' && back15 && back15.when === '2015-08-17' && y15.mode === 'foot' && !y15.carShown && !y15.car && y15.here === 'extended-stay' && Object.values(y15.routes).every(r => !r.length) && y15.waysSaid.join() === 'Lúc này chưa có xe: đi bộ' && y15.ways.map(w => w.kind).sort().join() === 'foot,scooter' /* (A2: the scooter is a way of going, there in every year of the region: the atlas's row) */ && y15.title === 'South Bay · 8/2015',
    `${y15.when}; address ${y15.at} (his day ${back15 && back15.when}); ${y15.mode}, car ${y15.carShown ? 'SHOWN' : 'none'}; ${y15.waysSaid.join(' / ')}`);
  // setYear's rule
  const sy = await page.evaluate(async () => {
    const W = window.__world, out = {};
    W.setYear(2019); out.hotel19 = W.when();                                         // the hotel's first day in 2019
    await W.goTo('anza-20606', { when: '2019-10-19' }); W.setYear(2015); out.anza15 = W.when();   // Anza has none in 2015: the region's first (AT&T, 8/2015)
    W.setYear(2020); out.anza20 = W.when(); return out;
  });
  ok('moment · setYear: the first day in that year of the place he is at; else of any place of the region', sy.hotel19 === '2019-03-01' && sy.anza15 === '2015-08-01' && sy.anza20 === '2020-01-01', JSON.stringify(sy));
  ok('moment · 4/2019 page: no errors', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
  // 10/2019, at the garage (the start route's hotel is not of then: on foot at the first place of then)
  const { page: p2, logs: l2 } = await open({ width: 390, height: 844 }, true, { query: '?at=2019-10-20T08:00' });
  await p2.evaluate(() => document.getElementById('go').click());
  const oct = await p2.evaluate(look);
  ok('moment · 10/2019: 20606 Anza is of now and the hotel under "Lúc khác" ("Sang 3/2019 ở đó"); the Camry his, not a guess; a drive home offered',
    oct.when === '2019-10-19' && oct.active['anza-20606'] && !oct.active['extended-stay'] && row(oct, 'extended-stay').dim && JSON.stringify(row(oct, 'extended-stay').buttons) === '["Sang 3/2019 ở đó"]' && !row(oct, 'anza-20606').dim &&
    oct.car && oct.ways.some(w => w.kind === 'car' && !w.guess) && oct.waysSaid.join() === 'Camry đen · 10/2019–12/2022' && (oct.routes['anza-20606'] || []).some(r => r.startsWith('car:')) && row(oct, 'anza-20606').buttons.includes('Lái tới') && oct.title === 'South Bay · 10/2019',
    `${oct.when} at ${oct.here} (${oct.mode}): ${oct.rows.map(r => `${r.name}${r.dim ? ' (lúc khác)' : ''} [${r.buttons.join(', ')}]`).join(' · ')}; ${oct.waysSaid.join(' / ')}`);
  // "Sang 3/2019 ở đó": straight to the hotel on that day
  const went = await p2.evaluate(async () => { const W = window.__world; W.panel(true, 'near'); document.querySelector('#panel [data-do="when-go"][data-place="extended-stay"]').click();
    for (let k = 0; k < 80 && (document.getElementById('fade').classList.contains('on') || W.atlas().here !== 'extended-stay'); k++) await new Promise(f => setTimeout(f, 100));
    return { when: W.when(), here: W.atlas().here, car: W.myCar().visible, at: new URLSearchParams(location.search).get('at') }; });
  ok('moment · "Sang 3/2019 ở đó": at the hotel on 1/3/2019, the car beside him (his by the guess), the address says so', went.when === '2019-03-01' && went.here === 'extended-stay' && went.car && AH.whenOf(went.at, -14).when === '2019-03-01', JSON.stringify(went));
  ok('moment · 10/2019 page: no errors', l2.length === 0, l2.slice(0, 3).join(' | '));
  await p2.context().close();
}

/* ── the black between two places (engine/world/app.js: fadeThen, liftFade), with the page's own frames running, as he
   has it. A jump may be kilometres — straight to a place, to a checkpoint, to the end of a drive. Stated before
   measuring: when the black lifts, every square within 150 m of him is built and there is ground under him (or the wait
   ran its 6 s); it lifts within 3 frames of that being so, not later; and a black that lasts carries its words, by the
   style's own clock (2 s after it began). (Frames, not seconds, where the machine's speed would decide.) ── */
{
  const { page, logs } = await open({ width: 390, height: 743 }, true, { dpr: 2, pause: false });
  await page.evaluate(() => document.getElementById('go').click()); await page.waitForTimeout(1500);
  const watch = what => page.evaluate(async what => {
    const W = window.__world, T = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js');
    const fade = document.getElementById('fade'), ray = new T.Raycaster(), down = new T.Vector3(0, -1, 0), st = W.drive().state;
    const shown = o => { for (let q = o; q; q = q.parent) if (!q.visible) return false; return true; };
    const where = () => (W.mode() === 'foot' ? W.foot() : st);
    const ground = () => { const f = W.mode() === 'foot' ? W.foot() : null, x = f ? f.x : st.x, y = f ? f.y : st.y + 1.5, z = f ? f.z : st.z;
      ray.set(new T.Vector3(x, y + 0.3, z), down); ray.far = 3.2;
      return !!ray.intersectObjects(W.scene().children.filter(o => o.name === 'tiles' || o.name.startsWith('site')), true).find(h => shown(h.object) && !h.object.isInstancedMesh && !h.object.isSprite); };
    while (fade.classList.contains('on')) await new Promise(f => setTimeout(f, 30));          // (an earlier black is over)
    const from = where(), fx = from.x, fz = from.z, t0 = performance.now();
    let frame = 0, on = -1, off = -1, nearAt = -1, nearFrame = -1, offFrame = -1, said = false, at = null, far = 0, done = false;
    const each = () => {                                                                        // once a frame, after the page's own frame
      frame++; const t = performance.now() - t0, isOn = fade.classList.contains('on');
      if (isOn && on < 0) on = t;
      if (isOn && !said) { const cs = getComputedStyle(fade.querySelector('span')); said = cs.animationName === 'fade-say' && cs.animationDelay === '2s' ? fade.querySelector('span').textContent : false; }
      const now = where(), moved = Math.hypot(now.x - fx, now.z - fz) > 100;
      if (on >= 0 && moved && nearFrame < 0 && W.settledWithin(150) && ground()) { nearAt = t; nearFrame = frame; }
      if (on >= 0 && !isOn && off < 0) { off = t; offFrame = frame; far = Math.hypot(now.x - fx, now.z - fz); at = { near: W.settledWithin(150), ground: ground(), mode: W.mode() || 'wheel' }; done = true; }
      if (!done && t < 20000) requestAnimationFrame(each); else done = true;
    };
    if (what === 'anza') W.goTo('anza-20606'); else if (what === 'att') W.goTo('att'); else if (what === 'skip') W.skip(); else if (what === 'mark') W.jumpTo(st.s + 6000);
    requestAnimationFrame(each);
    while (!done) await new Promise(f => setTimeout(f, 50));
    return { what, on, off, nearAt, said, at, far, black: (off - on) / 1000, frames: offFrame, after: nearFrame < 0 ? null : offFrame - nearFrame, fps: frame / ((performance.now() - t0) / 1000) };
  }, what);
  const seen = [];
  seen.push(await watch('anza')); await page.waitForTimeout(1200);
  seen.push(await watch('att')); await page.waitForTimeout(1200);
  await page.evaluate(() => window.__world.goTo('anza-20606', { by: 'drive' })); await page.waitForTimeout(2600);
  seen.push(await watch('mark')); await page.waitForTimeout(1500);
  seen.push(await watch('skip'));
  const words = { anza: 'Tới ngay, the hotel → 20606 Anza Ave', att: 'Tới ngay, Anza → Khu AT&T', mark: 'a checkpoint 6 km on', skip: 'Tới nơi, to the end of the drive' };
  const capped = j => j.black >= 6.4, fine = j => j.off > 0 && j.far > 500 && ((j.at.near && j.at.ground) || capped(j)), tight = j => capped(j) || (j.after !== null && j.after <= 3), told = j => j.said === 'Đang tới…';
  ok('the black between two places lifts on ground that is built — every square within 150 m of him, and what is under him — after every far jump', seen.length === 4 && seen.every(fine),
    seen.map(j => `${words[j.what]} (${(j.far / 1000).toFixed(1)} km): black ${j.black.toFixed(2)} s in ${j.frames} frames (${j.fps.toFixed(0)} a second here), ${j.at ? `${j.at.near ? 'built round him' : 'NOT built round him'}, ${j.at.ground ? 'ground under him' : 'NO ground'}, ${j.at.mode}` : 'never lifted'}`).join(' · '));
  ok('… it lifts within 3 frames of that being so, and a black that lasts 2 s carries its words', seen.every(tight) && seen.every(told),
    seen.map(j => `${j.what}: ${capped(j) ? 'the wait ran out' : j.after === null ? 'never built before the lift' : j.after + ' frames after'}; its words ${j.said ? '"' + j.said + '" after 2 s' : 'MISSING'}`).join(' · '));
  ok('the black between two places: no errors', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}

/* ── the other cars (A3; traffic-checks.mjs): on the page; then, the browser gone, many minutes of them by the machine ── */
await CARS.onPage(ok, open);
await browser.close(); CARS.offPage(ok);
const bad = results.filter(r => !r).length;
console.log((bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`) + (ONLY.length ? ` (only the routes ${ONLY.join(', ')} were driven)` : '') + (WALKS.length ? ` (on foot only: ${WALKS.join(', ')})` : ''));
process.exit(bad ? 1 : 0);
