/* Turns one tile of a world (the data a place's data/world.py writes: 500 m of streets, buildings, lots) into the
   buffers its meshes are made of. NO IMPORTS AND NO OUTER NAMES: the page turns this function's source into a Worker,
   so that a tile is built off the frame's own time; where a Worker cannot be had it is called directly. (An outer name works in
   Node and fails in the page, tile by tile: the checks build the tiles from this function's text too, `builderOfText`.)
   Metres; x east, z south, y up; everything local to the tile's north-west corner. Colours are in linear light, and
   where a mesh wears a texture they multiply it (1 = the texture as it is). */
/* a deck point's flags above bit 30 (world.py, round 7 freeway): JavaScript's bit operators see 32 bits only, so the
   bits from 32 up are read by arithmetic — bit 31 a median barrier on the left edge, bits 32–39 / 40–47 how far the
   lanes' left / right edge is drawn in (decimetres), bits 48 / 49 an open cut's left / right side a planted slope */
/* (paint, round 7) bits 51 / 52: the page paints no left / right edge line on a segment with either end flagged — the
   line lies on another road's lanes, or a terminal's channelizing line takes its place (data/paint.py; what is left of
   it the bake paints in `fp`) */
export const deckBits = v => ({ med: Math.floor(v / 2147483648) % 2, ll: (Math.floor(v / 4294967296) % 256) / 10, lr: (Math.floor(v / 1099511627776) % 256) / 10, slope: Math.floor(v / 281474976710656) % 4, nol: Math.floor(v / 2251799813685248) % 2, nor: Math.floor(v / 4503599627370496) % 2 });
export function makeBuilder() {
  // (paint, round 7) the page turns this function's TEXT into a Worker: an outer name is not there — deckBits is defined
  // again inside (3fe60ea read it from the module: every tile with a deck failed in the page, "deckBits is not defined")
  const deckBits = v => ({ med: Math.floor(v / 2147483648) % 2, ll: (Math.floor(v / 4294967296) % 256) / 10, lr: (Math.floor(v / 1099511627776) % 256) / 10, slope: Math.floor(v / 281474976710656) % 4, nol: Math.floor(v / 2251799813685248) % 2, nor: Math.floor(v / 4503599627370496) % 2 });
  /* how high each form of tree reaches, its row's radius being one (measured on engine/plants.js treeUnit, its topmost leaves left out; in the order of TREE_KINDS) */
  const TREE_TALL = [2.3, 3.05, 5.45, 3.4, 4.3, 2.1, 5.0, 2.05, 3.34, 2.6, 3.2, 2.0, 2.0, 2.5, 2.5, 2.5];
  const T = 500;
  const lin = v => Math.pow(v / 255, 2.2), hex = s => [lin(parseInt(s.slice(1, 3), 16)), lin(parseInt(s.slice(3, 5), 16)), lin(parseInt(s.slice(5, 7), 16))];
  const hash = (a, b, c) => { let h = (Math.imul(a | 0, 374761393) + Math.imul(b | 0, 668265263) + Math.imul(c | 0, 1274126177)) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return (h ^ (h >>> 16)) >>> 0; };
  const now = () => (typeof performance !== 'undefined' ? performance.now() : Date.now());

  /* heights of the layers that lie on the ground. A street inside the hotel place's box lies at 0, as that place's own
     streets did (its lots and aprons are fitted to that; its lawns are at −0.03). */
  /* what lies on what (metres). A street's strips lie a little under the crossings' own paving, service ways under both; where two pieces of one kind and of two tones lie over one another one of them is a level lower
     (data/levels.py: tn.lk, lr, la, and of the decks tn.lf; STEP a level, STEP_UP for a deck in the air): at one height the card could not tell them apart */
  const STEP = 0.0035, STEP_UP = 0.0065, Y = { base: -0.14, use: -0.11, area: -0.08, drive: -0.0515, service: -0.0375, strip: -0.0235, street: -0.02, cross: -0.0165, box: 0, mark: 0.02, gutter: 0.03, apron: 0.04, walk: 0.12, median: 0.15, kerbFoot: -0.05 };
  const Y_GUTTER = Y.gutter, CONC_GUTTER = [0.8, 0.8, 0.8];
  const GUT = 0.5, LAP = 0.08;                                                         // the concrete gutter in front of a kerb; how far it runs in under the walk
  /* flat ground, by kind (no texture) */
  const BASE = [[0.98, 0.97, 0.95], hex('#7d8261')];                                    // paved lots (shares of the asphalt's own tone: they are drawn with it) · yards
  const USE = [[0.93, 0.92, 0.9], hex('#7b8160')];
  const CONCD = hex('#c9c6bd'), AREA = [[0.92, 0.92, 0.93], hex('#5f7f45'), hex('#a09d94'), hex('#8a7a62'), hex('#4f7f9a'), hex('#c9a48c'), hex('#9a5240'), hex('#c4c1b8'), hex('#c49a84'), hex('#e2e0da'), hex('#a09562')];   // (the years' layers: 10 dry grass) (run 9: 7 pale gravel, 8 salmon paving, 9 white rock)   // (run 9: 6 red brick pavers)   // parking · green · concrete · bare · water · (run 8b) tan-pink brick pavers
  /* what is paved wears the streets' asphalt (engine/world/asphalt.js), these its shares of its tone: a street, a service way, a runway */
  const RIB = [[1, 1, 1], [0.96, 0.96, 0.96], [1.15, 1.15, 1.13], [1, 1, 1]];   // (run 8: 3 a drive in tan-pink brick pavers — a drives row's `surface`)
  /* painted lines: 0 yellow · 1 white · 2 white, broken 12 ft in 48 (fast roads) · 3 a crosswalk's bars · 4 yellow, broken likewise
     · 5 white, broken 7 ft in 24 (city streets) · 6 yellow, broken likewise */
  const MARK = [hex('#d9b030'), hex('#e8e6dd'), hex('#e8e6dd'), hex('#e8e6dd'), hex('#d9b030'), hex('#e8e6dd'), hex('#d9b030'), hex('#d9b030')];   // (7: a crosswalk's bars in yellow, by a school)
  const DASH = { 2: [3.66, 10.97], 3: [0.6, 0.6], 7: [0.6, 0.6], 4: [3.66, 10.97], 5: [2.13, 5.18], 6: [2.13, 5.18] };
  const PAINT = { white: hex('#e8e6dd'), pad: hex('#d8b23a'), yellow: hex('#d9a92b') };
  /* a face that is given no place on the concrete's picture wears a piece of it between two joints (until 29/12/2026 it was one point of it, the joint's own dark: every parapet, bridge's edge and underside was half as light as the concrete it is of) */
  const CLEAN = [0.06, 0.06, 0.94, 0.06, 0.94, 0.94, 0.06, 0.94];
  const CONC = { walk: [1, 1, 1], gutter: [0.8, 0.8, 0.8], apron: [0.9, 0.9, 0.89], deck: [0.6, 0.6, 0.59], pier: [0.55, 0.55, 0.56], fwy: [0.63, 0.63, 0.62], asph: [0.36, 0.36, 0.37], median: [0.62, 0.62, 0.61], earth: [0.42, 0.5, 0.3], metal: [0.42, 0.43, 0.44], rail: [0.62, 0.62, 0.61], girder: [0.72, 0.72, 0.71], under: [0.44, 0.45, 0.47], groove: [0.3, 0.3, 0.3], wall: [0.66, 0.66, 0.65], dark: [0.66 * 0.22, 0.66 * 0.22, 0.65 * 0.22] };   // (wall: grey concrete, as every retaining wall, abutment and cut wall SEEN.md A, B shows — no tan; round 7 freeway, was [0.7, 0.68, 0.64]) (dark: a tunnel's walls and ceiling — the wall's concrete × 0.45, GUESSED)   // multiply the sidewalk's concrete (#c6c2b8)
  const MEDBACK = [0.607, 0.607, 0.6];                                                // (31/12/2026: a median barrier's back and ends, in shade a little: a parapet's upright faces are told by their colour)
  const BEDC = [0.56, 0.54, 0.48];                                                  // (the paved floor between two ramps of a cut: 0.86 as light as the lanes beside it and a little tan, by the aerial picture at I-105 and I-405, read 31/12/2026)
  const FWYLANE = Object.assign([0.9, 0.9, 0.9], { road: true }), GORE = [[1.18, 1.18, 1.17], [1.6, 1.59, 1.56]];   // (w41: a lane of asphalt beside the freeway's concrete, 0.45 as light as it in the aerial picture; a gore's paving, 0.60 where it is painted and 0.82 beyond)
  /* (w41) how light a deck is, off the aerial picture (data/tones.py `tn.f`: hundredths of clean concrete): what is of asphalt as the streets' is (1.96 times its share), what is of concrete 0.58 of a walk's
     (his own picture of 25/4/2021 on the 110, IMG_7081, has a freeway's concrete 0.42 as light as its white lines; here 0.5: as a walk's, which is what the aerial picture says, the lines hardly showed on it) */
  const ofAsphalt = v => Object.assign([v * 0.0196, v * 0.0196, v * 0.0195], { road: true }), ofConcrete = v => [v * 0.0058, v * 0.0058, v * 0.0057];
  const FWYASPH = [[0.82, 0.82, 0.83], [0.72, 0.72, 0.73]];                           // (a freeway's asphalt and a ramp's: in the aerial picture and in Street View some 0.62 to 0.79 as light as the concrete beside it)
  const ROADDUST = [[1.18, 0.96, 0.72], [0.92, 0.82, 0.7]].map(c => Object.assign(c, { road: true })), CONCDUST = [[0.35, 0.28, 0.22], [0.55, 0.49, 0.43]];   // (earth and dry leaves on a ramp's shoulder, by its barrier and nearer its lane: on asphalt — a share of its tone — and on concrete)
  const CUSHLID = [0.2, 0.2, 0.2];
  const CUSH = [1.15, 0.92, 0.32];                                                  // (a crash cushion's barrels: yellow, the concrete's texture multiplied — world.py rails_on_outer_edges)
  const LAWN = hex('#5f7f45');
  const TURF = hex('#5c7443'), DRY = hex('#8c8a5c');                                   // (round 9, sides) a grass strip's turf, and its drier patches (GUESSED shades)
  // (run 4, sides) a strip of another kind (streets.py STRIP_KIND: `ks` kind 9 tall grasses, 10 bare earth, 11 red pavers, 12 dry grass) — its ground's colour and its dry share (shades GUESSED from the words)
  const STRIP_GROUND = { 14: [hex('#6f8a4a'), hex('#7d8f52'), 0.5], 13: [hex('#bcb8ae'), hex('#b3afa5'), 0.5], 9: [hex('#6b7446'), hex('#a39a66'), 0.5], 10: [hex('#8a7356'), hex('#9c8462'), 0.5], 11: [hex('#9a4f3c'), hex('#874535'), 0.5], 12: [hex('#8c8a5c'), hex('#a39b6a'), 0.5] };
  const KERB_RED = hex('#a8352b'), KERB_RED_C = [1.05, 0.33, 0.27];                    // (round 9, sides) a kerb painted red: flat paint on its top; its face, the concrete's texture multiplied
  const BANKC = [hex('#6f6a45'), hex('#786c48'), hex('#66693f')], SHRUB = [hex('#5d683a'), hex('#4d6136'), hex('#68704c'), hex('#6b6844'), hex('#717042')], DRYBANK = hex('#c6c2b8');   // (w28) a cut's planted bank: the ground under its shrubs, and them (olive, brown and dark green mixed, as the aerial picture of the I-105's ramps has them; shades GUESSED) · a fill's bare one: this times the shade it is given
  const TERRACOTTA = hex('#b78f7a'), PLANTING = [[hex('#4b5f34'), 0.7], [hex('#8a9240'), 0.55], [hex('#6c7852'), 0.6], [hex('#7a5a38'), 0.5]];   // (w31: a bed's paving and its low planting: what each is, and how high, guessed off its colour from above)
  const BRICKS = hex('#a08b76');                                                         // (w31) the tan bricks on the strip between Anza Avenue and the streets beside it, seen from the street
  const MULCH = hex('#5a4030');                                                          // bark mulch: a median's bed under its trees
  /* figures painted on the road, in metres: u along the travel they are read from, v to its right. Each a list of
     outlines turning the way a strip's corners do (left start, left end, right end, right start). */
  const stroke = (pts, w) => { const out = []; for (let i = 0; i + 1 < pts.length; i++) { const [u0, v0] = pts[i], [u1, v1] = pts[i + 1], l = Math.hypot(u1 - u0, v1 - v0) || 1, nu = -(v1 - v0) / l * w / 2, nv = (u1 - u0) / l * w / 2; out.push([u0 - nu, v0 - nv, u1 - nu, v1 - nv, u1 + nu, v1 + nv, u0 + nu, v0 + nv]); } return out; };
  const head = (u, v, du, dv, len, half) => [[u + dv * half, v - du * half, u + du * len, v + dv * len, u - dv * half, v + du * half]];   // an arrow's head at (u, v) pointing (du, dv)
  const bent = s => [...stroke([[-1.6, 0], [0.1, 0], [0.75, s * 0.62]], 0.3), ...head(0.75, s * 0.62, 0.72, s * 0.69, 1.0, 0.48)];      // a turn arrow: s −1 left, +1 right
  const thru = [...stroke([[-1.6, 0], [0.5, 0]], 0.3), ...head(0.5, 0, 1, 0, 1.15, 0.48)];
  const bar = (x0, y0, x1, y1) => [y0, x0, y1, x0, y1, x1, y0, x1];                    // a letter's stroke: x across (to the right), y up (onwards)
  const LETTER = {
    S: [[0, 2.05, 0.5, 2.4], [0, 1.375, 0.13, 2.05], [0, 1.025, 0.5, 1.375], [0.37, 0.35, 0.5, 1.025], [0, 0, 0.5, 0.35]],
    T: [[0, 2.05, 0.5, 2.4], [0.185, 0, 0.315, 2.05]],
    O: [[0, 0, 0.13, 2.4], [0.37, 0, 0.5, 2.4], [0.13, 2.05, 0.37, 2.4], [0.13, 0, 0.37, 0.35]],
    P: [[0, 0, 0.13, 2.4], [0.13, 2.05, 0.5, 2.4], [0.13, 1.05, 0.5, 1.4], [0.37, 1.4, 0.5, 2.05]],
    // (w43: KEEP CLEAR. A slanting stroke is four corners, y before x: start left, end left, end right, start right)
    K: [[0, 0, 0.13, 2.4], [1.05, 0.13, 2.4, 0.35, 2.4, 0.5, 1.2, 0.24], [0, 0.36, 1.2, 0.13, 1.45, 0.2, 0, 0.5]],
    E: [[0, 0, 0.13, 2.4], [0.13, 2.05, 0.5, 2.4], [0.13, 1.03, 0.42, 1.37], [0.13, 0, 0.5, 0.35]],
    C: [[0, 2.05, 0.5, 2.4], [0, 0.35, 0.13, 2.05], [0, 0, 0.5, 0.35]],
    L: [[0, 0, 0.13, 2.4], [0.13, 0, 0.5, 0.35]],
    A: [[0, 0, 2.4, 0.17, 2.4, 0.3, 0, 0.13], [0, 0.37, 2.4, 0.2, 2.4, 0.33, 0, 0.5], [0.12, 0.55, 0.38, 0.85]],
    R: [[0, 0, 0.13, 2.4], [0.13, 2.05, 0.5, 2.4], [0.13, 1.05, 0.5, 1.4], [0.37, 1.4, 0.5, 2.05], [0, 0.36, 1.05, 0.16, 1.05, 0.3, 0, 0.5]],
  };
  const word = (w, k = 1) => { const out = [], wide = (w.length * 0.5 + (w.length - 1) * 0.26) * k; [...w].forEach((ch, i) => { const x = -wide / 2 + i * 0.76 * k; for (const q of LETTER[ch]) out.push(q.length === 4 ? bar(x + q[0] * k, q[1] - 1.2, x + q[2] * k, q[3] - 1.2) : q.map((v, j) => j % 2 ? x + v * k : v - 1.2)); }); return out; };   // (k: narrower letters, for a word as wide as its lane)
  const FIG = [bent(-1), thru, bent(1), [...thru, ...bent(-1).slice(1)], [...thru, ...bent(1).slice(1)], word('STOP'), [...bent(-1), ...bent(1).slice(1)], [], [[-0.45, -0.6, 0.45, -0.6, 0.45, 0.6, -0.45, 0.6]], word('KEEP', 0.86), word('CLEAR', 0.78)];
  const METAL = { pole: hex('#8c8f90'), head: hex('#22281f'), plate: hex('#15171a'), light: hex('#9a9c9c'), post: hex('#7d8082'), globe: hex('#7f8f8a'), glass: hex('#f1f0ea') };
  const CLOTH = [hex('#3aa7b4'), hex('#e08a3c')];                                       // (a lamp's banner)
  /* buildings: [rows of the façade sheet (ground, upper), ground floor height, floor height, bay width, roof colour, tints] */
  const STYLE = [
    { g: 2.9, f: 2.9, bay: 4.2, roof: hex('#7a6a5c'), tints: ['#e9dfcc', '#e3d3b8', '#d9d2c4', '#efe7d8', '#d8c7a8', '#cfd4cf', '#e0c8b0'] },   // 0 house
    { g: 3.0, f: 2.95, bay: 3.6, roof: hex('#8a8880'), tints: ['#e6dcc8', '#dccfb8', '#d0cdc4', '#e9e2d2', '#c9bca4'] },                         // 1 apartments
    { g: 5.2, f: 3.95, bay: 3.0, roof: hex('#8d9094'), tints: ['#ffffff', '#f2f6f8', '#eef2f4'] },                                               // 2 glass tower
    { g: 4.3, f: 3.9, bay: 3.6, roof: hex('#a7a59e'), tints: ['#eeebe4', '#e2ddd2', '#d9dad6', '#f3f0e8', '#d6cfc2'] },                          // 3 office
    { g: 5.5, f: 4.6, bay: 7.5, roof: hex('#b3b1aa'), tints: ['#e8e4da', '#dcd8cc', '#d0d2d0', '#efece4', '#c9c4b6', '#e2dccb'] },               // 4 industrial
    { g: 4.6, f: 3.6, bay: 5.0, roof: hex('#a8a59c'), tints: ['#efe6d2', '#e6d6b8', '#ddd8cc', '#f0ebe0'] },                                     // 5 retail
    { g: 3.3, f: 3.2, bay: 8.2, roof: hex('#9a9a96'), tints: ['#e6e4de', '#dad8d0', '#eceae4'] },                                                // 6 parking structure
    { g: 4.2, f: 3.05, bay: 3.9, roof: hex('#9b978d'), tints: ['#efe8d8', '#e6dcc6', '#dcd9d0'] },                                               // 7 hotel
    { g: 5.0, f: 4.0, bay: 6.0, roof: hex('#c9c8c2'), tints: ['#d8d9d4', '#cfd2cf', '#e0e0da', '#d4d2c8'] },                                     // 8 industrial shed: ribbed metal, roll-up doors (round 7)
    { g: 6.0, f: 4.0, bay: 9.0, roof: hex('#bdbcb6'), tints: ['#d9c4a0', '#e0cca8', '#ece6d8', '#d4bd96'] },                                     // 9 big store: a tall blank box (round 7)
    { g: 3.2, f: 3.1, bay: 4.5, roof: hex('#9a9892'), tints: ['#e6e1d6', '#ddd8cc', '#e9e4da'] },                                                // 10 plain: what the map does not settle (round 7)
  ];
  for (const s of STYLE) s.tints = s.tints.map(hex);
  const ROWS = 26;                                                                     // the façade sheet: 11 styles × (ground row, upper row), and (round 9) 22–25 the detailed home and block

  /* round 7 (frontage): which pair of the façade sheet each kind wears; the parts' colours; the boards' plain colours and font */
  const ROWOF = [0, 1, 2, 3, 8, 5, 6, 7, 4, 0, 5, 5, 9, 4, 4, 10];
  const CARPORT_DARK = hex('#1d1e20');                                                 // (round 9, sides) the dark inside of an open carport or a garage's mouth
  const FASCIA = hex('#eeeeea'), PUMP = hex('#d8dad6'), GDOOR = hex('#e4e0d6'), GLINE = hex('#b9b4aa'), DOOR = hex('#6b4e3a'), TRIM = hex('#efece6'), DRIVE = hex('#a8a49a');
  const RAIL = hex('#3a3c3d'), GLASS = hex('#2e3f4a'), TAR = hex('#8e8c87'), PANEL3 = ['#b7d8b4', '#e8cf5c', '#6f97c9'].map(hex);   // (run 8: ES-01's balcony fronts — the shades GUESSED from 'pale green, yellow, blue')
  const TOWER = hex('#9a9d9c'), WOOD = hex('#6a5442'), WIRE = hex('#2a2a2a'), BLOCK = [0.86, 0.84, 0.8], BLOCKCAP = [0.95, 0.94, 0.9], HEDGE = hex('#4f7a42'), IVY = hex('#46703a'), BOARDS = hex('#8a6f55'), CHAIN = hex('#9a9e9c'), LINKPOST = hex('#7f8a90'), LINKNET = 0.28, PICKET = hex('#f1efe8');
  const PYLON = hex('#d6c29c'), SIGNW = hex('#f2f2ee'), SIGNB = hex('#2b4a7a'), BENCH = [0.7, 0.7, 0.7], SHELTER = hex('#5b6266'), GLASSP = hex('#9fb3bd');
  const BOARD = ['#1f3a2e', '#2a2f45', '#5a2424', '#2b2b2b', '#efe8d6', '#3d4f5c'].map(hex), LETTER_LIGHT = hex('#f4f2ea'), LETTER_DARK = hex('#2a2a2a');
  /* plain capitals, no one's lettering, drawn in strokes: the lines a sign painter's brush takes, on a grid 4 wide and 6 high, y up (until the years' layers they were dots on a 5 × 7
     grid: a tower's name was made of half-metre squares); NARROW: the ones less than 4 wide */
  const STROKE = Object.fromEntries("A:0,0 2,6 4,0;0.7,2.1 3.3,2.1|B:0,0 0,6 2.6,6 3.6,5.4 3.6,3.8 2.6,3.2 0,3.2;2.6,3.2 4,2.5 4,0.8 2.9,0 0,0|C:4,4.8 3.2,5.8 2,6 0.8,5.6 0,4.2 0,1.8 0.8,0.4 2,0 3.2,0.2 4,1.2|D:0,0 0,6 2,6 3.4,5.4 4,4.1 4,1.9 3.4,0.6 2,0 0,0|E:4,6 0,6 0,0 4,0;0,3.1 3.3,3.1|F:4,6 0,6 0,0;0,3.1 3.3,3.1|G:4,4.8 3.2,5.8 2,6 0.8,5.6 0,4.2 0,1.8 0.8,0.4 2,0 3.2,0.3 4,1.1 4,2.8 2.2,2.8|H:0,0 0,6;4,0 4,6;0,3 4,3|I:0,0 0,6|J:3.4,6 3.4,1.4 2.6,0.2 1.4,0 0.4,0.7 0.1,1.8|K:0,0 0,6;4,6 0,2.3;1.4,3.6 4,0|L:0,6 0,0 4,0|M:0,0 0,6 2,2.2 4,6 4,0|N:0,0 0,6 4,0 4,6|O:2,6 0.7,5.5 0,4.2 0,1.8 0.7,0.5 2,0 3.3,0.5 4,1.8 4,4.2 3.3,5.5 2,6|P:0,0 0,6 2.6,6 3.8,5.4 4,4.4 3.7,3.4 2.6,2.8 0,2.8|Q:2,6 0.7,5.5 0,4.2 0,1.8 0.7,0.5 2,0 3.3,0.5 4,1.8 4,4.2 3.3,5.5 2,6;2.5,1.5 4.1,-0.2|R:0,0 0,6 2.6,6 3.8,5.4 4,4.4 3.7,3.4 2.6,2.8 0,2.8;2.2,2.8 4,0|S:3.8,4.9 3,5.8 2,6 0.8,5.7 0.2,4.7 0.6,3.6 2,3.05 3.4,2.5 3.9,1.4 3.2,0.3 2,0 0.9,0.2 0.1,1.1|T:0,6 4,6;2,6 2,0|U:0,6 0,1.7 0.7,0.4 2,0 3.3,0.4 4,1.7 4,6|V:0,6 2,0 4,6|W:0,6 1.1,0 2,4 2.9,0 4,6|X:0,0 4,6;0,6 4,0|Y:0,6 2,3 4,6;2,3 2,0|Z:0,6 4,6 0,0 4,0|0:2,6 0.8,5.4 0.2,4 0.2,2 0.8,0.6 2,0 3.2,0.6 3.8,2 3.8,4 3.2,5.4 2,6|1:0.8,4.7 2.2,6 2.2,0|2:0.2,4.6 0.8,5.6 2,6 3.3,5.5 3.8,4.4 3.4,3.2 0,0 4,0|3:0.2,5.2 1.2,6 2.7,6 3.7,5.2 3.7,4 2.6,3.2 1.4,3.2;2.6,3.2 3.9,2.3 3.9,0.9 2.8,0 1.2,0 0.1,0.9|4:3,0 3,6 0,1.8 4,1.8|5:3.7,6 0.6,6 0.3,3.2 1.6,3.8 2.9,3.6 3.9,2.5 3.8,1.1 2.8,0.1 1.4,0 0.1,0.9|6:3.5,5.5 2.3,6 0.9,5.2 0.1,3.4 0.1,1.6 0.9,0.3 2.1,0 3.4,0.5 3.9,1.8 3.3,3.1 2.1,3.5 0.9,3 0.1,1.9|7:0,6 4,6 1.4,0|8:2,3.2 0.7,3.9 0.5,5 1.3,5.9 2.7,5.9 3.5,5 3.3,3.9 2,3.2 0.4,2.3 0.1,1.2 1,0.1 3,0.1 3.9,1.2 3.6,2.3 2,3.2|9:0.5,0.5 1.7,0 3.1,0.8 3.9,2.6 3.9,4.4 3.1,5.7 1.9,6 0.6,5.5 0.1,4.2 0.7,2.9 1.9,2.5 3.1,3 3.9,4.1|&:4,0 0.9,4.4 1.1,5.6 2,6 2.8,5.4 2.6,4.2 0.3,2.2 0.2,0.9 1.2,0 2.6,0.3 4,2.4|':0,6 0,4.7|-:0,3 2.2,3|.:0,0 0,0.1|+:2,1.1 2,4.9;0.1,3 3.9,3|#:0.9,0 1.6,6;2.4,0 3.1,6;0,2 3.8,2;0.2,4 4,4|!:0,6 0,1.9;0,0 0,0.1|%:0.5,0 3.5,6;0,5.9 1.2,5.9 1.2,4.5 0,4.5 0,5.9;2.8,1.5 4,1.5 4,0.1 2.8,0.1 2.8,1.5|/:0,0 3,6| :".split('|').map(g => [g[0], g.slice(2).split(';').map(l => l.split(' ').filter(Boolean).map(q => q.split(',').map(Number)))]));
  const NARROW = { I: 0, ' ': 1.6, "'": 0, '.': 0, '!': 0, '-': 2.2, '/': 3, 1: 2.4 }, THICK = 0.95, APART = 1.15;


  /* (A1) what stands in a walker's way: every box drawn between his shin and shoulder while KIND is set is noted here with
     the numbers it is drawn by (engine/world/solids.js: kind, x, z, cos, sin, half length, half width, rounding, foot, top) */
  let SOLID = [], KIND = 0, ON = false;
  const solidBox = (kind, x, z, c, s, hl, hw, rad, y0, y1) => { if (ON && y0 < 1.6 && y1 > 0.28) SOLID.push(kind, x, z, c, s, hl, hw, rad, y0, y1); };

  /** a growing set of vertices: position, normal (bytes), colour, and uv where asked */
  /* (1/1/2027) two: a mesh in two parts, what is put in while `fine` is set coming after all the rest: small things — a balcony's rails and pickets — that tiles.js draws from its nearest squares alone. `done` says where they begin (`fine`) */
  function Acc(withUv, two) {
    const F = two ? Acc(withUv) : null; let n = 0, cap = 2048, pos = new Float32Array(cap * 3), nor = new Int8Array(cap * 3), col = new Float32Array(cap * 3), uv = withUv ? new Float32Array(cap * 2) : null;
    const grow = () => { cap *= 2; const p = new Float32Array(cap * 3); p.set(pos); pos = p; const q = new Int8Array(cap * 3); q.set(nor); nor = q; const c = new Float32Array(cap * 3); c.set(col); col = c; if (uv) { const u = new Float32Array(cap * 2); u.set(uv); uv = u; } };
    const A = {
      get n() { return n; },
      fine: false,
      v(x, y, z, nx, ny, nz, c, u, w) {
        if (A.fine) { F.v(x, y, z, nx, ny, nz, c, u, w); return; }
        if (n === cap) grow();
        const i = 3 * n; pos[i] = x; pos[i + 1] = y; pos[i + 2] = z; nor[i] = Math.round(nx * 127); nor[i + 1] = Math.round(ny * 127); nor[i + 2] = Math.round(nz * 127);
        col[i] = c[0]; col[i + 1] = c[1]; col[i + 2] = c[2]; if (uv) { uv[2 * n] = u; uv[2 * n + 1] = w; } n++;
      },
      /** a flat triangle or quad lying on the ground, facing up (points given as x, z) */
      up(y, c, pts, ox, oz, ut) {
        for (let k = 1; k + 1 < pts.length / 2; k++) for (const i of [0, k + 1, k]) { const x = pts[2 * i], z = pts[2 * i + 1]; A.v(x, y, z, 0, 1, 0, c, (x + ox) / ut, (z + oz) / ut); }
      },
      /** a wall from (x0, z0) to (x1, z1) between two heights; it faces the right of that direction */
      wall(x0, z0, x1, z1, ya, yb, c, u0, u1, va, vb) {
        const dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz) || 1e-6, nx = -dz / L, nz = dx / L;
        A.v(x0, ya, z0, nx, 0, nz, c, u0, va); A.v(x1, ya, z1, nx, 0, nz, c, u1, va); A.v(x1, yb, z1, nx, 0, nz, c, u1, vb);
        A.v(x0, ya, z0, nx, 0, nz, c, u0, va); A.v(x1, yb, z1, nx, 0, nz, c, u1, vb); A.v(x0, yb, z0, nx, 0, nz, c, u0, vb);
      },
      /** an upright box: centre (x, z), half sizes along its own axes (the long one at angle a), from ya to yb */
      box(x, z, a, hl, hw, ya, yb, c) {
        const cx = Math.cos(a), sx = Math.sin(a), P = [[-hl, -hw], [hl, -hw], [hl, hw], [-hl, hw]].map(([l, w]) => [x + cx * l - sx * w, z + sx * l + cx * w]);
        if (ON && KIND) solidBox(KIND, x, z, cx, sx, hl, hw, 0, ya, yb);
        for (let k = 0; k < 4; k++) { const p = P[k], q = P[(k + 1) % 4]; A.wall(q[0], q[1], p[0], p[1], ya, yb, c, 0, 1, 0, 1); }
        for (const i of [0, 3, 2, 0, 2, 1]) A.v(P[i][0], yb, P[i][1], 0, 1, 0, c, 0, 0);
        for (const i of [0, 1, 2, 0, 2, 3]) A.v(P[i][0], ya, P[i][1], 0, -1, 0, c, 0, 0);
      },
      done() {
        // a flat face that lies on the ground faces up: where an edge folded back over a sliver (a strip's edge inside a
        // tight bend, a gutter where its kerb turns in), its points came out turning the other way — they are turned round
        for (let t = 0; t + 2 < n; t += 3) {
          const i = 3 * t;
          if (nor[i + 1] !== 127 || nor[i + 4] !== 127 || nor[i + 7] !== 127) continue;
          const ux = pos[i + 3] - pos[i], uz = pos[i + 5] - pos[i + 2], vx = pos[i + 6] - pos[i], vz = pos[i + 8] - pos[i + 2];
          if (uz * vx - ux * vz >= 0) continue;                                          // (y of u × v: up)
          for (const [A_, k] of [[pos, 3], [col, 3], [nor, 3]].concat(uv ? [[uv, 2]] : [])) for (let c = 0; c < k; c++) { const a = (t + 1) * k + c, b = (t + 2) * k + c, s = A_[a]; A_[a] = A_[b]; A_[b] = s; }
        }
        const o = { pos: pos.slice(0, n * 3), nor: nor.slice(0, n * 3), col: col.slice(0, n * 3), n }; if (uv) o.uv = uv.slice(0, n * 2); if (!F || !F.n) return o;
        const f = F.done(), join = (a, b) => { const q = new a.constructor(a.length + b.length); q.set(a); q.set(b, a.length); return q; }; for (const k of ['pos', 'nor', 'col', 'uv']) if (o[k]) o[k] = join(o[k], f[k]); o.fine = n; o.n = n + f.n; return o; },
    };
    return A;
  }

  /** index triples of an outline that turns the positive way in (x, z). A corner is cut off when no other point lies
      in it; a point that lies on the line between its two neighbours (or doubles back on it) is no corner and is
      dropped; and if the outline is so made that no corner can be cut, the flattest one goes, so that what is left
      can be gone on with (a fan from one point would turn some of its triangles over). */
  function ears(P, n, out) {
    const V = []; for (let i = 0; i < n; i++) V.push(i);
    const turn = (a, b, c) => (P[2 * b] - P[2 * a]) * (P[2 * c + 1] - P[2 * a + 1]) - (P[2 * b + 1] - P[2 * a + 1]) * (P[2 * c] - P[2 * a]);
    let guard = 0;
    while (V.length > 3 && guard++ < 8000) {
      let cut = false, flat = -1, least = Infinity;
      for (let k = 0; k < V.length; k++) {
        const a = V[(k + V.length - 1) % V.length], b = V[k], c = V[(k + 1) % V.length], t = turn(a, b, c);
        if (Math.abs(t) < least) { least = Math.abs(t); flat = k; }
        if (t <= 1e-7) continue;
        const ax = P[2 * a], az = P[2 * a + 1], bx = P[2 * b], bz = P[2 * b + 1], cx = P[2 * c], cz = P[2 * c + 1];
        let inside = false;
        for (let m = 0; m < V.length; m++) {
          const v = V[m]; if (v === a || v === b || v === c) continue; const px = P[2 * v], pz = P[2 * v + 1];
          if ((px === ax && pz === az) || (px === bx && pz === bz) || (px === cx && pz === cz)) continue;      // (an outline that comes back to one of its own points)
          if ((bx - ax) * (pz - az) - (bz - az) * (px - ax) >= 0 && (cx - bx) * (pz - bz) - (cz - bz) * (px - bx) >= 0 && (ax - cx) * (pz - cz) - (az - cz) * (px - cx) >= 0) { inside = true; break; }
        }
        if (inside) continue;
        out.push(a, b, c); V.splice(k, 1); cut = true; break;
      }
      if (!cut) V.splice(flat, 1);
    }
    if (V.length === 3 && turn(V[0], V[1], V[2]) > 1e-7) out.push(V[0], V[1], V[2]);
  }
  /** an outline (any turn) as triangles facing up */
  function poly(A, y, c, flat, from, ox, oz, ut) {
    let n = 0; const all = (flat.length - from) >> 1, P = new Float32Array(2 * all); let area = 0;
    const same = (i, x, z) => Math.abs(P[2 * i] - x) < 1e-3 && Math.abs(P[2 * i + 1] - z) < 1e-3;
    for (let i = 0; i < all; i++) { const x = flat[from + 2 * i] / 10, z = flat[from + 2 * i + 1] / 10; if (n && same(n - 1, x, z)) continue; P[2 * n] = x; P[2 * n + 1] = z; n++; }      // (no point twice running: an outline's corner cannot be cut off across an edge of no length)
    while (n > 1 && same(n - 1, P[0], P[1])) n--;
    if (n < 3) return;
    for (let i = 0; i < n; i++) { const j = (i + 1) % n; area += P[2 * i] * P[2 * j + 1] - P[2 * j] * P[2 * i + 1]; }
    if (area < 0) for (let a = 0, b = n - 1; a < b; a++, b--) { const tx = P[2 * a], tz = P[2 * a + 1]; P[2 * a] = P[2 * b]; P[2 * a + 1] = P[2 * b + 1]; P[2 * b] = tx; P[2 * b + 1] = tz; }
    const idx = []; ears(P, n, idx);
    for (let t = 0; t < idx.length; t += 3) for (const i of [idx[t], idx[t + 2], idx[t + 1]]) A.v(P[2 * i], y, P[2 * i + 1], 0, 1, 0, c, (P[2 * i] + ox) / ut, (P[2 * i + 1] + oz) / ut);
    return P;
  }
  /** a line's points in metres, and the two lines d to its left and right (mitred) */
  function line(flat, from) { const n = (flat.length - from) >> 1, p = new Float32Array(2 * n); for (let i = 0; i < 2 * n; i++) p[i] = flat[from + i] / 10; return p; }
  function sides(p, dl, dr) {
    const n = p.length >> 1, L = new Float32Array(2 * n), R = new Float32Array(2 * n);
    for (let i = 0; i < n; i++) {
      let ax = 0, az = 0, bx = 0, bz = 0;
      if (i > 0) { ax = p[2 * i] - p[2 * i - 2]; az = p[2 * i + 1] - p[2 * i - 1]; const l = Math.hypot(ax, az) || 1e-9; ax /= l; az /= l; }
      if (i < n - 1) { bx = p[2 * i + 2] - p[2 * i]; bz = p[2 * i + 3] - p[2 * i + 1]; const l = Math.hypot(bx, bz) || 1e-9; bx /= l; bz /= l; }
      if (i === 0) { ax = bx; az = bz; } if (i === n - 1) { bx = ax; bz = az; }
      let dx = ax + bx, dz = az + bz; const l = Math.hypot(dx, dz); if (l < 1e-6) { dx = bx; dz = bz; } else { dx /= l; dz /= l; }
      const k = 1 / Math.max(0.5, dx * bx + dz * bz), nx = -dz * k, nz = dx * k;        // to the right of travel
      L[2 * i] = p[2 * i] + nx * dl; L[2 * i + 1] = p[2 * i + 1] + nz * dl; R[2 * i] = p[2 * i] + nx * dr; R[2 * i + 1] = p[2 * i + 1] + nz * dr;
    }
    return [L, R];
  }
  /** a flat ribbon between two lines of the same count */
  function ribbon(A, L, R, y, c, ox, oz, ut) {
    const n = L.length >> 1, put = (P, i) => A.v(P[2 * i], y, P[2 * i + 1], 0, 1, 0, c, (P[2 * i] + ox) / ut, (P[2 * i + 1] + oz) / ut);
    for (let i = 0; i < n - 1; i++) { put(L, i); put(R, i); put(L, i + 1); put(R, i); put(R, i + 1); put(L, i + 1); }
  }
  /** A walk's own ribbon, scored as a walk is: across, a joint every FLAG metres along the kerb (a ribbon laid by the
      world's x and z would be scored square to the map — on a street that runs aslant, in lozenges); along, a joint
      behind the kerb's top and then flags of one width out to the back edge — one flag for a walk of 5 or 6 ft.
      `s0`: how far along its street the ribbon starts (→ how far it ends), `lo`, `hi`: laid from A + lo to A + hi of
      the way across (a gutter: from in the road to the kerb's foot). */
  const FLAG = 1.5, KERBTOP = 0.15;
  function scored(A, L, R, y, c, Lg, Rg) {
    const n = L.length >> 1, s = new Float32Array(n), w = new Float32Array(n);
    for (let i = 0; i < n; i++) { w[i] = Math.hypot(R[2 * i] - L[2 * i], R[2 * i + 1] - L[2 * i + 1]); if (i) s[i] = s[i - 1] + Math.hypot(L[2 * i] - L[2 * i - 2], L[2 * i + 1] - L[2 * i - 1]); }
    const wm = Array.from(w).sort((a, b) => a - b)[n >> 1], nf = Math.max(1, Math.round((wm - KERBTOP) / FLAG)), kerbOnly = wm < 0.6;
    const vl = i => kerbOnly ? 0.3 : -KERBTOP / (Math.max(0.3, w[i] - KERBTOP) / nf), vr = i => kerbOnly ? 0.3 + w[i] / FLAG : nf;
    const put = (P, i, v) => A.v(P[2 * i], y, P[2 * i + 1], 0, 1, 0, c, s[i] / FLAG, v);
    for (let i = 0; i < n - 1; i++) { put(L, i, vl(i)); put(R, i, vr(i)); put(L, i + 1, vl(i + 1)); put(R, i, vr(i)); put(R, i + 1, vr(i + 1)); put(L, i + 1, vl(i + 1)); }
    if (Lg) {                                                                             // its gutter: the same joints across, none along
      const g = (P, i, v) => A.v(P[2 * i], Y_GUTTER, P[2 * i + 1], 0, 1, 0, CONC_GUTTER, s[i] / FLAG, v);
      for (let i = 0; i < n - 1; i++) { g(Lg, i, 0.25); g(Rg, i, 0.6); g(Lg, i + 1, 0.25); g(Rg, i, 0.6); g(Rg, i + 1, 0.6); g(Lg, i + 1, 0.25); }
    }
  }
  /** pieces of a line: each `on` metres long, `off` apart → calls f(x0, z0, x1, z1) */
  function dashes(p, on, off, f) {
    const n = p.length >> 1; let d = off / 2;                                            // distance to the next dash's start
    for (let i = 0; i < n - 1; i++) {
      const ax = p[2 * i], az = p[2 * i + 1], dx = p[2 * i + 2] - ax, dz = p[2 * i + 3] - az, L = Math.hypot(dx, dz); if (L < 1e-6) continue;
      let s = d;
      while (s < L) { const e = Math.min(L, s + on); if (e - s > 0.25) f(ax + dx * s / L, az + dz * s / L, ax + dx * e / L, az + dz * e / L); s += on + off; }
      d = s - L;
    }
  }

  /** One tile → { tile: buffers and lists, transfer: their ArrayBuffers }. */
  function build(t, zone = false) {
    const t0 = now(), ox = t.i * T, oz = t.j * T;
    const flat = Acc(false, true), road = Acc(true), marks = Acc(false), conc = Acc(true, true), walls = Acc(true), wires = Acc(false), wireWay = [], roofs = flat, metal = flat, shops = Acc(false), green = Acc(true), worn = Acc(true);   // (green, w28: the leaves of hedges and ivy walls, in the plants' own material) roofs, poles and the flat ground share one mesh; shops: what of a shop's front is lit after dark (tiles.js: drawn at night alone, over what is there)
    /* (w28) a SHRUB on a freeway's bank: a dark heart of leaves (the plants' sheet: its solid picture, the 6th square, once to each of its sides) with sprays standing all over it (the 2nd). x, y, z its foot, r how wide, h how high, C its colour */
    const shrub = (x, y0, z, r, h, C, seed, body = 1) => {   // (body: how much of its height the closed body takes; the sprays stand as high as ever)
      let q_ = (seed * 7919 + 17) >>> 0; const R = () => ((q_ = (Math.imul(q_, 1664525) + 1013904223) >>> 0) / 4294967296), N = 6, a0 = R() * 6.2832, uv = (k, u, v) => { const m = 3 / 512; return [((k % 4) + m + u * (1 - 2 * m)) / 4, (((k / 4) | 0) + m + (1 - v) * (1 - 2 * m)) / 2]; }, k0 = 0.85 + 0.3 * R(), ROUND = [0, 0.94, 0.1, 1, 0.06, 0.9, 0];
      const tint = f => { const k = (0.36 + 0.64 * Math.max(0, Math.min(1, f))) * k0; return [C[0] * k * 1.75, C[1] * k * 1.68, C[2] * k * 1.35]; }, put = q => green.v(...q[0], ...q[1], tint(q[3]), q[2][0], q[2][1]);
      const ring = (f, up, nu, v) => { const P = Array.from({ length: N }, (_, k) => { const a = a0 + (k + (R() - 0.5) * 0.4) / N * 6.2832, q = r * f * (0.85 + 0.3 * R()), l = Math.hypot(1, nu); return [[x + Math.cos(a) * q, y0 + h * body * up * (0.9 + 0.2 * R()), z + Math.sin(a) * q], [Math.cos(a) / l, nu / l, Math.sin(a) / l]]; }); return Array.from({ length: N + 1 }, (_, k) => [...P[k % N], uv(5, ROUND[k], v), up * 0.5]); };
      const lo = ring(0.86, -0.3, 0.1, 0), mid = ring(0.74, 0.5, 0.8, 0.9), top = [[x, y0 + h * body * 0.86, z], [0, 1, 0], uv(5, 0.5, 0.2), 0.7];
      for (let k = 0; k < N; k++) for (const q of [lo[k], mid[k], mid[k + 1], lo[k], mid[k + 1], lo[k + 1], mid[k], top, mid[k + 1]]) put(q);
      const M = 13; for (let i = 0; i < M; i++) { const up = i < 7 ? 0.12 + 0.3 * R() : i < 12 ? 0.55 + 0.25 * R() : 0.95, f = i < 7 ? 0.92 : i < 12 ? 0.62 : 0.08, a = a0 + i * 2.4 + 0.5 * R(), c = [x + Math.cos(a) * r * f, y0 + h * up, z + Math.sin(a) * r * f], w = (0.42 + 0.16 * R()) * Math.min(1.15, r), n = [Math.cos(a) * f, 0.35 + up, Math.sin(a) * f], nl = Math.hypot(...n), t = a + (R() - 0.5) * 1.5, ex = [-Math.sin(t), (R() - 0.5) * 0.6, Math.cos(t)], ey = [Math.cos(t) * 0.45, 0.9, Math.sin(t) * 0.45], fl = R() < 0.5 ? 1 : -1;
        const K = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([u, v]) => [[0, 1, 2].map(q => c[q] + (ex[q] * u + ey[q] * v) * w), n.map(v_ => v_ / nl), uv(1, (u * fl + 1) / 2, (v + 1) / 2), up * 0.8 + 0.12 * v + 0.12]); for (const q of [0, 1, 2, 0, 2, 3]) put(K[q]); }
    };
    SOLID = []; ON = zone; KIND = 0; const gates = [], cuts = [];                       // (zone: a walk zone touches this tile — only then are solids noted. gates [x0, z0, x1, z1, kind of fence], cuts [x, z, metres, kind])
    const tints = [], trees = [], palms = [], lamps = [], pools = [], stops = [], heads = [], cars = [], blades = [], tlamps = [];
    const tinted = (l0, q0, hue) => { if (hue) { for (let k = l0; k < lamps.length / 3; k++) tints.push(0, k, hue); for (let k = q0; k < pools.length / 5; k++) tints.push(1, k, hue); } };   // (a lamp's own light, where it was seen: 1 white, 2 orange; else warm)

    /* the ground: what lies under everything, land use, lots and greens */
    if (!t.n && t.h) for (const g of t.h) (t.g ? flat : road).up(Y.base, BASE[t.g ? 1 : 0], g.map(v => v / 10), ox, oz, t.g ? 1 : 4);   // (h: the tile's square with the open cuts taken out of it — world.py ground_with_cuts —, as triangles in decimetres)
    else if (!t.n) (t.g ? flat : road).up(Y.base, BASE[t.g ? 1 : 0], [0, 0, T, 0, T, T, 0, T], ox, oz, t.g ? 1 : 4);          // (n: nothing under — a place that lays its own ground and takes only the streets)
    for (const u of t.u || []) poly(u[0] ? flat : road, Y.use - (u[0] ? 0 : STEP), USE[u[0]], u, 1, ox, oz, u[0] ? 1 : 4);
    /* how light a piece of paving is, where the aerial picture told (data/tones.py: `tn`, by the lists' own order, hundredths of the asphalt's tone) */
    const lower = (k, i) => { const v = t.tn && t.tn['l' + k]; return v ? (+v[i] || 0) * STEP : 0; };   // (a piece the years' layers put at a list's end has no level)
    const toned = (k, i, c) => { const v = t.tn && t.tn[k] && t.tn[k][i]; return v ? [v / 100, v / 100, v / 100] : c; };
    (t.a || []).forEach((a, i) => poly(a[0] & 15 ? flat : road, (a[0] & 16 ? -0.012 : a[0] & 32 ? Y.area + 0.022 : Y.area + (a[0] === 1 ? 0.01 : 0)) - lower('a', i), a[0] & 15 ? AREA[a[0] & 15] : toned('a', i, AREA[0]), a, 1, ox, oz, a[0] & 15 ? 1 : 4));   // (+ 32: a car park's ground laid over the yards and the greens round it, world.py lot_ground) (B2: + 16, a lot's front on the ground the hotel place lays under itself: over that place's asphalt, −0.018, under its drives)

    /* paved ribbons: service ways, runways */
    for (const [ri, r] of (t.r || []).entries()) {
      let p = line(r, 2); const hw = r[0] / 10;
      { let m = 1; for (let i = 1; i < p.length / 2; i++) if (Math.hypot(p[2 * i] - p[2 * m - 2], p[2 * i + 1] - p[2 * m - 1]) > 0.05) { p[2 * m] = p[2 * i]; p[2 * m + 1] = p[2 * i + 1]; m++; } p = p.subarray(0, 2 * m); }      // (no point twice)
      if (p.length < 4) continue;
      const [L, R] = sides(p, -hw, hw);
      for (const E of [L, R]) for (let pass = 0, moved = true; moved && pass < 6; pass++) {                           // inside a sharp bend an edge would fold back on itself: its points there are brought together
        moved = false;
        for (let i = 0; i + 1 < p.length / 2; i++) if ((E[2 * i + 2] - E[2 * i]) * (p[2 * i + 2] - p[2 * i]) + (E[2 * i + 3] - E[2 * i + 1]) * (p[2 * i + 3] - p[2 * i + 1]) < -1e-9) { const x = (E[2 * i] + E[2 * i + 2]) / 2, z = (E[2 * i + 1] + E[2 * i + 3]) / 2; E[2 * i] = E[2 * i + 2] = x; E[2 * i + 1] = E[2 * i + 3] = z; moved = true; }
      }
      if (r[1] >= 3 && r[1] <= 5) ribbon(flat, L, R, Y.service - lower('r', ri), r[1] === 5 ? CONCD : AREA[r[1] === 3 ? 5 : 6], ox, oz, 4);   // (run 9: 5 a concrete drive, light)   // (run 9: 4 red brick pavers)             // (run 8b) a drive in tan-pink brick pavers, about as light as the walk: its own colour, not the asphalt's
      else ribbon(road, L, R, (r[1] === 0 ? Y.strip : Y.service) - lower('r', ri), toned('r', ri, RIB[r[1]]), ox, oz, 4);
    }
    /* the streets (a place's data/streets.py). Strips: [kind, then for each point four numbers in centimetres] — the left
       edge's point (the first as it is, the others as the step from the one before) and the step from it across to the
       right edge, looking along the list. 0 a street · 1 a street in the hotel place's box · 3 a walk behind its kerb ·
       5 a driveway's apron · 6 half of a paved median · 7 half of a planted one · 8 of one under bark mulch. Of 3 and 5–8 the LEFT edge is the
       kerb: the road lies to the left of it, and a walk's and an apron's gutter with it (GUT wide, not in the strip). */
    /* (w31) the ground of a planted bed: grass, or, where what covers it was read off the aerial picture (`bd`, below), the bare earth that shows between two of its pieces */
    const BEDS = (t.bd || []).map(q => { const P = []; for (let i = 1, x = 0, z = 0; i + 1 < q.length; i += 2) { x += q[i]; z += q[i + 1]; P.push([x / 100, z / 100]); } return P; });
    const bedLawn = ring => {
      if (!BEDS.length) return LAWN; let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (const [x, z] of ring) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); }
      for (const P of BEDS) for (const [x, z] of P) {
        if (x < x0 || x > x1 || z < z0 || z > z1) continue; let on = false;
        for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) if ((ring[i][1] > z) !== (ring[j][1] > z) && x < ring[i][0] + (z - ring[i][1]) / (ring[j][1] - ring[i][1]) * (ring[j][0] - ring[i][0])) on = !on;
        if (on) return AREA[3];
      }
      return LAWN;
    };
    for (const [ki, k] of (t.k || []).entries()) {
      const kind = k[0], n = (k.length - 1) >> 2, A = new Float32Array(2 * n), B = new Float32Array(2 * n);
      for (let i = 0, x = 0, z = 0; i < n; i++) { x += k[1 + 4 * i]; z += k[2 + 4 * i]; A[2 * i] = x / 100; A[2 * i + 1] = z / 100; B[2 * i] = (x + k[3 + 4 * i]) / 100; B[2 * i + 1] = (z + k[4 + 4 * i]) / 100; }
      /** the edge that lies `o` metres from A towards B (o < 0: beyond A, in the road) */
      const edge = (o, most) => { const E = new Float32Array(2 * n); for (let i = 0; i < n; i++) { const dx = B[2 * i] - A[2 * i], dz = B[2 * i + 1] - A[2 * i + 1], l = Math.hypot(dx, dz) || 1, m = most ? Math.min(o, l * most) : o; E[2 * i] = A[2 * i] + dx / l * m; E[2 * i + 1] = A[2 * i + 1] + dz / l * m; } return E; };
      const face = (E, y1, left) => { for (let i = 0; i < n - 1; i++) { if (left) conc.wall(E[2 * i + 2], E[2 * i + 3], E[2 * i], E[2 * i + 1], Y.kerbFoot, y1, CONC.walk, 0, 1, 0, 0.1); else conc.wall(E[2 * i], E[2 * i + 1], E[2 * i + 2], E[2 * i + 3], Y.kerbFoot, y1, CONC.walk, 0, 1, 0, 0.1); } };
      const caps = y1 => { conc.wall(A[0], A[1], B[0], B[1], Y.kerbFoot, y1, CONC.walk, 0, 1, 0, 0.1); conc.wall(B[2 * n - 2], B[2 * n - 1], A[2 * n - 2], A[2 * n - 1], Y.kerbFoot, y1, CONC.walk, 0, 1, 0, 0.1); };
      /** an edge made from A must run on as A does: where it would fold back, its points are brought together */
      const along = E => { for (let pass = 0, moved = true; moved && pass < 6; pass++) { moved = false; for (let i = 0; i + 1 < n; i++) if ((E[2 * i + 2] - E[2 * i]) * (A[2 * i + 2] - A[2 * i]) + (E[2 * i + 3] - E[2 * i + 1]) * (A[2 * i + 3] - A[2 * i + 1]) < -1e-9) { const x = (E[2 * i] + E[2 * i + 2]) / 2, z = (E[2 * i + 1] + E[2 * i + 3]) / 2; E[2 * i] = E[2 * i + 2] = x; E[2 * i + 1] = E[2 * i + 3] = z; moved = true; } } return E; };
      if (kind === 0 || kind === 1) ribbon(road, A, B, (kind ? Y.box : Y.strip) - lower('k', ki), toned('k', ki, RIB[0]), ox, oz, 4);
      else if (kind === 3 || kind === 5) {
        const G0 = along(edge(-GUT)), G1 = along(edge(LAP));                                                      // (the gutter: a little way in under the walk — no crack at the kerb's foot)
        if (kind === 3) { scored(conc, A, B, Y.walk, CONC.walk, G0, G1); face(A, Y.walk, true); face(B, Y.walk, false); caps(Y.walk); }
        else { ribbon(conc, G0, G1, Y.gutter, CONC.gutter, ox, oz, 1.5); ribbon(conc, A, B, Y.apron, CONC.apron, ox, oz, 1.5); }
      } else if (kind === 6) { ribbon(conc, A, B, Y.median, CONC.walk, ox, oz, 1.5); face(A, Y.median, true); caps(Y.median); }
      else if (kind === 7 || kind === 8) {                                                                           // a kerb along the roadway; grass behind it, or a bed of bark mulch
        const K = along(edge(0.3, 0.5));
        ribbon(conc, A, K, Y.median, CONC.walk, ox, oz, 1.5); face(A, Y.median, true); caps(Y.median);
        const turf = kind === 8 ? MULCH : bedLawn([...Array(n).keys()].map(i => [A[2 * i], A[2 * i + 1]]).concat([...Array(n).keys()].reverse().map(i => [B[2 * i], B[2 * i + 1]])));
        for (let i = 0; i < n - 1; i++) flat.up(Y.median, turf, [K[2 * i], K[2 * i + 1], K[2 * i + 2], K[2 * i + 3], B[2 * i + 2], B[2 * i + 3], B[2 * i], B[2 * i + 1]], 0, 0, 1);
      }
    }
    /* (round 9, sides) the grass strips between kerb and walk (`ks`, as `k`: the left edge the kerb, the right the strip's
       back), laid on the walk's strip: turf a hand's breadth under the walk's top, its shade varied a little piece by piece
       (a strip is not one flat green), a concrete edge of 0.1 m along the walk */
    for (const k of t.ks || []) {
      if (k[0] & 32) {                                                                // (run 9) a strip piece with ROUNDED ENDS (a planted island): the body trimmed by half its width at each end, a half disc there
        const n = (k.length - 1) >> 2, SG = STRIP_GROUND[k[0] & 31], G0 = SG ? SG[0] : TURF, A_ = [], B_ = [];
        for (let i = 0, x = 0, z = 0; i < n; i++) { x += k[1 + 4 * i]; z += k[2 + 4 * i]; A_.push([x / 100, z / 100]); B_.push([(x + k[3 + 4 * i]) / 100, (z + k[4 + 4 * i]) / 100]); }
        if (n < 2) continue;
        const S_ = [0]; for (let i = 1; i < n; i++) S_.push(S_[i - 1] + Math.hypot(A_[i][0] - A_[i - 1][0], A_[i][1] - A_[i - 1][1]));
        const at_ = (E, d) => { let i = 1; while (i < n - 1 && S_[i] < d) i++; const u = (d - S_[i - 1]) / ((S_[i] - S_[i - 1]) || 1); return [E[i - 1][0] + (E[i][0] - E[i - 1][0]) * u, E[i - 1][1] + (E[i][1] - E[i - 1][1]) * u]; };
        const Lt = S_[n - 1], rr = Math.min(Math.hypot(B_[0][0] - A_[0][0], B_[0][1] - A_[0][1]) / 2, Lt / 2 - 0.05); if (rr <= 0) continue;
        const col = G0.map(c => c * 0.95), y = Y.walk + 0.006, steps = Math.max(1, Math.round((Lt - 2 * rr) / 3));
        for (let q = 0; q < steps; q++) { const d0 = rr + (Lt - 2 * rr) * q / steps, d1 = rr + (Lt - 2 * rr) * (q + 1) / steps, [a0x, a0z] = at_(A_, d0), [a1x, a1z] = at_(A_, d1), [b0x, b0z] = at_(B_, d0), [b1x, b1z] = at_(B_, d1); flat.up(y, col, [a0x, a0z, a1x, a1z, b1x, b1z, b0x, b0z], 0, 0, 1); }
        for (const [d, sg] of [[rr, -1], [Lt - rr, 1]]) {
          const pa = at_(A_, d), pb = at_(B_, d), c = [(pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2], v = [pa[0] - c[0], pa[1] - c[1]], pn = at_(A_, Math.min(Lt, d + 0.1)), pp = at_(A_, Math.max(0, d - 0.1)), tl = Math.hypot(pn[0] - pp[0], pn[1] - pp[1]) || 1, u = [(pn[0] - pp[0]) / tl * rr * sg, (pn[1] - pp[1]) / tl * rr * sg];
          for (let j = 0; j < 8; j++) { const a0 = Math.PI * j / 8, a1 = Math.PI * (j + 1) / 8, P0 = [c[0] + v[0] * Math.cos(a0) + u[0] * Math.sin(a0), c[1] + v[1] * Math.cos(a0) + u[1] * Math.sin(a0)], P1 = [c[0] + v[0] * Math.cos(a1) + u[0] * Math.sin(a1), c[1] + v[1] * Math.cos(a1) + u[1] * Math.sin(a1)];
            flat.up(y, col, [c[0], c[1], P0[0], P0[1], P1[0], P1[1]], 0, 0, 1); }   // (done() turns any face that came out facing down)
        }
        continue;
      }
      const n = (k.length - 1) >> 2, SG = STRIP_GROUND[k[0]], G0 = SG ? SG[0] : TURF, G1 = SG ? SG[1] : DRY, dryN = SG ? 2 : 6;
      for (let i = 0, x = 0, z = 0, px = 0, pz = 0, qx = 0, qz = 0; i < n; i++) {
        x += k[1 + 4 * i]; z += k[2 + 4 * i]; const ax = x / 100, az = z / 100, bx = (x + k[3 + 4 * i]) / 100, bz = (z + k[4 + 4 * i]) / 100;
        if (i > 0) {
          const L = Math.hypot(ax - px, az - pz), m = Math.max(1, Math.round(L / 3));
          for (let s = 0; s < m; s++) {
            const t0 = s / m, t1 = (s + 1) / m, h = hash(Math.round((px + (ax - px) * t0) * 10) + ox * 10, Math.round((pz + (az - pz) * t0) * 10) + oz * 10, 9), f = 0.84 + (h % 1000) / 1000 * 0.3, dry = (h >>> 12) % dryN === 0 ? 0.35 : 0;   // (one piece in six drier, yellower; another kind of strip one in two)
            const P = (u, v) => [px + (ax - px) * u + ((qx + (bx - qx) * u) - (px + (ax - px) * u)) * v, pz + (az - pz) * u + ((qz + (bz - qz) * u) - (pz + (az - pz) * u)) * v];
            const wd = Math.hypot(bx - ax, bz - az) || 1, e = Math.min(0.45, 0.1 / wd);
            const [a0x, a0z] = P(t0, 0.06 / wd), [a1x, a1z] = P(t1, 0.06 / wd), [b0x, b0z] = P(t0, 1 - e), [b1x, b1z] = P(t1, 1 - e);
            flat.up(Y.walk + 0.006, G0.map((c, j) => (c * (1 - dry) + G1[j] * dry) * f), [a0x, a0z, a1x, a1z, b1x, b1z, b0x, b0z], 0, 0, 1);
            if (k[0] === 14) for (let q = 0.25; q < 1; q += 0.5) { const [c0x, c0z] = P(t0 + (t1 - t0) * q, 0.5), dx = (ax - px) / (L || 1), dz = (az - pz) / (L || 1), sx = dx * 0.5 + dz * 0.25, sz = dz * 0.5 - dx * 0.25, ux = -dz * 0.3 + dx * 0.15, uz = dx * 0.3 + dz * 0.15;   // (run 9: a white stepping slab laid slantwise in each half piece)
              flat.up(Y.walk + 0.012, [0.86, 0.85, 0.82], [c0x - sx - ux, c0z - sz - uz, c0x + sx - ux, c0z + sz - uz, c0x + sx + ux, c0z + sz + uz, c0x - sx + ux, c0z - sz + uz], 0, 0, 1); }
          }
        }
        px = ax; pz = az; qx = bx; qz = bz;
      }
    }
    /* (round 9, sides) kerbs painted red (`rk`: the kerb's line in dm, the walk on its right): the kerb's top 0.15 m in and its face */
    for (const k of t.rk || []) for (let i = 0; i + 3 < k.length; i += 2) {
      const ax = k[i] / 10, az = k[i + 1] / 10, bx = k[i + 2] / 10, bz = k[i + 3] / 10, L = Math.hypot(bx - ax, bz - az); if (L < 0.02) continue;
      const nx = -(bz - az) / L * 0.15, nz = (bx - ax) / L * 0.15;
      flat.up(Y.walk + 0.007, KERB_RED, [ax, az, bx, bz, bx + nx, bz + nz, ax + nx, az + nz], 0, 0, 1);
      conc.wall(bx - nx * 0.05, bz - nz * 0.05, ax - nx * 0.05, az - nz * 0.05, Y.gutter + 0.002, Y.walk + 0.004, KERB_RED_C, 0, 1, 0, 0.1);
    }
    /* outlines: the paving where roads meet */
    (t.o || []).forEach((o, i) => poly(road, o[0] === 1 ? Y.box + STEP : Y.cross, toned('o', i, RIB[0]), o, 1, ox, oz, 4));
    /* the round corners of the walks: [how many points the kerb has, then the outline in centimetres — its first point,
       and the step to each next one]: the kerb from where one street's kerb ends, round the arc, to where the next
       one's begins; then the walk's back edge from that street's back to the first one's. The walk fills the outline;
       the gutter runs along the kerb, in the road. */
    for (const c of t.c || []) {
      const nk = c[0], n = (c.length - 1) >> 1, P = [], fl = [0]; let area = 0;
      for (let i = 0, x = 0, z = 0; i < n; i++) { x += c[1 + 2 * i]; z += c[2 + 2 * i]; P.push([x / 100, z / 100]); fl.push(x / 10, z / 10); }
      if (n < 3 || nk < 2) continue;
      poly(conc, Y.walk, CONC.walk, fl, 1, ox, oz, 1.5);
      for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; area += a[0] * b[1] - b[0] * a[1]; }
      const left = area > 0;                                                             // the walk lies to the right of the outline as listed: the road is on the kerb's left
      const unit = (x, z) => { const l = Math.hypot(x, z); return l > 1e-6 ? [x / l, z / l] : null; };
      const out = (a, b) => { const d = unit(b[0] - a[0], b[1] - a[1]) || [1, 0]; return left ? [d[1], -d[0]] : [-d[1], d[0]]; };          // across a piece of the kerb, towards the road
      const N = [];
      for (let i = 0; i < nk; i++) {
        if (i === 0) N.push(unit(P[0][0] - P[n - 1][0], P[0][1] - P[n - 1][1]) || out(P[0], P[1]));                    // at its two ends: straight on from the walk's end, as the gutter of the walk's own strip goes
        else if (i === nk - 1) N.push(unit(P[i][0] - P[nk][0], P[i][1] - P[nk][1]) || out(P[i - 1], P[i]));
        else { const u = out(P[i - 1], P[i]), v = out(P[i], P[i + 1]), m = unit(u[0] + v[0], u[1] + v[1]) || v, k = 1 / Math.max(0.6, m[0] * v[0] + m[1] * v[1]); N.push([m[0] * k, m[1] * k]); }
      }
      const off = (i, d) => [P[i][0] + N[i][0] * d, P[i][1] + N[i][1] * d], G = [], U = [];
      for (let i = 0; i < nk; i++) { G.push(off(i, GUT)); U.push(off(i, -LAP)); }
      for (const E of [G, U]) for (let pass = 0, moved = true; moved && pass < 6; pass++) {                              // where the kerb jogs, the gutter's edge would fold back on itself: its points there are brought together
        moved = false;
        for (let i = 0; i + 1 < nk; i++) if ((E[i + 1][0] - E[i][0]) * (P[i + 1][0] - P[i][0]) + (E[i + 1][1] - E[i][1]) * (P[i + 1][1] - P[i][1]) < -1e-9) { const m = [(E[i][0] + E[i + 1][0]) / 2, (E[i][1] + E[i + 1][1]) / 2]; E[i] = m; E[i + 1] = m; moved = true; }
      }
      for (let i = 0; i + 1 < nk; i++) {
        const a = P[i], b = P[i + 1], g = G[i], h = G[i + 1], u = U[i], v = U[i + 1];
        if (left) { conc.wall(b[0], b[1], a[0], a[1], Y.kerbFoot, Y.walk, CONC.walk, 0, 1, 0, 0.1); conc.up(Y.gutter, CONC.gutter, [g[0], g[1], h[0], h[1], v[0], v[1], u[0], u[1]], ox, oz, 1.5); }
        else { conc.wall(a[0], a[1], b[0], b[1], Y.kerbFoot, Y.walk, CONC.walk, 0, 1, 0, 0.1); conc.up(Y.gutter, CONC.gutter, [u[0], u[1], v[0], v[1], h[0], h[1], g[0], g[1]], ox, oz, 1.5); }
      }
      for (let i = nk; i + 1 < n; i++) { const a = P[i], b = P[i + 1]; if (left) conc.wall(b[0], b[1], a[0], a[1], Y.kerbFoot, Y.walk, CONC.walk, 0, 1, 0, 0.1); else conc.wall(a[0], a[1], b[0], b[1], Y.kerbFoot, Y.walk, CONC.walk, 0, 1, 0, 0.1); }      // the back of the walk, facing away from the road
    }
    /* what of a walk, a kerb, an apron or a median lay on a roadway and was cut from it (streets.py: the roadway comes
       first): [kind, how many runs of kerb, (first edge, how many edges) for each, then the outline in centimetres — its
       first point and the steps to the others — turning the positive way]. Kinds as the strips': 3 a walk, 5 an apron,
       6 a paved median (16: tan bricks inside its kerb), 7 a planted one's kerb (its bed: 17), 8 a mulched one's (its bed: 18). Edge i runs from point i
       to the next; a run of kerb has the gutter before it, in the road. A walk and a median stand on walls all round. */
    for (const w of t.w || []) {
      const kind = w[0], nr = w[1], at0 = 2 + 2 * nr, n = (w.length - at0) >> 1; if (n < 3) continue;
      const P = [], fl = [0];
      for (let i = 0, x = 0, z = 0; i < n; i++) { x += w[at0 + 2 * i]; z += w[at0 + 2 * i + 1]; P.push([x / 100, z / 100]); fl.push(x / 10, z / 10); }
      if (kind === 16 || kind === 17 || kind === 18) { poly(flat, Y.median + 0.003, kind === 16 ? BRICKS : kind === 18 ? MULCH : bedLawn(P), fl, 1, ox, oz, 1); continue; }
      const y = kind === 3 ? Y.walk : kind === 5 ? Y.apron : Y.median;
      poly(conc, y, kind === 5 ? CONC.apron : CONC.walk, fl, 1, ox, oz, 1.5);
      if (kind !== 5) for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; conc.wall(b[0], b[1], a[0], a[1], Y.kerbFoot, y, CONC.walk, 0, 1, 0, 0.1); }   // (facing out: the outline turns the positive way)
      if (kind !== 3 && kind !== 5) continue;
      const unit = (x, z) => { const l = Math.hypot(x, z); return l > 1e-6 ? [x / l, z / l] : null; };
      const out = (a, b) => { const d = unit(b[0] - a[0], b[1] - a[1]) || [1, 0]; return [d[1], -d[0]]; };                       // across an edge, outwards
      for (let r = 0; r < nr; r++) {
        const s0 = w[2 + 2 * r], m = w[3 + 2 * r], K = []; for (let k = 0; k <= m; k++) K.push(P[(s0 + k) % n]);
        const N = K.map((p, k) => { const u = k > 0 ? out(K[k - 1], p) : null, v = k < m ? out(p, K[k + 1]) : null; if (!u) return v; if (!v) return u; const h = unit(u[0] + v[0], u[1] + v[1]) || v, q = 1 / Math.max(0.6, h[0] * v[0] + h[1] * v[1]); return [h[0] * q, h[1] * q]; });
        const G = K.map((p, k) => [p[0] + N[k][0] * GUT, p[1] + N[k][1] * GUT]), U = K.map((p, k) => [p[0] - N[k][0] * LAP, p[1] - N[k][1] * LAP]);
        for (const E of [G, U]) for (let pass = 0, moved = true; moved && pass < 6; pass++) {                          // (where the kerb turns in, the gutter's edge would fold back: its points are brought together)
          moved = false;
          for (let i = 0; i < m; i++) if ((E[i + 1][0] - E[i][0]) * (K[i + 1][0] - K[i][0]) + (E[i + 1][1] - E[i][1]) * (K[i + 1][1] - K[i][1]) < -1e-9) { const q = [(E[i][0] + E[i + 1][0]) / 2, (E[i][1] + E[i + 1][1]) / 2]; E[i] = q; E[i + 1] = q; moved = true; }
        }
        for (let i = 0; i < m; i++) { const g = G[i], h = G[i + 1], u = U[i], v = U[i + 1]; conc.up(Y.gutter, CONC.gutter, [g[0], g[1], h[0], h[1], v[0], v[1], u[0], u[1]], ox, oz, 1.5); }
      }
    }
    /* (w31) what the raised beds between a divided street's roadways are covered with where it was read off the aerial picture (data/bedcover.py): bd [what — 0 pale concrete, 1 terracotta paving, 2 bare earth and dry grass, 3 grass, 4–7 low
       planting: dark green, yellow-green, grey-green, rust —, the outline in centimetres, its first point and the steps to the others], laid on the bed; planting stands about a metre and a third apart (its height a guess) */
    for (const q of t.bd || []) {
      const kd = q[0], n = (q.length - 1) >> 1, P = [], fl = [0]; if (n < 3) continue;
      let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (let i = 0, x = 0, z = 0; i < n; i++) { x += q[1 + 2 * i]; z += q[2 + 2 * i]; P.push([x / 100, z / 100]); fl.push(x / 10, z / 10); x0 = Math.min(x0, x / 100); x1 = Math.max(x1, x / 100); z0 = Math.min(z0, z / 100); z1 = Math.max(z1, z / 100); }
      const y = Y.median + (kd ? 0.0065 + 0.0025 * kd : 0.006); if (kd === 0) poly(conc, y, CONC.walk, fl, 1, ox, oz, 1.5); else poly(flat, y, kd === 1 ? TERRACOTTA : kd === 2 ? AREA[3] : kd === 3 ? LAWN : MULCH, fl, 1, ox, oz, 1);
      if (kd < 4) continue;
      const C = PLANTING[kd - 4], S = 1.35;
      for (let gx = Math.floor(x0 / S); gx * S < x1; gx++) for (let gz = Math.floor(z0 / S); gz * S < z1; gz++) {
        const h = hash(gx, gz, 37), px = (gx + 0.2 + (h % 600) / 1000) * S, pz = (gz + 0.2 + ((h >>> 9) % 600) / 1000) * S; let on = false;
        for (let i = 0, j = n - 1; i < n; j = i++) if ((P[i][1] > pz) !== (P[j][1] > pz) && px < P[i][0] + (pz - P[i][1]) / (P[j][1] - P[i][1]) * (P[j][0] - P[i][0])) on = !on;
        if (!on) continue; const r = 0.42 + ((h >>> 17) % 100) / 100 * 0.3;
        const tall = C[1] * (0.8 + ((h >>> 5) % 100) / 100 * 0.45); shrub(px, Y.median - 0.04, pz, r, tall, C[0], h % 100003, Math.min(1, 0.38 / (0.86 * tall)));   // (its body no higher than his knee: he wades through the leaves over it)
      }
    }
    /* painted lines (centimetres) */
    for (const m of t.m || []) {
      const n = (m.length - 2) >> 1, p = new Float32Array(2 * n), w = m[1] / 100, c = MARK[m[0]]; for (let i = 0; i < 2 * n; i++) p[i] = m[2 + i] / 100;
      if (m[0] === 0 || m[0] === 1) { const [L, R] = sides(p, -w / 2, w / 2); ribbon(marks, L, R, Y.mark, c, 0, 0, 1); }
      else dashes(p, DASH[m[0]][0], DASH[m[0]][1], (x0, z0, x1, z1) => { const dx = x1 - x0, dz = z1 - z0, l = Math.hypot(dx, dz) || 1, nx = -dz / l * w / 2, nz = dx / l * w / 2; marks.up(Y.mark, c, [x0 - nx, z0 - nz, x1 - nx, z1 - nz, x1 + nx, z1 + nz, x0 + nx, z0 + nz], 0, 0, 1); });
    }
    /* a lot's stalls (round 7, world.py `sl`): n white lines 4 in wide across the aisle's side, one record a straight run */
    for (const q of t.sl || []) {
      const lx = q[4] / 100, lz = q[5] / 100, L = Math.hypot(lx, lz) || 1, nx = -lz / L * 0.05, nz = lx / L * 0.05;
      for (let k = 0; k < q[6]; k++) { const x0 = (q[0] + q[2] * k) / 100, z0 = (q[1] + q[3] * k) / 100, x1 = x0 + lx, z1 = z0 + lz; marks.up(Y.area + 0.015, PAINT.white, [x0 - nx, z0 - nz, x1 - nx, z1 - nz, x1 + nx, z1 + nz, x0 + nx, z0 + nz], 0, 0, 1); }   // (on the lot's own paving)
    }
    /* (paint, round 7) the paint the bake lays on the decks at entrances, exits and joins of ramps — dotted lines, wide
       channelizing lines, chevrons, what is left of an edge line that gives way (data/paint.py): [colour 0 white / 1
       yellow, then triangles x, z, the deck's height (cm)]; 0.4 cm over the deck's own lines */
    for (const [x, z, h, a, L, w] of t.fb || []) {                                    // (a white line across a ramp's lanes: data/signs.py `bars`)
      const ux = Math.cos(a / 1800 * Math.PI), uz = Math.sin(a / 1800 * Math.PI), y = h / 100 + Y.street + 0.012 + 0.026, p = (o, d) => [x / 100 - uz * o + ux * d, y, z / 100 + ux * o + uz * d];
      for (const P of [[p(-L / 200, -w / 200), p(L / 200, w / 200), p(L / 200, -w / 200)], [p(-L / 200, -w / 200), p(-L / 200, w / 200), p(L / 200, w / 200)]]) { const n = (P[1][2] - P[0][2]) * (P[2][0] - P[0][0]) - (P[1][0] - P[0][0]) * (P[2][2] - P[0][2]); for (const q of n > 0 ? P : [P[0], P[2], P[1]]) marks.v(q[0], q[1], q[2], 0, 1, 0, PAINT.white, 0, 0); }
    }
    for (const q of t.fp || []) {
      const c = q[0] === 1 ? PAINT.yellow : PAINT.white, bed = q[0] === 2 ? CONC.asph : q[0] === 3 ? BEDC : null;   // (w28, 2: no paint, the bed between two decks of a cut where they part: asphalt, level with them; w45, 3: of concrete, duller than theirs)
      for (let k = 1; k + 8 < q.length; k += 9) {
        // (paint lies flat on its deck: a triangle that would stand steeper than 25° spans two decks at two heights — left out)
        const ux = q[k + 3] - q[k], uy = q[k + 5] - q[k + 2], uz = q[k + 4] - q[k + 1], vx = q[k + 6] - q[k], vy = q[k + 8] - q[k + 2], vz = q[k + 7] - q[k + 1];
        const ny = uz * vx - ux * vz, nn = Math.hypot(uy * vz - uz * vy, ny, ux * vy - uy * vx); if (nn < 1e-9 || Math.abs(ny) / nn < 0.9) continue;
        for (const m of [0, 2, 1]) if (bed) { const x = q[k + 3 * m] / 100, z = q[k + 3 * m + 1] / 100, y = q[k + 3 * m + 2] / 100 + Y.street - 0.01; if (q[0] === 2) road.v(x, y, z, 0, 1, 0, FWYASPH[1], (x + ox) / 4, (z + oz) / 4); else conc.v(x, y, z, 0, 1, 0, bed, (x + ox) / 4.57, (z + oz) / 3.66); /* (31/12/2026: each has its place on its picture; at one point of the concrete's it was the joint's own dark, a black floor) */ } else marks.v(q[k + 3 * m] / 100, q[k + 3 * m + 2] / 100 + Y.street + 0.012 + 0.024, q[k + 3 * m + 1] / 100, 0, 1, 0, c, 0, 0);
      }
    }
    /* painted figures: arrows, the word STOP; the yellow pads at the corners (on the walk) */
    for (const f of t.y || []) {
      const x = f[1] / 100, z = f[2] / 100, a = f[3] * Math.PI / 180, cu = Math.cos(a), su = Math.sin(a), pad = f[0] === 8;
      for (const g of FIG[f[0]] || []) { const pts = []; for (let i = 0; i < g.length; i += 2) pts.push(x + cu * g[i] - su * g[i + 1], z + su * g[i] + cu * g[i + 1]); marks.up(pad ? Y.walk + 0.006 : Y.mark, pad ? PAINT.pad : PAINT.white, pts, 0, 0, 1); }
    }
    /* decks in the air: a girder along the line, piers under it */
    for (const e of t.e || []) {
      if (e[0] === 0) continue;                                                      // (the light rail's: below, with its piers)
      if (e[0] === 2) { const [x0, z0, x1, z1] = line(e, 3), h = e[1] / 10; conc.box((x0 + x1) / 2, (z0 + z1) / 2, Math.atan2(z1 - z0, x1 - x0), Math.hypot(x1 - x0, z1 - z0) / 2, e[2] / 10, h - 2.3, h - 0.02, CONC.girder); continue; }   // (a beam from one of its girders to the other, over a pair of piers)
      const p = line(e, 3), h = e[1] / 10, hw = e[2] / 10, rail = false, depth = 1.3, [L, R] = sides(p, -hw, hw), n = p.length >> 1;
      ribbon(conc, L, R, h, CONC.deck, ox, oz, 3);
      for (let i = 0; i < n - 1; i++) {
        conc.wall(R[2 * i], R[2 * i + 1], R[2 * i + 2], R[2 * i + 3], h - depth, h + (rail ? 0.25 : 0.95), CONC.deck, 0, 1, 0, 1);
        conc.wall(L[2 * i + 2], L[2 * i + 3], L[2 * i], L[2 * i + 1], h - depth, h + (rail ? 0.25 : 0.95), CONC.deck, 0, 1, 0, 1);
        // the underside
        for (const [P, k] of [[L, i], [L, i + 1], [R, i], [R, i], [L, i + 1], [R, i + 1]]) conc.v(P[2 * k], h - depth, P[2 * k + 1], 0, -1, 0, CONC.pier, 0, 0);
      }
    }
    /* structures (world.py: structure): freeways, their ramps and the streets that bridge them, each a line with its
       height at every point. A deck of concrete, jointed every 15 ft and along its lanes; its lines; a parapet each side
       where it is up (a point's bits 0, 1: unless another deck joins there); under a bridge its fascia and soffit, under
       fill the retaining walls down to the ground. Heights are GUESSED (data/heights.py). */
    const noLanes = new Set(); { const q = t.fn || []; for (let k = 0; k + 1 < q.length; k += 2) noLanes.add(q[k] * 100000 + q[k + 1]); }   // (paint: segments whose lane lines lie on another road's lanes — a ramp's)
    const opening = new Set(); { const q = t.fo || []; for (let k = 0; k + 2 < q.length; k += 3) for (let i = q[k + 1]; i < q[k + 2]; i++) opening.add(q[k] * 100000 + i); }   // (where one goes in and out of a carpool lane: data/freeway.json `openings`)
    const beside = new Map(); { const q = t.fd || []; for (let k = 0; k + 4 < q.length; k += 5) for (let i = q[k + 1]; i < q[k + 2]; i++) beside.set(q[k] * 100000 + i, [q[k + 3], q[k + 4]]); }   // (w41: the line beside a lane that joins, dotted, or that leaves, none: world.py `fd`)
    const goesOn = new Map(); for (let q = 0; q + 1 < (t.fk || []).length; q += 2) goesOn.set(t.fk[q], t.fk[q + 1]);   // (w45, world.py slopes_go_on: a cut's planted slope that runs on into the next deck, before its first point or past its last)
    let fIndex = 0; const carpool = new Set(t.fh || []), noise = new Map(), steel = new Map();
    { const q = t.sw || []; for (let k = 0; k + 5 < q.length; k += 6) for (let i = q[k + 1]; i < q[k + 2]; i++) noise.set(q[k] * 100000 + i * 4 + q[k + 3], [q[k + 4] / 10, q[k + 5]]); }   // (data/roadside.py: a wall against the noise on a deck's barrier, by its deck, segment and side: how high over the road, which blocks; kind 3: no wall, the tube of an old bridge's rail)
    { const q = t.gr || []; for (let k = 0; k + 3 < q.length; k += 4) for (let i = q[k + 1]; i < q[k + 2]; i++) steel.set(q[k] * 100000 + i * 4 + (q[k + 3] & 3), q[k + 3] >> 2); }                                  // (… and where a bank has a guardrail of steel along its shoulder, not a barrier of concrete; its side + 4: nothing but a dike of asphalt)
    for (const f of t.f || []) {
      const kind = f[0], bridge = (f[1] & 1) === 1, asphalt = (f[1] & 2) === 2, wl = f[2] / 10, wr = f[3] / 10, lanes = f[4], n = (f.length - 6) >> 2, fi_ = fIndex++, on_ = goesOn.get(fi_) || 0;
      if (n < 2) continue;
      const D = new Float32Array(n), C = new Uint8Array(n);                         // (below the ground: its height there, and whether it is covered — bit 24 —: a tunnel)
      for (let i = 0; i < n; i++) { D[i] = f[8 + 4 * i] / 100; C[i] = (f[9 + 4 * i] >> 24) & 3; }       // (bit 25: a portal at this point)
      const low_ = lower('f', fi_), tf = t.tn && t.tn.f, tq = k => (tf && tf[3 * fi_ + k]) || 0;                // (w41: how light its lanes, its right shoulder and its strip by the barrier are)
      const LANE_ = tq(0) ? asphalt ? ofAsphalt(tq(0)) : ofConcrete(tq(0)) : asphalt ? CONC.asph : CONC.fwy, BARR = tq(2) ? ofAsphalt(tq(2)) : CONC.asph;
      const SHOULDER = tq(1) ? tq(1) < (asphalt ? 95 : 80) ? ofAsphalt(tq(1)) : ofConcrete(tq(1)) : CONC.asph;   // (as light as 0.8 of clean concrete it is of concrete)   // (dark asphalt — CONC.asph, SEEN.md D, F — only once the two directions are kept apart: xsec.py ON (off as delivered, round 7 xsec); with the moves off the decks of two directions and of ramps overlapped, and a dark shoulder over another's lanes flickered in stripes (round 7, freeway, bake 9 pictures))
      const LL = new Float32Array(n), LR = new Float32Array(n), MED = new Uint8Array(n), NOE = new Uint8Array(n);   // (world.py, freeway: its lanes' edges drawn in where a lane tapers — bits 32–39, 40–47 —; bit 31: its left edge the middle of a paved median) (paint: bits 51, 52 — no edge line)
      for (let i = 0; i < n; i++) { const b = deckBits(f[9 + 4 * i]); LL[i] = b.ll; LR[i] = b.lr; MED[i] = b.med; NOE[i] = b.nol | (b.nor << 1); }
      const X = new Float32Array(n), Z = new Float32Array(n), H = new Float32Array(n), F = new Uint8Array(n), S = new Float32Array(n), RX = new Float32Array(n), RZ = new Float32Array(n), WL = new Float32Array(n), WR = new Float32Array(n);
      for (let i = 0; i < n; i++) { X[i] = f[6 + 4 * i] / 10; Z[i] = f[7 + 4 * i] / 10; H[i] = f[8 + 4 * i] / 100 + Y.street + 0.012 + (f[9 + 4 * i] & 4 ? 0.03 : 0) - low_ * (f[8 + 4 * i] > 30 ? STEP_UP / STEP : 1); F[i] = f[9 + 4 * i] & 255; WL[i] = wl - ((f[9 + 4 * i] >> 8) & 255) / 10; WR[i] = wr - ((f[9 + 4 * i] >> 16) & 255) / 10; S[i] = i ? S[i - 1] + Math.hypot(X[i] - X[i - 1], Z[i] - Z[i - 1]) : f[5] / 10; }
      for (let i = 0; i < n; i++) { const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1), l = Math.hypot(X[b] - X[a], Z[b] - Z[a]) || 1; RX[i] = -(Z[b] - Z[a]) / l; RZ[i] = (X[b] - X[a]) / l; }
      const LW = f[1] >> 8 ? (f[1] >> 8) / 100 : 3.66, tw = kind < 2 ? lanes * LW : wl + wr - 4.2, at = (i, o) => [X[i] + RX[i] * o, Z[i] + RZ[i] * o];   // o: metres to the right of the line
      const quad = (A, p0, p1, p2, p3, nx, ny, nz, c, uv) => {                    // (uv: u, v of p0 … p3)
        // its two triangles wound to face the way its normal says, whichever side of a deck it stands on (a parapet's
        // faces on the left were wound the right side's way: inside out, so not drawn from the side they face)
        // (from the triangle 0 1 2, or 0 2 3 where 0 1 2 has no area: a parapet that comes down to nothing at one end)
        const side = (a, b, c) => { const ux = c[0] - a[0], uy = c[1] - a[1], uz = c[2] - a[2], vx = b[0] - a[0], vy = b[1] - a[1], vz = b[2] - a[2], X = uy * vz - uz * vy, Yy = uz * vx - ux * vz, Z = ux * vy - uy * vx; return [X * nx + Yy * ny + Z * nz, Math.hypot(X, Yy, Z)]; };
        // (w28: each of the two by itself: where a deck's edges cross at a narrow end the second lay the other way round from the first. One of less than 40 cm² is left out: a hair, no face)
        const a1 = side(p0, p1, p2), a2 = side(p0, p2, p3), f1 = (a1[1] > 1e-6 ? a1 : a2)[0] >= 0, f2 = a2[1] > 1e-6 ? a2[0] >= 0 : f1;
        for (const k of [...(a1[1] < 0.008 ? [] : f1 ? [0, 2, 1] : [0, 1, 2]), ...(a2[1] < 0.008 ? [] : f2 ? [0, 3, 2] : [0, 2, 3])]) { const q = [p0, p1, p2, p3][k]; A.v(q[0], q[1], q[2], nx, ny, nz, c, (uv || CLEAN)[2 * k], (uv || CLEAN)[2 * k + 1]); } };
      /* which way the faces along a deck's edge from P to Q look, on the side of (nx, nz): where a deck narrows, or its median opens, within a few metres, the edge runs aslant and they look as it runs, not as the deck does */
      const edgeWay = (P, Q, nx, nz) => { const x = Q[0] - P[0], z = Q[1] - P[1], l = Math.hypot(x, z); if (l < 0.05 || Math.abs(x * nx + z * nz) <= 0.3 * l) return [nx, nz]; const g = (x * nz - z * nx > 0 ? 1 : -1) / l; return [-z * g, x * g]; };
      const up = h => h > 0.25;
      const LIP = 0.08;                                                              // (B1) the ground's outline is kept to the decimetre: it can hang over the face that ends it across a cut by up to 7 cm, and from the cut its underside showed — a slope's end stands 8 cm out, over the lip (at a tunnel's mouth the bake opens the ground further in: world.py LIP)
      const HEAD = 5.0, GROUND = 0, WALL_T = 0.4;                                    // (a tunnel's ceiling over its road: CLEAR 6.6 less a deck's 1.6 — data/heights.py; the ground's top; a retaining wall's thickness, GUESSED)
      // (bridge: the map's tag; the bake decides what is drawn as one, bit 5)
      // the parapet stands 0.86 m where the deck is a metre up or more; below that it comes down with the deck to nothing
      // at 0.25 m (its end where a ramp comes down to the ground: no block left standing on the ground). Where it begins
      // or ends at height (another deck joins), its end is closed. A bridge is drawn as one (fascia, soffit) where the
      // bake says (bit 5: more than 4 m up); lower it stands on fill held by walls; where the two meet, and where a
      // bridge's deck ends, an abutment wall closes the space under the soffit (bit 4)
      const ph = i => { const v = 0.86 * Math.max(0, Math.min(1, (H[i] - Y.street - 0.25) / 0.75)); return v < 0.05 ? 0 : v; };
      const bseg = i => (F[i] & 32) && (F[i + 1] & 32);
      for (let i = 0; i < n; i++) if (F[i] & 16) {
        const [lx, lz] = at(i, -WL[i]), [rx, rz] = at(i, WR[i]), tx = RZ[i], tz = -RX[i];
        quad(conc, [lx, Y.base, lz], [rx, Y.base, rz], [rx, H[i] - 1.6, rz], [lx, H[i] - 1.6, lz], tx, 0, tz, CONC.wall);
        quad(conc, [rx, Y.base, rz], [lx, Y.base, lz], [lx, H[i] - 1.6, lz], [rx, H[i] - 1.6, rz], -tx, 0, -tz, CONC.wall);
      }
      // (xsec) a face across an end, each way 5 mm apart (whichever side an eye looks from, it meets the one facing it first): the ends of a slope, its guardrail and a wall's barrier where the next stretch is not the same thing
      // (B1) … and its rim closed, each face of it turned outward: a ray that passed the edge of the nearer face met the farther one from behind (a barrier's end at (2272, −613))
      const cap2 = (P, ux, uz, c) => { for (const [d, m] of [[0, 1], [-0.005, -1]]) quad(conc, ...P.map(q => [q[0] + ux * d, q[1], q[2] + uz * d]), ux * m, 0, uz * m, c);
        const mid = [0, 1, 2].map(a => P.reduce((t, q) => t + q[a], 0) / P.length);
        P.forEach((p, q_) => { const q = P[(q_ + 1) % P.length], ex = q[0] - p[0], ey = q[1] - p[1], ez = q[2] - p[2]; let nx_ = ey * uz, ny_ = ez * ux - ex * uz, nz_ = -ey * ux; const l = Math.hypot(nx_, ny_, nz_); if (l < 1e-6) return;
          const sg = ((p[0] + q[0]) / 2 - mid[0]) * nx_ + ((p[1] + q[1]) / 2 - mid[1]) * ny_ + ((p[2] + q[2]) / 2 - mid[2]) * nz_ < 0 ? -1 : 1; quad(conc, p, q, [q[0] - ux * 0.005, q[1], q[2] - uz * 0.005], [p[0] - ux * 0.005, p[1], p[2] - uz * 0.005], nx_ / l * sg, ny_ / l * sg, nz_ / l * sg, c); }); };
      // a W-beam guardrail along a deck's shoulder, from point i to point j (o, oj: its edge's offset there; s: which side), its ends closed where it begins or ends
      const guard = (i, j, o, oj, s, first, last) => {
        const nx = RX[i] * s, nz = RZ[i] * s;
        const [gx0, gz0] = at(i, o - s * 0.35), [gx1, gz1] = at(j, oj - s * 0.35);
        for (const sd of [1, -1]) { const [hx0, hz0] = at(i, o - s * (sd > 0 ? 0.39 : 0.35)), [hx1, hz1] = at(j, oj - s * (sd > 0 ? 0.39 : 0.35));   // (its face to the road 4 cm nearer the road than its back: two faces in one plane, a ray met the back one first)
          quad(conc, [hx0, H[i] + 0.53, hz0], [hx1, H[j] + 0.53, hz1], [hx1, H[j] + 0.84, hz1], [hx0, H[i] + 0.84, hz0], -nx * sd, 0, -nz * sd, CONC.metal); }
        { const [tx0, tz0] = at(i, o - s * 0.39), [tx1, tz1] = at(j, oj - s * 0.39), [ux0, uz0] = at(i, o - s * 0.35), [ux1, uz1] = at(j, oj - s * 0.35);   // (its top and bottom, closing the 4 cm)
          quad(conc, [tx0, H[i] + 0.84, tz0], [tx1, H[j] + 0.84, tz1], [ux1, H[j] + 0.84, uz1], [ux0, H[i] + 0.84, uz0], 0, 1, 0, CONC.metal);
          quad(conc, [tx0, H[i] + 0.53, tz0], [tx1, H[j] + 0.53, tz1], [ux1, H[j] + 0.53, uz1], [ux0, H[i] + 0.53, uz0], 0, -1, 0, CONC.metal);
          const ul = Math.hypot(X[j] - X[i], Z[j] - Z[i]) || 1, ux = (X[j] - X[i]) / ul, uz = (Z[j] - Z[i]) / ul;   // (xsec: its two ends closed where the slope begins or ends)
          if (first) cap2([[tx0, H[i] + 0.53, tz0], [ux0, H[i] + 0.53, uz0], [ux0, H[i] + 0.84, uz0], [tx0, H[i] + 0.84, tz0]], ux, uz, CONC.metal);
          if (last) cap2([[tx1, H[j] + 0.53, tz1], [ux1, H[j] + 0.53, uz1], [ux1, H[j] + 0.84, uz1], [tx1, H[j] + 0.84, tz1]], -ux, -uz, CONC.metal); }
        const ang = Math.atan2(Z[j] - Z[i], X[j] - X[i]);
        for (let c = Math.ceil(S[i] / 1.9) * 1.9; c < S[j]; c += 1.9) { const t = (c - S[i]) / ((S[j] - S[i]) || 1); conc.box(gx0 + (gx1 - gx0) * t + nx * 0.1, gz0 + (gz1 - gz0) * t + nz * 0.1, ang, 0.08, 0.08, H[i] + (H[j] - H[i]) * t, H[i] + (H[j] - H[i]) * t + 0.75, CONC.metal); }
      };
      // the outer rail of a bridge of about 1960 (a row of `sw` of kind 3): 0.69 m of concrete, and on it a tube of steel on short posts every 10 ft, its top 0.91 m over the road
      const TUBE = 0.055, TUBED = hex('#b4b8b6'), tubeOn = (i, j, o, oj, pa, pb) => {
        const [x0, z0] = at(i, o), [x1, z1] = at(j, oj), y0 = H[i] + pa + 0.165, y1 = H[j] + pb + 0.165, nx = RX[i], nz = RZ[i], P = (x, y, z, a) => [x + nx * Math.cos(a) * TUBE, y + Math.sin(a) * TUBE, z + nz * Math.cos(a) * TUBE];
        for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3, b = a + Math.PI / 3, m = a + Math.PI / 6; quad(metal, P(x0, y0, z0, a), P(x1, y1, z1, a), P(x1, y1, z1, b), P(x0, y0, z0, b), nx * Math.cos(m), Math.sin(m), nz * Math.cos(m), TUBED); }
        const ang = Math.atan2(z1 - z0, x1 - x0); for (let c = Math.ceil(S[i] / 3.05) * 3.05; c < S[j]; c += 3.05) { const t_ = (c - S[i]) / ((S[j] - S[i]) || 1), y = y0 + (y1 - y0) * t_; metal.box(x0 + (x1 - x0) * t_, z0 + (z1 - z0) * t_, ang, 0.06, 0.045, y - 0.18, y - 0.03, TUBED); }
      };
      // a wall of blocks against the noise, on the barrier along a deck's edge, from point i to point j (up: its top over the road; kind 0 brown, 1 sand): a pilaster every 5 m, a course of caps
      // (kind 2) a chain-link fence behind the barrier: posts every 3 m, a rail along their tops, its wires aslant both ways — a net of a hand's breadth for one of two inches: a finer one is finer than a pixel from the car
      const chainLink = (i, j, o, oj, s, up) => {
        const A0 = at(i, o + s * 0.52), B0 = at(j, oj + s * 0.52), L = (S[j] - S[i]) || 1, nx = RX[i] * s, nz = RZ[i] * s, lo = 0.84, h = up - lo - 0.05, ang = Math.atan2(B0[1] - A0[1], B0[0] - A0[0]), P = (c, y) => { const t = (c - S[i]) / L; return [A0[0] + (B0[0] - A0[0]) * t, H[i] + (H[j] - H[i]) * t + y, A0[1] + (B0[1] - A0[1]) * t]; };
        const bar = (c0, y0, c1, y1, w, c) => { const a = P(c0, y0), b = P(c1, y1); for (const q of [1, -1]) quad(metal, a, b, [b[0], b[1] + w, b[2]], [a[0], a[1] + w, a[2]], nx * q, 0, nz * q, c); };
        bar(S[i], up - 0.05, S[j], up - 0.05, 0.06, LINKPOST);
        for (let c = Math.ceil(S[i] / 3) * 3; c < S[j]; c += 3) { const p = P(c, 0); metal.box(p[0], p[2], ang, 0.035, 0.035, p[1] + 0.4, p[1] + up + 0.04, LINKPOST); }
        for (let k = Math.ceil((S[i] - h) / LINKNET); k * LINKNET < S[j]; k++) { const c = k * LINKNET, a = Math.max(c, S[i]), b = Math.min(c + h, S[j]); if (b - a < 0.02) continue; bar(a, lo + a - c, b, lo + b - c, 0.016, CHAIN); bar(a, lo + h - (a - c), b, lo + h - (b - c), 0.016, CHAIN); }
      };
      const noiseWall = (i, j, o, oj, s, [up, kind_], first, last) => {
        if (kind_ === 2) { chainLink(i, j, o, oj, s, up); return; }
        const BLOCK = kind_ ? [0.8, 0.7, 0.57] : [0.64, 0.52, 0.42], BLOCK_C = kind_ ? [0.82, 0.73, 0.61] : [0.7, 0.6, 0.5], nx = RX[i] * s, nz = RZ[i] * s, A0 = at(i, o + s * 0.2), B0 = at(j, oj + s * 0.2), A1 = at(i, o + s * 0.4), B1 = at(j, oj + s * 0.4), lo = 0.8, ul = Math.hypot(X[j] - X[i], Z[j] - Z[i]) || 1, ux = (X[j] - X[i]) / ul, uz = (Z[j] - Z[i]) / ul, uv = [S[i] / 3, 0, S[j] / 3, 0, S[j] / 3, up / 3, S[i] / 3, up / 3];
        quad(conc, [A0[0], H[i] + lo, A0[1]], [B0[0], H[j] + lo, B0[1]], [B0[0], H[j] + up, B0[1]], [A0[0], H[i] + up, A0[1]], -nx, 0, -nz, BLOCK, uv);
        quad(conc, [A1[0], H[i] + lo, A1[1]], [B1[0], H[j] + lo, B1[1]], [B1[0], H[j] + up, B1[1]], [A1[0], H[i] + up, A1[1]], nx, 0, nz, BLOCK, uv);
        quad(conc, [A0[0], H[i] + up, A0[1]], [B0[0], H[j] + up, B0[1]], [B1[0], H[j] + up, B1[1]], [A1[0], H[i] + up, A1[1]], 0, 1, 0, BLOCK_C);
        if (first) quad(conc, [A0[0], H[i] + lo, A0[1]], [A1[0], H[i] + lo, A1[1]], [A1[0], H[i] + up, A1[1]], [A0[0], H[i] + up, A0[1]], -ux, 0, -uz, BLOCK);
        if (last) quad(conc, [B0[0], H[j] + lo, B0[1]], [B1[0], H[j] + lo, B1[1]], [B1[0], H[j] + up, B1[1]], [B0[0], H[j] + up, B0[1]], ux, 0, uz, BLOCK);
        const ang = Math.atan2(uz, ux);
        for (let c = Math.ceil(S[i] / 5) * 5; c < S[j]; c += 5) { const t_ = (c - S[i]) / ((S[j] - S[i]) || 1), h = H[i] + (H[j] - H[i]) * t_; conc.box(A0[0] + (B0[0] - A0[0]) * t_ + nx * 0.1, A0[1] + (B0[1] - A0[1]) * t_ + nz * 0.1, ang, 0.2, 0.16, h + lo, h + up + 0.08, BLOCK_C); }
      };
      for (let i = 0; i < n - 1; i++) {
        const j = i + 1, hide = (F[i] & 8) && (F[j] & 8), br = bseg(i);
        const [lx0, lz0] = at(i, -WL[i]), [lx1, lz1] = at(j, -WL[j]), [rx0, rz0] = at(i, WR[i]), [rx1, rz1] = at(j, WR[j]);
        const di = wl - WL[i], dj = wl - WL[j], ei = wr - WR[i], ej = wr - WR[j];             // (bits 8–23: its edges drawn in where it runs on from a narrower deck, world.py DECK_TAPER)
        if (!hide) {                                                                 // the deck: u along (a joint every 15 ft), v across (a joint between lanes)
          // (freeway, round 7) in three strips: the left shoulder, the lanes, the right shoulder — the lanes concrete (or
          // asphalt where the map says: f[1] bit 1), the shoulders dark asphalt (SEEN.md D, F; data/freeway.json)
          const u0 = S[i] / 4.57, u1 = S[j] / 4.57, V = o => (o + tw / 2) / LW;
          // (B1) a deck's surface reaches 1 cm past its two ends: cut at a tile's edge, each half finds its end's direction from its own rounded
          // numbers, and 9 m out from the middle the two ends lay 0.04–0.17 mm apart — a crack right across I-405, and a wheel's ray fell through it
          const past = (k, o) => { const q = at(k, o), e = k === 0 ? -0.01 : k === n - 1 ? 0.01 : 0; return [q[0] + RZ[k] * e, q[1] - RX[k] * e]; };
          const strip = (oi0, oj0, oi1, oj1, c) => { if (oi1 - oi0 < 0.02 && oj1 - oj0 < 0.02) return; const A = past(i, oi0), B = past(j, oj0), C = past(j, Math.max(oj0, oj1)), D = past(i, Math.max(oi0, oi1));
            if (c === CONC.asph || c.road) { quad(road, [A[0], H[i], A[1]], [B[0], H[j], B[1]], [C[0], H[j], C[1]], [D[0], H[i], D[1]], 0, 1, 0, c.road ? c : FWYASPH[kind === 1 ? 1 : 0], [A, B, C, D].flatMap(q => [(q[0] + ox) / 4, (q[1] + oz) / 4])); return; }   // (asphalt has no joints: the streets' own ground)
            quad(conc, [A[0], H[i], A[1]], [B[0], H[j], B[1]], [C[0], H[j], C[1]], [D[0], H[i], D[1]], 0, 1, 0, c, [u0, V(oi0), u1, V(oj0), u1, V(Math.max(oj0, oj1)), u0, V(Math.max(oi0, oi1))]); };
          if (kind < 2) {
            const li = Math.max(-WL[i], Math.min(WR[i], -tw / 2 + LL[i])), lj = Math.max(-WL[j], Math.min(WR[j], -tw / 2 + LL[j])), ri = Math.max(li, Math.min(WR[i], tw / 2 - LR[i])), rj = Math.max(lj, Math.min(WR[j], tw / 2 - LR[j]));
            // (xsec3, round 8) inside a terminal — where its description gives this side's edge line way (paint: bits 51, 52),
            // another deck lies beside at its level — the shoulder takes the lanes' own colour: one surface, so what two decks
            // lay on one another there (two ramps that part or join, the paved wedge to the nose) is the same colour, not a dark
            // shoulder showing through the other's lanes in steps and stripes (the conductor's pictures of o6, S10, S07, S12)
            const LANE = LANE_, SH = (br || kind === 1 || (f[1] & 4)) && !tq(1) ? LANE : SHOULDER, shL = (NOE[i] & 1) || (NOE[j] & 1) ? LANE : SH, shR = (NOE[i] & 2) || (NOE[j] & 2) ? LANE : SH;   // (on a bridge, a ramp and a freeway so marked — f[1] bit 2 — the shoulders are the lanes' own concrete: data/freeway.json `shoulders_as_lanes`)
            if (f[1] & 8) {                                                              // (its shoulders lie under earth and dry leaves, thickest along the barrier: data/freeway.json `dirt`)
              const DUST = asphalt ? ROADDUST : CONCDUST, mid = (a, b) => a + (b - a) * 0.45;
              for (const [a0, a1, b0, b1, k] of [[-WL[i], -WL[j], li, lj, 0], [WR[i], WR[j], ri, rj, 1]]) {
                if (!((F[i] & F[j] & (k ? 2 : 1)) || ((f[9 + 4 * i] >> (28 + k)) & 1))) { if (k) strip(b0, b1, a0, a1, LANE); else strip(a0, a1, b0, b1, LANE); continue; }   // (no barrier on that side: another ramp comes in beside it)
                const m0 = mid(a0, b0), m1 = mid(a1, b1); if (k) { strip(m0, m1, a0, a1, DUST[0]); strip(b0, b1, m0, m1, DUST[1]); } else { strip(a0, a1, m0, m1, DUST[0]); strip(m0, m1, b0, b1, DUST[1]); } }
              strip(li, lj, ri, rj, LANE);
            } else if (f[1] & 16) {                                                      // (its first lane lies on the old median: asphalt from the barrier to 2.3 m past its yellow line, then the lanes' concrete, and past the last lane's line its gutter, 0.7 m, before the shoulder's asphalt — data/freeway.json `mainlines`)
              const mi = Math.min(ri, li + 2.3), mj = Math.min(rj, lj + 2.3), gut = shR === SHOULDER && (shR === CONC.asph || shR.road) ? 0.7 : 0, gi = Math.min(WR[i], ri + gut), gj = Math.min(WR[j], rj + gut);
              const last = f[1] & 32 ? -tw / 2 + (lanes - 1) * LW + 0.3 : 1e9;              // (w41: its last lane was added beside the concrete, of asphalt)
              strip(-WL[i], -WL[j], mi, mj, BARR); if (last < 1e9) { strip(mi, mj, Math.min(last, ri), Math.min(last, rj), LANE); strip(Math.min(last, ri), Math.min(last, rj), ri, rj, FWYLANE); strip(ri, rj, WR[i], WR[j], shR === LANE ? FWYLANE : shR); }
              else { strip(mi, mj, gi, gj, LANE); strip(gi, gj, WR[i], WR[j], shR); }
            } else { strip(-WL[i], -WL[j], li, lj, shL); strip(li, lj, ri, rj, LANE); strip(ri, rj, WR[i], WR[j], shR); }
          } else strip(-WL[i], -WL[j], WR[i], WR[j], CONC.fwy);
          // its lines: the left edge yellow, the right edge white, white 12 ft in every 48 between the lanes (a street's bridge: white edges only)
          const line = (o, w, c, s0, s1, oj = o) => { const A = at(i, o - w / 2), B = at(j, oj - w / 2), C = at(j, oj + w / 2), D = at(i, o + w / 2), d = (S[j] - S[i]) || 1, ta = (s0 - S[i]) / d, tb = (s1 - S[i]) / d;
            const L = (P, Q, t) => [P[0] + (Q[0] - P[0]) * t, H[i] + (H[j] - H[i]) * t + 0.02 + low_ * (H[i] > 0.3 ? STEP_UP / STEP : 1), P[1] + (Q[1] - P[1]) * t];   // (over what it would lie at at level 0: the deck beside it may lie higher)
            quad(marks, L(A, B, ta), L(A, B, tb), L(D, C, tb), L(D, C, ta), 0, 1, 0, c); };
          // (a ramp's edge line only on a side that is not open to another deck: where two ramps run together and merge,
          // one's edge line crossed the other's lane)
          // (the edge lines at the lanes' edges — drawn in where a lane tapers —; the lane lines a lane apart (LW: 12 ft, or as the deck's flags say above bit 8, cm), where they are: a
          // lane that tapers is the one that ends, the others keep their width. A street's bridge: its edges as before)
          const el = kind < 2 ? [-tw / 2 + LL[i], -tw / 2 + LL[j]] : [-tw / 2 + di, -tw / 2 + dj], er = kind < 2 ? [tw / 2 - LR[i], tw / 2 - LR[j]] : [tw / 2 - ei, tw / 2 - ej];
          if ((kind !== 1 || ((F[i] & 1) && (F[j] & 1)) || ((f[9 + 4 * i] >> 28) & 1)) && !((NOE[i] | NOE[j]) & 1))   /* (xsec5: a ramp's edge line also where a rail stands on its outer edge — RAIL_L, bit 28; paint.py page_lines the same) */ line(el[0], 0.15, kind < 2 ? PAINT.yellow : PAINT.white, S[i], S[j], el[1]);
          if ((kind !== 1 || ((F[i] & 2) && (F[j] & 2)) || ((f[9 + 4 * i] >> 29) & 1)) && !((NOE[i] | NOE[j]) & 2)) line(er[0], 0.15, PAINT.white, S[i], S[j], er[1]);
          for (let k = 1; k < lanes && !noLanes.has(fi_ * 100000 + i); k++) {
            const o = -tw / 2 + k * LW;
            if (o < Math.max(el[0], el[1]) + 2 || o > Math.min(er[0], er[1]) - 2) continue;   // (a lane that opens or comes in: no line beside it while it is narrower than a car)
            if (k === 1 && kind === 1 && carpool.has(fi_)) { line(o, 0.2, PAINT.white, S[i], S[j], o); continue; }   // (a ramp's carpool lane, past its meter: one solid line, 8 in — Street View 9/2022 on the ramp from Hawthorne Blvd to I-405 north)
            if (k === 1 && carpool.has(fi_) && !opening.has(fi_ * 100000 + i)) { line(o - 0.25, 0.3, PAINT.white, S[i], S[j], o - 0.25); line(o + 0.25, 0.3, PAINT.white, S[i], S[j], o + 0.25); continue; }   // (paint, D: the carpool lane's buffer, a double wide solid white line — data/paint.py)
            const sp = beside.get(fi_ * 100000 + i); if (sp && sp[0] === k) { if (sp[1]) for (let c = Math.floor(S[i] / 4.57) * 4.57; c < S[j]; c += 4.57) { const a = Math.max(c, S[i]), b = Math.min(c + 0.91, S[j]); if (b > a + 0.05) line(o, 0.2, PAINT.white, a, b, o); } continue; }
            for (let c = Math.floor(S[i] / 14.63) * 14.63; c < S[j]; c += 14.63) { const a = Math.max(c, S[i]), b = Math.min(c + 3.66, S[j]); if (b > a + 0.05) line(o, k === 1 && carpool.has(fi_) ? 0.2 : 0.12, PAINT.white, a, b, o); }
          }
          // a paved median's concrete barrier (bit 31: this deck's left edge is its middle; each direction draws its own half,
          // 0.3 m wide and 0.81 m high, its face sloped as a Type 60's — data/freeway.json, GUESSED)
          if (MED[i] && MED[j]) {
            const A = at(i, -WL[i]), B = at(j, -WL[j]), C = at(i, -WL[i] + 0.3), D = at(j, -WL[j] + 0.3), E = at(i, -WL[i] + 0.08), G = at(j, -WL[j] + 0.08), [fx, fz] = edgeWay(A, B, RX[i], RZ[i]);
            quad(conc, [C[0], H[i], C[1]], [D[0], H[j], D[1]], [G[0], H[j] + 0.81, G[1]], [E[0], H[i] + 0.81, E[1]], fx * 0.9, 0.42, fz * 0.9, CONC.median);
            quad(conc, [E[0], H[i] + 0.81, E[1]], [G[0], H[j] + 0.81, G[1]], [B[0], H[j] + 0.81, B[1]], [A[0], H[i] + 0.81, A[1]], 0, 1, 0, CONC.median);
            if (kind === 1) {                                                          // (31/12/2026: a street's two directions in an open cut have a strip between them, not one middle: each barrier has its back, and an end where its run ends)
              quad(conc, [A[0], H[i], A[1]], [B[0], H[j], B[1]], [B[0], H[j] + 0.81, B[1]], [A[0], H[i] + 0.81, A[1]], -fx, 0, -fz, MEDBACK);
              if (!i || !MED[i - 1]) quad(conc, [A[0], H[i], A[1]], [C[0], H[i], C[1]], [E[0], H[i] + 0.81, E[1]], [A[0], H[i] + 0.81, A[1]], -RZ[i], 0, RX[i], MEDBACK);
              if (j === n - 1 || !MED[j + 1]) quad(conc, [B[0], H[j], B[1]], [D[0], H[j], D[1]], [G[0], H[j] + 0.81, G[1]], [B[0], H[j] + 0.81, B[1]], RZ[j], 0, -RX[j], MEDBACK); }
          }
        }
        const nowall = b => (F[i] & b) && (F[j] & b);                               // (bits 6, 7: no wall on that side — its foot would stand on paving)
        const bankAt = (k, bit) => k >= 0 && k + 1 < n && D[k] > 0.05 && D[k + 1] > 0.05 && ((deckBits(f[9 + 4 * k]).slope >> (bit - 1)) & 1) === 1;   // (data/roadside.py, bits 48/49 of a point above the ground: its fill comes down in a planted bank on that side)
        const steelAt = (k, bit) => bankAt(k, bit) && steel.has(fi_ * 100000 + k * 4 + bit);
        for (const [bit, o, oj, s] of [[1, -WL[i], -WL[j], -1], [2, WR[i], WR[j], 1]]) {
          if (bankAt(i, bit)) {
            // a freeway on fill, where there is room beside it: no wall holds the earth, it comes down 1 : 2 to the ground, bare and dry (Street View along I-405, 8–10/2025), behind a barrier of concrete — or, where one was seen, a W-beam guardrail along the shoulder
            const ei = D[i] * 2.0, ej = D[j] * 2.0, [ax, az] = at(i, o), [bx, bz] = at(j, oj), [px, pz] = at(i, o + s * ei), [qx, qz] = at(j, oj + s * ej), y0 = Y.base - 0.04, hh = hash(Math.round(X[i] * 10), Math.round(Z[i] * 10), 48) % 100 / 100, e = [0.6 - 0.12 * hh, 0.53 - 0.03 * hh, 0.38 - 0.05 * hh].map((v, k) => v * DRYBANK[k]);
            const face = (P0, P1, P2) => { const u = [P1[0] - P0[0], P1[1] - P0[1], P1[2] - P0[2]], v = [P2[0] - P0[0], P2[1] - P0[1], P2[2] - P0[2]]; let N = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]; const l = Math.hypot(...N); if (l < 1e-6) return; if (N[1] < 0) N = N.map(q => -q); quad(flat, P0, P1, P2, P2, N[0] / l, N[1] / l, N[2] / l, e); };   // (w28: with the ground, whose grain it wears)
            face([ax, H[i], az], [bx, H[j], bz], [qx, y0, qz]); face([ax, H[i], az], [qx, y0, qz], [px, y0, pz]);
            const ul = Math.hypot(X[j] - X[i], Z[j] - Z[i]) || 1, ux = (X[j] - X[i]) / ul, uz = (Z[j] - Z[i]) / ul;
            if (!bankAt(i - 1, bit)) quad(conc, [ax, H[i], az], [px, y0, pz], [ax, y0, az], [ax, y0, az], -ux, 0, -uz, CONC.wall);     // (its end, by a bridge or where a wall takes over: a wing wall's face)
            if (!bankAt(j, bit)) quad(conc, [bx, H[j], bz], [qx, y0, qz], [bx, y0, bz], [bx, y0, bz], ux, 0, uz, CONC.wall);
            const loud_ = noise.get(fi_ * 100000 + i * 4 + bit), pa = ph(i), pb = ph(j);
            if (steelAt(i, bit) && steel.get(fi_ * 100000 + i * 4 + bit) === 1) {        // a dike of asphalt where the paving ends, some 15 cm high: it keeps the rain off the bank
              const A = [0, 0.1, 0.3, 0.42].map(e => at(i, o + s * e)), B = [0, 0.1, 0.3, 0.42].map(e => at(j, oj + s * e)), U = [0, 0.14, 0.14, -0.05], nx = RX[i] * s, nz = RZ[i] * s, uv = q => q.flatMap(v => [(v[0] + ox) / 4, (v[2] + oz) / 4]);
              for (let e = 0; e < 3; e++) { const q = [[A[e][0], H[i] + U[e], A[e][1]], [B[e][0], H[j] + U[e], B[e][1]], [B[e + 1][0], H[j] + U[e + 1], B[e + 1][1]], [A[e + 1][0], H[i] + U[e + 1], A[e + 1][1]]]; quad(road, ...q, [-0.8, 0, 0.8][e] * nx, [0.58, 1, 0.58][e], [-0.8, 0, 0.8][e] * nz, FWYASPH[0], uv(q)); }
            } else if (steelAt(i, bit)) guard(i, j, o, oj, s, !steelAt(i - 1, bit), !steelAt(j, bit));
            else if (pa > 0 || pb > 0) {                                                // the barrier of concrete, the parapet's own shape, its back down into the bank
              const nx = RX[i] * s, nz = RZ[i] * s, [cx, cz] = at(i, o), [dx, dz] = at(j, oj), [ex_, ez_] = at(i, o + s * 0.23), [gx_, gz_] = at(j, oj + s * 0.23), [mx, mz] = at(i, o + s * 0.45), [kx, kz] = at(j, oj + s * 0.45);
              quad(conc, [cx, H[i], cz], [dx, H[j], dz], [gx_, H[j] + pb, gz_], [ex_, H[i] + pa, ez_], -nx * 0.9, 0.42, -nz * 0.9, CONC.rail);
              quad(conc, [ex_, H[i] + pa, ez_], [gx_, H[j] + pb, gz_], [kx, H[j] + pb, kz], [mx, H[i] + pa, mz], 0, 1, 0, CONC.rail);
              quad(conc, [mx, H[i] + pa, mz], [kx, H[j] + pb, kz], [kx, H[j] - 0.4, kz], [mx, H[i] - 0.4, mz], nx, 0, nz, CONC.rail);
              if (pa > 0.02 && steelAt(i - 1, bit)) cap2([[cx, H[i], cz], [mx, H[i], mz], [mx, H[i] + pa, mz], [ex_, H[i] + pa, ez_]], -ux, -uz, CONC.rail);
              if (pb > 0.02 && steelAt(j, bit)) cap2([[dx, H[j], dz], [kx, H[j], kz], [kx, H[j] + pb, kz], [gx_, H[j] + pb, gz_]], ux, uz, CONC.rail);
              if (loud_ && loud_[1] !== 3) noiseWall(i, j, o, oj, s, loud_, !noise.has(fi_ * 100000 + (i - 1) * 4 + bit), !noise.has(fi_ * 100000 + j * 4 + bit));
            }
            continue;
          }
          const free = !nowall(bit === 1 ? 64 : 128);
          // (its wall stands wherever the deck is above the ground at all — world.py WALL_UP —, not only from 0.25 m up
          // where its parapet begins: the sliver under a ramp's low end was open to an eye on the ground)
          // (bits 26, 27 of the segment's first point — world.py walls_closing_fill: a side open to another deck whose
          // edge is not in the other's fill, where two decks part at a gore or one reaches past the other: its fill is
          // closed by a wall there too, with no parapet on it)
          const close = !((F[i] & bit) && (F[j] & bit)) && ((f[9 + 4 * i] >> (bit === 1 ? 26 : 27)) & 1) === 1;
          // (bits 28, 29 of the segment's first point — world.py rails_on_outer_edges: the side is the outer edge of the
          // decks taken together at its height, where it parts from another deck: a rail stands on it as a parapet does)
          const rail = k => k >= 0 && k < n - 1 && (((F[k] & bit) && (F[k + 1] & bit)) || ((f[9 + 4 * k] >> (bit === 1 ? 28 : 29)) & 1) === 1);
          // (a rail on an outer edge — not a parapet that stood — stands just OUTSIDE the paving, its traffic face rising from
          // the deck's edge, its back overhanging the fill's wall (which stays at the edge, where its foot was tested): the paved surface ends at the barrier's face. Inside the edge it
          // stood in the way of the wheels where a ramp drawn from its freeway's middle line has its lane on the drawn
          // shoulder — (789, −927), 10 routes held in bake3)
          const sh = rail(i) ? s * 0.45 : 0;   // (round 7, freeway: a parapet too — one barrier, one place, no jog where a parapet meets a rail)
          const on = rail(i), [ax, az] = at(i, o + sh), [bx, bz] = at(j, oj + sh), [cx, cz] = at(i, o + sh - s * 0.45), [dx, dz] = at(j, oj + sh - s * 0.45), [ex, ez] = at(i, o + sh - s * 0.22), [gx, gz] = at(j, oj + sh - s * 0.22);
          const nx = RX[i] * s, nz = RZ[i] * s, loud_ = on && noise.get(fi_ * 100000 + i * 4 + bit), tube = !!loud_ && loud_[1] === 3;
          const [fx, fz] = edgeWay([ax, az], [bx, bz], nx, nz);
          const pa = ph(i) * (tube ? 0.8 : 1), pb = ph(j) * (tube ? 0.8 : 1);
          if (tube && pa > 0.3 && pb > 0.3) tubeOn(i, j, o + sh - s * 0.225, oj + sh - s * 0.225, pa, pb);
          if (loud_ && !tube) noiseWall(i, j, o, oj, s, loud_, !noise.has(fi_ * 100000 + (i - 1) * 4 + bit), !noise.has(fi_ * 100000 + j * 4 + bit));
          if (on && (pa > 0 || pb > 0)) {                                             // the parapet: a Caltrans concrete rail, 0.86 m
            quad(conc, [cx, H[i], cz], [dx, H[j], dz], [gx, H[j] + pb, gz], [ex, H[i] + pa, ez], -fx * 0.9, 0.42, -fz * 0.9, CONC.rail);
            quad(conc, [ex, H[i] + pa, ez], [gx, H[j] + pb, gz], [bx, H[j] + pb, bz], [ax, H[i] + pa, az], 0, 1, 0, CONC.rail);
            quad(conc, [ax, H[i] + pa, az], [bx, H[j] + pb, bz], [bx, H[j], bz], [ax, H[i], az], fx, 0, fz, CONC.rail);
            // its ends, closed where the run of it begins or ends at height (the side before or after it open)
            if (pa > 0.02 && (i === 0 ? false : !rail(i - 1) || steelAt(i - 1, bit))) quad(conc, [cx, H[i], cz], [ex, H[i] + pa, ez], [ax, H[i] + pa, az], [ax, H[i], az], -RZ[i], 0, RX[i], CONC.rail);
            if (pb > 0.02 && (j === n - 1 ? false : !rail(j) || steelAt(j, bit))) quad(conc, [dx, H[j], dz], [gx, H[j] + pb, gz], [bx, H[j] + pb, bz], [bx, H[j], bz], RZ[j], 0, -RX[j], CONC.rail);
          }
          { const [ax, az] = at(i, o), [bx, bz] = at(j, oj);                         // (the fascia and the fill's wall at the deck's edge, as before — tested there for paving, walls_as_drawn; a rail outside the edge overhangs it)
          if (sh && (pa > 0 || pb > 0)) quad(conc, [cx, H[i], cz], [dx, H[j], dz], [bx + nx * 0.45, H[j], bz + nz * 0.45], [ax + nx * 0.45, H[i], az + nz * 0.45], 0, -1, 0, CONC.rail);   // (the rail's underside, over the edge; 31/12/2026: where there is a rail — in a cut there is none, and this strip alone, level with the paving, threw a dark hatched band along it)
          if ((on || (close && !br)) && (br || !free) && (up(H[i]) || up(H[j]))) quad(conc, [ax, H[i], az], [bx, H[j], bz], [bx, H[j] - 1.6, bz], [ax, H[i] - 1.6, az], fx, 0, fz, CONC.deck);   // its fascia
          if ((on || close) && !br && free && (D[i] > 0.005 || D[j] > 0.005)) quad(conc, [ax, H[i], az], [bx, H[j], bz], [bx, Math.min(Y.base, H[j]), bz], [ax, Math.min(Y.base, H[i]), az], fx, 0, fz, CONC.wall,   // (its foot no lower than its top: where the segment comes up out of a cut one end is below the base, and the face was a bow-tie, half of it inside out)
            [S[i] / 3, H[i] / 3, S[j] / 3, H[j] / 3, S[j] / 3, 0, S[i] / 3, 0]); }   // fill held by walls
        }
        if ((br || nowall(64) || nowall(128)) && !hide && (up(H[i]) || up(H[j]))) quad(conc, [lx0, H[i] - 1.6, lz0], [rx0, H[i] - 1.6, rz0], [rx1, H[j] - 1.6, rz1], [lx1, H[j] - 1.6, lz1], 0, -1, 0, br ? CONC.under : CONC.wall);   // the soffit (under fill with a side left open: the fill's underside)
        /* below the ground (a depressed roadway): in an OPEN CUT a retaining wall each side from the roadway up to the
           ground, its top WALL_T thick and a barrier on it, so that the ground does not end in a drop; under COVER (a
           cut-and-cover tunnel) the two walls up to a ceiling HEAD over the road. Inside the box the concrete is darker
           (DARK — GUESSED) and LIT: a row of amber lamps along each upper corner (SEEN.md B; their spacing, 6 m, GUESSED:
           tlamps, drawn by tiles.js always lit). A side open to another deck (bits 0, 1 not set) has no wall. */
        if ((D[i] < -0.05 || D[j] < -0.05) && !hide) {
          const cov = (C[i] & 1) && (C[j] & 1), top = k => cov ? H[k] + HEAD : Math.max(H[k], GROUND), cw = cov ? CONC.dark : CONC.wall;
          const cutSide = (k, bit) => k >= 0 && k + 1 < n && (D[k] < -0.05 || D[k + 1] < -0.05) && !((C[k] & 1) && (C[k + 1] & 1)) && (F[k] & bit) && (F[k + 1] & bit), slopeSide = (k, bit) => cutSide(k, bit) && ((deckBits(f[9 + 4 * k]).slope >> (bit - 1)) & 1);
          for (const [bit, o, oj, s] of [[1, -WL[i], -WL[j], -1], [2, WR[i], WR[j], 1]]) {
            if (!((F[i] & bit) && (F[j] & bit))) continue;
            const [ax, az] = at(i, o), [bx, bz] = at(j, oj), nx = RX[i] * s, nz = RZ[i] * s;
            if (!cov && ((deckBits(f[9 + 4 * i]).slope >> (bit - 1)) & 1)) {   // (world.py slopes_in_cuts, bits 48/49: a planted slope, 1 : 2, up from the deck's edge to the ground, and a W-beam guardrail along the shoulder — SEEN.md B)
              const ei = Math.max(0, -D[i]) * 2.0, ej = Math.max(0, -D[j]) * 2.0, [px, pz] = at(i, o + s * ei), [qx, qz] = at(j, oj + s * ej), hl = Math.hypot(ei, D[i]) || 1;
              const tri = (P0, P1, P2) => { const u = [P1[0] - P0[0], P1[1] - P0[1], P1[2] - P0[2]], v = [P2[0] - P0[0], P2[1] - P0[1], P2[2] - P0[2]]; let N = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]; const l = Math.hypot(...N); if (l < 1e-6) return; if (N[1] < 0) N = N.map(q => -q); quad(flat, P0, P1, P2, P2, N[0] / l, N[1] / l, N[2] / l, BANKC[hash(Math.round(X[i] / 9), Math.round(Z[i] / 9), 61) % 3]); };   // (each triangle faces up, whatever the slope's two ends do: a segment that comes up out of the cut has no slope at one end)
              if (ei > 0.05 || ej > 0.05) { tri([ax, H[i], az], [bx, H[j], bz], [qx, GROUND, qz]); tri([ax, H[i], az], [qx, GROUND, qz], [px, GROUND, pz]); }
              { const [p2, p3] = at(i, o + s * (ei + 0.45)), [q2, q3] = at(j, oj + s * (ej + 0.45)), g_ = GROUND - 0.35; tri([px, GROUND, pz], [qx, GROUND, qz], [q2, g_, q3]); tri([px, GROUND, pz], [q2, g_, q3], [p2, g_, p3]); }   // (31/12/2026) its top goes on for half a step, down under the ground: the ground's outline is kept to the decimetre, and where the cut begins it was opened wider than the slope is there — one saw the sky through the slit
              { // (w28) grown over with shrubs, as the aerial picture has every bank of the I-105's and I-405's ramps: one to some 6 m², clear of the guardrail
                const Ls = Math.hypot(bx - ax, bz - az), up_ = Math.max(Math.hypot(ei, D[i]), Math.hypot(ej, D[j])), nu = Math.max(1, Math.round(Ls / 2.5)), nv = Math.max(1, Math.round(up_ / 2.4)); if (up_ > 1.6) for (let a = 0; a < nu; a++) for (let b = 0; b < nv; b++) { const h0 = hash(Math.round(ax * 10) + a * 37, Math.round(az * 10) + b * 53, 67), r1 = h0 % 997 / 997, r2 = (h0 >>> 10) % 991 / 991, r3 = (h0 >>> 20) % 983 / 983; if (r3 > 0.9) continue;
                  const u = (a + 0.15 + 0.7 * r1) / nu, v = Math.max(1.5 / up_, (b + 0.15 + 0.7 * r2) / nv), f_ = (P, Q, k) => P[k] + (Q[k] - P[k]) * u, A_ = [f_([ax, H[i], az], [bx, H[j], bz], 0), f_([ax, H[i], az], [bx, H[j], bz], 1), f_([ax, H[i], az], [bx, H[j], bz], 2)], B_ = [f_([px, GROUND, pz], [qx, GROUND, qz], 0), GROUND, f_([px, GROUND, pz], [qx, GROUND, qz], 2)], c = [0, 1, 2].map(k => A_[k] + (B_[k] - A_[k]) * v), r = 0.95 + 0.7 * r3 + 0.3 * r1; if (v > 0.99 || GROUND - A_[1] < 0.5) continue;
                  shrub(c[0], c[1] - 0.1, c[2], r, (0.8 + 0.8 * r2) * Math.min(1, 0.55 + v), SHRUB[(h0 >>> 7) % 5], h0 % 100003); } }
              // (xsec, round 7) where the slope begins or ends beside a stretch with a wall (or a mouth), the earth's face across
              // its end, from the deck's edge up the slope to the ground and back down the wall's top: without it the eye in
              // the cut saw past the slope's end into the earth behind the next wall — the back of the ground and of walls far
              // off (the browser's "below the ground … from behind": 1737 rays, bake 10)
              const slopeAt = k => slopeSide(k, bit);
              { const ul = Math.hypot(X[j] - X[i], Z[j] - Z[i]) || 1, ux = (X[j] - X[i]) / ul, uz = (Z[j] - Z[i]) / ul;
                const cap = (cx, cy, cz, ex, ez, sg) => { for (const [d, m] of [[LIP, 1], [-0.03, -1]]) { const k = d * sg; const ox_ = ex - cx, oz_ = ez - cz, ol = Math.hypot(ox_, oz_) || 1, fx = ex + ox_ / ol * 0.8, fz = ez + oz_ / ol * 0.8; quad(conc, [cx + ux * k, cy - 0.4, cz + uz * k], [fx + ux * k, GROUND, fz + uz * k], [cx + ux * k, GROUND, cz + uz * k], [cx + ux * k, GROUND, cz + uz * k], ux * sg * m, 0, uz * sg * m, CONC.wall, [0, (cy - 0.4) / 3, Math.hypot(fx - cx, fz - cz) / 3, 0, 0, 0, 0, 0]); }   // (w41: of concrete, the wall's own return into the bank: a bare brown face of earth 4 m high stood there)
                  // (round 7, the merge) the two faces are the ends of ONE thin solid: its rim closed round the three edges, each rim face
                  // turned outward — a ray that passed the nearer face by less than their 3 cm and met the farther one from behind
                  // (1 of 228096 in the browser: esa-anza-hawthorne-spencer-earl at 3210 m) now meets the rim from its front
                  { const ox_ = ex - cx, oz_ = ez - cz, ol = Math.hypot(ox_, oz_) || 1, hx = ox_ / ol, hz = oz_ / ol, fx = ex + hx * 0.8, fz = ez + hz * 0.8, k1 = -0.03 * sg, Lh = Math.hypot(fx - cx, fz - cz), dv = GROUND - cy + 0.4, nl = Math.hypot(dv, Lh) || 1;
                    const at0 = (x, y, z) => [x + ux * LIP * sg, y, z + uz * LIP * sg], at1 = (x, y, z) => [x + ux * k1, y, z + uz * k1], A_ = [cx, cy - 0.4, cz], B_ = [fx, GROUND, fz], C_ = [cx, GROUND, cz];
                    for (const [P, Q, nx_, ny_, nz_] of [[A_, B_, hx * dv / nl, -Lh / nl, hz * dv / nl], [B_, C_, 0, 1, 0], [C_, A_, -hx, 0, -hz]]) quad(conc, at0(...P), at0(...Q), at1(...Q), at1(...P), nx_, ny_, nz_, CONC.wall); } };   // (ONE triangle — no diagonal for a ray to slip through — reaching under the slope's line: a ray grazing the slope's end meets it)   // (a face each way, 3 cm apart — the page's positions are kept to the centimetre —: whichever side an eye looks from, it meets the one facing it first)
                if (!slopeAt(i - 1) && ei > 0.05 && !(i === 0 && on_ & bit)) cap(ax, H[i], az, px, pz, 1);
                if (!slopeAt(j) && ej > 0.05 && !(j === n - 1 && on_ & bit << 2)) cap(bx, H[j], bz, qx, qz, -1); }
              guard(i, j, o, oj, s, !slopeSide(i - 1, bit) && !(i === 0 && on_ & bit), !slopeSide(j, bit) && !(j === n - 1 && on_ & bit << 2));
              continue;
            }
            // (B1) a wall that takes over from a planted slope, or gives way to one, reaches 0.3 m along it: right at the change the side of the cut was the slope's, half a metre further off than a wall may be
            if (!cov) { const ul = Math.hypot(bx - ax, bz - az) || 1, ex = (bx - ax) / ul * 0.3, ez = (bz - az) / ul * 0.3;
              if (slopeSide(i - 1, bit)) quad(conc, [ax - ex - nx * 0.01, H[i], az - ez - nz * 0.01], [ax - nx * 0.01, H[i], az - nz * 0.01], [ax - nx * 0.01, top(i), az - nz * 0.01], [ax - ex - nx * 0.01, top(i), az - ez - nz * 0.01], -nx, 0, -nz, cw), quad(conc, [ax - ex - nx * 0.004, H[i], az - ez - nz * 0.004], [ax - nx * 0.004, H[i], az - nz * 0.004], [ax - nx * 0.004, top(i), az - nz * 0.004], [ax - ex - nx * 0.004, top(i), az - ez - nz * 0.004], nx, 0, nz, cw), quad(conc, [ax, H[i], az], [ax - nx * 0.01, H[i], az - nz * 0.01], [ax - nx * 0.01, top(i), az - nz * 0.01], [ax, top(i), az], ex / 0.3, 0, ez / 0.3, cw);
              if (slopeSide(j, bit)) quad(conc, [bx - nx * 0.01, H[j], bz - nz * 0.01], [bx + ex - nx * 0.01, H[j], bz + ez - nz * 0.01], [bx + ex - nx * 0.01, top(j), bz + ez - nz * 0.01], [bx - nx * 0.01, top(j), bz - nz * 0.01], -nx, 0, -nz, cw), quad(conc, [bx - nx * 0.004, H[j], bz - nz * 0.004], [bx + ex - nx * 0.004, H[j], bz + ez - nz * 0.004], [bx + ex - nx * 0.004, top(j), bz + ez - nz * 0.004], [bx - nx * 0.004, top(j), bz - nz * 0.004], nx, 0, nz, cw), quad(conc, [bx, H[j], bz], [bx - nx * 0.01, H[j], bz - nz * 0.01], [bx - nx * 0.01, top(j), bz - nz * 0.01], [bx, top(j), bz], -ex / 0.3, 0, -ez / 0.3, cw); }   // (1 cm nearer the road than the slope's end, which lies in the same plane; 31/12/2026: and its back: over the slope, from round the bend, one looks at it from behind)
            quad(conc, [ax, H[i], az], [bx, H[j], bz], [bx, top(j), bz], [ax, top(i), az], -nx, 0, -nz, cw, [S[i] / 3, H[i] / 3, S[j] / 3, H[j] / 3, S[j] / 3, top(j) / 3, S[i] / 3, top(i) / 3]);
            if (cov) continue;
            const [cx, cz] = at(i, o + s * WALL_T), [dx, dz] = at(j, oj + s * WALL_T), [ex, ez] = at(i, o + s * 0.23), [gx, gz] = at(j, oj + s * 0.23);
            const bh = k => 0.86 * Math.max(0, Math.min(1, (-D[k] - 0.25) / 0.75)), pa = bh(i), pb = bh(j);
            if (pa > 0 || pb > 0) {                                                       // the barrier on the wall's top: a Caltrans concrete rail, its sloped face to the road
              quad(conc, [ax, GROUND, az], [bx, GROUND, bz], [gx, GROUND + pb, gz], [ex, GROUND + pa, ez], -nx * 0.9, 0.42, -nz * 0.9, CONC.rail);
              quad(conc, [ex, GROUND + pa, ez], [gx, GROUND + pb, gz], [dx, GROUND + pb, dz], [cx, GROUND + pa, cz], 0, 1, 0, CONC.rail);
              quad(conc, [cx, GROUND + pa, cz], [dx, GROUND + pb, dz], [dx, Y.base, dz], [cx, Y.base, cz], nx, 0, nz, CONC.rail);
              { const ul = Math.hypot(X[j] - X[i], Z[j] - Z[i]) || 1, ux = (X[j] - X[i]) / ul, uz = (Z[j] - Z[i]) / ul, wallAt = k => cutSide(k, bit) && !slopeSide(k, bit);   // (xsec: the barrier's ends closed where the stretch before or after has none — a slope, a mouth)
                if (!wallAt(i - 1) && pa > 0) { cap2([[ax, GROUND, az], [ex, GROUND + pa, ez], [cx, GROUND + pa, cz], [cx, GROUND, cz]], ux, uz, CONC.rail); cap2([[ax, GROUND, az], [cx, GROUND, cz], [cx, Y.base, cz], [ax, Y.base, az]], ux, uz, CONC.rail); }
                if (!wallAt(j) && pb > 0) { cap2([[bx, GROUND, bz], [gx, GROUND + pb, gz], [dx, GROUND + pb, dz], [dx, GROUND, dz]], -ux, -uz, CONC.rail); cap2([[bx, GROUND, bz], [dx, GROUND, dz], [dx, Y.base, dz], [bx, Y.base, bz]], -ux, -uz, CONC.rail); } }
            } else quad(conc, [ax, GROUND, az], [bx, GROUND, bz], [dx, GROUND, dz], [cx, GROUND, cz], 0, 1, 0, CONC.wall);
          }
          if (cov) quad(conc, [lx0, H[i] + HEAD, lz0], [rx0, H[i] + HEAD, rz0], [rx1, H[j] + HEAD, rz1], [lx1, H[j] + HEAD, lz1], 0, -1, 0, CONC.dark);   // the ceiling
          if (cov) for (let c = Math.ceil(S[i] / 6) * 6; c < S[j]; c += 6) {                // its lamps: one each upper corner every 6 m, 0.3 m in from the wall, 0.25 m under the ceiling
            const t = (c - S[i]) / ((S[j] - S[i]) || 1), hy = H[i] + (H[j] - H[i]) * t + HEAD - 0.25, ang = Math.atan2(Z[j] - Z[i], X[j] - X[i]);
            for (const [o0, o1] of [[-WL[i] + 0.3, -WL[j] + 0.3], [WR[i] - 0.3, WR[j] - 0.3]]) { const A = at(i, o0), B = at(j, o1); tlamps.push(A[0] + (B[0] - A[0]) * t, hy, A[1] + (B[1] - A[1]) * t, ang); }
          }
        }
      }
      for (let i = 0; i < n; i++) if (C[i] & 2) {                                    // a portal (bit 25): the face over a tunnel's mouth, from its ceiling up to the ground, facing the open cut
        const fwd = i < n - 1 ? !((C[i] & 1) && (C[i + 1] & 1)) : true, s = fwd ? 1 : -1, tx = RZ[i] * s, tz = -RX[i] * s;
        const [lx, lz] = at(i, -WL[i] - WALL_T), [rx, rz] = at(i, WR[i] + WALL_T);
        quad(conc, [lx, H[i] + HEAD, lz], [rx, H[i] + HEAD, rz], [rx, GROUND, rz], [lx, GROUND, lz], tx, 0, tz, CONC.wall);
        // (B1) its coping, 0.2 m back over the tunnel: the ground is opened 8 cm in under the cover there (world.py LIP), so that its outline, kept to the decimetre, never hangs out over the face
        quad(conc, [lx, GROUND, lz], [rx, GROUND, rz], [rx - tx * 0.2, GROUND, rz - tz * 0.2], [lx - tx * 0.2, GROUND, lz - tz * 0.2], 0, 1, 0, CONC.wall);
      }
    }
    /* (world.py rails_on_outer_edges) where a piece's end is open to a drop — no surface at its height goes on from that
       stretch, and it is not the data's edge — the stretch is closed: a wall from the deck down to the ground, and the
       rail on it as on a deck's side (x: A, B in decimetres in the tile, the deck to the right of A → B; its height, cm) */
    const quadX = (A, p0, p1, p2, p3, nx, ny, nz, c, uv) => {                           // (as the decks' quad above: wound to face the way its normal says)
      const side = (a, b, c) => { const ux = c[0] - a[0], uy = c[1] - a[1], uz = c[2] - a[2], vx = b[0] - a[0], vy = b[1] - a[1], vz = b[2] - a[2], X = uy * vz - uz * vy, Yy = uz * vx - ux * vz, Z = ux * vy - uy * vx; return [X * nx + Yy * ny + Z * nz, Math.hypot(X, Yy, Z)]; };
      const a1 = side(p0, p1, p2), a2 = side(p0, p2, p3), f1 = (a1[1] > 1e-6 ? a1 : a2)[0] >= 0, f2 = a2[1] > 1e-6 ? a2[0] >= 0 : f1;
      for (const k of [...(a1[1] < 0.008 ? [] : f1 ? [0, 2, 1] : [0, 1, 2]), ...(a2[1] < 0.008 ? [] : f2 ? [0, 3, 2] : [0, 2, 3])]) { const q = [p0, p1, p2, p3][k]; A.v(q[0], q[1], q[2], nx, ny, nz, c, (uv || CLEAN)[2 * k], (uv || CLEAN)[2 * k + 1]); } };
    for (const e of t.x || []) {
      const ax = e[0] / 10, az = e[1] / 10, bx = e[2] / 10, bz = e[3] / 10, l = Math.hypot(bx - ax, bz - az); if (l < 0.01) continue;
      const rx = -(bz - az) / l, rz = (bx - ax) / l, h = e[4] / 100 + Y.street + 0.012, p = 0.86 * Math.max(0, Math.min(1, (h - Y.street - 0.25) / 0.75)), ph = p < 0.05 ? 0 : p;
      const P = (x, z, o, y) => [x + rx * o, y, z + rz * o];
      if (e[6]) quadX(conc, P(ax, az, 0, h), P(bx, bz, 0, h), P(bx, bz, 0, h - 1.6), P(ax, az, 0, h - 1.6), -rx, 0, -rz, CONC.deck);   // (a fascia: a bridge drawn there, or the wall's foot would be on paving)
      else quadX(conc, P(ax, az, 0, h), P(bx, bz, 0, h), P(bx, bz, 0, Math.min(Y.base, h)), P(ax, az, 0, Math.min(Y.base, h)), -rx, 0, -rz, CONC.wall);   // (the wall, facing out)
      if (ph > 0) {
        quadX(conc, P(ax, az, 0.45, h), P(bx, bz, 0.45, h), P(bx, bz, 0.22, h + ph), P(ax, az, 0.22, h + ph), rx * 0.9, 0.42, rz * 0.9, CONC.rail);
        quadX(conc, P(ax, az, 0.22, h + ph), P(bx, bz, 0.22, h + ph), P(bx, bz, 0, h + ph), P(ax, az, 0, h + ph), 0, 1, 0, CONC.rail);
        quadX(conc, P(ax, az, 0, h + ph), P(bx, bz, 0, h + ph), P(bx, bz, 0, h), P(ax, az, 0, h), -rx, 0, -rz, CONC.rail);
        quadX(conc, P(ax, az, 0.45, h), P(ax, az, 0.22, h + ph), P(ax, az, 0, h + ph), P(ax, az, 0, h), -rz, 0, rx, CONC.rail);   // (its two ends, closed)
        quadX(conc, P(bx, bz, 0.45, h), P(bx, bz, 0.22, h + ph), P(bx, bz, 0, h + ph), P(bx, bz, 0, h), rz, 0, -rx, CONC.rail);
      }
    }
    /* (xsec, round 7) a terminal's paved gore (world.py gore_aprons): between the main road's and the ramp's lanes'
       near edges, from where they run side by side to the physical nose, ONE surface — ga: [n, then n rows of (main
       lane edge x, z (dm), h (cm), ramp lane edge x, z, h)] — 1 cm under the decks' own surfaces, the shoulders' dark */
    for (const g of t.ga || []) {
      const n = g[0], P = (k, e) => [g[1 + 6 * k + 3 * e] / 10, g[3 + 6 * k + 3 * e] / 100 + Y.street + 0.012, g[2 + 6 * k + 3 * e] / 10];
      const flag = g.length > 1 + 6 * n ? g[1 + 6 * n] : 0, painted = flag & 2 ? flag >> 4 : 0, surf = flag & 3 ? CONC.asph : CONC.fwy;   // (xsec5: the flag after the rows — its ramp's surface, asphalt or concrete; tiles without it: concrete, as before)
      let u = 0;
      for (let k = 0; k + 1 < n; k++) {                                              // (its joints go on from the main road's: across every 15 ft, along from its lane's edge — a point of the texture alone was the joint's own dark)
        const Q = [P(k, 0), P(k + 1, 0), P(k + 1, 1), P(k, 1)], w = (a, b) => Math.hypot(a[0] - b[0], a[2] - b[2]), u1 = u + w(Q[0], Q[1]) / 4.57;
        const up = [[0, 1, 2], [0, 2, 3]].map(q => { const [a, b, c] = q.map(i => Q[i]), e = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], f = [c[0] - a[0], c[1] - a[1], c[2] - a[2]]; return [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]]; }).find(n => Math.hypot(...n) > 0.1 && Math.abs(n[1]) < 0.4 * Math.hypot(...n));
        if (up) { const l = Math.hypot(up[0], up[2]) || 1; for (const g of [1, -1]) quadX(conc, ...Q, g * up[0] / l, 0, g * up[2] / l, CONC.wall); u = u1; continue; }   // (w46: where one of its sides steps up to another height the face between is a wall, seen from either side)
        if (surf === CONC.asph && !(flag & 4 && k + 1 < painted)) quadX(road, ...Q, 0, 1, 0, flag & 2 ? GORE[k + 1 < painted || flag & 8 ? 0 : 1] : FWYASPH[1], Q.flatMap(q => [(q[0] + ox) / 4, (q[2] + oz) / 4])); else quadX(conc, ...Q, 0, 1, 0, CONC.fwy, [u, 0, u1, 0, u1, w(Q[1], Q[2]) / 3.66, u, w(Q[0], Q[3]) / 3.66]);
        u = u1;
      }
    }
    /* (w45) where the paving between two decks of a cut ends against the ground: a face from it up to the ground, its top over the ground's own edge (world.py heads_in_cuts); its foot lies under the bed, whose edge need not be straight */
    for (let q = 0; q + 5 < (t.fw || []).length; q += 6) {
      const [x0, z0, h0, x1, z1, h1] = t.fw.slice(q, q + 6).map(v => v / 100), l = Math.hypot(x1 - x0, z1 - z0) || 1, nx = -(z1 - z0) / l, nz = (x1 - x0) / l;
      quadX(conc, [x0, h0 - 1.6, z0], [x1, h1 - 1.6, z1], [x1, 0, z1], [x0, 0, z0], nx, 0, nz, CONC.wall, [0, h0 / 3, l / 3, h1 / 3, l / 3, 0, 0, 0]); { const bx = nx * 0.18, bz = nz * 0.18; quadX(conc, [x1 - bx, h1 - 1.6, z1 - bz], [x0 - bx, h0 - 1.6, z0 - bz], [x0 - bx, 0, z0 - bz], [x1 - bx, 0, z1 - bz], -nx, 0, -nz, CONC.wall, [l / 3, h1 / 3, 0, h0 / 3, 0, 0, l / 3, 0]); }   /* (w46: and its back: from the other carriageway one looks past the end of that one's wall at it) */ quadX(conc, [x0, 0, z0], [x1, 0, z1], [x1 - nx * 0.18, 0, z1 - nz * 0.18], [x0 - nx * 0.18, 0, z0 - nz * 0.18], 0, 1, 0, CONC.wall);
      for (const [x, z, h, w] of [[x0, z0, h0, -1], [x1, z1, h1, 1]]) quadX(conc, [x, h - 1.6, z], [x - nx * 0.18, h - 1.6, z - nz * 0.18], [x - nx * 0.18, 0, z - nz * 0.18], [x, 0, z], (x1 - x0) / l * w, 0, (z1 - z0) / l * w, CONC.wall);   // (31/12/2026: and its two ends: beside a planted slope one looked in between its two faces)
    }
    /* a crash cushion in front of a rail that begins at height facing its traffic (world.py rails_on_outer_edges, the
       nose of a gore): sand barrels about 3 ft across and as high, yellow (Caltrans A81A's plain shape, GUESSED — the
       sheet not read); d: [height (cm), then x, z of each barrel in decimetres] */
    KIND = 10;
    const barrel = (x, z, y) => {                                                    // (round, its lid dark; for a walker the box about it)
      const P = Array.from({ length: 10 }, (_, k) => [x + 0.44 * Math.cos(k * Math.PI / 5), z + 0.44 * Math.sin(k * Math.PI / 5)]);
      for (let k = 0; k < 10; k++) { const a = P[k], b = P[(k + 1) % 10]; conc.wall(b[0], b[1], a[0], a[1], y, y + 0.84, CUSH, 0.3, 0.6, 0.2, 0.8); conc.wall(b[0], b[1], a[0], a[1], y + 0.84, y + 0.9, CUSHLID, 0.3, 0.6, 0.2, 0.3); for (const q of [[x, z], b, a]) conc.v(q[0], y + 0.9, q[1], 0, 1, 0, CUSHLID, 0.4, 0.4); }
      if (ON) solidBox(KIND, x, z, 1, 0, 0.42, 0.42, 0, y, y + 0.9);
    };
    for (const d of t.d || []) { const h = d[0] / 100 + Y.street + 0.012; for (let q = 1; q + 1 < d.length; q += 2) barrel(d[q] / 10, d[q + 1] / 10, h); }
    /* the light rail in the air, as he photographed it from under it (Nash Street, 22/9/2015, IMG_1787; the clip of 29/12/2022, IMG_7310): each track on a girder of its own, 5 m over the street — a slab 5.2 m wide with a low wall
       along either edge and a wire fence on that, under it a box, 2.3 m from top to bottom, whose sides come in; the track on two strips. Where two girders lie side by side no wall stands between them */
    const boxDeep = h => 2.3 - 0.6 * Math.max(0, Math.min(1, (h - 8.6) / 2.2));      // (over a freeway it lies higher and shallower: what clearance the heights gave it)
    { const G = (t.e || []).filter(e => e[0] === 0).map(e => { const p = line(e, 3); return [p[0], p[1], p[p.length - 2], p[p.length - 1], e[1] / 10, e[2] === 21 ? 2.5 : 10]; });   // (its fence has a post every 2.5 m where he passed under it, every 10 m elsewhere)
      const beside = (x, z, g) => G.some(o => { if (o === g) return false; const dx = o[2] - o[0], dz = o[3] - o[1], q = Math.max(0, Math.min(1, ((x - o[0]) * dx + (z - o[1]) * dz) / (dx * dx + dz * dz || 1))); return Math.abs(o[4] - g[4]) < 1 && Math.hypot(o[0] + dx * q - x, o[1] + dz * q - z) < 2.7; });
      for (const g of G) {
        const [x0, z0, x1, z1, h, apart] = g, l = Math.hypot(x1 - x0, z1 - z0), B = -boxDeep(h); if (l < 0.05) continue; const ux = (x1 - x0) / l, uz = (z1 - z0) / l, a = Math.atan2(uz, ux), E = 0.07;   // (E: each piece runs a little into the next, so that a bend shows no crack)
        const P = (s, o, y) => [x0 + ux * s - uz * o, h + y, z0 + uz * s + ux * o], face = (o0, y0, o1, y1, c, out, up) => quadX(conc, P(-E, o0, y0), P(l + E, o0, y0), P(l + E, o1, y1), P(-E, o1, y1), -uz * out, up, ux * out, c, [0.08, 0.08, 0.92, 0.08, 0.92, 0.92, 0.08, 0.92]);   // (a face along the girder between two points of its section, and which way it looks: to the right, up)
        const thin = (s0, s1, o, y0, y1, out) => quadX(metal, P(s0, o, y0), P(s1, o, y0), P(s1, o, y1), P(s0, o, y1), -uz * out, 0, ux * out, METAL.light);   // (an upright strip of steel along it)
        face(-2.6, 0, 2.6, 0, CONC.deck, 0, 1); face(1.3, B, -1.3, B, CONC.under, 0, -1);
        for (const s of [1, -1]) {
          face(1.6 * s, -0.6, 1.3 * s, B, CONC.girder, 0.985 * s, -0.17); face(2.6 * s, -0.32, 1.6 * s, -0.6, CONC.under, 0.27 * s, -0.963);
          const [mx, , mz] = P(l / 2, 2.6 * s, 0); if (beside(mx, mz, g)) { face(2.6 * s, 0, 2.6 * s, -0.32, CONC.girder, s, 0); continue; }
          // (its wall, the fence's rail and posts, the tracks: the faces one can see and no more — a girder runs along the I-105 for miles, and each piece of it had been 200 triangles)
          for (const k of [1, -1]) face((2.5 + 0.1 * k) * s, -0.32, (2.5 + 0.1 * k) * s, 0.55, CONC.girder, s * k, 0); face(2.4 * s, 0.55, 2.6 * s, 0.55, CONC.girder, 0, 1); face(2.4 * s, -0.32, 2.6 * s, -0.32, CONC.girder, 0, -1);
          for (const k of [1, -1]) thin(-E, l + E, (2.5 + 0.022 * k) * s, 1.6, 1.645, s * k);
          for (let q = apart / 2; q < l; q += apart) for (const k of [1, -1]) { thin(q - 0.025, q + 0.025, (2.5 + 0.025 * k) * s, 0.55, 1.6, s * k); const o0 = (2.475) * s, o1 = 2.525 * s; quadX(metal, P(q + 0.025 * k, o0, 0.55), P(q + 0.025 * k, o1, 0.55), P(q + 0.025 * k, o1, 1.6), P(q + 0.025 * k, o0, 1.6), ux * k, 0, uz * k, METAL.light); }
        }
        for (const o of [-0.72, 0.72]) { face(o - 0.24, 0.12, o + 0.24, 0.12, CONC.groove, 0, 1); for (const k of apart < 5 ? [1, -1] : []) {   // (their sides only where he passed: elsewhere the wall along the edge hides them)
          face(o + 0.24 * k, 0, o + 0.24 * k, 0.12, CONC.groove, k, 0); thin(0, l, o + 0.04 * k, 0.12, 0.27, k); } quadX(metal, P(0, o - 0.04, 0.27), P(l, o - 0.04, 0.27), P(l, o + 0.04, 0.27), P(0, o + 0.04, 0.27), 0, 1, 0, METAL.light); }
      } }
    /* a girder's pier: one column 1.7 m across the track, fluted, widening over its last two metres to the width of the box it carries; over it the pole of the track's wire, on the side the other track is */
    const YB = [hex('#d9b22c'), hex('#1b1c1d')].map(c => c.map(v => v / 0.55));            // (the concrete's own colour taken out: these are tiles)
    const ownRail = (t.e || []).filter(e => e[0] === 0 && e[2] === 21), fluted = (x, z) => ownRail.some(e => Math.hypot(e[3] / 10 - x, e[4] / 10 - z) < 12);   // (the grooves where he saw them: Nash Street's; the rest of the line, along the I-105, plain)
    const railPier = (x, z, ang, h, dn, wide, tiled) => {                                // (wide: under two girders side by side; tiled: by the Mariposa station, a band of yellow and black tiles up each face — his clip IMG_7310)
      const c = Math.cos(ang), s = Math.sin(ang), at = (a, b, y) => [x + c * a - s * b, y, z + s * a + c * b], top = h - boxDeep(h), neck = top - 1.9, A = 0.62, B = 0.85, W = wide ? 3.0 : 1.3, uv = [0.08, 0.1, 0.92, 0.1, 0.92, 0.9, 0.08, 0.9], tip = 1.9 / Math.hypot(1.9, W - B), low = -(W - B) / Math.hypot(1.9, W - B);
      conc.box(x, z, ang, A, B, -dn, neck, CONC.pier); if (wide) conc.box(x, z, ang, A, W, top - 0.01, top + 0.4, CONC.pier);
      for (const e of [1, -1]) {
        quadX(conc, at(A * e, -B, neck), at(A * e, B, neck), at(A * e, W, top), at(A * e, -W, top), c * e, 0, s * e, CONC.pier, uv); quadX(conc, at(-A, B * e, neck), at(A, B * e, neck), at(A, W * e, top), at(-A, W * e, top), -s * e * tip, low, c * e * tip, CONC.pier, uv);
        for (const g of fluted(x, z) ? [-0.5, 0, 0.5] : []) {                        // the grooves
          const f = (A + 0.008) * e, b = g * B, w = g * W; quadX(conc, at(f, b - 0.045, 0.25 - dn), at(f, b + 0.045, 0.25 - dn), at(f, b + 0.045, neck), at(f, b - 0.045, neck), c * e, 0, s * e, CONC.groove, uv); quadX(conc, at(f, b - 0.045, neck), at(f, b + 0.045, neck), at(f, w + 0.06, top), at(f, w - 0.06, top), c * e, 0, s * e, CONC.groove, uv);
          if (tiled && !g) { const S = 0.21, n = Math.floor((neck - 0.3) / S); for (const [face, m] of [[A, 0], [B, 1]]) for (let r = 0; r < n; r++) for (const s2 of [0, 1]) { const y = 0.3 + r * S, o0 = (s2 - 1) * S, d = (face + 0.014) * e, p = (o, yy) => (m ? at(o, d, yy) : at(d, o, yy)); quadX(conc, p(o0, y), p(o0 + S, y), p(o0 + S, y + S), p(o0, y + S), m ? -s * e : c * e, 0, m ? c * e : s * e, YB[(r + s2) % 2], uv); } }
          const k = g * A * 1.3, r = (B + 0.008) * e, q = (W + 0.008) * e; quadX(conc, at(k - 0.045, r, 0.25 - dn), at(k + 0.045, r, 0.25 - dn), at(k + 0.045, r, neck), at(k - 0.045, r, neck), -s * e, 0, c * e, CONC.groove, uv); quadX(conc, at(k - 0.045, r, neck), at(k + 0.045, r, neck), at(k + 0.045, q, top), at(k - 0.045, q, top), -s * e * tip, low, c * e * tip, CONC.groove, uv);
        }
      }
      let to = 1, near = 16; for (const o of t.q || []) { if (o[4] !== 0 && o[4] !== 3 && o[4] !== 4) continue; const dx = o[0] / 10 - x, dz = o[1] / 10 - z, d = Math.hypot(dx, dz), v = dx * -s + dz * c; if (d > 3 && d < near && Math.abs(v) > 0.6 * d) { near = d; to = v > 0 ? 1 : -1; } }
      const [px, , pz] = at(0, wide ? 0 : 2.3 * to, 0), [mx, , mz] = at(0, wide ? 0 : 1.15 * to, 0); metal.box(px, pz, ang, 0.1, 0.1, h, h + 6.3, METAL.light); metal.box(mx, mz, ang, 0.03, 1.15, h + 5.6, h + 5.66, METAL.light);
    };
    /* the other decks' piers: one column with a hammerhead under a narrow deck, two under a wide one */
    const deepFoot = new Map(); for (let k = 0; k + 1 < (t.qd || []).length; k += 2) deepFoot.set(t.qd[k], t.qd[k + 1] / 10);   // (a bent whose foot stands in a cut's slope: down to the cut's floor — world.py ground_with_cuts)
    let qIndex = 0;
    for (const q of t.q || []) {
      const dn = deepFoot.get(qIndex++) || 0;
      const x = q[0] / 10, z = q[1] / 10, ang = q[2] * Math.PI / 180, h = q[3] / 10, depth = q[4] === 0 ? 1.7 : 1.3;
      if (q[4] === 2) {                                                             // under a freeway's deck: round columns (squared here), a cap across them
        const w = q[5] / 10, c = q[6] / 10, sx = Math.sin(ang), cz = Math.cos(ang), top = h - 1.6;
        if (q.length > 7) {                                                         // (columns moved across to free ground: world.py's bent; the cap spans them and the deck's middle 60 %)
          const O = q.slice(7).map(v => v / 10), a = Math.min(c - w * 0.4, Math.min(...O) - 0.8), b = Math.max(c + w * 0.4, Math.max(...O) + 0.8);   // (box sizes are halves)
          for (const o of O) conc.box(x - sx * o, z + cz * o, ang, 0.8, 0.8, Y.base - dn, top - 1.3, CONC.pier);
          conc.box(x - sx * (a + b) / 2, z + cz * (a + b) / 2, ang, 0.9, (b - a) / 2, top - 1.3, top, CONC.pier);
          continue;
        }
        const m = w <= 11 ? 1 : w <= 24 ? 2 : 3;
        for (let k = 0; k < m; k++) { const o = c + (m === 1 ? 0 : (k / (m - 1) - 0.5) * w * 0.62); conc.box(x - sx * o, z + cz * o, ang, 0.8, 0.8, Y.base - dn, top - (m > 1 ? 1.3 : 1.0), CONC.pier); }
        conc.box(x - sx * c, z + cz * c, ang, 0.9, m > 1 ? w * 0.4 : 1.5, top - (m > 1 ? 1.3 : 1.0), top, CONC.pier);
        continue;
      }
      if (q[4] === 0 && q.length > 5) {                                            // (a rail's bent with its column moved, or a straddle bent: world.py's bent_at)
        const O = q.slice(5).map(v => v / 10), sx = Math.sin(ang), cz = Math.cos(ang), a = Math.min(-2.2, Math.min(...O) - 0.85), b = Math.max(2.2, Math.max(...O) + 0.85), top = h - boxDeep(h);
        for (const o of O) conc.box(x - sx * o, z + cz * o, ang, 0.85, 0.7, Y.base - dn, top - 1.0, CONC.pier);
        conc.box(x - sx * (a + b) / 2, z + cz * (a + b) / 2, ang, 0.9, (b - a) / 2, top - 1.0, top, CONC.pier);
        continue;
      }
      if (q[4] === 0 || q[4] === 3 || q[4] === 4) railPier(x, z, ang, h, dn, q[4] === 3, q[4] === 4);
      else if (q[4] !== 1) { conc.box(x, z, ang, 0.85, 0.7, -dn, h - depth - 0.9, CONC.pier); conc.box(x, z, ang, 0.9, 2.2, h - depth - 0.9, h - depth, CONC.pier); }
      else for (const s of [-1, 1]) conc.box(x - Math.sin(ang) * s * 4.2, z + Math.cos(ang) * s * 4.2, ang, 0.8, 0.8, -dn, h - depth, CONC.pier);
    }


    KIND = 4;
    /* round 7 (frontage): the builders' own helpers */
    const rgbLin = v => [lin((v >> 16) & 255), lin((v >> 8) & 255), lin(v & 255)];
    const flatW = (x0, z0, x1, z1, y0, y1, c) => flat.wall(x0, z0, x1, z1, y0, y1, c, 0, 0, 0, 0);
    const ROOF_SOLAR = { on: false }, SOLAR_C = [0.07, 0.09, 0.14], ROOF_SKIRT = { v: 0 };
    const face = (pts, col) => {                                                      // a roof's face from its corners (x, y, z): turned to face up
      const [p0, p1, p2] = pts; let ux = p1[0] - p0[0], uy = p1[1] - p0[1], uz = p1[2] - p0[2], vx = p2[0] - p0[0], vy = p2[1] - p0[1], vz = p2[2] - p0[2];
      let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l; const fl = ny < 0; if (fl) { nx = -nx; ny = -ny; nz = -nz; }
      const ord = pts.length === 3 ? [0, 1, 2] : [0, 1, 2, 0, 2, 3], o2 = fl ? ord.slice().reverse() : ord, same = (p, q) => Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]) + Math.abs(p[2] - q[2]) < 1e-3;
      for (let t = 0; t < o2.length; t += 3) { const [p, q, r] = [pts[o2[t]], pts[o2[t + 1]], pts[o2[t + 2]]]; if (same(p, q) || same(q, r) || same(p, r)) continue; for (const P of [p, q, r]) roofs.v(P[0], P[1], P[2], nx, ny, nz, col); }
      if (ROOF_SOLAR.on && ny < 0.97 && nz > 0.3) {                                   // (run 8) a row's SOLAR panels: on a slope facing south, a dark array inset from its edges, a little proud of the tiles
        let cx = 0, cy = 0, cz = 0; for (const P of pts) { cx += P[0]; cy += P[1]; cz += P[2]; } cx /= pts.length; cy /= pts.length; cz /= pts.length;
        const Q = pts.map(P => [cx + (P[0] - cx) * 0.62 + nx * 0.06, cy + (P[1] - cy) * 0.62 + ny * 0.06, cz + (P[2] - cz) * 0.62 + nz * 0.06]);
        for (let t = 0; t < o2.length; t += 3) for (const k of [o2[t], o2[t + 1], o2[t + 2]]) roofs.v(Q[k][0], Q[k][1], Q[k][2], nx, ny, nz, SOLAR_C);
      }
    };
    const tri2 = (A, p0, p1, p2, col) => {                                           // a triangle seen from either side: each side's normal is its own winding's
      const ux = p1[0] - p0[0], uy = p1[1] - p0[1], uz = p1[2] - p0[2], vx = p2[0] - p0[0], vy = p2[1] - p0[1], vz = p2[2] - p0[2];
      let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz); if (l < 1e-9) return; nx /= l; ny /= l; nz /= l;
      A.v(p0[0], p0[1], p0[2], nx, ny, nz, col); A.v(p1[0], p1[1], p1[2], nx, ny, nz, col); A.v(p2[0], p2[1], p2[2], nx, ny, nz, col);
      A.v(p0[0], p0[1], p0[2], -nx, -ny, -nz, col); A.v(p2[0], p2[1], p2[2], -nx, -ny, -nz, col); A.v(p1[0], p1[1], p1[2], -nx, -ny, -nz, col);
    };
    const both = (pts, col) => tri2(roofs, pts[0], pts[1], pts[2], col);             // an upright triangle seen from either side (a gable's end)
    function flatRoof(P, n, y, col) { const idx = []; ears(P, n, idx); for (let k = 0; k < idx.length; k += 3) for (const i of [idx[k], idx[k + 2], idx[k + 1]]) roofs.v(P[2 * i], y, P[2 * i + 1], 0, 1, 0, col); }
    /** a pitched roof over a rectangle (in the building's own frame u, v; back to x, z by ca, sa) */
    function roofRect(u0, u1, v0, v1, h, shape, pitch, rc, wc, ca, sa, force = false) {
      const X = (u, v) => u * ca - v * sa, Z = (u, v) => u * sa + v * ca, p = (u, v, y) => [X(u, v), y, Z(u, v)];
      const lu = u1 - u0, lv = v1 - v0, alongU = force || lu >= lv, sh = force ? lv : Math.min(lu, lv); pitch *= Math.min(1, 16 / Math.max(1, sh));   // (w28: a block wider than 16 m has a lower slope, not a taller roof: the bake sets its eaves for a rise over 16 m at most — frontage.py tile_row —, and an apartment block 38 m deep stood under a gable 7 m high)
      const rise = pitch * sh / 2, top = h + rise, um = (u0 + u1) / 2, vm = (v0 + v1) / 2;
      if (shape === 4 || (shape === 1 && Math.abs(lu - lv) < 0.2)) { const A = p(um, vm, top); face([p(u0, v0, h), p(u1, v0, h), A], rc); face([p(u1, v0, h), p(u1, v1, h), A], rc); face([p(u1, v1, h), p(u0, v1, h), A], rc); face([p(u0, v1, h), p(u0, v0, h), A], rc); return; }
      if (shape === 3) {                                                              // one slope, rising across the short way
        const hi = h + pitch * sh * 0.5;
        if (alongU) { face([p(u0, v0, h), p(u1, v0, h), p(u1, v1, hi), p(u0, v1, hi)], rc); both([p(u0, v0, h), p(u0, v1, h), p(u0, v1, hi)], wc); both([p(u1, v0, h), p(u1, v1, h), p(u1, v1, hi)], wc); const q0 = p(u0, v1, h), q1 = p(u1, v1, h); flatW(q1[0], q1[2], q0[0], q0[2], h, hi, wc); flatW(q0[0], q0[2], q1[0], q1[2], h, hi, wc); }
        else { face([p(u0, v0, h), p(u0, v1, h), p(u1, v1, hi), p(u1, v0, hi)], rc); both([p(u0, v0, h), p(u1, v0, h), p(u1, v0, hi)], wc); both([p(u0, v1, h), p(u1, v1, h), p(u1, v1, hi)], wc); const q0 = p(u1, v0, h), q1 = p(u1, v1, h); flatW(q1[0], q1[2], q0[0], q0[2], h, hi, wc); flatW(q0[0], q0[2], q1[0], q1[2], h, hi, wc); }
        return;
      }
      const hip = shape === 1 ? sh / 2 : 0;
      if (alongU) {
        const r0 = p(u0 + hip, vm, top), r1 = p(u1 - hip, vm, top);
        face([p(u0, v0, h), p(u1, v0, h), r1, r0], rc); face([p(u1, v1, h), p(u0, v1, h), r0, r1], rc);
        if (hip) { face([p(u1, v0, h), p(u1, v1, h), r1], rc); face([p(u0, v1, h), p(u0, v0, h), r0], rc); } else { both([p(u1, v0, h), p(u1, v1, h), r1], wc); both([p(u0, v1, h), p(u0, v0, h), r0], wc); }
      } else {
        const r0 = p(um, v0 + hip, top), r1 = p(um, v1 - hip, top);
        face([p(u1, v0, h), p(u1, v1, h), r1, r0], rc); face([p(u0, v1, h), p(u0, v0, h), r0, r1], rc);
        if (hip) { face([p(u0, v0, h), p(u1, v0, h), r0], rc); face([p(u1, v1, h), p(u0, v1, h), r1], rc); } else { both([p(u0, v0, h), p(u1, v0, h), r0], wc); both([p(u1, v1, h), p(u0, v1, h), r1], wc); }
      }
    }
    /** a building's roof by its shape (0 flat · 1 hipped · 2 gabled · 3 one slope · 4 pyramidal · 5 a mansard band round a flat top):
        an outline square in itself is cut into rectangles, each with its own roof (an L of a house is two that cross);
        any other a roof from its edges up to one point over its middle */
    function roofOn(P, n, h, shape, pitch, rc, wc, seed, across = null, tall = 0, eave = 0, skirt = 0, mid = null) {
      if (!shape || pitch <= 0) { flatRoof(P, n, h, rc); return; }
      let cx = 0, cz = 0; for (let i = 0; i < n; i++) { cx += P[2 * i]; cz += P[2 * i + 1]; } cx /= n; cz /= n;
      if (shape === 5 && skirt > 0) {
        const SKS = ROOF_SKIRT.v;                                                      // (run 9) the depth per side, dm packed w e n s (0: `skirt` all round)                                                 // (run 8) a TILE SKIRT round a flat middle: each edge's slope `skirt` m deep (the outline inset by it, mitred), rising by the pitch; the middle flat in its own colour
        let ar = 0; for (let i = 0; i < n; i++) { const j = (i + 1) % n; ar += P[2 * i] * P[2 * j + 1] - P[2 * j] * P[2 * i + 1]; } const sg = ar > 0 ? 1 : -1;
        const Q = new Float32Array(2 * n), up = skirt * pitch;
        for (let i = 0; i < n; i++) {
          const a = (i + n - 1) % n, b = (i + 1) % n, e1x = P[2 * i] - P[2 * a], e1z = P[2 * i + 1] - P[2 * a + 1], e2x = P[2 * b] - P[2 * i], e2z = P[2 * b + 1] - P[2 * i + 1], l1 = Math.hypot(e1x, e1z) || 1, l2 = Math.hypot(e2x, e2z) || 1;
          const n1x = -e1z / l1 * sg, n1z = e1x / l1 * sg, n2x = -e2z / l2 * sg, n2z = e2x / l2 * sg;
          const dep = (nx, nz) => { if (!SKS) return skirt; const o = { w: Math.floor(SKS / 1e6) % 100, e: Math.floor(SKS / 1e4) % 100, n: Math.floor(SKS / 100) % 100, s: SKS % 100 }; return (-nx > 0.7 ? o.w : nx > 0.7 ? o.e : nz > 0.7 ? o.n : o.s) / 10; };   // (the inward normal: −x is the west side's)
          const d1 = dep(n1x, n1z), d2 = dep(n2x, n2z), det = n1x * n2z - n1z * n2x;
          if (Math.abs(det) > 0.2) { const ax2 = P[2 * i] + n1x * d1, az2 = P[2 * i + 1] + n1z * d1, bx2 = P[2 * i] + n2x * d2, bz2 = P[2 * i + 1] + n2z * d2, t2 = ((bx2 - ax2) * n2x + (bz2 - az2) * n2z) / (-e1z / l1 * 0 + (e1x / l1) * n2x + (e1z / l1) * n2z || 1e-9); Q[2 * i] = ax2 + e1x / l1 * t2; Q[2 * i + 1] = az2 + e1z / l1 * t2; }
          else { const d = 1 + n1x * n2x + n1z * n2z, k = d > 0.25 ? Math.max(d1, d2) / d : Math.max(d1, d2) * 4; Q[2 * i] = P[2 * i] + (n1x + n2x) * k; Q[2 * i + 1] = P[2 * i + 1] + (n1z + n2z) * k; }
        }
        for (let pass = 0; pass < 4; pass++) {                                         // (run 9) an edge shorter than the skirt is deep: its inset turns over (a face upside down, EN-61's 1.4 m notch) — its two inset corners meet at their middle, the slope a triangle
          let moved = false;
          for (let i = 0; i < n; i++) { const j = (i + 1) % n; if ((Q[2 * j] - Q[2 * i]) * (P[2 * j] - P[2 * i]) + (Q[2 * j + 1] - Q[2 * i + 1]) * (P[2 * j + 1] - P[2 * i + 1]) < -1e-6) { const mx = (Q[2 * i] + Q[2 * j]) / 2, mz = (Q[2 * i + 1] + Q[2 * j + 1]) / 2; Q[2 * i] = Q[2 * j] = mx; Q[2 * i + 1] = Q[2 * j + 1] = mz; moved = true; } }
          if (!moved) break;
        }
        for (let i = 0; i < n; i++) { const j = (i + 1) % n; face([[P[2 * i], h, P[2 * i + 1]], [P[2 * j], h, P[2 * j + 1]], [Q[2 * j], h + up, Q[2 * j + 1]], [Q[2 * i], h + up, Q[2 * i + 1]]], rc); }
        flatRoof(Q, n, h + up, mid || TAR); return;
      }
      if (shape === 5) {                                                              // a band of tile sloping in 0.7 m and up 1 m, the flat top within it (run 4: a tall one holding a storey — `tall` m up, in a quarter of that)
        const up = tall || 1.0, inn = tall ? tall * 0.25 : 0.7;
        const Q = new Float32Array(2 * n); for (let i = 0; i < n; i++) { const dx = P[2 * i] - cx, dz = P[2 * i + 1] - cz, d = Math.hypot(dx, dz) || 1, k = Math.max(0.3, 1 - inn / d); Q[2 * i] = cx + dx * k; Q[2 * i + 1] = cz + dz * k; }
        for (let i = 0; i < n; i++) { const j = (i + 1) % n; face([[P[2 * i], h, P[2 * i + 1]], [P[2 * j], h, P[2 * j + 1]], [Q[2 * j], h + up, Q[2 * j + 1]], [Q[2 * i], h + up, Q[2 * i + 1]]], rc); }
        flatRoof(Q, n, h + up, TAR); return;
      }
      let best = 0, ang = 0;
      for (let i = 0; i < n; i++) { const j = (i + 1) % n, dx = P[2 * j] - P[2 * i], dz = P[2 * j + 1] - P[2 * i + 1], L = Math.hypot(dx, dz); if (L > best) { best = L; ang = Math.atan2(dz, dx); } }
      if (across != null) ang = across;                                               // (run 4: the ridge's way a row gives)
      const ca = Math.cos(ang), sa = Math.sin(ang), U = [], V = [];
      for (let i = 0; i < n; i++) { U.push(P[2 * i] * ca + P[2 * i + 1] * sa); V.push(-P[2 * i] * sa + P[2 * i + 1] * ca); }
      let square = true;
      for (let i = 0; i < n && square; i++) { const j = (i + 1) % n, du = Math.abs(U[j] - U[i]), dv = Math.abs(V[j] - V[i]); if (Math.min(du, dv) > 0.14 * Math.hypot(du, dv) + 0.05) square = false; }
      if (square) {
        const snap = A => { const s = A.slice().sort((a, b) => a - b), o = []; for (const v of s) if (!o.length || v - o[o.length - 1] > 0.45) o.push(v); return o; };
        const us = snap(U), vs = snap(V), nu = us.length - 1, nv = vs.length - 1;
        if (nu >= 1 && nv >= 1 && nu * nv <= 144) {
          const inside = (u, v) => { let c = false; for (let i = 0, j = n - 1; i < n; j = i++) if ((V[i] > v) !== (V[j] > v) && u < U[i] + (v - V[i]) / (V[j] - V[i]) * (U[j] - U[i])) c = !c; return c; };
          const cell = []; for (let b = 0; b < nv; b++) for (let a = 0; a < nu; a++) cell.push(inside((us[a] + us[a + 1]) / 2, (vs[b] + vs[b + 1]) / 2));
          const used = new Uint8Array(nu * nv), R = [];
          for (let b = 0; b < nv; b++) for (let a = 0; a < nu; a++) {
            if (!cell[b * nu + a] || used[b * nu + a]) continue;
            let a1 = a; while (a1 + 1 < nu && cell[b * nu + a1 + 1] && !used[b * nu + a1 + 1]) a1++;
            let b1 = b; for (;;) { if (b1 + 1 >= nv) break; let ok = true; for (let k = a; k <= a1; k++) if (!cell[(b1 + 1) * nu + k] || used[(b1 + 1) * nu + k]) { ok = false; break; } if (!ok) break; b1++; }
            for (let y = b; y <= b1; y++) for (let k = a; k <= a1; k++) used[y * nu + k] = 1;
            R.push([us[a], us[a1 + 1], vs[b], vs[b1 + 1]]);
          }
          if (R.length && R.length <= 10) {
            for (const [u0, u1, v0, v1] of R) {
              if (!eave) { roofRect(u0, u1, v0, v1, h, shape, pitch, rc, wc, ca, sa, across != null); continue; }
              // (run 5) the eave: the roof laid over the rectangle grown by `eave` on every side, its foot lower by the pitch over that, the ridge where it was;
              // under it a soffit in the wall's shade, and a fascia board along its edge
              const e = eave, he = h - pitch * e, X_ = (u, v) => u * ca - v * sa, Z_ = (u, v) => u * sa + v * ca;
              roofRect(u0 - e, u1 + e, v0 - e, v1 + e, he, shape, pitch, rc, wc, ca, sa, across != null);
              const ring = [[u0 - e, v0 - e], [u1 + e, v0 - e], [u1 + e, v1 + e], [u0 - e, v1 + e]], inner = [[u0, v0], [u1, v0], [u1, v1], [u0, v1]], sc = wc.map(v => v * 0.55), fc = wc.map(v => v * 0.85);
              for (let k = 0; k < 4; k++) { const a = ring[k], b = ring[(k + 1) % 4], ia = inner[k], ib = inner[(k + 1) % 4];
                for (const [p0, p1, p2] of [[a, b, ib], [a, ib, ia]]) {                     // (the soffit, facing down: its winding turned to match, by its own cross product)
                  const P0 = [X_(p0[0], p0[1]), Z_(p0[0], p0[1])], P1 = [X_(p1[0], p1[1]), Z_(p1[0], p1[1])], P2 = [X_(p2[0], p2[1]), Z_(p2[0], p2[1])];
                  const up = (P1[1] - P0[1]) * (P2[0] - P0[0]) - (P1[0] - P0[0]) * (P2[1] - P0[1]) > 0;   // (y of (P1−P0) × (P2−P0) > 0: the winding faces up)
                  for (const Q of (up ? [P0, P2, P1] : [P0, P1, P2])) roofs.v(Q[0], he - 0.02, Q[1], 0, -1, 0, sc);
                }
                flatW(X_(b[0], b[1]), Z_(b[0], b[1]), X_(a[0], a[1]), Z_(a[0], a[1]), he - 0.2, he, fc); }
            }
            return;
          }
        }
      }
      let ar = 0; for (let i = 0; i < n; i++) { const j = (i + 1) % n; ar += P[2 * i] * P[2 * j + 1] - P[2 * j] * P[2 * i + 1]; }
      const top = h + pitch * Math.min(8, Math.sqrt(Math.abs(ar) / 2) / 2);
      for (let i = 0; i < n; i++) { const j = (i + 1) % n; face([[P[2 * i], h, P[2 * i + 1]], [P[2 * j], h, P[2 * j + 1]], [cx, top, cz]], rc); }
    }
    /** a rectangle round an outline, along its longest edge: centre, length along (u), width across (v) */
    function rectOf(P, n) {
      let best = 0, ang = 0;
      for (let i = 0; i < n; i++) { const j = (i + 1) % n, dx = P[2 * j] - P[2 * i], dz = P[2 * j + 1] - P[2 * i + 1], L = Math.hypot(dx, dz); if (L > best) { best = L; ang = Math.atan2(dz, dx); } }
      const ux = Math.cos(ang), uz = Math.sin(ang); let a0 = Infinity, a1 = -Infinity, b0 = Infinity, b1 = -Infinity;
      for (let i = 0; i < n; i++) { const a = P[2 * i] * ux + P[2 * i + 1] * uz, b = -P[2 * i] * uz + P[2 * i + 1] * ux; a0 = Math.min(a0, a); a1 = Math.max(a1, a); b0 = Math.min(b0, b); b1 = Math.max(b1, b); }
      if (a1 - a0 < 1) return null; const am = (a0 + a1) / 2, bm = (b0 + b1) / 2;
      return { cx: am * ux - bm * uz, cz: am * uz + bm * ux, l: a1 - a0, w: b1 - b0, ux, uz, vx: -uz, vz: ux };
    }
    /** plain capitals (STROKE) centred at c on a face looking along o, ym its middle's height, ch the letters' height; maxW: the most it may be wide; TK: how thick their strokes are, in sixths of their height */
    function letters(txt, c, o, ym, ch, maxW, col, TK = THICK, into = flat) {
      const wide = l => NARROW[l] ?? 4, T = [...txt].filter(l => STROKE[l]), all = T.reduce((a, l) => a + wide(l) + TK + APART, -APART), u = Math.min(ch / (6 + TK), maxW / all), rx = o[1], rz = -o[0], y0 = ym - 3 * u, h = TK / 2; if (!T.length) return;
      let at = (TK - all) * u / 2; const P = [0, 0, 0, 0, 0, 0, 0, 0];
      for (const l of T) {
        for (const run of STROKE[l]) for (let k = 0; k + 1 < run.length; k++) {
          const [ax, ay] = run[k], [bx, by] = run[k + 1], L = Math.hypot(bx - ax, by - ay), dx = (bx - ax) / L * h, dy = (by - ay) / L * h, e0 = k ? 0.45 : 1, e1 = k + 2 < run.length ? 0.45 : 1;   // (a free end as square as the stroke is thick; at a bend a little over, so that no notch shows)
          P[0] = ax - dx * e0 + dy; P[1] = ay - dy * e0 - dx; P[2] = bx + dx * e1 + dy; P[3] = by + dy * e1 - dx; P[4] = bx + dx * e1 - dy; P[5] = by + dy * e1 + dx; P[6] = ax - dx * e0 - dy; P[7] = ay - dy * e0 + dx;
          for (const m of [0, 1, 2, 0, 2, 3]) { const w = at + P[2 * m] * u; into.v(c[0] + rx * w, y0 + P[2 * m + 1] * u, c[1] + rz * w, o[0], 0, o[1], col); }
        }
        at += (wide(l) + TK + APART) * u;
      }
    }
    /* buildings — each by its KIND (world.py / frontage.py: b[1]; 0–8 as before round 7, then 9 terraced home, 10 strip
       mall, 11 petrol kiosk, 12 big store, 13 utility shed, 14 garage, 15 plain), its facts beside it in bx (frontage.py
       tile_row: roof shape, pitch, roof and wall colours, storeys, front edge, seed, flags, setback, boards, land use) and
       a variation seeded by its map id (bx's seed). Without bx (an older bake) as before. */
    let nb = 0;
    const BX = t.bx || [], NM = t.nm || [];
    /* (1/1/2027) whether a place lies within another of the buildings, one that reaches over y: since a big one stands in pieces, each as high as it was measured, the front of one may be another's back wall — no balcony, no door there */
    let boxes = null;
    const within = (self, [x, z], y) => {
      if (!boxes) boxes = t.b.map(o => { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (let q = 2; q + 1 < o.length; q += 2) { a = Math.min(a, o[q]); c = Math.max(c, o[q]); b = Math.min(b, o[q + 1]); d = Math.max(d, o[q + 1]); } return [a / 10, b / 10, c / 10, d / 10, o[0] / 10]; });
      for (let r = 0; r < boxes.length; r++) { const B = boxes[r]; if (r === self || B[4] <= y || x < B[0] || x > B[2] || z < B[1] || z > B[3]) continue; const o = t.b[r]; let c = false; for (let i = 2, j = o.length - 2; i + 1 < o.length; j = i, i += 2) { const zi = o[i + 1] / 10, zj = o[j + 1] / 10; if ((zi > z) !== (zj > z) && x < o[i] / 10 + (z - zi) / (zj - zi) * (o[j] - o[i]) / 10) c = !c; } if (c) return true; }
      return false;
    };
    for (let bi = 0; bi < (t.b || []).length; bi++) {
      const b = t.b[bi], X = BX[bi] || null;
      const h = b[0] / 10, kind = b[1], n = (b.length - 2) >> 1; if (n < 3) continue;
      const P = line(b, 2), hh = X ? (X[6] * 2654435761) >>> 0 : hash(b[2], b[3], b[4] + 7 * n); nb++;
      const detail = X && (X[7] & 1); KIND = kind === 8 ? 9 : 4;
      if (kind === 8) {                                                               // an open roof on posts (a petrol station's canopy: a deep fascia, pump islands under it)
        const fuel = X && (X[7] & 16), fas = fuel ? 0.85 : 0.25, rcol = fuel ? FASCIA : STYLE[4].roof;
        const idx = []; ears(P, n, idx);
        for (let k = 0; k < idx.length; k += 3) { for (const i of [idx[k], idx[k + 2], idx[k + 1]]) roofs.v(P[2 * i], h, P[2 * i + 1], 0, 1, 0, rcol); for (const i of [idx[k], idx[k + 1], idx[k + 2]]) roofs.v(P[2 * i], h - fas, P[2 * i + 1], 0, -1, 0, STYLE[4].roof); }
        for (let k = 0; k < n; k++) { const m = (k + 1) % n; roofs.wall(P[2 * m], P[2 * m + 1], P[2 * k], P[2 * k + 1], h - fas, h, rcol, 0, 0, 0, 0); if (!fuel && (k % 2 === 0 || n <= 6)) metal.box(P[2 * k], P[2 * k + 1], 0, 0.09, 0.09, 0, h - fas, METAL.post); }
        if (fuel) {                                                                   // columns down its middle line, an island and two pumps at each
          const R = rectOf(P, n); if (R) { const m = Math.max(1, Math.round(R.l / 7)); for (let k = 0; k < m; k++) { const s = (k + 0.5) / m - 0.5, cx = R.cx + R.ux * s * R.l, cz = R.cz + R.uz * s * R.l, a = Math.atan2(R.vz, R.vx);
            metal.box(cx, cz, a, 0.18, 0.18, 0, h - fas, FASCIA); conc.box(cx, cz, a, 2.2, 0.55, 0, 0.18, CONC.walk, ); metal.box(cx + R.vx * 1.2, cz + R.vz * 1.2, a, 0.32, 0.22, 0.18, 1.75, PUMP); metal.box(cx - R.vx * 1.2, cz - R.vz * 1.2, a, 0.32, 0.22, 0.18, 1.75, PUMP); } }
        }
        continue;
      }
      const S = STYLE[ROWOF[kind] ?? 3] || STYLE[3];
      // (round 9, sides) a home or a block near a route whose bake wrote its door, base and parapet (bx[12–16]): its own façade rows (22–25:
      // windows framed, on sills, sized to a 2.9 m storey), its storeys laid between a base and a parapet, each floor storey-high
      const FRONT9 = !!(detail && X.length > 14 && (kind === 0 || kind === 1 || kind === 9));
      const pair = FRONT9 ? (kind === 1 ? 12 : 11) : (ROWOF[kind] ?? 3);
      let c;
      if (X && X[3] >= 0) { const k0 = 0.95 + ((hh >>> 8) % 10) / 100; c = rgbLin(X[3]).map(v => v * k0); }
      else { const tint = S.tints[hh % S.tints.length], k0 = 0.9 + ((hh >>> 8) % 20) / 100; c = [tint[0] * k0, tint[1] * k0, tint[2] * k0]; }
      let g = Math.min(h, S.g), floors = h - g < 1.6 ? 0 : Math.max(1, Math.round((h - g) / S.f));
      if (X && (kind === 0 || kind === 1 || kind === 9 || kind === 3 || kind === 7)) { const lv = Math.max(1, X[4]); if (lv === 1) { g = Math.min(h, Math.max(S.g, h)); floors = 0; } else { g = Math.min(S.g, h / lv); floors = lv - 1; } }
      const hb = FRONT9 ? X[13] / 10 : 0, hp = FRONT9 ? X[14] / 10 : 0;
      if (FRONT9) { const lv = Math.max(1, X[4]), per = Math.max(2.2, (h - hb - hp) / lv); g = per; floors = lv - 1; }
      const fh = floors ? (FRONT9 ? g : (h - g) / floors) : 0;
      const rowG = pair * 2, rowU = pair * 2 + 1, vG0 = 1 - (rowG + 1) / ROWS + 0.002, vG1 = 1 - rowG / ROWS - 0.002, vU0 = 1 - (rowU + 1) / ROWS + 0.002, vU1 = 1 - rowU / ROWS - 0.002;
      let run = ((hh >>> 16) % 7) * S.bay;
      /** does this wall look the way the building's front does (its front edge bx[5], the outline turning the positive way)? */
      const onFront = (ax, az, bx, bz, L) => { const f = X[5]; if (!(f >= 0 && f < n)) return true; const g = (f + 1) % n, dx = P[2 * g] - P[2 * f], dz = P[2 * g + 1] - P[2 * f + 1], l = Math.hypot(dx, dz) || 1; return ((bx - ax) * dx + (bz - az) * dz) / (L * l) > 0.7; };
      const gTex = !FRONT9 && (kind === 0 || kind === 9 || kind === 14) && floors === 0 && h > S.g + 0.4 ? S.g : 0;   // (a one-storey home's wall above its door: plain wall, the sheet's ground row not stretched)
      const vP0 = vG1 - 0.004, vP1 = vG1 - 0.002;                                   // (a sliver of plain wall: the top of the ground row)
      const baseBand = FRONT9 && ((hh >>> 11) & 1), trimC = FRONT9 && X[15] >= 0 ? rgbLin(X[15]) : [[0.86, 0.85, 0.82], [0.12, 0.09, 0.07], [0.6, 0.55, 0.48]][(hh >>> 13) % 3];
      for (let k = 0; k < n; k++) {
        const m = (k + 1) % n, ax = P[2 * k], az = P[2 * k + 1], bx = P[2 * m], bz = P[2 * m + 1], L = Math.hypot(bx - ax, bz - az); if (L < 0.05) continue;
        const bays = Math.max(1, Math.round(L / S.bay)), u0 = run / 4, u1 = u0 + (L > S.bay * 0.8 ? bays : L / S.bay) / 4; run += bays;
        { const q = Math.max(2, Math.ceil(L / 2.5)), ex = (bx - ax) / L, ez = (bz - az) / L; let j = 0; while (j < q && within(bi, [ax + ex * L * (j + 0.5) / q + ez * 0.12, az + ez * L * (j + 0.5) / q - ex * 0.12], h - 0.02)) j++; if (j === q) continue; }   // (1/1/2027: a wall another piece as high stands against from end to end)
        if (FRONT9) {
          const ck = kind === 1 && L > 12 ? c.map(v => v * (1 + ((((hh >>> (k % 16)) & 3) - 1.5) * 0.022))) : c;   // (a long block's walls in two or three tints of one family, as such blocks are painted)
          if (hb > 0.05) walls.wall(bx, bz, ax, az, 0, hb, ck.map(v => v * 0.9), u1, u0, vP0, vP1);
          const gt = floors === 0 ? Math.min(g, 3.1) : g;                          // (a one-storey home's windows at a storey's height: the row 2.9–3.1 m, plain wall above it to the eaves)
          walls.wall(bx, bz, ax, az, hb, hb + gt, ck, u1, u0, vG0, vG1);
          if (gt < g) walls.wall(bx, bz, ax, az, hb + gt, hb + g, ck, u1, u0, vP0, vP1);
          for (let f = 0; f < floors; f++) walls.wall(bx, bz, ax, az, hb + g + f * fh, hb + g + (f + 1) * fh, ck, u1, u0, vU0, vU1);
          if (h - hb - g - floors * fh > 0.05) walls.wall(bx, bz, ax, az, hb + g + floors * fh, h, ck, u1, u0, vP0, vP1);
          const ox = (bz - az) / L, oz = -(bx - ax) / L;                            // (outward: the outline turns the positive way)
          if (baseBand) walls.wall(bx + ox * 0.012, bz + oz * 0.012, ax + ox * 0.012, az + oz * 0.012, 0, 0.45, ck.map(v => v * 0.8), u1, u0, vP0, vP1);   // a darker base band
          if (hp > 0.05) walls.wall(bx + ox * 0.05, bz + oz * 0.05, ax + ox * 0.05, az + oz * 0.05, h - 0.32, h + 0.04, trimC, u1, u0, vP0, vP1);   // the roof's edge: a fascia band at the parapet
          continue;
        }
        if (X && (kind === 5 || kind === 10 || kind === 11) && floors === 0) {      // (round 9, sides) a shop's band over its glass belongs to a TENANT: one plain colour of BOARDS for a building of one name or none; a strip mall's, or one with several names, a colour each along its front, neighbours differing
          const vb = vG0 + (vG1 - vG0) * (98 / 128), yb = g * 98 / 128, tn = kind === 10 || (X[10] | 0) > 1 ? Math.max(2, X[10] | 0) : 1;
          walls.wall(bx, bz, ax, az, 0, yb, c, u1, u0, vG0, vb);
          const parts = k === X[5] ? tn : 1;                                          // (the tenants along the front edge; its other walls the first tenant's)
          for (let q = 0; q < parts; q++) {
            const t0 = q / parts, t1 = (q + 1) / parts, pax = ax + (bx - ax) * t0, paz = az + (bz - az) * t0, pbx = ax + (bx - ax) * t1, pbz = az + (bz - az) * t1;
            const bc = BOARD[((X[6] | 0) + q) % (BOARD.length - 1)];                    // (not the cream board: a band reads dark over the glass)
            walls.wall(pbx, pbz, pax, paz, yb, g, bc.map(v => v * 1.2), u1, u0, vU1 - 0.004, vU1 - 0.002);   // (a pale sliver of the sheet — the top of the shop's upper row — tinted)
          }
          if (h - g > 0.02) walls.wall(bx, bz, ax, az, g, h, c, u1, u0, vP0, vP1);    // (w28: a wall goes up to its roof: up to 1.6 m over the ground storey, too little for another, was left open — 1,454 roofs hung over their walls)
          continue;
        }
        if (gTex) { walls.wall(bx, bz, ax, az, 0, gTex, c, u1, u0, vG0, vG1); walls.wall(bx, bz, ax, az, gTex, h, c, u1, u0, vP0, vP1); }
        else if (kind === 4 && X && X.length > 17 && (X[17] & 16777216) && (X[17] & 67108864) && !onFront(ax, az, bx, bz, L)) {   // (w28, a row's make 'house sides') a block of flats whose street front was seen part by part: its other walls have flats' windows, storey by storey
          const lv = Math.max(1, X[4]), per = h / lv, vF = 1 - 24 / ROWS - 0.002, V = r => [1 - (r + 1) / ROWS + 0.002, 1 - r / ROWS - 0.002];
          for (let f = 0; f < lv; f++) { const gt = Math.min(per, 3.1), [v0, v1] = V(f ? 25 : 24); walls.wall(bx, bz, ax, az, f * per, f * per + gt, c, u1, u0, v0, v1); if (per > gt + 0.02) walls.wall(bx, bz, ax, az, f * per + gt, (f + 1) * per, c, u1, u0, vF - 0.002, vF); }
          continue;
        }
        else if (kind === 4 && X && X.length > 17 && (X[17] & 16777216)) { const vF = 1 - (ROWOF[5] * 2 + 1) / ROWS; walls.wall(bx, bz, ax, az, 0, h, c.map(v => v * 1.12), u1, u0, vF - 0.004, vF - 0.002); continue; }   // (B2, a row's make 'flat wall') brick, block or a tilt-up's panels: a shed's walls plain, not ribbed metal — its doors and windows are the makes' alone
        else { walls.wall(bx, bz, ax, az, 0, g, c, u1, u0, vG0, floors ? vG1 : vG0 + (vG1 - vG0) * Math.min(1, h / S.g)); if (!floors && h - g > 0.02) walls.wall(bx, bz, ax, az, g, h, c, u1, u0, vP0, vP1); }   // (w28: … and up to its roof)
        for (let f = 0; f < floors; f++) walls.wall(bx, bz, ax, az, g + f * fh, g + (f + 1) * fh, c, u1, u0, vU0, vU1);
      }
      // the roof: its shape from the map or the row's guess (bx[0]); colour bx[2]. Without bx: hipped over a small house's four walls, flat otherwise
      let rc;
      if (X && X[2] >= 0) { const k0 = 0.92 + ((hh >>> 4) % 12) / 100; rc = rgbLin(X[2]).map(v => v * k0); }
      else rc = kind === 0 ? [S.roof[0] * (0.8 + (hh % 5) * 0.1), S.roof[1] * (0.8 + (hh % 5) * 0.09), S.roof[2] * (0.8 + (hh % 5) * 0.08)] : S.roof;
      const shape = X ? X[0] : (kind === 0 && n === 4 ? 1 : 0), pitch = X ? X[1] % 1000 / 100 : 0.44;
      const MK = X && X.length > 17 ? X[17] : 0;                                    // (run 4, sides) the front's make (frontage.py MAKE_BIT): bx[17], its numbers bx[18–23]
      let across = null;
      if ((MK & 512) && X[5] >= 0 && X[5] < n) { const e0 = X[5], e1 = (e0 + 1) % n; across = Math.atan2(P[2 * e1 + 1] - P[2 * e0 + 1], P[2 * e1] - P[2 * e0]) + Math.PI / 2; }   // (a ridge across the front: its gable end to the street)
      else if (X && X[1] >= 1000) { let L = 0, a = 0; for (let i = 0; i < n; i++) { const j = (i + 1) % n, dx = P[2 * j] - P[2 * i], dz = P[2 * j + 1] - P[2 * i + 1], l = Math.hypot(dx, dz); if (l > L) { L = l; a = Math.atan2(dz, dx); } } across = a + Math.PI / 2; }   // (a ridge that runs across the longer side, as the laser survey saw it: data/laser.py)
      ROOF_SOLAR.on = !!(MK & 2097152); ROOF_SKIRT.v = X && X.length > 24 ? X[24] | 0 : 0;
      roofOn(P, n, h, shape, pitch, rc, c, X ? X[6] : hh, across, (MK & 16384) && X[22] > 0 ? X[22] / 10 : 0, (MK & 256) && shape && shape !== 5 && X[22] > 0 ? X[22] / 10 : 0, (MK & 262144) && shape === 5 && X[22] > 0 ? X[22] / 10 : 0, X && X[19] >= 0 ? rgbLin(X[19]) : null);
      ROOF_SOLAR.on = false;   // (run 5: a pitched roof's eave, X[22] dm out)
      if ((MK & 256) && X[22] > 0 && !shape) {                                       // a flat roof's broad eave: a slab round its edges, X[22] dm out, its fascia
        const e = X[22] / 10, ec = (X[15] >= 0 ? rgbLin(X[15]) : [0.9, 0.89, 0.86]);
        for (let k = 0; k < n; k++) { const m = (k + 1) % n, ax0 = P[2 * k], az0 = P[2 * k + 1], bx0 = P[2 * m], bz0 = P[2 * m + 1], L0 = Math.hypot(bx0 - ax0, bz0 - az0); if (L0 < 0.3) continue;
          const ox0 = (bz0 - az0) / L0 * e, oz0 = -(bx0 - ax0) / L0 * e, ex = (bx0 - ax0) / L0 * e, ez = (bz0 - az0) / L0 * e;
          flat.up(h + 0.08, ec, [ax0 - ex, az0 - ez, ax0 - ex + ox0, az0 - ez + oz0, bx0 + ex + ox0, bz0 + ez + oz0, bx0 + ex, bz0 + ez], 0, 0, 1);
          flatW(bx0 + ex + ox0, bz0 + ez + oz0, ax0 - ex + ox0, az0 - ez + oz0, h - 0.14, h + 0.08, ec.map(v => v * 0.85)); flatW(ax0 - ex + ox0, az0 - ez + oz0, bx0 + ex + ox0, bz0 + ez + oz0, h - 0.14, h + 0.08, ec.map(v => v * 0.6)); }
      }
      if (!detail) continue;
      // ── the fine parts, near a route or a place (frontage.py DETAIL_M) ──
      const fe = X[5]; if (fe < 0 || fe >= n) continue;
      const ax = P[2 * fe], az = P[2 * fe + 1], bx = P[2 * ((fe + 1) % n)], bz = P[2 * ((fe + 1) % n) + 1], L = Math.hypot(bx - ax, bz - az); if (L < 2) continue;
      const ux = (bx - ax) / L, uz = (bz - az) / L, ox_ = uz, oz_ = -ux;              // along the front, a → b; out of the building (the outline turns the positive way)
      const at = (s, o) => [ax + ux * s + ox_ * o, az + uz * s + oz_ * o];
      const panel = (s0, s1, y0, y1, o, col) => { const [x0, z0] = at(s0, o), [x1, z1] = at(s1, o); flatW(x1, z1, x0, z0, y0, y1, col); };   // (a flat face on the front, facing out)
      const side = (hh >>> 3) & 1;
      // (round 9, sides) a door that reads as one: its leaf with two panels, a frame, a stoop or steps up to it from the ground, a small lamp beside it
      const doorAt = (s, y) => {
        panel(s - 0.62, s + 0.62, y, y + 2.3, 0.03, trimC); panel(s - 0.48, s + 0.48, y, y + 2.12, 0.05, DOOR);
        panel(s - 0.38, s + 0.38, y + 1.15, y + 1.95, 0.058, DOOR.map(v => v * 0.82)); panel(s - 0.38, s + 0.38, y + 0.2, y + 0.95, 0.058, DOOR.map(v => v * 0.82));
        const a = Math.atan2(uz, ux), st = Math.max(1, Math.round(y / 0.17));
        for (let q = 0; q < st; q++) { const [cx, cz] = at(s, 0.35 + (st - 1 - q) * 0.3 + 0.15); conc.box(cx, cz, a, 0.75, 0.15 + 0.15 * (st - 1 - q), 0, Math.max(0.12, (q + 1) * y / st), CONC.walk); }
        const [lx, lz] = at(s + 0.85, 0.08); metal.box(lx, lz, a, 0.08, 0.08, y + 1.75, y + 2.05, [0.9, 0.85, 0.7]);
      };
      if (FRONT9 && kind === 1 && X[12] >= 0 && !within(bi, at(X[12] / 1000 * L, 0.6), 1.2)) doorAt(X[12] / 1000 * L, hb <= 1.3 ? hb : 0);   // a block's entry (the bake's place: its front's middle, GUESSED); (run 4) over a base of more than a half level — a garage storey — the door stands at the ground, no stair out to the kerb
      if (kind === 0 || kind === 9) {
        const doors = kind === 9 ? Math.max(1, Math.round(L / 6.5)) : 1, garage = kind === 0 && (X[7] & 2) && L > 7;
        const gw = garage ? (L > 15 ? 4.9 : 2.75) : 0, gs = garage ? (side ? 0.9 : L - 0.9 - gw) : 0;
        if (garage) {
          panel(gs, gs + gw, 0, 2.15, 0.03, GDOOR); for (let k = 1; k < 4; k++) panel(gs + 0.05, gs + gw - 0.05, k * 0.53 - 0.02, k * 0.53, 0.035, GLINE);
          const dl = X[8] / 10;
          if (dl > 1.5) { const [p0x, p0z] = at(gs - 0.3, 0), [p1x, p1z] = at(gs + gw + 0.3, 0), [p2x, p2z] = at(gs + gw + 0.3, dl), [p3x, p3z] = at(gs - 0.3, dl); flat.up(Y.drive, DRIVE, [p0x, p0z, p3x, p3z, p2x, p2z, p1x, p1z], ox, oz, 1); }
        }
        for (let k = 0; k < doors; k++) {
          const span0 = garage ? (side ? gs + gw + 0.6 : 0.6) : 0.6, span1 = garage ? (side ? L - 0.6 : gs - 0.6) : L - 0.6; if (span1 - span0 < 1.2) break;
          const s = kind === 9 ? (k + 0.5) / doors * L : (FRONT9 && X[12] >= 0 ? X[12] / 1000 * L : span0 + (span1 - span0) * (0.3 + ((hh >>> 5) % 40) / 100));   // (round 9: the bake's door place, the same rule — the lot's path meets it)
          if (FRONT9) doorAt(s, hb); else { panel(s - 0.48, s + 0.48, 0, 2.1, 0.04, DOOR); panel(s - 0.6, s + 0.6, 2.1, 2.25, 0.05, TRIM); }
        }
      } else if (kind === 1 && (X[7] & 4) && floors > 0) {                              // balconies: a slab and a rail at each floor above the ground, every other bay or so
        const nbays = Math.max(1, Math.floor(L / 4.2)); flat.fine = conc.fine = true;
        for (let f = 1; f <= floors; f++) for (let k = 0; k < nbays; k++) {
          if (((hh >>> (k % 13)) + f) % 3 === 0) continue;
          const s = (k + 0.5) * L / nbays, y = hb + g + (f - 1) * fh, [cx, cz] = at(s, 0.65), a = Math.atan2(uz, ux);
          if (within(bi, [cx, cz], y + 0.6)) continue;
          conc.box(cx, cz, a, 1.3, 0.65, y - 0.05, y + 0.1, c);
          if (FRONT9 && X[16] !== 1) {                                             // (round 9, sides) rails that read as iron: a top and a bottom rail, pickets between (a row's `balcony: panels` keeps the solid panel)
            const bar = (s0, o0, s1, o1) => { const [x0, z0] = at(s0, o0), [x1, z1] = at(s1, o1); metal.wall(x0, z0, x1, z1, y + 0.1, y + 1.0, RAIL, 0, 1, 0, 1); metal.wall(x1, z1, x0, z0, y + 0.1, y + 1.0, RAIL, 0, 1, 0, 1); };   // (a picket: a flat bar seen from both sides, 4 triangles)
            const [rx, rz] = at(s, 1.28); metal.box(rx, rz, a, 1.3, 0.03, y + 1.0, y + 1.06, RAIL); metal.box(rx, rz, a, 1.3, 0.02, y + 0.16, y + 0.2, RAIL);
            for (let q = 0; q <= 8; q++) { const sq = s - 1.25 + q * 2.5 / 8; bar(sq - 0.012, 1.28, sq + 0.012, 1.28); }
            for (const e of [-1, 1]) { const [qx, qz] = at(s + e * 1.28, 0.65); metal.box(qx, qz, a + Math.PI / 2, 0.63, 0.03, y + 1.0, y + 1.06, RAIL); for (let q = 0; q <= 2; q++) { const o = 0.2 + q * 0.42; bar(s + e * 1.28, o - 0.012, s + e * 1.28, o + 0.012); } }
          } else {
          const MKb = X && X.length > 17 ? X[17] : 0, PC = (MKb & 4194304) ? PANEL3[k % 3] : RAIL;   // (run 8: a row's `three-colour panels` — pale green, yellow, blue bay by bay)
          const [rx, rz] = at(s, 1.28); metal.box(rx, rz, a, 1.3, 0.025, y + 0.1, y + 1.05, PC);
          for (const e of [-1, 1]) { const [qx, qz] = at(s + e * 1.28, 0.65); metal.box(qx, qz, a + Math.PI / 2, 0.63, 0.025, y + 0.1, y + 1.05, PC); }
          }
        }
        flat.fine = conc.fine = false;
      }
      // (round 9, sides) the front parts a building's row names (frontage.py PART_BIT; bx[7] bits 64 – 512), each cheap: boxes and panels
      if (X[7] & 960 && !within(bi, at(L / 2, 0.6), 1.2)) {
        const ang = Math.atan2(uz, ux), gh = Math.min(g, 2.6);
        if (X[7] & 64) {                                                              // cars under the upper floor, open to the street: the ground floor's front a dark bay on posts under a beam
          panel(0.15, L - 0.15, 0, gh - 0.05, 0.02, CARPORT_DARK);
          const nb = Math.max(1, Math.round((L - 0.3) / 2.8));
          for (let k = 0; k <= nb; k++) { const [px, pz] = at(0.15 + (L - 0.3) * k / nb, 0.12); metal.box(px, pz, ang, 0.1, 0.1, 0, gh, c); }
          const [qx, qz] = at(L / 2, 0.12); conc.box(qx, qz, ang, L / 2, 0.14, gh, gh + 0.3, c.map(v => v * 0.92));
        }
        if ((X[7] & 128) && floors > 0) {                                             // an outside stair up the front to a gallery along the floor above, with its railing
          const nst = Math.max(8, Math.round((hb + g) / 0.18)), run = nst * 0.27, s1 = side ? 0.6 + run : L - 0.6, s0 = s1 - run, rail = RAIL;
          if (s0 > 0.3 && s1 < L - 0.3) {
            for (let k = 0; k < nst; k++) { const s = side ? s1 - (k + 0.5) * run / nst : s0 + (k + 0.5) * run / nst, y = (k + 1) * (hb + g) / nst, [px, pz] = at(s, 0.7); conc.box(px, pz, ang, run / nst / 2 + 0.01, 0.55, y - 0.06, y, c.map(v => v * 0.9)); }
            const [hx, hz] = at((s0 + s1) / 2, 1.27); metal.box(hx, hz, ang, run / 2, 0.025, g * 0.5 + 0.4, g * 0.5 + 0.48, rail);
          }
          const [gx, gz] = at(L / 2, 0.6); conc.box(gx, gz, ang, L / 2 - 0.1, 0.6, hb + g - 0.18, hb + g, c.map(v => v * 0.9));   // the gallery
          const [rx, rz] = at(L / 2, 1.18); metal.box(rx, rz, ang, L / 2 - 0.1, 0.025, hb + g, hb + g + 1.0, rail); metal.box(rx, rz, ang, L / 2 - 0.1, 0.03, hb + g + 0.97, hb + g + 1.03, rail);
          const np = Math.max(1, Math.round(L / 3)); for (let k = 0; k <= np; k++) { const [px, pz] = at(0.2 + (L - 0.4) * k / np, 1.1); metal.box(px, pz, ang, 0.05, 0.05, 0, hb + g - 0.18, rail); }
        }
        if (X[7] & 256) {                                                             // an entry canopy over the door at the front's middle, on two posts
          const [cx, cz] = at(L / 2, 0.9); conc.box(cx, cz, ang, 1.3, 0.9, 2.55, 2.75, TRIM);
          for (const e of [-1, 1]) { const [px, pz] = at(L / 2 + e * 1.15, 1.65); metal.box(px, pz, ang, 0.05, 0.05, 0, 2.55, TRIM); }
        }
        if ((X[7] & 512) && !(MK & 4096)) { const s0 = side ? 1.0 : L - 4.2; if (s0 > 0.2 && s0 + 3.2 < L) panel(s0, s0 + 3.2, 0, 2.0, 0.02, CARPORT_DARK); }   // a garage's mouth at the front (a ramp down to a half-sunk garage: the mouth only)
      }
      // (run 4, sides) the front's MAKE a row names (frontage.py MAKE_BIT, bx[17]; accent bx[18], accent2 bx[19], a place bx[20–21], eave bx[22], count bx[23]):
      // one builder each, boxes and panels, reused by every building whose row names it
      if (MK) {
        // (run 5, sides) a make covers the WHOLE street face: every edge that faces as the front does and lies within 3.5 m of its line (a front
        // with jogs is several edges: EN-61, EN-69); the builders that stand once on a front (garages, stairs, a portico, the mouth) on the main edge only
        const fnx = ox_, fnz = oz_, face = [];
        for (let k = 0; k < n; k++) { const m = (k + 1) % n, qx = P[2 * k], qz = P[2 * k + 1], rx = P[2 * m], rz = P[2 * m + 1], Lk = Math.hypot(rx - qx, rz - qz); if (Lk < 2) continue;
          const nx_ = (rz - qz) / Lk, nz_ = -(rx - qx) / Lk, off = ((qx + rx) / 2 - ax) * fnx + ((qz + rz) / 2 - az) * fnz; if (nx_ * fnx + nz_ * fnz > 0.9 && Math.abs(off) < 3.5) face.push([qx, qz, rx, rz, k === fe]); }
        for (const [ax, az, bx, bz, main] of face) {
        const L = Math.hypot(bx - ax, bz - az), ux = (bx - ax) / L, uz = (bz - az) / L, ox_ = uz, oz_ = -ux;
        const at = (s, o) => [ax + ux * s + ox_ * o, az + uz * s + oz_ * o];
        const panel = (s0, s1, y0, y1, o, col) => { const [x0, z0] = at(s0, o), [x1, z1] = at(s1, o); flatW(x1, z1, x0, z0, y0, y1, col); };
        const AC = X[18] >= 0 ? rgbLin(X[18]) : c.map(v => v * 0.7), AC2 = X[19] >= 0 ? rgbLin(X[19]) : GDOOR, ang = Math.atan2(uz, ux), cnt = X[23] | 0, top1 = hb + g;
        if ((MK & 1) && main) {                                                                 // garages: wide sectional doors across the ground storey
          const N = Math.max(1, cnt || 2), gap = 0.7, w = Math.min(5.0, (L - gap * (N + 1)) / N);
          if (w > 1.5) for (let k = 0; k < N; k++) { const s0 = gap + k * (w + gap) + (L - N * w - (N + 1) * gap) / 2; panel(s0, s0 + w, 0, 2.2, 0.03, AC2); for (let q = 1; q < 4; q++) panel(s0 + 0.05, s0 + w - 0.05, q * 0.55 - 0.02, q * 0.55, 0.036, AC2.map(v => v * 0.8)); }
        }
        if (MK & 2) {                                                                 // a tall parapet band of vertical boards over the ground storey, standing up past its roof
          const y0 = Math.min(2.45, h - 0.6), y1 = h + 0.55; panel(0, L, y0, y1, 0.07, AC);
          const [cx, cz] = at(L / 2, 0.035); conc.box(cx, cz, ang, L / 2, 0.035, h, y1, AC.map(v => v * 0.9));
          if (L < 40) for (let s0 = 0.3; s0 < L - 0.1; s0 += 0.3) panel(s0 - 0.012, s0 + 0.012, y0, y1, 0.075, AC.map(v => v * 0.72));
        }
        if (MK & 1024) {                                                              // a roof deck over the ground storey: its railing along the front
          for (let k = 0, m = Math.max(1, Math.round(L / 2)); k <= m; k++) { const [px, pz] = at(0.1 + (L - 0.2) * k / m, 0.1); metal.box(px, pz, ang, 0.025, 0.025, h, h + 1.05, AC); }
          const [rx, rz] = at(L / 2, 0.1); metal.box(rx, rz, ang, L / 2 - 0.1, 0.03, h + 1.0, h + 1.06, AC); metal.box(rx, rz, ang, L / 2 - 0.1, 0.015, h + 0.5, h + 0.53, AC);
        }
        if ((MK & 4) && main) for (let k = 0; k < n; k++) {                                     // two bands painted round the block: at the parapet, and a broad one between the floors
          const m = (k + 1) % n, ax0 = P[2 * k], az0 = P[2 * k + 1], bx0 = P[2 * m], bz0 = P[2 * m + 1], L0 = Math.hypot(bx0 - ax0, bz0 - az0); if (L0 < 0.3) continue;
          const o0 = 0.02, ox0 = (bz0 - az0) / L0 * o0, oz0 = -(bx0 - ax0) / L0 * o0;
          flatW(bx0 + ox0, bz0 + oz0, ax0 + ox0, az0 + oz0, h - 0.55, h + 0.02, AC); if (floors > 0) flatW(bx0 + ox0, bz0 + oz0, ax0 + ox0, az0 + oz0, top1 - 0.55, top1 + 0.25, AC);
        }
        if ((MK & 8388608) && main) for (let k = 0; k < n; k++) {                               // (B2) ONE band round the block at its parapet, 1.1 m deep (accent2 where the canopies have the accent)
          const m = (k + 1) % n, ax0 = P[2 * k], az0 = P[2 * k + 1], bx0 = P[2 * m], bz0 = P[2 * m + 1], L0 = Math.hypot(bx0 - ax0, bz0 - az0); if (L0 < 0.3) continue;
          const o0 = 0.02, ox0 = (bz0 - az0) / L0 * o0, oz0 = -(bx0 - ax0) / L0 * o0; flatW(bx0 + ox0, bz0 + oz0, ax0 + ox0, az0 + oz0, h - 1.1, h + 0.02, MK & 64 ? AC2 : AC);
        }
        if (MK & 33554432) for (let s0 = 1.2; s0 + 2.6 < L - 0.6; s0 += 4.2) {                  // (B2) a row of windows along the front, dark glass in a thin frame with two mullions
          const y1 = Math.min(3.1, h - 0.7); panel(s0 - 0.06, s0 + 2.66, 1.04, y1 + 0.06, 0.035, AC.map(v => v * 0.45)); panel(s0, s0 + 2.6, 1.1, y1, 0.04, GLASS);
          for (const q of [0.87, 1.73]) panel(s0 + q - 0.03, s0 + q + 0.03, 1.1, y1, 0.045, AC.map(v => v * 0.45));
        }
        if (MK & 8) for (let s0 = 0.4; s0 < L - 0.2; s0 += 3.1) panel(s0 - 0.07, s0 + 0.07, hb, h, 0.06, AC);   // full-height dark battens framing the window groups
        if (MK & 16) for (let s0 = 1.0, k = 0; s0 + 3.0 < L - 0.5; s0 += 6.2, k++) {   // full-height panels of stacked stone between the bays of glass
          panel(s0, s0 + 3.0, 0, h, 0.04, AC);
          for (let y = 0.25; y < h - 0.1; y += 0.25) panel(s0 + 0.02, s0 + 2.98, y, y + 0.025, 0.045, AC.map(v => v * (0.78 + ((k * 7 + Math.round(y * 4)) % 5) * 0.05)));
        }
        if (MK & 32) {                                                                // a brick ground storey with arched openings, and over it a long solid balcony parapet
          panel(0, L, 0, top1, 0.025, AC);
          for (let s0 = 1.6; s0 < L - 1.2; s0 += 3.6) { panel(s0 - 0.8, s0 + 0.8, 0, 2.0, 0.03, CARPORT_DARK); const ids = [], [cx, cz] = at(s0, 0.031); for (let q = 0; q <= 6; q++) { const t = Math.PI * q / 6, [x0, z0] = at(s0 + 0.8 * Math.cos(t), 0.031); ids.push([x0, 2.0 + 0.8 * Math.sin(t), z0]); } for (let q = 0; q < 6; q++) both([[cx, 2.0, cz], ids[q], ids[q + 1]], CARPORT_DARK); }
          if (floors > 0) { const [px, pz] = at(L / 2, 0.75); conc.box(px, pz, ang, L / 2 - 0.2, 0.75, top1 - 0.15, top1 + 1.0, AC2); }
        }
        if (MK & 64) for (const y of [3.5, 6.5]) if (y < h - 0.5) {                     // two thin steel canopies across the front, on slanted tie rods
          const [cx, cz] = at(L / 2, 0.8); metal.box(cx, cz, ang, L / 2 - 0.3, 0.8, y - 0.08, y, AC);
          for (let s0 = 1.0; s0 < L - 0.8; s0 += 4.0) { const [x0, z0] = at(s0, 0.02), [x1, z1] = at(s0, 1.5); both([[x0, y + 1.1, z0], [x1, y, z1], [x1, y + 0.04, z1]], AC); both([[x0, y + 1.1, z0], [x1, y + 0.04, z1], [x0, y + 1.14, z0]], AC); }
        }
        if ((MK & 128) && main) {                                                               // a portico: slender square columns the building's height, a flat roof with a broad eave over them
          const d = 2.6, m = Math.max(2, Math.round(L / 3.2)); for (let k = 0; k <= m; k++) { const [px, pz] = at(0.3 + (L - 0.6) * k / m, d); conc.box(px, pz, ang, 0.13, 0.13, 0, h, TRIM); }
          const [cx, cz] = at(L / 2, d / 2 + 0.2); conc.box(cx, cz, ang, L / 2 + 0.2, d / 2 + 0.5, h - 0.05, h + 0.25, TRIM);
          for (let f = 1; f <= floors; f++) { const y = hb + g + (f - 1) * fh, [gx, gz] = at(L / 2, d * 0.5); conc.box(gx, gz, ang, L / 2 - 0.2, d * 0.5, y - 0.15, y, TRIM); const [rx, rz] = at(L / 2, d - 0.05); metal.box(rx, rz, ang, L / 2 - 0.3, 0.025, y, y + 1.0, AC); }   // its galleries, a railing along each
        }
        if ((MK & 524288) && main) {                                                            // (run 8) a GLASS WALL over the face's middle third, ground to roof: dark glass, dark mullions every 1.5 m, a transom at each floor
          const s0 = L / 3, s1 = 2 * L / 3, MU = AC.map(v => v * 0.5); panel(s0, s1, 0.3, h - 0.3, 0.05, GLASS);
          for (let s2 = s0; s2 <= s1 + 0.01; s2 += (s1 - s0) / Math.max(1, Math.round((s1 - s0) / 1.5))) panel(s2 - 0.04, s2 + 0.04, 0.3, h - 0.3, 0.06, MU);
          for (let f = 0; f <= floors; f++) { const y = Math.min(h - 0.3, hb + g + f * fh); panel(s0, s1, y - 0.06, y + 0.06, 0.06, MU); }
        }
        if ((MK & 1048576) && main) for (let k = 0; k < n; k++) {                               // (run 8) horizontal SIDING round the walls: a thin darker line every 0.3 m on every face
          const m = (k + 1) % n, ax0 = P[2 * k], az0 = P[2 * k + 1], bx0 = P[2 * m], bz0 = P[2 * m + 1], L0 = Math.hypot(bx0 - ax0, bz0 - az0); if (L0 < 0.3) continue;
          const o0 = 0.02, ox0 = (bz0 - az0) / L0 * o0, oz0 = -(bx0 - ax0) / L0 * o0, SD = c.map(v => v * 0.72);
          for (let y = 0.45; y < h - 0.1; y += 0.3) flatW(bx0 + ox0, bz0 + oz0, ax0 + ox0, az0 + oz0, y, y + 0.025, SD);
        }
        if ((MK & 131072) && main) {                                                            // (run 6) a craftsman's covered porch: a low floor, stacked-stone bases (accent2) to tapered posts (accent), a shed roof in the roof's colour
          const d = 2.3, yR = Math.min(top1, h) - 0.1, m = Math.max(2, Math.round((L - 0.8) / 3.2)), ST = X[19] >= 0 ? rgbLin(X[19]) : [0.45, 0.42, 0.38], [fx, fz] = at(L / 2, d / 2);
          conc.box(fx, fz, ang, L / 2 - 0.15, d / 2, 0, 0.35, CONC.walk);
          for (let k = 0; k <= m; k++) { const [px, pz] = at(0.45 + (L - 0.9) * k / m, d - 0.3);
            conc.box(px, pz, ang, 0.3, 0.3, 0, 1.05, ST); for (const y of [0.35, 0.7]) conc.box(px, pz, ang, 0.305, 0.305, y - 0.03, y, ST.map(v => v * 0.75));
            conc.box(px, pz, ang, 0.16, 0.16, 1.05, 1.15, AC); conc.box(px, pz, ang, 0.12, 0.12, 1.15, yR * 0.5 + 1.0, AC); conc.box(px, pz, ang, 0.095, 0.095, yR * 0.5 + 1.0, yR, AC); }
          const [a0x, a0z] = at(-0.2, 0.05), [a1x, a1z] = at(L + 0.2, 0.05), [b0x, b0z] = at(-0.2, d + 0.25), [b1x, b1z] = at(L + 0.2, d + 0.25), RC = (rc || [0.36, 0.26, 0.2]).map(v => v * 0.9);
          both([[a0x, yR + 0.55, a0z], [b0x, yR, b0z], [b1x, yR, b1z]], RC); both([[a0x, yR + 0.55, a0z], [b1x, yR, b1z], [a1x, yR + 0.55, a1z]], RC);
          const [ex, ez] = at(L / 2, d + 0.2); conc.box(ex, ez, ang, L / 2 + 0.2, 0.06, yR - 0.22, yR, AC);   // its beam
        }
        if ((MK & 2048) && floors > 0 && main) {                                              // straight outside stairs up the front to the upper floor (count), in the accent's colour
          const N = Math.max(1, cnt || 1), nst = Math.max(8, Math.round(top1 / 0.18)), run = nst * 0.27;
          for (let q = 0; q < N; q++) { const s1 = (q + 1) * L / (N + 1) + run / 2, s0 = s1 - run; if (s0 < 0.3 || s1 > L - 0.3) continue;
            for (let k = 0; k < nst; k++) { const s = s0 + (k + 0.5) * run / nst, y = (k + 1) * top1 / nst, [px, pz] = at(s, 0.6); conc.box(px, pz, ang, run / nst / 2 + 0.01, 0.5, y - 0.06, y, AC); }
            const [hx, hz] = at((s0 + s1) / 2, 1.1); metal.box(hx, hz, ang, run / 2, 0.03, top1 * 0.5 + 0.45, top1 * 0.5 + 0.52, AC); }
        }
        if ((MK & 16384) && X[22] > 0) for (let s0 = 1.6; s0 < L - 1.2; s0 += 3.0) {   // a tall mansard's upper windows, in recesses cut into its slope
          const T = X[22] / 10; panel(s0 - 0.5, s0 + 0.5, h + T * 0.22, h + T * 0.72, -T * 0.08, GLASS); panel(s0 - 0.56, s0 + 0.56, h + T * 0.72, h + T * 0.78, -T * 0.1, AC.map(v => v * 0.8));
        }
        if ((MK & 4096) && X[20] >= 0 && X[20] < n && main) {                                  // a garage's mouth at a place on any face (a half-sunk garage's: its gate dark, the ramp down not drawn)
          const e0 = X[20], e1 = (e0 + 1) % n, qx = P[2 * e0], qz = P[2 * e0 + 1], L1 = Math.hypot(P[2 * e1] - qx, P[2 * e1 + 1] - qz) || 1, vx = (P[2 * e1] - qx) / L1, vz = (P[2 * e1 + 1] - qz) / L1, s = Math.max(1.8, Math.min(L1 - 1.8, X[21] / 10));
          const p0 = [qx + vx * (s - 1.7) + vz * 0.03, qz + vz * (s - 1.7) - vx * 0.03], p1 = [qx + vx * (s + 1.7) + vz * 0.03, qz + vz * (s + 1.7) - vx * 0.03]; flatW(p1[0], p1[1], p0[0], p0[1], 0, 2.1, CARPORT_DARK);
          for (let k = 1; k < 9; k++) { const a0 = [p0[0] + (p1[0] - p0[0]) * k / 9, p0[1] + (p1[1] - p0[1]) * k / 9]; metal.box(a0[0] + vz * 0.04, a0[1] - vx * 0.04, Math.atan2(vz, vx), 0.02, 0.02, 0, 2.1, RAIL); }   // its grille
        }
              if (MK & 8192) {                                                              // pale grey metal panels over the walls above the storefront, fine vertical joints (on every wall, once)
          if (main) for (let k = 0; k < n; k++) { const m = (k + 1) % n, qx = P[2 * k], qz = P[2 * k + 1], rx = P[2 * m], rz = P[2 * m + 1], Lk = Math.hypot(rx - qx, rz - qz); if (Lk < 0.3) continue;
            const ex = (rz - qz) / Lk, ez = -(rx - qx) / Lk, MP = X[19] >= 0 ? rgbLin(X[19]) : [0.72, 0.73, 0.72], y0 = Math.min(3.6, h - 1);   // (the panels' grey: accent2 — accent is the canopies')
            flatW(rx + ex * 0.2, rz + ez * 0.2, qx + ex * 0.2, qz + ez * 0.2, y0, h + 0.5, MP);
            if (Lk < 60) for (let s0 = 1.2; s0 < Lk - 0.2; s0 += 1.2) { const jx = qx + (rx - qx) * s0 / Lk + ex * 0.205, jz = qz + (rz - qz) * s0 / Lk + ez * 0.205, dx = (rx - qx) / Lk * 0.012, dz = (rz - qz) / Lk * 0.012; flatW(jx + dx, jz + dz, jx - dx, jz - dz, y0, h + 0.5, MP.map(v => v * 0.8)); } }
        }
        if ((MK & 32768) && main && X[20] >= 0) {                                      // a full-height panel of dark brown vertical boards at the face's middle (where the mouth is)
          const s = X[20] === fe ? Math.max(2.2, Math.min(L - 2.2, X[21] / 10)) : L / 2, WD = [0.24, 0.15, 0.09];
          panel(s - 2.0, s + 2.0, 0, h + 0.1, 0.05, WD); for (let q = -1.8; q < 2.0; q += 0.2) panel(s + q - 0.01, s + q + 0.01, 0, h + 0.1, 0.055, WD.map(v => v * 0.7));
        }
        if ((MK & 65536) && floors > 0) for (let f = 0; f < floors; f++) for (let s0 = 1.5 + (f % 2) * 0.7; s0 + 2.6 < L - 0.8; s0 += 6.4) {   // recessed balconies: a dark opening in the wall, a solid parapet across its foot
          const y = hb + g + f * fh; panel(s0, s0 + 2.6, y + 0.05, y + fh - 0.25, 0.02, [0.07, 0.07, 0.07]); panel(s0, s0 + 2.6, y + 0.05, y + 1.0, 0.035, c.map(v => v * 0.96));
        }
        }
      }
      if (kind !== 0 && kind !== 9 && kind !== 14) {
        const band = kind === 5 || kind === 10 || kind === 11;
        let y0 = band ? Math.min(h - 0.1, kind === 10 ? 3.3 : 3.6) : Math.max(0.6, Math.min(h - 1.0, 3.0)), y1 = band ? Math.max(h + 0.45, y0 + 0.9) : y0 + 0.9;
        if (band) {                                                                   // the sign band over the glass, standing up past the roof as a parapet
          const [cx, cz] = at(L / 2, 0.14); ((MK & 8192) ? flat : conc).box(cx, cz, Math.atan2(uz, ux), L / 2 + 0.05, 0.14, y0, y1, (MK & 8192) ? (X[19] >= 0 ? rgbLin(X[19]) : [0.72, 0.73, 0.72]) : c.map(v => Math.min(1.2, v * 1.06)));   // (run 5: pale metal panels where the row says so)
          if (kind === 10) { const [qx, qz] = at(L / 2, 1.3); conc.box(qx, qz, Math.atan2(uz, ux), L / 2, 1.3, y0 - 0.35, y0 - 0.05, c); const m = Math.max(1, Math.round(L / 6)); for (let k = 0; k <= m; k++) { const [px, pz] = at(0.3 + (L - 0.6) * k / m, 2.45); metal.box(px, pz, Math.atan2(uz, ux), 0.1, 0.1, 0, y0 - 0.35, c); } }
        }
        if (kind === 12) { const [cx, cz] = at(L / 2, 0.6); conc.box(cx, cz, Math.atan2(uz, ux), Math.min(4, L / 4), 0.6, 0, Math.min(h + 0.8, 7.5), c.map(v => v * 0.97)); panel(L / 2 - Math.min(3.2, L / 4 - 0.4), L / 2 + Math.min(3.2, L / 4 - 0.4), 0, 3.0, 1.22, GLASS); y0 = Math.min(h + 0.8, 7.5) - 1.1; y1 = y0 + 0.9; }
        // the boards: each name the map gives, in plain letters, on a plain board (frontage.py boards; nm: [text, board colour, where along 0…1000 or -1])
        const nbd = X[10] | 0; let free = 0;
        for (let q = 0; q < nbd; q++) {
          const B = NM[X[9] + q]; if (!B) continue;
          const txt = B[0], bc = BOARD[B[1] % BOARD.length], lc = B[1] % BOARD.length === 4 ? LETTER_DARK : LETTER_LIGHT;
          const bh = Math.min(0.8, (y1 - y0) * 0.85), cw = bh * 0.62, tw = txt.length * cw + 0.5, w = Math.min(tw, L / Math.max(1, nbd) - 0.3); if (w < 1) continue;
          let s = B[2] >= 0 ? B[2] / 1000 * L : (free + 0.5) * L / nbd; free++;
          s = Math.max(w / 2 + 0.1, Math.min(L - w / 2 - 0.1, s));
          const out = band || kind === 12 ? (kind === 12 ? 1.23 : 0.3) : 0.04, ym = (y0 + y1) / 2;
          panel(s - w / 2, s + w / 2, ym - bh / 2, ym + bh / 2, out, bc);
          letters(txt, at(s, out + 0.012), [ox_, oz_], ym, bh * 0.62, w - 0.3, lc);
        }
      }
    }

    /* round 7 (frontage.py D): power towers and poles, the wires between them hung as curves, walls, fences, hedges,
       bus stops. pw [kind 0 a lattice tower · 1 a steel pole · 2 a wooden utility pole · 3 a tall wooden pole of a 66 kV line, x, z (dm), the line's way (°), how much taller than its kind it is (dm: data/wires.py, where its wires cross a road up on its deck)];
       pl [kind, x0, z0, x1, z1 (dm), kind at 0, kind at 1, how much taller the pole at 0, at 1 (dm; none: 0)]; bl [kind 0 block wall · 1 chain link · 2 steel pickets · 3 a
       board fence · 4 hedge · 5 ivy wall · 6 white pickets, + 16 near a route or a place (its pickets drawn), height dm, x, z, …]; bs [x, z, the walk's way (°), its back
       (× 100), its width (dm), flags 1 bench 2 shelter 4 behind the walk]. Heights and arms GUESSED (one figure a kind). */
    const ARMS = [[[-6.2, 23], [6.2, 23], [-4.6, 28.5], [4.6, 28.5], [-6.2, 34], [6.2, 34]], [[-2.3, 17.5], [2.3, 17.5], [-2.3, 20.5], [2.3, 20.5]], [[-1.05, 10.35], [1.05, 10.35], [0.25, 7.6]], [[-1.25, 14.15], [1.25, 14.15], [-1.25, 12.15], [1.25, 12.15], [0.25, 8.6]],
      [[-1.05, 11.35], [1.05, 11.35], [-0.9, 10.05], [0.9, 10.05], [0.25, 8.2]]];   // (run 4: 4 a wooden pole with two crossarms, as SEEN on Emerald and Amie — wires on three levels)
    const quadV = (a, b, c_, d, nx, ny, nz, col) => { tri2(metal, a, b, c_, col); tri2(metal, a, c_, d, col); };   // (seen from either side; the normals from the winding — the given one unused)
    const leg = (x0, y0, z0, x1, y1, z1, w, col) => {                                 // a bar from one point to another: two crossed strips, seen from either side
      const dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz), hx = L > 1e-3 ? -dz / L * w : w, hz = L > 1e-3 ? dx / L * w : 0;
      quadV([x0 - hx, y0, z0 - hz], [x1 - hx, y1, z1 - hz], [x1 + hx, y1, z1 + hz], [x0 + hx, y0, z0 + hz], 0, 0, 1, col);
      const ex = L > 1e-3 ? dx / L * w : 0, ez = L > 1e-3 ? dz / L * w : w;
      quadV([x0 - ex * 0, y0 - w, z0], [x1, y1 - w, z1], [x1, y1 + w, z1], [x0, y0 + w, z0], hz ? -hz / w : 0, 0, hx ? hx / w : 1, col);
    };
    KIND = 5;
    for (const q of t.pw || []) {
      const k = q[0], x = q[1] / 10, z = q[2] / 10, up = (q[4] || 0) / 10, a = q[3] * Math.PI / 180, ax_ = -Math.sin(a), az_ = Math.cos(a), lx = Math.cos(a), lz = Math.sin(a);
      if (k === 0) {                                                                  // a lattice tower: four legs leaning in, braces, three crossarms a side, the earth wire's peak
        const B = 4.2, Tp = 1.1, H = 36 + up, B1 = B + (Tp - B) * 0.9 / (H - 2);
        for (const [sx, sz] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) solidBox(5, x + (ax_ * sx + lx * sz) * B1, z + (az_ * sx + lz * sz) * B1, lx, lz, 0.2, 0.2, 0, 0, 4);   // (its legs where a walker meets them)
        for (const [sx, sz] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) leg(x + (ax_ * sx + lx * sz) * B, 0, z + (az_ * sx + lz * sz) * B, x + (ax_ * sx + lx * sz) * Tp, H - 2, z + (az_ * sx + lz * sz) * Tp, 0.14, TOWER);
        for (let y = 4; y < H - 4; y += 4.5) { const w = B + (Tp - B) * y / (H - 2), w2 = B + (Tp - B) * (y + 4.5) / (H - 2); for (const s of [-1, 1]) { leg(x + ax_ * -w + lx * s * w, y, z + az_ * -w + lz * s * w, x + ax_ * w2 + lx * s * w2, y + 4.5, z + az_ * w2 + lz * s * w2, 0.05, TOWER); leg(x + ax_ * s * w + lx * -w, y, z + az_ * s * w + lz * -w, x + ax_ * s * w2 + lx * w2, y + 4.5, z + az_ * s * w2 + lz * w2, 0.05, TOWER); } }
        for (const [o, y] of ARMS[0]) { if (o < 0) continue; leg(x - ax_ * o, y + up, z - az_ * o, x + ax_ * o, y + up, z + az_ * o, 0.18, TOWER); }
        leg(x, H - 2, z, x, H + 1.5, z, 0.12, TOWER);
      } else if (k === 1) {                                                           // a steel pole, tapering; two crossarms
        metal.box(x, z, a, 0.32, 0.32, 0, 10 + up / 2, TOWER); metal.box(x, z, a, 0.22, 0.22, 10 + up / 2, 21.2 + up, TOWER);
        for (const y of [17.5, 20.5]) metal.box(x, z, a + Math.PI / 2, 2.5, 0.09, y + up - 0.12, y + up + 0.12, TOWER);
      } else if (k === 3) {                                                           // a tall wooden pole of a 66 kV line: two crossarms
        const M = up > 3 ? TOWER : WOOD, r = up > 3 ? 0.26 : 0.17; metal.box(x, z, a, r, r, 0, 15.0 + up, M); for (const y of [14.0, 12.0]) metal.box(x, z, a + Math.PI / 2, 1.4, 0.06, y + up, y + up + 0.18, M);   // (much taller than wood grows: of steel)
        if (hash(q[1], q[2], 11) % 6 === 0) metal.box(x + lx * 0.45, z + lz * 0.45, a, 0.3, 0.3, 7.2, 8.4, PUMP);
      } else if (k === 4) {                                                           // (run 4) a wooden pole with two crossarms (a row's: no transformer by chance)
        metal.box(x, z, a, 0.15, 0.15, 0, 12.2 + up, WOOD); for (const y of [11.2, 9.9]) metal.box(x, z, a + Math.PI / 2, y > 10 ? 1.2 : 1.05, 0.06, y + up, y + up + 0.18, WOOD);
      } else if (q.length > 5) {                                                     // (run 7) a row's pole that LEANS (q[5] tenths of a degree towards q[6]°: 0 east, 90 south) and is held by GUYS (q[7]° the way they run down, -999 none; q[8] dm to their anchors; q[9] dm of yellow guard; q[11] how many) with a conduit guard (q[10] dm)
        const lt = Math.tan(q[5] / 10 * Math.PI / 180), la = q[6] * Math.PI / 180, ox = Math.cos(la) * lt, oz = Math.sin(la) * lt, H = 11.2, top = [x + ox * H, z + oz * H];
        solidBox(5, x + ox * 0.9, z + oz * 0.9, 1, 0, 0, 0, 0.17, 0, H);
        leg(x, 0, z, top[0], H, top[1], 0.14, WOOD); metal.box(x + ox * 10.3, z + oz * 10.3, a, 0.08, 0.08, 10.25, 10.33, WOOD); metal.box(x + ox * 10.3, z + oz * 10.3, a + Math.PI / 2, 1.2, 0.06, 10.2, 10.38, WOOD);
        if (q[10] > 0) leg(x, 0, z, x + ox * q[10] / 10, q[10] / 10, z + oz * q[10] / 10, 0.17, [0.9, 0.9, 0.88]);
        if (q[7] !== -999) { const ga = q[7] * Math.PI / 180, gx = Math.cos(ga), gz = Math.sin(ga), D = q[8] / 10, nG = q[11] || 1, yA = 6.0;
          for (let gI = 0; gI < nG; gI++) { const sp = nG > 1 ? (gI - (nG - 1) / 2) * 1.2 : 0, ex = x + gx * D - gz * sp, ez = z + gz * D + gx * sp, sx = x + ox * yA, sz = z + oz * yA;
            { const gl = Math.hypot(sx - ex, sz - ez) || 1, f = 0.875 / yA; solidBox(5, ex + (sx - ex) * f, ez + (sz - ez) * f, (sx - ex) / gl, (sz - ez) / gl, gl * 0.575 / yA, q[9] > 0 ? 0.045 : 0.012, 0, 0.3, 1.45); }   // (the guy, where it runs down between shoulder and shin)
            leg(sx, yA, sz, ex, 0, ez, 0.012, [0.25, 0.25, 0.25]);
            if (q[9] > 0) { const u = (q[9] / 10) / yA; leg(ex, 0, ez, ex + (sx - ex) * u, q[9] / 10, ez + (sz - ez) * u, 0.045, [0.92, 0.78, 0.1]); } } }
      } else {                                                                        // a wooden utility pole: its crossarm, a transformer on some
        const M = up > 3 ? TOWER : WOOD, r = up > 3 ? 0.24 : 0.14; metal.box(x, z, a, r, r, 0, 11.2 + up, M); metal.box(x, z, a + Math.PI / 2, 1.2, 0.06, 10.2 + up, 10.38 + up, M);
        if (hash(q[1], q[2], 11) % 7 === 0) metal.box(x + lx * 0.45, z + lz * 0.45, a, 0.3, 0.3, 8.0, 9.2, PUMP);
      }
    }
    /* (A1) the wires are a mesh of their own, each point carrying its wire's way and the side of it that it is on: a wire is
       5 cm thick, less than a pixel from 60 m, and a look drawn without multisampling (engine/look.js) keeps it a line by them */
    const quadW = (a, b, c_, d, nx, ny, nz, col) => { tri2(wires, a, b, c_, col); tri2(wires, a, c_, d, col); const l = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]) || 1; for (const s of [-1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 1]) wireWay.push((b[0] - a[0]) / l, (b[1] - a[1]) / l, (b[2] - a[2]) / l, s); };
    for (const w of t.pl || []) {                                                     // the wires: from arm to arm, sagging 2.5 % of the span (GUESSED)
      const x0 = w[1] / 10, z0 = w[2] / 10, x1 = w[3] / 10, z1 = w[4] / 10, L = Math.hypot(x1 - x0, z1 - z0); if (L < 1) continue;
      const A0 = ARMS[w[5]] || ARMS[2], A1 = ARMS[w[6]] || ARMS[2], m = Math.min(A0.length, A1.length), px = -(z1 - z0) / L, pz = (x1 - x0) / L, sag = Math.max(0.3, 0.025 * L), seg = Math.max(4, Math.min(12, Math.round(L / 12))), u0 = (w[7] || 0) / 10, u1 = (w[8] || 0) / 10;
      for (let k = 0; k < m; k++) {
        const [o0, y0] = A0[k], [o1, y1] = A1[k]; let prev = null;
        for (let i = 0; i <= seg; i++) {
          const f = i / seg, o = o0 + (o1 - o0) * f, P = [x0 + (x1 - x0) * f + px * o, y0 + u0 + (y1 + u1 - y0 - u0) * f - sag * 4 * f * (1 - f), z0 + (z1 - z0) * f + pz * o];
          if (prev) { const d = 0.025; quadW([prev[0], prev[1] - d, prev[2]], [P[0], P[1] - d, P[2]], [P[0], P[1] + d, P[2]], [prev[0], prev[1] + d, prev[2]], px, 0, pz, WIRE); }
          prev = P;
        }
      }
    }
    // (run 4, sides) a closing a row lays along a walk's back (frontage.py closes): kind 7 a stucco wall with its cap, 8 a split-face
    // block wall, 9 a breeze-block screen, 10 a cable railing; bits 5–9 its colour (CLOSE_COL, 0 the kind's own), bits 10– how high
    // its foot stands (dm: a fence on a retaining wall)
    const CLOSE_COL = [null, '#cdb58f', '#d4b29a', '#202020', '#ecebe4', '#c7aa80', '#4b3527', '#e9dfc6', '#8c3f2e', '#c4ae88', '#8fb5ad', '#33482c', '#2f4a2a', '#e6cdb8', '#5a7088', '#9ea2a2', '#2f7fc6'].map(c => c && hex(c));   // (16 the bright blue screens of a building site)   // (run 5: 13 a smooth light pinkish-tan stucco — the conductor 18:08)   // (run 4: 11 red-tipped — a dark green body, its top rust-red; 12 dark green, a clipped hedge)
    /* (A1) each piece of a wall or fence stops a walker with the thickness it is drawn by (FENCE_HW, half of it; FENCE_EXT how
       far it is drawn past its ends). (A1e) What is drawn is what is walked, where a piece lies over a way of this tile:
         · over a drive (a service way) for half its length or more it is a GATE, drawn shut, and shut (noted in `gates`);
         · a wall's or gate's mere end over a drive, and anything over a street, a walk or an apron, is cut at the way's edge —
           not drawn, no solid (noted in `cuts`).
       A tile no walk zone touches draws its pieces as they come and notes nothing. */
    const FENCE_HW = [0.13, 0.03, 0.03, 0.03, 0.4725, 0.22, 0.03, 0.14, 0.14, 0.13, 0.03, 0.05], FENCE_EXT = [0.1, 0, 0, 0, 0.15, 0.15, 0, 0.08, 0.08, 0.06, 0, 0.03];
    let WAYS = null, NEAR = null;                                                     // (every way of the tile; those near the fence in hand)
    const waysOf = () => {
      const out = [], put = (P, hard) => { let x0 = 1e9, z0 = 1e9, x1 = -1e9, z1 = -1e9; for (let i = 0; i < P.length; i += 2) { x0 = Math.min(x0, P[i]); x1 = Math.max(x1, P[i]); z0 = Math.min(z0, P[i + 1]); z1 = Math.max(z1, P[i + 1]); } out.push([x0, z0, x1, z1, P, hard]); };
      for (const k of t.k || []) { if (k[0] > 5) continue; let x = 0, z = 0, pa = null; for (let i = 1; i + 3 < k.length; i += 4) { x += k[i]; z += k[i + 1]; const q = [x / 100, z / 100, (x + k[i + 2]) / 100, (z + k[i + 3]) / 100]; if (pa) put([pa[0], pa[1], q[0], q[1], q[2], q[3], pa[2], pa[3]], true); pa = q; } }
      for (const c of t.c || []) { let x = 0, z = 0; const P = []; for (let q = 1; q + 1 < c.length; q += 2) { x += c[q]; z += c[q + 1]; P.push(x / 100, z / 100); } if (P.length > 5) put(P, true); }
      for (const r of t.r || []) { const hw = r[0] / 10; for (let i = 2; i + 3 < r.length; i += 2) { const ax = r[i] / 10, az = r[i + 1] / 10, bx = r[i + 2] / 10, bz = r[i + 3] / 10, l = Math.hypot(bx - ax, bz - az) || 1, nx = -(bz - az) / l * hw, nz = (bx - ax) / l * hw; put([ax + nx, az + nz, bx + nx, bz + nz, bx - nx, bz - nz, ax - nx, az - nz], false); } }
      return out;
    };
    /** 0 over no way · 1 a drive · 2 a street, a walk, an apron */
    const overWay = (x, z) => { let on = 0; for (const w of NEAR) { if (x < w[0] || z < w[1] || x > w[2] || z > w[3]) continue; const P = w[4]; let c = false; for (let i = 0, n = P.length, j = n - 2; i < n; j = i, i += 2) if ((P[i + 1] > z) !== (P[j + 1] > z) && x < P[i] + (z - P[i + 1]) / (P[j + 1] - P[i + 1]) * (P[j] - P[i])) c = !c; if (c) { if (w[5]) return 2; on = 1; } } return on; };
    const fencePiece = (k, ax, az, ca, sa, L, y0, y1, gate, wide) => { const e = FENCE_EXT[k] ?? 0; solidBox(gate ? 12 : 1, ax + ca * L / 2, az + sa * L / 2, ca, sa, L / 2 + e, wide || (FENCE_HW[k] ?? 0.03), 0, y0, y1); };
    /** the pieces as they are laid: [a line of the tile's `bl`, which of its pieces are gates] */
    const laid = () => {
      if (!zone) return (t.bl || []).map(w => [w, null]);
      WAYS = waysOf(); const out = [];
      for (const w of t.bl || []) {
        { let x0 = 1e9, z0 = 1e9, x1 = -1e9, z1 = -1e9; for (let i = 2; i + 1 < w.length; i += 2) { x0 = Math.min(x0, w[i]); x1 = Math.max(x1, w[i]); z0 = Math.min(z0, w[i + 1]); z1 = Math.max(z1, w[i + 1]); } NEAR = WAYS.filter(q => q[0] <= x1 / 10 && q[2] >= x0 / 10 && q[1] <= z1 / 10 && q[3] >= z0 / 10); if (!NEAR.length) { out.push([w, new Set()]); continue; } }
        const n = (w.length - 2) >> 1, ext = FENCE_EXT[w[0] & 15] ?? 0; let run = n ? [w[2], w[3]] : [], shut = new Set(), whole = true;
        const end = () => { if (run.length >= 4) out.push([[w[0], w[1], ...run], shut]); run = []; shut = new Set(); };
        for (let i = 0; i + 1 < n; i++) {
          const o = 2 + 2 * i, ax = w[o] / 10, az = w[o + 1] / 10, bx = w[o + 2] / 10, bz = w[o + 3] / 10, L = Math.hypot(bx - ax, bz - az), m = Math.max(1, Math.ceil(L / 0.05)), at = []; let drive = 0, hard = 0;
          for (let q = 0; q < m; q++) { const v = overWay(ax + (bx - ax) * (q + 0.5) / m, az + (bz - az) * (q + 0.5) / m); at.push(v); if (v === 1) drive++; else if (v) hard++; }
          const gate = drive >= m / 2; if (gate) { gates.push(ax, az, bx, bz, w[0] & 15); shut.add(run.length / 2 - 1); }
          if (!hard && (gate || !drive)) { run.push(w[o + 2], w[o + 3]); continue; }
          whole = false; const P = s => [w[o] + (w[o + 2] - w[o]) * s / L, w[o + 1] + (w[o + 3] - w[o + 1]) * s / L], keep = v => !v || (gate && v === 1);
          for (let q = 0; q < m; q++) if (!keep(at[q])) { let e = q; while (e + 1 < m && !keep(at[e + 1])) e++; const c = P((q + e + 1) / 2 / m * L); cuts.push(c[0] / 10, c[1] / 10, (e + 1 - q) / m * L, w[0] & 15); q = e; }
          let from = keep(at[0]) ? 0 : -1; if (from < 0) end();                       // (what is kept of it, a hair's breadth more than its drawn end clear of the way)
          for (let q = 1; q <= m; q++) { const on = q < m && keep(at[q]); if (on && from < 0) { from = q; run = P(q / m * L + ext + 0.02); if (gate) shut.add(0); } else if (!on && from >= 0 && q < m) { const s1 = q / m * L - ext - 0.02; if (s1 > from / m * L + ext + 0.04) run.push(...P(s1)); else run = []; end(); from = -1; } }
          if (from >= 0) run.push(w[o + 2], w[o + 3]); else run = [w[o + 2], w[o + 3]];
        }
        if (whole) out.push([w, shut]); else end();
      }
      return out;
    };
    /* (w28) a HEDGE or an ivy wall along the line Q: leaves, not a green box (3 km of them stood by the routes as boxes). One body the whole run long, its shoulders rounded, its line and its top a little uneven
       from one arm's length to the next, wearing the leaves' solid picture, and sprays all over it — up both sides, on the shoulders, along the top. The plants' own sheet (plants.js CELLS: 4 × 2 squares of
       512 px, `mass` the 6th, `round` the 2nd) in the mesh `green`, which tiles.js draws with the plants' material. hw half its thickness, H its height, tip: rust-red along its top */
    const LEAF = (k, u, v) => { const m = 3 / 512; return [((k % 4) + m + u * (1 - 2 * m)) / 4, (((k / 4) | 0) + m + (1 - v) * (1 - 2 * m)) / 2]; };
    const leafy = (Q, n, y0, H, hw, C, tip, seed) => {
      let q_ = (seed * 7919 + 17) >>> 0; const R = () => ((q_ = (Math.imul(q_, 1664525) + 1013904223) >>> 0) / 4294967296), S = [0]; for (let i = 0; i + 1 < n; i++) S.push(S[i] + Math.hypot(Q[2 * i + 2] - Q[2 * i], Q[2 * i + 3] - Q[2 * i + 1]));
      const L = S[n - 1]; if (L < 0.2) return;
      const at = s => { s = Math.max(0, Math.min(L, s)); let i = 0; while (i + 2 < n && S[i + 1] < s) i++; const l = S[i + 1] - S[i] || 1e-6, f = (s - S[i]) / l; return [Q[2 * i] + (Q[2 * i + 2] - Q[2 * i]) * f, Q[2 * i + 1] + (Q[2 * i + 3] - Q[2 * i + 1]) * f]; };
      const way = s => { const a = at(s - 0.5), b = at(s + 0.5), l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[0] - a[0]) / l, (b[1] - a[1]) / l]; };
      const P = (s, w, y) => { const p = at(s), d = way(s); return [p[0] - d[1] * w, y0 + y, p[1] + d[0] * w]; }, tint = (y, k) => { const f = (0.5 + 0.5 * Math.min(1, y / H)) * k; return tip && y > H - 0.16 ? [0.42 * f, 0.15 * f, 0.08 * f] : [C[0] * f * 2.5, C[1] * f * 1.6, C[2] * f * 1.25]; };   // (a little warmer than the box it was: the leaves' picture is cold)
      const lv = Math.max(1, Math.round((H - 0.25) / 0.95)), sh = Math.max(0.6, 1 - 0.18 / H), SEC = [[1, 0, 1, 0.12, 0]];   // (up a side: how wide, how high, its normal, which edge of the picture: one of it to about a metre — over a hedge 6 m high one picture was drawn out into straw)
      for (let k = 1; k <= lv; k++) SEC.push(k === lv ? [0.92, sh, 0.75, 0.7, k % 2] : [1.03, sh * k / lv, 1, 0.25, k % 2]); SEC.push([0.46, 1, 0.25, 1, (lv + 1) % 2]);
      const NS = SEC.length, m = Math.max(1, Math.round(L / 1.1)), rings = [];
      for (let i = 0; i <= m; i++) { const end = i === 0 || i === m, s = L * i / m + (end ? 0 : (R() - 0.5) * 0.3), kw = end ? 0.84 : 1 + (R() - 0.5) * Math.min(0.16, 0.072 / hw), kh = end ? 0.92 : 0.94 + R() * 0.1, pt = 0.9 + R() * 0.2, ring = [];
        for (let k = 0; k < 2 * NS; k++) { const sd = k < NS ? 1 : -1, [w, y, o, u, e_] = SEC[k < NS ? k : 2 * NS - 1 - k], d = way(s), l = Math.hypot(o, u), p = P(s, sd * w * hw * kw, y * H * kh); if (end) { p[0] += d[0] * (i ? 0.12 : -0.12); p[2] += d[1] * (i ? 0.12 : -0.12); } ring.push([p, [-d[1] * sd * o / l, u / l, d[0] * sd * o / l], LEAF(5, [0, 0.94, 0.15, 1, 0.34, 0.88][i % 6], e_), tint(y * H * kh, pt)]); }
        rings.push(ring); }
      const put = q => green.v(...q[0], ...q[1], q[3], q[2][0], q[2][1]);
      for (let i = 0; i < m; i++) for (let k = 0; k < 2 * NS - 1; k++) for (const q of [rings[i][k], rings[i + 1][k + 1], rings[i][k + 1], rings[i][k], rings[i + 1][k], rings[i + 1][k + 1]]) put(q);
      for (const [i, sg] of [[0, -1], [m, 1]]) { const d = way(i ? L : 0), c = P(i ? L : 0, 0, H * 0.45); c[0] += d[0] * sg * 0.12; c[2] += d[1] * sg * 0.12; const ctr = [c, [d[0] * sg, 0.1, d[1] * sg], LEAF(5, 0.5, 0.5), tint(H * 0.45, 0.85)];
        for (let k = 0; k < 2 * NS - 1; k++) for (const q of sg > 0 ? [ctr, rings[i][k + 1], rings[i][k]] : [ctr, rings[i][k], rings[i][k + 1]]) put([q[0], [d[0] * sg, 0.15, d[1] * sg], q[2], q[3]]); }
      const nv = Math.max(1, Math.round(H / 0.75)), lanes = [[0, 1]]; for (let k = 0; k < nv; k++) for (const sd of [1, -1]) lanes.push([sd, (k + 0.62) / nv * 0.92]);
      let ln = (R() * lanes.length) | 0;
      for (let s = 0.1; s < L; s += (0.62 + R() * 0.25) / lanes.length, ln = (ln + 1 + ((R() * 2) | 0)) % lanes.length) {
        const [sd, f] = lanes[ln], d = way(s), out = sd ? [-d[1] * sd, 0.25 + 0.5 * f, d[0] * sd] : [0, 1, 0], y = H * f + (R() - 0.5) * 0.24, c = P(s, sd * hw * (0.9 + R() * 0.2) + (sd ? 0 : (R() - 0.5) * hw * 1.2), Math.max(0.12, Math.min(H + 0.02, y))), z = 0.24 + R() * 0.14;
        const j = [out[0] + (R() - 0.5) * 0.8, out[1] + (R() - 0.5) * 0.8, out[2] + (R() - 0.5) * 0.8], jl = Math.hypot(...j) || 1; for (let k = 0; k < 3; k++) j[k] /= jl;
        let ex = Math.abs(j[1]) > 0.9 ? [1, 0, 0] : [j[2], 0, -j[0]], el = Math.hypot(...ex) || 1; ex = ex.map(v => v / el); const ey = [j[1] * ex[2] - j[2] * ex[1], j[2] * ex[0] - j[0] * ex[2], j[0] * ex[1] - j[1] * ex[0]], no = [out[0], out[1] + 0.35, out[2]], nl = Math.hypot(...no) || 1, fl = R() < 0.5, k0 = 0.92 + R() * 0.3;
        const K = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) => { const p = [0, 1, 2].map(q => c[q] + (ex[q] * a + ey[q] * b) * z); return [p, no.map(v => v / nl), LEAF(1, fl ? (1 - a) / 2 : (a + 1) / 2, (b + 1) / 2), tint(Math.max(0, p[1] - y0), k0)]; });
        for (const q of [0, 1, 2, 0, 2, 3]) put(K[q]);
      }
    };
    KIND = 0;                                                                       // (its boxes are drawn as they were; what stops him is the piece, once)
    for (const [w, shut] of laid()) {
      const k = w[0] & 15, near = w[0] & 16, ci = (w[0] >> 5) & 31, y0 = (w[0] >> 10) / 10, hgt = (w[1] % 1000) / 10, wide = k === 4 && !y0 ? Math.floor(w[1] / 1000) / 20 : 0, bci = wide ? -1 : Math.floor(w[1] / 1000) - 1, n = (w.length - 2) >> 1; if (n < 2) continue;   // (run 8: the thousands of w[1] — a low wall of that colour under a raised fence; w31: of a hedge on the ground its width, dm)
      const Q = line(w, 2), hb = hash(w[2], w[3], 13), CC = CLOSE_COL[ci] || null;
      if (bci >= 0 && y0 > 0) for (let i = 0; i + 1 < n; i++) { const ax = Q[2 * i], az = Q[2 * i + 1], bx = Q[2 * i + 2], bz = Q[2 * i + 3], L = Math.hypot(bx - ax, bz - az); if (L < 0.05) continue; conc.box((ax + bx) / 2, (az + bz) / 2, Math.atan2(bz - az, bx - ax), L / 2 + 0.08, 0.12, 0, y0, CLOSE_COL[bci] || BLOCK); }
      const LEAVES = (k === 4 || k === 5) && (near || ci); if (LEAVES) leafy(Q, n, y0, hgt, k === 4 ? wide || 0.45 : 0.2, CC || (k === 4 ? HEDGE : IVY), ci === 11, hb);
      for (let i = 0; i + 1 < n; i++) {
        const ax = Q[2 * i], az = Q[2 * i + 1], bx = Q[2 * i + 2], bz = Q[2 * i + 3], L = Math.hypot(bx - ax, bz - az); if (L < 0.05) continue;
        const cx = (ax + bx) / 2, cz = (az + bz) / 2, a = Math.atan2(bz - az, bx - ax), ca = Math.cos(a), sa = Math.sin(a);
        if (zone) { fencePiece(k, ax, az, ca, sa, L, bci >= 0 ? 0 : y0, y0 + hgt, shut.has(i), wide * 1.05); if (bci >= 0 && y0 > 0) solidBox(1, cx, cz, ca, sa, L / 2 + 0.08, 0.12, 0, 0, y0); }   // (and the low wall it stands on, as thick as it is drawn)
        const bar = (s0, s1, y0, y1, col) => quadV([ax + ca * s0, y0, az + sa * s0], [ax + ca * s1, y0, az + sa * s1], [ax + ca * s1, y1, az + sa * s1], [ax + ca * s0, y1, az + sa * s0], -sa, 0, ca, col);
        if (k === 0) { conc.box(cx, cz, a, L / 2 + 0.1, 0.1, y0, y0 + hgt, CC || BLOCK); conc.box(cx, cz, a, L / 2 + 0.1, 0.13, y0 + hgt, y0 + hgt + 0.08, CC ? CC.map(v => v * 1.08) : BLOCKCAP); }
        else if (k === 7 || k === 8) { const C7 = CC || BLOCK; (k === 7 ? flat : conc).box(cx, cz, a, L / 2 + 0.08, k === 7 ? 0.1 : 0.14, y0, y0 + hgt, C7); if (k === 7) flat.box(cx, cz, a, L / 2 + 0.08, 0.14, y0 + hgt, y0 + hgt + 0.07, C7.map(v => Math.min(1, v * 1.1))); else if (near) for (let y = 0.2; y < hgt - 0.05; y += 0.2) for (const sd of [-1, 1]) { const ox_ = -sa * 0.142 * sd, oz_ = ca * 0.142 * sd; quadV([ax + ox_, y0 + y, az + oz_], [bx + ox_, y0 + y, bz + oz_], [bx + ox_, y0 + y + 0.012, bz + oz_], [ax + ox_, y0 + y + 0.012, az + oz_], 0, 0, 1, C7.map(v => v * 0.72)); } }   // (8: a split-face block's courses near a route)
        else if (k === 11) {                                                          // (run 8) a chain-link fence with SCREENING: posts (one at each piece's start, the pieces ≤ 4 m), a top rail, the fabric in its colour a little below it
          const SCR = CC || [0.12, 0.2, 0.12], PST = [0.45, 0.46, 0.46];
          metal.box(ax, az, a, 0.035, 0.035, y0, y0 + hgt + 0.05, PST); bar(0, L, y0 + hgt - 0.04, y0 + hgt, PST);
          flat.box(cx + sa * 0.04, cz - ca * 0.04, a, L / 2, 0.01, y0 + 0.05, y0 + hgt - 0.1, SCR);
          if (i + 2 === n) metal.box(bx, bz, a, 0.035, 0.035, y0, y0 + hgt + 0.05, PST);
        }
        else if (k === 9) {                                                           // a breeze-block screen: a white wall pierced by its pattern (near a route the dark holes on both faces)
          const C9 = CC || PICKET; conc.box(cx, cz, a, L / 2 + 0.05, 0.1, y0, y0 + hgt, C9); conc.box(cx, cz, a, L / 2 + 0.06, 0.13, y0 + hgt, y0 + hgt + 0.06, C9);
          if (near) for (let s = 0.22; s < L - 0.15; s += 0.4) for (let y = 0.25; y < hgt - 0.2; y += 0.4) for (const sd of [-1, 1]) { const ox_ = -sa * 0.102 * sd, oz_ = ca * 0.102 * sd, p0 = [ax + ca * (s - 0.12) + ox_, az + sa * (s - 0.12) + oz_], p1 = [ax + ca * (s + 0.12) + ox_, az + sa * (s + 0.12) + oz_]; quadV([p0[0], y0 + y, p0[1]], [p1[0], y0 + y, p1[1]], [p1[0], y0 + y + 0.24, p1[1]], [p0[0], y0 + y + 0.24, p0[1]], 0, 0, 1, [0.12, 0.12, 0.11]); }
        }
        else if (k === 10) {                                                          // a cable railing: thin posts, a top rail, horizontal cables
          const col = CC || [0.55, 0.56, 0.56];
          bar(-0.03, 0.03, y0, y0 + hgt, col); bar(0, L, y0 + hgt - 0.04, y0 + hgt, col); for (const f of [0.2, 0.4, 0.6, 0.8]) bar(0, L, y0 + hgt * f, y0 + hgt * f + 0.012, col);
        }
        else if (LEAVES) continue;                                                      // (w28: drawn above, the whole run at once)
        else if (k === 4 || k === 5) flat.box(cx, cz, a, L / 2 + 0.15, k === 4 ? wide || 0.45 : 0.22, y0, y0 + hgt, (CC || (k === 4 ? HEDGE : IVY)).map(v => v * (0.92 + ((hb + i) % 7) / 50)));
        else if (k === 3) flat.box(cx, cz, a, L / 2, 0.03, y0, y0 + hgt, CC || BOARDS);
        else {                                                                        // posts and rails; near a route its pickets (or a chain link's wires) too
          const col = CC || (k === 1 ? CHAIN : k === 6 ? PICKET : RAIL);
          bar(-0.04, 0.04, y0, y0 + hgt + 0.05, col); bar(0, L, y0 + hgt - 0.06, y0 + hgt, col); bar(0, L, y0 + 0.1, y0 + 0.16, col);
          if (near && k === 1) for (const y of [hgt * 0.35, hgt * 0.68]) bar(0, L, y0 + y, y0 + y + 0.015, col);
          else if (near) { const step = k === 6 ? 0.22 : 0.3; for (let s = step; s < L - 0.05; s += step) bar(s - 0.02, s + 0.02, y0 + 0.16, y0 + hgt - (k === 6 ? 0 : 0.06), col); }
        }
      }
    }
    /* (run 4, sides) the small things a row stands where they were SEEN (frontage.py seen_things: `sk` [kind, x, z (dm), facing (deg), h (cm), w (cm), text, colour]):
       0 a parking sign's post, 1 a SPEED LIMIT sign, 2 a fire hydrant, 3 a utility cabinet, 4 a mailbox, 5 a name board on two posts, 6 a low pedestal, 7 a pole sign, 9 a closing's pier. Plain
       shapes and plain letters; no emblem. */
    const SKCOL = [null, hex('#6f7f72'), hex('#d9d8d0'), hex('#f0efe8'), hex('#2d4a7a'), hex('#e9e1cc'), hex('#2b2b2b'), hex('#7a7d78'), hex('#3f6f6a'), hex('#b8986e'), hex('#c4ae88'), hex('#8c3f2e'), hex('#b8946a'), hex('#b5a38a'), hex('#d2b48c'), hex('#8e9294'), hex('#4b3527'), hex('#e3b32a'), hex('#2f6b3a')];   // (… 17 yellow, 18 street-sign green: run 9)   // (run 8: 14 tan stucco, 15 grey siding, 16 dark brown wood)   // (… 10 tan block, 11 brick red, 12 brown tan, 13 tan stone: run 7)   // (… 9 tan brick: run 6, a closing's piers)
    KIND = 3;   // (A1: h and w are metres from the line below on; the kinds of run 9 — 14 … 18, 20, 21 — divided by a hundred once more, and stood a hundredth as high: street-name blades lay on the pavement, wall letters were 3 mm)
    const quad2 = (P, c) => { both([P[0], P[1], P[2]], c); both([P[0], P[2], P[3]], c); };   // (four points, seen from either side)
    /* (26/12) A SHOP AFTER DARK: light, not paint — each corner with its own colour, laid over what is there where it is the brighter (tiles.js `shops`, drawn at night alone). lit: a pane, brighter above than below; spill: what falls
       from the front on the ground before it. Which panes are dark, and whether the light is warm or white, is chance by the front's place: no picture says */
    const WARM = hex('#ffcf8f'), WHITE_ = hex('#e9eedf'), lit = (A, B, D, E, cA, cD, N) => { for (const [p, c] of [[A, cA], [B, cA], [D, cD], [A, cA], [D, cD], [E, cD]]) shops.v(p[0], p[1], p[2], N[0], N[1], N[2], c); };   // (A B below, D E above, seen from the front)
    const spill = (at, hw, o1, o2, c) => { const p = (s, o) => { const q = at(s, o); return [q[0], 0.03, q[1]]; }, N = [0, 1, 0], O = [0, 0, 0], tri = (A, B, D, cA, cB, cD) => { for (const [q, k_] of [[A, cA], [B, cB], [D, cD]]) shops.v(q[0], q[1], q[2], 0, 1, 0, k_); };
      lit(p(hw, o1), p(-hw, o1), p(-hw, o2), p(hw, o2), c, O, N); for (const e of [-1, 1]) tri(p(e * hw, o1), p(e * (hw + 2.6), o1), p(e * hw, o2), c, O, O); };   // (to nothing 4.6 m out and 2.6 m aside)
    const glass = (at, hw, w, y0, h, m, o, seed, k_) => { const c = seed % 5 < 3 ? WARM : WHITE_;   // the bays between a front's mullions, each its own strength
      for (let q = 0; q < m; q++) { const r = hash(seed, q, 7) % 100 / 100; if (r < 0.1) continue; const s0 = -hw + w * q / m + 0.035, s1 = -hw + w * (q + 1) / m - 0.035, f = (0.62 + 0.38 * r) * k_, a = at(s1, o), b = at(s0, o); lit([a[0], y0 + 0.04, a[1]], [b[0], y0 + 0.04, b[1]], [b[0], h - 0.04, b[1]], [a[0], h - 0.04, a[1]], c.map(v => v * f * 0.45), c.map(v => v * f), [0, 0, 1]); }
      if (y0 < 1.2) spill(at, hw, 0.12, 4.6, c.map(v => v * 0.1 * k_)); };
    /* (i6) boards or stones laid in level courses on a face: `at` (along it, out of it), every piece its own shade of one colour; only those that differ are drawn over the sheet */
    const courses = (at, s0, s1, y0, y1, o, c, rh, len, spread, seed) => {
      let r = seed >>> 0; const rnd = () => { r = Math.imul(r ^ (r >>> 15), 0x2c1b3c6d) >>> 0; r = Math.imul(r ^ (r >>> 12), 0x297a2d39) >>> 0; r = (r ^ (r >>> 15)) >>> 0; return r / 4294967296; };
      const sheet = (a0, a1, b0, b1, c_) => { const p = at(a1, o), q0 = at(a0, o); flatW(p[0], p[1], q0[0], q0[1], b0, b1, c_); }, n = Math.max(1, Math.round((y1 - y0) / rh));
      for (let i = 0; i < n; i++) { const ya = y0 + (y1 - y0) * i / n, yb = y0 + (y1 - y0) * (i + 1) / n; let s = s0 - rnd() * len;
        while (s < s1) { const e = s + len * (0.5 + rnd()), f = 1 + (rnd() - 0.55) * 2 * spread, g = (rnd() - 0.5) * 0.12; const a0 = Math.max(s, s0), a1 = Math.min(e, s1); if (a1 - a0 > 0.03 && Math.abs(f - 1) > 0.05) sheet(a0 + 0.006, a1 - 0.006, ya + 0.006, yb - 0.006, c.map((v, j) => Math.max(0, v * (f + (j - 1) * g)))); s = e; } }
    };
    /* (i6) a pillar: s along, o out of the face it stands before; r its half width (d: its half depth); square (s), round (r) or of coursed stone (t) */
    const pillar = (at, s, o, r, y0, y1, c, make, seed, side, d = r) => {
      const [px, pz] = at(s, o);
      if (make === 'r') { const n = 12, P = (j, y) => { const t_ = 2 * Math.PI * j / n; return [px + Math.cos(t_) * r, y, pz + Math.sin(t_) * r]; }; for (let j = 0; j < n; j++) quad2([P(j, y0), P(j + 1, y0), P(j + 1, y1), P(j, y1)], c.map(v => v * (0.86 + 0.14 * Math.abs(Math.cos(Math.PI * (j + 0.5) / n))))); solidBox(KIND, px, pz, 1, 0, r, r, r, y0, y1); return; }
      conc.box(px, pz, side, r, d, y0, y1, c);
      if (make === 't') for (const [q0, w_, off] of [[0, r, d], [1, d, r], [2, r, d], [3, d, r]]) { const ca = [[1, 0], [0, 1], [-1, 0], [0, -1]][q0], o_ = [[0, 1], [-1, 0], [0, -1], [1, 0]][q0]; courses((u, v) => at(s + ca[0] * u + o_[0] * v, o + ca[1] * u + o_[1] * v), -w_, w_, y0, y1, off + 0.012, c, 0.13, 0.38, 0.22, seed + q0 * 97); }
    };
    /* the freight railways (data/rails.py writes `rl`): the tracks, the banks they run on, their bridges, their level crossings with streets */
    const RL = { bed: hex('#8f897e'), tie: hex('#50443a'), steel: hex('#7c6f66'), top: hex('#c4c1bc'), panel: hex('#6f6c67'), gap: hex('#2a2826'), girder: hex('#8d9aa6'), under: hex('#5d666e'), white: hex('#e9e8e2'), red: hex('#b3241d'), lens: hex('#4a0f0c'), black: hex('#16181a'), pole: hex('#c3c6c6'), wall: [0.98, 0.98, 0.95] };
    for (const r of t.rl || []) {
      const X_ = k => r[k] / 10;
      if (r[0] === 0) {                                                               // a track: ballast, ties, two rails (flags: 1 ties and rails one by one, 2 on a bridge, 4 let into a street's paving)
        const fl = r[1], near = fl & 1, on = fl & 2, st = fl & 4; let left_ = 0.3;
        for (let k = 2; k + 5 < r.length; k += 3) {
          const ax = X_(k), az = X_(k + 1), ay = r[k + 2] / 100, bx = X_(k + 3), bz = X_(k + 4), by = r[k + 5] / 100, L = Math.hypot(bx - ax, bz - az); if (L < 0.05) continue;
          const ux = (bx - ax) / L, uz = (bz - az) / L, P = (s, o, up) => [ax + ux * s - uz * o, ay + (by - ay) * s / L + up, az + uz * s + ux * o], lie = (s0, s1, o0, o1, up, c) => quadX(flat, P(s0, o0, up), P(s1, o0, up), P(s1, o1, up), P(s0, o1, up), 0, 1, 0, c);
          if (st) {                                                                   // panels between and beside the rails, level with the street; the rails flush in them
            lie(0, L, -1.95, 1.95, 0.012, RL.panel);
            for (const o of [-0.75, 0.75]) { lie(0, L, o - 0.09, o + 0.09, 0.016, RL.gap); lie(0, L, o - 0.035, o + 0.035, 0.02, RL.top); }
            continue;
          }
          if (!on) { lie(0, L, -1.55, 1.55, -0.02, RL.bed); for (const sg of [-1, 1]) { const A = P(0, 1.55 * sg, -0.02), B = P(L, 1.55 * sg, -0.02), C = P(L, 2.3 * sg, -0.36), D = P(0, 2.3 * sg, -0.36); quadX(flat, A, B, C, D, -uz * sg * 0.41, 0.91, ux * sg * 0.41, RL.bed); } }
          if (!near) lie(0, L, -1.3, 1.3, 0, RL.bed.map((v, i) => v * 0.55 + RL.tie[i] * 0.45));
          else { let s = left_; for (; s < L; s += 0.6) lie(Math.max(0, s - 0.115), Math.min(L, s + 0.115), -1.3, 1.3, 0, RL.tie); left_ = s - L; }
          for (const o of [-0.7525, 0.7525]) {
            lie(0, L, o - 0.036, o + 0.036, 0.16, RL.top);
            if (near) for (const sg of [-1, 1]) quadX(flat, P(0, o + 0.036 * sg, 0.16), P(L, o + 0.036 * sg, 0.16), P(L, o + 0.05 * sg, -0.02), P(0, o + 0.05 * sg, -0.02), -uz * sg, 0, ux * sg, RL.steel);
          }
        }
      } else if (r[0] === 1) {                                                        // a bank of dry earth: its top 3.2 m to either side of the track, its foot where there is room for it
        for (let k = 2; k + 9 < r.length; k += 5) {
          const ax = X_(k), az = X_(k + 1), ay = r[k + 2] / 100, bx = X_(k + 5), bz = X_(k + 6), by = r[k + 7] / 100, L = Math.hypot(bx - ax, bz - az); if (L < 0.05) continue;
          const ux = (bx - ax) / L, uz = (bz - az) / L, P = (e, o, y) => e ? [bx - uz * o, y, bz + ux * o] : [ax - uz * o, y, az + ux * o], y0 = Y.base - 0.04, hh = hash(r[k], r[k + 1], 91) % 100 / 100, e = [0.58 - 0.12 * hh, 0.51 - 0.03 * hh, 0.37 - 0.05 * hh];
          quadX(conc, P(0, -3.2, ay), P(1, -3.2, by), P(1, 3.2, by), P(0, 3.2, ay), 0, 1, 0, [0.6, 0.57, 0.5]);
          for (const [sg, fa, fb] of [[-1, r[k + 3] / 10, r[k + 8] / 10], [1, r[k + 4] / 10, r[k + 9] / 10]]) {
            const A = P(0, 3.2 * sg, ay), B = P(1, 3.2 * sg, by), C = P(1, fb * sg, y0), D = P(0, fa * sg, y0);
            for (const [on_, V, sd] of [[k === 2, [P(0, 0, ay), A, D, P(0, 0, y0)], -1], [k + 14 >= r.length, [P(1, 0, by), B, C, P(1, 0, y0)], 1]]) if (on_) quadX(conc, ...V, ux * sd, 0, uz * sd, e);   // (its ends: across, down to the ground)
            for (const [p, q, w] of [[A, B, C], [A, C, D]]) { const u = q.map((v, i) => v - p[i]), v = w.map((z, i) => z - p[i]); let N = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]; const l = Math.hypot(...N); if (l < 1e-6) continue; if (N[1] < 0) N = N.map(z => -z); quadX(conc, p, q, w, w, N[0] / l, N[1] / l, N[2] / l, e); }
          }
        }
      } else if (r[0] === 2) {                                                        // a span: two steel girders, beams across between them, a walkway with a railing outside one
        const ax = X_(2), az = X_(3), bx = X_(4), bz = X_(5), y = r[6] / 100, L = Math.hypot(bx - ax, bz - az), a = Math.atan2(bz - az, bx - ax), ux = Math.cos(a), uz = Math.sin(a), M = (s, o) => [ax + ux * s - uz * o, az + uz * s + ux * o];
        for (const sg of [-1, 1]) {
          { const [x, z] = M(L / 2, 2.4 * sg); metal.box(x, z, a, L / 2, 0.05, y - 1.3, y + 0.42, RL.girder); metal.box(x, z, a, L / 2, 0.2, y - 1.35, y - 1.3, RL.girder); metal.box(x, z, a, L / 2, 0.2, y + 0.42, y + 0.47, RL.girder); }
          for (let s = 0.9; s < L; s += 1.8) { const [x, z] = M(s, 2.4 * sg); metal.box(x, z, a, 0.03, 0.17, y - 1.3, y + 0.42, RL.girder); }
        }
        for (let s = 0.7; s < L; s += 1.5) { const [x, z] = M(s, 0); metal.box(x, z, a, 0.11, 2.32, y - 0.85, y - 0.3, RL.under); }
        { const [x, z] = M(L / 2, 0); metal.box(x, z, a, L / 2, 2.32, y - 0.3, y - 0.02, RL.under); }
        { const [x, z] = M(L / 2, 3.1); metal.box(x, z, a, L / 2, 0.48, y + 0.1, y + 0.16, RL.under); for (const u of [0.65, 1.2]) { const [p, q] = M(L / 2, 3.55); metal.box(p, q, a, L / 2, 0.022, y + 0.16 + u, y + 0.21 + u, RL.girder); } for (let s = 0.1; s <= L; s += 2.2) { const [p, q] = M(s, 3.55); metal.box(p, q, a, 0.03, 0.03, y + 0.1, y + 1.4, RL.girder); } }
      } else if (r[0] === 3) {                                                        // an abutment: a white wall across the bank's end, its wings coming down with the bank
        const x = X_(2), z = X_(3), a = r[4] * Math.PI / 180, fx = Math.cos(a), fz = Math.sin(a), y = r[5] / 100 + 0.05, half = r[6] / 10 + 0.3, y0 = Y.base, P = (v, up, d = 0) => [x - fz * v + fx * d, up, z + fx * v + fz * d], uv = q => q.flatMap(p => [((p[0] - x) * -fz + (p[2] - z) * fx) / 4, p[1] / 4]);
        const down = v => Math.max(0.5, y - Math.max(0, Math.abs(v) - half) / 1.6), O = [-r[7] / 10, -half, half, r[8] / 10];
        for (let k = 0; k < 3; k++) { const u = O[k], v = O[k + 1]; if (v - u < 0.05) continue; const q = [P(u, y0), P(v, y0), P(v, down(v)), P(u, down(u))]; quadX(conc, ...q, fx, 0, fz, RL.wall, uv(q)); const g = [P(u, down(u)), P(v, down(v)), P(v, down(v), -0.45), P(u, down(u), -0.45)], l = Math.hypot(v - u, down(v) - down(u)), s = (down(u) - down(v)) / l; quadX(conc, ...g, -fz * s, (v - u) / l, fx * s, RL.wall, uv(g)); }
        for (const [v, sg] of [[O[0], -1], [O[3], 1]]) quadX(conc, P(v, y0), P(v, y0, -0.45), P(v, down(v), -0.45), P(v, down(v)), -fz * sg, 0, fx * sg, RL.wall);
      } else if (r[0] === 4) {                                                        // a level crossing's signal: a crossbuck, two red lamps (dark: no train is coming), a gate standing up; over several lanes an arm with two more
        const x = X_(2), z = X_(3), a = r[4] * Math.PI / 180, fx = Math.cos(a), fz = Math.sin(a), lx = -fz, lz = fx, arm = r[5] / 10, P = (v, up, d = 0) => [x + lx * v + fx * d, up, z + lz * v + fz * d];   // (it faces its traffic, a; lx, lz: from the kerb over the lanes)
        const top = r[1] ? 6.3 : 4.3; metal.box(x, z, a, 0.07, 0.07, 0, top, RL.pole); conc.box(x, z, a, 0.35, 0.35, 0.02, 0.2, CONC.walk);
        for (const t_ of [Math.PI / 4, -Math.PI / 4]) for (const sd of [1, -1]) { const c = Math.cos(t_), s = Math.sin(t_), q = [[-0.6, -0.11], [0.6, -0.11], [0.6, 0.11], [-0.6, 0.11]].map(([u, v]) => P(u * c - v * s, 3.75 + u * s + v * c, sd * 0.1)); quadX(flat, ...q, fx * sd, 0, fz * sd, RL.white); }
        const pair = (v, up) => { for (const o of [-0.4, 0.4]) { const [cx, , cz] = P(v + o, up); metal.box(cx, cz, a, 0.05, 0.3, up - 0.3, up + 0.3, RL.black); for (const sd of [1, -1]) { const c0 = P(v + o, up, sd * 0.057); for (let k = 0; k < 8; k++) { const e = [k, k + 1].map(m => P(v + o + 0.15 * Math.cos(m * Math.PI / 4), up + 0.15 * Math.sin(m * Math.PI / 4), sd * 0.057)); quadX(flat, c0, e[0], e[1], e[1], fx * sd, 0, fz * sd, RL.lens); } } } };
        pair(0, 2.6);
        { const [gx, , gz] = P(0.1, 0, 0.42); metal.box(gx, gz, a, 0.2, 0.26, 0.1, 1.25, RL.pole); const n = 9, l = 0.78, c = Math.sin(0.14), s = Math.cos(0.14); for (let k = 0; k < n; k++) for (const sd of [1, -1]) quadX(flat, ...[[k * l, -0.06], [(k + 1) * l, -0.06], [(k + 1) * l, 0.06], [k * l, 0.06]].map(([u, v]) => P(0.35 + u * c + v * s, 1.0 + u * s - v * c, 0.42 + sd * 0.02)), fx * sd, 0, fz * sd, k & 1 ? RL.white : RL.red); }
        if (r[1]) { for (const up of [5.45, 6.0]) { const [mx, , mz] = P(arm / 2, 0); metal.box(mx, mz, a, 0.04, arm / 2, up, up + 0.08, RL.pole); } for (let v = 1.2; v < arm; v += 1.6) { const [mx, , mz] = P(v, 0); metal.box(mx, mz, a, 0.025, 0.025, 5.5, 6.0, RL.pole); } pair(arm - 0.45, 5.0); if (arm > 6.5) pair(arm - 3.9, 5.0); }
      } else if (r[0] === 5) {                                                        // the stop line before it
        const ax = X_(2), az = X_(3), bx = X_(4), bz = X_(5), L = Math.hypot(bx - ax, bz - az); if (L < 0.5) continue; const w = r[6] / 200, nx = -(bz - az) / L * w, nz = (bx - ax) / L * w; quadX(marks, [ax - nx, Y.mark, az - nz], [bx - nx, Y.mark, bz - nz], [bx + nx, Y.mark, bz + nz], [ax + nx, Y.mark, az + nz], 0, 1, 0, [0.92, 0.92, 0.9]);
      } else if (r[0] === 6) { const a = r[1] * Math.PI / 180; conc.box(X_(2), X_(3), a, r[5] / 100, 2.95, Y.base, r[4] / 100, RL.wall); }   // a pier between two lanes' roadways
    }
    for (const q of t.sk || []) {
      const k = q[0], a = q[3] * Math.PI / 180, fx = Math.cos(a), fz = Math.sin(a), E = k >= 25 && k <= 34 ? (q[8] || 0) / 1000 : 0, x = q[1] / 10 + fx * E, z = q[2] / 10 + fz * E, h = q[4] / 100, w = q[5] / 100, txt = q[6] || '', C = SKCOL[q[7]] || null, side = a + Math.PI / 2;   // (E, w28: moved along its facing onto the building's face, one before the other: data/onface.py)
      if (k === 0) { metal.box(x, z, side, 0.025, 0.025, 0, 2.4, METAL.post); metal.box(x, z, side, 0.15, 0.012, 1.9, 2.35, SIGNW); }
      else if (k === 1) {                                                             // a SPEED LIMIT sign: white plate, black letters, facing the traffic it is for
        metal.box(x, z, side, 0.025, 0.025, 0, 2.6, METAL.post); metal.box(x + fx * 0.03, z + fz * 0.03, side, 0.3, 0.012, 1.85, 2.6, SIGNW);
        const lc = [0.05, 0.05, 0.05], o = [fx, fz], c0 = [x + fx * 0.045, z + fz * 0.045]; letters('SPEED', c0, o, 2.47, 0.07, 0.5, lc); letters('LIMIT', c0, o, 2.36, 0.07, 0.5, lc); letters(txt || '25', c0, o, 2.1, 0.24, 0.5, lc);
      }
      else if (k === 2) { const Y = C || hex('#d9a21b'); metal.box(x, z, side, 0.13, 0.13, 0, 0.55, Y); metal.box(x, z, side, 0.16, 0.16, 0.55, 0.62, Y); metal.box(x, z, side, 0.08, 0.08, 0.62, 0.75, Y); metal.box(x, z, side + Math.PI / 2, 0.2, 0.05, 0.35, 0.43, Y); }
      else if (k === 3 || k === 6) { conc.box(x, z, side, w / 2 || 0.5, k === 6 ? 0.15 : 0.25, 0, h || 1.1, C || SKCOL[1]); }
      else if (k === 4) { metal.box(x, z, side, 0.26, 0.24, 0, 0.35, METAL.post); metal.box(x, z, side, 0.26, 0.24, 0.35, 1.15, C || SKCOL[4]); }
      else if (k === 14) {                                                            // (run 9) plain letters on a face (a building row's `wall_text`): h the middle's height (cm), w the letters' height (cm); a = the face's outward way
        const lines_ = txt.split('|'), lh = w || 0.4, col = C || LETTER_DARK;
        lines_.forEach((tl, i) => letters(tl, [x + fx * 0.04, z + fz * 0.04], [fx, fz], h - i * lh * 1.4, lh, tl.length * lh * 0.9 + 0.2, col));
      }
      else if (k === 15) {                                                            // (run 9) a round disc on a face (a round window, a vent, a plate): centre h cm up, w its diameter (cm)
        const rr = (w || 0.7) / 2, yc = h, ux = -fz, uz = fx, col = C || [0.06, 0.07, 0.08];
        for (let j = 0; j < 10; j++) { const a0 = 2 * Math.PI * j / 10, a1 = 2 * Math.PI * (j + 1) / 10; tri2(flat, [x + fx * 0.05, yc, z + fz * 0.05], [x + fx * 0.05 + ux * rr * Math.cos(a0), yc + rr * Math.sin(a0), z + fz * 0.05 + uz * rr * Math.cos(a0)], [x + fx * 0.05 + ux * rr * Math.cos(a1), yc + rr * Math.sin(a1), z + fz * 0.05 + uz * rr * Math.cos(a1)], col); }
      }
      else if (k === 16) {                                                            // (run 9) a round utility cover flush in the roadway, the walk or a strip (a square concrete collar when w > 120)
        const rr = 0.35, col = [0.22, 0.22, 0.22]; if (w > 1.2) flat.box(x, z, 0, w / 2, w / 2, 0, 0.012, [0.62, 0.62, 0.6]);
        for (let j = 0; j < 8; j++) { const a0 = 2 * Math.PI * j / 8, a1 = 2 * Math.PI * (j + 1) / 8; flat.up(0.016, col, [x, z, x + rr * Math.cos(a0), z + rr * Math.sin(a0), x + rr * Math.cos(a1), z + rr * Math.sin(a1)], 0, 0, 1); }
      }
      else if (k === 22) {                                                            // (the years' layers) a FLAGPOLE: a slim pale pole, a ball on it, a plain cloth hanging in a light wind (its colour the row's; no emblem)
        const PL = [0.82, 0.83, 0.84], y1 = h || 12, CL = C || SKCOL[4]; metal.box(x, z, a, 0.06, 0.06, 0, y1, PL); metal.box(x, z, a, 0.1, 0.1, y1, y1 + 0.18, SKCOL[17]);
        const n = 6, L = w || 2.4, H = L * 0.6, at = q => { const d = L * q / n, s = Math.sin(q * 1.3) * 0.12 * (q / n); return [x + fx * d - fz * s, z + fz * d + fx * s]; };
        for (let q = 0; q < n; q++) { const p0 = at(q), p1 = at(q + 1), d0 = 0.16 * q / n, d1 = 0.16 * (q + 1) / n; quad2([[p0[0], y1 - 0.2 - d0, p0[1]], [p1[0], y1 - 0.2 - d1, p1[1]], [p1[0], y1 - 0.2 - H - d1, p1[1]], [p0[0], y1 - 0.2 - H - d0, p0[1]]], CL.map(v => v * (0.9 + 0.1 * Math.cos(q * 1.3)))); }
      }
      else if (k === 23) {                                                            // … a playing field's LIGHT MAST: a tall pole, two cross arms w wide, a row of lamps on each looking at the field (the way it faces)
        const y1 = h || 21, G_ = [0.5, 0.51, 0.51]; metal.box(x, z, side, 0.16, 0.16, 0, y1, G_);
        for (const y of [y1 - 0.15, y1 - 1.5]) { metal.box(x, z, side, (w || 4) / 2, 0.06, y, y + 0.12, G_); for (let q = -2; q <= 2; q++) metal.box(x - fz * q * (w || 4) / 5 + fx * 0.22, z + fx * q * (w || 4) / 5 + fz * 0.22, side, 0.26, 0.16, y + 0.14, y + 0.62, [0.72, 0.73, 0.72]); }
        for (const [o, y] of [[-1.2, y1 + 0.2], [1.2, y1 + 0.2], [0, y1 - 1.1]]) { const l0 = lamps.length / 3, q0 = pools.length / 5; lamps.push(x - fz * o + fx * 0.4, y, z + fx * o + fz * 0.4); if (!o) pools.push(x + fx * 26, 0, z + fz * 26, 46, 1.5); tinted(l0, q0, 3); }   // (after dark they burn, white: his clip of 29/12/2022)
      }
      else if (k === 24) {                                                            // … a MOUND of dug earth: w across, h high, uneven (the seed is where it stands)
        const R_ = (w || 8) / 2, E = C || [0.35, 0.25, 0.16], hv = hash(q[1], q[2], 24), n = 12, P = [[], []];
        for (let j = 0; j < n; j++) { const t_ = 2 * Math.PI * j / n; for (const [r, f] of [[0, 1], [1, 0.52]]) { const u = 0.82 + ((hv >>> ((j * 3 + r * 5) % 24)) % 9) / 26; P[r].push([x + Math.cos(t_) * R_ * f * u, r ? h * (0.7 + ((hv >>> ((j * 2) % 20)) % 7) / 24) : -0.05, z + Math.sin(t_) * R_ * f * u]); } }
        for (let j = 0; j < n; j++) { const m = (j + 1) % n, d_ = 0.86 + ((hv >>> (j % 16)) % 6) / 30; quad2([P[0][j], P[0][m], P[1][m], P[1][j]], E.map(v => v * d_)); both([P[1][j], P[1][m], [x, h, z]], E.map(v => v * (d_ + 0.05))); }
        solidBox(4, x, z, 1, 0, R_ * 0.55, R_ * 0.55, 0.3, 0, h);
      }
      else if (k === 29) {                                                            // (the years' layers) a STEEL FRAME going up: w by txt's depth (cm), its floors, its colour; no floors: a row of bare columns only
        const [d_, n_, hx] = txt.split(';'), D = (d_ | 0) / 100, nf = n_ | 0, FC = hex(hx || '#7a3f2e'), ca = Math.cos(a), sa = Math.sin(a), nx = Math.max(1, Math.round(w / 9)), nz = Math.max(1, Math.round(D / 9)), pt = (u, v) => [x + ca * u - sa * v, z + sa * u + ca * v];
        for (let i = 0; i <= nx; i++) for (let j = 0; j <= nz; j++) { const [px, pz] = pt(-w / 2 + w * i / nx, -D / 2 + D * j / nz); metal.box(px, pz, a, nf ? 0.17 : 0.32, nf ? 0.17 : 0.32, 0, nf ? h : h * (0.8 + ((i * 3 + j * 5) % 4) * 0.07), FC); if (!nf) metal.box(px, pz, a, 0.16, 0.16, h * 0.8, h * 1.12, [0.2, 0.1, 0.07]); }
        for (let f = 1; f <= nf; f++) { const y = h * f / nf; for (let i = 0; i <= nx; i++) { const [px, pz] = pt(-w / 2 + w * i / nx, 0); metal.box(px, pz, a + Math.PI / 2, D / 2, 0.11, y - 0.42, y, FC); } for (let j = 0; j <= nz; j++) { const [px, pz] = pt(0, -D / 2 + D * j / nz); metal.box(px, pz, a, w / 2, 0.11, y - 0.42, y, FC); } }
      }
      else if (k === 30) {                                                            // … an ARCHED SIGN over a way in, on two posts: h to the band's middle, w between the posts, its word on both faces
        const ca = Math.cos(a), sa = Math.sin(a), BL = C || SKCOL[4], n = 10, y = t => h - 0.9 + 1.1 * (1 - (2 * t - 1) ** 2), P = t => [x + ca * w * (t - 0.5), z + sa * w * (t - 0.5)];
        for (const t of [0, 1]) { const [px, pz] = P(t); metal.box(px, pz, a, 0.28, 0.28, 0, h - 0.55, [0.6, 0.61, 0.62]); }
        for (let q = -1; q < n + 1; q++) { const t0 = q / n, t1 = (q + 1) / n, A_ = P(t0), B_ = P(t1); for (const [lo, hi, c, o] of [[-0.42, 0.42, BL, 0], [0.42, 0.5, [0.75, 0.76, 0.77], 0], [-0.5, -0.42, [0.75, 0.76, 0.77], 0]]) quad2([[A_[0], y(t0) + lo, A_[1]], [B_[0], y(t1) + lo, B_[1]], [B_[0], y(t1) + hi, B_[1]], [A_[0], y(t0) + hi, A_[1]]], c); }
        for (const sd of [1, -1]) [...txt].forEach((ch, i, l) => { const t = 0.5 - (i - (l.length - 1) / 2) / (l.length + 0.6) * 0.95 * sd, [px, pz] = P(t); letters(ch, [px - sa * 0.05 * -sd, pz + ca * 0.05 * -sd], [sa * sd, -ca * sd], y(t), 0.56, 0.7, LETTER_LIGHT); });
      }
      else if (k >= 25 && k <= 28) {                                                  // (the years) what stands ON a building's face, as SEEN (a row's `on_face`: frontage.py building_parts); at the face, `facing` out of it, w along it; the rest in txt, cm and #rrggbb
        const v = txt.split(';'), ux = -fz, uz = fx, hw = w / 2, at = (s, o) => [x + ux * s + fx * o, z + uz * s + fz * o];
        const sheet = (s0, s1, y0, y1, o, c) => { const p = at(s1, o), q0 = at(s0, o); flatW(p[0], p[1], q0[0], q0[1], y0, y1, c); };
        const slab = (s0, s1, o0, o1, y0, y1, c) => { const [px, pz] = at((s0 + s1) / 2, (o0 + o1) / 2); conc.box(px, pz, side, Math.abs(s1 - s0) / 2, Math.abs(o1 - o0) / 2, y0, y1, c); };
        if (k === 25) {                                                               // a PANEL from v[0] up to h: upright boards (b), glass in dark mullions (g), standing seams (s), a plain colour (p)
          const y0 = (v[0] | 0) / 100, mk = v[1], PC = hex(v[2] || '#8a8c8e'), DK = mk === 'g' ? [0.12, 0.12, 0.125] : PC.map(c => c * 0.62), m = Math.max(1, Math.round(w / (mk === 'b' ? 0.3 : mk === 's' ? 0.45 : 1.25)));
          sheet(-hw, hw, y0, h, 0.045, PC);
          if (mk === 'l') {                                                           // (i6) a paper screen: white panes in a grid of thin bars (the second colour), a stouter frame round it
            const BR = hex(v[3] || '#5a3524'), cl = (v[4] | 0) / 100 || 0.27, nu = Math.max(1, Math.round(w / cl)), nv = Math.max(1, Math.round((h - y0) / (cl * 1.07)));
            for (let q = 0; q <= nu; q++) { const s = -hw + w * q / nu, t_ = q === 0 || q === nu ? 0.05 : 0.018; sheet(Math.max(-hw, s - t_), Math.min(hw, s + t_), y0, h, 0.055, BR); }
            for (let q = 0; q <= nv; q++) { const y = y0 + (h - y0) * q / nv, t_ = q === 0 || q === nv ? 0.05 : 0.018; sheet(-hw, hw, y - t_, y + t_, 0.056, BR); }
          } else if (mk === 'h' || mk === 't') courses(at, -hw, hw, y0, h, 0.05, PC, mk === 'h' ? 0.19 : 0.13, mk === 'h' ? 1.7 : 0.42, mk === 'h' ? 0.34 : 0.2, hash(q[1], q[2], 25));   // (i6) long boards laid level, every one its own shade; thin courses of stone
          else if (mk !== 'p') for (let q = mk === 'g' ? 0 : 1; q <= (mk === 'g' ? m : m - 1); q++) { const s = -hw + w * q / m, t_ = mk === 'g' ? 0.03 : 0.013; sheet(s - t_, s + t_, y0, h, 0.052, DK); }
          if (mk === 'g') for (const y of [y0, h]) sheet(-hw, hw, y - 0.04, y + 0.04, 0.055, DK);
          if ((mk === 'g' || mk === 'l') && h - y0 > 1.2) glass(at, hw, w, y0, h, mk === 'g' ? m : Math.max(1, Math.round(w / 0.9)), 0.049, hash(q[1], q[2], 25), mk === 'g' ? 0.8 : 0.28);
        } else if (k === 26) {                                                        // a SCREEN OF TALL ARCHES, v[0] of them, v[1] before the face: slim posts, the wall over the arches to h, a roof out to it, a tile edge
          const n = Math.max(1, v[0] | 0), o = (v[1] | 0) / 100, WC = hex(v[2] || '#f1efe8'), a1 = w / n, r = a1 / 2 - 0.14, rise = Math.min(r, 1.6), ys = h - 0.45 - rise;
          for (let q = 0; q <= n; q++) { const s = -hw + q * a1; slab(s - 0.14, s + 0.14, o - 0.14, o + 0.14, 0, h - 0.45, WC); }
          for (let q = 0; q < n; q++) for (let j = 0; j < 10; j++) { const c = -hw + (q + 0.5) * a1, t0 = -r + 2 * r * j / 10, t1 = -r + 2 * r * (j + 1) / 10, y = u => ys + rise * Math.sqrt(Math.max(0, 1 - (u / r) ** 2));
            for (const d of [0.1, -0.1]) { const A = at(c + t0, o + d), B = at(c + t1, o + d); quad2([[A[0], y(t0), A[1]], [B[0], y(t1), B[1]], [B[0], h, B[1]], [A[0], h, A[1]]], WC); } }
          slab(-hw - 0.14, hw + 0.14, 0, o + 0.14, h, h + 0.12, WC.map(c => c * 0.92)); slab(-hw - 0.3, hw + 0.3, o - 0.25, o + 0.4, h + 0.12, h + 0.34, hex(v[3] || '#a5523a'));
        } else if (k === 27) {                                                        // a round corner TURRET, corbelled out of the wall: from v[0] to h, windows round it, a cone v[1] high over it
          const y0 = (v[0] | 0) / 100, cone = (v[1] | 0) / 100, WC = hex(v[2] || '#efe9da'), RC = hex(v[3] || '#5d534c'), n = 10, P = (j, r, y) => { const t_ = 2 * Math.PI * (j + 0.5) / n; return [x + Math.cos(t_) * r, y, z + Math.sin(t_) * r]; };
          for (let j = 0; j < n; j++) { const sh = 0.86 + 0.14 * Math.abs(Math.cos(Math.PI * j / n));
            quad2([P(j, hw, y0), P(j + 1, hw, y0), P(j + 1, hw, h), P(j, hw, h)], WC.map(c => c * sh)); quad2([P(j, hw * 0.35, y0 - 0.8), P(j + 1, hw * 0.35, y0 - 0.8), P(j + 1, hw, y0), P(j, hw, y0)], WC.map(c => c * 0.8));
            const wy = y0 + (h - y0) * 0.3, wt = h - 0.25, g = (a_, b_, q) => a_.map((c, i) => c + (b_[i] - c) * q), A = P(j, hw + 0.03, wy), B = P(j + 1, hw + 0.03, wy), D = P(j, hw + 0.03, wt), E = P(j + 1, hw + 0.03, wt); quad2([g(A, B, 0.16), g(A, B, 0.84), g(D, E, 0.84), g(D, E, 0.16)], GLASS);
            both([P(j, hw + 0.28, h - 0.05), P(j + 1, hw + 0.28, h - 0.05), [x, h + cone, z]], RC.map(c => c * sh)); }
        } else {                                                                      // a LONG BALCONY: its floor at h, a solid parapet v[0] high, v[1] deep; v[3] 'b': a railing of bars about a floor of the colour v[4]
          const rl = (v[0] | 0) / 100, d = (v[1] | 0) / 100, WC = hex(v[2] || '#e9e9e4');
          if (v[3] === 'b') {
            const FC = hex(v[4] || '#d9d6cc'), rod = (s, o, y0, y1, c) => { const p = at(s, o), r = 0.014; for (const [dx, dz] of [[ux, uz], [fx, fz]]) quad2([[p[0] - dx * r, y0, p[1] - dz * r], [p[0] + dx * r, y0, p[1] + dz * r], [p[0] + dx * r, y1, p[1] + dz * r], [p[0] - dx * r, y1, p[1] - dz * r]], c); };
            slab(-hw, hw, 0, d, h - 0.2, h, FC); slab(-hw, hw, d - 0.04, d, h + rl - 0.05, h + rl, WC); slab(-hw, hw, d - 0.035, d - 0.005, h + 0.08, h + 0.12, WC);
            for (let q = 0, n = Math.max(1, Math.round(w / 0.16)); q <= n; q++) rod(-hw + 0.02 + (w - 0.04) * q / n, d - 0.02, h, h + rl, WC);
            for (const e of [-1, 1]) { slab(e * hw, e * (hw - 0.04), 0, d, h + rl - 0.05, h + rl, WC); for (let q = 1, n = Math.max(2, Math.round(d / 0.2)); q < n; q++) rod(e * (hw - 0.02), d * q / n, h, h + rl, WC); }
          } else {
            slab(-hw, hw, 0, d, h - 0.16, h, WC.map(c => c * 0.82)); slab(-hw, hw, d - 0.12, d, h - 0.2, h + rl, WC);
            for (const e of [-1, 1]) slab(e * hw, e * (hw - 0.12), 0, d, h - 0.16, h + rl, WC.map(c => c * 0.95));
          }
        }
      }
      else if (k >= 31 && k <= 35) {                                                  // (i6: the places he ate and shopped at) a SHOP'S FRONT part by part, as SEEN (a row's `on_face`: frontage.py building_parts); at the face, `facing` out of it, w along it; the rest in txt, cm and #rrggbb ('-': none)
        const v = txt.split(';'), ux = -fz, uz = fx, hw = w / 2, at = (s, o) => [x + ux * s + fx * o, z + uz * s + fz * o], cm = i => (v[i] | 0) / 100, hx = (i, d) => (v[i] && v[i] !== '-' ? hex(v[i]) : d);
        const pt = (s, o, y) => { const p = at(s, o); return [p[0], y, p[1]]; }, sheet = (s0, s1, y0, y1, o, c) => { const p = at(s1, o), q0 = at(s0, o); flatW(p[0], p[1], q0[0], q0[1], y0, y1, c); };
        const slab = (A, s0, s1, o0, o1, y0, y1, c) => { const [px, pz] = at((s0 + s1) / 2, (o0 + o1) / 2); A.box(px, pz, side, Math.abs(s1 - s0) / 2, Math.abs(o1 - o0) / 2, y0, y1, c); };
        if (k === 31) {                                                               // a SIGN: its board v[0] high (none: bare letters), its letters' colour, its words; h its middle
          const bh = cm(0), BC = hx(1, null), IC = hx(2, LETTER_DARK), T = v.slice(3).join(';').split('|'), n = T.length;
          if (BC) slab(flat, -hw, hw, 0.02, 0.16, h - bh / 2, h + bh / 2, BC);
          T.forEach((tl, i) => letters(tl, at(0, BC ? 0.175 : 0.09), [fx, fz], h + bh / 2 - bh * (i + 0.5) / n, bh * (BC ? 0.6 : 0.86) / n, w - (BC ? Math.min(0.3, w * 0.12) : 0), IC, 1.3));   // (a shop's letters: heavier than a street's)
          const lum = c => 0.2 * c[0] + 0.7 * c[1] + 0.1 * c[2];                       // after dark: a light board shines behind its dark letters; else the letters do, in their own colour, a dark one's as white
          if (BC && lum(BC) > 0.3) { const a = at(hw - 0.05, 0.166), b = at(-hw + 0.05, 0.166), c = BC.map(v => v * 0.6); lit([a[0], h - bh / 2 + 0.05, a[1]], [b[0], h - bh / 2 + 0.05, b[1]], [b[0], h + bh / 2 - 0.05, b[1]], [a[0], h + bh / 2 - 0.05, a[1]], c, c, [0, 0, 1]); }
          else { const L_ = lum(IC), c = L_ < 0.08 ? WHITE_.map(v => v * 0.75) : IC.map(v => Math.min(1, v * Math.min(3, 0.55 / Math.max(0.12, L_)))); T.forEach((tl, i) => letters(tl, at(0, BC ? 0.18 : 0.095), [fx, fz], h + bh / 2 - bh * (i + 0.5) / n, bh * (BC ? 0.6 : 0.86) / n, w - (BC ? Math.min(0.3, w * 0.12) : 0), c, 1.3, shops)); }
        } else if (k === 32) {                                                        // a PENT ROOF of tiles along the wall: h its eave, v[0] its top at the wall, v[1] how far out; its tiles, its fascia (v[4] high) in a frame (v[9]), v[5] posts under it
          const yt = cm(0), o = cm(1), TC = hx(2, hex('#6b4a3a')), FC = hx(3, hex('#e9e4d8')), fh = cm(4), n = v[5] | 0, r = cm(6) || 0.15, PC = hx(7, FC), rd = v[8] || 's', FR = hx(9, null), DK = TC.map(c => c * 0.66), yb = h - 0.1 - fh, c0 = cm(10), c1 = cm(11), i0 = -hw + c0, i1 = hw - c1;   // (v[10], v[11]: how much shorter its top is than its eave at either end: mitred at a corner, let in at an inner one)
          face([pt(-hw, o, h), pt(hw, o, h), pt(i1, 0, yt), pt(i0, 0, yt)], TC); quad2([pt(i0, -0.02, yt), pt(i1, -0.02, yt), pt(i1, -0.02, h - 0.1), pt(i0, -0.02, h - 0.1)], FC.map(c => c * 0.8));
          const m = Math.max(2, Math.round(w / 0.32)), ny_ = o / Math.hypot(o, yt - h) * 0.03, no = (yt - h) / Math.hypot(o, yt - h) * 0.03;
          for (let q = 0; q <= m; q++) { const s = -hw + w * q / m, f = s < i0 && c0 > 0 ? (s + hw) / c0 : s > i1 && c1 > 0 ? (hw - s) / c1 : 1; if (f < 0.04) continue;   // its ribs (at a mitre they stop at the hip)
            face([pt(s - 0.035, o + no, h + ny_), pt(s + 0.035, o + no, h + ny_), pt(s + 0.035, o * (1 - f) + no, h + (yt - h) * f + ny_), pt(s - 0.035, o * (1 - f) + no, h + (yt - h) * f + ny_)], DK); }
          for (const e of [-1, 1]) if (!(e < 0 ? c0 : c1)) both([pt(e * hw, o, h), pt(e * hw, 0, yt), pt(e * hw, 0, h - 0.1)], FC), both([pt(e * hw, o, h), pt(e * hw, 0, h - 0.1), pt(e * hw, o, h - 0.1)], FC);
          slab(flat, -hw - 0.02, hw + 0.02, o - 0.05, o + 0.06, h - 0.1, h + 0.02, FR || DK);
          if (fh > 0) { slab(flat, -hw, hw, o - 0.12, o, yb, h - 0.1, FC); if (FR) { for (const y of [yb, h - 0.1 - 0.14]) sheet(-hw, hw, y, y + 0.14, o + 0.02, FR); const bay = cm(12), b1 = cm(13), at_ = [-hw + 0.08, hw - 0.08]; if (bay > 0) { for (let s = b1 >= 0 ? -hw + b1 : hw + b1; Math.abs(s) < hw - 0.3; s += b1 >= 0 ? bay : -bay) at_.push(s); } else for (let q = 1, b_ = Math.max(1, Math.round(w / 5.2)); q < b_; q++) at_.push(-hw + w * q / b_); for (const s of at_) sheet(s - 0.08, s + 0.08, yb, h - 0.1, o + 0.022, FR); } }   // (its posts: v[12] m apart, the first v[13] m from the one end, less than 0: from the other)
          quad2([pt(-hw, 0, yb + 0.02), pt(hw, 0, yb + 0.02), pt(hw, o - 0.1, yb + 0.02), pt(-hw, o - 0.1, yb + 0.02)], FC.map(c => c * 0.62));   // (its underside)
          { const c = WARM.map(v => v * 0.2), z_ = yb + 0.012; lit(pt(i0, 0.05, z_), pt(i1, 0.05, z_), pt(hw, o - 0.12, z_), pt(-hw, o - 0.12, z_), c, c.map(v => v * 0.45), [0, -1, 0]); }   // (after dark: the lamps under it)
          for (let i = 0; i < n; i++) { const s = n === 1 ? 0 : -hw + r + (w - 2 * r) * i / (n - 1); pillar(at, s, o - r - 0.12, r, 0.06, yb + 0.02, PC, rd, hash(q[1] + i, q[2], 32), side); }
        } else if (k === 33) {                                                        // an AWNING of cloth or sheet: h its top at the wall, v[0] how far it falls, v[1] how far out, v[3] the strip that hangs from its edge
          const dr = cm(0), o = cm(1), AC = hx(2, hex('#7a2a2e')), vl = cm(3);
          face([pt(-hw, o, h - dr), pt(hw, o, h - dr), pt(hw, 0.05, h), pt(-hw, 0.05, h)], AC); quad2([pt(-hw, o, h - dr), pt(hw, o, h - dr), pt(hw, o, h - dr - vl), pt(-hw, o, h - dr - vl)], AC.map(c => c * 0.9));
          for (const e of [-1, 1]) both([pt(e * hw, o, h - dr), pt(e * hw, 0.05, h), pt(e * hw, 0.05, h - dr)], AC.map(c => c * 0.8)), quad2([pt(e * hw, o, h - dr), pt(e * hw, 0.05, h - dr), pt(e * hw, 0.05, h - dr - vl), pt(e * hw, o, h - dr - vl)], AC.map(c => c * 0.8));
          if (v[4] === 's') { const m = Math.max(2, Math.round(w / 0.45)); for (let q = 0; q <= m; q++) { const s = -hw + w * q / m; face([pt(s - 0.02, o, h - dr + 0.02), pt(s + 0.02, o, h - dr + 0.02), pt(s + 0.02, 0.05, h + 0.02), pt(s - 0.02, 0.05, h + 0.02)], AC.map(c => c * 0.75)); } }   // (standing seams: metal)
        } else if (k === 34) {                                                        // a front that stands up over the roof with leaning ends: from v[0] to h, its top v[1] % as wide as its foot, an edge band
          const y0 = cm(0), f = (v[1] | 0) / 100, GC = hx(2, hex('#d9d8d2')), EC = hx(3, null), th = 0.3, T = (s, y, o) => pt(s * (1 + (f - 1) * (y - y0) / (h - y0)), o, y);
          quad2([T(-hw, y0, th), T(hw, y0, th), T(hw, h, th), T(-hw, h, th)], GC); face([T(-hw, h, th), T(hw, h, th), T(hw, h, -0.6), T(-hw, h, -0.6)], GC.map(c => c * 0.9));
          for (const e of [-1, 1]) quad2([T(e * hw, y0, th), T(e * hw, h, th), T(e * hw, h, -0.6), T(e * hw, y0, -0.6)], GC.map(c => c * 0.82));
          if (EC) { const E = 0.16, L_ = (s0, y_0, s1, y_1, wd) => { const p0 = T(s0, y_0, th + 0.02), p1 = T(s1, y_1, th + 0.02), dx = [p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]], l = Math.hypot(...dx) || 1, up = [-(dx[1]) * ux * Math.sign(s1 - s0 || 1), Math.hypot(dx[0], dx[2]), -(dx[1]) * uz * Math.sign(s1 - s0 || 1)].map(c => c / l * wd); quad2([p0, p1, p1.map((c, i) => c - up[i]), p0.map((c, i) => c - up[i])], EC); };
            L_(-hw * 0.99, h, hw * 0.99, h, E); for (const e of [-1, 1]) { const A = T(e * hw, y0, th + 0.02), B = T(e * hw, h, th + 0.02), i_ = -e * E; quad2([A, B, [B[0] + ux * i_, B[1], B[2] + uz * i_], [A[0] + ux * i_, A[1], A[2] + uz * i_]], EC); } }
        } else pillar(at, 0, 0, hw, 0, h, hx(1, hex('#b99a7c')), v[0] || 's', hash(q[1], q[2], 35), side, cm(2) || hw);   // a PILLAR of its own: square, round or of coursed stone
      }
      else if (k === 17) { const B_ = C || [0.9, 0.9, 0.88]; metal.box(x, z, a, 0.08, 0.08, 0, h || 1, B_); metal.box(x, z, a, 0.085, 0.085, 0, 0.15, SKCOL[17]); }   // (run 9) a BOLLARD: a short post, a yellow foot
      else if (k === 18) {                                                            // (run 9) a STREET-NAME POST: a slim post, two green blades crossing at its top, their names in pale letters
        const top = h || 3; metal.box(x, z, 0, 0.03, 0.03, 0, top + 0.3, METAL.post); const nm = txt.split('|');
        [0, Math.PI / 2].forEach((r, i) => { metal.box(x, z, r, 0.45, 0.01, top + i * 0.18, top + 0.15 + i * 0.18, SKCOL[18]); if (nm[i]) for (const sd of [1, -1]) letters(nm[i], [x - Math.sin(r) * 0.015 * sd, z + Math.cos(r) * 0.015 * sd], [-Math.sin(r) * sd, Math.cos(r) * sd], top + 0.075 + i * 0.18, 0.09, 0.85, LETTER_LIGHT); });
      }
      else if (k === 19) { metal.box(x, z, side, 0.03, 0.03, 0, 2.6, METAL.post); const yc = 2.2; for (const sd of [1, -1]) both([[x + fx * 0.03 * sd, yc + 0.38, z + fz * 0.03 * sd], [x + fx * 0.03 * sd - fz * 0.38, yc, z + fz * 0.03 * sd + fx * 0.38], [x + fx * 0.03 * sd + fz * 0.38, yc, z + fz * 0.03 * sd - fx * 0.38]], SKCOL[17]), both([[x + fx * 0.03 * sd, yc - 0.38, z + fz * 0.03 * sd], [x + fx * 0.03 * sd - fz * 0.38, yc, z + fz * 0.03 * sd + fx * 0.38], [x + fx * 0.03 * sd + fz * 0.38, yc, z + fz * 0.03 * sd - fx * 0.38]], SKCOL[17]); }   // (run 9) a yellow diamond WARNING SIGN on a post
      else if (k === 20) {                                                            // (run 9) an entry ARBOR: two white posts each side, a beam across, slats over it; `facing` along the path, w its width (cm)
        const hw2 = (w || 1.4) / 2, W_ = C || [0.94, 0.94, 0.92], ux = -fz, uz = fx;
        for (const e of [-1, 1]) for (const d of [-0.3, 0.3]) metal.box(x + ux * hw2 * e + fx * d, z + uz * hw2 * e + fz * d, a, 0.05, 0.05, 0, 2.3, W_);
        for (const d of [-0.3, 0.3]) metal.box(x + fx * d, z + fz * d, a + Math.PI / 2, hw2 + 0.25, 0.04, 2.2, 2.32, W_);
        for (let q = -2; q <= 2; q++) metal.box(x + ux * hw2 * q / 2.2, z + uz * hw2 * q / 2.2, a, 0.5, 0.03, 2.32, 2.38, W_);
      }
      else if (k === 21) {                                                            // (run 9) a small gabled DORMER on a slope: from h (cm: the walls' top) up 1.2 m, w wide, its face down the slope (a)
        const y0 = h, hw2 = (w || 1.4) / 2, ux = -fz, uz = fx, WC = C || [0.9, 0.86, 0.78], RC = [0.42, 0.2, 0.14];
        conc.box(x - fx * 0.5, z - fz * 0.5, side, hw2, 0.6, y0, y0 + 1.0, WC); flat.box(x + fx * 0.11, z + fz * 0.11, side, hw2 * 0.6, 0.01, y0 + 0.3, y0 + 0.85, GLASS);
        const fr = [x + fx * 0.1, z + fz * 0.1], bk = [x - fx * 1.1, z - fz * 1.1];
        both([[fr[0] - ux * (hw2 + 0.1), y0 + 1.0, fr[1] - uz * (hw2 + 0.1)], [fr[0] + ux * (hw2 + 0.1), y0 + 1.0, fr[1] + uz * (hw2 + 0.1)], [fr[0], y0 + 1.5, fr[1]]], WC);
        for (const e of [-1, 1]) { const P0 = [fr[0] + ux * (hw2 + 0.1) * e, y0 + 1.0, fr[1] + uz * (hw2 + 0.1) * e], P1 = [bk[0] + ux * (hw2 + 0.1) * e, y0 + 1.0, bk[1] + uz * (hw2 + 0.1) * e], P2 = [bk[0], y0 + 1.5, bk[1]], P3 = [fr[0], y0 + 1.5, fr[1]]; both([P0, P1, P2], RC); both([P0, P2, P3], RC); }
      }
      else if (k === 12) {                                                            // (run 8) a building row's CHIMNEY: a stucco stack from the ground to its top (h), w along x, its depth in txt (cm), a cap
        const d2 = (parseInt(txt, 10) || 60) / 200, CC2 = C || SKCOL[14]; conc.box(x, z, 0, w / 2 || 0.45, d2, 0, h - 0.1, CC2); conc.box(x, z, 0, (w / 2 || 0.45) + 0.06, d2 + 0.06, h - 0.1, h, CC2.map(v => v * 0.85));
      }
      else if (k === 13) {                                                            // (run 8) a building row's SCREEN on its face: vertical slats w long (along a), h tall, 0.2 m before the face; a dark gate under it (txt: its width, cm)
        const SC = C || SKCOL[16], ca = Math.cos(a), sa = Math.sin(a), nx2 = sa, nz2 = -ca;   // (the face's outward side: the screen's points are on the face; the street is on its left looking along a)
        const gw = (parseInt(txt, 10) || 0) / 100, side2 = a + Math.PI / 2;
        for (let s0 = -w / 2 + 0.06; s0 < w / 2; s0 += 0.22) conc.box(x + ca * s0 + nx2 * 0.2, z + sa * s0 + nz2 * 0.2, a, 0.04, 0.05, 0, h, SC);
        conc.box(x + nx2 * 0.2, z + nz2 * 0.2, a, w / 2, 0.06, h - 0.12, h, SC.map(v => v * 0.8));
        if (gw > 0) flat.box(x + nx2 * 0.28, z + nz2 * 0.28, a, gw / 2, 0.02, 0, 2.1, [0.05, 0.05, 0.05]);
      }
      else if (k === 10) {                                                            // (run 7) a low monument sign wall: a solid block of its colour, a cap, plain letters on its face (the street's)
        const BC = C || SKCOL[13], hm = h || 1.2, wm = w || 3.0, dark = (BC[0] + BC[1] + BC[2]) / 3 < 0.25;
        conc.box(x, z, side, wm / 2, 0.25, 0, hm - 0.08, BC); conc.box(x, z, side, wm / 2 + 0.05, 0.3, hm - 0.08, hm, BC.map(v => v * 0.85));
        if (txt) { const lines_ = txt.split('|'); lines_.forEach((tl, i) => letters(tl, [x + fx * 0.26, z + fz * 0.26], [fx, fz], hm * (0.62 - 0.3 * i / lines_.length), Math.min(0.4, hm * 0.32 / lines_.length), wm - 0.4, dark ? LETTER_LIGHT : LETTER_DARK)); }
      }
      else if (k === 11) {                                                            // (run 7) a kerb inlet: a dark slot in the kerb's face (w long), a slab and a round cover on the walk behind it; `facing` towards the roadway
        flat.box(x + fx * 0.01, z + fz * 0.01, side, w / 2 || 3.5, 0.02, 0.01, 0.12, [0.03, 0.03, 0.03]);
        conc.box(x - fx * 0.6, z - fz * 0.6, side, (w / 2 || 3.5) + 0.2, 0.55, 0.12, 0.16, CONC.walk.map(v => v * 0.9)); conc.box(x - fx * 0.6, z - fz * 0.6, side, 0.3, 0.3, 0.16, 0.17, [0.25, 0.25, 0.24]);
      }
      else if (k === 9) {                                                             // (run 6) a closing's pier (frontage.py piers): square, a cap a little wider, a ball light on top when the row says so; a = the closing's way along
        const hw = (w || 0.45) / 2, PC = C || SKCOL[9], hp = h || 1.5;
        conc.box(x, z, a, hw, hw, 0, hp - 0.06, PC); conc.box(x, z, a, hw + 0.04, hw + 0.04, hp - 0.06, hp, PC.map(v => v * 0.86));
        if (txt.toLowerCase() === 'light') {                                          // (run 8) a LANTERN: a short dark stem, a small glazed box lamp, a dark cap
          const D = [0.1, 0.1, 0.1]; conc.box(x, z, a, 0.035, 0.035, hp, hp + 0.08, D); conc.box(x, z, a, 0.1, 0.1, hp + 0.08, hp + 0.1, D);
          conc.box(x, z, a, 0.085, 0.085, hp + 0.1, hp + 0.3, [0.96, 0.9, 0.7]); for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) conc.box(x + (Math.cos(a) * sx - Math.sin(a) * sz) * 0.085, z + (Math.sin(a) * sx + Math.cos(a) * sz) * 0.085, a, 0.012, 0.012, hp + 0.1, hp + 0.3, D);
          conc.box(x, z, a, 0.13, 0.13, hp + 0.3, hp + 0.34, D); conc.box(x, z, a, 0.05, 0.05, hp + 0.34, hp + 0.38, D);
        }
      }
      else if (k === 7) {                                                             // (run 5) a pole sign: a pale board on a pole, its name on both faces
        const bh = q[8] ? q[8] / 100 : 1.4, BC = q[9] ? hex(q[9]) : C || SKCOL[5], ink = q[10] ? hex(q[10]) : LETTER_DARK; const pr = Math.min(0.5, Math.max(0.1, w * 0.036)); if (h - bh > (q[11] || 0) / 100 + 0.05) metal.box(x, z, side, pr, pr, (q[11] || 0) / 100, h - bh, METAL.post);   // (its board as high and in the colours it was seen in, where its row says)
        conc.box(x, z, side, w / 2, 0.12, Math.max(0, h - bh), h, BC); for (const sd of [1, -1]) { const lines_ = txt.split('|'); lines_.forEach((tl, i) => letters(tl, [x + fx * 0.13 * sd, z + fz * 0.13 * sd], [fx * sd, fz * sd], h - bh * (i + 0.5) / lines_.length, Math.min(q[8] ? 0.9 : 0.5, bh * 0.6 / lines_.length), w - 0.3, ink)); }
      }
      else if (k === 5) {                                                             // a name board on two posts: its plain colour, plain letters (one face, the street's; the back plain)
        const bh = Math.min(0.9, h * 0.55), y0 = h - bh, BC = C || SKCOL[5], dark = (BC[0] + BC[1] + BC[2]) / 3 < 0.25, lc = dark ? LETTER_LIGHT : LETTER_DARK;
        for (const e of [-1, 1]) metal.box(x - fz * e * (w / 2 - 0.12), z + fx * e * (w / 2 - 0.12), side, 0.05, 0.05, 0, y0 + 0.05, dark ? [0.1, 0.1, 0.1] : [0.9, 0.9, 0.88]);
        conc.box(x, z, side, w / 2, 0.06, y0, h, BC);
        const lines_ = txt.split('|'), lh = Math.min(bh * 0.5, bh * 0.8 / lines_.length); lines_.forEach((tl, i) => letters(tl, [x + fx * 0.07, z + fz * 0.07], [fx, fz], h - bh * (i + 0.5) / lines_.length, lh * 0.7, w - 0.2, lc));
      }
    }
    KIND = 2;
    for (const q of t.bs || []) {                                                     // a bus stop: a post with a plain sign at the kerb; a bench, a shelter at the walk's back
      const x = q[0] / 10, z = q[1] / 10, a = q[2] * Math.PI / 180, nx = q[3] / 100, nz = q[4] / 100, wd = q[5] / 10, fl = q[6];
      metal.box(x, z, a, 0.04, 0.04, 0, 2.9, METAL.post); metal.box(x, z, a, 0.3, 0.02, 2.2, 2.85, SIGNW); metal.box(x, z, a, 0.3, 0.025, 2.65, 2.85, SIGNB);
      if (!(fl & 3)) continue;
      const shel = fl & 2, depth = shel ? 1.6 : 0.7, back = fl & 4 ? wd - 0.45 + 0.3 + depth / 2 : wd - 0.45 - 0.15 - depth / 2, cx = x + nx * back, cz = z + nz * back;
      conc.box(cx, cz, a, 0.9, 0.22, 0.42, 0.48, BENCH); conc.box(cx + nx * 0.2, cz + nz * 0.2, a, 0.9, 0.04, 0.48, 0.9, BENCH);
      if (shel) { metal.box(cx, cz, a, 1.8, depth / 2 + 0.1, 2.35, 2.45, SHELTER); metal.box(cx + nx * (depth / 2), cz + nz * (depth / 2), a, 1.8, 0.03, 0.15, 2.35, GLASSP); for (const s of [-1, 1]) metal.box(cx + Math.cos(a) * 1.75 * s + nx * (depth / 2), cz + Math.sin(a) * 1.75 * s + nz * (depth / 2), a, 0.05, 0.05, 0, 2.35, SHELTER); }
    }

    for (const q of t.py || []) {                                                     // a shopping centre's pylon sign: a tan body, a band of plain letters a name, both faces
      const x = q[0] / 10, z = q[1] / 10, a = q[2] * Math.PI / 180, nx = Math.cos(a), nz = Math.sin(a), names = q[4].split('|'), bh = 0.62, H = 2.4 + names.length * (bh + 0.12) + 0.9;
      conc.box(x, z, a + Math.PI / 2, 1.6, 0.35, 0, H, PYLON); conc.box(x, z, a + Math.PI / 2, 1.75, 0.42, H - 0.6, H, PYLON.map(v => v * 0.9));
      names.forEach((nm, k) => { const y = H - 0.9 - (k + 0.5) * (bh + 0.12), bc = BOARD[(q[3] + k) % BOARD.length], lc = (q[3] + k) % BOARD.length === 4 ? LETTER_DARK : LETTER_LIGHT;
        for (const sd of [1, -1]) { const ox2 = nx * sd, oz2 = nz * sd, rx = oz2, rz = -ox2, cx = x + ox2 * 0.37, cz = z + oz2 * 0.37; flatW(cx - rx * 1.5, cz - rz * 1.5, cx + rx * 1.5, cz + rz * 1.5, y - bh / 2, y + bh / 2, bc); letters(nm, [cx + ox2 * 0.012, cz + oz2 * 0.012], [ox2, oz2], y, bh * 0.62, 2.8, lc); } });
    }
    /* things along the streets */
    for (const p of t.p || []) {
      const x = p[1] / 10, z = p[2] / 10, l0 = lamps.length / 3, q0 = pools.length / 5;
      if (p[0] === 0) { const hh = hash(p[1], p[2], 3), kd = Math.min(15, Math.max(0, p[3] | 0)); trees.push(x, z, p[4] / 10, (hh % 628) / 100, p[6] ? Math.min(2.4, Math.max(kd === 12 ? 0.2 : 0.4, p[6] / p[4] / TREE_TALL[kd])) : 0.85 + (hh >>> 9) % 30 / 100, (p.length > 5 && p[5] >= 0 ? p[5] : (hh >>> 16) % 6) + 16 * kd); }   // (run 4: p[5] a row's own tint — 6 a dark glossy crown, 7 a dark one; -1 none · p[6] its height, dm, measured (data/laser.py): the form is drawn as much taller or squatter than it is wide)   // (a: its kind — 0 a fig, 1 a round-headed tree, 2 a gum … 8: engine/plants.js TREE_KINDS)
      else if (p[0] === 1) { const hh = hash(p[1], p[2], 5); palms.push(x, z, p[4] / 10, (hh % 628) / 100, ((hh >>> 10) % 100) / 100 - 0.5, Math.max(0, p[3] | 0) + (p[5] ? Math.min(0.95, p[5] / 40) : 0)); }   // (run 4: p[3] the palm's kind — 0 a fan palm, 1 a queen palm · p[5] how wide its head is, dm to a side, measured (data/laser.py): a fraction of four metres, kept behind the kind's point)
      else if (p[0] === 2) {                                                          // a street light: a pole, an arm over the road, the lamp's box
        const a = p[3] * Math.PI / 180, ux = Math.cos(a), uz = Math.sin(a), kd = (p[4] | 0) % 4, cloth = (p[4] | 0) >> 2;   // (w28: which lamp it is, data/lamps.json: 0 one arm, 1 two arms in a median, 2 a post with two globes on a walk, 3 (w31) two arms, a long one and lower down a short one; + 4 a banner on it, teal, + 8 orange)
        const banner = (o, w, y0, y1) => { if (cloth) for (const e of [0.012, -0.012]) { const bx = x - uz * e, bz = z + ux * e, q = e > 0 ? [o, o + w] : [o + w, o]; flatW(bx + ux * q[0], bz + uz * q[0], bx + ux * q[1], bz + uz * q[1], y0, y1, CLOTH[cloth - 1]); } };
        if (kd === 2) {
          metal.box(x, z, a, 0.19, 0.19, 0, 0.62, METAL.globe); metal.box(x, z, a, 0.13, 0.13, 0.62, 0.9, METAL.globe); metal.box(x, z, a, 0.075, 0.075, 0.9, 4.95, METAL.globe); metal.box(x, z, a, 0.56, 0.05, 4.82, 4.95, METAL.globe); metal.box(x, z, a, 0.11, 0.11, 4.6, 4.82, METAL.globe);
          for (const e of [0.48, -0.48]) { const gx = x + ux * e, gz = z + uz * e; metal.box(gx, gz, a, 0.09, 0.09, 4.95, 5.08, METAL.globe); for (const [r_, y0, y1] of [[0.15, 5.08, 5.2], [0.2, 5.2, 5.5], [0.14, 5.5, 5.64], [0.05, 5.64, 5.78]]) { metal.box(gx, gz, a, r_, r_ * 0.62, y0, y1, METAL.glass); metal.box(gx, gz, a + Math.PI / 2, r_, r_ * 0.62, y0, y1, METAL.glass); } lamps.push(gx, 5.35, gz); } pools.push(x, 0, z, 9, 0.6);
          banner(0.1, 0.5, 3.0, 4.2);
        } else {
          const H = kd === 1 ? 10.4 : 9.0;
          if (kd === 3) {                                                              // (w31, on the strip between a main street and the one beside it: a stout pole, a long arm over the main street and lower down a short one the other way)
            metal.box(x, z, a, 0.13, 0.13, 0, 4.4, METAL.light); metal.box(x, z, a, 0.1, 0.1, 4.4, 8.7, METAL.light); metal.box(x, z, a, 0.24, 0.24, 0, 0.12, METAL.light);
            for (const [sg, y, l] of [[1, 8.9, 1.05], [-1, 7.4, 0.8]]) { const vx = ux * sg, vz = uz * sg; metal.box(x + vx * (l + 0.05), z + vz * (l + 0.05), a, l, 0.05, y - 0.2, y - 0.1, METAL.light); metal.box(x + vx * (2 * l + 0.3), z + vz * (2 * l + 0.3), a, 0.36, 0.16, y - 0.18, y, METAL.light); lamps.push(x + vx * (2 * l + 0.3), y - 0.2, z + vz * (2 * l + 0.3)); pools.push(x + vx * (2 * l + 1.3), 0, z + vz * (2 * l + 1.3), sg > 0 ? 17 : 12, sg > 0 ? 1 : 0.7); }
          } else metal.box(x, z, a, 0.08, 0.08, 0, H, METAL.light);
          for (const sg of kd === 3 ? [] : kd ? [1, -1] : [1]) { const vx = ux * sg, vz = uz * sg; metal.box(x + vx * 1.25, z + vz * 1.25, a, 1.25, 0.05, H - 0.14, H - 0.04, METAL.light); metal.box(x + vx * 2.45, z + vz * 2.45, a, 0.38, 0.17, H - 0.18, H - 0.02, METAL.light); lamps.push(x + vx * 2.45, H - 0.2, z + vz * 2.45); pools.push(x + vx * 3.6, 0, z + vz * 3.6, 1.8 * H, 1); }
          banner(0.12, 0.62, 5.0, 6.7);
        }
        tinted(l0, q0, p[5]);
      } else if (p[0] === 3) {                                                        // a street light on a wooden utility pole (the pole is frontage's): its arm and lamp only, some 8 m up
        const a = p[3] * Math.PI / 180, ux = Math.cos(a), uz = Math.sin(a);
        metal.box(x + ux * 1.2, z + uz * 1.2, a, 1.05, 0.05, 7.86, 7.96, METAL.light); metal.box(x + ux * 2.25, z + uz * 2.25, a, 0.38, 0.17, 7.82, 7.98, METAL.light);
        lamps.push(x + ux * 2.25, 7.8, z + uz * 2.25); pools.push(x + ux * 3.2, 0, z + uz * 3.2, 14, 0.9);
      } else if (p[0] === 6) {                                                        // a drum of a lamp hung under a bridge (data/lamps.json `hung`): p[3] its lower edge over the street (dm), p[4] its light
        const y = p[3] / 10; for (const a of [0, Math.PI / 4]) metal.box(x, z, a, 0.23, 0.23, y, y + 0.42, METAL.light); lamps.push(x, y - 0.02, z); pools.push(x, 0, z, 11, 1.15); tinted(l0, q0, p[4]);
      } else if (p[0] === 5) cars.push(x, z, p[3] * Math.PI / 180, p[4]);
      else if (p[0] === 4) { const a = p[3] * Math.PI / 180; metal.box(x, z, a, 0.03, 0.03, 0, 2.15, METAL.post); stops.push(x + Math.cos(a) * 0.04, 2.25, z + Math.sin(a) * 0.04, a); }
    }
    /* the light rail's platforms (data/stations.py → `pf`): a slab between the two tracks with a yellow strip along either edge, its canopy — a flat roof on posts, or a round one of coloured sheets on white ribs —, a lattice mast with a globe on top
       where one was seen, a glazed lift down to the street */
    for (const [kd, hc, ax, az, bx, bz, wc, colour, masts, lift] of t.pf || []) {
      const x0 = ax / 100, z0 = az / 100, x1 = bx / 100, z1 = bz / 100, L = Math.hypot(x1 - x0, z1 - z0), ux = (x1 - x0) / L, uz = (z1 - z0) / L, sx = -uz, sz = ux, a = Math.atan2(uz, ux), h = hc / 100, w = wc / 200, C = hex(colour), WHITE_ = [0.86, 0.87, 0.87], at = (s, o) => [x0 + ux * s + sx * o, z0 + uz * s + sz * o], mid = at(L / 2, 0);
      conc.box(mid[0], mid[1], a, L / 2, w, h - 1.25, h, CONC.median); for (const o of [-1, 1]) { const q = at(L / 2, o * (w - 0.18)); flat.box(q[0], q[1], a, L / 2, 0.17, h, h + 0.012, [0.86, 0.68, 0.12]); }
      const from = Math.min(6, L * 0.1), to = L - from;
      if (kd === 0) { const q = at(L / 2, 0); flat.box(q[0], q[1], a, (to - from) / 2, w * 0.92, h + 3.15, h + 3.42, C); for (let s = from + 2; s < to; s += 8) { const p = at(s, 0); metal.box(p[0], p[1], a, 0.12, 0.12, h, h + 3.16, METAL.post); } }
      else {
        const SEC = [[-w + 0.25, 2.5], [-w * 0.86, 3.6], [-w * 0.46, 4.45], [0, 4.75], [w * 0.46, 4.45], [w * 0.86, 3.6], [w - 0.25, 2.5]], face = (P, N, c, m) => { const e = [0, 1, 2].map(k => P[1][k] - P[0][k]), f = [0, 1, 2].map(k => P[3][k] - P[0][k]), out = (e[1] * f[2] - e[2] * f[1]) * N[0] + (e[2] * f[0] - e[0] * f[2]) * N[1] + (e[0] * f[1] - e[1] * f[0]) * N[2] > 0; for (const j of out ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2]) m.v(...P[j], ...N, c); };
        for (let k = 0; k + 1 < SEC.length; k++) { const [o0, y0] = SEC[k], [o1, y1] = SEC[k + 1], l = Math.hypot(o1 - o0, y1 - y0), no = -(y1 - y0) / l, ny = (o1 - o0) / l;      // its sheets, seen from above and from below
          for (const sd of [1, -1]) { const e = sd > 0 ? 0 : -0.03, P = [[from, o0, y0], [to, o0, y0], [to, o1, y1], [from, o1, y1]].map(([s, o, y]) => { const q = at(s, o + no * e); return [q[0], h + y + ny * e, q[1]]; }); face(P, [sx * no * sd, ny * sd, sz * no * sd], C.map(v => sd > 0 ? v : v * 0.8), flat); } }
        const rod = (p, q, r, c) => { const d = [q[0] - p[0], q[1] - p[1], q[2] - p[2]], l = Math.hypot(...d) || 1, t_ = d.map(v => v / l), hh = Math.hypot(t_[0], t_[2]), s = hh > 0.02 ? [-t_[2] / hh, 0, t_[0] / hh] : [1, 0, 0], n = [t_[1] * s[2] - t_[2] * s[1], t_[2] * s[0] - t_[0] * s[2], t_[0] * s[1] - t_[1] * s[0]];
          for (const [i, j, N] of [[1, 1, s], [1, -1, s.map(v => -v)], [-1, 1, n], [-1, -1, n.map(v => -v)]]) { const A = i === 1 ? s : n, B = i === 1 ? n : s, off = (u, v) => [0, 1, 2].map(k => A[k] * r * u + B[k] * r * v), P = [[p, 1], [p, -1], [q, -1], [q, 1]].map(([b, v]) => { const o = off(j, v); return [b[0] + o[0], b[1] + o[1], b[2] + o[2]]; }); face(P, N, c, metal); } };
        for (let s = from; s <= to + 0.01; s += (to - from) / Math.round((to - from) / 3.6)) { const Q = SEC.map(([o, y]) => { const q = at(s, o * 1.02); return [q[0], h + y + 0.07, q[1]]; }); for (let k = 0; k + 1 < Q.length; k++) rod(Q[k], Q[k + 1], 0.06, WHITE_); for (const o of [-w + 0.25, w - 0.25]) { const q = at(s, o); rod([q[0], h, q[1]], [q[0], h + 2.55, q[1]], 0.07, WHITE_); } }
        for (const m of masts) { const c = at(m / 100, 0), top = h + 13.2, leg = (k, y) => { const r = 1.15 - 0.75 * (y - h) / (top - h), u = k === 0 || k === 3 ? -r : r, v = k < 2 ? -r : r; return [c[0] + ux * u + sx * v, y, c[1] + uz * u + sz * v]; }, n = 7;
          for (let k = 0; k < 4; k++) { rod(leg(k, h), leg(k, top), 0.07, WHITE_); for (let i = 0; i < n; i++) { const y0 = h + (top - h) * i / n, y1 = h + (top - h) * (i + 1) / n; rod(leg(k, i % 2 ? y1 : y0), leg((k + 1) % 4, i % 2 ? y0 : y1), 0.035, WHITE_); rod(leg(k, y1), leg((k + 1) % 4, y1), 0.035, WHITE_); } }
          const R = 1.45, Y0 = top + R * 0.9; for (let i = 0; i < 6; i++) for (let j = 0; j < 10; j++) { const p = (i_, j_) => { const f = i_ / 6 * Math.PI, g = j_ / 10 * Math.PI * 2; return [c[0] + R * Math.sin(f) * Math.cos(g), Y0 + R * Math.cos(f), c[1] + R * Math.sin(f) * Math.sin(g)]; }; rod(p(i, j), p(i + 1, j), 0.03, WHITE_); if (i) rod(p(i, j), p(i, j + 1), 0.03, WHITE_); } }
      }
      if (lift.length) { const x = lift[0] / 100, z = lift[1] / 100; flat.box(x, z, a, 1.15, 1.15, 0, h + 2.4, C.map(v => v * 0.8)); for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) metal.box(x + ux * u * 1.17 + sx * v * 1.17, z + uz * u * 1.17 + sz * v * 1.17, a, 0.08, 0.08, 0, h + 2.5, METAL.post); for (let y = 2.4; y < h + 2.4; y += 2.4) metal.box(x, z, a, 1.2, 1.2, y, y + 0.1, METAL.post); }
    }
    /* the lights over a freeway, each where it was seen (data/signs_seen.json `lights` → signs.py → `fl`: [x, z, the road's height (cm), the way its arm reaches (deg), its foot's height (cm)]): a steel pole to 9.1 m over the road, thinner towards
       its top, an arm that curves up and out over the lanes, the lamp at its end 10.8 m up and 4.3 m out */
    for (const [lx, lz, lh, la, lf] of t.fl || []) {
      const x = lx / 100, z = lz / 100, y = lh / 100 + Y.street, a = la * Math.PI / 180, ux = Math.cos(a), uz = Math.sin(a), foot = lf / 100 + Y.base, P = [[0, 9.1], [0.5, 9.75], [1.4, 10.3], [2.7, 10.68], [4.0, 10.8]];
      metal.box(x, z, a, 0.1, 0.1, foot, y + 4.6, METAL.light); metal.box(x, z, a, 0.075, 0.075, y + 4.6, y + 9.12, METAL.light);
      for (let i = 0; i + 1 < P.length; i++) { const [o0, h0] = P[i], [o1, h1] = P[i + 1], l = Math.hypot(o1 - o0, h1 - h0), nu = -(h1 - h0) / l, nh = (o1 - o0) / l, r = 0.055 - 0.004 * i, at = (o, h, s, k) => [x + ux * (o + nu * r * k) - uz * r * s, y + h + nh * r * k, z + uz * (o + nu * r * k) + ux * r * s];   // (four faces round the arm's line: s to its side, k to its upper side)
        for (const [s0, k0, s1, k1, ns, nk] of [[-1, 1, 1, 1, 0, 1], [1, 1, 1, -1, 1, 0], [1, -1, -1, -1, 0, -1], [-1, -1, -1, 1, -1, 0]]) { const q = [at(o0, h0, s0, k0), at(o1, h1, s0, k0), at(o1, h1, s1, k1), at(o0, h0, s1, k1)], N = [ux * nu * nk - uz * ns, nh * nk, uz * nu * nk + ux * ns];
          const e = [q[1][0] - q[0][0], q[1][1] - q[0][1], q[1][2] - q[0][2]], f = [q[3][0] - q[0][0], q[3][1] - q[0][1], q[3][2] - q[0][2]], out = (e[1] * f[2] - e[2] * f[1]) * N[0] + (e[2] * f[0] - e[0] * f[2]) * N[1] + (e[0] * f[1] - e[1] * f[0]) * N[2] > 0;
          for (const j of out ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2]) metal.v(q[j][0], q[j][1], q[j][2], N[0], N[1], N[2], METAL.light); } }
      metal.box(x + ux * 4.3, z + uz * 4.3, a, 0.38, 0.15, y + 10.68, y + 10.84, METAL.light); lamps.push(x + ux * 4.35, y + 10.66, z + uz * 4.35); pools.push(x + ux * 5.4, y, z + uz * 5.4, 20, 1);
    }
    /* signals: a pole beyond the crossing on the right, its arm back over the lanes, three heads */
    for (const s of t.s || []) {
      const x = s[0] / 10, z = s[1] / 10, a = s[2] * Math.PI / 180, arm = Math.abs(s[3]) / 10, sg = s[3] < 0 ? -1 : 1, ux = Math.cos(a), uz = Math.sin(a), lx = uz * sg, lz = -ux * sg;   // u: the way the traffic goes · l: its left (a pole that stands on that traffic's left reaches right: an arm below nought)
      metal.box(x, z, a, 0.14, 0.14, 0, 6.3, METAL.pole);
      metal.box(x + lx * arm / 2, z + lz * arm / 2, Math.atan2(lz, lx), arm / 2, 0.09, 5.95, 6.13, METAL.pole);
      const put = (hx, hy, hz) => {
        metal.box(hx, hz, a, 0.16, 0.19, hy - 0.56, hy + 0.56, METAL.head); metal.box(hx + ux * 0.1, hz + uz * 0.1, a, 0.02, 0.33, hy - 0.72, hy + 0.72, METAL.plate);
        for (let k = 0; k < 3; k++) heads.push(hx - ux * 0.17, hy + 0.34 - k * 0.34, hz - uz * 0.17, a, s[4], s[5], k);
      };
      put(x + lx * arm, 5.45, z + lz * arm); put(x + lx * arm * 0.52, 5.45, z + lz * arm * 0.52); put(x - ux * 0.02 + lx * 0.34, 3.3, z - uz * 0.02 + lz * 0.34);
      if (s.length > 6 && t.sn && t.sn[s[6]]) blades.push(x + lx * Math.min(arm * 0.26, 3.2), 6.62, z + lz * Math.min(arm * 0.26, 3.2), a, s[6]);   // the street-name blade, on the arm near the pole (tiles.js draws its words)
    }

    KIND = 0;
    /* what the traffic leaves on a lane: its middle darker by the oil, most where cars wait at a light or a stop sign. In the aerial picture an arterial's lane is 5 % darker in its middle than at its lines (half a metre and
       more to the point, so really somewhat more), over the last 50 m to a limit line half as much again; a collector's half of that, a freeway's concrete less; on a home street nothing shows. The lanes are those the other
       cars drive (data/traffic.py `tr`). A strip of `worn`: red its share, green where across it is (0 to 1), its uv the world's metres / 4 */
    for (const r of t.tr || []) {
      const share = r[1] === 4 && r[3] ? [0, 0.17, 0.25][r[3]] || 0.08 : [0, 0.09, 0.17, 0.12, 0.10][r[1]]; if (!share) continue;   // (w41: on a freeway most in the two lanes on the right, the trucks': I-405's profile in the aerial picture 0.05, 0.05, 0.20, 0.12 from the barrier out at 0.6 m a point; 0.26 to 0.38 in his picture of 25/4/2021 on the 110, IMG_7081)
      let k = 10 + 2 * r[9]; const up = r[k++], n = (r.length - k) / (up ? 3 : 2), P = []; let x = 0, y = 0, z = 0, l = 0;
      for (let q = 0; q < n; q++) { x += r[k++] / 100; z += r[k++] / 100; if (q) l += Math.hypot(x - P[q - 1][0], z - P[q - 1][2]); P.push([x, 0, z, l]); } if (up) for (let q = 0; q < n; q++) { y += r[k++] / 100; P[q][1] = y; }
      if (l < 6) continue; const wait = r[6] === 1 || r[6] === 2, at = [], over = [0, 4, ...(wait ? [l - 45, l - 22, l - 7] : []), l - 1.5, l].filter(v => v >= 0 && v <= l), S = [...new Set([...P.map(q => q[3]), ...over])].sort((a, b) => a - b);
      for (let q = 0, i = 0; q < S.length; q++) { const v = S[q]; if (q && v - at[at.length - 1][3] < 0.4 && v < l) continue; while (i + 2 < P.length && P[i + 1][3] <= v) i++; const a = P[i], b = P[i + 1], f = (v - a[3]) / ((b[3] - a[3]) || 1), dx = b[0] - a[0], dz = b[2] - a[2], d = Math.hypot(dx, dz) || 1; at.push([a[0] + dx * f, a[1] + (b[1] - a[1]) * f, a[2] + dz * f, v, -dz / d, dx / d, share * (r[5] ? Math.min(1, 0.25 + v / 5) : 1) * (wait ? 1 + 0.75 * Math.max(0, Math.min(1, (v - l + 45) / 38)) : 1) * (r[5] && v > l - 0.1 ? 0 : 1)]); }
      /* (a point that lies on the line between its neighbours, as deep and as dark, says nothing: left out) */
      const lies = (A, B, C) => { const f = (B[3] - A[3]) / ((C[3] - A[3]) || 1), g = i => Math.abs(A[i] + (C[i] - A[i]) * f - B[i]); return Math.hypot(g(0), g(2)) < 0.02 && g(1) < 0.004 && g(6) < 0.004; };
      for (let q = 1, from = [at[0]]; q + 1 < at.length;) { if (from.concat([at[q]]).slice(1).every(B => lies(from[0], B, at[q + 1]))) from.push(...at.splice(q, 1)); else from = [at[q++]]; }
      const H = 1.5, put = (q, e) => { const X = q[0] + q[4] * H * e, Z = q[2] + q[5] * H * e; worn.v(X, q[1] + 0.012, Z, 0, 1, 0, [q[6], e > 0 ? 1 : 0, 0], (X + ox) / 4, (Z + oz) / 4); };
      for (let q = 0; q + 1 < at.length; q++) { const A = at[q], B = at[q + 1]; put(A, -1); put(A, 1); put(B, -1); put(A, 1); put(B, 1); put(B, -1); }
    }

    const out = { i: t.i, j: t.j, buildings: nb, solid: new Float32Array(SOLID), gates: new Float32Array(gates), cuts: new Float32Array(cuts), plain: flat.done(), road: road.done(), marks: marks.done(), conc: conc.done(), walls: walls.done(), shops: shops.done(), green: green.done(), worn: worn.done(), wires: Object.assign(wires.done(), { way: new Float32Array(wireWay) }),
      trees: new Float32Array(trees), palms: new Float32Array(palms), lamps: new Float32Array(lamps), pools: new Float32Array(pools), tints: new Float32Array(tints), stops: new Float32Array(stops), heads: new Float32Array(heads), cars: new Float32Array(cars), blades: new Float32Array(blades), sn: t.sn || [], tlamps: new Float32Array(tlamps), fs: t.fs || [], tx: t.tx, tr: t.tr || null };   // (tr: the lanes, for the other cars — traffic.js) (fs: the freeway's signs — tiles.js draws them, data/paint.py)
    out.tris = (out.plain.n + out.road.n + out.marks.n + out.conc.n + out.walls.n + out.wires.n + out.shops.n + out.green.n + out.worn.n) / 3;
    out.ms = now() - t0;
    const transfer = [out.trees.buffer, out.palms.buffer, out.lamps.buffer, out.pools.buffer, out.tints.buffer, out.stops.buffer, out.heads.buffer, out.cars.buffer, out.blades.buffer, out.tlamps.buffer, out.solid.buffer, out.gates.buffer, out.cuts.buffer];
    for (const k of ['plain', 'road', 'marks', 'conc', 'walls', 'wires', 'shops', 'green', 'worn']) for (const a of ['pos', 'nor', 'col', 'uv', 'way']) if (out[k][a]) transfer.push(out[k][a].buffer);
    return { tile: out, transfer };
  }
  return { build, T, CONC };                                                          // (CONC: for whoever has to know a face of concrete by its colour — places/south-bay/checks.mjs)
}
/** the builder as the page's Worker has it: from the function's text alone, nothing of this module round it */
export const builderOfText = () => new Function(`return (${makeBuilder.toString()})()`)();
