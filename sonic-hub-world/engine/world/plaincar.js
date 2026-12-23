/* The plain car the tiles drew before A3 (cars.js has the shapes the streets have now), as it was, for the places that draw their own
   far cars with it: places/cebu/park/vehicles.js asks tiles.js for it by this name. */
import * as THREE from 'three';

/* (round 9, sides) the cars that stand at kerbs and in drives (never the car driven on a route, never his own car):
   four plain shapes with a car's proportions — a saloon, a hatchback, a sport-utility, a pick-up — each a body with a
   bonnet, a cabin with glass all round and pillars in the body's colour, a boot or a tail or a bed, four wheels under
   arches, lamps as plain panels (pale in front, red behind). No badge, no grille of a make, no plate. White: each car's
   own colour tints it. Along z, nose to −z. CAR_SHAPES[kind] = [length, width, sill, belt, roof, bonnet's end, cabin
   from, cabin to, glass top inset, bed?] (metres; GUESSED from memory of such cars). */
const CAR_SHAPES = [
  [4.75, 1.8, 0.22, 0.86, 1.43, -1.25, -0.75, 1.15, 0.16, 0],    // 0 a saloon
  [4.15, 1.76, 0.22, 0.88, 1.46, -1.15, -0.6, 1.95, 0.14, 0],    // 1 a hatchback
  [4.7, 1.88, 0.32, 1.02, 1.75, -1.2, -0.75, 2.2, 0.1, 0],       // 2 a sport-utility
  [5.35, 1.9, 0.36, 1.06, 1.86, -1.55, -1.05, 0.55, 0.08, 1]     // 3 a pick-up: its cab, then an open bed
];
export function carShape(kind, wheels) {
  const [Ln, Wd, sill, belt, roof, bon, c0, c1, ins, bed] = CAR_SHAPES[kind], hl = Ln / 2, hw = Wd / 2;
  const pos = [], col = [], body = [1, 1, 1], glass = [0.09, 0.115, 0.135], tyre = [0.035, 0.035, 0.035], arch = [0.06, 0.06, 0.06], lampF = [1.6, 1.58, 1.5], lampR = [0.55, 0.05, 0.04], dark = [0.25, 0.25, 0.26];
  const quad = (a, b, c, d, k) => { for (const p of [a, b, c, a, c, d]) { pos.push(...p); col.push(...k); } };
  const hexa = (lo, hi, sides, top) => { for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; quad(lo[i], hi[i], hi[j], lo[j], sides); } quad(hi[0], hi[3], hi[2], hi[1], top); };
  const ring = (w, z0, z1, y) => [[-w, y, z0], [w, y, z0], [w, y, z1], [-w, y, z1]];
  // the lower body: nose and tail drop a little from the belt (a bonnet, a boot)
  hexa(ring(hw, -hl, hl, sill), [[-hw + 0.04, belt - 0.08, -hl], [hw - 0.04, belt - 0.08, -hl], [hw - 0.03, belt - 0.04, hl], [-hw + 0.03, belt - 0.04, hl]], body, body);
  hexa([[-hw + 0.04, belt - 0.08, -hl], [hw - 0.04, belt - 0.08, -hl], [hw - 0.03, belt - 0.04, hl], [-hw + 0.03, belt - 0.04, hl]], ring(hw, -hl + 0.12, hl - 0.06, belt), body, body);
  // the cabin: glass all round, sloped at the front (and the back), the roof in the body's colour
  const w0 = hw - 0.05, w1 = hw - 0.05 - ins, f1 = c0 + (roof - belt) * 0.95, r1 = kind === 0 ? c1 - (roof - belt) * 0.8 : c1 - 0.12;
  hexa(ring(w0, c0, c1, belt), ring(w1, f1, r1, roof), glass, body);
  for (const sg of [-1, 1]) {                                                       // pillars: B between the doors, C at the back, in the body's colour
    const pz = (f1 + r1) / 2 - 0.1; quad([sg * (w0 + 0.006), belt, pz - 0.06], [sg * (w1 + 0.006), roof, pz - 0.06], [sg * (w1 + 0.006), roof, pz + 0.06], [sg * (w0 + 0.006), belt, pz + 0.06], body);
    quad([sg * (w0 + 0.006), belt, c1 - 0.02], [sg * (w1 + 0.006), roof, r1 - 0.01], [sg * (w1 + 0.006), roof, r1 + 0.02], [sg * (w0 + 0.006), belt, c1 + 0.02], body);
  }
  if (bed) {                                                                        // a pick-up's bed: its sides and tailgate, the floor dark
    const z0b = c1 + 0.08, z1b = hl - 0.02, yb = belt + 0.08;
    for (const sg of [-1, 1]) hexa([[sg * hw - 0.04, belt, z0b], [sg * hw, belt, z0b], [sg * hw, belt, z1b], [sg * hw - 0.04, belt, z1b]].map(p => [p[0], p[1], p[2]]), [[sg * hw - 0.04, yb, z0b], [sg * hw, yb, z0b], [sg * hw, yb, z1b], [sg * hw - 0.04, yb, z1b]], body, body);
    quad([-hw, belt + 0.002, z0b], [-hw, belt + 0.002, z1b], [hw, belt + 0.002, z1b], [hw, belt + 0.002, z0b], dark);
  }
  // lamps and the bumpers' dark line
  quad([-hw + 0.1, belt - 0.32, -hl - 0.003], [-hw + 0.1, belt - 0.16, -hl - 0.003], [-hw + 0.42, belt - 0.16, -hl - 0.003], [-hw + 0.42, belt - 0.32, -hl - 0.003], lampF);
  quad([hw - 0.42, belt - 0.32, -hl - 0.003], [hw - 0.42, belt - 0.16, -hl - 0.003], [hw - 0.1, belt - 0.16, -hl - 0.003], [hw - 0.1, belt - 0.32, -hl - 0.003], lampF);
  quad([hw - 0.1, belt - 0.3, hl + 0.003], [hw - 0.1, belt - 0.14, hl + 0.003], [hw - 0.4, belt - 0.14, hl + 0.003], [hw - 0.4, belt - 0.3, hl + 0.003], lampR);
  quad([-hw + 0.4, belt - 0.3, hl + 0.003], [-hw + 0.4, belt - 0.14, hl + 0.003], [-hw + 0.1, belt - 0.14, hl + 0.003], [-hw + 0.1, belt - 0.3, hl + 0.003], lampR);
  quad([-hw, sill + 0.02, -hl - 0.004], [-hw, sill + 0.16, -hl - 0.004], [hw, sill + 0.16, -hl - 0.004], [hw, sill + 0.02, -hl - 0.004], dark);
  quad([hw, sill + 0.02, hl + 0.004], [hw, sill + 0.16, hl + 0.004], [-hw, sill + 0.16, hl + 0.004], [-hw, sill + 0.02, hl + 0.004], dark);
  if (wheels) {
    const r = kind >= 2 ? 0.38 : 0.32, zf = -hl + (kind === 3 ? 1.05 : 0.95), zr = hl - (kind === 3 ? 1.05 : 0.9);
    for (const z of [zf, zr]) for (const sg of [-1, 1]) {
      hexa(ring(0.11, -r, r, 0).map(p => [p[0] + sg * (hw - 0.13), p[1], p[2] + z]), ring(0.11, -r * 0.9, r * 0.9, 2 * r).map(p => [p[0] + sg * (hw - 0.13), p[1], p[2] + z]), tyre, tyre);
      quad([sg * (hw + 0.004), sill, z + sg * (r + 0.06)], [sg * (hw + 0.004), 2 * r + 0.05, z + sg * (r * 0.6)], [sg * (hw + 0.004), 2 * r + 0.05, z - sg * (r * 0.6)], [sg * (hw + 0.004), sill, z - sg * (r + 0.06)], arch);   // the arch's shadow
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g;
}
