/* The years' layers of South Bay (engine/world/layers.js): what stood on the ground on some dates only. The tiles are today's map; his
   first stay was 8–9/2015, and along his walk of those weeks (hotel → Mariposa → Continental → Maple → Nash → the DirecTV tower, or on to
   the FPT office) some of what the map has now was not there. Every row says what was SEEN and when (Street View through his own
   Chrome, 22–23/12/2026: the shop's evidence SEEN-el-segundo-2015.md, stand points named as there; from 2019 on 26/12/2026:
   SEEN-years-2019-2022.md) and what in it is a GUESS. The world is shown in 2015 and from 2019 on: when between the two a thing came
   or went is not known and nowhere said; a change between two looks of 2019–2022 is put at a day between them, and the row says so.
   (The ground before the two towers on Imperial Highway changes in a site of its own: att.js.) */
const Y2015 = { from: '2015', to: '2015' }, LATER = { from: '2019', to: '2022' };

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
    guess: 'that the second one, further back, was not there either, nor the office beside the first (way 1083068149, a bare steel frame in 3/2019): both would have stood in that view',
    off: { b: [[750, -275], [811, -260], [753, -234]], box: [[696, -286, 712, -282, 'r'], [790, -290, 812, -283, 'r']] },
    add: { a: [{ kind: 1, at: [[708.8, -297], [797, -297], [797, -240], [821, -240], [821, -219.5], [708.8, -219.5]] }] } },

  { id: 'field-masts', from: '2015', to: '2022',
    src: 'seen 7/2015 (NS1): tall light masts over the playing field; his own pictures: one by the walk on Nash (IMG_1787, 22/9/2015: 77 m ahead, 24 m aside, 21.8 m high), it and a second one alight on 29/12/2022 (the clip IMG_7310: 26 and 19 m from the car, 22 m high). The two fields: OpenStreetMap ways 295736573 and 295736564, on the map to this day',
    guess: 'the four others: how many there are and where they stand, at the ends and between the two fields',
    add: { sk: [[715.5, -187, 45], [711.4, -129, 315], [792, -198, 90], [792, -106, 270], [877, -196, 135], [877, -108, 225]].map(([x, z, a]) => ({ kind: 23, at: [x, z], facing: a, h: 21, w: 4 })) } },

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

  { id: 'imperial-plaza-site', from: '2019-03-01', to: '2020-05-31',
    src: 'seen 3/2019 (fences along Imperial and Nash), 5/2019 (heaps of earth, a low steel frame between the towers), 10/2019 (the frame sheathed in blue, lifts): the same plaza a building site, no flagpoles; finished by 11/2020. The fences, the frame and the lifts: att.js',
    guess: 'the day it was finished (between 10/2019 and 11/2020: the end of 5/2020 is drawn), and where the heaps of earth lay',
    off: { box: [[770, -866, 815, -822, 'p']] },
    add: { a: [{ kind: 3, at: [[768, -868], [815, -868], [815, -812], [768, -812]] }],
           sk: [{ kind: 24, at: [781, -856], facing: 0, h: 2.6, w: 13 }, { kind: 24, at: [799, -854], facing: 0, h: 2.2, w: 11 }] } },

  { id: 'imperial-hall', from: '2020-06-01', to: '2022',
    src: 'seen 11/2020, 2/2021, 1/2022, 6/2022: the plaza between the towers finished: a white hall behind a row of round trees over a planted bed (att.js); nothing left of its old trees',
    guess: 'the day it was finished (as above); that the ground round the hall is paved',
    off: { box: [[766, -866, 818, -812, 'p']] },
    add: { a: [{ kind: 2, at: [[768.5, -861], [815.5, -861], [815.5, -812], [768.5, -812]] }] } },

  { id: 'nash-office-frame', from: '2019-03-01', to: '2019-08-31',
    src: 'seen 3/2019: on Nash\'s east side by the playing field a building site: a bare steel frame of five floors, red-brown, where the office stands (way 1083068149), and north of it concrete columns with bare reinforcement in dug earth, where the garage stands (way 1083068147); both closed in by 10/2019',
    guess: 'when the frame was closed in (between 3/2019 and 10/2019); the spacing of its columns; where the earth was dug',
    off: { b: [[753, -234], [750, -275]] },
    add: { a: [{ kind: 3, at: [[708.8, -297], [797, -297], [797, -219.5], [708.8, -219.5]] }],
           sk: [{ kind: 29, at: [753.2, -234.4], facing: 0, h: 23.4, w: 83, text: '2300;5;#7a4030' }, { kind: 29, at: [751, -275.4], facing: 0, h: 7.4, w: 78, text: '3500;0;#b5b1a7' }, { kind: 24, at: [722, -288], facing: 0, h: 2.4, w: 11 }] } },

  { id: 'nash-office-fence', from: '2019-03-01', to: '2020-05-31',
    src: 'seen 3/2019 and 10/2019: a bright blue screened fence along Nash\'s east walk before the office and the garage; gone by 2/2021',
    guess: 'when it came down (between 10/2019 and 2/2021)',
    add: { bl: [{ kind: 11, colour: 16, h: 1.9, at: line([707.65, -297], [708.75, -219.5], 3.1) }] } },

  { id: 'mariposa-north', ...LATER,
    src: 'seen 3/2019, 10/2019, 2/2021, 2/2022, all alike, across Mariposa from the hotel: no pines (there in 7/2015) but two big date palms over a clipped hedge, an arched blue sign PARKING over a ramp that goes down, red standpipes',
    guess: 'the arch\'s far post; the hedge\'s depth; that all of it was there from the first day of 2019',
    off: { box: [[1.5, -97, 20.5, -93, 'p']] },
    add: { p: [[9, -98.2, 80], [18.5, -97.2, 72]].map(([x, z, s]) => ({ kind: 1, at: [x, z], a: 1, s })),
           bl: [{ kind: 4, colour: 12, h: 0.7, at: [[4.6, -95.6], [9, -95.6], [13.8, -95.6]] }],
           sk: [{ kind: 30, at: [-1.1, -103.9], facing: -63, h: 7.0, w: 7.0, text: 'PARKING', colour: 4 }, { kind: 2, at: [-1.6, -97.2], facing: 0, h: 0.8, colour: 11 }, { kind: 2, at: [-0.7, -97.0], facing: 0, h: 0.8, colour: 11 }] } },

  { id: 'times-by-hand', from: '2015', to: '2022', hand: 'imperial-row',
    src: 'Street View, read 27/12/2026: the building at 2300 E Imperial Hwy is white, with bands of windows and a round bay of glass; imperial.js builds it (imperial.json `paper`)',
    guess: 'its south side and its ground floor, how deep the round bay goes; that it looked so in 2015 too',
    off: { b: [[1165, -832]] } },
  { id: 'edge-by-hand', from: '2015', to: '2022', hand: 'douglas-831',
    src: 'seen in his own pictures of 29/4/2021: the row of places to eat at 831 N Douglas St and the court in it, built by hand from them (edge.js); the map\'s two blocks (ways 424945810, 424945774) with what hung on them, the board of names and the hedge of the tiles make way for them; so does the row of stalls before the main row, whose lines and cars his picture shows elsewhere',
    guess: 'that all of it stood so in 2015 too; what cars stood there, but for the third stall\'s',
    off: { b: [[1055, -530], [1020, -487]], box: [[1048, -502, 1069.5, -474, 'bl'], [1060, -496, 1064, -492.5, 'sk'], [1034.5, -546.6, 1041, -544.8, 'sl'], [1036.5, -546, 1039, -506, 'p']] },
    add: { p: [[-534.35, 4, 0], [-529.2, 9, 180], [-524.1, 2, 0], [-518.95, 7, 0], [-513.9, 0, 180]].map(([z, s, a]) => ({ kind: 5, at: [1037.65, z], a, s })) } },

  { id: 'maple-no-palms', from: '2015', to: '2022',
    src: 'seen in his picture of 29/4/2021, which looks south over the court and across Maple Ave, Street View 8/2025 along it: small round trees by the walks on both its sides, no palm (those on the row\'s side: edge.js)',
    guess: 'that it was so in the other years; where across the street the trees stand',
    off: { box: [[1000, -472.7, 1067, -471.5, 'p'], [1000, -454.6, 1067, -453.5, 'p']] },
    add: { p: [[1041.5, -453.2, 22], [1051.0, -453.0, 24], [1060.6, -453.1, 21], [1031.4, -453.2, 23], [1012.6, -453.3, 22]].map(([x, z, s]) => ({ kind: 0, at: [x, z], a: 1, s })) } },

  { id: 'spencer-pines', from: '2019', to: '2021-12-31',
    src: 'seen 3/2019 and 2/2021: two tall pines behind the brick wall on Spencer\'s south side, by the walk gate; gone by 7/2022',
    guess: 'when they were felled (between 2/2021 and 7/2022); their height, 15 m',
    add: { p: [[3186.2, 8629.4], [3191.6, 8629.6]].map(([x, z]) => ({ kind: 0, at: [x, z], a: 6, s: 150 })) } },

  { id: 'anza-spencer-boards', from: '2019', to: '2020-02-29',
    src: 'seen 3/2019: the boarded panels of the flats at the south-east corner of Anza and Spencer pale blue-grey; the same panels dark grey in 12/2020, 1/2021 and 7/2022',
    guess: 'when they were painted (between 3/2019 and 12/2020)',
    set: { on: [[3029, 8629, 3111, 8784, '#585c61', '#a9b6c1']] } },

  { id: 'emerald-screened-fence', from: '2019', to: '2020-02-29',
    src: 'seen 3/2019: along Emerald\'s north walk before the arts school a chain-link fence with dark green screening, big dense shrubs at its west end; gone by 12/2020, the brick wall open to the street',
    guess: 'when it was taken down (between 3/2019 and 12/2020)',
    add: { bl: [{ kind: 11, colour: 12, h: 1.9, at: line([3328.2, 9005.4], [3342.0, 9005.4], 2.8) }], p: [[3331.5, 9003.9], [3334.6, 9003.7]].map(([x, z]) => ({ kind: 0, at: [x, z], a: 1, s: 34 })) } },

  { id: 'amie-20721-white', from: '2019', to: '2020-06-30',
    src: 'seen 3/2019: the first block on Amie\'s west side (no. 20721) all cream-white, the year he lived across from it; tan by 2/2021',
    guess: 'when it was painted (between 3/2019 and 2/2021)',
    set: { b: [{ at: [4187, 8987], walls: '#f1ece0' }] } },

  { id: 'hawthorne-crossings', from: '2019', to: '2021-06-30',
    src: 'seen 3/2019, 5/2019, 1/2021, 2/2021: the crossings of Hawthorne at Spencer, Del Amo and 190th are two lines, with no bars between them; bars by 1/2022 (190th) and 7/2022 (the other two)',
    guess: 'when they were painted anew (between 2/2021 and 1/2022); that all four of Spencer\'s and all three of Del Amo\'s were alike',
    off: { box: [[3786, 8603, 3833, 8627, 'bars'], [3787, 8199, 3836, 8236, 'bars'], [3800, 7136, 3860, 7173, 'bars']] } },
];

/** a fence's line cut in panels of about m metres (a chain-link panel, a post at each end) */
function line(a, b, m) { const n = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / m)); return Array.from({ length: n + 1 }, (_, k) => [a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n]); }
