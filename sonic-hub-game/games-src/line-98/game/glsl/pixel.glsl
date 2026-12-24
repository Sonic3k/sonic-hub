// 98: the program as it looked on the machine it was written for. Everything is drawn in dots as large as that screen's,
// in its 216 colours, the ones between them made by setting dots side by side.
//# all
float big() { return max(1., floor(uView.z / 33. + .5)); }                                     // how many of our dots one of its dots is
vec2 dotAt(vec2 p) { float k = big(); return (floor((uView.xy + p * uView.z) / k) + .5) * k; } // in our dots
vec2 snap(vec2 p) { return (dotAt(p) - uView.xy) / uView.z; }
float weave(vec2 p) { ivec2 i = ivec2(floor(dotAt(p) / big())) & 3; int k = i.x ^ i.y, v = ((k & 1) << 3) | ((i.y & 1) << 2) | ((k & 2)) | ((i.y & 2) >> 1); return (float(v) + .5) / 16.; }
vec3 safe(vec3 screen, vec2 p) { return floor(screen * 5. + weave(p)) / 5.; }                  // screen brightness in, the nearest of the 216 out
vec3 light(vec3 screen) { return unshow(screen); }
//# surf
void table(vec2 p, inout Surf s) { s.alb = vec3(.5); }
void board(vec2 p, inout Surf s) { s.alb = vec3(.5); }
void back(vec2 p, inout Surf s) { s.alb = vec3(.25); s.gloss = 1.; }
//# light
#define LIT
#define FLAT
uniform sampler2D uGlow;
// a raised edge, or one let in: white and grey, one dot wide each
vec3 bevel(vec3 c, vec2 q, vec2 b, float up, float dot_) {
  vec2 a = b - abs(q); float e = min(a.x, a.y); if (e < 0.) return c; bool lit_ = (a.x < a.y ? q.x < 0. : q.y < 0.); if (up < 0.) lit_ = !lit_; if (e < dot_) return lit_ ? vec3(1.) : vec3(0.); if (e < dot_ * 2.) return lit_ ? vec3(.875) : vec3(.502); return c; }
vec3 desk(vec2 p) {                                                                            // the desktop goes from teal in the morning by way of evening blue to midnight and back
  float t = uDay; vec3 a = vec3(0., .502, .502), b = vec3(.227, .431, .647), c = vec3(0., 0., .502), d = vec3(.502, .502, .753); return safe(t < .34 ? a : t < .50 ? mix(a, b, (t - .34) / .16) : t < .64 ? mix(b, c, (t - .50) / .14) : t < .90 ? c : t < .96 ? mix(c, d, (t - .90) / .06) : mix(d, a, (t - .96) / .04), p); }
