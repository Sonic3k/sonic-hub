/* Draws the slab: the stone, the paint lying on it as thick as it is, and a window shining in it.

   The simulation's grid is coarse; the height is read through a smooth curve between its cells, so a ridge is round
   and the window bends over it. A flat place shows exactly the colour the paint has: nothing here may lie about a
   colour the player is matching. */
const GLOSS_FS = `#version 300 es
precision highp float; precision highp sampler2D;
uniform sampler2D uH, uC, uB, uS; uniform vec2 uGrid; uniform float uLift; in vec2 v; out vec4 o;
float h1(vec2 p){ return texture(uH, p / uGrid).r; }
float H(vec2 p){                                   // a smooth surface through the cells (cubic B-spline in four looks)
  p -= .5; vec2 i = floor(p), f = p - i, f2 = f * f, f3 = f2 * f;
  vec2 w0 = (1. - f) * (1. - f) * (1. - f) / 6., w1 = (4. - 6. * f2 + 3. * f3) / 6., w3 = f3 / 6., w2 = 1. - w0 - w1 - w3;
  vec2 a = w0 + w1, b = w2 + w3, p0 = i - .5 + w1 / a, p1 = i + 1.5 + w3 / b; p0 += 0.; 
  return a.y * (a.x * h1(vec2(p0.x, p0.y)) + b.x * h1(vec2(p1.x, p0.y))) + b.y * (a.x * h1(vec2(p0.x, p1.y)) + b.x * h1(vec2(p1.x, p1.y)));
}
vec3 lin(vec3 c){ return mix(c / 12.92, pow((c + .055) / 1.055, vec3(2.4)), step(.04045, c)); }
vec3 srgb(vec3 c){ c = clamp(c, 0., 1.); return mix(c * 12.92, 1.055 * pow(c, vec3(1. / 2.4)) - .055, step(.0031308, c)); }
float box(vec2 p, vec2 c, vec2 r, float s){ vec2 d = 1. - smoothstep(r - s, r + s, abs(p - c)); return d.x * d.y; }
void main(){
  vec2 p = v * uGrid; float h = H(p), e = .8;
  vec2 g = vec2(H(p + vec2(e, 0.)) - H(p - vec2(e, 0.)), H(p + vec2(0., e)) - H(p - vec2(0., e))) / (2. * e);
  vec3 n = normalize(vec3(-g * uLift, 1.)), L = normalize(vec3(-.42, -.62, 1.));
  float lit = dot(n, L) / L.z; lit = lit > 1. ? 1. + (lit - 1.) * .34 : mix(1., max(lit, 0.), .82);
  float around = texture(uB, v).r, ao = 1. - .3 * smoothstep(.04, .9, around - h);
  float sh = 0.; for (int i = 1; i < 7; i++){ float t = float(i) * 1.7; sh = max(sh, (h1(p + vec2(-.56, -.83) * t) - h) * 1.0 - t * .075); }
  float shade = 1. - .5 * smoothstep(0., .55, sh);
  vec4 c = texture(uC, v); vec3 body = lin(c.a > 0. ? c.rgb / c.a : vec3(1.));
  float thick = (1. - exp(-max(h, 0.) * 34.)) * smoothstep(.008, .07, h);
  vec3 stone = lin(texture(uS, v).rgb);
  vec3 under = stone * mix(vec3(1.), body, .3 * smoothstep(.01, .06, h)) * shade * (1. - .25 * smoothstep(.0, .6, around) * (1. - smoothstep(.0, .05, h)));
  vec2 r = 2. * n.z * n.xy;                         // where in the room each spot of paint looks
  float pane = box(r, vec2(-.46, -.56), vec2(.25, .2), .05) * (1. - .75 * (1. - smoothstep(.012, .03, abs(r.x + .46)))) * (1. - .75 * (1. - smoothstep(.012, .03, abs(r.y + .56))));
  float glow = pow(max(dot(n, normalize(L + vec3(0., 0., 1.))), 0.), 46.) - pow(normalize(L + vec3(0., 0., 1.)).z, 46.);
  float rim = box(r, vec2(.62, .5), vec2(.2, .34), .16);
  float spec = (pane * .78 + max(glow, 0.) * .26 + rim * .1) * smoothstep(.03, .2, h) * mix(1., shade, .8);
  vec3 paint = body * lit * ao * mix(1., shade, .8) + body * .05 * rim;
  vec3 col = mix(under, paint, thick); col = col + spec * (1. - col * .35);
  o = vec4(srgb(col), 1.);
}`;

