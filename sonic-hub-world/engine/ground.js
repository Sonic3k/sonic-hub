/* What time and weather do to a ground, for glow.js: grass that is lush here and dry there and worn down to the earth round a trunk, leaves that
   have fallen on it, moss and damp between the bricks, lichen and rain on a roof and on old stone. All of it is reckoned from where a point lies in the
   world, so nothing repeats and no light has to be made again.

   A place says (building.js: `soil`): { at: [x0, z0, x1, z1]  what its map covers, in the region's metres
     map    a picture of that (north up): red worn (on a roof: how old it looks), green fallen leaves, blue damp and moss
     soil   the earth's picture, leaf: a mass of small leaves (clipped hedges wear the lawn's own number; they get this), floor: what lies above this height is no lawn
     mats   { the number of a material: 'turf' | 'yard' | 'roof' | 'stone' } } */
/** The two pictures of the trees' own shadow (city/shade.js) and how they are read: red how much of the sun is kept off, green the same times how high that hangs (in TALL metres). leafSpot: where on level ground the sunbeam through w would come down, and how high w is. leafDark: how much of the
    sun leaves and boughs keep from there, 0 to 1, those that hang higher than it; rough: what it is where no picture is yet; soft: by so many halvings coarser (0: as fine as the screen shows it) */