vec3 lit(vec2 p, Surf s) {
  p = snap(p); float dot_ = big() / uView.z; vec2 m = p - 4.5, t = p - uTray.xy; float R = 4.5 + uRim.x, a = max(abs(m.x), abs(m.y)); vec3 grey = vec3(.753), c = desk(p);
  if (abs(t.x) < uTray.z && abs(t.y) < uTray.w && a > R) { c = bevel(grey, t, uTray.zw, 1., dot_); vec2 in_ = uTray.zw - dot_ * 4.; if (abs(t.x) < in_.x && abs(t.y) < in_.y) c = bevel(grey, t, in_, -1., dot_); return light(c); }
  if (a > R) return light(c); c = bevel(grey, m, vec2(R), 1., dot_);
  if (s.gloss > .5) { vec2 in_ = vec2(R - dot_ * 5.); if (a < in_.x) c = bevel(vec3(1.), m, in_, -1., dot_); return light(c); }
  float ring = 4.5 + uRim.y, w = uRim.z * 1.25; if (a < ring + w) { c = bevel(grey, m, vec2(ring + w), -1., dot_); if (a < ring - w) c = bevel(grey, m, vec2(ring - w), 1., dot_); }
  vec2 e = vec2(m.x, abs(m.y) - (ring + w + R) * .5); if (abs(e.x) + abs(e.y) < .075) c = vec3(.502, 0., 0.);
  if (a < 4.5) { vec2 q = fract(p) - .5; c = bevel(grey, q, vec2(.5), 1., dot_); }
  return light(c);
}
//# ball
vec3 env(vec3 r) { return vec3(0.); }
vec4 ball(vec2 uv, Ball b, float dot_) {
  vec2 up = vec2(0., b.z * 0.), at = b.at + uv * b.r * 1.; vec2 p = snap(at - up) + up; vec2 q = (p - b.at) / b.r; float squash = b.pull.x; q.y = (q.y - squash * .9) / (1. - squash); q.x /= 1. + squash * .55; vec3 c = pow(uPal[b.c], vec3(1. / 2.2));
  if (b.fx > 0.) { float r = 1. + floor(b.fx * 5.) * .16, in_ = floor(b.fx * 5.) * .24; float l = length(q); if (l > r || l < in_ || weave(at) < b.fx * .9) return vec4(0.); return vec4(light(safe(mix(c, vec3(1.), .35), at)), 1.) * b.fade; }
  float l = length(q); if (l > 1.) return vec4(0.); vec3 n = vec3(q, sqrt(1. - l * l)), L = normalize(vec3(-.52, -.58, .66)); float d = sat(dot(n, L)), sp = pow(sat(dot(reflect(-L, n), vec3(0., 0., 1.))), 22.);
  vec3 k = c * (.22 + .86 * d); k = mix(k, vec3(1.), sat(sp * 1.2)); k += c * .16 * pow(1. - n.z, 2.) * smoothstep(.0, .8, dot(n.xy, vec2(.6, .7))); return vec4(light(safe(sat(k), at)), 1.) * b.fade;
}
//# shade
vec4 shade(vec2 q, Ball b) { if (b.fx > 0. || b.kind > .5 && b.kind < 1.5) return vec4(0.); vec2 p = snap(b.at + q * b.r); vec2 k = (p - b.at) / b.r - vec2(.22, .30); return length(k * vec2(1., 1.1)) < 1. - b.z * .4 && weave(p) < .5 ? vec4(0., 0., 0., .42) * b.fade : vec4(0.); }
//# bit
#define BIT
vec4 bit(vec2 uv, Ball b) { return b.fx > .85 && weave(b.at) < .5 ? vec4(0.) : max(abs(uv.x), abs(uv.y)) < .8 ? vec4(light(safe(pow(uPal[b.c], vec3(1. / 2.2)) * (b.seed > .5 ? 1. : .72), b.at)), 1.) : vec4(0.); }
//# band
#define CAP .02
vec4 band(float at, float v, float in_, vec3 c, int id, float fresh, vec2 p) {                 // blocks, as when a program shows how far it has got
  float w = .20, k = at / w, f = fract(k); if (uRow.x >= 0.) { int j = int(texture(uBand, vec2((floor(k) + .5) * w / uRow.y, uRow.x)).r * 255. + .5) - 1; if (j < 0) return vec4(0.); c = uPal[j]; } if (f > .84 || abs(v) > .92) return vec4(0.);
  vec3 k2 = pow(c, vec3(1. / 2.2)); k2 = v < -.60 ? mix(k2, vec3(1.), .55) : v > .60 ? k2 * .55 : k2; return vec4(light(safe(fresh > .5 ? vec3(1.) : k2, p)), 1.);
}
//# over
vec3 over(vec3 c, vec2 p, Surf s, Reach r) {                                                   // a square that can be got to is let in instead of standing out
  p = snap(p); if (s.gloss > .5 || any(lessThan(p, vec2(0.))) || any(greaterThan(p, vec2(9.)))) return c; float dot_ = big() / uView.z; vec2 q = fract(p) - .5;
  if (r.on > .5) c = light(bevel(r.front > .45 ? vec3(1.) : vec3(.86), q, vec2(.5), -1., dot_)); float d = max(abs(q.x), abs(q.y)); vec3 t = light(safe(pow(r.tint, vec3(1. / 2.2)), p)); if (r.way > .01 && r.on > .5 && d < .085) c = t; if (r.to > .5) { float l = length(q); if (l < .36 && l > .36 - dot_ * 1.5) c = t; } return c;
}
