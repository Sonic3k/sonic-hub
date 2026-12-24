/* The ball that is picked and the way it would take to the square that is pointed at: a thin ring round its place, a mark on
   each square of the way and a ring where it ends.
   Nothing else on the board changes when a ball is picked: a board that lights up at every move tires the eyes
   (tools/calm.py holds the game to that). */
const Way = {
  now: new Float32Array(CELLS * 3), to: new Float32Array(CELLS * 3), colour: 0, any: 0, from: -1,
  pick(at, colour) { this.from = at; this.colour = colour; this.line(null); },
  drop() { this.from = -1; this.line(null); },
  /** the marks for this way, or none; they come and go softly */
  line(way) { this.to.fill(0); if (this.from >= 0) this.to[this.from * 3 + 2] = 1; if (way) way.forEach((at, i) => { if (i === way.length - 1) this.to[at * 3 + 1] = 1; else if (i) this.to[at * 3] = 1; }); Clock.wake(); },
  tick(dt) {
    const k = 1 - Math.exp(-dt * 16), D = Scene.wayData; let any = 0;
    for (let i = 0; i < CELLS; i++) for (let j = 0; j < 3; j++) { const n = i * 3 + j; let v = lerp(this.now[n], this.to[n], k); if (Math.abs(v - this.to[n]) < .01) v = this.to[n]; this.now[n] = v; D[i * 4 + j] = v * 255; if (v || this.to[n]) any = 1; }
    this.any = any;
  },
};
