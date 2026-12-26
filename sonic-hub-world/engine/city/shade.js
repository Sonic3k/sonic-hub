/* The shade of the trees, for city.js: which of the ground (and of the walls' feet) lies under their crowns, and where the sun
   that goes through a crown comes down. The houses' shade is reckoned square by square in the Worker (work.js: lighter); trees it
   left out, and a street under trees lay in full sun. Here the crowns round the walker are laid flat into one picture, SPAN metres
   wide: how much of the morning's sun they take from a spot of ground, how much of the evening's, how much of the sky. What of the
   sun does get through falls in flecks: a second picture, the same for every tree, says where (`fleck`: it lets through just as
   much as the first one says, on the average).

   Shaders that know where in the world they stand call underLeaves(w, n) first; lightOf() then takes off what it found (`leafSun`) and adds what comes through the leaves (`leafGlow`). (These names are in every shader that asks for the city's light, those of other buildings too: nothing there may be called the same.) */
import * as THREE from 'three';

const GROUND = -13.4, SIZE = 512, SPAN = 256, PX = SIZE / SPAN, STEP = 24;
/* how close a crown is (what it takes of the light that goes through it), and from which share of the height it begins, by kind (data/city/make/trees/trees.py) */
const CLOSE = [0.84, 0.90, 0.82, 0.74, 0.60, 0.82, 0.78, 0.58, 0.80, 0.36, 0.62, 0.92, 0.45, 0.60, 0.55, 0.90, 0.80, 0.45, 0.30, 0.80, 0.80], BARE = [0.36, 0.34, 0.34, 0.34, 0.50, 0.28, 0.45, 0.25, 0.30, 0.72, 0.50, 0.28, 0.40, 0.55, 0.16, 0.26, 0.40, 0.45, 0.80, 0.42, 0.42];

export const SHADE = /* glsl */`
uniform sampler2D tLeafMap, tLeafGaps; uniform vec4 uLeafAt; uniform vec2 uLeafWayA, uLeafWayB; vec3 leafSun = vec3(1.0), leafGlow = vec3(0.0);
vec4 leafShare(vec2 g) { vec2 u = (g - uLeafAt.xy) * uLeafAt.z, e = smoothstep(vec2(0.0), vec2(0.05), u) * smoothstep(vec2(1.0), vec2(0.95), u); return texture(tLeafMap, u) * (e.x * e.y); }
/** the sun on a spot of which the leaves keep the share c: 1 in a fleck, 0 between; from afar what that comes to */
float leafFleck(vec2 g, float c, float even) {
  vec2 bend = (vec2(texture(tLeafGaps, g / 23.0).g, texture(tLeafGaps, g.yx / 19.0 + 0.37).g) - 0.5) * 0.34; float f = max(length(dFdx(g)), length(dFdy(g))), n = texture(tLeafGaps, g / 2.1 + bend).r, m = texture(tLeafGaps, mat2(0.80, 0.60, -0.60, 0.80) * g / 4.7 - bend).r;
  float open = clamp(c + (texture(tLeafGaps, g / 11.0 + 0.71).g - 0.5) * 0.9 * c * (1.6 - c), 0.0, 1.0), o = sqrt(open);        // (a crown is not as thick everywhere: here a place in the shade, there one where much comes through)
  float lit = 1.0 - (1.0 - smoothstep(o - 0.20, o + 0.18, n)) * (1.0 - 0.88 * smoothstep(o - 0.30, o + 0.24, m));                 // (two sorts of them, each over its share of the ground: small ones with an edge, from the leaves low down, and broad soft ones from holes high up)
  return mix(1.0, mix(lit * 0.92, 1.0 - open, max(even, smoothstep(0.04, 0.22, f))), smoothstep(0.0, 0.16, c));                       // (no leaves above: no flecks)
}
void underLeaves(vec3 w, vec3 n) {
  if (uLeafAt.w < 0.5) return; float y = w.y - (${GROUND.toFixed(1)}), a = 1.0, b = 1.0, up = smoothstep(12.0, 5.0, y), even = (1.0 - smoothstep(0.2, 0.6, n.y)) * smoothstep(0.55, 0.30, y); vec4 s = leafShare(w.xz + n.xz * 1.6);      // (even: on a kerb's upright face the flecks would be drawn out to slanting streaks)
  bool wall = abs(n.y) < 0.45; vec2 along = vec2(w.x * n.z - w.z * n.x, w.y) * 0.8; if (wall) even = max(even, 0.56);         // (on a wall, a signboard, a figure the flecks are round too, laid down from above they came out as rows of dashes; and softer than on the ground, for the leaves they come through are farther off)
  if (uSunA.r > 0.0) { vec2 g = w.xz + uLeafWayA * y; a = leafFleck(wall ? along : g, leafShare(g).r * up, even); } else if (uSunB.r > 0.0) { vec2 g = w.xz + uLeafWayB * y; b = leafFleck(wall ? along : g, leafShare(g).g * up, even); }
  float k = s.b * smoothstep(9.0, 4.0, y); leafSun = vec3(a, b, 1.0 - k * (n.y > 0.5 ? 0.52 : 0.36));
  leafGlow = (uSunA * (1.0 - a) + uSunB * (1.0 - b)) * vec3(1.00, 0.97, 0.70) * 0.100;                             // (what the leaves let through and the sunlit ground round about throws back: shade under trees is not blue)
}
`;

