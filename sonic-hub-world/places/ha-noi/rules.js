/* What Hà Nội's houses are put together from, by the kind the footprints were sorted into (data/city/lots.py): the kit's parts
   by name (data/city/make/mods.py says what each is after), how often each. A street of its own habits has a row in rows.js.

   A kind: its styles (`low`: those of a house of one or two storeys, `high`: of five and more), how high its ground floor, a floor and its head
   are, how wide a bay; `around`: it stands free and has a face on every side; `row`: what rows.js says of a street holds for it
   (a temple, a school, a block of flats on the same street stay what they are); `most`: no house of the kind is higher to its eaves, whatever was measured.
   A style: `up` the upper floors (one part all the way up, or now and then two by turns: `mix`; `each`: every bay for itself), `first`, `last` what the first and the last of them have now and then (`same`: like the others), `back` the
   sides that no street sees (of a block of flats its short ends), `shops` on a street, `doors` on an alley, `top` what it ends in, `top1` the same over a single storey. */
import { ROWS } from './rows.js';
const P = (...h) => h.map(c => { const l = [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16) / 255).map(v => (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)); return l.map(v => Math.round(Math.sqrt(v) * 255)); });   // (colours are written as the square root of the light they give back)
export const RULES = {
  // what the trees of a street stand in, where it was seen (Street View, 4 and 6/2017, laid out flat): a shape of the street's kit, and how far from the trunk it reaches (metres)
  pits: { 'Phố Kim Mã': ['pitr', 0.8, 0, { to: 2014, as: 'pitk' }], 'Phố Vạn Bảo': ['pitb', 0.72], 'Phố Đội Cấn': ['pitb', 0.72], 'Phố Vạn Phúc': ['pitc', 0.58], 'Phố Liễu Giai': ['pitq', 0.65], 'Đường Văn Cao': ['pitq', 0.65], 'Phố Phan Đình Phùng': ['pitg', 1.2, 0.72], 'Đường Hoàng Diệu': ['pitg', 1.2, 0.72], 'Phố Cửa Bắc': ['pitq', 0.65], 'Phố Quán Thánh': ['pitq', 0.65] },
  unlimed: ['Phố Cửa Bắc', 'Phố Quán Thánh', 'Đường Hoàng Diệu', 'Đường La Thành', 'Phố Giảng Võ', 'Phố Nhà Thờ', 'Phố Nhà Chung', 'Phố Ấu Triệu', 'Phố Lý Quốc Sư'],     // where no tree has its foot whitewashed (9 and 10/2014, 1 and 2/2017, 12/2022)
  rows: ROWS,
  grounds: { 42: 'ground-42.webp', 43: 'ground-43.webp', 44: 'ground-44.webp', 45: 'ground-45.webp' },   // Phan Đình Phùng's walks: red six-sided blocks with lozenges of ochre ones; Cửa Bắc's: small ochre ones; Kim Mã's before 2015: blocks with a wavy edge, the colour of sand (data/city/make/groundhex.py)
  kinds: [
    { styles: { new: 34, old: 30, neo: 11, shop: 11, bare: 9, hotel: 2 }, low: { old: 42, bare: 26, new: 22, shop: 10 }, high: { new: 40, old: 16, neo: 20, shop: 13, hotel: 8, bare: 3 }, ground: 3.7, floor: 3.25, top: 1.0, bay: 4.5, row: true },   // 0 a tube house
    { styles: { flats: 5, gallery: 1 }, ground: 3.3, floor: 3.2, top: 0.5, bay: 3.3, around: true, here: [{ box: [470, 140, 1045, 670], styles: { fins: 1 } }] },      // 1 a block of flats of the seventies, eighties; `here`: within a box of the region (x0, z0, x1, z1) they are of another sort: the estate of Giảng Võ
    { styles: { office: 7, glass: 3 }, ground: 4.0, floor: 3.4, top: 0.9, bay: 4.3, around: true },              // 2 an office, a hotel
    { styles: { villa: 1 }, ground: 4.0, floor: 3.9, top: 1.8, bay: 3.7, around: true },                         // 3 a villa of the French years
    { styles: { school: 5, bureau: 3 }, ground: 3.6, floor: 3.5, top: 0.6, bay: 3.7, around: true },             // 4 a school, a hospital, an office of state
    { styles: { shed: 1 }, ground: 3.6, floor: 3.3, top: 0.4, bay: 4.4 },                                        // 5 a shed, a hall
    { styles: { tower: 6, glass: 2, office: 2 }, ground: 4.0, floor: 3.35, top: 1.4, bay: 4.3, around: true },   // 6 a tower
    { styles: { quarter: 60, old: 16, new: 8, shop: 7, hotel: 9 }, low: { ancient: 60, quarter: 28, old: 12 }, high: { new: 26, hotel: 24, quarter: 26, old: 14, shop: 10 }, ground: 3.4, floor: 3.1, top: 0.7, bay: 4.2, row: true },   // 7 the old quarter
    { styles: { temple: 1 }, ground: 3.4, floor: 3.2, top: 0.4, bay: 4.0, most: 4.6 },                                   // 8 a temple, a pagoda, a communal house
    { styles: { site: 1 }, ground: 4.0, floor: 3.4, top: 0.4, bay: 4.3, around: true },                          // 9 a building going up in June 2013
    { styles: { hall: 1 }, ground: 4.4, floor: 3.8, top: 0.4, bay: 4.6, around: true },                          // 10 a works, a market, a store
  ],
  styles: {
    new: { paint: 'fresh', up: { u_inox: 5, u_iron: 5, u_alu: 3, u_tile: 2, u_blue: 1, u_win: 1 }, mix: 0.3, shops: { g_shop: 4, g_glass: 4, g_pho: 3, g_cafe: 2, g_roller: 3, g_roller2: 2, g_folding: 1, g_house: 1 }, doors: { g_sheet: 4, g_house: 4, g_roller2: 2, g_folding: 2, g_gate: 2, g_cafe: 0.4 }, top: { t_parapet: 3, t_rail: 3, t_tin: 3, t_hip: 2, t_neo: 2, t_balus: 1 }, top1: { t_rail: 1, t_hip: 1 }, roof: { flat: 1 }, first: { u_board: 0.4, u_board_r: 0.4, u_board_w: 0.2, same: 14 } },
    old: { paint: 'worn', up: { u_win: 4, u_cage: 3, u_cage2: 3, u_balus: 2, u_bare: 1, u_tin: 1 }, mix: 0.45, last: { u_tin: 1, same: 7 }, shops: { g_shop: 4, g_pho: 4, g_folding: 3, g_roller: 3, g_roller2: 1, g_sheet: 1, g_cafe: 1, g_glass: 1 }, doors: { g_sheet: 5, g_folding: 3, g_house: 2, g_gate: 3, g_roller2: 1 }, top: { t_tin: 4, t_parapet: 2, t_rail: 2, t_hip: 1 }, top1: { t_hip: 2, t_parapet: 1, t_tin: 1 }, roof: { flat: 3, tin: 1 } },
    neo: { paint: 'cream', up: { u_french: 6, u_balus: 1, u_iron: 1 }, mix: 0.1, shops: { g_glass: 3, g_roller: 2, g_house: 3, g_shop: 2, g_hotel: 0.5 }, doors: { g_house: 5, g_gate: 3, g_sheet: 1 }, top: { t_neo: 3, t_balus: 4, t_rail: 1 }, roof: { flat: 1 } },
    shop: { paint: 'fresh', up: { u_blue: 4, u_glass: 2, u_alu: 4, u_tile: 2, u_win: 1 }, mix: 0.3, first: { u_board: 2.2, u_board_r: 2, u_board_w: 1.4, u_board_g: 0.8, u_board_y: 0.6, same: 3 }, shops: { g_glass: 5, g_shop: 4, g_pho: 3, g_cafe: 2, g_roller: 1 }, doors: { g_glass: 1, g_house: 1, g_roller2: 1 }, top: { t_parapet: 3, t_tin: 1, t_rail: 1 }, top1: { t_hip: 1, t_parapet: 1 }, roof: { flat: 1 } },
    bare: { paint: 'cement', up: { u_bare: 6, u_tin: 1, b_brick: 0.3 }, mix: 0.35, last: { u_tin: 1, same: 4 }, shops: { g_roller: 3, g_folding: 3, g_shop: 2, g_pho: 2, g_sheet: 1 }, doors: { g_sheet: 5, g_folding: 2, g_gate: 2 }, top: { t_parapet: 3, t_tin: 3, t_hip: 1 }, top1: { t_hip: 2, t_tin: 1 }, roof: { flat: 2, tin: 1 } },
    hotel: { paint: 'cream', up: { u_french: 3, u_inox: 2, u_iron: 2, u_alu: 1 }, first: { u_hotel: 1 }, shops: { g_hotel: 1 }, doors: { g_hotel: 1 }, top: { t_rail: 1, t_balus: 1, t_tin: 1 }, roof: { flat: 1 } },
    flats: { paint: 'panel', up: { k_cage: 4, k_cage2: 3, k_tin: 3, k_open: 2, k_win: 3 }, each: true, back: { k_win: 1 }, shops: { k_kiosk: 4, k_shop: 3, k_door: 2 }, doors: { k_door: 4, k_kiosk: 1, k_shop: 1 }, top: { t_flat: 1 }, roof: { flat: 1 } },
    fins: { paint: 'estate', up: { k_gal: 4, k_gal5: 3, k_gal2: 3, k_gal3: 3, k_gal4: 3, k_stairs: 1, k_tin: 0.5, k_cage2: 0.5 }, each: true, back: { k_side: 1 }, shops: { k_shop: 3, k_kiosk: 3, k_under: 2 }, doors: { k_under: 4, k_kiosk: 1, k_shop: 1 }, top: { t_slab: 1 }, roof: { flat: 1 } },
    gallery: { paint: 'panel', up: { k_gallery: 1 }, back: { k_win: 2, k_cage: 1 }, shops: { k_kiosk: 3, k_shop: 3, k_door: 3 }, doors: { k_door: 5, k_kiosk: 1 }, top: { t_flat: 1 }, roof: { flat: 1 } },
    office: { paint: 'cool', up: { o_band: 4, o_pier: 3 }, shops: { o_lobby: 3, g_glass: 2 }, doors: { o_lobby: 1 }, top: { t_parapet: 1 }, roof: { flat: 1 } },
    glass: { paint: 'cool', up: { u_glass: 3, o_pier: 1 }, shops: { o_lobby: 3, g_glass: 1 }, doors: { o_lobby: 1 }, top: { t_parapet: 1 }, roof: { flat: 1 } },
    villa: { paint: 'villa', up: { i_french: 1 }, shops: { i_french: 1 }, doors: { i_french: 3, v_door: 1 }, top: { t_villa: 1 }, top1: { t_villa: 1 }, roof: { steep: 1 } },
    school: { paint: 'state', up: { i_win: 4, i_gal: 3 }, back: { i_win: 1 }, shops: { i_win: 1 }, doors: { i_win: 16, i_door: 1 }, top: { t_flat: 3, t_hip: 1 }, roof: { flat: 3, tin: 1 } },
    bureau: { paint: 'ochre', up: { i_state: 1 }, shops: { i_state: 1 }, doors: { i_state: 16, i_door: 1 }, top: { t_villa: 2, t_parapet: 1 }, roof: { clay: 1 } },
    shed: { paint: 'worn', up: { u_bare: 2, u_tin: 2, u_win: 1 }, shops: { g_roller: 3, g_folding: 2, g_pho: 2, g_shop: 2 }, doors: { g_sheet: 3, g_gate: 2, g_folding: 1, g_house: 1 }, top: { t_hip: 2, t_parapet: 1 }, top1: { t_hip: 2, t_parapet: 1 }, roof: { tin: 5, clay: 1 } },
    tower: { paint: 'cool', up: { o_flat: 5, o_band: 1 }, shops: { o_lobby: 1 }, doors: { o_lobby: 1 }, top: { t_parapet: 1 }, roof: { flat: 1 } },
    quarter: { paint: 'quarter', up: { u_shut: 5, u_arch: 4, u_deco: 2, u_balus: 2, u_cage: 2, u_win: 1, u_bare: 0.5 }, mix: 0.35, shops: { g_silk: 3, g_herb: 2, g_tin: 2, g_fete: 1, g_shop: 2, g_glass: 2, g_pho: 2, g_cafe: 1, g_lattice: 2 }, doors: { g_planks: 2, g_sheet: 3, g_lattice: 1, g_house: 1, g_pho: 0.5 }, top: { t_ped: 4, t_tile: 3, t_parapet: 2, t_tin: 2, t_balus: 1, t_rail: 1 }, top1: { t_tile: 1 }, roof: { clay: 5, flat: 4, tin: 1 } },
    ancient: { paint: 'lime', up: { u_small: 5, u_wood: 3 }, shops: { g_planks: 2, g_herb: 2, g_silk: 2, g_tin: 1, g_fete: 1, g_lattice: 1 }, doors: { g_planks: 3, g_sheet: 1 }, top: { t_tile: 1 }, top1: { t_tile: 1 }, roof: { old: 1 } },
    site: { paint: 'net', up: { b_net: 6, b_frame: 2 }, mix: 0.6, first: { b_brick: 3, b_frame: 1 }, shops: { b_foot: 1 }, doors: { b_foot: 1 }, top: { b_top: 1 }, roof: { bare: 1 } },
    hall: { paint: 'hall', up: { h_win: 1 }, shops: { h_win: 1 }, doors: { h_win: 5, h_gate: 1 }, top: { t_hip: 1 }, top1: { t_hip: 1 }, roof: { sheet: 6, clay: 1 } },
    temple: { paint: 'ochre', up: { u_small: 1 }, first: { m_hall: 1 }, shops: { m_hall: 3, m_gate: 1 }, doors: { m_hall: 2, m_gate: 1 }, top: { t_temple: 1 }, top1: { t_temple: 1 }, roof: { old: 1 } },
  },
  /* what an open shop is shut with once its lamps are out in the evening (which ones: a part's own tag `late`) */
  shutters: { g_roller: 5, g_roller2: 1, g_lattice: 2, g_folding: 1 },
  flank: { u_win: 6, u_cage2: 1, u_shut: 2, u_tin: 1, u_tile: 1 },                          // what windows a corner house has on its other street (work.js: asWritten)
  paints: {
    fresh: P('#e4d8b8', '#e8cf92', '#dcd8cc', '#c6d6c4', '#e6c2a2', '#c3d1da', '#ecd6a0', '#d2c3a8', '#e6e2d4', '#bfcfae', '#dbb497', '#cfc6dc', '#e9c777', '#a9c3cf', '#d8a98d', '#e3ddd0', '#ddd2ba'),
    worn: P('#c8ba94', '#b9ad92', '#cbb074', '#a9b49c', '#b3a68c', '#a3aea8', '#c6b89c', '#bba380', '#b3baaf', '#c0b288', '#ab9b82', '#cfc7b4', '#c3bcab'),
    cement: P('#b0ab9f', '#a8a296', '#b7b1a3', '#9f998d', '#aba293'),
    cream: P('#e8d9b4', '#e4cd98', '#dcd2bc', '#e6d2ac', '#dac79e', '#e5c688', '#d5b98c', '#ece3cc'),
    panel: P('#d8bd74', '#d3b566', '#c9bb95', '#d9c48a', '#c4b48c', '#cfc3a4', '#d5ab52', '#c7c0ae'),
    estate: P('#b0905c', '#b3925c', '#ad8d58', '#b89a66', '#ab9268', '#bfa67c'),
    state: P('#dfb35c', '#d9a94e', '#e0b968', '#d6bd84', '#dcc38e', '#e2c274', '#cfa64e'),
    ochre: P('#d8a944', '#d3a142', '#cca358', '#dcb560', '#c79a42'),
    villa: P('#e3cf8f', '#dcc684', '#e6d6a4', '#d8bd70', '#dfca88', '#e8e0cc'),
    cool: P('#cfd2d0', '#b9c3c7', '#d6cfbf', '#bfbab0', '#b0bbb9', '#cfc6b4', '#a8b4bb'),
    quarter: P('#c9b27c', '#c4a662', '#b9ab88', '#a9b295', '#c2b499', '#cdb574', '#b6a27a', '#c3b8a2', '#a3aea2', '#c79d5a', '#cfc8b6', '#d0bd8c'),
    lime: P('#cdc6b6', '#c2bba9', '#d3cbb4', '#c9bd9c', '#bfb6a0', '#cdb988'),
    hall: P('#d6d2c6', '#cfc9b8', '#c3ccc9', '#d9cfae', '#bfc3bf', '#cdbf9a'),
    sheet: P('#3f7fa8', '#4f8f6f', '#9aa4a6', '#c4c9c6', '#2f6a94', '#7f8f93', '#8fa9b5'),
    net: P('#3f7a55', '#4f8a5f', '#35694e', '#5f8f6f', '#4a7f6a', '#3f7f8a', '#6b8f63'),
  },
  roofs: {
    flat: { lay: 'x_flat', tile: 4, c: P('#d8d4cb', '#c9c3b8', '#beb9af', '#d1c9bb', '#c8a894'), sunk: 0.5, over: 1 }, bare: { lay: 'x_flat', tile: 4, c: P('#a8a49c', '#9c9890'), sunk: 0.4 },
    tin: { lay: 'x_tin', tile: 2, c: P('#9f4a40', '#8f4238', '#4f7f69', '#5f8f7a', '#7f9fb2', '#b9bcbd', '#8a6f5c') }, sheet: { lay: 'x_tin', tile: 2, c: P('#5f8fb5', '#4f7fa8', '#6f9fbf', '#5f8fb5', '#5f8f78', '#a9564c', '#b9bcbd'), sunk: -0.9 }, pale: { lay: 'x_tin', tile: 2, c: P('#dcdedb', '#d2d5d3'), sunk: -0.9 },
    clay: { lay: 'x_clay', tile: 2.5, c: P('#e9d6cc', '#dcc4b8', '#cdb4a8') }, steep: { lay: 'x_clay', tile: 2.5, c: P('#e9d6cc', '#dcc4b8', '#cdb4a8'), sunk: -1 }, old: { lay: 'x_clay', tile: 1.6, c: P('#8a7468', '#7a675c', '#96796a') }, green: { lay: 'x_tin', tile: 2, c: P('#5f6b45', '#68744c'), sunk: -1 }, blue: { lay: 'x_tin', tile: 2, c: P('#4a6fa8', '#547bb4', '#456796'), sunk: -1 },
  },
  tins: P('#9f4a40', '#8f4238', '#a9564c', '#4f7f69', '#5f8f7a', '#7f9fb2', '#c3c6c7', '#a8876b', '#d0cfc8'),
  names: { plain: 'x_plain', hatch: 'x_hatch', steel: 'x_steel', raw: 'u_bare', paint: 'x_paint' },
  /* between the dykes of its two banks the water is the Red River's (x, z …, the region's metres): red-brown with silt, not a lake's green */
  river: [-2310, -4677, -1259, -4210, -845, -3749, -200, -3611, 328, -3216, 955, -2832, 1298, -2699, 1928, -2440, 2336, -2356, 2679, -2179, 2980, -2103, 3276, -1964, 3557, -1760, 3943, -1478, 4351, -1193, 4614, -954, 4790, -776, 4944, -544, 5400, -83, 5811, 194, 6200, 349, 7000, 415, 7700, 500, 7700, -2700, 5800, -2678, 4800, -2767, 4265, -2826, 4116, -2926, 4003, -3200, 3876, -3421, 3556, -3882, 3392, -4337, 3193, -4606, 2790, -4836, 3032, -5168, 3338, -5679, 3853, -6214, 3950, -6700, 2900, -6700, 2742, -5963, 2333, -5624, 1787, -5674, 800, -5856, 221, -6036, 114, -6400, -1500, -6400],
  /* the island between the river's two arms (the shores as they lay on 13/6/2013): fields, not the bare earth that lies under a town */
  fields: [-145, -5141, 195, -5005, 764, -4800, 1582, -4414, 1809, -4323, 2317, -3810, 2433, -3633, 2567, -3467, 2717, -3350, 2873, -3217, 3033, -3100, 3200, -2967, 3333, -2833, 3467, -2700, 3600, -2550, 3733, -2433, 3833, -2350, 3967, -2250, 4100, -2117, 4217, -1967, 4300, -1860, 4133, -1933, 3867, -2067, 3667, -2150, 3467, -2250, 3300, -2400, 3133, -2590, 3000, -2673, 2867, -2743, 2667, -2800, 2500, -2843, 2333, -2907, 2217, -2977, 2100, -3133, 1991, -3200, 1809, -3345, 1400, -3664, 945, -3777, 582, -3845, 309, -4073, 150, -4255, 82, -4527, -100, -4982],
  /* the squares out on the river and on the West Lake that the map was not fetched for, because no street comes near: water from edge to edge, or the island's fields ([row, first column, last column], squares of 200 m; sorted by eye over the same picture from the air); `shores`: four of the fields' where a shore runs through: [sort, corners … (cm)] */
  open: {
    water: [[-33,18,18], [-32,-8,-1], [-32,17,17], [-31,-8,-1], [-30,-9,0], [-29,-9,0], [-29,15,15], [-28,-10,1], [-28,13,14], [-27,-10,3], [-26,-7,-4], [-26,1,8], [-25,-6,-6], [-25,-4,-4], [-25,5,9], [-24,-4,-4], [-24,5,12], [-23,8,13], [-22,9,14], [-21,10,14], [-20,11,15], [-19,-9,-9], [-19,12,16], [-18,-10,-9], [-18,13,17], [-17,-10,-9], [-17,14,17], [-16,-10,-9], [-16,16,16], [-15,-10,-8], [-15,18,19], [-14,-10,-8], [-14,-2,1], [-14,18,18], [-13,-10,-8], [-13,-2,1], [-13,4,4], [-12,-9,-7], [-12,-3,4], [-12,20,21], [-11,-9,-6], [-11,-3,4], [-11,21,23], [-10,-7,4], [-10,22,24], [-9,-6,2], [-9,23,25], [-8,-5,2], [-8,23,26], [-7,-4,-1], [-7,24,27], [-6,25,28], [-5,26,30], [-4,27,31], [-4,33,34], [-3,28,34], [-3,37,37], [-2,29,34], [-2,36,37], [-1,31,33], [-1,36,37], [0,33,33], [0,36,37]],
    fields: [[-26,-3,0], [-24,1,1], [-23,0,1], [-21,4,4], [-21,9,9], [-20,5,5], [-20,10,10], [-19,6,6], [-19,9,11], [-18,10,12], [-17,8,8], [-17,13,13], [-13,17,17], [-12,17,17], [-11,19,20]],
    shores: { '17_-13': [[4,[0,16000,4000,17700,8000,20000,0,20000]],[4,[18700,0,20000,0,20000,1800]],[8,[20000,20000,20000,1800,18700,0,0,0,0,16000,4000,17700,8000,20000]]], '17_-12': [[4,[0,0,8000,0,12000,3000,20000,9500,20000,14750,15000,11000,10000,6500,5000,3600,0,2450]],[8,[20000,0,8000,0,12000,3000,20000,9500]],[8,[0,20000,20000,20000,20000,14750,15000,11000,10000,6500,5000,3600,0,2450]]], '19_-11': [[4,[0,6730,5000,10500,10000,15500,14800,20000,6800,20000,4000,17000,0,12570]],[8,[20000,20000,20000,0,0,0,0,6730,5000,10500,10000,15500,14800,20000]],[8,[0,20000,6800,20000,4000,17000,0,12570]]], '20_-11': [[4,[500,0,20000,0,20000,20000,18440,20000,15000,15000,11000,10000,6000,5000]],[8,[0,0,0,20000,18440,20000,15000,15000,11000,10000,6000,5000,500,0]]] },
  },
  /* the ground floors that reach far out before their wall (a lean-to of a metre and a half, a flight of steps), how far, and what stands there instead where the walk is not so deep: nothing of a house stands on a roadway */
  deep: { k_shop: [1.48, 'k_door'], i_door: [2.08, 'i_win'], v_door: [1.44, 'v_win'] },
  /* what closes a street where no house stands, by the kind of wall (data/city/make/walls.py: plain, iron railings, state, hoarding, hedge): its parts (one for the whole stretch, or `each` bay for itself), its gates, a gate every so many metres */
  walls: [
    { paint: 'worn', bay: 3.4, every: 26, each: true, parts: { w_wall: 5, w_old: 2 }, gates: { w_gate: 3, w_gate2: 3, w_door: 3 } },
    { paint: 'villa', bay: 3.4, every: 18, parts: { w_iron: 1, w_screen: 1 }, gates: { w_gate: 1 } },
    { paint: 'state', bay: 3.4, every: 60, parts: { w_state: 3, w_screen: 1 }, gates: { w_slide: 1 } },
    { paint: 'sheet', bay: 3.4, every: 45, parts: { w_sheet: 1 }, gates: { w_gate2: 1 } },
    { paint: 'villa', bay: 3.4, every: 24, parts: { w_hedge: 1 }, gates: { w_gate: 1 } },
  ],
};
/** the same with the parts' numbers in the kit for their names (what the kit has not is left out, a style with none of its upper floors too) */
export function resolve(R, kit) {
  const no = new Map(kit.mods.map((m, i) => [m.n, i])), list = o => (o ? Object.entries(o).filter(([k]) => no.has(k)).map(([k, w]) => [no.get(k), w]) : null), some = o => { const l = list(o); return l && l.length ? l : null; }, now = o => { const l = o ? [...list(o), [-1, o.same]].filter(([, w]) => w) : []; return l.length ? l : null; };
  const styles = {}; for (const [k, s] of Object.entries(R.styles)) if (some(s.up)) styles[k] = { ...s, up: some(s.up), back: some(s.back), first: now(s.first), last: now(s.last), shops: some(s.shops) || some(s.doors), doors: some(s.doors) || some(s.shops), top: some(s.top), top1: some(s.top1), roof: Object.entries(s.roof) };
  const open = o => (o ? Object.entries(o).filter(([s]) => styles[s]) : null), roofs = {}; for (const [k, r] of Object.entries(R.roofs)) roofs[k] = { ...r, lay: no.get(r.lay) };
  const rows = {}; for (const [k, r] of Object.entries(R.rows || {})) rows[k] = { styles: open(r.styles), shops: some(r.shops), boards: r.boards || null };
  /* single houses (fronts.js): [x, z, [from, storeys, '#paint', 'upper floors', 'ground floor', 'head', 'trades', kind, style], …] → by square, the parts' numbers for their names; what differs from bay to bay is parted by commas, floors by strokes */
  const fronts = {}, id = n => (no.has(n) ? no.get(n) : null), bays = (s, f) => (s && s !== '-' ? s.split(',').map(f) : null);
  for (const [x, z, ...l] of R.fronts || []) { const k = Math.floor(x / 200) + '_' + Math.floor(z / 200); (fronts[k] = fronts[k] || []).push({ x, z, at: l.map(([from, n, c, up, g, t, b, kind, st]) => ({ from, n: n === '-' ? null : n, c: bays(c, q => P(q)[0]), up: bays(up, q => q.split('/').map(id).filter(v => v != null)), g: bays(g, id), t: bays(t, id), boards: b && b !== '-' ? b.split(',') : null, b: !!(b && b !== '-'), k: kind, st })) }); }
  const more = {}; for (const h of R.more || []) { const k = Math.floor(h[0] / 200) + '_' + Math.floor(h[1] / 200); (more[k] = more[k] || []).push(h); }      // (houses the map has not: fill.js)
  const walls = R.walls.map(w => ({ ...w, parts: some(w.parts), gates: some(w.gates) })), shutters = list(R.shutters).flatMap(([m, w]) => Array(w).fill(m)), flank = list(R.flank).flatMap(([m, w]) => Array(w).fill(m));
  return { ...R, rows, fronts, more, walls, styles, roofs, shutters, flank, deep: Object.fromEntries(Object.entries(R.deep || {}).filter(([k, [, o]]) => no.has(k) && no.has(o)).map(([k, [d, o]]) => [no.get(k), [d, no.get(o)]])), kinds: R.kinds.map(k => ({ ...k, styles: open(k.styles), low: open(k.low), high: open(k.high), here: k.here ? k.here.map(h => ({ ...h, styles: open(h.styles) })) : null })), plain: no.get(R.names.plain), hatch: no.get(R.names.hatch), steel: no.get(R.names.steel), raw: no.get(R.names.raw), paint: no.get(R.names.paint), board: 250 };
}
