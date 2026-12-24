/* The light. A game is a day: it begins as the sun comes up, the sun is down by the time it has come as far as a usual
   game goes, and it comes up again as the best one is passed (54-band.js works out how far along that is). Every row is
   an hour: how far on, the way to the sun (round, and how high), its light, the light from all round, the lamp. */
const HOURS = [
  //  t     round  high   sun                    sky                    lamp
  [0.00, -164, 21, [1.42, .90, .60], [.47, .47, .56], .00],
  [0.05, -157, 27, [1.52, 1.10, .78], [.47, .50, .58], .00],
  [0.14, -138, 38, [1.62, 1.36, 1.05], [.48, .54, .64], .00],
  [0.25, -100, 58, [1.72, 1.60, 1.42], [.52, .58, .68], .00],
  [0.36, -52, 42, [1.68, 1.42, 1.04], [.48, .53, .60], .00],
  [0.44, -30, 26, [1.52, 1.00, .56], [.45, .44, .52], .00],
  [0.50, -18, 15, [1.24, .60, .30], [.42, .38, .53], .14],
  [0.55, -14, 10, [.34, .13, .10], [.34, .35, .58], .66],
  [0.60, -12, 9, [.00, .00, .00], [.27, .31, .53], 1.00],
  [0.86, -170, 9, [.00, .00, .00], [.26, .30, .53], 1.00],
  [0.94, -168, 14, [.30, .16, .16], [.38, .37, .55], .55],
  [1.00, -164, 21, [1.42, .90, .60], [.47, .47, .56], .00],
];
const Day = {
  /** the light at t: 0 to 1 is the first day, 1 to 2 the second */
  at(t) {
    t = t - Math.floor(t); let i = 0; while (i < HOURS.length - 2 && HOURS[i + 1][0] <= t) i++;
    const a = HOURS[i], b = HOURS[i + 1], raw = (t - a[0]) / (b[0] - a[0]), k = raw * raw * (3 - 2 * raw), round = lerp(a[1], b[1], k) * Math.PI / 180, high = lerp(a[2], b[2], k) * Math.PI / 180;
    const sun = [Math.cos(round) * Math.cos(high), Math.sin(round) * Math.cos(high), Math.sin(high)];
    return { t, sun, sunCol: mix3(a[3], b[3], k), sky: mix3(a[4], b[4], k), lamp: lerp(a[5], b[5], k), win: [4.5 + Math.cos(round) * -1.1, 4.7 + Math.sin(round) * -.8, round + Math.PI / 2, 1 + .25 / Math.tan(Math.max(high, .2))] };
  },
};
