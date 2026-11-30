/* The dining room itself: floor, walls, the glass front, the wall of old planks with the name on it, the long red
   bench, the counter and what is behind it, the kitchen's pass, the lamps. Numbers: plan.js (which says what each rests on). */
import * as THREE from 'three';
import { M } from '../../engine/tex.js';
import { makeWall, windowFrame } from '../../engine/walls.js';
import { bowl, jar, papers } from '../../engine/furn.js';
import { X, BARN, LETTERS } from './mat.js';
import * as P from './plan.js';

const { ROOM, FRONT, DOOR, BENCH, SIGN, COUNTER, PASS, KITCHEN_DOOR, TOILETS, BOARDS, PENDANTS } = P;
const W = ROOM.w, D = ROOM.d, H = ROOM.h;

/* the menu over the back counter: the dishes' names as the shop publishes them (plain words; whether boards hang there is a guess) */
const MENU = [
  ['PHỞ', ['Phở đặc biệt', 'Phở tái filet mignon', 'Phở tái ribeye', 'Phở gà', 'Phở tôm', 'Phở không thịt', '', '#BÚN · MÌ TỎI', 'Bún thịt nướng · Bún gà nướng', 'Bún chả giò · Mì tỏi bò lúc lắc']],
  ['MÓN ĂN HUẾ', ['Bún bò Huế', 'Cơm hến · Bún hến', 'Bánh bèo chén', 'Bánh lọc lá · Bánh nậm', 'Cơm âm phủ', 'Mì Quảng', 'Bánh khoái', 'Nem lụi Huế Ơi', 'Bánh ướt thịt nướng']],
  ['CƠM ĐĨA', ['Cơm bò lúc lắc', 'Cơm sườn bò', 'Cơm đặc biệt · Cơm gà', '', '#BÁNH MÌ', 'Bánh mì Huế Ơi · thịt nguội', '', '#THỨC UỐNG', 'Cà phê sữa đá · Trà Thái', 'Đá chanh · Soda chanh']],
];

