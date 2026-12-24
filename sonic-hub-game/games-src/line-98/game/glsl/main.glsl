//# lit
vec3 lit(vec2 p, Surf s);
vec3 env(vec3 r);
uniform sampler2D uTA, uTB, uBA, uBB;       // what the table and the board are made of (surf, worked out once)
Surf made(vec4 a, vec4 b) { Surf s; s.alb = a.rgb * a.rgb; s.gloss = a.a; s.n = (b.xy - .5) * 4.; s.ao = b.z; return s; }
Surf tableAt(vec2 p) { vec2 k = (uView.xy + p * uView.z) / uRes; return made(texture(uTA, k), texture(uTB, k)); }
Surf boardAt(vec2 p) { vec2 k = (p + uRim.x) / (9. + 2. * uRim.x); return made(texture(uBA, k), texture(uBB, k)); }
// the light that comes from a spot on the board or, beside it, on the table
vec3 floorAt(vec2 p) { vec2 m = abs(p - 4.5); return max(m.x, m.y) < 4.5 + uRim.x - .02 ? lit(p, boardAt(p)) : lit(p, tableAt(p)); }
//# light
#ifndef LIT
uniform sampler2D uGlow;
vec3 lit(vec2 p, Surf s) {
  vec3 n = normalize(vec3(s.n, 1.)), h = normalize(uSun + vec3(0., 0., 1.)); float on = sunlit(p), e = mix(5., 260., s.gloss * s.gloss);
  vec3 c = s.alb * (uSunCol * on * sat(dot(n, uSun)) + uSky * (.62 + .38 * n.z) * s.ao);
  c += uSunCol * on * pow(sat(dot(n, h)), e) * s.gloss * (.25 + .9 * s.gloss) * .55 + uSky * s.gloss * .055 * smoothstep(-.6, .9, dot(n.xy, normalize(uSun.xy + 1e-3)) + .3);
  vec3 l = uLampAt - vec3(p, 0.); float d2 = dot(l, l); l /= sqrt(d2); vec3 k = uLampCol * uNight * sq(uLampAt.z) / d2 * mix(1., s.ao, .7);
  c += s.alb * k * sat(dot(n, l)) + k * pow(sat(dot(n, normalize(l + vec3(0., 0., 1.)))), e) * s.gloss * (.2 + .9 * s.gloss) * .4;
  return c;
}
#endif
//# reach
struct Reach { float on; float front; float way; float to; vec3 tint; };
//# surfMain
uniform vec4 uSpan; uniform int uSide;
layout(location = 0) out vec4 oA; layout(location = 1) out vec4 oB;
void main() {
  vec2 p = uSpan.xy + gl_FragCoord.xy * uSpan.zw; Surf s; s.alb = vec3(.5); s.gloss = 0.; s.n = vec2(0.); s.ao = 1.;
  if (uSide == 0) table(p, s); else if (uSide == 1) board(p, s); else back(p, s);
  oA = vec4(sqrt(sat(s.alb)), sat(s.gloss)); oB = vec4(clamp(s.n * .25 + .5, 0., 1.), sat(s.ao), 1.);
}
//# sceneMain
uniform sampler2D uReach; uniform vec4 uPick, uPickCol, uShut;
out vec4 o;
Reach reachAt(vec2 p) {
  Reach r; r.on = 0.; r.front = 0.; r.way = 0.; r.to = 0.; r.tint = uPickCol.rgb;
  if (uPick.y <= 0. || any(lessThan(p, vec2(0.))) || any(greaterThanEqual(p, vec2(9.)))) return r;
  ivec2 at = ivec2(p); vec4 me = texelFetch(uReach, at, 0); float d = 1e3;
  for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { ivec2 k = at + ivec2(i, j); if (k.x < 0 || k.y < 0 || k.x > 8 || k.y > 8) continue; float v = texelFetch(uReach, k, 0).r * 255.; if (v > .5) d = min(d, v + length(p - vec2(k) - .5)); }
  if (me.r > 0.) { r.on = smoothstep(d - .6, d + 1.4, uPick.x) * uPick.y; r.front = exp(-sq((uPick.x - d) / .9)) * uPick.y; }
  if (me.g > 0.) { float k = me.g * 255.; r.way = uPick.y * (.35 + .65 * pow(.5 + .5 * cos((k * .16 - uTime * 1.1) * 2. * PI), 3.)); r.to = me.b * uPick.y; r.way *= 1. - me.b; }
  return r;
}
void main() {
  vec2 px = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y), p = (px - uView.xy) / uView.z; float a = come(px); if (a <= 0.) { o = vec4(0.); return; }
  float R = 4.5 + uRim.x; vec2 m = p - 4.5, k = vec2(max(abs(uTurn.x), .004), 1.) * (1. + uTurn.y * .05), b = m / k; b.x *= sign(uTurn.x);
  float d = roundBox(m, vec2(R) * k, min(uRim.w, R * k.x)), dot_ = 1. / uView.z, in_ = smoothstep(dot_ * .6, -dot_ * .6, d);
  vec3 c = vec3(0.);
  if (in_ < 1.) {
    Surf s = tableAt(p); vec2 far = -uSun.xy / max(uSun.z, .2) * (.16 + uTurn.y * .5); float on = smoothstep(0., .4, uSunCol.r), hard = .10 + uTurn.y * .5;
    float sh = smoothstep(hard, -hard, roundBox(m - far, vec2(R) * k, uRim.w)); s.ao *= mix(1., .45, smoothstep(.55 + uTurn.y, 0., d));
    c = lit(p, s);
#ifndef FLAT
    c *= 1. - sh * on * .62;
    vec2 fl = (p - uLampAt.xy) / uLampAt.z * .3; c *= 1. - uNight * .4 * smoothstep(.35, -.25, roundBox(m - fl, vec2(R) * k, uRim.w));
#endif
  }
  if (in_ > 0.) {
    vec2 q = b + 4.5; Surf s = boardAt(q); vec3 f = lit(q, s);
    f = over(f, q, s, reachAt(q)); f *= mix(.55, 1., abs(uTurn.x)); c = mix(c, f, in_);
  }
  vec2 gk = (p + 1.5) / 12.; if (all(greaterThan(gk, vec2(0.))) && all(lessThan(gk, vec2(1.)))) c += texture(uGlow, gk).rgb * uShut.x * smoothstep(0., .06, min(min(gk.x, gk.y), 1. - max(gk.x, gk.y)));
  o = vec4(show(c) + dither(px), 1.) * a;
}
//# ballVert
layout(location = 0) in vec4 a0; layout(location = 1) in vec4 a1; layout(location = 2) in vec4 a2; layout(location = 3) in vec4 a3;
uniform vec2 uRes; uniform vec4 uView, uTurn; uniform float uQuad;
out vec2 vUv; flat out vec4 v0, v1, v2, v3;
void main() {
  vec2 k = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2. - 1., at = a0.xy; float r = a0.w * (1. + a0.z * LIFTED); at.y -= a0.z * RISEN;
  float t = a3.w < 1.5 ? uTurn.x : 1.; at.x = 4.5 + (at.x - 4.5) * t;
  vUv = k * uQuad; v0 = vec4(a0.xyz, a0.w); v1 = a1; v2 = a2; v3 = a3;
  vec2 px = uView.xy + (at + k * uQuad * r * vec2(abs(t), 1.)) * uView.z; gl_Position = vec4(px / uRes * 2. - 1., 0., 1.) * vec4(1., -1., 1., 1.);
}
//# shadeVert
layout(location = 0) in vec4 a0; layout(location = 1) in vec4 a1; layout(location = 2) in vec4 a2; layout(location = 3) in vec4 a3;
uniform vec2 uRes, uDir, uByLamp; uniform vec4 uView, uTurn, uBox; uniform vec3 uLampAt; uniform float uNight;
// Where a shadow can lie, in its ball's radii. The sun's lies along uDir: so far back from the ball (uBox.x), so far on (y), so far to either side (z); w: how much
// farther it goes as the ball is lifted. The lamp's lies away from the lamp, uByLamp.x times as far as the lamp is off to the side, and is uByLamp.y large.
out vec2 vUv, vEdge; flat out vec4 v0, v1, v2, v3;
void main() {
  vec2 k = vec2(gl_VertexID & 1, gl_VertexID >> 1); float up = a0.z / a0.w, t = a3.w < 1.5 ? uTurn.x : 1.; vec2 at = a0.xy; at.y -= a0.z * RISEN; at.x = 4.5 + (at.x - 4.5) * t; vEdge = k * 2. - 1.;
  vec2 side = vec2(-uDir.y, uDir.x); vec3 box = vec3(uBox.x + up * .5, uBox.y + up * (uBox.w + .5), uBox.z + up * .5);
  if (uNight > 0.) { vec2 lp = (a0.xy - uLampAt.xy) / uLampAt.z * (uByLamp.x + up), q = vec2(dot(lp, uDir), dot(lp, side)); box = max(box, vec3(-q.x, q.x, abs(q.y)) + uByLamp.y); }
  vUv = uDir * mix(-box.x, box.y, k.x) + side * vEdge.y * box.z; v0 = a0; v1 = a1; v2 = a2; v3 = a3;
  vec2 px = uView.xy + (at + vUv * a0.w * (1. + a0.z * LIFTED) * vec2(abs(t), 1.)) * uView.z; gl_Position = vec4(px / uRes * 2. - 1., 0., 1.) * vec4(1., -1., 1., 1.);
}
//# ballMain
in vec2 vUv; flat in vec4 v0, v1, v2, v3; out vec4 o;
Ball read() { Ball b; b.at = v0.xy; b.z = v0.z; b.r = v0.w; b.c = int(v1.x + .5); b.seed = v1.y; b.glow = v1.z; b.fade = v1.w; b.rot = turned(v2); b.pull = v3.xy; b.fx = v3.z; b.kind = v3.w; return b; }
//# ballEnd
uniform vec4 uShut;
// a sign for each colour, for eyes that do not tell the colours apart
float sign_(vec2 p, int c) {
  vec2 a = abs(p); if (c == 0) return min(max(a.x - .30, a.y - .09), max(a.x - .09, a.y - .30)); if (c == 1) return max(a.x * .866 + p.y * .5, -p.y) - .17; if (c == 2) return length(p) - .17; if (c == 3) return max(a.x, a.y) - .20;
  if (c == 4) return max(a.x - .29, abs(a.y - .13) - .065); if (c == 5) { vec2 q = abs(spin(.7854) * p); return min(max(q.x - .32, q.y - .085), max(q.x - .085, q.y - .32)); } return abs(length(p) - .20) - .065; }
