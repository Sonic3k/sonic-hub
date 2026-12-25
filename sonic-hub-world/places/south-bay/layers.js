/* The years' layers of South Bay (engine/world/layers.js): what stood on the ground on some dates only. The tiles are today's map; his
   first stay was 8–9/2015, and along his walk of those weeks (hotel → Mariposa → Continental → Maple → Nash → the DirecTV tower, or on to
   the FPT office) some of what the map has now was not there. Every row says what was SEEN and when (Street View through his own
   Chrome, 22–23/12/2026: the shop's evidence SEEN-el-segundo-2015.md, stand points named as there) and what in it is a GUESS. The
   world is shown in 2015 and from 2019 on: when between the two a thing came or went is not known and nowhere said. */
const Y2015 = { from: '2015', to: '2015' };

export const LAYERS = [
  { id: 'directv-letters', ...Y2015,
    src: 'seen 7/2015 from the I-105 (I1): white letters DIRECTV along the top of the north face of the blue-green glass tower; not in the same frame in 10/2019. His own words: "năm 2015 còn là DirecTV", "nay là AT&T". The tower: OpenStreetMap way 233388089, its north face z −857.4, x 960…1027, 53.9 m high',
    guess: 'the letters\' height (3.6 m) and where along the face they stand; plain letters, not the company\'s own',
    add: { sk: [{ kind: 14, at: [993.5, -857.45], facing: 270, h: 50.2, w: 3.6, text: 'DIRECTV', colour: 3 }] } },

  { id: 'mariposa-north-site', ...Y2015,
    src: 'seen 7/2015 (M0): on Mariposa\'s north side, across from the hotel, west of the three pines, a building site behind chain link with green screening, a dirt mound in it; shops there in later pictures',
    guess: 'that it was still so in 8–9/2015; how large it was and where in the centre\'s car park: drawn between the burger place and the drive, 12 by 16 m; how high the mound',
    add: { a: [{ kind: 3, at: [[-19.6, -111], [-7.4, -111], [-7.4, -94.9], [-19.6, -94.9]] }],
           bl: [{ kind: 11, colour: 12, h: 1.9, at: [[-19.6, -94.9], [-16.5, -94.9], [-13.5, -94.9], [-10.4, -94.9], [-7.4, -94.9], [-7.4, -98.1], [-7.4, -101.3], [-7.4, -104.5], [-7.4, -107.8], [-7.4, -111], [-10.4, -111], [-13.5, -111], [-16.5, -111], [-19.6, -111], [-19.6, -107.8], [-19.6, -104.5], [-19.6, -101.3], [-19.6, -98.1], [-19.6, -94.9]] }],
           sk: [{ kind: 24, at: [-13.6, -104.6], facing: 0, h: 2.6, w: 9 }] } },

  { id: 'nash-east-field', ...Y2015,
    src: 'seen 7/2015 (NS1, MN): along Nash\'s east walk a lawn with a large broadleaf tree and a clipped hedge, a playing field with tall light masts behind it; no building between the station and the five-storey hotel at Maple. On today\'s map a car park structure (way 1083068147) and an office of five storeys (1083068148) stand there',
    guess: 'that the second one, further back, was not there either: it would have stood in that view',
    off: { b: [[750, -275], [811, -260]], box: [[696, -286, 712, -282, 'r'], [790, -290, 812, -283, 'r']] },
    add: { a: [{ kind: 1, at: [[708.8, -297], [797, -297], [797, -240], [821, -240], [821, -219.5], [708.8, -219.5]] }] } },

  { id: 'field-masts', from: '2015', to: '2022',
    src: 'seen 7/2015 (NS1): tall light masts over the playing field. The two fields: OpenStreetMap ways 295736573 and 295736564, on the map to this day',
    guess: 'how many masts, where they stand and how high: six, at the ends and between the two fields, 21 m; and that they are there in the later years too',
    add: { sk: [[712.5, -196, 45], [712.5, -108, 315], [792, -198, 90], [792, -106, 270], [877, -196, 135], [877, -108, 225]].map(([x, z, a]) => ({ kind: 23, at: [x, z], facing: a, h: 21, w: 4 })) } },

  { id: 'maple-vacant-lot', ...Y2015,
    src: 'seen 1/2015 (P6): on Maple\'s south side, from Campus Square West toward Nash, a vacant lot of dry grass behind chain link, then the five-storey hotel at the corner. The hotel of six storeys that stands on it now (OpenStreetMap way 1058433610) came later',
    guess: 'that it was still so in 8–9/2015; how far south the lot ran',
    off: { b: [[790, -420]], box: [[795, -404, 815, -375.5, 'r']] },
    add: { a: [{ kind: 10, at: [[757.6, -438.2], [824.2, -438.6], [824.2, -377.5], [757.6, -377.5]] }],
           bl: [{ kind: 1, h: 1.8, at: line([759.6, -437.9], [823.9, -438.3], 3.2) }, { kind: 1, h: 1.8, at: line([823.9, -438.3], [823.9, -378], 3.2) }] } },

  { id: 'maple-building-site', ...Y2015,
    src: 'seen 11/2015 (P1): on Maple\'s south side, x 320–420, a building site behind temporary chain-link panels: a dirt mound, a grey tilt-up building going up. On the map 2030 E Maple Ave stands there (way 424945958), drawn as it is now',
    guess: 'that the site was open in 8–9/2015, two months before; where the mound lay; how far the building had come (drawn whole)',
    off: { box: [[298, -423, 440, -300, 'r'], [298, -433, 440, -300, 'sl']] },
    add: { a: [{ kind: 3, at: [[298, -433.8], [432, -433.8], [432, -300], [374.5, -300], [374.5, -415.5], [298, -415.5]] }],
           bl: [{ kind: 1, h: 1.9, at: line([298.2, -433.6], [432, -433.7], 3.0) }],
           sk: [{ kind: 24, at: [398, -408], facing: 0, h: 2.8, w: 15 }, { kind: 24, at: [414, -396], facing: 0, h: 1.7, w: 9 }] } },

  { id: 'imperial-plaza', ...Y2015,
    src: 'seen 7/2015 from the I-105 (I2): between the two bronze-glass towers south of Imperial Hwy a plaza with three flagpoles, their flags up, and round trees; a building site in 10/2019',
    guess: 'where in the plaza the poles and the trees stand, the poles\' height; the flags are plain cloths of one colour, no emblem',
    off: { box: [[770, -866, 815, -822, 'p']] },
    add: { sk: [[786, 4], [792.5, 11], [799, 3]].map(([x, c]) => ({ kind: 22, at: [x, -861], facing: 20, h: 13, w: 2.6, colour: c })),
           p: [[778, -856, 26], [806, -856, 25], [778, -844, 24], [806, -844, 27], [778, -832, 26], [806, -832, 24]].map(([x, z, s]) => ({ kind: 0, at: [x, z], a: 1, s })) } },

  { id: 'imperial-plaza-site', from: '2019-08', to: '2020-02',
    src: 'seen 10/2019 from the I-105 (I2): the same plaza a building site: bare earth, a low frame behind blue screening, no flagpoles',
    guess: 'from when to when it was one (only that month was seen: half a year is drawn), and how much of the plaza the fence took in',
    off: { box: [[770, -866, 815, -822, 'p']] },
    add: { a: [{ kind: 3, at: [[772, -861], [813, -861], [813, -824], [772, -824]] }],
           bl: [{ kind: 11, colour: 14, h: 2.4, at: [...line([772, -861], [813, -861], 3), ...line([813, -861], [813, -824], 3).slice(1), ...line([813, -824], [772, -824], 3).slice(1), ...line([772, -824], [772, -861], 3).slice(1)] }],
           sk: [{ kind: 24, at: [800, -838], facing: 0, h: 1.9, w: 10 }] } },
];

/** a fence's line cut in panels of about m metres (a chain-link panel, a post at each end) */
function line(a, b, m) { const n = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / m)); return Array.from({ length: n + 1 }, (_, k) => [a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n]); }