export function buildRoom(b, ctx) {
  const wall = makeWall(H), paint = X.wall(), dark = X.wallDark(), black = X.black(), steel = X.steel(), bronze = X.bronze();

  /* ── floor and ceiling ── */
  b.box(X.floor(), -0.2, -0.12, -TOILETS.deep - 0.2, W + 0.1, 0, D + 0.15, { uv: [2, 2], uvw: true });
  b.box(X.ceiling(), -0.2, H, -0.15, W + 0.1, H + 0.12, D + 0.15);

  /* ── walls ── */
  wall(b, 'z', -0.2, 0, -0.15, D + 0.15, [], M.concrete('#cfc5b2', 6, 0.4), paint);                          // west: the building's end wall
  wall(b, 'z', W, W + 0.1, -TOILETS.deep - 0.15, D + 0.15, [], dark, dark);                                    // east: the party wall behind the planks
  wall(b, 'x', -0.15, 0, -0.2, W + 0.1, [{ a: PASS.x0, b: PASS.x1, y0: PASS.y0, y1: PASS.y1 }, { a: KITCHEN_DOOR.x0, b: KITCHEN_DOOR.x1, y1: KITCHEN_DOOR.h }, { a: TOILETS.x0, b: TOILETS.x1, y1: TOILETS.h }], M.whiteTile(), paint);
  b.box(dark, 0, 0, 0, PASS.x0 - 0.25, H, 0.012, { uv: [1, H], uvw: true, cast: false });                      // behind the counter the wall is dark

  /* the planks: one skin over the whole east wall, its rows laid so that a joint lies on the bench's cap */
  b.quad(X.barn(), '-x', W - 0.012, H / 2, D / 2, D, H, { uvr: [D / BARN.w, H / BARN.h, 0, -BENCH.cap / BARN.h] });
  b.box(X.black(), W - 0.03, 0, 0, W - 0.012, 0.09, D, { cast: false });                                       // a dark skirting under them

  /* the name, in plain letters stood a finger off the planks (no trade mark is drawn) */
  b.quad(X.letters(SIGN.text), '-x', W - 0.028, SIGN.y0 + SIGN.letter / 2, SIGN.z, SIGN.width, SIGN.letter / LETTERS.cap, { cast: false });

  /* ── the south front [sv]: a stretch of wall behind the corner pier, five fixed lights and one glass door ── */
  const zf = D, zo = D + 0.15, zg = D + 0.06, t = FRONT.mull, dd = FRONT.deep;
  b.box(paint, -0.2, 0, zf, FRONT.x0, H, zo, { uv: [1, H], uvw: true });
  b.box(paint, FRONT.x0, FRONT.head, zf, W + 0.1, H, zo, { uv: [1, H], uvw: true });                           // the bulkhead over the glass
  for (const [x0, x1] of FRONT.lights) {
    const a = x0 - t, c = x1 + t;
    b.box(bronze, a, 0, zf + 0.02, c, FRONT.sill, zo - 0.02);                                                    // the low kerb the frame stands on
    windowFrame(b, 'x', a, c, FRONT.sill, FRONT.head, zg, { mat: bronze, t, d: dd, mull: 0, trans: FRONT.transom });
    b.box(bronze, a, FRONT.rail - 0.05, zg - dd / 2, c, FRONT.rail + 0.05, zg + dd / 2);
  }
  /* the menus taped inside the light west of the door [sv]: sheets of paper, their backs to the room */
  {
    const [x0, x1] = FRONT.lights[FRONT.menus], m = (x0 + x1) / 2, paper = M.plain('#f1ede2', 0.8);
    for (const [dx, y, w, h] of [[-0.3, 1.32, 0.22, 0.28], [0.0, 1.36, 0.22, 0.28], [0.3, 1.3, 0.22, 0.28], [-0.14, 1.7, 0.22, 0.28]]) b.box(paper, m + dx - w / 2, y - h / 2, zg - 0.009, m + dx + w / 2, y + h / 2, zg - 0.005, { cast: false });
  }
  /* the door: one leaf of glass in a bronze frame, hung on its west jamb; a light over the transom with OPEN in red
     neon and the suite's number [sv]; a pull on the leaf's east stile, inside and out */
  {
    const x0 = DOOR.x0, x1 = DOOR.x1, st = 0.085, zt = FRONT.transom;
    for (const x of [x0 - t, x1]) b.box(bronze, x, 0, zg - dd / 2, x + t, FRONT.head, zg + dd / 2);
    b.box(bronze, x0, zt - t / 2, zg - dd / 2, x1, zt + t / 2, zg + dd / 2); b.box(bronze, x0, FRONT.head - t, zg - dd / 2, x1, FRONT.head, zg + dd / 2);
    b.box(M.glass(), x0, zt + t / 2, zg - 0.004, x1, FRONT.head - t, zg + 0.004, { cast: false });
    b.quad(X.neon('OPEN'), '+z', (x0 + x1) / 2 + 0.08, (zt + FRONT.head) / 2, zg - 0.03, 0.44, 0.165, { cast: false });            // it reads from the lot: from inside, backwards
    b.quad(X.word('101', '#f2efe8', null, 128, 64, 44), '+z', x0 + 0.13, (zt + FRONT.head) / 2, zg + 0.006, 0.14, 0.07, { cast: false });
    const a = x0 + 0.004, c = x1 - 0.004, y1 = zt - t / 2 - 0.004;
    b.box(bronze, a, 0.012, zg - 0.022, a + st, y1, zg + 0.022); b.box(bronze, c - st, 0.012, zg - 0.022, c, y1, zg + 0.022);
    b.box(bronze, a, 0.012, zg - 0.022, c, 0.26, zg + 0.022); b.box(bronze, a, y1 - st, zg - 0.022, c, y1, zg + 0.022);
    b.box(M.glass(), a + st, 0.26, zg - 0.004, c - st, y1 - st, zg + 0.004, { cast: false });
    const hx = c - st / 2;
    for (const dz of [-0.06, 0.06]) { b.bar(steel, hx, 0.85, zg + dz, hx, 1.35, zg + dz, 0.022, { round: true }); for (const y of [0.9, 1.3]) b.bar(steel, hx, y, zg, hx, y, zg + dz, 0.012, { round: true }); }
    b.box(bronze, a + 0.02, y1 - 0.06, zg - 0.08, a + 0.32, y1 - 0.02, zg - 0.022, { cast: false });               // the closer at its head
    b.box(M.plain('#2b2a28', 0.95), x0 - 0.15, 0, zf - 1.25, x1 + 0.15, 0.012, zf - 0.05, { cast: false });         // the mat inside the door
    /* the stand inside the door: a black post and a board with plain words on it [sv] */
    const sx = x1 + 0.55, sz = zf - 0.75;
    b.box(black, sx - 0.17, 0, sz - 0.12, sx + 0.17, 0.02, sz + 0.12); b.bar(black, sx, 0.02, sz, sx, 1.12, sz, 0.018, { round: true, seg: 8 });
    b.box(black, sx - 0.17, 1.12, sz - 0.01, sx + 0.17, 1.58, sz + 0.01); b.quad(X.word('PLEASE WAIT|TO BE|SEATED', '#f2efe8', '#151516', 256, 340, 40), '+z', sx, 1.35, sz + 0.0105, 0.31, 0.42, { cast: false });
    b.solid(sx - 0.17, 0, sz - 0.12, sx + 0.17, 1.4, sz + 0.12);
  }
  b.solid(-0.2, 0, zf, W + 0.1, H, zo);                                                                         // the glass holds the walker in (the door is the way out)

  /* ── the long red bench along the planks ── */
  {
    const x1 = W - 0.012, xs = W - BENCH.depth, red = X.red(), z0 = BENCH.z0, z1 = BENCH.z1;
    b.box(black, xs + 0.06, 0, z0, x1, 0.12, z1);                                                              // the plinth, set back
    b.box(black, xs + 0.02, 0.12, z0, x1, BENCH.seat - 0.09, z1);
    b.box(black, x1 - 0.11, BENCH.seat - 0.09, z0, x1, BENCH.backFoot, z1);                                    // the dark gap under the back cushions
    b.box(black, x1 - BENCH.capDeep, BENCH.backTop, z0, x1, BENCH.cap, z1);                                    // the black ledge the planks begin on
    for (let z = z1; z > z0 + 0.01; z -= BENCH.cushion) {
      const a = Math.max(z0, z - BENCH.cushion) + 0.004, c = z - 0.004;
      b.box(red, xs, BENCH.seat - 0.09, a, xs + BENCH.seatDeep, BENCH.seat, c);                                // a seat cushion
      b.box(red, x1 - 0.115, BENCH.backFoot, a, x1 - 0.005, BENCH.backTop, c);                                 // a back cushion
      b.cyl(red, xs + 0.035, BENCH.seat - 0.07, a, 0.035, c - a, { rx: 90, seg: 8 });                          // the seat's rolled front edge
    }
    b.box(M.wood('#3a2a20', 0.35), xs - 0.02, 0, z0 - 0.04, x1, BENCH.cap + 0.01, z0, { grain: 'y', uv: [1, 1] });   // the end panel
    b.solid(xs, 0, z0 - 0.04, x1, BENCH.cap, z1);
  }

  /* ── the north end: the counter, the back counter and its machines, the menu, the pass, the kitchen's door, the way to the toilets ── */
  {
    const C = COUNTER, top = X.drift();
    b.box(black, C.x0, 0.1, C.z0 + 0.03, C.x1, C.h - 0.04, C.z1 - 0.03); b.box(X.blackMatt(), C.x0 + 0.04, 0, C.z0 + 0.07, C.x1 - 0.04, 0.1, C.z1 - 0.07);
    b.box(top, C.x0 - 0.03, C.h - 0.04, C.z0 - 0.02, C.x1 + 0.03, C.h, C.z1 + 0.05, { uv: [1, 1], grain: 'x' });
    b.solid(C.x0 - 0.03, 0, 0, C.x1 + 0.03, C.h, C.z1 + 0.05);                                                 // nobody walks behind the counter
    // the till: a screen on a stand, a reader; a jar for tips; menus to take away
    b.box(black, 2.86, C.h, C.z0 + 0.2, 3.06, C.h + 0.012, C.z0 + 0.4); b.bar(black, 2.96, C.h, C.z0 + 0.3, 2.96, C.h + 0.2, C.z0 + 0.34, 0.03);
    b.rbox(black, 2.96, C.h + 0.26, C.z0 + 0.37, 0.34, 0.24, 0.018, 0, { rx: -18 });
    b.rbox(ctx.lampMat('#b9cdea', 0.55, 0.28, 0.3), 2.96, C.h + 0.26, C.z0 + 0.359, 0.31, 0.21, 0.004, 0, { rx: -18, cast: false });   // the screen faces the till's own side
    b.box(black, 2.52, C.h, C.z1 - 0.2, 2.6, C.h + 0.035, C.z1 - 0.06);
    jar(b, '#d7e2de', 3.45, C.h, C.z1 - 0.18, 0.05, 0.12, '#bfc3c4');
    papers(b, 1.0, C.h, C.z1 - 0.34, 0.22, 0.3, 0.02, 4, ['#f3efe4', '#f6f2ea', '#efe7d8']);
    // the back counter along the wall: steel top; two tea urns, the machine that seals the cups, cups in stacks, a blender
    const B = C.back;
    b.box(black, 0.3, 0.1, 0.02, C.x1, B.h - 0.03, B.z1); b.box(steel, 0.28, B.h - 0.03, 0.012, C.x1 + 0.02, B.h, B.z1 + 0.02);
    for (const x of [0.7, 1.08]) { b.cyl(steel, x, B.h, 0.3, 0.14, 0.4, { seg: 16 }); b.cyl(black, x, B.h + 0.4, 0.3, 0.145, 0.03, { seg: 16 }); b.cyl(black, x, B.h + 0.43, 0.3, 0.03, 0.03, { seg: 8 }); b.box(black, x - 0.02, B.h + 0.06, 0.44, x + 0.02, B.h + 0.1, 0.5); }
    b.box(M.plain('#e4e4e0', 0.4), 1.5, B.h, 0.12, 1.8, B.h + 0.46, 0.5); b.box(black, 1.52, B.h + 0.2, 0.5, 1.78, B.h + 0.3, 0.52); b.box(M.plain('#b3272b', 0.4), 1.5, B.h + 0.46, 0.12, 1.8, B.h + 0.5, 0.5);
    for (const [x, n] of [[2.1, 0.3], [2.22, 0.24], [2.34, 0.33]]) b.cyl(M.plain('#eef0ee', 0.35), x, B.h, 0.22, 0.044, n, { r2: 0.05, seg: 10 });
    b.box(black, 2.7, B.h, 0.2, 2.9, B.h + 0.16, 0.42); b.cyl(M.glass('#dfe9ea', 0.35), 2.8, B.h + 0.16, 0.31, 0.07, 0.24, { r2: 0.085, seg: 12, cast: false }); b.cyl(black, 2.8, B.h + 0.4, 0.31, 0.088, 0.025, { seg: 12 });
    b.box(steel, 3.2, B.h, 0.1, 3.75, B.h + 0.3, 0.5);                                                         // a hot-water boiler
    // the menu boards
    const bw = (BOARDS.x1 - BOARDS.x0 - 0.15) / 3;
    MENU.forEach(([head, lines], i) => { const x = BOARDS.x0 + i * (bw + 0.075); b.box(black, x - 0.015, BOARDS.y0 - 0.015, 0.012, x + bw + 0.015, BOARDS.y1 + 0.015, 0.03); b.quad(X.board(i, head, lines), '+z', x + bw / 2, (BOARDS.y0 + BOARDS.y1) / 2, 0.032, bw, BOARDS.y1 - BOARDS.y0, { cast: false }); });

    // the pass: a steel shelf through the wall, a rail for the tickets, two lamps to keep the bowls warm; two bowls waiting
    b.box(steel, PASS.x0 - 0.04, PASS.y0 - 0.03, -0.42, PASS.x1 + 0.04, PASS.y0, 0.2);
    b.box(steel, PASS.x0, PASS.y1 - 0.03, -0.16, PASS.x1, PASS.y1, 0.01); b.box(steel, PASS.x0 + 0.1, PASS.y1 - 0.09, 0.0, PASS.x1 - 0.1, PASS.y1 - 0.07, 0.02);
    for (const x of [PASS.x0 + 0.45, PASS.x1 - 0.45]) { b.cyl(steel, x, PASS.y1 - 0.2, -0.08, 0.09, 0.11, { r2: 0.03, seg: 12, open: true }); b.geo(ctx.lampMat('#ffb36a', 2.2, 0.9, 0.9), new THREE.CircleGeometry(0.08, 12).rotateX(Math.PI / 2).translate(x, PASS.y1 - 0.195, -0.08), { cast: false }); }
    const white = M.plain('#eeeadf', 0.3);
    for (const [x, s] of [[PASS.x0 + 0.45, 3], [PASS.x1 - 0.5, 8]]) bowl(b, white, x, PASS.y0, 0.02, 0.118, 0.088, { fill: { mat: X.pho(s), level: 0.84 }, seg: 20 });
    // the kitchen beyond it: white tile, a steel table under the pass, a range with two stock pots under a hood, a tube of light
    const kx0 = PASS.x0 - 0.5, kx1 = KITCHEN_DOOR.x1 + 0.05, kz = -2.6, tile = M.whiteTile();
    b.box(tile, kx0, 0, kz - 0.1, kx1, 2.7, kz, { uv: [1, 1], uvw: true }); b.box(tile, kx0 - 0.1, 0, kz, kx0, 2.7, -0.15, { uv: [1, 1], uvw: true }); b.box(tile, kx1, 0, kz, kx1 + 0.1, 2.7, -0.15, { uv: [1, 1], uvw: true });
    b.box(M.plain('#d9d9d4', 0.9), kx0, 2.7, kz, kx1, 2.8, -0.15);
    b.box(steel, PASS.x0 - 0.2, 0.86, -0.85, PASS.x1 + 0.2, 0.9, -0.42); for (const x of [PASS.x0 - 0.16, PASS.x1 + 0.12]) for (const z of [-0.82, -0.48]) b.box(steel, x, 0, z, x + 0.04, 0.86, z + 0.04);
    b.box(X.steelDull(), PASS.x0, 0, kz + 0.02, PASS.x1 + 0.1, 0.62, kz + 0.72); b.box(steel, PASS.x0 - 0.1, 1.95, kz + 0.02, PASS.x1 + 0.2, 2.4, kz + 0.95);
    for (const x of [PASS.x0 + 0.4, PASS.x0 + 1.15]) { b.cyl(steel, x, 0.62, kz + 0.38, 0.24, 0.5, { seg: 16 }); b.cyl(X.steelDull(), x, 1.12, kz + 0.38, 0.245, 0.02, { seg: 16 }); }
    b.box(ctx.lampMat('#f3f7ff', 2.2, 0.95, 1.1), PASS.x0 + 0.2, 2.64, -1.5, PASS.x1 - 0.2, 2.7, -1.35, { cast: false });

    // the kitchen's door: a grey leaf with a round light in it and a kick plate, shut
    const K = KITCHEN_DOOR, leaf = M.plain('#8f9493', 0.6);
    b.box(leaf, K.x0 + 0.02, 0.01, -0.1, K.x1 - 0.02, K.h - 0.02, -0.06); b.box(steel, K.x0 + 0.02, 0.01, -0.058, K.x1 - 0.02, 0.3, -0.054, { cast: false });
    b.cyl(M.plain('#20262a', 0.2), (K.x0 + K.x1) / 2, 1.5, -0.056, 0.13, 0.004, { rx: 90, seg: 18, cast: false }); b.box(steel, K.x1 - 0.2, 1.0, -0.058, K.x1 - 0.08, 1.24, -0.05, { cast: false });
    b.box(bronze, K.x0 - 0.04, 0, -0.16, K.x0, K.h + 0.04, 0.01); b.box(bronze, K.x1, 0, -0.16, K.x1 + 0.04, K.h + 0.04, 0.01); b.box(bronze, K.x0 - 0.04, K.h, -0.16, K.x1 + 0.04, K.h + 0.04, 0.01);
    b.solid(K.x0, 0, -0.15, K.x1, K.h, 0);

    // the way to the toilets: a short passage, a door at its end with a plain plate
    const T = TOILETS;
    b.box(paint, T.x0 - 0.1, 0, -T.deep, T.x0, 2.5, -0.15, { uv: [1, 2.5], uvw: true }); b.box(paint, T.x0 - 0.1, 0, -T.deep - 0.1, W, 2.5, -T.deep, { uv: [1, 2.5], uvw: true });
    b.box(M.plain('#d9d9d4', 0.9), T.x0 - 0.1, 2.5, -T.deep - 0.1, W + 0.1, 2.6, -0.15);
    b.box(M.plain('#4b423d', 0.6), T.x0 + 0.12, 0.01, -T.deep + 0.0, T.x0 + 1.0, 2.05, -T.deep + 0.04); b.box(steel, T.x0 + 0.86, 1.0, -T.deep + 0.04, T.x0 + 0.96, 1.03, -T.deep + 0.1, { cast: false });
    b.quad(X.word('RESTROOM', '#f2efe8', '#2a2a2c'), '+z', T.x0 + 0.56, 1.62, -T.deep + 0.046, 0.3, 0.075, { cast: false });
    b.box(ctx.lampMat('#fff1dc', 1.6, 0.95, 0.5), T.x0 + 0.4, 2.47, -1.9, T.x0 + 0.75, 2.5, -1.55, { cast: false });
    b.solid(T.x0, 0, -0.3, T.x1, T.h, -0.15);                                                                  // (the passage is seen, not walked)
  }

  /* ── lamps (a guess, see plan.js): small black shades hung over the tables of the east row and over the counter; a
     track of spots washing the planks; a few lights let into the ceiling ── */
  const glow = ctx.lampMat('#ffd9a0', 2.6, 0.7, 0.25), spot = ctx.lampMat('#fff0d6', 2.0, 0.95, 0.2);
  for (const [x, z] of [...PENDANTS.east, ...PENDANTS.counter]) {
    b.bar(black, x, PENDANTS.y + 0.2, z, x, H, z, 0.008, { round: true, seg: 5, cast: false });
    b.cyl(black, x, PENDANTS.y, z, 0.17, 0.2, { r2: 0.045, seg: 16, open: true });
    b.geo(X.blackMatt(), new THREE.CylinderGeometry(0.043, 0.165, 0.196, 16, 1, true).scale(-1, 1, 1).translate(x, PENDANTS.y + 0.1, z), { cast: false });   // its inside
    b.geo(glow, new THREE.CircleGeometry(0.15, 16).rotateX(Math.PI / 2).translate(x, PENDANTS.y + 0.012, z), { cast: false });
    b.sphere(glow, x, PENDANTS.y + 0.05, z, 0.035, { seg: 8, cast: false });
  }
  const tx = W - 1.25;
  b.box(black, tx - 0.02, H - 0.035, 1.2, tx + 0.02, H, D - 0.6, { cast: false });
  for (let z = 1.9; z < D - 0.8; z += 1.45) { b.cyl(black, tx, H - 0.19, z, 0.04, 0.13, { rz: -28, seg: 10, cast: false }); b.geo(spot, new THREE.CircleGeometry(0.034, 10).rotateY(Math.PI / 2).rotateZ(-62 * Math.PI / 180).translate(tx + 0.062, H - 0.185, z), { cast: false }); }
  for (const x of [1.4, 3.8, 6.2]) for (const z of [3.0, 5.2, 7.4, 9.6]) b.geo(spot, new THREE.CircleGeometry(0.075, 14).rotateX(Math.PI / 2).translate(x, H - 0.004, z), { cast: false });

  /* ── the bright dots ── */
  ctx.hot.push({ id: 'ra-ngoai', pos: [DOOR.x, 1.2, D - 0.08], r: 0.5 });
  ctx.hot.push({ id: 'tuong-go', pos: [W - 0.08, SIGN.y0 - 0.22, SIGN.z], r: 0.3 });
  ctx.hot.push({ id: 'bang-ghe', pos: [W - BENCH.depth + 0.2, BENCH.seat + 0.12, D - 2.02], r: 0.22 });
  ctx.hot.push({ id: 'cua-kinh', pos: [(FRONT.lights[3][0] + FRONT.lights[3][1]) / 2, 1.35, D - 0.02], r: 0.28 });
  ctx.hot.push({ id: 'quay', pos: [2.2, COUNTER.h + 0.16, COUNTER.z1 - 0.1], r: 0.25 });
  ctx.hot.push({ id: 'thuc-don', pos: [2.2, (BOARDS.y0 + BOARDS.y1) / 2, 0.1], r: 0.3 });
  ctx.hot.push({ id: 'bep', pos: [(PASS.x0 + PASS.x1) / 2, PASS.y0 + 0.24, 0.18], r: 0.25 });
}
