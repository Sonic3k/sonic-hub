/* The station's own measure: u along the tracks to the south, v out toward Lê Duẩn, from the middle of its front (the map's outlines, the aerial pictures turned level). A pile set `front` has a running north (−u), b up from
   the street, d toward the street (v). */
export const O = [2744.4, -136], S = [0.4463, 0.8949], F = [0.8949, -0.4463];
export const P = (u, v) => [O[0] + S[0] * u + F[0] * v, O[1] + S[1] * u + F[1] * v], uv = (x, z) => { const a = x - O[0], b = z - O[1]; return [a * S[0] + b * S[1], a * F[0] + b * F[1]]; };
export const front = p => p.facing(O[0], O[1], F[0], F[1]), back = p => p.facing(O[0], O[1], -F[0], -F[1]);      // (back: seen from the tracks: a runs south (u), d away from the street (−v))
/** the autumn of 2014: platforms raised and roofed, the front painted, its boards taken down */
export const LIFT = 2014.72;
/** height over the street: the floors within, the low platforms, the raised ones */
export const FLOOR = 0.4, LOW = 0.36, HIGH = 0.98;
export const EDGES = [[-42.2, -48.1], [-55.5, -61.3], [-67.6, -73.8], [-80.9, -87.4]];
export const TIDY = when => when >= LIFT;
export const STAGE = when => (when < 2004.3 ? 0 : when < 2006.4 ? 1 : when < LIFT - 0.15 ? 2 : when < 2016 ? 3 : 4);      // the front's boards: none; banners on the wings; the great board and banners; bare; the running letters
