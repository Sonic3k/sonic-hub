/* Where the sun is, worked out from the date, the clock and the place (the usual low-precision formulas of the
   astronomical almanac: good to a few hundredths of a degree, far finer than any shadow here needs). One place for it,
   so that every place's hours light their rooms from where the sun really stood.

   sunAt('2013-06-15T18:05', 7, 21.034, 105.816) → { dir: [x, y, z], az, el }: dir is the way the light travels, in the
   frame every place uses outdoors (x east, y up, z south); az the bearing of the sun (degrees from north, clockwise),
   el its height over the horizon (degrees). */
const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;

export function sunAt(local, tz, lat, lon) {
  const m = /^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)/.exec(local);
  if (!m) throw new Error('sunAt: a moment is written 2013-06-15T18:05, not ' + local);
  const ms = Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5]) - tz * 3600e3;
  const d = ms / 86400000 + 2440587.5 - 2451545.0;                   // days from noon of 1 January 2000
  const g = rad((357.529 + 0.98560028 * d) % 360), q = (280.459 + 0.98564736 * d) % 360;
  const L = rad(q + 1.915 * Math.sin(g) + 0.020 * Math.sin(2 * g)), e = rad(23.439 - 0.00000036 * d);
  const ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), dec = Math.asin(Math.sin(e) * Math.sin(L));
  const gmst = (18.697374558 + 24.06570982441908 * d) % 24;
  const H = rad(gmst * 15 + lon) - ra, la = rad(lat);
  const el = Math.asin(Math.sin(la) * Math.sin(dec) + Math.cos(la) * Math.cos(dec) * Math.cos(H));
  const az = Math.atan2(-Math.sin(H), Math.tan(dec) * Math.cos(la) - Math.sin(la) * Math.cos(H));
  const s = [Math.sin(az) * Math.cos(el), Math.sin(el), -Math.cos(az) * Math.cos(el)];   // towards the sun
  return { dir: [-s[0], -s[1], -s[2]], az: (deg(az) + 360) % 360, el: deg(el) };
}

/** a direction of the outdoor frame in a frame turned `turn` degrees (its north, −z, lies `turn` degrees clockwise of true
    north, as a flat's drawing does when it is drawn along its own walls) */
export function turnDir([x, y, z], turn) {
  const a = rad(turn), c = Math.cos(a), s = Math.sin(a);
  // the frame's x axis lies along (cos, sin) of the outdoor frame's (x, z), its z axis along (−sin, cos)
  return [x * c + z * s, y, -x * s + z * c];
}
