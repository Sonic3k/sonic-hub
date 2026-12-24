/* What talks to the graphics card: programs, textures and the frames drawn into. */
const GLX = {
  gl: null, lost: false,
  open(canvas) {
    const gl = canvas.getContext('webgl2', { alpha: false, antialias: false, depth: false, stencil: false, preserveDrawingBuffer: LAB });
    this.gl = gl; if (!gl) return false;
    this.floats = !!gl.getExtension('EXT_color_buffer_float') || !!gl.getExtension('EXT_color_buffer_half_float');
    gl.getExtension('OES_texture_float_linear'); this.side = gl.getExtension('KHR_parallel_shader_compile');
    gl.bindVertexArray(gl.createVertexArray());
    return true;
  },
  /** Starts putting a program together and hands it out at once; ready(p) says whether it can be used without a wait. */
  program(vs, fs, what) {
    const gl = this.gl, p = { id: gl.createProgram(), u: null, what };
    for (const [kind, text] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const s = gl.createShader(kind); gl.shaderSource(s, text); gl.compileShader(s); gl.attachShader(p.id, s); (p.parts = p.parts || []).push(s); }
    gl.linkProgram(p.id);
    return p;
  },
  ready(p) { return !!p.u || !this.side || this.gl.getProgramParameter(p.id, this.side.COMPLETION_STATUS_KHR); },
  use(p) {
    const gl = this.gl;
    if (!p.u) {
      if (!gl.getProgramParameter(p.id, gl.LINK_STATUS) && !gl.isContextLost()) throw new Error(p.what + ': ' + p.parts.map(s => gl.getShaderInfoLog(s)).join('\n') + (gl.getProgramInfoLog(p.id) || ''));
      p.u = {}; const n = gl.getProgramParameter(p.id, gl.ACTIVE_UNIFORMS) || 0;
      for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p.id, i); p.u[a.name.replace(/\[0\]$/, '')] = gl.getUniformLocation(p.id, a.name); }
      for (const s of p.parts) gl.deleteShader(s);
    }
    gl.useProgram(p.id); return p.u;
  },
  texture({ w, h, inner, format, type, data = null, linear = false, repeat = false }) {
    const gl = this.gl, id = gl.createTexture(), f = linear ? gl.LINEAR : gl.NEAREST, r = repeat ? gl.REPEAT : gl.CLAMP_TO_EDGE;
    gl.bindTexture(gl.TEXTURE_2D, id); gl.texImage2D(gl.TEXTURE_2D, 0, inner, w, h, 0, format, type, data);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, f);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, r); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, r);
    return { id, w, h, inner, format, type };
  },
  bytes(w, h, data, linear) { const gl = this.gl; return this.texture({ w, h, inner: gl.RGBA8, format: gl.RGBA, type: gl.UNSIGNED_BYTE, data, linear }); },
  fill(t, data) { const gl = this.gl; gl.bindTexture(gl.TEXTURE_2D, t.id); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, t.w, t.h, t.format, t.type, data); },
  /** thirty-two cubed grains, four numbers each: what every pattern here is made from */
  grains() {
    const gl = this.gl, S = 32, d = new Uint8Array(S * S * S * 4), rnd = Lines.seeded(98); for (let i = 0; i < d.length; i++) d[i] = rnd(256);
    const id = gl.createTexture(); gl.bindTexture(gl.TEXTURE_3D, id); gl.texImage3D(gl.TEXTURE_3D, 0, gl.RGBA8, S, S, S, 0, gl.RGBA, gl.UNSIGNED_BYTE, d);
    for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_3D, k, gl.LINEAR);
    return { id };
  },
  /** what a surface is made of, kept so that it is worked out once: its colour and gloss, and its slope and shade */
  sheet(w, h) {
    const gl = this.gl, a = this.texture({ w, h, inner: gl.RGBA8, format: gl.RGBA, type: gl.UNSIGNED_BYTE, linear: true }), b = this.texture({ w, h, inner: gl.RGB10_A2, format: gl.RGBA, type: gl.UNSIGNED_INT_2_10_10_10_REV, linear: true });
    return { w, h, a, b, fb: this.frame(a, b) };
  },
  frame(...to) {
    const gl = this.gl, fb = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    to.forEach((t, i) => gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0 + i, gl.TEXTURE_2D, t.id, 0));
    gl.drawBuffers(to.map((t, i) => gl.COLOR_ATTACHMENT0 + i)); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return fb;
  },
  drop(sheet) { const gl = this.gl; if (!sheet) return; gl.deleteFramebuffer(sheet.fb); gl.deleteTexture(sheet.a.id); if (sheet.b) gl.deleteTexture(sheet.b.id); },
  /** textures to the units a program looks for them in: { uName: texture } */
  bind(u, list) {
    const gl = this.gl; let i = 0;
    for (const name in list) { if (u[name] === undefined || !list[name]) continue; gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(list[name].cube ? gl.TEXTURE_3D : gl.TEXTURE_2D, list[name].id); gl.uniform1i(u[name], i++); }
    gl.activeTexture(gl.TEXTURE0);
  },
  set(u, values) {
    const gl = this.gl;
    for (const name in values) {
      const at = u[name], v = values[name]; if (at === undefined) continue;
      if (typeof v === 'number') gl.uniform1f(at, v); else if (v.length === 2) gl.uniform2fv(at, v); else if (v.length === 3) gl.uniform3fv(at, v); else if (v.length === 4) gl.uniform4fv(at, v); else gl.uniform3fv(at, v);
    }
  },
};
