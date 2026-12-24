/* The looks the game can be played in. A look is what the balls and the board are made of: how that is drawn (its file
   in game/glsl), how a ball of it moves, what a line of it does when it is taken, and how it sounds. The rules, the
   game that is on the board and the record are the same in every look, so it can be changed in the middle of a game.

     look({ key, name, pal: seven colours, ink: what is written on the table, quad: how much of a square a ball is drawn
            on, r: a ball's size, moves: {...}, gone: how a line goes, voice: how it sounds, type: its letters, other: the
            browser's own nearest to them, for a name with signs they do not have })

   The seven colours keep their order in every look: red, orange, yellow, green, blue, violet and the pale one. */
const LOOKS = [];
/** How much of the table a ball's shadow can lie on: which way, how far back from the ball, on, and to either side, in its
 *  radii, and how much farther it goes as the ball is lifted (off). Every dot of it is worked out for every ball, so it is no larger than it has to be. */
const bySun = L => { const on = L.sunCol[0] > .01, out = Math.hypot(L.sun[0], L.sun[1]) || 1, far = on ? Math.min(out / Math.max(L.sun[2], .16), 3.2) : 0; return { dir: [-L.sun[0] / out, -L.sun[1] / out], back: 1.95, on: Math.max(1.95, .5 * far + (1 + .5 * far) * (1.2 + .1 * far)), side: 1.95, far, off: Math.min(far, 1) }; };
const round = r => () => ({ dir: [1, 0], back: r, on: r, side: r, off: 0 });
const look = def => { LOOKS.push(Object.assign({ quad: 1.04, r: .40, shadow: bySun, byLamp: [1.1, 1.4], lifted: .16, risen: .30, glow: .10, glowQuad: 3 }, def)); };
const lookOf = key => LOOKS.find(l => l.key === key) || LOOKS[0];

/* Paint: the programs of each look, put together from its own file and the ones all looks share. */
const Paint = {
  made: new Map(),
  parts: {},
  /** the pieces of a file, by the names its lines "//# name" give them */
  split(file) {
    if (this.parts[file]) return this.parts[file];
    const out = {}; let name = 'top'; out.top = '';
    for (const line of GLSL[file].split('\n')) { const m = /^\/\/# (\w+)/.exec(line); if (m) { name = m[1]; out[name] = ''; } else out[name] = (out[name] || '') + line + '\n'; }
    return (this.parts[file] = out);
  },
  prepare(l) {
    if (this.made.has(l.key)) return this.made.get(l.key);
    const M = this.split('main'), T = this.split(l.glsl || l.key), lib = '#version 300 es\n' + GLSL.lib, own = n => T[n] || '', all = own('all');
    const lift = `#version 300 es\n#define LIFTED ${l.lifted.toFixed(3)}\n#define RISEN ${l.risen.toFixed(3)}\n`, vert = lift + M.ballVert, full = '#version 300 es\n' + M.fullVert, light = all + own('light') + M.light;
    const p = {
      surf: GLX.program(full, lib + all + own('surf') + M.surfMain, l.key + ' surf'),
      scene: GLX.program(full, lib + M.lit + M.way + light + own('over') + M.sceneMain, l.key + ' scene'),
      shade: GLX.program(lift + M.shadeVert, lib + all + M.ballMain + own('shade') + M.shadeEnd, l.key + ' shade'),
      ball: GLX.program(vert, lib + M.lit + light + 'uniform sampler2D uOcc, uMarks;\n' + own('ball') + M.ballMain + M.ballEnd, l.key + ' ball'),
      bit: GLX.program(vert, lib + all + M.ballMain + own('bit') + M.bitEnd, l.key + ' bit'),
      band: GLX.program('#version 300 es\n' + M.bandVert, lib + all + M.bandMain + own('band') + M.bandEnd, l.key + ' band'),
      glow: GLX.program(vert, lib + 'uniform float uQuad2, uGlowAmt;\n' + M.glowMain, l.key + ' glow'),
    };
    this.made.set(l.key, p); return p;
  },
  ready(l) { const p = this.prepare(l); return Object.values(p).every(x => GLX.ready(x)); },
};