void main() { vec2 px = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y); float a = come(px); if (a <= 0.) discard; Ball b = read(); if (b.fade <= 0.) discard; vec4 c = ball(vUv, b, 1. / (b.r * (1. + b.z * .15) * uView.z)); if (c.a <= 0. && lum(c.rgb) <= 0.) discard; if (uShut.y > .5 && b.fx <= 0. && b.r > .2) { float s = sign_(vUv, b.c), e = 1.2 / (b.r * uView.z); c = mix(c, vec4(vec3(.012), 1.), smoothstep(.075 + e, .075 - e, s) * .80 * b.fade); c = mix(c, vec4(vec3(1.05), 1.), smoothstep(e, -e, s) * b.fade); } float l = max(c.a, .001); o = vec4(show(c.rgb / l) * l, c.a) * a; }
//# bitEnd
#ifndef BIT
vec4 bit(vec2 uv, Ball b) { float d = dot(uv, uv); return vec4(uPal[b.c] * exp(-d * 5.) * 2., 0.) * (1. - b.fx); }
#endif
void main() { vec2 px = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y); float a = come(px); if (a <= 0.) discard; Ball b = read(); vec4 c = bit(vUv, b); float l = max(c.a, .001); o = vec4(c.a > 0. ? show(c.rgb / l) * l : show(c.rgb), c.a) * a * b.fade; }
//# shadeEnd
in vec2 vEdge;
void main() { vec2 px = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y); float a = come(px); if (a <= 0.) discard; Ball b = read(); if (b.fade <= 0.) discard; vec4 c = shade(vUv, b); vec2 e = abs(vEdge); c *= smoothstep(1., .88, max(e.x, e.y)); o = vec4(pow(max(c.rgb, 0.), vec3(1. / 2.2)) * .8, c.a) * a * abs(uTurn.x); }
//# bandVert
layout(location = 0) in vec4 a0;            // where (xy), how far along (z), which side of it (w)
uniform vec2 uRes; uniform vec4 uView, uTurn; uniform vec4 uPut;   // uPut: shifted by (xy), drawn at (z), on the board (w: 1) or lying free (0)
out vec4 v0;
void main() { v0 = a0; vec2 p = a0.xy; if (uPut.w > .5) p.x = 4.5 + (p.x - 4.5) * uTurn.x; vec2 px = uView.xy + p * uView.z; gl_Position = vec4(px / uRes * 2. - 1., 0., 1.) * vec4(1., -1., 1., 1.); }
//# bandMain
in vec4 v0; out vec4 o; uniform sampler2D uBand; uniform float uHalf; uniform vec4 uRow;    // uRow: which row of uBand (x; below 0: one colour all along, -1 the first), its length in squares (y), how much is laid (z), how strongly (w)
//# bandEnd
void main() {
  vec2 px = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y); if (v0.z >= uRow.z) discard; vec4 k = uRow.x < 0. ? vec4(-uRow.x / 255., sat(vec2(v0.z, 1. - v0.z) * 37. / .6), 1.) : texture(uBand, vec2(v0.z, uRow.x)); int c = int(k.r * 255. + .5) - 1; if (c < 0) discard;
  float far = .6 * uRow.y / 37., a = k.g * far, b = k.b * far, cap = min(CAP, (a + b) * .45);      // how far from its two ends, and how long its ends are
  vec4 o_ = band(v0.z * uRow.y, v0.w, sat(min(a, b) / max(cap, 1e-4)), uPal[c], c, k.a, (px - uView.xy) / uView.z); if (o_.a <= 0.) discard; o = vec4(show(o_.rgb / o_.a) * o_.a, o_.a) * uRow.w * come(px);
}
//# glowMain
in vec2 vUv; flat in vec4 v0, v1, v2, v3; out vec4 o;
void main() { if (v3.w > 1.5) discard; float d2 = dot(vUv, vUv) / (uQuad2 * uQuad2); if (d2 >= 1.) discard; int c = int(v1.x + .5); o = vec4(uPal[c] * sq(1. - d2) * v1.w * (.6 + v1.z), 1.) * uGlowAmt; }
//# sunMain
uniform vec2 uStep; out vec4 o;
void main() { o = vec4(sunAt((gl_FragCoord.xy * uStep - uView.xy) / uView.z)); }
//# fullVert
void main() { vec2 k = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 4. - 1.; gl_Position = vec4(k, 0., 1.); }
