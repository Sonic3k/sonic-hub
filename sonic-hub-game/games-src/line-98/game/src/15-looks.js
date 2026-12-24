/* The looks the game can be played in. A look is what the balls and the board are made of: how that is drawn (its file
   in game/glsl), how a ball of it moves, what a line of it does when it is taken, and how it sounds. The rules, the
   game that is on the board and the record are the same in every look, so it can be changed in the middle of a game.

     look({ key, name, pal: seven colours, ink: what is written on the table, quad: how much of a square a ball is drawn
            on, r: a ball's size, moves: {...}, gone: how a line goes, voice: how it sounds, type: its letters, other: the
            browser's own nearest to them, for a name with signs they do not have })

   The seven colours keep their order in every look: red, orange, yellow, green, blue, violet and the pale one. */
const LOOKS = [];
const look = def => { LOOKS.push(Object.assign({ quad: 1.04, r: .40, shadeQuad: 4.4, lifted: .16, risen: .30, glow: .10, glowQuad: 3 }, def)); };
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
    const vert = `#version 300 es\n#define LIFTED ${l.lifted.toFixed(3)}\n#define RISEN ${l.risen.toFixed(3)}\n` + M.ballVert, full = '#version 300 es\n' + M.fullVert, light = all + own('light') + M.light;
    const p = {
      surf: GLX.program(full, lib + all + own('surf') + M.surfMain, l.key + ' surf'),
      scene: GLX.program(full, lib + M.lit + M.reach + light + own('over') + M.sceneMain, l.key + ' scene'),
      shade: GLX.program(vert, lib + all + M.ballMain + own('shade') + M.shadeEnd, l.key + ' shade'),
      ball: GLX.program(vert, lib + M.lit + light + 'uniform sampler2D uOcc, uMarks;\n' + own('ball') + M.ballMain + M.ballEnd, l.key + ' ball'),
      bit: GLX.program(vert, lib + all + M.ballMain + own('bit') + M.bitEnd, l.key + ' bit'),
      band: GLX.program('#version 300 es\n' + M.bandVert, lib + all + M.bandMain + own('band') + M.bandEnd, l.key + ' band'),
      glow: GLX.program(vert, lib + 'uniform float uQuad2, uGlowAmt;\n' + M.glowMain, l.key + ' glow'),
    };
    this.made.set(l.key, p); return p;
  },
  ready(l) { const p = this.prepare(l); return Object.values(p).every(x => GLX.ready(x)); },
};
