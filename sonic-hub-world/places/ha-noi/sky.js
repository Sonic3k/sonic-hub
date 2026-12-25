/* The sky over 32 Vạn Bảo at the three hours shown, for the estate's world and for flat 507's own page: one north, one
   sun. 9 June 2013 (the day of the two films): 7:45 the sun at 75.5°, 32° up; 18:08 at 292.5°, 5.6° up, over the roof of the
   panel block; 21:00 long set. The building's own north is 28° east of the compass's: the four panes of evening sun on the
   living room's east wall say so (film 3109 at 2:04), and the block's outline on the map (27.3°). */
export const NORTH = 28, SUN_AT = { sang: [75.5, 32], chieu: [292.5, 5.6], toi: [228, 50] };
/** the way light travels, in the flat's axes */
export const sunDir = id => { const [az, alt] = SUN_AT[id], a = (az - NORTH) * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
/** (a haze lies over the city on most days: `fog` that begins below nought thickens evenly from the eye on, engine/light.js)
    the light of these pages is written down in a scale of its own (engine/glow.js); a sky's `gain` puts its colours in it —
    a little under what the light was followed with, as an eye would have it: a camera sees that sky burnt out */
export const SKY = {
  sang: { sky: { top: '#6d9acf', mid: '#b0c8e0', horizon: '#e9ebe7', ground: '#8f8a7c', sun: '#fff6e0', glow: '#ffeccc', stars: 0, clouds: [0.52, '#fbfaf6', '#aeb6bf'], gain: 10 }, sun: ['#fff1dc', 0], fog: ['#dbe2e6', -0.0011, 3200], lit: false },
  chieu: { sky: { top: '#5c8fd0', mid: '#a4c2e4', horizon: '#ede9df', ground: '#8f8a82', sun: '#fff6dc', glow: '#d8b07a', stars: 0, clouds: [0.40, '#fffaf0', '#b9bcc6'], gain: 11 }, sun: ['#ffd9a8', 0], fog: ['#e2dfd8', -0.0010, 3000], lit: false },
  toi: { sky: { top: '#0b1124', mid: '#1a2036', horizon: '#54424a', ground: '#0c0b10', sun: '#000000', glow: '#000000', stars: 0, clouds: [0.28, '#3a3444', '#14141e'], gain: 4.5 }, sun: ['#8fa6ff', 0], fog: ['#33303c', 80, 2600], lit: true },
};
/** the same hours under a closed sky (bo-ho/days.js: weather): white from rim to rim, no sun in it, the far side of the lake paler for the haze
    (its colour is what the sky shows at its rim, once `gain` has been laid on it) */
export const CLOSED = {
  sang: { sky: { top: '#b4b9be', mid: '#c9cdd0', horizon: '#dcdedd', ground: '#8f8f8b', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0.62, '#d3d6d9', '#b3b8bd'], gain: 10 }, fog: ['#494a4a', 60, 1300] },
  chieu: { sky: { top: '#a3a8ae', mid: '#b9bdc2', horizon: '#cfd0cf', ground: '#85858a', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0.62, '#c3c6ca', '#a2a7ad'], gain: 10 }, fog: ['#454646', 60, 1300] },
};
/** An eye opened wide for the shade under the trees does not see the sky burnt out as a camera does: past the opening that
    suits the gallery at that hour, what the sky gives is drawn back. And one half shut in a street full of sun does not see it dark: over this city the
    day's sky is pale, brighter than the walls under it, so there more of it is let through, up to MOST of what it was written with.
    e: the exposure; gives how much of it to let through (engine/light.js: openSky) */
const SUITS = { sang: 0.22, chieu: 0.14, toi: 0.9 }, MOST = { sang: 2.3, chieu: 2.0, toi: 1 };
export const skyFor = (id, e) => Math.min(MOST[id] || 1, Math.pow((SUITS[id] || 1) / Math.max(e, 1e-3), 0.72));
