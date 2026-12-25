/* What lies outside the windows: squares of 74°, each taken from the quarter's own model (data/make/ngoai.mjs) and set up again square to the way it was
   taken, so that from near that spot it looks as it did there: [x, y, z it was taken from, the way it looks (0 the plan's north, 90 east), how far off it stands, and how far it is moved east when it is set up again (the corridor upstairs ends short of the house's west wall)].
   `duoi`: for the ground floor; `tren`: for the floor above. */
export const VIEW = {
  duoi: [[0, 1.6, 15.4, 106, 40], [0, 1.6, 15.4, 180, 40], [0, 1.6, 15.4, 254, 40], [-14, 1.6, -19.5, 0, 20], [-31, 1.6, -6, 270, 12]],
  tren: [[12, 5.6, 14.6, 106, 40], [12, 5.6, 14.6, 180, 40], [12, 5.6, 14.6, 254, 40], [35.6, 5.6, 9.6, 90, 9], [-31, 5.6, 5.6, 270, 12, 20]],
};
export const HALF = Math.tan(37 * Math.PI / 180);