export const TALL = 32, LEAVES = /* glsl */`
uniform sampler2D tLeafNear, tLeafFar; uniform vec4 uNearAt, uFarAt; uniform vec2 uLeafWayA, uLeafWayB;
float leafRim(vec2 u) { vec2 e = smoothstep(vec2(0.0), vec2(0.06), u) * smoothstep(vec2(1.0), vec2(0.94), u); return e.x * e.y; }
float leafOver(vec2 t, float y) { return t.r * smoothstep(y - 1.6, y - 0.1, t.g * ${TALL.toFixed(1)} / max(t.r, 0.004)); }
vec3 leafSpot(vec3 w, vec2 way) { float y = w.y + 13.4; return vec3(w.xz + way * y, y); }
float leafDark(vec3 g, float rough, float soft) { vec2 f = (g.xy - uFarAt.xy) * uFarAt.z, n = (g.xy - uNearAt.xy) * uNearAt.z; return mix(mix(rough, leafOver(texture(tLeafFar, f, max(0.0, soft - 2.0)).rg, g.z), leafRim(f) * uFarAt.w), leafOver(texture(tLeafNear, n, soft).rg, g.z), leafRim(n) * uNearAt.w); }
`;
export const LIES = ['turf', 'yard', 'roof', 'stone'];
export const HEAD = /* glsl */`
uniform sampler2D tPlan, tSoil, tMass; uniform vec4 uPlan; uniform float uFloor;
#ifdef DAPPLED
${LEAVES}
uniform vec3 uSunA, uSunB, uUp, uWayA, uWayB;
/* The traced light keeps the sun under a tree as a dim even patch: its points lie too far apart for the leaves. How much sun there is in it shows in its colour (red against the sky's blue); that much is laid out again by the picture of the trees' own
   shadow (city/shade.js): what the picture has round about says how much of the sun leaves keep off here, the rest of what is missing walls do. g: the light read; w: where; n: the way the face looks */
vec3 dappled(vec3 g, vec3 w, vec3 n) {
  bool am = uSunA.r > 0.0; vec3 way = am ? uWayA : uWayB, sun = (am ? uSunA : uSunB) * max(dot(n, way), 0.0); 
  float s = clamp((uUp.b * g.r - uUp.r * g.b) / max(uUp.b * sun.r - uUp.r * sun.b, 1e-5), 0.0, 1.0); vec3 at = leafSpot(w, am ? uLeafWayA : uLeafWayB); float all = leafDark(at, 1.0 - s, 5.0), here = leafDark(at, 1.0 - s, 0.0);      // (read before anything is decided: a picture is read by how it changes from dot to dot)
  if (sun.r < 0.10) return g; float e = min(1.0, s / max(1.0 - all, 0.12)) * (1.0 - here); return max(g + sun * (e - s), g * 0.25);
}
#endif
float gH(vec2 p) { vec3 q = fract(vec3(p.xyx) * 0.1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
float gN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(gH(i), gH(i + vec2(1.0, 0.0)), f.x), mix(gH(i + vec2(0.0, 1.0)), gH(i + vec2(1.0, 1.0)), f.x), f.y); }
#if defined( LIES_TURF ) || defined( LIES_YARD )
/* leaves on the ground: at most two to a hand's breadth square, each its own shape, colour and way; px: how much ground a dot of the screen covers. The fourth: how much of the dot is leaf, less than nothing its shadow */
vec4 fallen(vec2 g, float many, float px) {
  vec4 o = vec4(0.0); if (px > 0.16) return o;
  for (int k = 0; k < 2; k++) {
    float s = k == 0 ? 0.40 : 0.29; vec2 q = g / s + float(k) * 17.3, i = floor(q), f = fract(q) - 0.5; float a = gH(i + 3.1), b = gH(i + 7.7), c = gH(i + 11.9), d = gH(i + 19.3); if (a > many) continue;
    f -= (vec2(b, c) - 0.5) * 0.46; float w = d * 6.2832, cw = cos(w), sw = sin(w), L = 0.042 + 0.034 * c, e = max(px * 0.75, 0.0015); vec2 r = vec2(f.x * cw + f.y * sw, f.y * cw - f.x * sw) * s; r.y += (b - 0.5) * 5.0 * r.x * r.x; float u = r.x / L, y = abs(r.y) - L * (0.24 + 0.14 * b) * (1.0 - u * u) * (1.0 - 0.35 * u), m = 1.0 - smoothstep(-e, e, max(y, abs(r.x) - L)), n = 1.0 - smoothstep(-e, e + 0.007, max(y - 0.006, abs(r.x) - L - 0.006));
    vec3 t = d < 0.30 ? vec3(0.47, 0.31, 0.055) : d < 0.52 ? vec3(0.29, 0.145, 0.040) : d < 0.74 ? vec3(0.13, 0.068, 0.030) : d < 0.90 ? vec3(0.33, 0.235, 0.12) : vec3(0.24, 0.27, 0.075); t *= 0.75 + 0.5 * b; t *= 1.0 + 0.35 * sign(r.y) * smoothstep(0.0, 0.004, abs(r.y)) * (1.0 - smoothstep(0.004, 0.03, px));
    if (m > 0.01) o = vec4(mix(o.rgb, t, m), max(o.a, m)); else if (o.a <= 0.0) o.a = min(o.a, -n);
  }
  o.a *= 1.0 - smoothstep(0.07, 0.16, px); return o;
}
#endif
`;
/** laid over what the picture gave (diffuseColor), before the tint */
export const BODY = /* glsl */`
{
  vec3 gUp = normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz); float gLie = dot(normalize(vNormal), gUp); vec2 g = vWp.xz; vec2 gx = dFdx(g), gy = dFdy(g); float px = sqrt(max(length(gx) * length(gy), 1e-9));
#if defined( LIES_TURF )
  if (gLie > 0.8 && vWp.y < uFloor) {
    vec3 plan = texture2D(tPlan, (g - uPlan.xy) * uPlan.zw).rgb; float a = gN(g * 0.21), b = gN(g * 0.63 + 5.0), c = gN(g * 2.1 + 9.0), d = gN(g * 6.7);
    vec3 t = mix(diffuseColor.rgb, texture2D(map, vec2(g.x * 0.83 + g.y * 0.56, g.y * 0.83 - g.x * 0.56) * 0.43).rgb, smoothstep(0.35, 0.65, b)); float l = dot(t, vec3(0.3, 0.6, 0.1));      // (the same grass seen twice, turned, so that no square of it comes back)
    float lush = smoothstep(0.30, 0.72, a * 0.55 + b * 0.30 + c * 0.15 + plan.b * 0.10 - plan.r * 0.25); t *= mix(vec3(1.46, 1.28, 1.04), vec3(1.08, 1.24, 0.86), lush) * (0.86 + 0.28 * c);
    float bare = smoothstep(0.46, 0.74, plan.r + (b - 0.5) * 0.34 + (c - 0.5) * 0.34 + (d - 0.5) * 0.24 + 0.10 - l * 1.6); vec3 soil = texture2D(tSoil, g * 0.41).rgb * mix(vec3(0.92, 0.88, 0.92), vec3(0.62, 0.62, 0.70), plan.b * 0.8 + 0.2 * a);
    t = mix(t, soil * (0.9 + 0.3 * d), bare); vec4 f = fallen(g, plan.g * (0.70 + 1.1 * c), px); t = f.a > 0.0 ? mix(t, f.rgb, f.a) : t * (1.0 + 0.45 * f.a); diffuseColor.rgb = t;
  } else {                                                                      // a hedge or a bush cut to a shape: leaves, whichever way the face looks
    vec3 m = abs(inverseTransformDirection(normalize(vNormal), viewMatrix)), dx = dFdx(vWp), dy = dFdy(vWp); bool top = m.y > max(m.x, m.z), side = m.x > m.z; vec2 q = top ? vWp.xz : side ? vWp.zy : vWp.xy, qx = top ? dx.xz : side ? dx.zy : dx.xy, qy = top ? dy.xz : side ? dy.zy : dy.xy;
    diffuseColor.rgb = textureGrad(tMass, q * 1.15, qx * 1.15, qy * 1.15).rgb * (1.10 + 0.6 * gN(q * 5.3)) * vec3(1.75, 1.62, 1.35);
  }
#elif defined( LIES_YARD )
  if (gLie > 0.8) {
    vec3 plan = texture2D(tPlan, (g - uPlan.xy) * uPlan.zw).rgb; float a = gN(g * 0.27 + 3.0), b = gN(g * 1.1), c = gN(g * 4.3 + 7.0), d = gN(g * 13.0); vec3 t = diffuseColor.rgb; float l = dot(t, vec3(0.3, 0.6, 0.1));
    float moss = smoothstep(0.52, 0.92, plan.b * 0.75 + (a - 0.5) * 0.35 + (b - 0.5) * 0.45 + (c - 0.5) * 0.30 + 0.16 - l * 0.9); t = mix(t, vec3(0.085, 0.105, 0.045) * (0.6 + 0.9 * d) + t * 0.18, moss * 0.62);      // (it takes to the joints first: they are the dark of the picture)
    t *= mix(1.10, 0.78, smoothstep(0.30, 0.75, a * 0.5 + b * 0.3 + plan.b * 0.35)); vec4 f = fallen(g, plan.g * (0.4 + 0.8 * b), px); t = f.a > 0.0 ? mix(t, f.rgb, f.a) : t * (1.0 + 0.40 * f.a); diffuseColor.rgb = t;
  }
#elif defined( LIES_ROOF )
  {                                                                             // (the map's red says how old its tiles look)
    float age = texture2D(tPlan, (g - uPlan.xy) * uPlan.zw).r; vec2 q = vMapUv * vec2(1.28, 1.26); vec3 w = vWp * 0.37; float a = gN(w.xz + w.y * 1.7), b = gN(w.xz * 3.1 + 11.0 + w.y * 4.0), c = gN(vec2(q.x * 5.2, q.y * 0.55) + a * 2.0), d = gN(vWp.xz * 9.0 + vWp.y * 7.0); vec3 t = diffuseColor.rgb; float l = dot(t, vec3(0.3, 0.6, 0.1));
    float run = smoothstep(0.52, 0.82, c * 0.6 + a * 0.30 + b * 0.20); t *= mix(vec3(1.0), vec3(0.50, 0.50, 0.52), run * (0.35 + 0.55 * age)); t = mix(t, l * vec3(1.22, 1.10, 0.88), clamp(age * 0.72 + 0.30 * (a - 0.45), 0.0, 0.92)); float spot = smoothstep(0.60, 0.80, d * 0.55 + b * 0.55); t = mix(t, vec3(0.215, 0.215, 0.180) * (0.7 + 0.6 * d), spot * (0.12 + 0.50 * age)); diffuseColor.rgb = t;
  }
#elif defined( LIES_STONE )
  {
    vec3 m = inverseTransformDirection(normalize(vNormal), viewMatrix); float along = dot(vWp.xz, normalize(vec2(-m.z, m.x) + 1e-4)), up = vWp.y; float a = gN(g * 0.55 + up * 0.6), b = gN(vec2(along * 6.0, up * 0.55) + a * 3.0), c = gN(g * 5.0 + up * 5.3), d = gN(g * 17.0 + up * 15.0); vec3 t = diffuseColor.rgb;
    float top = smoothstep(0.55, 0.95, m.y), black = top * smoothstep(0.42, 0.78, a * 0.45 + c * 0.40 + d * 0.22) + (1.0 - top) * smoothstep(0.55, 0.86, b * 0.62 + a * 0.30 + d * 0.12); t *= mix(vec3(1.0), vec3(0.40, 0.42, 0.39), black * 0.42); float low = 1.0 - smoothstep(0.0, 0.42, up - uFloor + 0.35); t = mix(t, t * vec3(0.60, 0.68, 0.48), low * (0.35 + 0.65 * c) * 0.8); diffuseColor.rgb = t;
  }
#endif
}
`;
