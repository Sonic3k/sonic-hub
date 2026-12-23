/* What Hà Nội's houses are put together from, by the kind the footprints were sorted into (data/city/lots.py): the kit's parts
   by name, how often each. A street of its own habits has a row in rows.js. */
const P = (...h) => h.map(c => { const l = [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16) / 255).map(v => (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)); return l.map(v => Math.round(Math.sqrt(v) * 255)); });   // (colours are written as the square root of the light they give back)
export const RULES = {
  kinds: [
    { styles: { new: 45, old: 30, neo: 12, shop: 13 }, ground: 3.7, floor: 3.25, top: 1.0, bay: 4.5 },          // 0 a tube house
    { styles: { flats: 1 }, ground: 3.3, floor: 3.2, top: 0.9, bay: 3.4, around: true },                         // 1 a block of flats of the seventies, eighties
    { styles: { office: 7, glass: 3 }, ground: 4.0, floor: 3.4, top: 0.9, bay: 4.3, around: true },              // 2 an office, a hotel
    { styles: { villa: 1 }, ground: 4.0, floor: 4.0, top: 0.3, bay: 3.7, around: true },                         // 3 a villa of the French years
    { styles: { state: 6, villa: 2 }, ground: 3.5, floor: 3.5, top: 0.9, bay: 3.7, around: true },               // 4 a school, a hospital, an office of state
    { styles: { shed: 1 }, ground: 3.6, floor: 3.3, top: 0.4, bay: 4.4 },                                        // 5 a shed, a hall
    { styles: { tower: 6, glass: 2, office: 2 }, ground: 4.0, floor: 3.35, top: 1.4, bay: 4.3, around: true },   // 6 a tower
    { styles: { quarter: 7, old: 2, new: 1 }, ground: 3.4, floor: 3.1, top: 0.7, bay: 4.2 },                     // 7 the old quarter
    { styles: { temple: 1 }, ground: 3.6, floor: 3.4, top: 0.3, bay: 4.0 },                                      // 8 a temple, a church
  ],
  styles: {
    new: { paint: 'fresh', up: { u_inox: 4, u_iron: 4, u_alu: 3, u_loggia: 2, u_open: 2, u_tile: 1 }, mix: 0.3, back: { u_plain: 1 }, shops: { g_shop: 4, g_glass: 4, g_pho: 3, g_cafe: 2, g_roller: 3, g_roller2: 2, g_house: 1 }, doors: { g_house: 5, g_roller2: 3, g_folding: 2, g_gate: 2, g_cafe: 1 }, top: { t_parapet: 4, t_balus: 2, t_tin: 2 }, roof: { flat: 1 } },
    old: { paint: 'worn', up: { u_cage: 3, u_cage2: 3, u_win: 3, u_green: 3, u_balus: 2 }, mix: 0.45, back: { u_plain: 1 }, shops: { g_shop: 4, g_pho: 4, g_folding: 3, g_roller: 3, g_cafe: 1, g_glass: 1 }, doors: { g_folding: 4, g_house: 4, g_gate: 3, g_roller2: 2 }, top: { t_parapet: 3, t_tin: 3 }, top1: { t_tin: 1 }, roof: { flat: 3, tin: 1 } },
    neo: { paint: 'cream', up: { u_french: 5, u_balus: 1 }, mix: 0.1, back: { u_plain: 1 }, shops: { g_glass: 4, g_roller: 2, g_house: 3, g_shop: 2 }, doors: { g_house: 5, g_gate: 4 }, top: { t_balus: 4, t_parapet: 1 }, roof: { flat: 1 } },
    shop: { paint: 'fresh', up: { u_board: 4, u_bill: 3, u_glass: 3, u_tile: 2, u_alu: 1 }, mix: 0.6, back: { u_plain: 1 }, shops: { g_glass: 5, g_shop: 4, g_pho: 3, g_cafe: 2 }, doors: { g_glass: 1, g_house: 1 }, top: { t_parapet: 3, t_tin: 1 }, roof: { flat: 1 } },
    flats: { paint: 'state', up: { k_cage: 5, k_tin: 3, k_open: 4 }, each: true, back: { k_gallery: 1 }, shops: { k_kiosk: 3, k_door: 3 }, doors: { k_door: 4, k_kiosk: 1 }, top: { t_parapet: 1 }, roof: { flat: 1 } },
    office: { paint: 'cool', up: { o_band: 4, o_pier: 3, i_win: 1 }, shops: { o_lobby: 3, g_glass: 2 }, doors: { o_lobby: 1 }, top: { t_parapet: 1 }, roof: { flat: 1 } },
    glass: { paint: 'cool', up: { u_glass: 3, o_pier: 1 }, shops: { o_lobby: 3, g_glass: 1 }, doors: { o_lobby: 1 }, top: { t_parapet: 1 }, roof: { flat: 1 } },
    villa: { paint: 'ochre', up: { i_french: 1 }, shops: { i_french: 3, g_gate: 1, g_cafe: 1 }, doors: { i_french: 3, g_gate: 1 }, top: { t_parapet: 1 }, top1: {}, roof: { clay: 1 } },
    state: { paint: 'state', up: { i_win: 4, i_gal: 3 }, back: { i_win: 1 }, shops: { i_win: 4, g_gate: 1 }, doors: { i_win: 4, k_door: 1 }, top: { t_parapet: 1 }, roof: { flat: 3, clay: 1 } },
    shed: { paint: 'worn', up: { u_win: 1 }, shops: { g_roller: 3, g_folding: 2, g_pho: 2, g_shop: 2 }, doors: { g_folding: 2, g_gate: 2, g_house: 1 }, top: { t_parapet: 1 }, top1: {}, roof: { tin: 5, clay: 1 } },
    tower: { paint: 'cool', up: { o_flat: 5, o_band: 1 }, shops: { o_lobby: 1 }, doors: { o_lobby: 1 }, top: { t_parapet: 1 }, roof: { flat: 1 } },
    quarter: { paint: 'quarter', up: { u_shut: 5, u_balus: 3, u_win: 2, u_cage: 1, u_iron: 1, u_green: 1 }, mix: 0.35, back: { u_plain: 1 }, shops: { g_shop: 6, g_glass: 3, g_pho: 2, g_folding: 1, g_cafe: 1 }, doors: { g_folding: 3, g_house: 2 }, top: { t_parapet: 3, t_balus: 2 }, top1: {}, roof: { clay: 5, flat: 4, tin: 1 } },
    temple: { paint: 'ochre', up: { i_french: 1 }, shops: { g_gate: 1 }, doors: { g_gate: 1 }, top: { t_parapet: 1 }, top1: {}, roof: { clay: 1 } },
  },
  paints: {
    fresh: P('#e4d8b8', '#e8cf92', '#dcd8cc', '#c6d6c4', '#e6c2a2', '#c3d1da', '#ecd6a0', '#d2c3a8', '#e6e2d4', '#bfcfae', '#dbb497', '#cfc6dc', '#e9c777', '#a9c3cf', '#d8a98d'),
    worn: P('#c2b28c', '#b3a88f', '#c4a765', '#a3ae97', '#ab9e85', '#9aa6a1', '#bfb196', '#b39a76', '#a9b2ab', '#b8aa80', '#a08f78'),
    cream: P('#e8d9b4', '#e4cd98', '#dcd2bc', '#e6d2ac', '#dac79e', '#e5c688', '#d5b98c'),
    state: P('#dcb75c', '#d8bb74', '#c9bb95', '#dcbf6c', '#c4b48c', '#d2c29c', '#cfa64e'),
    ochre: P('#d8a944', '#d3a142', '#cca358', '#dcb560', '#c79a42'),
    cool: P('#cfd2d0', '#b9c3c7', '#d6cfbf', '#bfbab0', '#b0bbb9', '#cfc6b4', '#a8b4bb'),
    quarter: P('#c9b27c', '#c4a662', '#b6a884', '#a4ae90', '#bfb095', '#cdb574', '#b19d74', '#bba993', '#99a89e', '#c79d5a'),
  },
  roofs: { flat: { lay: 'x_flat', tile: 4, c: P('#d8d4cb', '#c9c3b8', '#beb9af', '#d1c9bb', '#c8a894'), sunk: 0.5, over: 1 }, tin: { lay: 'x_tin', tile: 2, c: P('#a9564c', '#7f9fb2', '#b9bcbd', '#8a6f5c', '#6f8f80') }, clay: { lay: 'x_clay', tile: 2.5, c: P('#ffffff', '#f0dcd0', '#d9c4b8') } },
  tins: P('#b0574c', '#86a5b8', '#c3c6c7', '#93a79a', '#a8876b', '#d0cfc8'),
  names: { plain: 'x_plain', hatch: 'x_hatch', steel: 'x_steel' },
};
/** the same with the parts' numbers in the kit for their names (what the kit has not is left out) */
export function resolve(R, kit) {
  const no = new Map(kit.mods.map((m, i) => [m.n, i])), list = o => (o ? Object.entries(o).filter(([k]) => no.has(k)).map(([k, w]) => [no.get(k), w]) : null), some = o => { const l = list(o); return l && l.length ? l : null; };
  const styles = {}; for (const [k, s] of Object.entries(R.styles)) styles[k] = { ...s, up: some(s.up), back: some(s.back), shops: some(s.shops) || some(s.doors), doors: some(s.doors) || some(s.shops), top: some(s.top) || [[no.get('t_parapet') ?? 0, 1]], top1: some(s.top1), roof: Object.entries(s.roof) };
  const roofs = {}; for (const [k, r] of Object.entries(R.roofs)) roofs[k] = { ...r, lay: no.get(r.lay) };
  const rows = {}; for (const [k, r] of Object.entries(R.rows || {})) rows[k] = { styles: r.styles ? Object.entries(r.styles).filter(([s]) => styles[s]) : null, shops: some(r.shops), boards: r.boards || null };
  return { ...R, rows, styles, roofs, kinds: R.kinds.map(k => ({ ...k, styles: Object.entries(k.styles) })), plain: no.get(R.names.plain), hatch: no.get(R.names.hatch), steel: no.get(R.names.steel), board: 250 };
}
