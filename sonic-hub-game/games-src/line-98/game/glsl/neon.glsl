// NEON: rings of glass tube with the current on, over a sheet of black glass, on a wet street.
//# surf
void table(vec2 p, inout Surf s) {
  // asphalt after rain: stones in tar, and water standing in the low places
  float a = grain(p * 16., 2.).x, b = grain(p * 34., 5.).y, c = grain(p * 7., 9.).z, low = fbm(p * .30 + 4., 3.) + .12 * (grain(p * 1.7, 12.).x - .5), wet = smoothstep(.545, .60, low); float h = a * .5 + b * .35 + c * .3;
  vec2 n = vec2(grain((p + vec2(.012, 0.)) * 16., 2.).x - a, grain((p + vec2(0., .012)) * 16., 2.).x - a) * -9. + vec2(grain((p + vec2(.006, 0.)) * 34., 5.).y - b, grain((p + vec2(0., .006)) * 34., 5.).y - b) * -6.;
  s.alb = vec3(.034, .035, .042) * (.55 + .8 * h) * mix(1., .35, wet); s.n = mix(n * .5, vec2(0.), wet); s.gloss = mix(.55, 1., wet); s.ao = mix(.75 + .25 * h, 1., wet);
  vec2 q = p - uTray.xy; float r = .14, d = roundBox(q, uTray.zw, r), px = 1.5 / uView.z;
  if (d < .5) { float in_ = smoothstep(px, -px, d), frame = smoothstep(-.035 - px, -.035 + px, d); s.ao *= mix(.3, 1., smoothstep(0., .4, d)); s.alb = mix(s.alb, mix(vec3(.008, .009, .013), vec3(.16, .17, .20), frame), in_); s.n = mix(s.n, vec2(0.), in_); s.gloss = mix(s.gloss, .97, in_); s.ao = mix(s.ao, 1., in_); }
}
void sheet(vec2 p, inout Surf s, bool front) {
  vec2 m = p - 4.5; float R = 4.5 + uRim.x, d = roundBox(m, vec2(R), uRim.w), px = 1.2 / uView.z; vec2 e = vec2(roundBox(m + vec2(.01, 0.), vec2(R), uRim.w) - d, roundBox(m + vec2(0., .01), vec2(R), uRim.w) - d) / .01;
  float frame = smoothstep(-.075 - px, -.075 + px, d), brushed = grain(vec3(abs(m.x) > abs(m.y) ? p.yx * vec2(1., 70.) : p * vec2(1., 70.), 4.)).x; vec3 c = mix(vec3(.0065, .0072, .0105), vec3(.13, .14, .165) * (.8 + .4 * brushed), frame); s.gloss = mix(.97, .72, frame); s.n = e * frame * (smoothstep(-.075, 0., d) * 1.5 - .5); s.ao = 1.;
  if (front) {
    float ring = roundBox(m, vec2(4.5 + uRim.y), uRim.w - (uRim.x - uRim.y)), v = abs(ring) / uRim.z; c = mix(c, vec3(.045, .048, .058), smoothstep(1.25 + px * 8., 1.25, v)); c = mix(c, vec3(.004), smoothstep(1.02 + px * 8., 1.02, v)); s.gloss = mix(s.gloss, .5, smoothstep(1.02 + px * 8., 1.02, v));
    vec2 a = vec2(abs(m.x), abs(m.y)), t = vec2(m.x, a.y - (4.5 + (uRim.x - .075 + uRim.y + uRim.z * 1.2) * .5)); c = mix(c, vec3(.55, .56, .60), smoothstep(px, -px, abs(t.x) + abs(t.y) - .045));
    if (max(a.x, a.y) < 4.52) { vec2 g = abs(fract(p + .5) - .5); float l = min(g.x, g.y), w = .007; c = mix(c, vec3(.040, .046, .066), smoothstep(w + px * .8, w - px * .3, l)); float dot2 = length(g); c = mix(c, vec3(.13, .145, .19), smoothstep(.024 + px, .024 - px, dot2)); }
  }
  s.alb = c;
}
void board(vec2 p, inout Surf s) { sheet(p, s, true); }
void back(vec2 p, inout Surf s) { sheet(p, s, false); }
//# light
#define LIT
uniform sampler2D uGlow;
vec3 heaven() { return mix(mix(vec3(.052, .040, .092), vec3(.115, .052, .098), smoothstep(.30, .02, uDay) + smoothstep(.70, .98, uDay)), vec3(.022, .030, .070), smoothstep(.15, .45, uDay) * smoothstep(.95, .65, uDay)); }
vec3 glowAt(vec2 p) { vec2 k = (p + 1.5) / 12.; vec2 e = smoothstep(vec2(-.02), vec2(.05), k) * smoothstep(vec2(1.02), vec2(.95), k); vec2 h = vec2(.55 / 96.); return (texture(uGlow, k + h).rgb + texture(uGlow, k - h).rgb + texture(uGlow, k + vec2(h.x, -h.y)).rgb + texture(uGlow, k - vec2(h.x, -h.y)).rgb) * .25 * e.x * e.y; }
vec3 lit(vec2 p, Surf s) {
  vec3 sky = heaven(); vec2 n = s.n; float rain = 0.;
  if (s.gloss > .94 && s.alb.r < .03) {                                                        // rings where drops fall in the puddles
    for (int i = 0; i < 3; i++) { float k = 1.3 + .5 * float(i); vec2 c = floor(p / k + float(i) * 7.3), f = p - (c + .5 - float(i) * 7.3) * k; float t = uTime * .55 + hash(c + float(i) * 31.) * 9., life = fract(t); vec2 at = (vec2(hash(c + floor(t) * 3. + 5.), hash(c + floor(t) * 3. + 9.)) - .5) * k * .5; float d = length(f - at), ring = sin((d - life * .62) * 34.) * exp(-sq((d - life * .62) / .085)) * (1. - life) * step(hash(c + floor(t) + 77.), .55); n += normalize(f - at + 1e-4) * ring * .55; rain += abs(ring); }
    if (max(abs(p.x - 4.5), abs(p.y - 4.5)) < 4.5 + uRim.x) { n = s.n; rain = 0.; }
  }
  // two signs somewhere up the street, seen in what is wet
  vec2 lo = -uView.xy / uView.z, hi = (uRes - uView.xy) / uView.z, w = p + n * 3.2; vec3 far = vec3(1., .10, .55) * exp(-length((w - vec2(lo.x - .5, lo.y + 1.2)) * vec2(.30, .20))) + vec3(.05, .55, 1.) * exp(-length((w - vec2(hi.x + .3, hi.y - 1.4)) * vec2(.30, .19))) + vec3(1., .45, .08) * exp(-length((w - vec2(hi.x + .6, lo.y - .2)) * vec2(.42, .34))) * .5;
  bool on_ = max(abs(p.x - 4.5), abs(p.y - 4.5)) < 4.5 + uRim.x; sky += far * (on_ ? .012 : .16);
  vec3 g = glowAt(p + n * .55) + glowAt(p + n * 1.1 + vec2(0., .10)) * s.gloss; g = g * g / (g + .55); vec3 c = s.alb * (sky * 5. + g * 7.) * s.ao; c += g * s.gloss * s.gloss * (.050 + .30 * smoothstep(.0, .35, length(n))) + sky * s.gloss * (.16 + .55 * sat(-n.y)); return c + vec3(.5, .6, .8) * rain * .035;
}
//# ball
vec3 env(vec3 r) { return vec3(0.); }
vec4 ball(vec2 uv, Ball b, float dot_) {
  vec3 c = uPal[b.c]; float l = length(uv), an = atan(uv.x, -uv.y) / 6.2832 + .5, R = .74, tube = .135; float on = 1., from = b.pull.x, much = 1. - b.pull.y;    // pull: a ring that is opening — where its gap begins, how much of it is gone
  float gap = fract(an - from), ends = much >= 1. ? 9. : min(gap, much - gap) * 6.2832 * R; float d = abs(l - R) / tube; if (ends < 0.) { vec2 e1 = vec2(sin((from + .5 + 0.) * 6.2832), -cos((from + .5) * 6.2832)) * R, e2 = vec2(sin((from + .5 + much) * 6.2832), -cos((from + .5 + much) * 6.2832)) * R; d = min(length(uv - e1), length(uv - e2)) / tube; }
  if (much <= .004) return vec4(0.);
  float flick = 1. - .05 * step(.93, grain(vec3(uTime * 9., b.seed * 40., 1.)).x), power = (b.kind > .5 && b.kind < 1.5 ? .85 : 1.) * flick * (1. + b.glow * (.35 + .12 * sin(uTime * 9.))) * (much <= .0 ? 0. : 1.);
  if (b.fx > 0.) { power *= b.fx < .35 ? 1. + b.fx * 7. : exp(-(b.fx - .35) * 9.) * 3.4; }
  float core = exp(-d * d * 5.5), glass = smoothstep(1.12 + dot_ / tube, 1.12 - dot_ / tube, d), halo = exp(-max(d - 1., 0.) * tube / .20) * .30 + exp(-max(d - 1., 0.) * tube / .55) * .10, z = sqrt(max(1. - d * d / 1.26, 0.));
  vec3 hot = mix(c, vec3(1.), .80), col = (c * (1.25 + .55 * z) * glass + hot * core * 1.35) * power, air = c * halo * power * 1.25; vec3 inside = c * smoothstep(R, .0, l) * .055 * power;
  col += glass * (vec3(.75, .8, .95) * smoothstep(.24, .0, abs(d * sign(uv.y + uv.x * .4) + .52)) * .10 * z); air *= smoothstep(2.45, 2.45 * .55, l);
  return vec4(col + (air + inside) * (1. - glass), glass * .96) * b.fade;
}
//# shade
vec4 shade(vec2 q, Ball b) {                                                                   // what the black glass gives back of it
  q.y -= .16; float l = length(q), d = abs(l - .74); vec3 c = uPal[b.c]; float on = 1. - b.pull.y; if (b.fx > 0.) on *= b.fx < .35 ? 1. + b.fx * 7. : exp(-(b.fx - .35) * 9.) * 3.; return vec4(c * exp(-d * d * 22.) * .34 * on * (1. + b.glow * .5), 0.) * b.fade * smoothstep(1.6, 1.1, l);
}
//# bit
#define BIT
vec4 bit(vec2 uv, Ball b) { vec2 q = (b.rot * vec3(uv, 0.)).xy; float d = length(q * vec2(.42, 2.6)); vec3 c = uPal[b.c]; return vec4((mix(c, vec3(1.), .5) * exp(-d * d * 9.) * 2.2 + c * exp(-dot(uv, uv) * 5.) * .35) * sq(1. - b.fx), 0.); }
//# band
#define CAP .07
vec4 band(float at, float v, float in_, vec3 c, int id, float fresh, vec2 p) {
  float x = 1. - in_, w = sqrt(sat(1. - x * x * .9)), k = abs(v) / max(w * .80, .05), core = exp(-k * k * 6.), glass = smoothstep(1.06, .92, k), power = 1. + fresh * 1.1; vec3 hot = mix(c, vec3(1.), .75);
  return vec4((c * (1.05 + .5 * sqrt(sat(1. - k * k))) * glass + hot * core * .95) * power + c * exp(-max(k - 1., 0.) * 3.) * .25 * power, glass * .96);
}
//# over
vec3 over(vec3 c, vec2 p, Surf s, Reach r) {                                                   // the lines under the glass come on round the squares a picked ring can get to
  if (any(lessThan(p, vec2(0.))) || any(greaterThan(p, vec2(9.)))) return c;
  vec2 q = abs(fract(p) - .5); float e = .5 - max(q.x, q.y), line = exp(-sq(e / .020)), air = exp(-e * 15.); vec3 t = mix(r.tint, vec3(.55, .75, 1.), .35);
  c += t * (r.on * (line * .34 + air * .050 + .004) + r.front * (line * 1.5 + air * .22 + .02)); float d = length(fract(p) - .5), dot2 = exp(-sq(d / .055)), glow = exp(-d * 9.), ring = exp(-sq((d - .296) / .022));
  c += (mix(r.tint, vec3(1.), .5) * dot2 * 1.6 + r.tint * glow * .30) * r.way; return c + (mix(r.tint, vec3(1.), .4) * ring * .9 + r.tint * exp(-abs(d - .296) * 14.) * .25) * r.to;
}
