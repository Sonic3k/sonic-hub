/* What lies outside the windows: squares of 74°, each taken from the quarter's own model (data/make/ngoai.mjs) and set up again square to the way it was
   taken, so that from near that spot it looks as it did there: [x, y, z it was taken from, the way it looks (0 the plan's north, 90 east), how far off it stands, how far it is
   moved east when it is set up again (where the model outside is shorter than the house was), where he must stand for it to show: x0, z0, x1, z1].
   `duoi`: for the ground floor; `tren`: for the floor above. In their files they lie four and five in a row. */
export const VIEW = {
  duoi: [[0, 1.6, 15.4, 106, 40], [0, 1.6, 15.4, 180, 40], [0, 1.6, 15.4, 254, 40], [-14, 1.6, -19.5, 0, 20, 0, [-33, -17, -7, 14]], [-32.7, 1.6, -6, 270, 12], [-1.6, 1.6, -25.3, 270, 8, 4.4, [-3, -27, 15, -16]], [-1.2, 2.4, -25.2, 0, 14, 1.5, [-3, -27, 15, -16]]],
  tren: [[3, 5.6, 14.6, 106, 40], [3, 5.6, 14.6, 180, 40], [3, 5.6, 14.6, 254, 40], [4.6, 5.6, -36.6, 0, 12], [-1.6, 5.6, -31, 270, 9, 4.6, [3, -36, 9, -16]], [-1.2, 6.6, -25.2, 0, 14, 1.5, [-3, -24, 9, -16]], [-32.7, 5.6, 4.4, 270, 12], [35.6, 5.6, 4.75, 90, 9, 4.6], [-1.6, 5.6, -31, 318, 14, 4.6, [3, -36, 9, -16]]],
};
export const HALF = Math.tan(37 * Math.PI / 180), ROW = { duoi: 4, tren: 5 };

/* The house's own outside, as far as its back windows show it: the walls round the yard behind [the way they face, their plane, from, to, how high, their openings [a0, a1, y0, y1]: the
   stair's windows, the way out, the passage's windows, where data/make/plan.py has them; through them one sees the rooms themselves], the yard's ground (the first side of each piece along a wall, how deep it lies), the
   slab before the way out [x0, z0, x1, z1, y], the neighbour's low house beyond the yard (its wall, how high; its tin roof), and what each wears at each hour, read off the squares. */
export const BACK = {
  walls: [
    ['N', -23.96, -3.2, 3.5, 15, [[-0.45, 1.2, 1.36, 3.3], [-0.45, 1.2, 5.36, 7.3]]],
    ['W', 3.5, -36, -23.96, 12, [[-26.1, -24.5, 0, 2.97], [-34.4, -31.8, 4.9, 6.7], [-30.2, -27.6, 4.9, 6.7]]],
    ['W', -3.2, -23.96, -17.9, 15, []], ['N', -17.9, -32.5, -3.2, 12, []],
  ],
  yard: [[[-6, -23.96], [3.5, -23.96], [3.5, -34.9], [-6, -32.2]], [[-32.5, -17.9], [-3.2, -17.9], [-3.2, -23.96], [-32.5, -23.96]]], deep: -0.32, slab: [0.9, -26.7, 3.5, -24.1, -0.02],
  fence: [[-6, -32.2], [3.5, -34.9], 1.75], roof: [[[-6, -32.2], [3.5, -34.9], [3.5, -45.3], [-6, -43]], [[3.5, -36.05], [14, -36.05], [14, -47.9], [3.5, -45.3]]],
  paint: { sang: { N: '#ddd6be', W: '#a1a394', yard: '#80878a', fence: '#606361', roof: '#8b4d47' }, chieu: { N: '#f0e7d0', W: '#fbf3de', yard: '#aea8a1', fence: '#787570', roof: '#713d3c' }, toi: { N: '#796b59', W: '#736654', yard: '#35302e', fence: '#342f2c', roof: '#231010' } },
};