class Gloss {
  /** canvas: where it is drawn. stone: a canvas with the slab's own face. Throws when the browser cannot draw this way. */
  constructor(canvas, slab, stone) {
    const gl = canvas.getContext('webgl2', { alpha: false, antialias: false, preserveDrawingBuffer: true, powerPreference: 'low-power' });
    if (!gl) throw new Error('no WebGL 2'); this.gl = gl; this.canvas = canvas; this.slab = slab;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, '#version 300 es\nout vec2 v;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);v=vec2(p.x,1.-p.y);gl_Position=vec4(p*2.-1.,0.,1.);}'));
    gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, GLOSS_FS)); gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr)); gl.useProgram(pr);
    const tex = (unit, name) => { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); gl.uniform1i(gl.getUniformLocation(pr, name), unit); return t; };
    gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    this.own = [tex(0, 'uH'), tex(1, 'uC'), tex(2, 'uB'), tex(3, 'uS')]; this.program = pr;
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, stone);
    gl.uniform2f(gl.getUniformLocation(pr, 'uGrid'), slab.w, slab.h); gl.uniform1f(gl.getUniformLocation(pr, 'uLift'), 3.1);
    this.bw = Math.ceil(slab.w / 4); this.bh = Math.ceil(slab.h / 4); this.B = new Float32Array(this.bw * this.bh); this.stale = true; slab.touch(0, 0, slab.w - 1, slab.h - 1);
  }
  /** Gives back what it holds on the graphics card, before another is made on the same canvas. */
  free() { for (const t of this.own) this.gl.deleteTexture(t); this.gl.deleteProgram(this.program); }
  /** Reads what changed on the slab and draws it. */
  draw() {
    const { gl, slab: s } = this; if (!s.dirty && !this.stale) return false; s.colour(); this.around();
    gl.activeTexture(gl.TEXTURE0); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, s.w, s.h, 0, gl.RED, gl.FLOAT, s.H);
    gl.activeTexture(gl.TEXTURE1); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, s.w, s.h, 0, gl.RGBA, gl.UNSIGNED_BYTE, s.rgb);
    gl.activeTexture(gl.TEXTURE2); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, this.bw, this.bh, 0, gl.RED, gl.FLOAT, this.B);
    gl.viewport(0, 0, this.canvas.width, this.canvas.height); gl.drawArrays(gl.TRIANGLES, 0, 3); s.clean(); this.stale = false; return true;
  }
  /** How high the paint stands around each place: a quarter of the grid, blurred. */
  around() {
    const { bw, bh, B, slab: s } = this, t = this.t || (this.t = new Float32Array(bw * bh));
    for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) { let v = 0; for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) v += s.H[Math.min(s.h - 1, y * 4 + j) * s.w + Math.min(s.w - 1, x * 4 + i)]; B[y * bw + x] = v / 16; }
    for (let pass = 0; pass < 2; pass++) {
      for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) t[y * bw + x] = (B[y * bw + Math.max(0, x - 1)] + 2 * B[y * bw + x] + B[y * bw + Math.min(bw - 1, x + 1)]) / 4;
      for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) B[y * bw + x] = (t[Math.max(0, y - 1) * bw + x] + 2 * t[y * bw + x] + t[Math.min(bh - 1, y + 1) * bw + x]) / 4;
    }
  }
}
