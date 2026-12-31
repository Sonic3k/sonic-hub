/* The sky over the hill on 19/9/2015: a clear noon in early autumn, haze low over the town. Its colours at each height over the horizon, toward the sun, to its side and away from it, are read off his pictures (IMG_1537 at 11:52; 1583, 1585, 1593,
   1601, 1616, 1617 between 13:22 and 13:38), brought to one exposure (that of 1593 and 1601); over 45 degrees nothing of his says, and it runs on. Laid down by engine/measuredsky.js, as they are, without a curve. */
export const SUN = { trua: [156.0, 55.0], chieu: [201.9, 55.4] };
const AWAY = { '-4': '#a3b2be', 0: '#a8bccb', 1.5: '#a6c2d8', 3: '#a0c7e6', 5: '#95c5f0', 7.5: '#81b9f3', 11: '#68a6ef', 15.5: '#5492e1', 21: '#4781d3', 28: '#386cbe', 37: '#2b59a8', 48: '#264f9c', 70: '#29539f', 90: '#2f5ca8' };
const SIDE = { '-4': '#a9b3bb', 0: '#b1bec8', 1.5: '#b2c3d2', 3: '#b0c8dd', 5: '#a7cae8', 7.5: '#96c5ed', 11: '#82b8ee', 15.5: '#71a9ea', 21: '#609ce2', 28: '#558fd9', 37: '#4b83cd', 48: '#4478c4', 70: '#3a6ab6', 90: '#2f5ca8' };
const over = (t, s = SIDE, a = AWAY) => Object.fromEntries(Object.keys(a).map(h => [h, [t[h], s[h], a[h]]]));
export const SKY = {
  trua: { sun: SUN.trua, side: 72, away: 45, disc: [.6, '#fff6e8', 9000], glow: [['#cfe3f8', 26, .42], ['#eef6ff', 12, .7], ['#ffffff', 4.5, .95]],
    rows: over({ '-4': '#b0bcc4', 0: '#b9cad6', 1.5: '#b4d0e2', 3: '#afd4eb', 5: '#a6d3f0', 7.5: '#93c7f3', 11: '#83baf1', 15.5: '#76adec', 21: '#6ea6e6', 28: '#6aa1e2', 37: '#6ca3e2', 48: '#76abe6', 70: '#5a90d6', 90: '#2f5ca8' }) },
  chieu: { sun: SUN.chieu, side: 72, away: 45, disc: [.6, '#fff6e8', 9000], glow: [['#bcd8f7', 24, .35], ['#e6f1ff', 10, .6], ['#ffffff', 4.5, .95]],
    rows: over({ '-4': '#b3bfc7', 0: '#bccbd6', 1.5: '#b8d6ea', 3: '#b0d8f6', 5: '#a4d2f9', 7.5: '#98cbfb', 11: '#8cc3fc', 15.5: '#82baf9', 21: '#7bb2f4', 28: '#7bb0f2', 37: '#80b4f3', 48: '#8abaf3', 70: '#6296dc', 90: '#2f5ca8' }) },
};