/** a picture of flecks, SIDE cells wide, without an edge; every number in it as frequent as any other, so that the share of it over c is 1 - c. Beside it a slow unevenness, to bend the first one with */
function gaps(SIDE = 256) {
  let s = 9241; const rnd = () => { s = Math.imul(s ^ (s >>> 15), 2246822519) + 3266489917 | 0; return ((s ^ (s >>> 13)) >>> 0) / 4294967296; }, f = new Float32Array(SIDE * SIDE), slow = new Float32Array(SIDE * SIDE), n = SIDE * SIDE;
  // flecks: the sun's own round picture through each hole, 6 to 22 cm wide (a cell is 1.3 cm), many of them run together
  for (let k = 0; k < 2600; k++) { const x = rnd() * SIDE, y = rnd() * SIDE, r = 2.6 + 7.5 * rnd() ** 2.4, p = 0.5 + rnd(), q = 0.75 + 0.5 * rnd(), a = rnd() * Math.PI, c = Math.cos(a), d = Math.sin(a), R = Math.ceil(r * 2.2); for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const u = (i * c + j * d) * q, v = (j * c - i * d) / q, e = (u * u + v * v) / (r * r); if (e < 4.8) f[((Math.floor(y) + j + SIDE) % SIDE) * SIDE + (Math.floor(x) + i + SIDE) % SIDE] += p * Math.exp(-e); } }
  const order = Uint32Array.from({ length: n }, (_, i) => i).sort((a, b) => f[a] - f[b]), even = new Float32Array(n); order.forEach((i, k) => { even[i] = (k + 0.5) / n; });
  for (let k = 1; k < 5; k++) for (let m = 0; m < 5; m++) { const a = Math.floor(rnd() * 9) - 4, b = Math.floor(rnd() * 5), t = rnd() * 6.283, h = 1 / Math.max(1, Math.hypot(a, b)); for (let j = 0; j < SIDE; j++) for (let i = 0; i < SIDE; i++) slow[j * SIDE + i] += h * Math.sin((a * i + b * j) / SIDE * 2 * Math.PI + t); }
  let lo = 1e9, hi = -1e9; for (const v of slow) { lo = Math.min(lo, v); hi = Math.max(hi, v); }
  const out = new Uint8Array(n * 2); for (let i = 0; i < n; i++) { out[2 * i] = Math.round(even[i] * 255); out[2 * i + 1] = Math.round((slow[i] - lo) / (hi - lo) * 255); }
  const t = new THREE.DataTexture(out, SIDE, SIDE, THREE.RGFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}

