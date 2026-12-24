/* Hands: a finger, a mouse, the keys. A ball can be tapped and then the square it is to go to, or pressed and drawn
   there in one go; either way the ball is picked the moment it is touched. */
const Hands = {
  down: null, key: -1,
  open(el) {
    el.addEventListener('pointerdown', e => {
      if (e.button || Page.open || Page.moving) return; Sound.wake(); this.cursor(-1); const at = View.square(e.clientX, e.clientY), was = Play.picked; if (at < 0) return;
      this.down = { id: e.pointerId, at, ball: Play.s.board[at] >= 0, again: was === at, drawn: false }; e.preventDefault();
      if (this.down.ball && was !== at) Play.tap(at); else if (!this.down.ball) { if (Play.picked >= 0) Play.aim(at); }
      try { el.setPointerCapture(e.pointerId); } catch (x) { /* gone already */ }
    });
    el.addEventListener('pointermove', e => {
      if (Page.open || !Play.s) return; const at = View.square(e.clientX, e.clientY), d = this.down;
      if (d && d.id === e.pointerId) { if (at !== d.at) d.drawn = true; if (d.drawn || !d.ball) Play.aim(at); } else if (e.pointerType === 'mouse') Play.aim(at);
      el.style.cursor = at < 0 ? '' : Play.s.board[at] >= 0 || (Play.picked >= 0 && Play.way) ? 'pointer' : '';
    });
    const up = (e, off) => {
      const d = this.down; if (!d || d.id !== e.pointerId) return; this.down = null; Sound.wake();             // (a finger may only turn the sound on as it leaves)
      if (off) { Play.aim(-1); return; } const at = View.square(e.clientX, e.clientY);
      if (d.ball && !d.drawn) { if (d.again) Play.unpick(); return; }                     // a tap on a ball: picked already, or put back
      if (at >= 0 && at !== Play.picked && Play.picked >= 0 && Play.s.board[at] < 0) { Play.go(at); } if (e.pointerType !== 'mouse') Play.aim(-1);
    };
    el.addEventListener('pointerup', e => up(e, false)); el.addEventListener('pointercancel', e => up(e, true));
    el.addEventListener('pointerleave', () => { if (!this.down) Play.aim(-1); });
    el.addEventListener('contextmenu', e => { if (e.pointerType === 'touch') e.preventDefault(); });
    addEventListener('keydown', e => this.press(e));
  },
  /** the square the keys are on, drawn round */
  cursor(at) { this.key = at; const el = $('#cursor'); el.hidden = at < 0; if (at >= 0) { el.style.setProperty('--col', at % N); el.style.setProperty('--row', Math.floor(at / N)); } },
  press(e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return; const typing = /^(INPUT|TEXTAREA)$/.test(document.activeElement && document.activeElement.tagName);
    if (e.key === 'Escape') { if (Page.open && Page.open !== 'over' && Play.s) Page.go(Page.home); else if (!Page.open) { Play.unpick(); this.cursor(-1); } return; }
    if (typing || Page.open || Page.moving) return; const k = e.key.length === 1 ? e.key.toLowerCase() : e.key, way = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[k];
    if (way) { e.preventDefault(); Sound.wake(); const at = this.key < 0 ? (Play.picked >= 0 ? Play.picked : 40) : this.key, x = clamp(at % N + way[0], 0, N - 1), y = clamp(Math.floor(at / N) + way[1], 0, N - 1); this.cursor(y * N + x); Play.aim(this.key); return; }
    if ((k === 'Enter' || k === ' ') && this.key >= 0 && !(document.activeElement && document.activeElement.closest('button'))) { e.preventDefault(); Sound.wake(); Play.tap(this.key); if (Play.picked >= 0) Play.aim(-1); return; }
    const act = { z: 'undo', u: 'undo', Backspace: 'undo', n: 'new', m: 'sound', t: 'look' }[k]; if (act) { e.preventDefault(); App.act(act); }
  },
};
