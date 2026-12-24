// STONE: polished balls of jasper, tiger's eye, yellow jade, malachite, lapis, charoite and howlite, on marble inlaid with
// brass, on a desk of green leather.
//# surf
vec3 brass(vec2 p, out float gl) { gl = .82; return vec3(.46, .27, .070) * (.86 + .20 * grain(p * vec2(3., 60.), 31.).x); }
float pebbles(vec2 p, out vec2 n) {                                                            // the grain of leather: cells pressed against one another
  vec2 i = floor(p), f = p - i, best = vec2(0.); float a = 9., b = 9.;
  for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) { vec2 g = vec2(x, y), o = vec2(hash(i + g), hash(i + g + 57.)) * .8 + .1, r = g + o - f; float d = dot(r, r); if (d < a) { b = a; a = d; best = r; } else if (d < b) b = d; }
  n = -best * smoothstep(.0, .5, sqrt(a)) * 1.1; return sqrt(b) - sqrt(a);
}
vec3 marble(vec2 p, float id) {
  vec2 w = p + (vec2(grain(p * .55, id).x, grain(p * .55, id + 4.).y) - .5) * 2.4 + (vec2(grain(p * 1.7, id + 8.).x, grain(p * 1.7, id + 12.).y) - .5) * .7; float v = abs(grain(w * .62, id + 20.).x - .5), u = abs(grain(w * 1.35 + 9., id + 24.).y - .5), t = abs(grain(w * 3.1, id + 28.).z - .5);
  float vein = smoothstep(.060, .0, v) * .95 * (.35 + .65 * grain(p * .9, id + 40.).x) + smoothstep(.028, .0, u) * .40 * grain(p * 1.4, id + 44.).y + smoothstep(.022, .0, t) * .16;
  vec3 c = mix(vec3(.385, .300, .205), vec3(.500, .410, .300), smoothstep(.30, .70, fbm(p * .8, id + 33.))); c = mix(c, vec3(.60, .52, .41), smoothstep(.50, .85, grain(w * .5, id + 50.).w) * .7); return mix(c, vec3(.150, .072, .030), sat(vein) * .80);
}
void table(vec2 p, inout Surf s) {
  vec2 n, n2; float h = pebbles(p * 15. + grain(p * 3., 2.).xy, n), px = uView.z / 15., f = smoothstep(2., 5., px); float big = pebbles(p * 6.1 + 40., n2);
  s.alb = vec3(.0055, .036, .024) * (.80 + .35 * smoothstep(.0, .35, h) * f + .25 * grain(p * .35, 7.).x); s.n = n * .55 * f + n2 * .10 + (grain(p * .3, 9.).xy - .5) * .25; s.gloss = .34 + .05 * h; s.ao = mix(1., .68 + .32 * smoothstep(0., .22, h), f);
  // the dish: a slab of the same marble, brass round it
  vec2 q = p - uTray.xy; float r = .16, d = roundBox(q, uTray.zw, r), dot_ = 1.5 / uView.z;
  if (d < .6) { float in_ = smoothstep(dot_, -dot_, d), gl; vec2 e = vec2(roundBox(q + vec2(.01, 0.), uTray.zw, r) - d, roundBox(q + vec2(0., .01), uTray.zw, r) - d) / .01; s.ao *= mix(.40, 1., smoothstep(0., .5, d)); vec3 b = brass(p, gl); float m = smoothstep(-.075 + dot_, -.075 - dot_, d); vec3 c = mix(b, marble(p + 17., 60.), m);
    s.alb = mix(s.alb, c, in_); s.gloss = mix(s.gloss, mix(gl, .88, m), in_); s.n = mix(s.n, e * mix(smoothstep(-.075, 0., d) * 1.4 - .5, 0., m), in_); s.ao = mix(s.ao, 1., in_); }
}
void slab(vec2 p, inout Surf s, bool front) {
  vec2 m = p - 4.5; float R = 4.5 + uRim.x, d = roundBox(m, vec2(R), uRim.w), dot_ = 1.2 / uView.z, gl; vec2 e = vec2(roundBox(m + vec2(.01, 0.), vec2(R), uRim.w) - d, roundBox(m + vec2(0., .01), vec2(R), uRim.w) - d) / .01;
  vec3 c = marble(p, front ? 3. : 71.); s.gloss = .90; s.n = vec2(0.); s.ao = 1.;
  float edge = -.085, k = smoothstep(edge - dot_, edge + dot_, d); vec3 b = brass(p, gl); c = mix(c, b, k); s.gloss = mix(s.gloss, gl, k); s.n = e * k * (smoothstep(edge, 0., d) * 1.5 - .45);
  if (front) {
    float ring = roundBox(m, vec2(4.5 + uRim.y), uRim.w - (uRim.x - uRim.y)), v = ring / (uRim.z * 1.12), av = abs(v), in_ = smoothstep(1.0 + dot_ * 6., 1.0, av), lip = smoothstep(1.32, 1.24, av) * smoothstep(1.0, 1.08, av);
    c = mix(c, b, lip); s.gloss = mix(s.gloss, gl, lip); s.n += e * sign(v) * lip * .7; c = mix(c, vec3(.045, .030, .018), in_); s.gloss = mix(s.gloss, .5, in_); s.ao *= mix(1., .55 + .3 * av, in_); s.n = mix(s.n, -e * v * .4, in_);
    vec2 a = vec2(abs(m.x), abs(m.y)), t = vec2(m.x, a.y - (4.5 + (uRim.x + uRim.y + uRim.z) * .5 - .02)); float mark = abs(t.x) + abs(t.y) - (uRim.x - uRim.y - uRim.z) * .23, o = smoothstep(dot_, -dot_, mark); c = mix(c, b, o); s.n = mix(s.n, normalize(vec2(sign(t.x), sign(t.y)) + 1e-3) * .5, o); s.gloss = mix(s.gloss, gl, o);
    if (max(a.x, a.y) < 4.53) {
      vec2 g = abs(fract(p + .5) - .5), w = fract(p) - .5; float line = min(g.x, g.y), wide = .013; float on = smoothstep(wide + dot_ * .6, wide - dot_ * .4, line); vec2 way = g.x < g.y ? vec2(sign(.5 - fract(p.x + .5)), 0.) : vec2(0., sign(.5 - fract(p.y + .5)));
      c *= mix(.955, 1.035, mod(floor(p.x) + floor(p.y), 2.)); c *= 1. - .34 * smoothstep(wide + .025, wide, line) * (1. - on); c *= 1. - .22 * smoothstep(.05, .0, line); c = mix(c, b * 1.05, on); s.gloss = mix(s.gloss, gl, on); s.n = mix(s.n, way * .55 * smoothstep(0., wide, line), on);
      float stud = length(g), so = smoothstep(.046 + dot_ * .6, .046 - dot_ * .6, stud); c = mix(c, b * 1.1, so); s.n = mix(s.n, (fract(p + .5) - .5) / .046 * .9, so); s.gloss = mix(s.gloss, gl, so);
    }
  }
  s.alb = c;
}
void board(vec2 p, inout Surf s) { slab(p, s, true); }
void back(vec2 p, inout Surf s) { slab(p, s, false); }
//# ball
vec3 env(vec3 r) {
  vec3 c = mix(vec3(.10, .085, .06), uSky * 1.1, smoothstep(-.3, .8, r.z)), w = normalize(vec3(uSun.xy * 1.15, .62)), u = normalize(cross(w, vec3(0., 0., 1.))), v = cross(u, w); float f = dot(r, w);
  if (f > .2) { vec2 q = vec2(dot(r, u), dot(r, v)) / f; vec2 a = abs(q) - vec2(.42, .34); c += smoothstep(.04, -.04, max(a.x, a.y)) * smoothstep(.02, .05, abs(q.x)) * smoothstep(.02, .05, abs(q.y)) * (uSunCol * 9. + uSky * 8.); }
  vec3 l = normalize(uLampAt - vec3(4.5, 4.5, 0.)); return c + uLampCol * uNight * (pow(sat(dot(r, l)), 150.) * 12. + pow(sat(dot(r, l)), 12.) * .3);
}
vec3 mineral(vec3 q, int c, float seed, out float glint) {                                     // q: a spot on the ball, turned with it
  glint = 0.; vec3 o = q + seed * 13.;
  if (c == 0) { float a = grain(o * 1.5).x * 2.2 + q.y * 1.4, b = abs(fract(a * 1.6) - .5) * 2., d = fbm(o * 2.6); vec3 k = mix(vec3(.46, .020, .012), vec3(.70, .085, .030), smoothstep(.2, .9, b) * .7 + .3 * d); return mix(k, vec3(.86, .36, .22), smoothstep(.93, 1., b) * .55 * d); }
  if (c == 1) { float a = q.x * 5.5 + grain(o * vec3(.8, 1.6, 1.6)).x * 3.4, b = .5 + .5 * sin(a * 2.4), silk = grain(vec3(q.x * 2., q.y * 26., q.z * 26.) + seed * 9.).y; glint = b; return mix(vec3(.115, .036, .008), vec3(.78, .34, .050), pow(b, 1.3)) * (.70 + .5 * silk); }
  if (c == 2) { float d = fbm(o * 1.6), e = grain(o * 4.5).z; vec3 k = mix(vec3(.84, .55, .030), vec3(.95, .80, .24), smoothstep(.30, .72, d)); return mix(k, vec3(.98, .92, .62), smoothstep(.62, .9, e) * .35); }
  if (c == 3) { vec3 w = o * .95 + (vec3(grain(o * 1.1).x, grain(o * 1.1 + 5.).y, grain(o * 1.1 + 9.).z) - .5) * 1.3; float r = length(fract(w * .62) - .5) * 9. + grain(o * 2.4).w * 1.3, b = .5 + .5 * sin(r * 3.2), t = .5 + .5 * sin(r * 7.9 + 1.); return mix(vec3(.004, .115, .060), vec3(.060, .52, .29), b * .75 + t * .25); }
  if (c == 4) { float d = fbm(o * 2.3), g = grain(o * 17.).x, w = grain(o * 1.9 + 4.).y; vec3 k = mix(vec3(.008, .022, .215), vec3(.022, .085, .52), smoothstep(.3, .75, d)); k = mix(k, vec3(.42, .50, .70), smoothstep(.70, .86, w) * .55); float f = smoothstep(.80, .86, g) * smoothstep(.45, .6, grain(o * 5.).z); glint = f * 1.4; return mix(k, vec3(.95, .66, .20), f); }
  if (c == 5) { vec3 w = o + (vec3(grain(o * 1.3).x, grain(o * 1.3 + 7.).y, 0.) - .5) * 1.8; float f = grain(vec3(w.x * 1.4, w.y * 8., w.z * 8.)).x, g = grain(vec3(w.x * 2.4, w.y * 19., w.z * 19.)).y; vec3 k = mix(vec3(.190, .016, .240), vec3(.62, .140, .68), f); k = mix(k, vec3(.92, .66, .92), smoothstep(.62, .92, g) * .55); return k; }
  float a = 9., b = 9.; vec3 w = o * 1.9 + (grain(o * 2.2).xyz - .5) * .9, i = floor(w), f = w - i; for (int z = -1; z <= 1; z++) for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) { vec3 g = vec3(x, y, z), r = g + texture(uNoise, (i + g + .5) / 32.).xyz - f; float d = dot(r, r); if (d < a) { b = a; a = d; } else if (d < b) b = d; }
  return mix(vec3(.17, .165, .17), vec3(.90, .895, .87), smoothstep(.015, .115, sqrt(b) - sqrt(a)) * .55 + .45 * smoothstep(.0, .05, sqrt(b) - sqrt(a)));
}
vec4 ball(vec2 uv, Ball b, float dot_) {
  float r2 = dot(uv, uv), edge = smoothstep(1. + dot_ * .5, 1. - dot_, sqrt(r2)); if (edge <= 0.) return vec4(0.);
  vec3 n = vec3(uv, sqrt(max(1. - r2, 0.))), q = transpose(b.rot) * n; float glint, on = sunlit(b.at + uv * b.r * .3); vec3 c = mineral(q, b.c, b.seed, glint); c = mix(c, c * c * 1.25, .42);
  if (b.fx > 0.) { vec3 w = q * 2.1 + b.seed * 9., i = floor(w), f = w - i; float a = 9., d2 = 9.; for (int z = -1; z <= 1; z++) for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) { vec3 g = vec3(x, y, z), r = g + texture(uNoise, (i + g + .5) / 32.).xyz - f; float d = dot(r, r); if (d < a) { d2 = a; a = d; } else if (d < d2) d2 = d; } float crack = sqrt(d2) - sqrt(a), w_ = b.fx * .16; c = mix(vec3(3.2, 2.2, 1.0) * (.4 + c), c, smoothstep(w_, w_ + .05, crack)); }   // light in the cracks
  vec3 fill = uSky * (.60 + .30 * n.z), sun = uSunCol * on, lamp = uLampCol * uNight, l = normalize(uLampAt - vec3(b.at, 0.)), R = reflect(vec3(0., 0., -1.), n);
  vec3 col = c * (fill + sun * sat(dot(n, uSun) * .92 + .08) * 1.02 + lamp * sat(dot(n, l) * .9 + .1) * .95 + vec3(.75, .62, .46) * lum(sun + fill) * .16 * sat(-n.z * .5 + sqrt(r2) - .35)); col += glint * (sun + lamp + fill * .4) * (b.c == 1 ? vec3(.9, .48, .12) * pow(sat(1. - abs(dot(normalize(cross(R, b.rot[0])), uSun))), 6.) * .55 : vec3(1., .7, .25) * .6);
  float F = .05 + .95 * pow(1. - n.z, 5.); vec3 see = env(R); if (R.z < .1) see = mix(see, vec3(.70, .60, .46) * (fill + sun * .9 + lamp * .5), .8); col += see * F * .95; col *= mix(1., .62, smoothstep(.80, 1., sqrt(r2)));
  col += vec3(1., .74, .36) * b.glow * (.04 + .45 * pow(1. - n.z, 2.)); return vec4(col, 1.) * edge * b.fade;
}
//# shade
vec4 shade(vec2 q, Ball b) {
  vec2 to = -uSun.xy / max(uSun.z, .16), dir = normalize(to + 1e-4); float far = min(length(to), 3.2), lift = b.z / b.r; vec2 l = vec2(dot(q, dir), dot(q, vec2(-dir.y, dir.x)));
  float along = (l.x - far * (.5 + lift)) / (1. + far * .5), soft = .14 + .10 * far + lift * .2, sh = smoothstep(1. + soft, 1. - soft * 1.6, length(vec2(along, l.y))) * sunlit(b.at) * smoothstep(0., .3, uSunCol.r);
  vec2 lp = (b.at - uLampAt.xy) / uLampAt.z * (1.1 + lift); float ls = smoothstep(1.3, .6, length(q - lp)) * uNight, foot = exp(-dot(q, q) * (1.6 + 3. * lift)) * (.60 - .3 * min(lift, 1.));
  return vec4(vec3(0.), 1. - (1. - sh * .66) * (1. - foot) * (1. - ls * .45)) * b.fade;
}
//# bit
#define BIT
vec4 bit(vec2 uv, Ball b) {                                                                    // chips of the stone, then dust
  if (b.kind > .5) { float d = dot(uv, uv); return vec4(uPal[b.c] * .8 + .25, 1.) * exp(-d * 4.) * .30 * sq(1. - b.fx); }
  vec2 q = (b.rot * vec3(uv, 0.)).xy; float a = atan(q.y, q.x), k = 5., s = 6.2832 / k, r = cos(floor(.5 + (a + b.seed * 6.) / s) * s - a - b.seed * 6.) * length(q) / (.62 + .2 * hash(vec2(floor((a + 3.2) * 1.6), b.seed * 99.))); float e = smoothstep(1., .90, r); if (e <= 0.) return vec4(0.);
  vec3 n = normalize(vec3(uv * .8 + vec2(hash(vec2(b.seed * 77., 3.)) - .5, hash(vec2(b.seed * 31., 9.)) - .5) * 1.2, .8)); vec3 c = uPal[b.c] * (.7 + .6 * grain(vec3(q * 2., b.seed * 30.)).x) * (uSky + uSunCol * sat(dot(n, uSun)) + uLampCol * uNight * .7); return vec4(c + pow(sat(dot(n, normalize(uSun + vec3(0., 0., 1.)))), 30.) * .8, 1.) * e * smoothstep(1., .75, b.fx);
}
//# band
#define CAP .02
vec4 band(float at, float v, float in_, vec3 c, int id, float fresh, vec2 p) {                 // slips of the same stones let into the brass
  float a = grain(vec3(p * 3.4, float(id) * 5.)).x, b = grain(vec3(p * 9., float(id) * 7. + 3.)).y, k = smoothstep(.0, 1., in_); vec3 col = c * (.62 + .55 * a + .25 * b);
  if (id == 3) col = mix(vec3(.004, .115, .060), vec3(.060, .52, .29), .5 + .5 * sin((p.x + p.y) * 26. + a * 9.)); if (id == 1) col = mix(vec3(.16, .05, .01), vec3(.80, .36, .055), .5 + .5 * sin((p.x - p.y) * 34. + a * 8.)); if (id == 6) col = mix(vec3(.88, .87, .84), vec3(.30), smoothstep(.10, .0, abs(a - .5)) * .7); if (id == 4) col = mix(vec3(.012, .035, .30), vec3(.95, .66, .20), smoothstep(.86, .92, grain(vec3(p * 26., 5.)).x));
  float on = sunlit(p), bev = smoothstep(.78, 1., abs(v)); vec3 l = uSky * .85 + uSunCol * on * (.80 - .35 * v * bev) + uLampCol * uNight * .75; col *= l * mix(.45, 1., k); col += (uSky * .35 + uSunCol * on * .22) * smoothstep(.45, .0, abs(v + .55)) * .22; col += vec3(1., .75, .38) * fresh * .8; return vec4(col, 1.) * smoothstep(1., .93, abs(v));
}
//# over
vec3 over(vec3 c, vec2 p, Surf s, Reach r) {                                                   // the brass lights up round the squares a picked ball can get to
  if (any(lessThan(p, vec2(0.))) || any(greaterThan(p, vec2(9.)))) return c;
  vec2 q = abs(fract(p) - .5); float e = max(q.x, q.y), line = smoothstep(.045, .012, .5 - e), near = smoothstep(.20, .0, .5 - e); vec3 gold = vec3(1., .68, .26);
  c += gold * (r.on * (line * .34 + near * .075) + r.front * (line * 1.1 + near * .26 + .05)); c *= 1. + r.on * .10;
  float d = length(fract(p) - .5), spot = smoothstep(.115, .095, d), ring = smoothstep(.035, .015, abs(d - .37)); c = mix(c, r.tint * .95 + .04, spot * min(1., r.way * 1.05)); return mix(c, r.tint * .9 + .10, ring * r.to * .95);
}
