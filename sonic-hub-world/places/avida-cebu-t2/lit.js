/* The studio's own light. How the daylight of its one window and each of its lamps fall on everything in it was worked out beforehand
   (data/light: rays followed from surface to surface, a few hundred for every point) and is kept in world/avida-cebu-t2/: light.json says
   where things lie, light-<lamp>.webp holds one lamp's light each — on the flat parts of the room (its charts) and the creased top of his
   sheet, on every point of the other cloth, and at the points of a grid in the air for all the rest, there with the way most of it comes
   from — and light-colour.webp what colour each is, which changes slowly from place to place; open.bin, for every point of all the rest at each hour, how much
   of that light in the air comes to it (little under the table, less where two things meet). An hour burns some of them;
   what they give is added up here and laid on the room's materials. Everything shiny mirrors the room itself, drawn once an hour from its
   middle. Until the light is here, and in the animated look, the engine's own lamps light the room (engine/light.js).
   Nothing is made when this file is read. */
import * as THREE from 'three';
import { W, H, DK, LEFT, WIN, BED, TABLE, LAMP, SHADES, FLUSH } from './plan.js';
import { SPAN, LAID } from './outlook.js';

/* which lamps burn at an hour, how strongly and of what colour: the lamp of woven shades warm, the round light cold and much the weaker (how much of each there is on the walls, the ceiling and the floor of IMG_2815 and IMG_4824: solved from the two
   lamps drawn one by one from where those were taken); by day
   nothing but the window (IMG_4537 to IMG_4539). `out`: what is outside as those that mirror it see it — its strength, and how much of it each part has
   (data/light/bake.py: MUCH), and how much whiter its low sky and its right side are than the telephone drew them; `glass`: the same for a smooth dark pane, which has the
   picture itself in it, its dark end lifted as far as that of the window is from deep in the room (IMG_4538: the trees in the television's screen are as light as those in the window); `flat`: how far the camera evens out light and dark, about `mid`; `sheen`: the colour of what a thing that lies flat mirrors of the window.
   `parts` (the morning): how bright what is outside was in truth, which no picture of it says, a camera that takes the town leaving the sky as dark as that: the land, the sky up to 15° and
   the sky above, each from far left to far right (parted at −45°, −22°, 0°, 22° and 45°), solved from what the walls, the ceiling, the floor and the bed got of each in IMG_4537 to IMG_4539
   (each part by itself through data/light, then the sum that fits the photographs best: some fifteen hundred places); `hue` their colours as light, `seen` the same where they are mirrored (the floor and the table
   have the blue of the high sky in them), `k` their strength there */
export const BURN = {
  sang: { lamps: { sang: [43.4, 38.5, 32.4] }, parts: { of: [[0.016, 0.019, 0.059, 0.099, 0.249, 0.435], [0.079, 0.255, 1.158, 0.45, 0.611, 2.084], [0.126, 0.22, 0.335, 0.707, 1.354, 0.895]], hue: [[1.04, 1, 0.9], [1.01, 1, 0.98], [0.82, 0.99, 1.3]], seen: [[1.05, 1, 0.9], [1.02, 1, 0.96], [0.62, 1, 1.72]], k: 40 }, sheen: [0.68, 1, 1.42], glass: [3.2, 3, 2.5, 0.44], flat: 0.14, mid: 1 },
  chieu: { lamps: { chieu: [43, 43, 45], 'den-may': [3.3, 2.18, 1.16] }, out: [[43, 43, 45], [2, 2.8, 2.8, 2.8, 1, 1]], sheen: [0.9, 1, 1.12], glass: [2.4, 2.4, 2.4, 0.8], flat: 0.2, mid: 1 },
  toi: { lamps: { 'den-may': [28, 16.2, 7], 'den-tron': [15, 35, 48], 'hanh-lang': [8, 3.6, 1.1], dem: [40, 42, 54] }, out: [[18, 22, 37], [1, 1, 1, 1, 1, 1]], glass: [1.6, 1.6, 1.7, 1], flat: 0.2, mid: 0.85, toe: 0.006, vivid: 1.05 },
};

/* the evening he came: only the round light burned, and the telephone took it for white (IMG_4521, IMG_4522, IMG_4526, IMG_4527). `toe`: what is darker than that it let go black; `vivid`: how much more colour it gave to what has any */
const ONE_LAMP = { lamps: { 'den-tron': [106, 111, 113], 'hanh-lang': [9.5, 4.3, 1.2], dem: [30, 31, 40] }, out: [[9, 11, 18], [1, 1, 1, 1, 1, 1]], glass: [0.8, 0.8, 0.85, 1], flat: 0.2, mid: 1, toe: 0.02, vivid: 1.12 };
/** what burns at each hour in a phase (now: phases.js): the lamp of woven shades did not the evening he came; the corridor's light comes in only where the door stands ajar */
export const burnsIn = now => Object.fromEntries(Object.entries(BURN).map(([h, b]) => [h, h === 'toi' && !now.lamp ? { ...ONE_LAMP } : { ...b, lamps: Object.fromEntries(Object.entries(b.lamps).filter(([l]) => l !== 'hanh-lang' || now.ajar)) }]));

/* ── the picture of one lamp's light, read ── */
async function pixels(url) {
  const r = await fetch(url); if (!r.ok) throw new Error(`${url}: ${r.status}`);
  const im = await createImageBitmap(await r.blob(), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), c = document.createElement('canvas'); c.width = im.width; c.height = im.height;
  const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0); im.close && im.close(); return g.getImageData(0, 0, c.width, c.height).data;
}

