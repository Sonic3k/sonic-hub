/* What of the Worker's answer for a square (work.js: square) goes on to whoever sets things out on it (city.js: a tile; street.js). Written once, because the check in Node (tools/city-set-out.mjs) hands on the same and no more:
   the crossings read off pictures (`bars`) were once in the answer and in the check, but never came to the page. */
const NAMES = ['told', 'rails', 'things', 'bars', 'halts', 'limes', 'flats', 'plains', 'flights', 'posts', 'posted', 'quiet', 'bare', 'still', 'lights', 'stops', 'cars', 'drops', 'items'];
export const handed = r => Object.fromEntries(NAMES.map(n => [n, r[n]]));
