// WOOL: pompoms on a knitted blanket with a pattern of squares, on a painted table.
//# all
// one stitch of plain knitting: two legs that lean together, over and over. x: how far up the yarn is, y: along the leg, z: which leg
vec4 stitch(vec2 p, vec2 size) {
  vec2 q = p / size; float row = floor(q.y), f = fract(q.y), col = floor(q.x), x = fract(q.x) - .5, side = sign(x), ax = abs(x); float lean = (.5 - f) * .42, best = -1.; vec2 at = vec2(0.);
  for (int j = -1; j <= 1; j++) { float g = f - float(j), l = .245 + (g - .5) * -.30, d = (ax - l) / .235, e = (g - .5) / .92; float h = 1. - d * d - pow(abs(e), 6.); if (h > best) { best = h; at = vec2(d * side, e); } }
  return vec4(sqrt(max(best, 0.)), at, side);
}
//# surf
vec3 yarn(vec2 p, vec2 size, vec3 c, out vec2 n, out float ao) {
  vec4 k = stitch(p, size); vec2 id = floor(p / size); float ply = sin((k.z * 7.5 + k.y * 2.4 * k.w) * 3.14159) * .5 + .5, fuzz = grain(p * 60., 3.).x; ao = mix(.16, 1., smoothstep(.0, .85, k.x)); n = vec2(k.y * 1.35 + (ply - .5) * .45, k.z * .70 + (fuzz - .5) * .3) * smoothstep(.0, .2, k.x); return c * (.42 + .52 * k.x + .16 * ply + .12 * fuzz) * (.94 + .12 * hash(id + 5.));
}
void table(vec2 p, inout Surf s) {
  // boards painted in one soft colour, brushed on by hand
  float w = 2.35, i = floor(p.x / w + .3), x = fract(p.x / w + .3) * w, e = min(x, w - x), g = grain(vec3(p.x * 9., p.y * .8, i * 7.)).x, b = grain(vec3(p.x * 26., p.y * 1.6, i * 3.)).y, px = 1.5 / uView.z; vec3 c = vec3(.40, .60, .585) * (.93 + .08 * g + .05 * b) * (.97 + .06 * hash(vec2(i, 4.)));
  float worn = smoothstep(.66, .80, grain(vec3(p.x * 14., p.y * 1.1, i * 5. + 2.)).z * .55 + grain(vec3(p.x * 3., p.y * .35, i + 9.)).x * .25 + .42 * smoothstep(.07, .0, e)); c = mix(c, vec3(.36, .25, .15), worn * .62); c *= 1. - .62 * smoothstep(.016 + px, .004, e); s.alb = c; s.n = vec2((x < w * .5 ? -1. : 1.) * smoothstep(.06, .0, e) * .5 + (g - .5) * .10, 0.); s.gloss = .16; s.ao = 1.;
  vec2 q = p - uTray.xy; float r = min(uTray.z, uTray.w) * .8, d = roundBox(q, uTray.zw, r);
  if (d < .6) { float in_ = smoothstep(px, -px, d + (grain(p * 20., 7.).x - .5) * .03), ao; vec2 n; vec2 e2 = vec2(roundBox(q + vec2(.01, 0.), uTray.zw, r) - d, roundBox(q + vec2(0., .01), uTray.zw, r) - d) / .01; vec3 k = yarn(p, vec2(.125, .105), vec3(.66, .56, .44), n, ao); s.ao *= mix(.5, 1., smoothstep(0., .4, d)); s.alb = mix(s.alb, k, in_); s.n = mix(s.n, n + e2 * smoothstep(-.16, 0., d) * 1.1, in_); s.gloss = mix(s.gloss, .0, in_); s.ao = mix(s.ao, ao, in_); }
}
void blanket(vec2 p, inout Surf s, bool front) {
  vec2 m = p - 4.5; float R = 4.5 + uRim.x, wob = (grain(p * 1.4, 5.).x - .5) * .035, d = roundBox(m, vec2(R), uRim.w) + wob, px = 1.5 / uView.z; vec2 e = vec2(roundBox(m + vec2(.01, 0.), vec2(R), uRim.w) - roundBox(m - vec2(.01, 0.), vec2(R), uRim.w), roundBox(m + vec2(0., .01), vec2(R), uRim.w) - roundBox(m - vec2(0., .01), vec2(R), uRim.w)) / .02;
  float cream = 1.; vec2 size = vec2(1. / 7., 1. / 9.); vec3 a = vec3(.640, .545, .430), b = vec3(.500, .345, .300), c = a; vec2 n; float ao;
  float inner = 4.5 + uRim.y - uRim.z * 1.5, k = max(abs(m.x), abs(m.y));
  if (k < inner) {
    if (front) { vec2 cell = floor(p); c = mod(cell.x + cell.y, 2.) < .5 ? a : b; if (k > 4.5) c = a; } else c = a;
    c = yarn(p, size, c, n, ao);
  } else {                                                                                     // the border is ribbed: columns that stand out and columns that lie back
    bool side = abs(m.x) > abs(m.y); vec2 q = side ? p.yx : p; float rib = sin(q.x * 6.2832 * 3.5), h = rib * .5 + .5; c = yarn(vec2(q.x, q.y + (side ? .03 : 0.)), vec2(1. / 7., .11), a * vec3(1., .97, .94), n, ao); if (side) n = n.yx; n += (side ? vec2(0., 1.) : vec2(1., 0.)) * -cos(q.x * 6.2832 * 3.5) * .75; ao *= .50 + .50 * h; }
  n += e * smoothstep(-.20, 0., d) * 1.2; float wide = grain(p * .45, 9.).x - .5; n += vec2(wide, grain(p * .45, 13.).y - .5) * .30;
  if (front) { vec2 t = vec2(m.x, abs(m.y) - (4.5 + (uRim.x + uRim.y + uRim.z * 1.4) * .5)); float x = min(seg(t, vec2(-.07, -.07), vec2(.07, .07)), seg(t, vec2(-.07, .07), vec2(.07, -.07))), o = smoothstep(.030 + px, .030 - px, x); c = mix(c, vec3(.52, .10, .16) * (.8 + .4 * grain(p * 40., 3.).y), o); ao = mix(ao, 1., o); }
  s.alb = c; s.n = n; s.gloss = 0.; s.ao = ao;
}
void board(vec2 p, inout Surf s) { blanket(p, s, true); }
void back(vec2 p, inout Surf s) { blanket(p, s, false); }
//# ball
vec3 env(vec3 r) { return vec3(0.); }
vec4 ball(vec2 uv, Ball b, float dot_) {
  // drawn out along its way and squashed across it, or the other way about as it lands
  float f = length(b.pull); if (f > .001) { vec2 a = b.pull / f; float x = dot(uv, a), y = dot(uv, vec2(-a.y, a.x)); uv = a * x / (1. + f * .45) + vec2(-a.y, a.x) * y * (1. + f * .22); }
  float l = length(uv), an = atan(uv.y, uv.x), un = b.fx; if (l > 1.34) return vec4(0.);
  vec3 n = vec3(uv, sqrt(max(1.12 - l * l, 0.))); n = normalize(n); mat3 back_ = transpose(b.rot); vec3 q = back_ * n; float sd = b.seed * 40.;
  // tufts: ends of yarn that stand up all over it, fine and soft; at the edge they stand out against what is behind
  vec4 g1 = grain(q * 8.5 + sd), g2 = grain(q * 19. + sd + 9.), g3 = grain(q * 41. + sd + 21.); float tuft = g1.x * .40 + g2.y * .36 + g3.z * .24; vec2 ar = vec2(cos(an), sin(an));
  float hair = grain(vec3(ar * 26., l * 1.1 + sd)).x * .55 + grain(vec3(ar * 58., l * 1.6 + sd + 4.)).y * .45, lump = grain(vec3(ar * 3.2, sd)).z - .5, r = 1.03 + .10 * lump, k = smoothstep(r + .10, r - .20, l), edge = k * smoothstep(.0, .42, hair + (k - .55) * 1.5); if (edge <= 0.01) return vec4(0.);
  vec3 c = uPal[b.c]; vec3 m = normalize(n + (vec3(g1.y, g1.z, g1.w) - .5) * 1.25 * b.rot[0].x * 0. + (vec3(g2.x, g2.z, g2.w) - .5) * 1.1 + (g1.yzw - .5) * .9); float on = sunlit(b.at), wrap = .32; vec3 sun = uSunCol * on * .92, lamp = uLampCol * uNight, lp = normalize(uLampAt - vec3(b.at, 0.));
  float dl = sat((dot(m, uSun) + wrap) / (1. + wrap)), dv = sat((dot(m, lp) + wrap) / (1. + wrap)), deep = smoothstep(.22, .72, tuft); vec3 light = sun * dl + uSky * (.55 + .45 * n.z) + lamp * dv * .85;
  vec3 col = c * light * mix(.34, 1.12, deep); col += c * mix(c, vec3(1.), .25) * (sun * .30 + uSky * .16) * pow(sat(1. - n.z), 1.6) * deep; col *= .84 + .34 * hair;                                       // light comes through the ends at the rim
  col *= mix(1., .60, smoothstep(.55, 1.05, dot(uv, -normalize(uSun.xy + 1e-3)) * .8 + l * .35)); col += c * b.glow * .10 * (.5 + n.z);
  return vec4(col, 1.) * edge * b.fade;
}
//# shade
vec4 shade(vec2 q, Ball b) {
  vec2 to = -uSun.xy / max(uSun.z, .16), dir = normalize(to + 1e-4); float far = min(length(to), 2.8), lift = b.z / b.r; vec2 l = vec2(dot(q, dir), dot(q, vec2(-dir.y, dir.x))); float along = (l.x - far * (.45 + lift)) / (1. + far * .45), s = length(vec2(along, l.y)) + (grain(vec3(q * 6., b.seed * 9.)).x - .5) * .16;
  float sh = smoothstep(1.12 + .1 * far + lift * .2, .72, s) * sunlit(b.at) * smoothstep(0., .3, uSunCol.r); vec2 lp = (b.at - uLampAt.xy) / uLampAt.z * (1. + lift); float ls = smoothstep(1.3, .6, length(q - lp)) * uNight, foot = exp(-dot(q, q) * (1.35 + 3. * lift)) * (.62 - .3 * min(lift, 1.));
  float gone_ = b.fx > 0. ? 1. - b.fx : 1.; return vec4(0., 0., 0., 1. - (1. - sh * .52) * (1. - foot) * (1. - ls * .40)) * b.fade * gone_;
}
//# bit
#define BIT
vec4 bit(vec2 uv, Ball b) {                                                                    // a bit of fluff, more air than wool
  vec2 q = (b.rot * vec3(uv, 0.)).xy; q += (vec2(grain(vec3(q * 2.2, b.seed * 40.)).x, grain(vec3(q * 2.2 + 7., b.seed * 40.)).y) - .5) * 1.1; float l = length(q), a = 0.; vec2 d = q / max(l, .01); float h = grain(vec3(d * 5., b.seed * 60. + l)).x; a = smoothstep(.55, .75, h) * smoothstep(.95, .2, l) + exp(-l * l * 14.) * .7;
  return vec4(uPal[b.c] * (uSky + uSunCol * .7 + uLampCol * uNight * .6) * 1.05, 1.) * sat(a) * .62 * smoothstep(1., .4, b.fx);
}
//# band
#define CAP .02
vec4 band(float at, float v, float in_, vec3 c, int id, float fresh, vec2 p) {                 // the same wool wound round the edge
  float w = .062, x = at / w - v * .55, i = floor(x), f = fract(x) - .5, wob = .10 * (hash(vec2(i, 3.)) - .5), r = 1.02 + wob * 1.6; if (abs(v) > r) return vec4(0.); if (uRow.x >= 0.) { int k = int(texture(uBand, vec2((i + .5 + v * .55) * w / uRow.y, uRow.x)).r * 255. + .5) - 1; if (k < 0) return vec4(0.); c = uPal[k]; if (k == 6) c *= vec3(.80, .84, .92); }
  float h = sqrt(max(1. - f * f * 4., 0.)), ply = .5 + .5 * sin((v * 5. + f * 3.) * 3.14159), round_ = sqrt(max(1. - sq(v / (r + .05)), 0.)); vec3 light = uSky * .9 + uSunCol * sunlit(p) * (.55 + .45 * sat(-f * 1.4 + .4)) + uLampCol * uNight * .75; vec3 col = c * light * (.30 + .70 * h) * (.80 + .25 * ply) * (.55 + .45 * round_); col += (c * .6 + .2) * fresh * .4;
  return vec4(col, 1.) * smoothstep(r, r - .10, abs(v));
}
//# over
vec3 over(vec3 c, vec2 p, Surf s, Reach r) {                                                   // the squares a picked pompom can get to are pressed flat and light, as if smoothed by a hand
  if (any(lessThan(p, vec2(0.))) || any(greaterThan(p, vec2(9.)))) return c;
  vec2 f = fract(p) - .5; float d = length(f), soft = smoothstep(.56, .34, max(abs(f.x), abs(f.y))); c *= 1. + soft * (r.on * .20 + r.front * .42); c = mix(c, c * vec3(1.10, 1.03, .92), r.on * soft);
  // a running stitch along the way, a round one where it ends
  float dotk = smoothstep(.13, .09, d), ring = smoothstep(.055, .030, abs(d - .33)), dash = smoothstep(.0, .12, abs(fract(atan(f.y, f.x) / 6.2832 * 11.) - .5) - .10); vec3 t = r.tint * (.75 + .5 * grain(p * 30., 5.).x) * (uSky + uSunCol * .55 + uLampCol * uNight * .6); c = mix(c, t, dotk * min(1., r.way * 1.1)); return mix(c, t, ring * dash * r.to);
}
