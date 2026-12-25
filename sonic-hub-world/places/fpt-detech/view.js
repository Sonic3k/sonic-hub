/* What lies outside the windows: squares of 74°, each taken from the quarter's own model (data/make/ngoai.mjs) and set up again square to the way it was
   taken, so that from near that spot it looks as it did there: [x, y, z it was taken from, the way it looks (0 the plan's north, 90 east), how far off it stands, how far it is
   moved east when it is set up again, where he must stand for it to show: x0, z0, x1, z1 (and once more), how much of it goes on mirrored past its left edge, or past both].
   `duoi`: for the ground floor; `tren`: for the floor above; of each the first three are the street, drawn first and only where he can see a window on it: whatever another window shows stands before them. In their files they lie four and five in a row. */
export const VIEW = {
  duoi: [...[106, 180, 254].map(a => [0, 1.6, 15.4, a, 40, 0, [-16, -4.9, 41, 16, -8, -28, 41, -4.85]]), [-14, 1.6, -19.5, 0, 20, 0, [-33, -17, -7, 14]], [-32.7, 1.6, -6, 270, 12, 0, [-33, -8, 15, -4.5], [0.7, 0.7]], [2.7, 1.6, -25.3, 270, 8, 0, [-3, -27, 15, -16]], [0.4, 2.4, -25.2, 0, 14, 0, [-3, -27, 15, -16]]],
  tren: [...[106, 180, 254].map(a => [3, 5.6, 14.6, a, 40, 0, [-11, 5.55, 12, 15, -5, -17.9, 9.5, 5.6]]), [4.6, 5.6, -36.6, 0, 12], [2.8, 5.6, -31, 270, 9, 0, [3, -36, 9, -16], 0.5], [0.4, 6.6, -25.2, 0, 14, 0, [-3, -24, 9, -16]], [-32.7, 5.6, 4.4, 270, 12, 0, [-33, 2.5, 12, 5.7], [0.7, 0.7]], [40.3, 5.6, 4.75, 90, 9, 0, [-5, 2.5, 41, 6], [0.7, 0.7]], [2.8, 5.6, -31, 318, 14, 0, [3, -36, 9, -16]]],
};
export const HALF = Math.tan(37 * Math.PI / 180), ROW = { duoi: 4, tren: 5 };

/* The house's own outside, as far as its back windows show it: the walls round the yard behind [the way they face, their plane, from, to, how high, their openings [a0, a1, y0, y1]: the
   stair's windows, the way out, the passage's windows, where data/make/plan.py has them; through them one sees the rooms themselves], the yard's ground as far as the pots before the long shed
   (its first side along the wall; how deep it lies: as far under the floor as before the front), the slab before the way out [x0, z0, x1, z1, y] and how many steps go down from it to the west,
   and what each wears at each hour, read off the squares. The shed, the roof over the motorbikes, the steel stair are in the squares. */
export const BACK = {
  walls: [
    ['N', -23.96, -3.2, 3.5, 18.5, [[-0.45, 1.2, 1.36, 3.3], [-0.45, 1.2, 5.36, 7.3]]],
    ['W', 3.5, -36, -23.96, 12.6, [[-26.1, -24.5, 0, 2.97], [-34.4, -31.8, 4.9, 6.7], [-30.2, -27.6, 4.9, 6.7]]],
    ['W', -3.2, -23.96, -17.9, 18.5, []],
  ],
  yard: [[-5.3, -23.96], [3.5, -23.96], [3.5, -37.6], [-5.3, -34.5]], deep: -0.8, slab: [1.55, -27.1, 3.5, -24.0, -0.02], steps: 4,
  paint: { sang: { N: '#aca995', W: '#989a8a', yard: '#8b8c88' }, chieu: { N: '#f7eed8', W: '#fff9ea', yard: '#a6a29d' }, toi: { N: '#6e6250', W: '#685c4b', yard: '#2f2a29' } },
};
