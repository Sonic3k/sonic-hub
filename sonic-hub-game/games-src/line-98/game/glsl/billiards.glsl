// BILLIARDS: the solids and the cue ball on cloth, under a lamp of three shades, on a floor of oak laid herringbone.
//# surf
vec3 plank(vec2 p, float id, vec3 a, vec3 b, out float gl, out vec2 n) {                       // p.x along it
  float ring = p.y * 1.7 + grain(vec3(p.x * .22, p.y * .55, id)).x * 3.2 + grain(vec3(p.x * .8, p.y * 2.2, id + 5.)).y * .7, r = fract(ring), l = smoothstep(0., .7, r) * smoothstep(1., .85, r);
  float f = grain(vec3(p.x * 1.4, p.y * 40., id + 2.)).z, g = grain(vec3(p.x * 3., p.y * 90., id + 7.)).w; gl = .40 + .12 * f; n = vec2(0., (g - .5) * .04 + (f - .5) * .04);
  return mix(a, b, l * .7 + .2 * f) * (.74 + .30 * f + .20 * g);
}
vec3 mahogany(vec2 p, float id, out float gl, out vec2 n) { vec3 c = plank(p * vec2(1., 1.15), id, vec3(.215, .058, .030), vec3(.085, .020, .012), gl, n); gl = .80; n *= .5; return c; }
void table(vec2 p, inout Surf s) {
  // herringbone: planks four times as long as they are wide, across and down by turns
  float w = .62, L = 4.; vec2 q = spin(.7854) * p / w + 40.; vec2 i = floor(q); float k = mod(i.x - i.y, 2. * L); vec2 a, id;
  if (k < L) { a = vec2(q.x - (i.x - k), q.y - i.y); id = vec2(i.x - k, i.y); } else { a = vec2(q.y - (i.y - (2. * L - 1. - k)), q.x - i.x); id = vec2(i.x + .5, i.y - (2. * L - 1. - k)) + 91.; }
  float h = hash(id * 3.1), gl; vec2 n; vec3 c = plank(a * w * 1.25 + h * 17., h * 40., vec3(.108, .046, .018), vec3(.052, .021, .009), gl, n);
  c *= .80 + .36 * hash(id * 7.7 + 3.); c = mix(c, c.grb * vec3(1.6, .75, 1.) * .9, .12 * h);
  float e = min(min(a.x, L - a.x), min(a.y, 1. - a.y)) * w, gap = smoothstep(.010, .0, e - .004), px = 1.5 / uView.z; c *= 1. - .72 * smoothstep(.012 + px, .004, e);
  vec2 dir = a.y < .5 ? vec2(0., -1.) : vec2(0., 1.); n += dir * smoothstep(.035, .0, min(a.y, 1. - a.y) * w) * .22; n = k < L ? n : n.yx; n = spin(-.7854) * n;
  s.alb = c; s.n = n; s.gloss = .46 + .12 * h; s.ao = 1.;
  // the dish: the same mahogany, lined with the cloth
  vec2 t = p - uTray.xy; float r = min(uTray.z, uTray.w) * .5, d = roundBox(t, uTray.zw, r);
  if (d < .6) {
    float in_ = smoothstep(px, -px, d), lip = .15; vec2 e2 = vec2(roundBox(t + vec2(.01, 0.), uTray.zw, r) - d, roundBox(t + vec2(0., .01), uTray.zw, r) - d) / .01; s.ao *= mix(.45, 1., smoothstep(0., .5, d));
    vec2 m; float g2; vec3 wood = mahogany(abs(t.y) > uTray.w - lip - .05 ? p : p.yx, 61., g2, m); m += e2 * (smoothstep(-.06, 0., d) * .9 - smoothstep(-lip - .02, -lip + .02, d) * smoothstep(-lip + .07, -lip + .02, d) * 1.2);
    float cl = smoothstep(-lip + px, -lip - px, d); float f1 = grain(p * 42., 3.).x, f2 = grain(p * vec2(90., 26.), 7.).y; vec3 cloth = vec3(.006, .074, .054) * (.84 + .22 * f1 + .16 * f2);
    s.alb = mix(s.alb, mix(wood, cloth, cl), in_); s.gloss = mix(s.gloss, mix(g2, .03, cl), in_); s.n = mix(s.n, mix(m, vec2(f1 - .5, f2 - .5) * .22, cl), in_); s.ao = mix(s.ao, 1. - .5 * cl * smoothstep(-lip - .20, -lip, d), in_);
  }
}
void rails(vec2 p, inout Surf s, bool front) {
  vec2 m = p - 4.5; float R = 4.5 + uRim.x, d = roundBox(m, vec2(R), uRim.w), px = 1.5 / uView.z; vec2 e = vec2(roundBox(m + vec2(.01, 0.), vec2(R), uRim.w) - d, roundBox(m + vec2(0., .01), vec2(R), uRim.w) - d) / .01;
  bool side = abs(m.x) > abs(m.y); float gl; vec2 n; vec3 c = mahogany(side ? p.yx + 7. : p, side ? 33. + sign(m.x) : 21. + sign(m.y), gl, n); if (side) n = n.yx;
  float mitre = abs(abs(m.x) - abs(m.y)); c *= 1. - .5 * smoothstep(.014, .002, mitre);
  n += e * smoothstep(-.10, 0., d) * 1.2; s.alb = c; s.gloss = gl; s.n = n; s.ao = 1.;
  if (!front) return;
  float ring = roundBox(m, vec2(4.5 + uRim.y), uRim.w - (uRim.x - uRim.y)), v = ring / (uRim.z * 1.2), av = abs(v), deep = smoothstep(1.2, 1., av);
  // pearl set in the wood, to count by; the middle of the top and of the bottom are brass
  vec2 a = side ? vec2(m.y, abs(m.x)) : vec2(m.x, abs(m.y)); float mid = (uRim.x + uRim.y + uRim.z * 1.3) * .5 + 4.5, at = round(a.x / 1.5) * 1.5, z = (uRim.x - uRim.y - uRim.z) * .30;
  if (abs(at) < 4.) { bool main_ = !side && abs(at) < .1; vec2 q = vec2(a.x - at, a.y - mid); float g = main_ ? length(q) - z * 1.15 : (abs(q.x) * .55 + abs(q.y)) - z * .92, k = smoothstep(px * .6, -px * .6, g); vec3 pearl = mix(vec3(.62, .60, .56), vec3(.58, .66, .70), grain(p * 5., 3.).x) * (.8 + .35 * grain(p * 9., 6.).y);
    s.alb = mix(s.alb * (1. - .6 * smoothstep(.03, 0., abs(g))), main_ ? vec3(.62, .40, .13) : pearl, k); s.gloss = mix(s.gloss, .9, k); s.n = mix(s.n, vec2(0.), k); }
  // the trough the balls run back in, lined with brass
  if (av < 1.2) { s.alb = mix(s.alb, vec3(.050, .030, .018) + vec3(.30, .19, .07) * smoothstep(.72, .98, av) * smoothstep(1.12, 1., av), deep); s.n = mix(s.n, -e * v * 1.3, deep); s.ao *= mix(1., .55, deep); s.gloss = mix(s.gloss, .6, deep); }
}
void board(vec2 p, inout Surf s) {
  rails(p, s, true); vec2 m = p - 4.5; float a = max(abs(m.x), abs(m.y)), nose = 4.5, foot = 4.5 + uRim.y - uRim.z * 1.3, px = 1.5 / uView.z;
  if (a > foot + px) return;
  float in_ = smoothstep(foot + px, foot - px, a); vec2 dir = abs(m.x) > abs(m.y) ? vec2(sign(m.x), 0.) : vec2(0., sign(m.y));
  float f1 = grain(p * 42., 3.).x, f2 = grain(p * vec2(96., 24.), 7.).y, f3 = grain(p * vec2(24., 96.), 17.).z, wide = grain(p * .55, 11.).w; vec3 cloth = vec3(.006, .074, .054) * (.82 + .16 * f1 + .13 * f2 + .13 * f3) * (.93 + .14 * wide);
  vec2 n = vec2(f1 - .5, f2 - .5) * .20; float ao = 1.;
  float k = smoothstep(nose - .02, foot, a); if (a > nose - .10) { float up = smoothstep(nose - .03, nose + .02, a); ao *= mix(1. - .42 * smoothstep(nose - .10, nose - .02, a), 1., up); n = mix(n, -dir * .75 * (1. - k), up); cloth *= mix(1., 1.18, up); }
  // the squares, drawn in chalk
  if (a < nose - .01) { vec2 g = abs(fract(p + .5) - .5), i = abs(p - 4.5); float line = min(i.x > 4.2 ? 1. : g.x, i.y > 4.2 ? 1. : g.y), w = .010 + .006 * grain(p * 9., 4.).x, chalk = smoothstep(w + px * .7, w - px * .3, line) * (.35 + .65 * smoothstep(.25, .7, grain(p * 34., 21.).x)); cloth = mix(cloth, vec3(.42, .50, .46), chalk * .26); }
  s.alb = mix(s.alb, cloth, in_); s.n = mix(s.n, n, in_); s.gloss = mix(s.gloss, .03, in_); s.ao = mix(s.ao, ao, in_);
}
void back(vec2 p, inout Surf s) {                                                              // under the cloth a table is slate
  rails(p, s, false); vec2 m = p - 4.5; float a = max(abs(m.x), abs(m.y)), edge = 4.5 + uRim.x * .42, px = 1.5 / uView.z, in_ = smoothstep(edge + px, edge - px, a); if (in_ <= 0.) return;
  float g = fbm(p * 1.3, 51.), f = grain(p * 38., 53.).x, smear = grain(vec3(spin(.5) * p * vec2(.5, 3.), 57.)).y; vec3 c = vec3(.026, .030, .032) * (.75 + .55 * g + .20 * f) + vec3(.035) * smoothstep(.55, .95, smear) * .55;
  s.alb = mix(s.alb, c, in_); s.n = mix(s.n, (vec2(f, grain(p * 38., 55.).y) - .5) * .10, in_); s.gloss = mix(s.gloss, .12, in_); s.ao = mix(s.ao, 1. - .45 * smoothstep(edge - .14, edge, a), in_);
}
//# light
#define LIT
uniform sampler2D uGlow;
const vec3 LAMP = vec3(1.62, 1.34, .98);
float lamps() { return mix(.52, 1.05, uNight); }                                               // the shades hang over the table all day, and are all there is at night
vec3 lit(vec2 p, Surf s) {
  vec3 n = normalize(vec3(s.n, 1.)); float on = sunlit(p), e = mix(5., 320., s.gloss * s.gloss); vec3 h = normalize(uSun + vec3(0., 0., 1.)), sun = uSunCol * on * .62, fill = uSky * .72;
  vec3 c = s.alb * (sun * sat(dot(n, uSun)) + fill * s.ao) + sun * pow(sat(dot(n, h)), e) * s.gloss * s.gloss * .8;
  float far = roundBox(p - 4.5, vec2(4.6, 4.4), 1.5); vec3 pool = LAMP * lamps() * mix(1., .20, smoothstep(-.6, 5.2, far));
  for (int i = -1; i <= 1; i++) { vec3 l = vec3(4.5 + float(i) * 2.7, 4.3, 5.4) - vec3(p, 0.); l = normalize(l); c += s.alb * pool * sat(dot(n, l)) * .40 * mix(1., s.ao, .8) + pool * pow(sat(dot(n, normalize(l + vec3(0., 0., 1.)))), e) * s.gloss * s.gloss * .34; }
  return c;
}
//# ball
float digit(vec2 q, int n) { vec2 k = q * .5 + .5; if (any(lessThan(k, vec2(0.))) || any(greaterThan(k, vec2(1.)))) return 0.; return texture(uMarks, vec2((k.x + float(n - 1)) / 8., k.y)).a; }
vec3 env(vec3 r) { return vec3(0.); }
vec4 ball(vec2 uv, Ball b, float dot_) {
  float hole = b.fx > 0. ? smoothstep(0., .30, b.fx) * smoothstep(1., .78, b.fx) : 0., drop_ = smoothstep(.22, .62, b.fx); vec4 under = vec4(0.);
  if (hole > 0.) { float d = length(uv), R = 1.12 * hole; float k = smoothstep(R + dot_, R - dot_, d); vec3 c = mix(vec3(.004), vec3(.060, .034, .020), smoothstep(R * .80, R * .98, d)) * (lamps() + .3); under = vec4(c, 1.) * k; if (drop_ >= 1.) return under * b.fade; }
  uv = (uv + vec2(0., -.10) * drop_) / (1. - .22 * drop_); float r2 = dot(uv, uv), edge = smoothstep(1. + dot_ * .5, 1. - dot_, sqrt(r2)) * step(drop_, .999); if (edge <= 0.) return under * b.fade;
  vec3 n = vec3(uv, sqrt(max(1. - r2, 0.))), q = transpose(b.rot) * n, c = uPal[b.c];
  if (b.c == 6) { vec3 a = abs(q); float m = max(a.x, max(a.y, a.z)); c = mix(c, vec3(.50, .018, .02), smoothstep(.978 - dot_ * .15, .978 + dot_ * .15, m)); }         // the cue ball, with six spots to see it turn by
  else { float s = sign(q.z), rr = length(q.xy), disc = smoothstep(.46 + dot_, .46 - dot_, rr) * step(.3, abs(q.z)); int num = b.c == 0 ? 3 : b.c == 1 ? 5 : b.c == 2 ? 1 : b.c == 3 ? 6 : b.c == 4 ? 2 : 4; vec3 white = vec3(.80, .77, .68); white = mix(white, vec3(.012), smoothstep(.38, .62, digit(vec2(q.x * s, q.y) / .40, num))); c = mix(c, white, disc); }
  vec3 fill = uSky * .72, sun = uSunCol * sunlit(b.at) * .62, L = LAMP * lamps(); vec3 col = c * (fill * (.55 + .45 * n.z) + sun * sat(dot(n, uSun) * .85 + .15)) * .92; vec3 R = reflect(vec3(0., 0., -1.), n); float F = .045 + .955 * pow(1. - n.z, 5.);
  vec3 cloth = vec3(.006, .074, .054) * (L * 1.1 + sun + fill), see = R.z < .12 ? cloth : mix(cloth * .3, fill * .5, smoothstep(.12, .5, R.z));
  for (int i = -1; i <= 1; i++) {                                                               // three shades: three lights on every ball
    vec3 at = vec3(4.5 + float(i) * 2.7, 4.3, 5.4) - vec3(b.at, 0.), l = normalize(at); col += c * L * sat(dot(n, l) * .9 + .1) * .42;
    vec3 u = normalize(cross(l, vec3(0., 1., 0.))), v = cross(u, l); float f = dot(R, l); if (f > .4) { vec2 k = vec2(dot(R, u) * 1.0, dot(R, v) * 1.25) / f; see += L * 11. * smoothstep(.155, .105, length(k)); }
  }
  if (b.kind < .5 && b.z < .3) { ivec2 at = ivec2(b.at); for (int i = 0; i < 4; i++) { ivec2 o = i == 0 ? ivec2(1, 0) : i == 1 ? ivec2(-1, 0) : i == 2 ? ivec2(0, 1) : ivec2(0, -1); ivec2 k = at + o; if (k.x < 0 || k.y < 0 || k.x > 8 || k.y > 8) continue; vec4 w = texelFetch(uOcc, k, 0); if (w.r > 0.) { float d = dot(R, normalize(vec3(vec2(o), .10))); see = mix(see, uPal[int(w.r * 255. + .5) - 1] * (L * .8 + fill), smoothstep(.885, .925, d) * w.g); } } }
  col += see * F * 1.15; col += sun * pow(sat(dot(R, uSun)), 420.) * 6. * F * 3.; col *= mix(1., .50, smoothstep(-.1, .9, uv.y * .5 + sqrt(r2) - .72) * .8);
  col += (c * .6 + .35) * b.glow * .12 * (1. + 2. * pow(1. - n.z, 2.)); col *= 1. - .85 * drop_;
  float a = edge * (1. - .0 * drop_); vec4 me = vec4(col, 1.) * a; return (under * (1. - me.a) + me) * b.fade;
}
//# shade
vec4 shade(vec2 q, Ball b) {                                                                   // one shadow for each shade, away from under it
  if (b.fx > .05) return vec4(0.);
  float lift = b.z / b.r, a = 0.; for (int i = -1; i <= 1; i++) { vec2 o = (b.at - vec2(4.5 + float(i) * 2.7, 4.3)) / 5.4 * (1.05 + lift * 1.8); a += smoothstep(1.32 + lift * .4, .55, length(q - o)) * .235; }
  float foot = exp(-dot(q, q) * (1.7 + 2. * lift)) * (.55 - .3 * min(lift, 1.)); vec2 to = -uSun.xy / max(uSun.z, .2) * (.8 + lift); a = 1. - (1. - a * mix(.75, 1.1, uNight)) * (1. - foot) * (1. - smoothstep(1.2, .6, length(q - to)) * .22 * sunlit(b.at) * step(.1, uSunCol.r));
  return vec4(0., 0., 0., a) * b.fade;
}
//# band
#define CAP .02
vec4 band(float at, float v, float in_, vec3 c, int id, float fresh, vec2 p) {                 // the balls that have run back, side by side in the trough
  float w = uHalf, k = at / (2. * w), x = fract(k) * 2. - 1., r2 = x * x + v * v, z = sqrt(max(1. - r2, 0.)); if (r2 > 1.06) return vec4(0.); vec3 n = vec3(x, v, z);
  if (uRow.x >= 0.) { int whole = int(texture(uBand, vec2((floor(k) + .5) * 2. * w / uRow.y, uRow.x)).r * 255. + .5) - 1; if (whole < 0) return vec4(0.); c = uPal[whole]; }      // a ball is one colour, whatever it stands between
  vec3 L = vec3(1.62, 1.34, .98) * mix(.52, 1.05, uNight); vec3 col = c * (uSky * .5 + L * (.22 + .62 * sat(n.z * .8 - v * .3)) + uSunCol * sunlit(p) * .30) + L * smoothstep(.30, .12, length(vec2(x, v + .42))) * .55; col += (c + .2) * fresh * .9;
  return vec4(col, 1.) * smoothstep(1.04, .90, r2);
}
//# over
vec3 over(vec3 c, vec2 p, Surf s, Reach r) {                                                   // the squares a picked ball can get to are lit as if a shade had been turned that way
  if (any(lessThan(p, vec2(0.))) || any(greaterThan(p, vec2(9.)))) return c;
  vec2 q = abs(fract(p) - .5); float e = max(q.x, q.y), in_ = smoothstep(.5, .46, e), line = smoothstep(.030, .010, abs(e - .485)); vec3 warm = vec3(1., .86, .56);
  c *= 1. + r.on * .55 * in_ + r.front * .9 * in_; c += warm * line * (r.on * .035 + r.front * .20);
  float d = length(fract(p) - .5), spot = smoothstep(.105, .085, d), ring = smoothstep(.035, .015, abs(d - .36));
  c = mix(c, r.tint * .9 + .10, spot * min(1., r.way * 1.1)); c = mix(c, r.tint * .9 + .22, ring * r.to * .95); return c;
}
