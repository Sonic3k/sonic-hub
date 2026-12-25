/* The inside of the FPT University at toà nhà Detech, 2008–2012, in numbers. Metres; x runs east along the front, z south
   towards the street, y up from the ground floor; nought is the middle of the front of the checkered basin in the hall. The
   front looks 8.8° west of south: the plan's north lies that much east of the compass's.
   MEASURED (data/EVIDENCE.md): the hall, the head of the corridor behind it, the yellow door off that corridor (nine pictures of
   28 April 2009); the stair hall and the stair (two of 22 April 2009), which stand in the square block behind the house (pictures from
   the air); the canteen from the street's windows to the glass door by the stair (two of 28 February 2012, one of 13 February
   2009). Each other room is as big as its own pictures say; how one goes from the hall to the stair is guessed.

                                    ┌ passage ┐                                 upstairs (y 4): the stair comes up behind the
                             ┌──────┴─┬───────┴────────┐                        glass door at the north end of the canteen; the
                             │ stair  │  stair hall    ╞═ the school's          canteen runs over the hall to the street, 31 m;
        north ▲ −z           │        │  way out ◄     │  glass doors ┐         the corridor to 225 leaves it on the west, one to
     ┌──────────────┬────────┼────────┴────────────────┘              │         rooms 210–214 on the east
     │ green room   │ cream  │                          corridor north, wall painting
   ──┴──[door]──────┴─[door]─┴──────────── corridor behind the hall ───┘
              ┌ students' ┬─────  HALL  ─────┬ glass rooms ┐
              │ office    │ beds · basin ·   │             │
              ├───────────┤ beds             ├─────────────┴─── corridor east ──
              │ waiting   │      way in      │ office      │
              └───────────┴──[ porch ]───────┴─────────────┘
                                   street                    ▼ +z */
export const UP = 4;                                                               // the floor above
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
/** the ground floor's rooms, for the plan on its card */
export const ROOMS = {
  hall: R(-6.7, -4.74, 7.2, 10.6), office: R(-15.2, -4.9, -6.7, 4.6), wait: R(-15.2, 4.6, -4.2, 12.95), corridor: R(-32.2, -7.3, 14.2, -4.9), cream: R(-12.9, -15.9, -8.3, -7.45), green: R(-22.2, -13.5, -13.1, -7.45),
  east: R(7.2, -4.9, 12, 3.85), desks: R(4.2, 5.86, 12, 12.95), way: R(7.2, 3.85, 27.8, 5.86), north: R(11.8, -20.96, 14.2, -7.3), pass: R(8.5, -23.66, 14.2, -20.96), stairhall: R(1.9, -26.7, 8.5, -16.6), stair: R(-2.85, -23.66, 1.9, -17.9),
};
/** where he is put when a room is picked from the list: x, y, z, heading (0 = the plan's north, 90 = east), pitch */
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [0, 1.52, 9.3, 0, -4] },
  'sanh': { name: 'Sảnh, bể hoa ly', pose: [-2.35, 1.52, 1.35, 62, -14] },
  'dich-vu': { name: 'Phòng dịch vụ sinh viên', pose: [-7.25, 1.52, -0.4, 246, -8] },
  'hanh-lang': { name: 'Hành lang tầng 1', pose: [2.6, 1.52, -6.1, 270, -3] },
  'phong-kem': { name: 'Phòng tường kem', pose: [-9.7, 1.52, -8.6, 346, -7] },
  'phong-xanh': { name: 'Phòng tường xanh', pose: [-13.72, 1.52, -10.42, 273, -7] },
  'tranh-tuong': { name: 'Hành lang có tranh tường', pose: [12.75, 1.52, -9.4, 12, -2] },
  'cau-thang': { name: 'Sảnh cầu thang', pose: [10.3, 1.52, -22.36, 264, -3] },
  'dau-thang': { name: 'Đầu cầu thang (tầng 2)', pose: [5.75, 5.52, -18.75, 338, -4] },
  'cang-tin': { name: 'Căng tin (tầng 2)', pose: [6.9, 5.52, 6.9, 350, -6] },
  'cang-tin-pho': { name: 'Căng tin, nhìn ra phố', pose: [5.95, 5.52, -14.2, 173, -5] },
  'hanh-lang-tren': { name: 'Hành lang lớp học (tầng 2)', pose: [3.3, 5.52, 4.4, 269, -3] },
  'hanh-lang-dong': { name: 'Hành lang phía đông (tầng 2)', pose: [10.1, 5.52, 4.75, 90, -3] },
  'phong-225': { name: 'Phòng 225', pose: [3.05, 5.52, 6.7, 256, -8] },
};
/** what answers a touch: x, y, z, how near; [phase] where a thing is there in one of them only */
export const DOTS = {
  'cua-truong': [0, 1.25, 12.3, 0.6], 'hoa-ly': [0.02, 1.12, -1.42, 0.5], 'bang-chao': [1.75, 1.55, -4.62, 0.5], 'mo-hinh': [-0.35, 0.98, -4.2, 0.4], 'tranh': [14.05, 1.6, -14.1, 0.7], 'quay': [-10.0, 1.3, 1.35, 0.5],
  'phong-kem': [-11.2, 1.75, -15.2, 0.6], 'phong-xanh': [-21.7, 1.7, -9.9, 0.7], 'cau-thang': [1.25, 1.15, -22.75, 0.6], 'dau-thang': [5.62, 5.5, -17.85, 0.5], 'phong-225': [-5.35, 5.7, 8.6, 0.7], 'cang-tin': [3.1, 5.65, -4.35, 0.5], 'hanh-lang': [-4.6, 5.6, 4.4, 0.6],
};
/** the height of what he stands on at (x, z), his feet at y: the ground floor, the steps before the door, the stair in three flights round its core, the floor above */
export function floor(x, z, y) {
  if (x > -2.9 && x < 1.3 && z > -23.7 && z < -17.85) {
    const T = UP / 3, k = t => T * Math.min(1, Math.max(0, t + 0.06));
    if (z < -22) return x < -1.2 ? T : k((1.3 - x) / 2.5);                          // west along the outer wall, the first landing
    if (z > -19.56) return 2 * T + (x < -1.2 ? 0 : k((x + 1.2) / 2.5));             // the second landing, east and up
    return T + k((z + 22) / 2.44);                                                 // south
  }
  if (y > 2.9) return UP;
  return z > 14.2 ? -0.16 * Math.min(5, Math.ceil((z - 14.2) / 0.33)) : 0;
}
