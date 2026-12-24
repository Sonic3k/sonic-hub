/* The camera's side of things: draws the scene into a deep-coloured picture, lets what is bright bleed a little, then
   lays the light down on the screen (exposure, colour, a soft edge). It keeps count of how long that takes and gives up
   a little sharpness when the machine cannot keep up. */
import * as THREE from 'three';

const VERT = 'varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const quad = () => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array([0, 0, 2, 0, 0, 2]), 2)); return g; };

export class Gfx {
  constructor(canvas, o = {}) {
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', preserveDrawingBuffer: !!o.keep, stencil: false });
    r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.info.autoReset = false;
    this.phone = o.phone; this.level = o.level ?? (o.phone ? 1 : 2); this.scale = 1; this.ms = 12; this.slow = 0; this.fast = 0; this.w = this.h = 0;
    this.cam = new THREE.PerspectiveCamera(24, 1, 4, 900); this.size = new THREE.Vector2();
    const half = { type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
    this.main = new THREE.WebGLRenderTarget(4, 4, { ...half, depthBuffer: true, samples: this.level > 1 ? 4 : 2 });
    this.b = [0, 1, 2, 3].map(() => new THREE.WebGLRenderTarget(4, 4, half));
    this.flat = new THREE.Scene(); this.fcam = new THREE.Camera(); this.tri = new THREE.Mesh(quad()); this.tri.frustumCulled = false; this.flat.add(this.tri);
    const mk = (frag, uniforms) => new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: frag, uniforms, depthTest: false, depthWrite: false });
    this.mBright = mk(`uniform sampler2D t; uniform vec2 p; uniform float k; varying vec2 u;
      void main(){ vec3 c = vec3(0.); for (int i=0;i<4;i++){ vec2 o = vec2(i<2?-1.:1., (i==0||i==2)?-1.:1.); c += min(texture2D(t, u + o*p).rgb, vec3(9.)); } c *= .25; float l = max(c.r, max(c.g, c.b)); gl_FragColor = vec4(c * smoothstep(k, k + 1.1, l), 1.); }`, { t: { value: null }, p: { value: new THREE.Vector2() }, k: { value: 1.0 } });
    this.mBlur = mk(`uniform sampler2D t; uniform vec2 d; varying vec2 u;
      void main(){ vec3 c = texture2D(t,u).rgb*.227; c += (texture2D(t,u+d*1.385).rgb + texture2D(t,u-d*1.385).rgb)*.316; c += (texture2D(t,u+d*3.231).rgb + texture2D(t,u-d*3.231).rgb)*.0703; gl_FragColor = vec4(c,1.); }`, { t: { value: null }, d: { value: new THREE.Vector2() } });
    this.mFinal = mk(`uniform sampler2D t, g0, g1; uniform float bloom, expo, vig, sat, dark, wipe, asp, wet, T, con; uniform vec2 hole; uniform vec3 lift, gain, tint; varying vec2 u;
      vec3 neutral(vec3 c){ float x = min(c.r, min(c.g, c.b)); float o = x < .08 ? x - 6.25*x*x : .04; c -= o; float p = max(c.r, max(c.g, c.b)); const float s = .76; if (p < s) return c; float d = 1. - s; float n = 1. - d*d/(p + d - s); c *= n/p; float g = 1. - 1./(.15*(p - n) + 1.); return mix(c, vec3(n), g); }
      float h(vec2 p){ return fract(sin(dot(p, vec2(12.99, 78.23)))*43758.5); }
      void main(){ vec2 q = u; if (wet > 0.) { q += vec2(sin(u.y*26. + T*1.7)*.0016 + sin(u.y*9. - T*1.1)*.0022, cos(u.x*21. + T*1.4)*.0014)*wet; }
        vec3 c = texture2D(t, q).rgb; if (bloom > 0.) c += (texture2D(g0, q).rgb*.55 + texture2D(g1, q).rgb*.75)*bloom;
        c = c*gain*expo + lift; float l = dot(c, vec3(.27,.6,.13)); c = max(vec3(0.), mix(vec3(l), c, sat)); c = neutral(c);
        c = mix(c, c*c*(3. - 2.*c), con); vec2 e = (u - .5)*vec2(1.08, 1.); float v = smoothstep(.28, .82, length(e)); c = mix(c, c*tint, v*vig);
        c = mix(c*12.92, 1.055*pow(max(c, vec3(.0031)), vec3(1./2.4)) - .055, step(.0031308, c)); c *= 1. - dark;
        if (wipe < 1.) { vec2 z = (u - hole)*vec2(asp, 1.); float R = wipe*(1.25 + asp*.5); float m = smoothstep(R, R - .012, length(z)); c = mix(vec3(.047,.043,.09), c, m); }
        gl_FragColor = vec4(c + (h(u*919. + fract(T))-.5)/255., 1.); }`,
      { t: { value: null }, g0: { value: null }, g1: { value: null }, bloom: { value: .8 }, expo: { value: 1 }, vig: { value: .5 }, sat: { value: 1.08 }, con: { value: .25 }, dark: { value: 0 }, wipe: { value: 1 }, asp: { value: 1 }, wet: { value: 0 }, T: { value: 0 }, hole: { value: new THREE.Vector2(.5, .5) }, lift: { value: new THREE.Vector3() }, gain: { value: new THREE.Vector3(1, 1, 1) }, tint: { value: new THREE.Vector3(.72, .7, .86) } });
    this.f = this.mFinal.uniforms;
  }
  resize(w, h, dpr) {
    const cap = this.phone ? 1.6 : 2, k = Math.min(dpr, cap) * this.scale, W = Math.max(2, Math.round(w * k)), H = Math.max(2, Math.round(h * k));
    if (W === this.w && H === this.h) return; this.w = W; this.h = H; this.cssW = w; this.cssH = h; this.dpr = dpr;
    this.r.setPixelRatio(1); this.r.setSize(W, H, false); this.main.setSize(W, H); this.b[0].setSize(W >> 2, H >> 2); this.b[1].setSize(W >> 2, H >> 2); this.b[2].setSize(W >> 4, H >> 4); this.b[3].setSize(W >> 4, H >> 4);
    this.cam.aspect = W / H; this.f.asp.value = W / H; this.cam.updateProjectionMatrix();
  }
  pass(mat, to) { this.tri.material = mat; this.r.setRenderTarget(to); this.r.render(this.flat, this.fcam); }
  draw(scene, dt) {
    const r = this.r, B = this.b, on = this.level > 0; r.info.reset();
    r.setRenderTarget(this.main); r.clear(); r.render(scene, this.cam);
    if (on) {
      this.mBright.uniforms.t.value = this.main.texture; this.mBright.uniforms.p.value.set(1 / this.w, 1 / this.h).multiplyScalar(1.5); this.pass(this.mBright, B[0]);
      const blur = (from, via, to, s) => { const u = this.mBlur.uniforms; u.t.value = from.texture; u.d.value.set(s / from.width, 0); this.pass(this.mBlur, via); u.t.value = via.texture; u.d.value.set(0, s / via.height); this.pass(this.mBlur, to); };
      blur(B[0], B[1], B[0], 1); blur(B[0], B[3], B[2], 1); blur(B[2], B[3], B[2], 1.3); this.f.g0.value = B[0].texture; this.f.g1.value = B[2].texture;
    }
    const b = this.f.bloom.value; if (!on) this.f.bloom.value = 0; this.f.t.value = this.main.texture; this.f.T.value += dt; this.pass(this.mFinal, null); this.f.bloom.value = b;
  }
  /** everything the scene is painted with made ready, without holding the page up where the browser can do it aside */
  ready(scene) { return this.r.compileAsync ? Promise.race([this.r.compileAsync(scene, this.cam).catch(() => {}), new Promise(done => setTimeout(done, 8000))]) : Promise.resolve(); }
  /** a few frames against the clock before the first is shown, to begin with as many dots as this machine can fill */
  probe(scene) {
    const gl = this.r.getContext(), px = new Uint8Array(4), one = () => { const t = performance.now(); this.draw(scene, 0); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return performance.now() - t; };
    one(); one(); const ms = Math.min(one(), one(), one()); if (ms > 11) this.scale = Math.max(0.55, Math.sqrt(10.5 / ms)); return ms;
  }
  /** how the machine is keeping up: called with the time between frames */
  pace(ms) {
    if (ms > 200) return; this.ms += (ms - this.ms) * 0.05; if (this.ms > 21.5) { this.slow++; this.fast = 0; } else if (this.ms < 14.5) { this.fast++; this.slow = 0; } else this.slow = Math.max(0, this.slow - 1);
    if (this.slow > 45 && this.scale > 0.56) { // first fewer dots, then no smoothing and no glow
      this.scale = Math.max(0.55, this.scale - 0.12); this.slow = 0; this.ms = 16; return true; }
    if (this.slow > 90 && this.level > 0) { this.level = 0; this.main.samples = 0; this.main.dispose(); this.r.shadowMap.autoUpdate = true; this.slow = 0; this.ms = 16; return true; }
    if (this.fast > 900 && this.scale < 1) { this.scale = Math.min(1, this.scale + 0.08); this.fast = 0; return true; }
    return false;
  }
}
