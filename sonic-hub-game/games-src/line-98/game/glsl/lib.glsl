// What every look has at hand. Lengths are in squares of the board: its first square has its middle at (.5, .5), x runs
// right, y runs down, z comes up out of the table towards the eye. Colours are amounts of light until show().
precision highp float; precision highp int; precision highp sampler3D; precision highp sampler2D;
#define PI 3.14159265
uniform vec2 uRes;                          // the canvas, in its own dots
uniform vec4 uView;                         // where the board begins on it (xy), how many dots a square has (z), dots to a CSS pixel (w)
uniform float uTime, uAir, uDay, uNight;    // uAir: the time of what goes on by itself round the game (leaves, stars, rain), which stands still when the player wants it to. uDay: 0 sunrise, .5 sunset, 1 the next sunrise. uNight: how far the lamps are up
uniform vec3 uSun, uSunCol, uSky;           // the way to the sun, its light, and what comes from all round
uniform vec3 uLampAt, uLampCol;             // the lamp over the table
uniform vec4 uWin;                          // the window's light on the table: its middle, its turn, how far it is drawn out
uniform vec4 uRim;                          // how wide the rim is, how far out the band runs, half the band's width, the corners
uniform vec4 uTray;                         // the dish of the three to come: its middle, half its size
uniform vec3 uPal[7];
uniform vec4 uWave;                         // a look coming in: from where (xy, dots), how far (z), 0 when it is all there (w)
uniform vec4 uTurn;                         // the board turning over: how wide it stands (x, -1 to 1), how far it is lifted (y)
uniform sampler3D uNoise;

float sat(float x) { return clamp(x, 0., 1.); }
vec2 sat(vec2 x) { return clamp(x, 0., 1.); }
vec3 sat(vec3 x) { return clamp(x, 0., 1.); }
float sq(float x) { return x * x; }
mat2 spin(float a) { float c = cos(a), s = sin(a); return mat2(c, s, -s, c); }
float lum(vec3 c) { return dot(c, vec3(.2126, .7152, .0722)); }
// four grains of smooth noise, 0 to 1, each its own
vec4 grain(vec3 p) { vec3 i = floor(p), f = p - i; f = f * f * (3. - 2. * f); return texture(uNoise, (i + f + .5) / 32.); }
vec4 grain(vec2 p, float z) { return grain(vec3(p, z)); }
float fbm(vec3 p) { return grain(p).x * .5 + grain(p * 2.03 + 7.1).y * .25 + grain(p * 4.1 + 3.7).z * .125 + grain(p * 8.3 + 1.3).w * .0625 + .03; }
float fbm(vec2 p, float z) { return fbm(vec3(p, z)); }
float hash(vec2 p) { uvec2 v = uvec2(ivec2(floor(p)) + 32768); v = v * 1664525u + 1013904223u; v.x += v.y * 1664525u; v.y += v.x * 1664525u; v ^= v >> 16u; v.x += v.y * 1664525u; v.y += v.x * 1664525u; v ^= v >> 16u; return float(v.x) * 2.3283064e-10; }
float roundBox(vec2 p, vec2 b, float r) { vec2 q = abs(p) - b + r; return length(max(q, 0.)) + min(max(q.x, q.y), 0.) - r; }
float seg(vec2 p, vec2 a, vec2 b) { vec2 d = b - a; return length(p - a - d * sat(dot(p - a, d) / dot(d, d))); }
mat3 turned(vec4 q) { vec3 a = q.xyz * 2.; vec3 b = a * q.x, c = a * q.y, d = a * q.z, w = a * q.w;
  return mat3(1. - c.y - d.z, b.y + w.z, b.z - w.y, b.y - w.z, 1. - b.x - d.z, c.z + w.x, b.z + w.y, c.z - w.x, 1. - b.x - c.y); }

// light to screen: bright things bend over instead of being cut off, and keep their colour
vec3 show(vec3 c) {
  c = max(c, 0.); vec3 t = (c * (2.51 * c + .03)) / (c * (2.43 * c + .59) + .14);
  float l = max(max(c.r, c.g), c.b), m = (l * (2.51 * l + .03)) / (l * (2.43 * l + .59) + .14);
  t = mix(t, c / max(l, 1e-4) * m, .72);
  return pow(sat(t), vec3(1. / 2.2));
}
// the light that show() turns into this screen colour: for a look that is drawn in screen colours to begin with
vec3 unshow(vec3 s) { vec3 y = pow(sat(s), vec3(2.2)) * .985; float l = max(max(y.r, y.g), max(y.b, 1e-4)); vec3 a = 2.51 - 2.43 * y, b = .03 - .59 * y, c = -.14 * y; vec3 t = (-b + sqrt(max(b * b - 4. * a * c, 0.))) / (2. * a); float A = 2.51 - 2.43 * l, B = .03 - .59 * l, C = -.14 * l, L = (-B + sqrt(max(B * B - 4. * A * C, 0.))) / (2. * A); return mix(t, y / l * L, .72); }
float dither(vec2 px) { return (hash(px) - .5) / 255.; }

// how much of a look that is coming in is there yet, at a dot of the canvas
float come(vec2 px) { if (uWave.w <= 0.) return 1.; vec2 d = px - uWave.xy; float a = atan(d.y, d.x), w = (grain(vec3(cos(a) * 2.2, sin(a) * 2.2, uTime * .8)).x - .5) * uWave.w * 3.; return smoothstep(uWave.z + uWave.w, uWave.z - uWave.w * .2, length(d) + w); }

// what a thing is made of, at a spot
struct Surf { vec3 alb; float gloss; vec2 n; float ao; };

// a ball
struct Ball { vec2 at; float z; float r; int c; float seed; float glow; float fade; mat3 rot; vec2 pull; float fx; float kind; };
//   z: how far it is lifted; glow: 1 while it is picked; fade: how much of it is there; pull: which way and how far it is
//   drawn out; fx: how far gone it is once its line is taken; kind: 0 on the board, 1 one of the small ones to come, 2 in the dish

// how much of the sun gets to a spot. It is worked out once for a picture, coarsely, over the whole window (sunMain), and looked up here
uniform sampler2D uSunMap; uniform vec2 uSunK;
float sunlit(vec2 p) { return texture(uSunMap, (uView.xy + p * uView.z) * uSunK).r; }
// a window's panes, and leaves that stir outside it
float sunAt(vec2 p) {
  vec2 q = spin(-uWin.z) * (p - uWin.xy); q.y /= uWin.w; q.x += 1.6;
  vec2 pane = vec2(8.2, 6.6), b = (.5 - abs(fract(q / pane + .5) - .5)) * pane;             // how far the nearest bar is
  float m = smoothstep(-.12, .34, b.x) * smoothstep(-.12, .34, b.y);
  float d = roundBox(q, pane * vec2(1.5, 1.), .05); m = mix(.30, 1., m) * smoothstep(.22, -.22, d);
  float t = uAir * .30; vec2 sway = vec2(sin(t) + .5 * sin(t * 2.3 + 1.), cos(t * .8)) * .07, v = q + sway * (1. + .25 * q.y);
  vec4 g = grain(vec2(v.x * .62 + v.y * .22, v.y * .40 - v.x * .12), 4.5), h = grain(vec2(v.x * 1.7 + v.y * .9, v.y * .75 - v.x * .5) + sway * 1.5, 9.5);
  float l = g.x * .62 + h.y * .38, near = smoothstep(11., 1., length(q - vec2(-10., -4.5)) * .9);
  return m * mix(1., smoothstep(.60, .42, l), .80 * near);
}
