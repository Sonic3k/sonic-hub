/* What a car takes up, how many are of which kind, their colours (cars.js draws them; traffic.js, which runs off the page too, drives them). */
/** CAR_SHAPES[kind] = [length, width, sill, belt, roof] (metres; GUESSED): what a car takes up — the walker's solids, the room the
    bake leaves and the gaps the traffic keeps are measured by these, so a body is stretched to them, never they to it */
export const CAR_SHAPES = [
  [4.75, 1.8, 0.22, 0.86, 1.43],     // 0 a saloon
  [4.15, 1.76, 0.22, 0.88, 1.46],    // 1 a hatchback
  [4.7, 1.88, 0.32, 1.02, 1.75],     // 2 a sport-utility
  [5.35, 1.9, 0.36, 1.06, 1.86],     // 3 a pick-up: its cab, then an open bed
];
/** a parked car's shape by its place (the same at every visit): saloons 40 %, hatchbacks 20, sport-utilities 28, pick-ups 12 */
export const carKindAt = (x, z) => { const h = (Math.imul(Math.round(x * 10) | 0, 73856093) ^ Math.imul(Math.round(z * 10) | 0, 19349663)) >>> 0; return kindOf(h % 100); };
export const kindOf = v => (v < 40 ? 0 : v < 60 ? 1 : v < 88 ? 2 : 3);
/** the colours cars come in (a car's own tints the paint alone) */
export const CAR_COLOURS = ['#e9e9e6', '#b9bcc0', '#1b1c1f', '#6d7178', '#243f6e', '#6f1a1c', '#dcdddb', '#41454a', '#8f9296', '#101113'];      // (as cars were sold there in those years: two of ten white, two black, four grey or silver, one blue, one red)