/** suns: where the morning's and the evening's sun stands, seen from here. crowns(x, z, r, put): calls put(x, z, kind, height, radius) for every tree within r (things.js). Gives { U: uniforms for whoever shades, tick(x, z), stale(): the trees are others now, at(x, z): the three shares there (0..1) or null } */
export function leafShade(suns, crowns) {
  const data = new Uint8Array(SIZE * SIZE * 4), tex = new THREE.DataTexture(data, SIZE, SIZE, THREE.RGBAFormat); tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.needsUpdate = true;
  const way = suns.map(d => (d[1] > 0.02 ? new THREE.Vector2(-d[0] / d[1], -d[2] / d[1]) : new THREE.Vector2()));                      // (how far to the side for every metre down)
  const U = { tLeafMap: { value: tex }, tLeafGaps: { value: gaps() }, uLeafAt: { value: new THREE.Vector4(0, 0, 1 / SPAN, 0) }, uLeafWayA: { value: way[0] }, uLeafWayB: { value: way[1] } }, left = new Float32Array(SIZE * SIZE * 3); let was = null, dirty = true, wait = 0;
  /** a soft-edged oval laid on what lies there already: what is left of the light is less by the share k */
  function oval(ch, cx, cz, dx, dz, across, along, k) {
    const ex = Math.sqrt((dx * along) ** 2 + (dz * across) ** 2), ez = Math.sqrt((dz * along) ** 2 + (dx * across) ** 2), i0 = Math.max(0, Math.floor((cx - ex) * PX)), i1 = Math.min(SIZE - 1, Math.ceil((cx + ex) * PX)), j0 = Math.max(0, Math.floor((cz - ez) * PX)), j1 = Math.min(SIZE - 1, Math.ceil((cz + ez) * PX));
    for (let j = j0; j <= j1; j++) { const z = (j + 0.5) / PX - cz; for (let i = i0; i <= i1; i++) { const x = (i + 0.5) / PX - cx, u = (x * dx + z * dz) / along, v = (z * dx - x * dz) / across, e = u * u + v * v; if (e < 1) left[3 * (j * SIZE + i) + ch] *= 1 - k * (e > 0.5 ? 2 * (1 - e) : 1); } }
  }
  function lay(x, z) {
    const x0 = Math.round(x / STEP) * STEP - SPAN / 2, z0 = Math.round(z / STEP) * STEP - SPAN / 2; left.fill(1);
    crowns(x, z, SPAN / 2 + 90, (X, Z, kind, h, r) => {
      const b = BARE[kind] ?? 0.35, k = CLOSE[kind] ?? 0.75, mid = h * (b + (1 - b) * 0.48), half = h * (1 - b) * 0.46, cx = X - x0, cz = Z - z0; r *= 0.86;
      oval(2, cx, cz, 1, 0, r, r, k); way.forEach((w, q) => { const l = Math.hypot(w.x, w.y); if (l > 0.01) oval(q, cx + w.x * mid, cz + w.y * mid, w.x / l, w.y / l, r, Math.hypot(r, half * l), k); });
    });
    for (let i = 0, n = SIZE * SIZE; i < n; i++) { data[4 * i] = 255 * (1 - left[3 * i]) + 0.5; data[4 * i + 1] = 255 * (1 - left[3 * i + 1]) + 0.5; data[4 * i + 2] = 255 * (1 - left[3 * i + 2]) + 0.5; }
    tex.needsUpdate = true; U.uLeafAt.value.set(x0, z0, 1 / SPAN, 1); was = [x0, z0];
  }
  return {
    U, stale() { dirty = true; },
    tick(dt, x, z) { wait -= dt; const far = !was || Math.abs(x - was[0] - SPAN / 2) > STEP || Math.abs(z - was[1] - SPAN / 2) > STEP; if (far || (dirty && wait <= 0)) { lay(x, z); dirty = false; wait = 0.7; } },
    at(x, z) { if (!was) return null; const i = Math.floor((x - was[0]) * PX), j = Math.floor((z - was[1]) * PX); if (i < 0 || j < 0 || i >= SIZE || j >= SIZE) return null; const o = 4 * (j * SIZE + i); return [data[o] / 255, data[o + 1] / 255, data[o + 2] / 255]; },
    dispose() { tex.dispose(); U.tLeafGaps.value.dispose(); },
  };
}
