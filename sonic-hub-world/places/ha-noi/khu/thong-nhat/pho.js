/* Phố Trần Nhân Tông has a measure of its own: s metres from Lê Duẩn along the street, q metres from its line, toward the park plus, toward the lake minus (data/khu/tran_nhan_tong.py, data/city/drawn/tran-nhan-tong.txt). */
export const U = [0.9306, -0.366], V = [0.366, 0.9306], O = [3097, 503];
/** (s, q) → [x, z] */
export const at = (s, q) => [O[0] + U[0] * s + V[0] * q, O[1] + U[1] * s + V[1] * q];
/** corners [s, q], … → a ring [x, z, …] */
export const ring = (...c) => c.flatMap(([s, q]) => at(s, q));
export const rect = (s0, q0, s1, q1) => ring([s0, q0], [s1, q0], [s1, q1], [s0, q1]);
/** a pile laid out in the street's measure: a is s, d is q; what looks toward the park has its face to d plus */
export const alake = p => p.facing(O[0], O[1], V[0], V[1]);
/** … and seen from the street toward the park: a runs from s0 to the west, d from q0 toward the street */
export const apark = (p, s0, q0) => p.facing(...at(s0, q0), -V[0], -V[1]);
/** the same dice every time */
export const dice = (...n) => { let h = 2166136261; for (const v of n) { h = Math.imul(h ^ Math.round(v * 100), 16777619); h ^= h >>> 13; } return ((Math.imul(h, 0x85ebca6b) ^ h >>> 15) >>> 0) / 4294967296; };
