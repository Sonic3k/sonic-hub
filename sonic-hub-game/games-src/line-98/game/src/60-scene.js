/* What is drawn, in order: the table and the board on it (worked out once and kept: a "sheet"), lit anew for each
   picture; the band in its groove; the shadows of the balls; the balls. While one look gives way to another both are
   drawn, the new one inside a ring that opens from where it was asked for. */
const MOST = 400, PER = 16;
const Scene = {
  canvas: null, look: null, coming: null, wave: null, day: 0, light: Day.at(0), turn: 1, lift: 0, back: false, time: 0,
  balls: new Float32Array(MOST * PER), count: 0, bits: 0, sheets: new Map(), pick: { run: 0, on: 0, hover: -1 },

  open(canvas) {
    this.canvas = canvas; if (!GLX.open(canvas)) return false;
    const gl = GLX.gl; this.noise = GLX.grains(); this.noise.cube = true;
    this.buffer = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.buffer); gl.bufferData(gl.ARRAY_BUFFER, this.balls.byteLength, gl.DYNAMIC_DRAW);
    this.reach = GLX.bytes(9, 9, null, false); this.reachData = new Uint8Array(81 * 4);
    this.occ = GLX.bytes(9, 9, null, false); this.occData = new Uint8Array(81 * 4);
    this.glow = GLX.floats ? GLX.texture({ w: 96, h: 96, inner: gl.RGBA16F, format: gl.RGBA, type: gl.HALF_FLOAT, linear: true }) : GLX.bytes(96, 96, null, true); this.glowTo = GLX.frame(this.glow);
    this.ribbon = Band.open(gl); this.marks = this.drawMarks();
    return true;
  },
  /** the signs some looks put on their balls */
  drawMarks() {
    const S = 128, c = document.createElement('canvas'); c.width = S * 8; c.height = S; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'middle';
    for (let i = 0; i < 8; i++) { x.font = `700 ${S * .74}px "Line Pool", Arial, sans-serif`; x.fillText(String(i + 1), S * (i + .5), S * .54); }
    const t = GLX.bytes(S * 8, S, null, true), gl = GLX.gl; gl.bindTexture(gl.TEXTURE_2D, t.id); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, gl.RGBA, gl.UNSIGNED_BYTE, c); return t;
  },
  size() {
    const V = View, w = Math.max(1, Math.round(V.w * V.dots)), h = Math.max(1, Math.round(V.h * V.dots));
    if (this.canvas.width !== w || this.canvas.height !== h) { this.canvas.width = w; this.canvas.height = h; }
    for (const s of this.sheets.values()) for (const k of ['table', 'front', 'back']) GLX.drop(s[k]);
    this.sheets.clear(); this.stale = true;
    // the sun on the table is worked out for one spot in every six CSS pixels each way
    GLX.drop(this.sunMap && { fb: this.sunTo, a: this.sunMap }); const sw = Math.ceil(V.w / 6), sh = Math.ceil(V.h / 6); this.sunMap = GLX.bytes(sw, sh, null, true); this.sunTo = GLX.frame(this.sunMap); this.sunStep = [6 * V.dots, 6 * V.dots];
  },
  /** everything a program may ask for that is the same for the whole picture */
  common(l) {
    const V = View, d = V.dots, L = this.light, lampAt = l.lamp || [1.2, -.8, 8.5];
    return { uRes: [this.canvas.width, this.canvas.height], uView: [V.x * d, V.y * d, V.cell * d, d], uTime: this.time, uDay: L.t, uNight: L.lamp, uSun: L.sun, uSunCol: L.sunCol, uSky: L.sky, uLampAt: lampAt, uLampCol: l.lampCol || [1.55, 1.12, .70], uWin: L.win, uSunK: [1 / (this.sunMap.w * this.sunStep[0]), 1 / (this.sunMap.h * this.sunStep[1])],
      uRim: [V.rim.m, V.rim.out, V.rim.half, l.corner === undefined ? V.rim.corner : l.corner], uTray: [V.tray.x, V.tray.y, V.tray.hx, V.tray.hy], uPal: l.flat, uWave: [0, 0, 0, 0], uTurn: [this.turn, this.lift, 0, 0], uQuad: l.quad, uQuad2: l.glowQuad, uGlowAmt: l.glow, uShut: [l.glowOn === undefined ? 1 : l.glowOn, this.marked ? 1 : 0, 0, 0],
      uPick: [this.pick.run, this.pick.on, 0, 0], uPickCol: [...(l.light[this.pick.colour || 0]), 0] };
  },
  /** the sun that comes in by the window, for the whole picture */
  sun() {
    const gl = GLX.gl, V = View, M = Paint.split('main'), p = this.sunShine || (this.sunShine = GLX.program('#version 300 es\n' + M.fullVert, '#version 300 es\n' + GLSL.lib + M.sunMain, 'sun')), u = GLX.use(p), L = this.light;
    GLX.set(u, { uView: [V.x * V.dots, V.y * V.dots, V.cell * V.dots, V.dots], uTime: this.time, uWin: L.win, uStep: this.sunStep }); GLX.bind(u, { uNoise: this.noise }); gl.bindFramebuffer(gl.FRAMEBUFFER, this.sunTo); gl.viewport(0, 0, this.sunMap.w, this.sunMap.h); gl.disable(gl.BLEND); this.full(); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  },
  full() { GLX.gl.drawArrays(GLX.gl.TRIANGLES, 0, 3); },
  /** a look's sheet of one kind, worked out if it is not there yet */
  sheet(l, kind) {
    let s = this.sheets.get(l.key); if (!s) this.sheets.set(l.key, s = {});
    if (s[kind]) return s[kind];
    const gl = GLX.gl, V = View, dot = 1 / (V.cell * V.dots), across = 9 + 2 * V.rim.m, side = Math.round(across / dot), table = kind === 'table', w = table ? this.canvas.width : side, h = table ? this.canvas.height : side;
    const out = s[kind] = GLX.sheet(w, h), u = GLX.use(Paint.prepare(l).surf); GLX.set(u, this.common(l)); GLX.bind(u, { uNoise: this.noise });
    gl.uniform4fv(u.uSpan, table ? [-V.x / V.cell, -V.y / V.cell, dot, dot] : [-V.rim.m, -V.rim.m, across / w, across / h]); gl.uniform1i(u.uSide, table ? 0 : kind === 'front' ? 1 : 2);
    gl.bindFramebuffer(gl.FRAMEBUFFER, out.fb); gl.viewport(0, 0, w, h); gl.disable(gl.BLEND); this.full(); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    return out;
  },
  /** the balls as the shaders read them, from number `from` on */
  points(from = 0) {
    const gl = GLX.gl; gl.bindBuffer(gl.ARRAY_BUFFER, this.buffer);
    for (let i = 0; i < 4; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, PER * 4, from * PER * 4 + i * 16); gl.vertexAttribDivisor(i, 1); }
  },
  draw() {
    const gl = GLX.gl; if (!gl || gl.isContextLost()) return;
    this.light = Day.at(this.day); this.sun();
    if (this.count + this.bits) { gl.bindBuffer(gl.ARRAY_BUFFER, this.buffer); gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.balls, 0, (this.count + this.bits) * PER); }
    GLX.fill(this.reach, this.reachData); GLX.fill(this.occ, this.occData);
    this.paint(this.look, null); if (this.coming) this.paint(this.coming, this.wave);
  },
  paint(l, wave) {
    const gl = GLX.gl, P = Paint.prepare(l), all = this.common(l), n = this.count; if (wave) all.uWave = wave;
    const table = this.sheet(l, 'table'), board = this.sheet(l, this.back ? 'back' : 'front'), tex = { uNoise: this.noise, uTA: table.a, uTB: table.b, uBA: board.a, uBB: board.b, uReach: this.reach, uOcc: this.occ, uGlow: this.glow, uMarks: this.marks, uBand: this.ribbon.colours, uSunMap: this.sunMap }, cast = l.shadow(this.light);
    const go = (p, more) => { const u = GLX.use(p); GLX.set(u, more ? Object.assign({}, all, more) : all); GLX.bind(u, tex); return u; };
    // the light on the balls keeps only part of its colour: red has to stay red at sunset, or it is taken for orange
    const plain = c => { const l = .3 * c[0] + .55 * c[1] + .15 * c[2]; return c.map(v => lerp(v, l, .60)); }, even = { uSunCol: plain(all.uSunCol), uSky: plain(all.uSky), uLampCol: plain(all.uLampCol) };
    // the light the balls throw on what is round them
    this.points(); gl.enable(gl.BLEND);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.glowTo); gl.viewport(0, 0, 96, 96); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    if (n && l.glow) { const u = GLX.use(P.glow); GLX.set(u, Object.assign({}, all, { uRes: [96, -96], uView: [12, 12 - 96, 8, 1], uQuad: l.glowQuad })); GLX.bind(u, { uNoise: this.noise }); gl.blendFunc(gl.ONE, gl.ONE);   // (read from its top, as the window is)
       gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, n); }
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, this.canvas.width, this.canvas.height);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); if (!wave) gl.disable(gl.BLEND);
    for (let i = 0; i < 4; i++) gl.disableVertexAttribArray(i);
    go(P.scene); this.full(); gl.enable(gl.BLEND);
    Band.paint(go(P.band), l);
    if (n) { this.points(); GLX.set(go(P.shade), { uDir: cast.dir, uBox: [cast.back, cast.on, cast.side, cast.far], uByLamp: l.byLamp }); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, n); go(P.ball, even); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, n); }
    if (this.bits) { this.points(n); GLX.set(go(P.bit), { uQuad: 1 }); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, this.bits); }
  },
};