/* numbers as the card's half floats, a whole list at once (none is large, and what is smaller than a half float can say is nothing) */
function halves(a) { const u = new Uint32Array(a.buffer, a.byteOffset, a.length), q = new Uint16Array(a.length); for (let i = 0; i < u.length; i++) { const f = u[i], m = f & 0x7fffffff; q[i] = m < 0x38800000 ? 0 : ((m - 0x38000000) >> 13) | ((f >> 16) & 0x8000); } return q; }
/* open.bin: three rows of bytes (one an hour), each byte the step from the one before it, deflated */
async function unrolled(url) {
  const r = await fetch(url); if (!r.ok) throw new Error(`${url}: ${r.status}`); const a = new Uint8Array(await new Response((await r.blob()).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()), N = a.length / 3;
  for (let k = 0; k < 3; k++) for (let i = k * N + 1; i < (k + 1) * N; i++) a[i] = (a[i] + a[i - 1]) & 255; return a;
}
const breath = () => new Promise(r => setTimeout(r));                                    // (a long sum in pieces: the page goes on being drawn in between)

/* ── what the room's materials learn ── */
const VERT_HEAD = `
varying vec3 vRoomP;
#ifdef LIT_CHART
attribute vec3 aChart; varying vec3 vChart;
#endif
#if defined(LIT_CLOTH) || defined(LIT_FINE)
attribute vec3 aLit; varying vec3 vLit;
#endif
#ifdef LIT_FINE
attribute float aRim; varying float vRim;
#endif
#ifdef LIT_BACK
attribute vec3 aLitB; varying vec3 vLitB;
#endif
#ifdef LIT_OPEN
attribute vec4 aOpen; uniform vec3 uHour; varying float vOpen;
#endif
`;
const VERT_BODY = `
{ vec4 q = vec4(transformed, 1.0);
#ifdef USE_INSTANCING
  q = instanceMatrix * q;
#endif
  vRoomP = (modelMatrix * q).xyz; }
#ifdef LIT_CHART
vChart = aChart;
#endif
#if defined(LIT_CLOTH) || defined(LIT_FINE)
vLit = aLit;
#endif
#ifdef LIT_FINE
vRim = aRim;
#endif
#ifdef LIT_BACK
vLitB = aLitB;
#endif
#ifdef LIT_OPEN
{ float q = dot(aOpen.xyz, uHour); vOpen = 2.0 * q * q; }
#endif
`;
const FRAG_HEAD = `
uniform float uLit, uMirror, uFlat, uMid, uRef, uToe, uVivid; uniform vec3 uSheen, uHour, uWhite; uniform vec4 uCane; uniform sampler2D tChart, tRoom; uniform highp sampler3D tAirR, tAirG, tAirB; uniform vec3 uAir0, uAirS, uEye0, uBox0, uBox1;
varying vec3 vRoomP;
#ifdef LIT_CHART
varying vec3 vChart;
#endif
#if defined(LIT_CLOTH) || defined(LIT_FINE)
varying vec3 vLit;
#endif
#ifdef LIT_FINE
varying float vRim;
#endif
#ifdef LIT_BACK
varying vec3 vLitB;
#endif
#ifdef LIT_OPEN
varying float vOpen;
#endif
/* what falls on a surface that looks along n, from how much light there is (x) and where most of it comes from (yzw) */
float litBy(vec4 a, vec3 n) { float l = length(a.yzw), r = clamp(l / max(a.x, 1e-6), 0.0, 0.98), q = 0.5 + 0.5 * dot(n, a.yzw / max(l, 1e-6)), p = 1.0 + 2.0 * r, f = (1.0 - r) / (1.0 + r); return a.x * 0.25 * (f + (1.0 - f) * (p + 1.0) * pow(max(q, 0.0), p)); }
/* what a surface at p mirrors along d: the room drawn from its middle, as far off as its walls are */
#ifdef LIT_FINE
/* the picture of the light between its points without the steps of a straight mix (a cubic B-spline in four reads), for what is looked at closely */
vec3 smoothChart(vec2 uv) {
  vec2 s = vec2(textureSize(tChart, 0)), p = uv * s - 0.5, i = floor(p), f = p - i, g = 1.0 - f, a = g * g * g / 6.0, b = (4.0 - 6.0 * f * f + 3.0 * f * f * f) / 6.0, d = f * f * f / 6.0, c = 1.0 - a - b - d, m = a + b, n = c + d, h0 = (i - 0.5 + b / m) / s, h1 = (i + 1.5 + d / n) / s;
  return m.y * (m.x * texture2D(tChart, h0).rgb + n.x * texture2D(tChart, vec2(h1.x, h0.y)).rgb) + n.y * (m.x * texture2D(tChart, vec2(h0.x, h1.y)).rgb + n.x * texture2D(tChart, h1).rgb);
}
#endif
#ifdef LIT_GLASS
uniform sampler2D tView; uniform vec4 uView, uWin, uBars, uDeck; uniform vec3 uBed0, uBed1;
#endif
#ifdef LIT_GLASS
/* (how far off the bed is along d, or nothing) */
float bedAt(vec3 p, vec3 d) { vec3 a = (uBed0 - p) / d, b = (uBed1 - p) / d, n = min(a, b), f = max(a, b); float t0 = max(max(n.x, n.y), n.z), t1 = min(min(f.x, f.y), f.z); return t1 > max(t0, 0.0) ? t0 : -1.0; }
vec3 mirrored(vec3 p, vec3 d, float rough) { vec3 a = (uBox1 - p) / d, b = (uBox0 - p) / d, m = max(a, b); float t = max(min(min(m.x, m.y), m.z), 0.0), k = bedAt(p, d); vec3 h = p + d * (k > 0.0 ? k : t); if (k <= 0.0 && h.z < 0.02 && h.y < ${WIN.y0.toFixed(3)}) h.xy = vec2(max(h.x, ${(BED.x1 + 0.17).toFixed(3)}), max(h.y, 0.15)); return textureCubeUV(tRoom, normalize(h - uEye0), rough).rgb; }          // (where the bed is not in the way of what is mirrored, it is not to be there: from the middle of the room it hides the foot of the window's wall, which is taken from beside it)
/* the laptop's own keys in its dark screen, and the blue mouse beside them (IMG_4538); uDeck: where the middle of its deck is, by day */
vec4 deckIn(vec3 p, vec3 d) {
  if (uDeck.w < 0.5 || d.y > -1e-3) return vec4(0.0); vec3 h = p + d * ((uDeck.y - p.y) / d.y); vec2 l = vec2(uDeck.z - h.z, h.x - uDeck.x), e = fwidth(l) + 1e-5;
  vec2 o = smoothstep(vec2(0.181, 0.1232) + e, vec2(0.181, 0.1232) - e, abs(l)), k = (l - vec2(-0.156, -0.0967)) / vec2(0.01993, 0.0192), g = abs(fract(k) - 0.5), w = e / vec2(0.01993, 0.0192) + 0.02, f = smoothstep(0.43 + w, 0.43 - w, g), i = smoothstep(vec2(0.1533, 0.0635) + e, vec2(0.1533, 0.0635) - e, abs(l - vec2(-0.007, -0.031)));
  vec3 c = mix(vec3(0.1, 0.112, 0.135), mix(vec3(0.012), vec3(0.15, 0.168, 0.2), f.x * f.y), i.x * i.y); float a = o.x * o.y; vec2 q = (l - vec2(-0.294, -0.041)) / vec2(0.033, 0.055); float r = 1.0 - smoothstep(0.8, 1.05, length(q)); return vec4(mix(c, vec3(0.05, 0.1, 0.36), r), max(a, r));
}
#else
vec3 mirrored(vec3 p, vec3 d, float rough) { vec3 a = (uBox1 - p) / d, b = (uBox0 - p) / d, m = max(a, b); float t = max(min(min(m.x, m.y), m.z), 0.0); return textureCubeUV(tRoom, normalize(p + d * t - uEye0), rough).rgb; }
#endif
#ifdef LIT_GLASS
/* the same in a smooth dark pane, where a picture's own sharpness shows: the window with its bars where it hangs in the wall, and through it his picture
   of the city by the way one looks (IMG_4538: the roofs in the television's screen); w: how much of what is mirrored it is */
vec4 windowIn(vec3 p, vec3 d) {
  if (d.z > -1e-3 || uView.x <= 0.0 || bedAt(p, d) > 0.0) return vec4(0.0); vec2 h = (p - d * (p.z / d.z)).xy, e = fwidth(h) + 1e-4; float a = degrees(atan(d.x, -d.z)), up = degrees(asin(clamp(d.y / length(d), -1.0, 1.0)));
  vec2 s = smoothstep(uWin.xz - e, uWin.xz + e, h) * smoothstep(-uWin.yw - e, -uWin.yw + e, -h); float bar = max(smoothstep(-uBars.z - e.y, -uBars.z + e.y, -abs(h.y - uBars.y)), smoothstep(-uBars.w - e.x, -uBars.w + e.x, -abs(h.x - uBars.x)) * step(uBars.y, h.y));
  vec3 c = max(texture2D(tView, vec2(((a + ${LAID.turn.toFixed(3)}) * ${LAID.k.toFixed(5)} - (${SPAN.a0.toFixed(1)})) / ${(SPAN.a1 - SPAN.a0).toFixed(1)}, ((up + ${LAID.tilt.toFixed(3)} * cos(radians(a))) * ${LAID.k.toFixed(5)} - (${SPAN.e0.toFixed(1)})) / ${(SPAN.e1 - SPAN.e0).toFixed(1)})).rgb, vec3(1e-4)); c = mix(pow(c, vec3(uView.w)), c * pow(dot(c, vec3(0.3, 0.5, 0.2)), uView.w - 1.0), 0.6);
  return vec4(mix(c, vec3(0.05), bar) * uView.rgb, s.x * s.y);
}
#endif
`;
const GLINTS = `
#ifdef LIT_GLINT
uniform vec4 uBulb[7]; uniform vec3 uBulbC[2];
/* the lamps in what is shiny. The picture of the room that things mirror has them no brighter than white paint, and they are many times that: here each is a
   small ball where it hangs (the six shades, brighter from below than from the side but for the one without its glass; the round light), its gleam
   laid over the rest (what is duller spreads it so wide that the picture of the room has enough of it: the fridge's top in IMG_4521). own: the light that was worked out for this place; where it is less than what the lamps would send there, something stands between */
vec3 glints(vec3 p, vec3 n, vec3 flat_, vec3 v, float rough, vec3 f0, vec3 own) {
  float a0 = rough * rough, nv = max(dot(n, v), 0.05); vec3 sum = vec3(0.0), come = vec3(0.0), y = vec3(0.3, 0.5, 0.2);
  for (int i = 0; i < 7; i++) {
    vec3 l = uBulb[i].xyz - p; float d2 = dot(l, l), d = sqrt(d2); l /= d; vec3 e = (i < 6 ? uBulbC[0] : uBulbC[1]) * uBulb[i].w * mix(i == 3 ? 1.0 : 0.22, 1.0, smoothstep(0.55, 0.85, l.y)) / d2;
    float nl = dot(n, l); come += e * max(dot(flat_, l), 0.0); if (nl <= 0.0) continue;
    float a = min(a0 + 0.025 / d, 1.0), aa = a * a, nh = dot(n, normalize(l + v)), q = nh * nh * (aa - 1.0) + 1.0; sum += e * nl * aa / (3.14159 * q * q) * 0.5 / mix(2.0 * nl * nv, nl + nv, a) * (f0 + (1.0 - f0) * pow(1.0 - max(dot(v, normalize(l + v)), 0.0), 5.0));
  }
  return min(sum, vec3(60.0)) * smoothstep(0.4, 0.9, dot(own, y) / max(dot(come, y), 1e-6));
}
#endif
`;
const FRAG_LIT = `
if (uLit > 0.5) {
  vec3 nW = inverseTransformDirection(normal, viewMatrix), nG = inverseTransformDirection(nonPerturbedNormal, viewMatrix), q = (vRoomP + nG * 0.045 - uAir0) * uAirS;
  vec4 aR = texture(tAirR, q), aG = texture(tAirG, q), aB = texture(tAirB, q);
  vec3 air = vec3(litBy(aR, nW), litBy(aG, nW), litBy(aB, nW)), own = air;
#ifdef LIT_THIN                                                                       // (clear film and a bottle: the light from behind comes through)
  own = air = max(air, 0.85 * vec3(litBy(aR, -nW), litBy(aG, -nW), litBy(aB, -nW)));
#endif
#ifdef LIT_OPEN
  own *= vOpen;
  { vec3 d = vRoomP - uCane.xyz; if (uCane.w > 0.0 && dot(d, d) < 0.16) own = max(own, uCane.w * air) * vec3(1.02, 0.87, 0.6); }          // (the cane round the bulbs: some of their light goes through it, and from stick to stick, more golden each time)
#endif
#if defined(LIT_CHART) || defined(LIT_CLOTH)
  vec4 aM = (aR + aG + aB) / 3.0; float turn = clamp(litBy(aM, nW) / max(litBy(aM, nG), 1e-5), 0.35, 1.9);
#endif
#ifdef LIT_CHART
  #ifdef LIT_FINE
  own = mix(smoothChart(vChart.xy) * pow(turn, 0.35), vLit * turn, vRim);             // (its creases are in the light already, but for their finest; at its rim it goes over into the sides', which is kept by the point)
  #else
  if (vChart.z > 0.995) own = texture2D(tChart, vChart.xy).rgb * turn;
  #endif
#endif
#ifdef LIT_CLOTH
  own = vLit;
  #ifdef LIT_BACK
  own = gl_FrontFacing == LIT_FRONT ? vLit + vLitB * LIT_BACK : vLitB + vLit * LIT_BACK;
  #endif
  own *= turn;
#endif
#ifdef LIT_FADE                                                                       // (a picture of cloth has some of the light in it that it was taken in: in another light its colours are the cloth's alone, and its folds are drawn less)
  { const vec3 y = vec3(0.3, 0.5, 0.2); material.diffuseColor = mix(LIT_FADE * pow(dot(material.diffuseColor, y) / dot(LIT_FADE, y), dot(uHour, vec3(1.0, 0.6, 0.5))), material.diffuseColor, uHour.x); }
#endif
#ifdef LIT_DAY                                                                        // (what the telephone made lighter or greyer by day than under the lamps)
  material.diffuseColor *= mix(vec3(1.0), LIT_DAY, uHour.x);
#endif
  float bright = dot(own, vec3(0.3, 0.5, 0.2)), even = pow(max(dot(vec3(litBy(aR, nG), litBy(aG, nG), litBy(aB, nG)), vec3(0.3, 0.5, 0.2)), 2e-3) / uMid, -uFlat);          // (by the light round about, so that folds and the dark under things keep theirs)
  irradiance = own * even; iblIrradiance = vec3(0.0);
  vec3 rW = inverseTransformDirection(reflect(-geometryViewDir, normal), viewMatrix); float sleek = material.roughness;
#ifdef LIT_DULL                                                                       // (paint with a trace of gloss: along it one sees the window lie in it, from before it nothing: IMG_4538 beside IMG_4532)
  sleek = mix(sleek, LIT_DULL, smoothstep(0.35, 0.8, dot(normal, geometryViewDir)));
#endif
#ifndef LIT_LOW
  rW = normalize(mix(rW, nW, sleek * sleek));
#endif
  float seen = clamp(bright / uRef, 0.0, 1.1);                                        // (in a dark corner there is less to mirror than in the middle)
  radiance = mirrored(vRoomP, rW, sleek);
#ifdef LIT_LOW                                                                        // (what a dull floor mirrors is drawn out towards one: it looks lower than a mirror would)
  radiance = mix(radiance, mirrored(vRoomP, normalize(rW - nW * dot(rW, nW) * LIT_LOW), material.roughness), 0.5);
#endif
#ifdef LIT_DULL                                                                       // (towards evening the window's pane is brighter beside the room than by day; on paint that would be a hole of white)
  radiance *= mix(1.0, 0.45, uHour.y);
#endif
  vec2 fab = DFGApprox(normal, geometryViewDir, material.roughness); float gloss = mix(LIT_SHINE, LIT_NIGHT, uHour.z), gleam = gloss > 1.0 ? (gloss * 0.04 * fab.x + fab.y) / (0.04 * fab.x + fab.y) : gloss;          // (a gloss above plastic's is one seen from before it: along a surface all of them mirror alike)
  radiance *= uMirror * gleam * seen * even * mix(vec3(1.0), uSheen, smoothstep(0.5, 0.9, nG.y) * smoothstep(0.0, 0.35, -rW.z));          // (what lies flat has the sky in it, and by day that is blue: IMG_4538, IMG_4539)
#ifdef LIT_GLINT
  if (uMirror > 0.5 && uBulbC[0].x + uBulbC[1].x > 0.0) reflectedLight.directSpecular +=          // (not while the picture is drawn that things mirror)
    glints(vRoomP, nW, nG, inverseTransformDirection(geometryViewDir, viewMatrix), material.roughness, material.specularColor, own) * gloss * even * (1.0 - smoothstep(0.24, 0.44, material.roughness));
#endif
#ifdef LIT_GLASS
  { vec3 r = inverseTransformDirection(reflect(-geometryViewDir, normal), viewMatrix); vec4 w = windowIn(vRoomP, r), k = deckIn(vRoomP, r); radiance = mix(mix(radiance, w.rgb, w.w), k.rgb, k.w); }
#endif
}
`;
/* the picture's own hand on it: what is very dark let go, what has a colour given a little more of it */
const FRAG_END = `
#ifdef LIT_FILM                                                                       // (clear film: one sees through it, but not through what gleams on it)
if (uLit > 0.5) diffuseColor.a += (1.0 - diffuseColor.a) * 0.9 * smoothstep(0.25, 1.8, dot(totalSpecular, vec3(0.3, 0.5, 0.2)) / max(dot(totalDiffuse, vec3(0.3, 0.5, 0.2)), 1e-5));
#endif
if (uLit > 0.5) { outgoingLight *= uWhite; float l = dot(outgoingLight, vec3(0.3, 0.5, 0.2)); outgoingLight = max(vec3(0.0), mix(vec3(l), outgoingLight, uVivid)) * (l * l + 1e-9) / (l * l + uToe * uToe + 1e-9); }
`;
const CH = THREE.ShaderChunk;
/* how light becomes a picture: as his telephone did it, read off the walls, the ceiling and the bed in IMG_4538 and IMG_4539 beside the light worked out for them — no hard
   fall into black at the dark end (what is black in the room keeps its shape), the colour of a dim thing kept, a long soft end where it is bright, over all of it the faint veil a lens lays on a picture with a window in it, and a trace of its grain (which also hides the steps between one grey and the next on a wide wall) */
const FILM = 'vec3 CustomToneMapping( vec3 color ) { color *= toneMappingExposure; vec3 x = color * ( 2.25 * pow( max( dot( color, vec3( 0.3, 0.5, 0.2 ) ), 1e-6 ), 0.3 ) ); x = x / ( 1.0 + 0.8 * x ) + 0.002; float n = fract( sin( dot( gl_FragCoord.xy, vec2( 12.9898, 78.233 ) ) ) * 43758.5453 ) - 0.5; return clamp( x * ( 1.0 + 0.034 * n ) + 0.0006 * n, 0.0, 1.0 ); }';
/** three's own lighting, only where the room's is not there yet */
const BEGIN = (() => { const s = CH.lights_fragment_begin, a = s.indexOf('#if ( NUM_POINT_LIGHTS > 0 )'), b = s.indexOf('#if defined( RE_IndirectDiffuse )'); if (a < 0 || b < 0) return null; return s.slice(0, a) + 'if (uLit < 0.5) {\n' + s.slice(a, b) + '}\n' + s.slice(b); })();

export function createLight(scene, renderer, at, now) {
  const burns = burnsIn(now);
  if (!CH.tonemapping_pars_fragment.includes(FILM)) CH.tonemapping_pars_fragment = CH.tonemapping_pars_fragment.replace(/vec3 CustomToneMapping\s*\(\s*vec3 color\s*\)\s*\{[^}]*\}/, FILM);
  const plainFilm = renderer.toneMapping;
  const U = { uLit: { value: 0 }, uMirror: { value: 0 }, uFlat: { value: 0 }, uMid: { value: 1 }, uRef: { value: 1 }, uToe: { value: 0 }, uVivid: { value: 1 }, uSheen: { value: new THREE.Vector3(1, 1, 1) }, uHour: { value: new THREE.Vector3(1, 0, 0) }, uWhite: { value: new THREE.Vector3(1, 1, 1) }, uCane: { value: new THREE.Vector4(LAMP[0], H - 0.21, LAMP[1], 0) }, tChart: { value: null }, tRoom: { value: null }, tView: { value: null }, uView: { value: new THREE.Vector4() }, uDeck: { value: new THREE.Vector4(2.7805, TABLE.h + 0.0184, 3.0455, 0) }, uBed0: { value: new THREE.Vector3(BED.x0, 0, BED.z0) }, uBed1: { value: new THREE.Vector3(BED.x1 - 0.05, BED.top - 0.05, BED.z1) }, uWin: { value: new THREE.Vector4(WIN.x0 + 0.056, WIN.x1 - WIN.frame, WIN.y0 + WIN.frame, WIN.y1 - 0.035) }, uBars: { value: new THREE.Vector4(WIN.mid - 0.0165, WIN.transom, 0.036, 0.0445) }, tAirR: { value: null }, tAirG: { value: null }, tAirB: { value: null }, uAir0: { value: new THREE.Vector3() }, uAirS: { value: new THREE.Vector3() }, uEye0: { value: new THREE.Vector3(2.38, 1.24, 2.62) }, uBox0: { value: new THREE.Vector3(LEFT, 0, 0) }, uBox1: { value: new THREE.Vector3(W, H, DK) }, uBulb: { value: [...SHADES.map(([x, y, z], i) => new THREE.Vector4(LAMP[0] + x, y + 0.03, LAMP[1] + z, i === 3 ? 0.11 : 0.15)), new THREE.Vector4(FLUSH[0] - 0.03, H - 0.115, FLUSH[1], 0.2)] }, uBulbC: { value: [new THREE.Vector3(), new THREE.Vector3()] } };
  let info = null, opened = null, gone = false, air = null, chart = null, mirror = null, cube = null, hour = null, laid = null, by = null; const layers = {}, sums = {}, cloths = [], made = [], olds = new Map();
  const layer = n => layers[n] || (layers[n] = pixels(at(`light-${n}.webp`)));

  /** a material taught the room's light. `shine`, `night`: how much it mirrors beside smooth plastic, by day (when what shines has the window in it, brighter than the picture
      of the room can hold it) and at night (no more than plastic, unless it says so: the wardrobe in IMG_4521 to IMG_4527 beside IMG_4539). kind: '' (the air's alone), 'chart', 'fine' (the top of the sheet), 'cloth', 'back' (cloth light comes through) */
  function teach(m, kind, flip, open) {
    const own = m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile ? m.onBeforeCompile : null, shine = m.userData.shine ?? 1, through = m.userData.through ?? 0.12, glass = !!m.userData.glass, thin = !!m.userData.clear, fade = m.userData.fade, day = m.userData.day, night = m.userData.night ?? Math.min(shine, 1), defs = `#define LIT_SHINE ${(+shine).toFixed(4)}\n#define LIT_NIGHT ${(+night).toFixed(4)}\n` + (glass ? '#define LIT_GLASS\n' : '') + (thin ? '#define LIT_THIN\n' : '') + (m.transparent && !m.userData.lamp && m.opacity < 0.6 ? '#define LIT_FILM\n' : '') + (m.roughness < 0.44 && !m.userData.lamp && m.blending !== THREE.AdditiveBlending ? '#define LIT_GLINT\n' : '') + (fade ? `#define LIT_FADE vec3(${fade.map(v => (+v).toFixed(3)).join(', ')})\n` : '') + (day ? `#define LIT_DAY vec3(${day.map(v => (+v).toFixed(3)).join(', ')})\n` : '') + (m.userData.low ? `#define LIT_LOW ${(+m.userData.low).toFixed(3)}\n` : '') + (m.userData.dull ? `#define LIT_DULL ${(+m.userData.dull).toFixed(3)}\n` : '') + (open ? '#define LIT_OPEN\n' : '') + (kind === 'chart' || kind === 'fine' ? '#define LIT_CHART\n' + (kind === 'fine' ? '#define LIT_FINE\n' : '') : kind ? '#define LIT_CLOTH\n' : '') + (kind === 'back' ? `#define LIT_BACK ${(+through).toFixed(4)}\n#define LIT_FRONT ${flip ? 'false' : 'true'}\n` : '');
    m.onBeforeCompile = (s, r) => {
      if (own) own.call(m, s, r);
      if (/#define TOON/.test(s.fragmentShader) || !/USE_ENVMAP|ENVMAP|envmap_physical/.test(s.fragmentShader)) return;          // (the animated look draws the same things its own way)
      Object.assign(s.uniforms, U);
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + defs + VERT_HEAD).replace('#include <project_vertex>', '#include <project_vertex>\n' + VERT_BODY);
      s.fragmentShader = s.fragmentShader.replace('#include <clipping_planes_pars_fragment>', '#include <clipping_planes_pars_fragment>\n' + defs + FRAG_HEAD + GLINTS).replace('#include <lights_fragment_begin>', BEGIN).replace('#include <lights_fragment_maps>', 'if (uLit < 0.5) {\n' + CH.lights_fragment_maps + '\n}\n' + FRAG_LIT).replace('#include <opaque_fragment>', FRAG_END + '#include <opaque_fragment>');
    };
    m.customProgramCacheKey = () => `lit ${kind}${flip ? 1 : 0} ${shine} ${night} ${through} ${glass ? 1 : 0}${thin ? 1 : 0}${fade ? fade.join() : ''}${open ? 1 : 0} ${m.userData.low || 0} ${m.userData.dull || 0} ${day ? day.join() : ''} ${/LIT_FILM/.test(defs) ? 'f' : ''}${/LIT_GLINT/.test(defs) ? 'g' : ''}`; m.needsUpdate = true; return m;
  }

  /** (`near`: a skin that bends away from a flat part by no more than that, and has its light) */
  /** where the flat parts of a mesh lie in the charts' picture: for each point its place there and 1, for what lies on no chart 0. A
      triangle lies on the chart of its plane that it shares the most of */
  function chartsOf(g, near) {
    const C = info.charts, [W, H] = [info.size[0], info.vol.y], p = g.attributes.position.array, n = g.attributes.normal.array, ix = g.index.array, N = p.length / 3, a = new Float32Array(N * 3), of = new Int16Array(N).fill(-1); let any = false;
    if (!by) { by = [[], [], [], [], [], [], []]; C.forEach((c, k) => { if (k === info.fine) return; const ax = [9, 10, 11].findIndex(i => Math.abs(c[i]) > 0.99999); by[ax < 0 ? 6 : ax * 2 + (c[9 + ax] < 0 ? 1 : 0)].push(k); }); }
    const sum = near ? new Map() : null; let only = -1;                                       // (a skin lies on one chart, the one it shares the most of: found in a first round)
    for (let turn = near ? 0 : 1; turn < 2; turn++) { if (turn && near) { let m = 0; for (const [q, v] of sum) if (v > m) { m = v; only = q; } if (only < 0) return null; } for (let k = 0; k < ix.length; k += 3) {
      const i0 = ix[k], i1 = ix[k + 1], i2 = ix[k + 2], nx = n[i0 * 3], ny = n[i0 * 3 + 1], nz = n[i0 * 3 + 2];
      if (!near && nx * n[i1 * 3] + ny * n[i1 * 3 + 1] + nz * n[i1 * 3 + 2] < 0.9998 || nx * n[i2 * 3] + ny * n[i2 * 3 + 1] + nz * n[i2 * 3 + 2] < 0.9998) continue;
      const sure = near ? 0.9 : 0.9999, ax = Math.abs(nx) > sure ? 0 : Math.abs(ny) > sure ? 1 : Math.abs(nz) > sure ? 2 : -1, list = ax < 0 ? by[6] : by[ax * 2 + ((ax === 0 ? nx : ax === 1 ? ny : nz) < 0 ? 1 : 0)]; let best = -1, most = 0;
      for (const q of list) {
        if (only >= 0 && q !== only) continue; const c = C[q]; if (ax < 0 && c[9] * nx + c[10] * ny + c[11] * nz < 0.9998) continue; if (Math.abs(c[9] * p[i0 * 3] + c[10] * p[i0 * 3 + 1] + c[11] * p[i0 * 3 + 2] - c[12]) > (near || 0.0024)) continue;
        let u0 = 1e9, u1 = -1e9, v0 = 1e9, v1 = -1e9; for (const i of [i0, i1, i2]) { const x = p[i * 3] - c[0], y = p[i * 3 + 1] - c[1], z = p[i * 3 + 2] - c[2], u = x * c[3] + y * c[4] + z * c[5], v = x * c[6] + y * c[7] + z * c[8]; if (u < u0) u0 = u; if (u > u1) u1 = u; if (v < v0) v0 = v; if (v > v1) v1 = v; }
        const w = Math.min(u1, (c[17] - 1) * c[13] + 0.03) - Math.max(u0, -0.03), h = Math.min(v1, (c[18] - 1) * c[14] + 0.03) - Math.max(v0, -0.03); if (w > 0 && h > 0 && !turn) sum.set(q, (sum.get(q) || 0) + w * h); if (w > 0 && h > 0 && w * h > most) { most = w * h; best = q; }
      }
      if (best < 0 || !turn) continue; if (of[i0] >= 0 && of[i0] !== best || of[i1] >= 0 && of[i1] !== best || of[i2] >= 0 && of[i2] !== best) continue;
      const c = C[best]; any = true; for (const i of [i0, i1, i2]) { of[i] = best; const x = p[i * 3] - c[0], y = p[i * 3 + 1] - c[1], z = p[i * 3 + 2] - c[2]; a[i * 3] = (c[15] + 0.5 + (x * c[3] + y * c[4] + z * c[5]) / c[13]) / W; a[i * 3 + 1] = (c[16] + 0.5 + (x * c[6] + y * c[7] + z * c[8]) / c[14]) / H; a[i * 3 + 2] = 1; }
    } }
    if (!any) return null;
    /* the rounded edge next to a flat part shares some of its points: the others are laid on the same chart's plane, marked as not on it */
    for (let k = 0; k < ix.length; k += 3) { const q = Math.max(of[ix[k]], of[ix[k + 1]], of[ix[k + 2]]); if (q < 0) continue; const c = C[q]; for (const i of [ix[k], ix[k + 1], ix[k + 2]]) if (of[i] < 0 && !a[i * 3]) { const x = p[i * 3] - c[0], y = p[i * 3 + 1] - c[1], z = p[i * 3 + 2] - c[2]; a[i * 3] = (c[15] + 0.5 + (x * c[3] + y * c[4] + z * c[5]) / c[13]) / W; a[i * 3 + 1] = (c[16] + 0.5 + (x * c[6] + y * c[7] + z * c[8]) / c[14]) / H; } }
    return a;
  }

  /** the top of his sheet on its own chart: each point where it lies, seen from above */
  function onSheet(g) { const c = info.charts[info.fine], p = g.attributes.position.array, a = new Float32Array(p.length); for (let i = 0; i < p.length; i += 3) { a[i] = (c[15] + 0.5 + (p[i] - c[0]) / c[13]) / info.size[0]; a[i + 1] = (c[16] + 0.5 + (p[i + 2] - c[2]) / c[14]) / info.vol.y; a[i + 2] = 1; } return a; }

  /** how near each point of a piece of a sheet is to the piece's rim: 1 on it, 0 four cells in */
  function rimOf(g, nu, nv) {
    const W = nu + 1, N = W * (nv + 1), n = new Uint8Array(N), a = new Float32Array(N), ix = g.index.array; for (const i of ix) n[i]++; for (let i = 0; i < N; i++) a[i] = n[i] < 6 ? 1 : 0;
    for (let k = 1; k < 4; k++) { const was = a.slice(), v = 1 - k / 4; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const o = j * W + i; if (was[o]) continue; if (i && was[o - 1] || i < nu && was[o + 1] || j && was[o - W] || j < nv && was[o + W]) a[o] = v; } } return a;
  }

  /** all that is neither cloth nor a lamp nor glass nor many of a kind: each mesh with a name that is the same in every build of the same room (data/light says for each of its points how
      much of the light in the air comes to it) */
  function pieces(roots) {
    const out = []; for (const r of roots) r.traverse(o => {
      const g = o.geometry, m = o.material; if (!o.isMesh || !m || !m.isMeshStandardMaterial || !g.index || o.isInstancedMesh || o.userData.sheet || o.userData.near || m.userData.lamp || m.transparent || m.userData.noBake || o.name === 'washing' || (o.parent && o.parent.name === 'hanger')) return;
      const p = g.attributes.position.array, n = p.length / 3; out.push([o, `${o.parent ? o.parent.name : ''}|${m.name || `${m.roughness}/${m.metalness}`}|${n}|${[0, 1, 2, p.length - 3, p.length - 2, p.length - 1].map(i => Math.round(p[i] * 1000)).join(' ')}`]);
    }); return out;
  }

  /** the whole room, once its light is here: every lit thing gets its place in the picture and a material that knows of it */
  function lay(roots) {
    const taught = new Map(), open = new Map(opened ? pieces(roots).map(([o, k]) => [o, info.things && info.things[k]]).filter(q => q[1] !== undefined && q[1] !== null) : []), get = (m, kind, flip, near) => {
      if (m.userData.lamp) { if (!m.userData.lit) { m.userData.lit = true; teach(m, '', false); } return m; }                          // (a lamp's own shade: the page turns it up and down, it stays the one it is)
      const key = m.uuid + kind + flip + !!near; let c = taught.get(key); if (!c) { c = m.clone(); c.userData = { ...m.userData }; if (m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile) c.onBeforeCompile = m.onBeforeCompile; teach(c, kind, flip, near); taught.set(key, c); made.push(c); } return c;
    };
    laid = [];
    for (const r of roots) r.traverse(o => {
      if (!o.isMesh || !o.material || !o.material.isMeshStandardMaterial) return; let kind = ''; const g = o.geometry, S = o.userData.sheet && info.sheets[o.userData.sheet];
      if (S && o.userData.fine) { kind = 'fine'; g.setAttribute('aChart', new THREE.BufferAttribute(onSheet(g), 3)); g.setAttribute('aRim', new THREE.BufferAttribute(rimOf(g, S[2], S[3]), 1)); g.setAttribute('aLit', new THREE.BufferAttribute(new Float32Array((S[2] + 1) * (S[3] + 1) * 3), 3)); cloths.push([S, g]); }
      else if (S) { kind = S[4] ? 'back' : 'cloth'; const n = (S[2] + 1) * (S[3] + 1); g.setAttribute('aLit', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); if (S[4]) g.setAttribute('aLitB', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); cloths.push([S, g]); }
      else if (!o.isInstancedMesh && g.index && !o.material.userData.lamp && !o.material.transparent && !(o.parent && o.parent.name === 'hanger')) { const c = chartsOf(g, o.userData.near); if (c) { g.setAttribute('aChart', new THREE.BufferAttribute(c, 3)); kind = 'chart'; } }
      const at0 = open.get(o); if (at0 !== undefined) { const N = opened.length / 3, n = g.attributes.position.count, a = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { a[i * 4] = opened[at0 + i]; a[i * 4 + 1] = opened[N + at0 + i]; a[i * 4 + 2] = opened[2 * N + at0 + i]; } g.setAttribute('aOpen', new THREE.BufferAttribute(a, 4, true)); }
      laid.push([o, o.material, get(o.material, kind, false, at0 !== undefined)]);
    });
  }

  /** one lamp's light on the points of a piece's coarse grid (`at0`: its first, `n` of them): how bright it is round about and its colour, as red, green, blue; [lo, hi]: the brightness's range */
  function broad(px, L, at0, n, k, lo, hi) {
    const [N, rows] = info.nTone, [r0, r1, b0, b1] = info.tone[L], o0 = (Object.keys(info.range).indexOf(L) * rows * 512 + at0) * 4, q = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const r = Math.pow(2, r0 + (r1 - r0) * px[o0 + i * 4] / 255), b = Math.pow(2, b0 + (b1 - b0) * px[o0 + i * 4 + 1] / 255), l = Math.pow(2, lo + (hi - lo) * px[o0 + i * 4 + 2] / 255); q[i * 3] = r * l * k[0]; q[i * 3 + 1] = Math.max(0, 2 - 0.6 * r - 0.4 * b) * l * k[1]; q[i * 3 + 2] = b * l * k[2]; } return q;
  }

  /** an hour's light: its lamps read (or remembered) and added up */
  async function sum(id) {
    if (sums[id]) return sums[id];
    const B = burns[id], names = Object.keys(B.lamps), [tones, ...px] = await Promise.all([layer('colour'), ...names.map(layer)]); if (gone) return null; const [W, H] = info.size, V = info.vol, [nx, ny, nz] = V.n, y1 = V.y, out = new Float32Array(W * y1 * 3), R = new Float32Array(nx * ny * nz * 4), G = new Float32Array(R.length), Bl = new Float32Array(R.length), t = new Float32Array(256), of = (n, st) => Math.ceil((n - 1) / st) + 1;
    for (let L = 0; L < names.length; L++) {
      await breath(); if (gone) return null; const n = names[L], p = px[L], k = B.lamps[n], S = Object.values(info.sheets); let at0 = 0;
      let lo2 = 0, hi2 = 0; const read = i => { let lo, hi; [lo, hi, lo2, hi2] = info.range[n][i]; const m = Math.sqrt(-lo) / (Math.sqrt(-lo) + Math.sqrt(hi)); for (let b = 0; b < 256; b++) { const q = b / 255; t[b] = Math.pow(2, q < m ? lo * Math.pow(1 - q / m, 1.25) : hi * Math.pow((q - m) / (1 - m), 1.25)); } };          // (its steps are finest round 1: data/light/pack.py: byte)
      /* a piece w × h at x0, y0, with the `e` texels round it (which the card mixes in at its edge): the light of the four grid points round it, mixed, and how much brighter or darker it is there */
      const take = (x0, y0, w, h2, st, e) => {
        const gw = of(w, st), gh = of(h2, st), q = broad(tones, n, at0, gw * gh, k, lo2, hi2), row = new Float32Array(gw * 3), I = new Int16Array(w + 2 * e), F = new Float32Array(w + 2 * e); at0 += gw * gh;
        const between = (x, m, g) => { const u = Math.min(Math.max(x, 0), m - 1), i = Math.max(0, Math.min(Math.floor(u / st), g - 2)); return [i, (u - i * st) / Math.max(1, Math.min(st, m - 1 - i * st))]; }; for (let x = -e; x < w + e; x++) { const [i, g] = between(x, w, gw); I[x + e] = i * 3; F[x + e] = g; }
        for (let y = -e; y < h2 + e; y++) {
          if (y0 + y < 0) continue; const [j, f] = between(y, h2, gh), j0 = j * gw * 3, j1 = Math.min(j + 1, gh - 1) * gw * 3; for (let i = 0; i < gw * 3; i++) row[i] = q[j0 + i] + (q[j1 + i] - q[j0 + i]) * f;
          for (let x = -e; x < w + e; x++) { if (x0 + x < 0) continue; const a = I[x + e], b = Math.min(a + 3, gw * 3 - 3), g = F[x + e], d = (y0 + y) * W + x0 + x, l = t[p[d * 4 + 1]], o = d * 3; out[o] += l * (row[a] + (row[b] - row[a]) * g); out[o + 1] += l * (row[a + 1] + (row[b + 1] - row[a + 1]) * g); out[o + 2] += l * (row[a + 2] + (row[b + 2] - row[a + 2]) * g); }
        }
      };
      info.charts.forEach((c, i) => { read(i); take(c[15], c[16], c[17], c[18], info.step[i === info.fine ? 2 : 0], 1); });
      S.forEach((q, i) => { read(info.charts.length + i); for (let f = 0; f <= q[4]; f++) take(q[0] + f * (q[2] + 3), q[1], q[2] + 1, q[3] + 1, info.step[1], 0); }); read(info.charts.length + S.length);
      const st = info.step[3], gx = of(nx, st), gy = of(ny, st), gz = of(nz, st), q = broad(tones, n, at0, gx * gy * gz, k, lo2, hi2), mix = (g, x, y, z) => { const i = Math.min(x / st | 0, gx - 2), j = Math.min(y / st | 0, gy - 2), m = Math.min(z / st | 0, gz - 2), a = Math.min((x - i * st) / Math.min(st, nx - 1 - i * st), 1), b = Math.min((y - j * st) / Math.min(st, ny - 1 - j * st), 1), c = Math.min((z - m * st) / Math.min(st, nz - 1 - m * st), 1); for (let h = 0; h < 3; h++) { const v = (I, J, K) => q[((K * gy + J) * gx + I) * 3 + h], r = K => (v(i, j, K) * (1 - a) + v(i + 1, j, K) * a) * (1 - b) + (v(i, j + 1, K) * (1 - a) + v(i + 1, j + 1, K) * a) * b; g[h] = r(m) * (1 - c) + r(m + 1) * c; } }, g = [0, 0, 0];
      await breath();
      for (let z = 0; z < nz; z++) for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) {
        const a = ((y1 + Math.floor(z / V.per) * (ny + 2) + y) * W + (z % V.per) * (nx + 2) + x) * 4, d = a + V.dy * W * 4, o = (((z * ny) + y) * nx + x) * 4, dx = p[d] / 127.5 - 1, dy = p[d + 1] / 127.5 - 1, dz = p[d + 2] / 127.5 - 1, l = t[p[a + 1]]; mix(g, x, y, z);
        const r = l * g[0], gr = l * g[1], b = l * g[2]; R[o] += r; R[o + 1] += r * dx; R[o + 2] += r * dy; R[o + 3] += r * dz; G[o] += gr; G[o + 1] += gr * dx; G[o + 2] += gr * dy; G[o + 3] += gr * dz; Bl[o] += b; Bl[o + 1] += b * dx; Bl[o + 2] += b * dy; Bl[o + 3] += b * dz;
      }
    }
    await breath(); const m = W * y1, F = new Float32Array(m * 4); for (let i = 0; i < m; i++) { F[i * 4] = out[i * 3]; F[i * 4 + 1] = out[i * 3 + 1]; F[i * 4 + 2] = out[i * 3 + 2]; F[i * 4 + 3] = 1; }
    const e = U.uEye0.value, o = ((Math.round((e.z - V.at[2]) / V.h) * ny + Math.round((e.y - V.at[1]) / V.h)) * nx + Math.round((e.x - V.at[0]) / V.h)) * 4, ref = Math.max(1e-4, 0.25 * (0.3 * R[o] + 0.5 * G[o] + 0.2 * Bl[o]));
    /* (the cloth's own points out of the picture, by where each piece lies in it; the lamps' pictures are not needed again) */
    const cloth = {}; for (const S of Object.values(info.sheets)) cloth[S[0] + ' ' + S[1]] = Array.from({ length: S[4] + 1 }, (_, f) => { const nu = S[2] + 1, nv = S[3] + 1, a = new Float32Array(nu * nv * 3); for (let j = 0; j < nv; j++) { const k = ((S[1] + j) * W + S[0] + f * (nu + 2)) * 3; a.set(out.subarray(k, k + nu * 3), j * nu * 3); } return a; });
    for (const n of names) delete layers[n]; return (sums[id] = { cloth, ref, chart: halves(F), air: [R, G, Bl].map(halves) });
  }

  /* the hour's sums put on the card */
  function show(s, id) {
    U.uFlat.value = burns[id].flat; U.uMid.value = burns[id].mid; U.uToe.value = burns[id].toe || 0; U.uVivid.value = burns[id].vivid || 1; U.uSheen.value.set(...(burns[id].sheen || [1, 1, 1])); U.uHour.value.set(id === 'sang' ? 1 : 0, id === 'chieu' ? 1 : 0, id === 'toi' ? 1 : 0); U.uCane.value.w = burns[id].lamps['den-may'] ? 0.16 : 0; ['den-may', 'den-tron'].forEach((l, i) => U.uBulbC.value[i].set(...(burns[id].lamps[l] || [0, 0, 0])));
    const [W] = info.size, V = info.vol, [nx, ny, nz] = V.n;
    if (!chart) {
      chart = new THREE.DataTexture(s.chart, W, V.y, THREE.RGBAFormat, THREE.HalfFloatType); chart.minFilter = chart.magFilter = THREE.LinearFilter; chart.generateMipmaps = false; chart.flipY = false; U.tChart.value = chart;
      air = s.air.map(a => { const t = new THREE.Data3DTexture(a, nx, ny, nz); t.format = THREE.RGBAFormat; t.type = THREE.HalfFloatType; t.minFilter = t.magFilter = THREE.LinearFilter; t.wrapS = t.wrapT = t.wrapR = THREE.ClampToEdgeWrapping; t.unpackAlignment = 8; return t; }); [U.tAirR.value, U.tAirG.value, U.tAirB.value] = air;
      U.uAirS.value.set(1 / (nx * V.h), 1 / (ny * V.h), 1 / (nz * V.h)); U.uAir0.value.set(V.at[0] - V.h / 2, V.at[1] - V.h / 2, V.at[2] - V.h / 2);
    } else { chart.image.data = s.chart; air.forEach((t, i) => { t.image.data = s.air[i]; }); }
    U.uRef.value = s.ref;
    chart.needsUpdate = true; for (const t of air) t.needsUpdate = true;
    for (const [S, g] of cloths) { const q = s.cloth[S[0] + ' ' + S[1]]; g.attributes.aLit.array.set(q[0]); g.attributes.aLit.needsUpdate = true; if (g.attributes.aLitB) { g.attributes.aLitB.array.set(q[1]); g.attributes.aLitB.needsUpdate = true; } }
  }

  return {
    burns,
    U, pieces, get on() { return U.uLit.value > 0.5; },
    /** the telephone's way of drawing light, or the engine's (the animated look has only that) */
    film(on) { const t = on ? THREE.CustomToneMapping : plainFilm; if (renderer.toneMapping !== t) renderer.toneMapping = t; },
    /** gets the room's light and lays it on what stands under `roots`; resolves to whether it is there */
    async load(roots, id) {
      hour = id; if (!BEGIN || !renderer.capabilities.isWebGL2) return false;
      const r = await fetch(at('light.json')); if (!r.ok) throw new Error('light.json: ' + r.status); info = await r.json(); if (gone) return false;          // (the hour may have been changed meanwhile: setHour)
      if (info.things) try { opened = await unrolled(at('open.bin')); } catch (e) { console.warn('how open the things lie did not come:', e && e.message || e); }
      let s; do { id = hour; s = await sum(id); } while (!gone && id !== hour); if (gone || !s) return false;
      lay(roots); show(s, id);
      const tmp = new THREE.Scene(); for (const [o, , m] of laid) { const q = o.isInstancedMesh ? new THREE.InstancedMesh(o.geometry, m, 1) : new THREE.Mesh(o.geometry, m); q.receiveShadow = o.receiveShadow; q.frustumCulled = false; tmp.add(q); }
      let made_; renderer.toneMapping = THREE.CustomToneMapping; try { made_ = renderer.compileAsync(tmp, new THREE.PerspectiveCamera(), scene); } finally { renderer.toneMapping = plainFilm; }
      try { await made_; } catch { /* they are made when first drawn, then */ }
      if (gone) return false; for (const [o, m0, m] of laid) { if (m0 !== m && !olds.has(m0)) olds.set(m0, 1); o.material = m; } U.uLit.value = 1; return true;
    },
    /** an hour with other lamps burning (for the tools: one lamp by itself beside a photograph) */
    burn(id, b) { burns[id] = { ...burns[id], ...b }; delete sums[id]; return this.setHour(id); },
    async setHour(id) { hour = id; if (!laid) return false; const s = await sum(id); if (gone || !s || hour !== id) return false; show(s, id); return true; },
    /** the room drawn from its middle, for what is shiny; `hide`/`back`: what must not be in it; `view`: the picture of what is outside */
    reflect(hide, back, view) {
      U.tView.value = view || null; U.uView.value.set(...(view ? burns[hour].glass : [0, 0, 0, 1])); U.uDeck.value.setW(hour === 'toi' || !/^(first|winter)$/.test(now.table) ? 0 : 1);
      const old = renderer.getRenderTarget(), was = renderer.toneMapping; if (!cube) cube = new THREE.WebGLCubeRenderTarget(256, { type: THREE.HalfFloatType, generateMipmaps: false }); hide();
      const cam = new THREE.CubeCamera(0.05, 2000, cube); cam.position.copy(U.uEye0.value); U.uMirror.value = 0; U.uWhite.value.set(1, 1, 1); renderer.toneMapping = THREE.NoToneMapping; cam.updateMatrixWorld(true); cam.update(renderer, scene); renderer.toneMapping = was; back();
      const pm = new THREE.PMREMGenerator(renderer), rt = pm.fromCubemap(cube.texture); pm.dispose(); if (mirror) mirror.dispose(); mirror = rt; U.tRoom.value = rt.texture; U.uMirror.value = 1; renderer.setRenderTarget(old);
    },
    dispose() { gone = true; renderer.toneMapping = plainFilm; U.uLit.value = 0; for (const t of [chart, ...(air || []), mirror, cube]) if (t) t.dispose(); for (const m of made) m.dispose(); for (const m of olds.keys()) m.dispose(); },
  };
}
