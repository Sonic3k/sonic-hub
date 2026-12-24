// PLANETS: seven worlds over a chart cut in dark glass, among the stars.
//# surf
float star(vec2 p, float k, float id, float few, out float hue) { vec2 q = p * k, i = floor(q), f = fract(q) - .5; float h = hash(i + id * 13.); hue = hash(i + id * 29. + 7.); vec2 at = (vec2(hash(i + id + 51.), hash(i + id + 93.)) - .5) * .7; float b = pow(hash(i + id * 3. + 17.), 5.), r = max((.012 + .030 * b) * k * .35, 1.05 * k / uView.z); return step(1. - few, h) * smoothstep(r, r * .25, length(f - at)) * (.18 + 1.4 * b); }
vec3 heaven(vec2 p) {
  float h1, h2, h3; vec3 c = vec3(.0035, .0050, .0125); vec2 q = spin(.55) * (p - 4.5); float band_ = exp(-sq((q.y + 1.2 * (grain(q * .16, 3.).x - .5)) / 4.2)), dust = fbm(q * .42, 5.), dark = smoothstep(.42, .70, fbm(q * vec2(.35, .8) + 9., 8.)) * band_; c += vec3(.030, .034, .050) * band_ * smoothstep(.25, .8, dust) * (1. - .75 * dark);
  c += mix(vec3(1., .82, .62), vec3(.72, .84, 1.), h1) * 0.; float a = star(p, 4.6, 1., .10 + .22 * band_, h1), b = star(p, 1.7, 2., .20, h2), d = star(p, 9., 3., .05 + .34 * band_, h3) * .42; c += mix(vec3(1., .78, .55), vec3(.70, .82, 1.), h1) * a + mix(vec3(1., .80, .60), vec3(.75, .86, 1.), h2) * b * 1.5 + vec3(.8, .88, 1.) * d; return c;
}
void table(vec2 p, inout Surf s) {
  s.alb = heaven(p); s.gloss = 0.; vec2 q = p - uTray.xy; float r = min(uTray.z, uTray.w), d = roundBox(q, uTray.zw, r), px = 1.2 / uView.z; float in_ = smoothstep(px, -px, d); s.alb = mix(s.alb, s.alb * .25 + vec3(.010, .015, .030), in_); s.alb += vec3(.30, .42, .62) * smoothstep(.012 + px, .012 - px, abs(d + .012)) * .55;
}
void chart(vec2 p, inout Surf s, bool front) {
  vec2 m = p - 4.5; float R = 4.5 + uRim.x, d = roundBox(m, vec2(R), uRim.w), px = 1.1 / uView.z; vec3 c = heaven(p + 20.) * .30 + vec3(.0085, .0135, .029) * (1. + .5 * smoothstep(4., 0., length(m))), line = vec3(.20, .34, .58); float l = length(m);
  if (front) {
    float g = 0.; for (int i = 1; i <= 5; i++) g += smoothstep(px, 0., abs(l - float(i) * 1.12 + .2)) * .16;                                                                  // orbits
    if (max(abs(m.x), abs(m.y)) < 4.51) { vec2 a = abs(fract(p + .5) - .5); float e = min(a.x, a.y), far = max(a.x, a.y); g = g * .8 + smoothstep(.006 + px * .8, .006 - px * .2, e) * (.15 + .42 * smoothstep(.13, .10, far)); g = max(g, smoothstep(.026 + px, .026 - px, length(a)) * .8); } else g = 0.;
    float ring = roundBox(m, vec2(4.5 + uRim.y), uRim.w - (uRim.x - uRim.y)), v = abs(ring) - uRim.z * 1.12; c = mix(c, vec3(.0025, .0035, .007), smoothstep(px, -px, v)); g += smoothstep(px * 1.1, 0., abs(v)) * .55;
    float edge = roundBox(m, vec2(4.5 + uRim.y + uRim.z * 1.12), .4); vec2 a2 = abs(m); float along = a2.x > a2.y ? m.y : m.x, out_ = max(a2.x, a2.y) - (4.5 + uRim.y + uRim.z * 1.12), tick = fract(along * 4. + .5) - .5, big = abs(fract(along / 1.5 + .5) - .5) * 1.5; if (abs(along) < 4.6) g += smoothstep(px * 4. * 1.1, 0., abs(tick)) * step(out_, big < .06 ? .11 : .055) * step(.0, out_) * .8;
    vec2 t = vec2(m.x, abs(m.y) - (4.5 + (uRim.x + uRim.y + uRim.z) * .5 + .02)); g += smoothstep(px, -px, abs(length(t) - .055)) * 1.6 * step(length(t), .08); c += line * g;
  }
  c += vec3(.36, .50, .74) * smoothstep(.016 + px, .016 - px, abs(d + .016)) * .8; s.alb = c; s.gloss = 1.; s.n = vec2(0.);
}
void board(vec2 p, inout Surf s) { chart(p, s, true); }
void back(vec2 p, inout Surf s) { chart(p, s, false); }
//# light
#define LIT
uniform sampler2D uGlow;
vec3 lit(vec2 p, Surf s) {
  vec3 c = s.alb; if (s.gloss < .5) { float l = lum(c); c *= 1. + .55 * smoothstep(.05, .4, l) * (grain(vec3(floor(p * 5.5) * .77, uTime * 1.4)).x - .5) * 2.; }
  float dawn = smoothstep(.10, .0, uDay) + smoothstep(.90, 1., uDay); vec2 sun = 4.5 + normalize(uSun.xy + 1e-3) * 11.; float d = length(p - sun); vec3 k = mix(vec3(1., .80, .58), vec3(1., .52, .26), dawn); c += k * (exp(-d * .36) * .30 + exp(-d * 1.2) * .9) * (.35 + .65 * dawn) * (s.gloss > .5 ? .10 : 1.); return c;      // the light of the sun they turn to, from just outside the picture
}
//# ball
vec3 env(vec3 r) { return vec3(0.); }
vec3 world(vec3 q, int c, float sd, out float cloud) {
  cloud = 0.; float lat = q.y;
  if (c == 0) { float a = fbm(q * 2.1 + sd), b = fbm(q * 5.2 + sd + 3.); vec3 k = mix(vec3(.50, .030, .010), vec3(.78, .095, .030), smoothstep(.25, .75, b)); k = mix(k, vec3(.13, .010, .010), smoothstep(.50, .68, a) * .85); return mix(k, vec3(.95, .90, .86), smoothstep(.80, .88, abs(lat) + (b - .5) * .28)); }
  if (c == 1) { float w = (grain(vec3(q.x * 2., lat * 7., q.z * 2.) + sd).x - .5) * .16 + (grain(vec3(q.x * 5., lat * 16., q.z * 5.) + sd).y - .5) * .07, y = lat + w, b = sin(y * 13.) * .5 + .5, f = sin(y * 31. + 1.) * .5 + .5; vec3 k = mix(vec3(.80, .26, .040), vec3(.98, .62, .28), b); k = mix(k, vec3(.40, .095, .018), smoothstep(.55, .95, f) * .55); vec2 g = vec2(atan(q.x, q.z), lat - .30); g.x *= .8; float o = length(g * vec2(1., 1.9)); k = mix(k, vec3(.70, .085, .020), smoothstep(.33, .25, o)); return mix(k, vec3(1., .74, .46), smoothstep(.05, .0, abs(o - .33)) * .7); }
  if (c == 2) { float w = (grain(vec3(q.x * 1.5, lat * 8., q.z * 1.5) + sd).x - .5) * .06, b = sin((lat + w) * 17.) * .5 + .5; return mix(vec3(.90, .62, .12), vec3(1., .84, .36), b); }
  if (c == 3) { float a = fbm(q * 1.7 + sd), b = fbm(q * 5. + sd + 5.), land = smoothstep(.47, .50, a + (b - .5) * .18); vec3 k = mix(vec3(.004, .115, .095), vec3(.006, .19, .13), smoothstep(.36, .47, a)); k = mix(k, mix(vec3(.035, .36, .050), vec3(.24, .46, .08), smoothstep(.45, .75, b)), land); cloud = smoothstep(.54, .72, fbm(vec3(q.x * 1.8, lat * 3.4, q.z * 1.8) + sd + uTime * .012 + 11.)) * .85; return k; }
  if (c == 4) { float w = (grain(vec3(q.x * 1.6, lat * 5., q.z * 1.6) + sd).x - .5) * .22, b = sin((lat + w) * 9.) * .5 + .5; vec3 k = mix(vec3(.010, .070, .52), vec3(.040, .22, .86), b); vec2 g = vec2(atan(q.x, q.z), lat + .25); k = mix(k, vec3(.006, .030, .26), smoothstep(.34, .20, length(g * vec2(1., 1.8)))); cloud = smoothstep(.70, .84, grain(vec3(q.x * 2.2, lat * 15., q.z * 2.2) + sd).y) * .75; return k; }
  if (c == 5) { vec3 w = q + (vec3(grain(q * 1.6 + sd).x, grain(q * 1.6 + sd + 5.).y, 0.) - .5) * .7; float b = sin(w.y * 11. + 1.) * .5 + .5, f = fbm(vec3(w.x * 2., w.y * 7., w.z * 2.) + sd); vec3 k = mix(vec3(.21, .020, .44), vec3(.58, .12, .80), b); return mix(k, vec3(.96, .50, .92), smoothstep(.55, .80, f) * .75); }
  float a = fbm(q * 2.2 + sd), rim = 0., pit = 0.; vec3 k = mix(vec3(.60, .60, .62), vec3(.84, .835, .82), smoothstep(.35, .62, a));
  for (int o = 0; o < 2; o++) { float z = o == 0 ? 2.3 : 5.; vec3 w = q * z + sd, i = floor(w), f = w - i; for (int x = -1; x <= 1; x++) for (int y = -1; y <= 1; y++) for (int t = -1; t <= 1; t++) { vec3 g = vec3(x, y, t); vec4 h = texture(uNoise, (i + g + .5) / 32.); float r = .16 + .30 * h.w, d = length(g + h.xyz - f) / r; pit = max(pit, smoothstep(1., .75, d) * step(.35, h.w) * .9); rim = max(rim, smoothstep(.22, .0, abs(d - 1.08)) * step(.35, h.w)); } }
  return k * (1. - .40 * pit) + .16 * rim;
}
vec4 ball(vec2 uv, Ball b, float dot_) {
  float sd = b.seed * 23., size = b.c == 2 ? .74 : 1., fl = b.fx > 0. ? smoothstep(0., .30, b.fx) : 0.; vec3 L = normalize(vec3(uSun.xy / max(length(uSun.xy), .01) * .82, .60)), tint = uPal[b.c]; vec4 o = vec4(0.);
  if (b.fx > 0.) { size *= mix(1., .16, smoothstep(.0, .42, b.fx)); float wave = smoothstep(.25, 1., b.fx), l = length(uv), burst = smoothstep(.20, .42, b.fx) * smoothstep(1., .45, b.fx); vec3 c = tint * exp(-sq((l - wave * 2.1) / .09)) * (1. - wave) * 1.3 + mix(tint, vec3(1.), .7) * (exp(-l * l * 16.) * 3. + exp(-abs(uv.x) * 22. - abs(uv.y) * 2.2) * 1.6 + exp(-abs(uv.y) * 22. - abs(uv.x) * 2.2) * 1.6) * burst; o = vec4(c, 0.); if (b.fx > .5) return o * b.fade; }
  vec2 p = uv / size; float l = length(p), dt = dot_ / size, edge = smoothstep(1. + dt * .5, 1. - dt, l); vec3 n = vec3(p, sqrt(max(1. - l * l, 0.)));
  float t = uTime * (.10 + .55 * b.glow) + sd, cl; mat3 rot = b.rot; vec3 q = transpose(rot) * n; q.xz = spin(t) * q.xz; vec4 ringC = vec4(0.); float ringZ = -9.;
  if (b.c == 2) { vec3 N = normalize(vec3(.30, -.78, .46)); float z = -(N.x * p.x + N.y * p.y) / N.z, rr = length(vec3(p, z)); if (rr > 1.22 && rr < 1.92) { float g = grain(vec3(rr * 16., 3., 1.)).x * .6 + grain(vec3(rr * 40., 5., 1.)).y * .4, a = smoothstep(1.22, 1.27, rr) * smoothstep(1.92, 1.86, rr) * (.55 + .45 * g) * (1. - .85 * smoothstep(.030, .012, abs(rr - 1.62))); vec3 at = vec3(p, z); float sh = dot(at, L), off = length(at - L * sh); a *= 1.; ringC = vec4(mix(vec3(.78, .58, .26), vec3(1., .88, .60), g) * (sh < 0. && off < 1. ? .10 : .85), 1.) * a; ringZ = z; } }
  if (edge > 0.) {
    vec3 c = world(q, b.c, b.c == 6 || b.c == 3 || b.c == 0 ? sd : 0., cl); float d = dot(n, L), day = smoothstep(-.20, .80, d), r2 = pow(1. - n.z, 3.); c = mix(c, vec3(.96), cl);
    if (b.c == 2) { vec3 N = normalize(vec3(.30, -.78, .46)); float k = -dot(n, N) / dot(L, N); if (k > 0.) { float rr = length(n + L * k); c *= 1. - .55 * smoothstep(1.24, 1.30, rr) * smoothstep(1.92, 1.86, rr); } }
    vec3 col = c * (day * 1.75 + .13) + tint * .035; if (b.c == 3) col += vec3(.7, .9, 1.) * pow(sat(dot(reflect(vec3(0., 0., -1.), n), L)), 30.) * .35 * (1. - cl) * step(c.r, .03); if (b.c != 6 && b.c != 0) col += mix(tint, vec3(.7, .85, 1.), .35) * r2 * (.18 + 1.1 * day); col += tint * b.glow * .10; col = mix(col, vec3(1.5), fl); o += vec4(col, 1.) * edge;
  }
  if (l > .9 && b.c != 6) { float air = exp(-max(l - 1., 0.) * (b.c == 0 ? 16. : 9.)) * (1. - edge); o.rgb += mix(tint, vec3(.75, .88, 1.), .25) * air * (.10 + .55 * smoothstep(-.5, .8, dot(normalize(p), normalize(L.xy)))) * (b.c == 0 ? .35 : .60); }
  if (ringC.a > 0.) { if (ringZ > n.z || l > 1.) o = ringC + o * (1. - ringC.a); }
  if (b.glow > .02) { float a = uTime * 3.1; vec3 at = vec3(cos(a) * 1.52, sin(a) * .62 + cos(a) * .34, sin(a) * 1.4); float d = length(uv - at.xy) / .15; if (d < 1.1 && (at.z > 0. || length(at.xy) > size)) { vec3 m = vec3((uv - at.xy) / .15, 0.); m.z = sqrt(max(1. - dot(m.xy, m.xy), 0.)); o = mix(o, vec4(vec3(.85, .85, .88) * (.12 + 1.3 * sat(dot(m, L))), 1.), smoothstep(1.05, .85, d) * b.glow); } }      // the picked one has a moon
  return o * b.fade;
}
//# shade
vec4 shade(vec2 q, Ball b) { float l = length(q); if (b.fx > 0.) return vec4(0.); return vec4(uPal[b.c] * exp(-l * l * .9) * .050 * (1. + b.glow * 1.6), exp(-l * l * 1.3) * .35 * (1. - b.glow * .5)) * b.fade * smoothstep(4., 2., l); }
//# bit
#define BIT
vec4 bit(vec2 uv, Ball b) { float d = dot(uv, uv); vec3 c = uPal[b.c]; if (b.kind > .5) return vec4((mix(c, vec3(1.), .75) * exp(-d * 26.) * 2.4 + c * exp(-d * 5.) * .7) * smoothstep(1., .8, b.fx), 0.); return vec4(mix(c, vec3(1.), .25) * exp(-d * 6.) * .85 * sq(1. - b.fx), 0.); }
//# band
#define CAP .03
vec4 band(float at, float v, float in_, vec3 c, int id, float fresh, vec2 p) {                 // rings, as Saturn has them: grooves of ice and dust
  float g = grain(vec3(v * 8., float(id) * 3., 1.)).x * .55 + grain(vec3(v * 21., float(id) * 5., 4.)).y * .45, ice = step(.986, hash(vec2(at * 46., v * 9. + 40.))), a = smoothstep(1., .88, abs(v)) * (.70 + .30 * smoothstep(.25, .5, g)) * smoothstep(0., .8, in_); vec3 k = c * (.40 + 1.05 * g) + mix(c, vec3(1.), .5) * smoothstep(.62, .85, g) * .30 + ice * .7; return vec4(k * (1. + fresh * 1.6) + c * fresh * .5, 1.) * a;
}
//# over
vec3 over(vec3 c, vec2 p, Surf s, Reach r) {                                                   // the lines of the chart light up round the squares a picked world can get to
  if (any(lessThan(p, vec2(0.))) || any(greaterThan(p, vec2(9.)))) return c;
  vec2 f = fract(p) - .5; float e = .5 - max(abs(f.x), abs(f.y)), d = length(f), line = smoothstep(.026, .004, e), air = exp(-e * 13.); vec3 k = mix(vec3(.30, .55, 1.), r.tint, .25);
  c += k * (r.on * (line * .20 + air * .045 + .012) + r.front * (line * .8 + air * .22 + .05)); float o = exp(-sq(d / .050)), halo = exp(-d * 11.), ring = exp(-sq((d - .40) / .014)), dash = smoothstep(.1, .2, abs(fract(atan(f.y, f.x) / 6.2832 * 16. + uTime * .5) - .5));
  c += (mix(r.tint, vec3(1.), .4) * o + r.tint * halo * .25) * r.way; return c + (mix(r.tint, vec3(1.), .35) * ring * dash * 1.2 + r.tint * halo * .2) * r.to;
}
