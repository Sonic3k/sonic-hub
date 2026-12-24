// INK: drops of coloured ink on a white enamel tray, on a sheet of drawing paper. Drops of one colour side by side run together.
//# surf
float blot(vec2 p, vec2 at, float r, float id) { vec2 q = p - at; float a = atan(q.y, q.x), k = length(q) / (r * (1. + .30 * (grain(vec3(cos(a) * 1.6, sin(a) * 1.6, id)).x - .5) + .10 * (grain(vec3(cos(a) * 5., sin(a) * 5., id)).y - .5))); return smoothstep(1.02, .97, k) * (.55 + .30 * smoothstep(.72, 1., k) + .22 * grain(p * 1.7, id).z - .12 * grain(p * 6., id).w); }
void table(vec2 p, inout Surf s) {
  // cold-pressed paper, with what has been spilt on it before
  float a = grain(p * 9., 2.).x, b = grain(p * 21., 5.).y, c = grain(p * 46., 8.).z, h = a * .45 + b * .35 + c * .20, k = smoothstep(14., 40., uView.z);
  float hx = grain((p + vec2(.02, 0.)) * 9., 2.).x * .45 + grain((p + vec2(.02, 0.)) * 21., 5.).y * .35, hy = grain((p + vec2(0., .02)) * 9., 2.).x * .45 + grain((p + vec2(0., .02)) * 21., 5.).y * .35, h0 = a * .45 + b * .35;
  s.alb = vec3(.70, .695, .665) * (.95 + .07 * h); s.n = vec2(h0 - hx, h0 - hy) / .02 * .040 * k; s.gloss = .02; s.ao = .94 + .06 * h;
  float x0 = -uView.x / uView.z, x1 = (uRes.x - uView.x) / uView.z, y1 = (uRes.y - uView.y) / uView.z;
  vec3 ink = vec3(1.); ink *= mix(vec3(1.), pow(uPal[4], vec3(.55)), blot(p, vec2(x0 + .5, y1 - .7), 1.7, 11.) * .50); ink *= mix(vec3(1.), pow(uPal[0], vec3(.5)), blot(p, vec2(x1 - .3, y1 + .1), 1.25, 23.) * .42); ink *= mix(vec3(1.), pow(uPal[2], vec3(.7)), blot(p, vec2(x0 + 1.9, y1 + .15), .8, 31.) * .42);
  for (int i = 0; i < 9; i++) { vec2 r = vec2(hash(vec2(i, 3.)), hash(vec2(i, 8.))); vec2 at = vec2(i < 5 ? x0 : x1, y1) + (r - vec2(i < 5 ? -.1 : 1.1, 1.)) * vec2(3.2, 2.8); float d = length(p - at) / (.03 + .07 * hash(vec2(i, 21.))); ink *= mix(vec3(1.), pow(uPal[i < 5 ? 4 : 0], vec3(.6)), smoothstep(1., .85, d) * .55); }
  s.alb *= ink;
  // the dish: enamel too
  vec2 q = p - uTray.xy; float r = min(uTray.z, uTray.w) * .85, d = roundBox(q, uTray.zw, r), px = 1.5 / uView.z;
  if (d < .6) { float in_ = smoothstep(px, -px, d); vec2 e = vec2(roundBox(q + vec2(.01, 0.), uTray.zw, r) - d, roundBox(q + vec2(0., .01), uTray.zw, r) - d) / .01; s.ao *= mix(.52, 1., smoothstep(0., .45, d)); vec3 k2 = mix(vec3(.80, .805, .79), vec3(.012, .035, .16), smoothstep(-.055 - px, -.055 + px, d));
    s.alb = mix(s.alb, k2, in_); s.gloss = mix(s.gloss, .93, in_); s.n = mix(s.n, e * (smoothstep(-.09, 0., d) * 1.4 - smoothstep(-.22, -.11, d) * smoothstep(-.04, -.12, d) * .8), in_); s.ao = mix(s.ao, 1. - .16 * smoothstep(-.10, -.18, d) * smoothstep(-.40, -.18, d), in_); }
}
void tray(vec2 p, inout Surf s, bool front) {
  vec2 m = p - 4.5; float R = 4.5 + uRim.x, d = roundBox(m, vec2(R), uRim.w), px = 1.2 / uView.z; vec2 e = vec2(roundBox(m + vec2(.01, 0.), vec2(R), uRim.w) - d, roundBox(m + vec2(0., .01), vec2(R), uRim.w) - d) / .01;
  vec3 white = vec3(.80, .805, .79) * (.985 + .03 * grain(p * .8, 3.).x), blue = vec3(.010, .032, .155); float lip = (uRim.x - uRim.y - uRim.z) * .62, wav = (grain(p * 1.3, 5.).y - .5) * .016;
  vec3 c = mix(white, blue, smoothstep(-lip - px, -lip + px, d + wav)); float chip = smoothstep(.80, .84, grain(p * 5.5, 9.).x) * smoothstep(-lip * .5, 0., d); c = mix(c, vec3(.022, .018, .016), chip);
  s.gloss = mix(.95, .2, chip); s.ao = 1.; s.n = e * smoothstep(-lip, 0., d) * 1.5 + (vec2(grain(p * 1.1, 13.).x, grain(p * 1.1, 13.).y) - .5) * .035;
  if (front) {
    float ring = roundBox(m, vec2(4.5 + uRim.y), uRim.w - (uRim.x - uRim.y)), v = ring / (uRim.z * 1.35), av = abs(v); s.n += e * -sin(clamp(v, -1., 1.) * PI) * 1.1 * step(av, 1.); s.ao *= 1. - .22 * smoothstep(1.05, .2, av);
    vec2 a = vec2(abs(m.x), abs(m.y)), t = vec2(m.x, a.y - (4.5 + (uRim.x - lip + uRim.y + uRim.z * 1.2) * .5)); c = mix(c, blue, smoothstep(.036 + px, .036 - px, length(t)));
    if (max(a.x, a.y) < 4.52) { vec2 g = abs(fract(p + .5) - .5); float w = .0085 + .003 * grain(p * 3., 17.).x, l = smoothstep(w + px * .7, w - px * .3, min(g.x, g.y)); c = mix(c, vec3(.18, .30, .52), l * .55); }
  }
  s.alb = c;
}
void board(vec2 p, inout Surf s) { tray(p, s, true); }
void back(vec2 p, inout Surf s) { tray(p, s, false); }
//# ball
vec3 env(vec3 r) {
  vec3 c = mix(vec3(.35), uSky * 1.3, smoothstep(-.3, .8, r.z)), w = normalize(vec3(uSun.xy * 1.05, .66)), u = normalize(cross(w, vec3(0., 0., 1.))), v = cross(u, w); float f = dot(r, w);
  if (f > .2) { vec2 q = vec2(dot(r, u), dot(r, v)) / f; vec2 a = abs(q) - vec2(.40, .32); c += smoothstep(.03, -.03, max(a.x, a.y)) * smoothstep(.02, .05, abs(q.x)) * smoothstep(.02, .05, abs(q.y)) * (uSunCol * 15. + uSky * 13.); }
  vec3 l = normalize(uLampAt - vec3(4.5, 4.5, 0.)); return c + uLampCol * uNight * (pow(sat(dot(r, l)), 160.) * 18. + pow(sat(dot(r, l)), 12.) * .3);
}
vec2 drop_(vec2 q, vec4 on, float R, vec4 me, vec2 pull, float quiver) {                       // how high the ink stands at a spot, and how far its edge is
  float far = length(pull); if (far > .001) { vec2 a = pull / far; float x = dot(q, a), y = dot(q, vec2(-a.y, a.x)), tail = smoothstep(.25, -1., x / R); x = x < 0. ? x / (1. + far * 1.55) : x / (1. - min(far, .5) * .12); y *= 1. + far * (.20 + .95 * tail); q = a * x + vec2(-a.y, a.x) * y; }
  float l = length(q), an = atan(q.y, q.x), r = R * (1. + quiver * (.045 * cos(an * 2. + uTime * 7.) + .030 * cos(an * 3. - uTime * 9.5))), h = sqrt(max(r * r - l * l, 0.)), d = l - r;
  for (int i = 0; i < 4; i++) { if (on[i] < .02) continue; vec2 o = i == 0 ? vec2(1., 0.) : i == 1 ? vec2(-1., 0.) : i == 2 ? vec2(0., 1.) : vec2(0., -1.); float t = dot(q, o); if (t < 0. || t > .56) continue; float s = abs(dot(q, vec2(-o.y, o.x))), w = 1. - 2. * t, rr = mix(.02, mix(.125, R * .97, pow(abs(w), 1.7)), on[i]), hh = sqrt(max(rr * rr - s * s, 0.)), k = .05; float m = sat(.5 + .5 * (hh - h) / k), in_ = smoothstep(.10, .34, t); h = mix(h, mix(h, hh, m) + k * m * (1. - m) * step(.0001, max(h, hh)), in_); d = mix(d, min(d, s - rr), step(.10, t)); }
  return vec2(h, d);
}
vec4 ball(vec2 uv, Ball b, float dot_) {
  vec3 c = uPal[b.c];
  if (b.fx > 0.) {                                                                             // let go into water: a cloud that opens and thins
    float t = b.fx; vec2 w = uv + (vec2(grain(vec3(uv * 1.5, b.seed * 9. + t * .8)).x, grain(vec3(uv * 1.5 + 5., b.seed * 9. + t * .8)).y) - .5) * 1.5 * smoothstep(0., .5, t) + (vec2(grain(vec3(uv * 4., b.seed * 5.)).z, grain(vec3(uv * 4. + 3., b.seed * 5.)).w) - .5) * .5 * smoothstep(0., .6, t);
    float l = length(w), n = fbm(vec3(w * 2.6, b.seed * 21. + t)), wisp = smoothstep(.22, .72, n + .25 * (1. - l)), a = smoothstep(.95, mix(.86, .0, smoothstep(0., .6, t)), l) * mix(1., wisp, smoothstep(0., .35, t)) * pow(1. - t, 1.35) * smoothstep(1.40, .85, max(abs(uv.x), abs(uv.y)));
    vec3 see = floorAt(b.at + uv * b.r); return vec4(see * pow(c, vec3(1.1)) * 1.05 + c * .06, 1.) * a * b.fade;
  }
  vec2 q = uv * b.r; vec4 on = vec4(0.); vec2 home = floor(b.at) + .5, off = abs(b.at - home); float R = b.r * .93, same = 1. - smoothstep(.02, .12, max(off.x, off.y));
  if (b.kind < .5 && same > 0. && b.glow < .9) { ivec2 at = ivec2(b.at); for (int i = 0; i < 4; i++) { ivec2 k = at + (i == 0 ? ivec2(1, 0) : i == 1 ? ivec2(-1, 0) : i == 2 ? ivec2(0, 1) : ivec2(0, -1)); if (k.x < 0 || k.y < 0 || k.x > 8 || k.y > 8) continue; vec4 w = texelFetch(uOcc, k, 0); if (int(w.r * 255. + .5) == b.c + 1) on[i] = w.g * same * (1. - b.glow) * smoothstep(.30, .39, b.r); } }
  if ((on.x > 0. && q.x > .5) || (on.y > 0. && q.x < -.5) || (on.z > 0. && q.y > .5) || (on.w > 0. && q.y < -.5)) return vec4(0.);
  vec2 h = drop_(q, on, R, vec4(0.), b.pull, b.glow), dx = drop_(q + vec2(.008, 0.), on, R, vec4(0.), b.pull, b.glow), dy = drop_(q + vec2(0., .008), on, R, vec4(0.), b.pull, b.glow); float dd = dot_ * b.r, edge = smoothstep(dd * .6, -dd * .8, h.y); if (edge <= 0.) return vec4(0.);
  vec3 n = normalize(vec3((h.x - dx.x) / .008, (h.x - dy.x) / .008, 1.35)); float thick = h.x / R; vec2 p = b.at + q; float lit_ = sunlit(p);
  vec3 L = normalize(vec3(uSun.xy, max(uSun.z, .3))), sun = uSunCol * lit_, lamp = uLampCol * uNight; vec3 under = floorAt(p - n.xy * thick * .16);
  float gather = pow(sat(dot(n.xy, -normalize(L.xy + 1e-4)) * .80 + .22), 2.2);
  vec3 dye = pow(max(c, vec3(.004)), vec3(.55 + .95 * thick - .55 * gather)); vec3 col = under * dye * (.62 + 1.25 * gather) + c * (sun * .05 + uSky * .07 + lamp * .07) + dye * sun * gather * .30;
  col *= mix(1., .70, smoothstep(.30, .02, thick)); float F = .03 + .97 * pow(1. - n.z, 5.); vec3 r = reflect(vec3(0., 0., -1.), n); col += env(r) * F * .95; col += (c * .8 + .1) * b.glow * .06;
  return vec4(col, 1.) * edge * b.fade;
}
//# shade
vec4 shade(vec2 q, Ball b) {
  if (b.fx > 0.) return vec4(0.); q *= vec2(1.); vec2 to = -uSun.xy / max(uSun.z, .2) * .55, dir = normalize(to + 1e-4); float far = min(length(to), 1.6), on = sunlit(b.at) * smoothstep(0., .3, uSunCol.r); vec2 l = vec2(dot(q, dir), dot(q, vec2(-dir.y, dir.x)));
  float s = length(vec2((l.x - far * .45) / (1. + far * .45), l.y)), sh = smoothstep(1.12 + .10 * far, .78, s) * on; vec2 k = l - vec2(.92 + far * .34, 0.); float arc = exp(-dot(k * vec2(1.5, 1.), k * vec2(1.5, 1.)) * 5.); vec3 c = uPal[b.c];
  vec2 lp = (b.at - uLampAt.xy) / uLampAt.z * .5; float ls = smoothstep(1.25, .7, length(q - lp)) * uNight, foot = smoothstep(1.22, .82, length(q)) * .20;
  return vec4((c * .85 + .06) * (uSunCol * on * arc * .42 + uLampCol * uNight * exp(-dot(q - lp * 2.4, q - lp * 2.4) * 2.) * .10), 1. - (1. - sh * .40) * (1. - foot) * (1. - ls * .26)) * b.fade;
}
//# band
#define CAP .03
vec4 band(float at, float v, float in_, vec3 c, int id, float fresh, vec2 p) {                 // ink that has run into the gutter; where two colours meet they mingle
  vec3 sum = vec3(0.); float w = 0.; if (uRow.x >= 0.) { float wob = (grain(vec3(p * 6., 3.)).x - .5) * .12; for (int i = -3; i <= 3; i++) { float x = (at + float(i) * .045 + wob * sign(v) * abs(v)) / uRow.y; int k = int(texture(uBand, vec2(x, uRow.x)).r * 255. + .5) - 1; if (k >= 0) { float g = exp(-float(i * i) * .16); sum += log(max(uPal[k], vec3(.004))) * g; w += g; } } if (w > 0.) c = exp(sum / w); }
  float h = sqrt(max(1. - v * v, 0.)), on = sunlit(p); vec3 light = uSky * .95 + uSunCol * on * (.55 + .6 * smoothstep(-.4, .8, v)) + uLampCol * uNight * .8; vec3 col = vec3(.80) * light * pow(max(c, vec3(.004)), vec3(.55 + .55 * h)); col += (uSky + uSunCol * on * 1.4 + uLampCol * uNight) * smoothstep(.30, .0, abs(v + .46)) * .34; col += c * fresh * .5;
  return vec4(col, 1.) * smoothstep(1., .84, abs(v));
}
//# over
vec3 over(vec3 c, vec2 p, Surf s, Reach r) {                                                   // water runs out over the squares a picked drop can get to
  if (any(lessThan(p, vec2(0.))) || any(greaterThan(p, vec2(9.)))) return c;
  vec2 f = fract(p) - .5; float d = length(f), rip = r.front; vec3 wet = vec3(.80, .92, 1.02); c *= mix(vec3(1.), wet * .93, r.on * .85);
  float ca = grain(vec3(p * 2.3 + vec2(uTime * .25, 0.), uTime * .5)).x, cb = grain(vec3(p * 2.3 - vec2(0., uTime * .22), uTime * .45 + 9.)).y, net = pow(1. - abs(ca - cb), 14.); c += (uSky * .5 + uSunCol * .6 * sunlit(p)) * net * r.on * .20; c += (uSky + uSunCol * .5) * rip * .42 * vec3(.75, .92, 1.1);
  vec3 dye = pow(max(r.tint, vec3(.004)), vec3(.8)); float bead = smoothstep(.115, .095, d), ring = smoothstep(.040, .018, abs(d - .33)); c = mix(c, c * dye, bead * min(1., r.way * 1.15)); return mix(c, c * dye, ring * r.to);
}
