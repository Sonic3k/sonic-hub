// GLASS: marbles in a turned walnut board, on linen, by a window.
//# surf
vec3 walnut(vec2 p, float seed, out float gloss, out vec2 n) {
  vec4 w1 = grain(vec3(p.x * .11, p.y * .30, seed)), w2 = grain(vec3(p.x * .34, p.y * 1.25, seed + 3.));
  float ring = p.y * 2.1 + w1.x * 5.2 + w2.y * 1.1 + w1.z * 1.5, r = fract(ring), line = smoothstep(.0, .82, r) * smoothstep(1., .90, r) * (.45 + .55 * w2.z);
  float fibre = grain(vec3(p.x * .9, p.y * 30., seed + 5.)).z, fine = grain(vec3(p.x * 2.3, p.y * 74., seed + 8.)).w;
  float pore = smoothstep(.66, .92, grain(vec3(p.x * 2.6, p.y * 58., seed + 11.)).x) * smoothstep(.35, .7, grain(vec3(p.x * .9, p.y * 7., seed + 14.)).y);
  vec3 c = mix(vec3(.190, .092, .046), vec3(.088, .037, .018), line * .85);
  c *= .62 + .30 * fibre + .20 * fine; c *= 1. - .50 * pore;
  c *= mix(vec3(1.), vec3(1.30, 1.10, .92), smoothstep(.35, .8, grain(vec3(p.x * .16, p.y * .5, seed + 20.)).z));       // the lighter figure that runs through walnut
  gloss = .46 + .1 * fibre - .25 * pore; n = vec2(0., (fine - .5) * .045 + (fibre - .5) * .045);
  return c;
}
void table(vec2 p, inout Surf s) {
  // linen: threads over and under one another, none of them quite even, and the folds it was put away in
  float k = 13., dots = uView.z / k; vec2 w = p * k; w += (grain(p * vec2(.9, 5.), 2.).xy - .5) * vec2(.0, .9) + (grain(p * vec2(5., .9), 3.).xy - .5) * vec2(.9, .0);
  vec2 i = floor(w), f = w - i - .5; float over = mod(i.x + i.y, 2.);
  float warpT = .55 + .45 * hash(vec2(i.x, 3.)), weftT = .55 + .45 * hash(vec2(i.y, 9.));
  float a = cos(f.x * PI) * (over > .5 ? .72 + .28 * cos(f.y * PI) : .55 - .3 * cos(f.y * PI)), b = cos(f.y * PI) * (over > .5 ? .55 - .3 * cos(f.x * PI) : .72 + .28 * cos(f.x * PI));
  float h = max(a * (.8 + .2 * warpT), b * (.8 + .2 * weftT)), fine = smoothstep(1.6, 4., dots); vec2 slope = (a > b ? vec2(sin(f.x * PI), 0.) : vec2(0., sin(f.y * PI)));
  s.alb = vec3(.70, .635, .53) * mix(1., .62 + .46 * h, fine) * (.93 + .14 * mix(warpT, weftT, step(a, b)) * fine);
  s.alb *= .94 + .12 * grain(p * .23, 6.).x;
  vec2 g = grain(p * .19, 1.5).xy - .5, g2 = grain(p * .55, 11.5).zw - .5;
  s.n = slope * .30 * fine + g * .34 + g2 * .16;
  for (int j = 0; j < 2; j++) { float at = j == 0 ? p.x - 13.2 - .05 * sin(p.y * .7) : p.y + 1.9 - .05 * sin(p.x * .6), e = exp(-sq(at / .16)); vec2 dir = j == 0 ? vec2(1., 0.) : vec2(0., 1.); s.n += dir * at * e * 3.2; s.alb *= 1. - .07 * exp(-sq(at / .05)); }
  s.ao = mix(1., .78 + .22 * h, fine); s.gloss = .02;
  // the dish: the same walnut, with three cups in it
  vec2 q = p - uTray.xy; float d = roundBox(q, uTray.zw, min(uTray.z, uTray.w) * .92);
  if (d < .6) {
    float px = 1.5 / uView.z, in_ = smoothstep(px, -px, d); s.ao *= mix(.42, 1., smoothstep(0., .5, d));
    float gl; vec2 n; vec3 c = walnut(p.yx + 31., 23., gl, n); vec2 e = vec2(roundBox(q + vec2(.01, 0.), uTray.zw, min(uTray.z, uTray.w) * .92) - d, roundBox(q + vec2(0., .01), uTray.zw, min(uTray.z, uTray.w) * .92) - d) / .01;
    float lip = smoothstep(-.10, 0., d), bowl = smoothstep(-.10, -.22, d) * smoothstep(-.34, -.22, d);
    n += e * lip * 1.1 - e * bowl * .9; s.alb = mix(s.alb, c, in_); s.n = mix(s.n, n, in_); s.gloss = mix(s.gloss, gl, in_); s.ao = mix(s.ao, 1. - .35 * smoothstep(-.12, -.3, d), in_);
  }
}
void board(vec2 p, inout Surf s) {
  float gl; vec2 n; vec3 c = walnut(p, 2., gl, n); vec2 m = p - 4.5; float R = 4.5 + uRim.x, d = roundBox(m, vec2(R), uRim.w);
  vec2 e = vec2(roundBox(m + vec2(.01, 0.), vec2(R), uRim.w) - d, roundBox(m + vec2(0., .01), vec2(R), uRim.w) - d) / .01;
  s.alb = c; s.gloss = gl; s.ao = 1.;
  n += e * smoothstep(-.12, 0., d) * 1.3;                                                     // its rounded edge
  // the groove the band lies in: a half round, let into the wood
  float g = roundBox(m, vec2(4.5 + uRim.y), uRim.w - (uRim.x - uRim.y)), v = g / (uRim.z * 1.25), av = abs(v);
  if (av < 1.25) { float k = smoothstep(1.25, 1., av); n = mix(n, e * -v * 1.5, k * step(av, 1.) ); n += e * sign(v) * smoothstep(1.25, 1.06, av) * smoothstep(.94, 1.04, av) * .8; s.alb *= mix(1., .50, k); s.ao *= mix(1., .55 + .3 * sq(v), k); s.gloss = mix(s.gloss, .62, k); }
  // a cup for every ball
  if (all(greaterThan(p, vec2(0.))) && all(lessThan(p, vec2(9.)))) {
    vec2 q = fract(p) - .5; float r = length(q), cup = .315, k = r / cup;
    if (k < 1.18) { vec2 o = q / max(r, 1e-3); float in_ = smoothstep(1.05, .95, k); n = mix(n, -o * k * 1.35, in_); n += o * smoothstep(1.18, 1.05, k) * smoothstep(.95, 1.05, k) * .55; s.alb *= mix(1., .74, in_); s.ao *= mix(1., .58 + .36 * k * k, in_); s.gloss = mix(s.gloss, .5, in_); }
  }
  s.n = n;
}
void back(vec2 p, inout Surf s) {
  float gl; vec2 n; vec3 c = walnut(p.yx + vec2(9., 3.), 41., gl, n); vec2 m = p - 4.5; float R = 4.5 + uRim.x, d = roundBox(m, vec2(R), uRim.w);
  vec2 e = vec2(roundBox(m + vec2(.01, 0.), vec2(R), uRim.w) - d, roundBox(m + vec2(0., .01), vec2(R), uRim.w) - d) / .01;
  s.alb = c * 1.05; s.gloss = gl * .8; s.ao = 1.; s.n = n + e * smoothstep(-.12, 0., d) * 1.3;
}
//# ball
vec3 env(vec3 r) {                                                                             // the room, as a ball sees it
  vec3 c = mix(vec3(.42, .30, .20) * .5, mix(vec3(.55, .57, .62), uSky * 1.6, .5), smoothstep(-.35, .75, r.z)) * (.55 + .45 * uSky.g / .55);
  vec3 w = normalize(vec3(uSun.xy * 1.15, .62)); vec3 u = normalize(cross(w, vec3(0., 0., 1.))), v = cross(u, w); float f = dot(r, w);
  if (f > .2) { vec2 q = vec2(dot(r, u), dot(r, v)) / f; vec2 a = abs(q) - vec2(.46, .36); float box = smoothstep(.03, -.03, max(a.x, a.y)), bars = smoothstep(.02, .055, abs(q.x)) * smoothstep(.02, .055, abs(q.y)); c += box * bars * (uSunCol * 11. + uSky * 9.); }
  vec3 l = normalize(uLampAt - vec3(4.5, 4.5, 0.)); c += uLampCol * (pow(sat(dot(r, l)), 90.) * 9. + pow(sat(dot(r, l)), 9.) * .35);
  return c;
}
vec4 ball(vec2 uv, Ball b, float dot_) {                                                         // uv: from its middle, in its own radii; dot_: a dot's size there
  float r2 = dot(uv, uv); float edge = smoothstep(1. + dot_ * .5, 1. - dot_, sqrt(r2)); if (edge <= 0.) return vec4(0.);
  vec3 n = vec3(uv, sqrt(max(1. - r2, 0.))), rd = refract(vec3(0., 0., -1.), n, 1. / 1.5); float len = -2. * dot(n, rd);
  vec3 c = uPal[b.c], pale = mix(c, vec3(1.), .66); mat3 back_ = transpose(b.rot);
  float on = sunlit(b.at + uv * b.r * .3); vec3 fill = uSky * 1.25 + uLampCol * uNight * .55, sun = uSunCol * on;
  // through the glass: three blades wound about its middle, each two colours laid together
  vec3 acc = vec3(0.); float T = 1.; vec3 L = normalize(vec3(uSun.xy, max(uSun.z, .35)));
  for (int i = 0; i < 14; i++) {
    vec3 p = n + rd * len * (float(i) + .5) / 14., q = back_ * p; float w = q.z * 1.7 + b.seed * 6., cs = cos(w), sn = sin(w); vec2 v = vec2(cs * q.x + sn * q.y, cs * q.y - sn * q.x);
    float rr = length(v), body = smoothstep(.62, .48, rr) * smoothstep(.92, .62, abs(q.z)), bend = v.y + .30 * v.x * abs(v.x);
    float d1 = abs(bend), d2 = abs(v.x * .5 + v.y * .866 - .22 * rr * v.y), d3 = abs(v.x * .5 - v.y * .866 + .22 * rr * v.x), d = min(d1, min(d2, d3)) / .060;
    float den = body * smoothstep(1., .25, d) * .60; if (den > .001) { float two = smoothstep(.03, .24, rr); vec3 col = mix(pale, c * 1.30 + .015, two * .96); float lit = .5 + .5 * dot(p, L); acc += T * den * col * (fill * .62 + sun * (.32 + .66 * lit)); T *= 1. - den; }
  }
  // out at the far side and down to the wood, whose light comes up through it bent and coloured
  vec3 pe = n + rd * len, no = -normalize(pe), ro = refract(rd, no, 1.5); if (dot(ro, ro) < .1) ro = reflect(rd, no); float far = ro.z < -.05 ? (-1. - pe.z - b.z / b.r) / ro.z : 3.; vec2 hit = b.at + (pe.xy + ro.xy * clamp(far, 0., 4.)) * b.r;
  vec3 under = floorAt(hit) * 1.5 + env(ro) * .10;
  float gather = pow(sat(dot(n, -vec3(L.xy, -.30)) * .66 + .38), 3.0);                           // the light the ball gathers on the side away from the sun
  vec3 body = c * (fill * .34 + sun * (.08 + 1.55 * gather)) + pale * sun * sq(gather) * .34;
  vec3 tint = mix(vec3(1.), c * 1.15 + .02, .86); vec3 col = acc + T * (under * tint * .75 + body);
  col *= mix(1., .45, smoothstep(.78, 1., sqrt(r2)) * (1. - .7 * gather));                        // darker where the glass is seen edge on
  float F = .04 + .96 * pow(1. - n.z, 5.); vec3 R = reflect(vec3(0., 0., -1.), n); col += env(R) * F * 1.25;
  col += (c * .7 + .3) * b.glow * (.10 + .5 * pow(1. - n.z, 2.));
  return vec4(col, 1.) * edge * b.fade;
}
//# shade
vec4 shade(vec2 q, Ball b) {                                                                   // q: from where the ball touches the wood, in its own radii
  vec2 to = -uSun.xy / max(uSun.z, .16), dir = normalize(to + 1e-4); float far = min(length(to), 3.2), on = sunlit(b.at) * uSun.z / (uSun.z + .08) * step(.01, uSunCol.r);
  vec2 l = vec2(dot(q, dir), dot(q, vec2(-dir.y, dir.x))); float lift = b.z / b.r;
  float along = (l.x - far * (.5 + lift)) / (1. + far * .5), soft = .16 + .10 * far + lift * .2, s = length(vec2(along, l.y));
  float sh = smoothstep(1. + soft, 1. - soft * 1.6, s) * on;                                   // the shadow
  vec3 c = uPal[b.c];
  vec2 k = l - vec2(far * (.80 + lift) + .28, 0.); k.x /= 1. + .35 * far;                       // and in it the light the glass gathers, in its colour
  float heart = exp(-dot(k, k) * 5.5), arc = exp(-sq((length(k - vec2(.20, 0.)) - .52) / .11)) * smoothstep(.2, -.5, k.x);
  vec3 glow = (c * .9 + .10) * uSunCol * on * (heart * 1.05 + arc * .55) * .50;
  float foot = exp(-dot(q, q) * (1.5 + 3. * lift)) * (.62 - .3 * min(lift, 1.));                 // the dark where it stands
  vec2 lp = (b.at - uLampAt.xy) / uLampAt.z; vec2 lq = q - lp * (.6 + lift); float ls = smoothstep(1.3, .5, length(lq)) * uNight;
  vec3 lglow = (c * .9 + .1) * uLampCol * uNight * exp(-dot(lq - lp * .5, lq - lp * .5) * 4.) * .16;
  float a = 1. - (1. - sh * .74) * (1. - foot) * (1. - ls * .42);
  return vec4(glow * vec3(.55, .5, .42) + lglow, a) * b.fade;
}
//# band
#define CAP .10
vec4 band(float at, float v, float in_, vec3 c, int id, float fresh, vec2 p) {                         // a rod of glass in the groove
  float x = 1. - in_; float w = sqrt(sat(1. - sq(x))); float k = v / max(w, .05); if (abs(k) > 1.) return vec4(0.);
  float z = sqrt(1. - k * k), on = sunlit(p); vec3 fill = uSky * .9 + uLampCol * uNight * .42, sun = uSunCol * on;
  vec3 col = c * (fill * (.30 + .45 * z) + sun * (.12 + .85 * pow(smoothstep(-.7, .9, k), 2.))) + mix(c, vec3(1.), .5) * sun * pow(smoothstep(.1, .8, k) * smoothstep(1., .7, k), 2.) * .30;
  col += (uSky * .9 + sun * 1.2 + uLampCol * uNight * .7) * smoothstep(.20, .02, abs(k + .48)) * .42; col += (c + .15) * fresh * 1.4;
  return vec4(col, 1.) * smoothstep(1., .80, abs(k));
}
//# over
vec3 over(vec3 c, vec2 p, Surf s, Reach r) {                                                   // the cups a picked marble can get to catch the light
  vec2 q = fract(p) - .5; float d = length(q) / .315, cup = smoothstep(1.02, .90, d), lip = exp(-sq((d - 1.03) / .07)); vec3 warm = vec3(1., .66, .28);
  c += warm * r.on * (cup * (.060 + .05 * d) + lip * .16);
  c += warm * r.front * (cup * .20 + lip * .45);
  c = mix(c, r.tint * (.45 + .5 * d) + .03, cup * min(1., r.way * .50 + r.to * .42)); c += (r.tint * .8 + .2) * lip * (r.way * .22 + r.to * .85);
  return c;
}
