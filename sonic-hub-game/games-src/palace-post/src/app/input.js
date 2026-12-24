/* Hands: keys, a gamepad, or thumbs on glass. read() gives what the game wants to know, twice a frame if asked; press()
   says once for every press what a menu wants to know (ok, back, left, right, up, down, pause). */
const KEYS = { ArrowLeft: 'l', KeyA: 'l', ArrowRight: 'r', KeyD: 'r', ArrowUp: 'u', KeyW: 'u', ArrowDown: 'd', KeyS: 'd', Space: 'jump', KeyZ: 'jump', KeyK: 'jump', KeyC: 'jump', ShiftLeft: 'act', ShiftRight: 'act', KeyX: 'act', KeyJ: 'act' };
const MENU = { ArrowLeft: 'left', KeyA: 'left', ArrowRight: 'right', KeyD: 'right', ArrowUp: 'up', KeyW: 'up', ArrowDown: 'down', KeyS: 'down', Space: 'ok', Enter: 'ok', NumpadEnter: 'ok', KeyZ: 'ok', KeyK: 'ok', Escape: 'back', KeyP: 'pause', Backspace: 'back' };

export class Input {
  constructor(root) {
    this.k = {}; this.q = []; this.pad = {}; this.was = {}; this.touch = { x: 0, y: 0, id: null, jump: false, act: false }; this.alwaysRun = false; this.used = matchMedia('(pointer: coarse)').matches ? 'touch' : 'keys'; this.onUsed = () => {};
    addEventListener('keydown', e => { if (e.target.closest && e.target.closest('input, textarea')) return; const g = KEYS[e.code], m = MENU[e.code]; if (!g && !m) return; if (e.ctrlKey || e.metaKey || e.altKey) return; if (e.target.closest && e.target.closest('button, a') && (e.code === 'Enter' || e.code === 'Space')) return; e.preventDefault(); this.use('keys'); if (e.repeat) return; if (g) this.k[e.code] = g; if (m) this.q.push(m); });
    addEventListener('keyup', e => { delete this.k[e.code]; }); addEventListener('blur', () => { this.k = {}; this.lift(); }); document.addEventListener('visibilitychange', () => { this.k = {}; this.lift(); });
    this.glass(root);
  }
  use(w) { if (this.used !== w) { this.used = w; this.onUsed(w); } }
  /** thumbs: anywhere on the left is a stick that starts where it is touched; two buttons on the right */
  glass(root) {
    const T = this.touch, zone = root.querySelector('.stick'), nub = root.querySelector('.nub'), base = root.querySelector('.base'), R = 46;
    const move = e => { const dx = e.clientX - T.ox, dy = e.clientY - T.oy, d = Math.hypot(dx, dy); if (d > R * 1.5) { T.ox += dx * (1 - R * 1.5 / d); T.oy += dy * (1 - R * 1.5 / d); } T.x = Math.max(-1.5, Math.min(1.5, (e.clientX - T.ox) / R)); T.y = Math.max(-1.5, Math.min(1.5, (e.clientY - T.oy) / R)); base.style.transform = `translate(${T.ox}px,${T.oy}px)`; nub.style.transform = `translate(${T.ox + Math.max(-1, Math.min(1, T.x)) * R * 0.8}px,${T.oy + Math.max(-1, Math.min(1, T.y)) * R * 0.8}px)`; };
    zone.addEventListener('pointerdown', e => { if (T.id !== null) return; e.preventDefault(); this.use('touch'); T.id = e.pointerId; try { zone.setPointerCapture(e.pointerId); } catch (_) { /* a made-up pointer */ } T.ox = e.clientX; T.oy = e.clientY; zone.classList.add('on', 'known'); move(e); });
    zone.addEventListener('pointermove', e => { if (e.pointerId === T.id) move(e); }); const up = e => { if (e.pointerId === T.id) this.lift(); }; zone.addEventListener('pointerup', up); zone.addEventListener('pointercancel', up);
    for (const [sel, name] of [['.b-jump', 'jump'], ['.b-act', 'act']]) { const b = root.querySelector(sel), ids = new Set(), set = () => { T[name] = ids.size > 0; b.classList.toggle('on', T[name]); }; b.addEventListener('pointerdown', e => { e.preventDefault(); this.use('touch'); ids.add(e.pointerId); if (name === 'jump') this.q.push('ok'); set(); }); for (const t of ['pointerup', 'pointercancel', 'pointerleave']) b.addEventListener(t, e => { ids.delete(e.pointerId); set(); }); }
    this.zone = zone; root.addEventListener('contextmenu', e => e.preventDefault());
  }
  lift() { const T = this.touch; T.id = null; T.x = T.y = 0; if (this.zone) this.zone.classList.remove('on'); }
  gamepad() {
    const p = navigator.getGamepads ? [...navigator.getGamepads()].find(g => g && g.connected && g.buttons.length > 9) : null, o = this.pad = {}; if (!p) return; const b = i => !!(p.buttons[i] && p.buttons[i].pressed), ax = p.axes[0] || 0, ay = p.axes[1] || 0;
    o.l = b(14) || ax < -0.4; o.r = b(15) || ax > 0.4; o.u = b(12) || ay < -0.55; o.d = b(13) || ay > 0.55; o.jump = b(0) || b(3); o.act = b(2) || b(1) || b(7) || b(5); const m = { left: o.l, right: o.r, up: o.u, down: o.d, ok: b(0), back: b(1), pause: b(9) }; for (const k in m) { if (m[k] && !this.was[k]) { this.q.push(k); this.use('pad'); } } this.was = m;
  }
  /** run: 1 when he should run. Full tilt of the stick runs; so does always-run, unless the key is held to walk. */
  read() {
    const o = { l: 0, r: 0, u: 0, d: 0, jump: 0, act: 0 }; for (const c in this.k) o[this.k[c]] = 1; const g = this.pad; for (const k in o) if (g[k]) o[k] = 1; const T = this.touch;
    if (T.id !== null) { if (T.x < -0.32) o.l = 1; if (T.x > 0.32) o.r = 1; if (T.y < -0.75 && Math.abs(T.y) > Math.abs(T.x)) o.u = 1; if (T.y > 0.72 && T.y > Math.abs(T.x) * 0.9) o.d = 1; } if (T.jump) o.jump = 1; o.throw = o.act || T.act ? 1 : 0;
    o.run = this.alwaysRun ? (o.act ? 0 : 1) : o.act; if (T.id !== null && Math.abs(T.x) > 0.8) o.run = 1; return o;
  }
  press() { const q = this.q; this.q = []; return q; }
}
