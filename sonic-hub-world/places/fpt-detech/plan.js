/* The inside of the FPT University at toà nhà Detech, 2008–2012, in numbers. Metres; x runs east along the front, z south
   towards the street, y up from the ground floor; nought is the middle of the front of the checkered basin in the hall. The
   front looks 18.5° east of south: the plan's north lies that much west of the compass's.
   MEASURED (data/EVIDENCE.md) on nine pictures of 28 April 2009: the hall, the head of the corridor behind it, the yellow door off
   that corridor; on one of 22 April: the stair hall. Each other room is as big as its own pictures say; WHERE it lies
   in the building is guessed.

        north                                          ▲ −z
     ┌──────────────┬─ 1.9 m ─┬──────────┐
     │ green room   │         │ cream    │                                    upstairs (y 4): the stair's head → the canteen →
     │ (2010; the   │         │ room     │                                    the corridor of the classrooms → room 225
     │ defence 2012)│         │ 22/4/2009│
   ──┴──[door]──────┴─────────┴──[door]──┴───────────── corridor ──┐
     window                                    painting on the wall│
              ┌ students' ┬─────  HALL  ─────┬ glass rooms ┐       │
              │ office    │ beds · basin ·   │             ├───────┴──┐
              ├───────────┤ beds             ├─────────────┤ way round├──────────┐
              │ waiting   │      way in      │ office      │ (glass)  │ stair    │
              └───────────┴──[ porch ]───────┴─────────────┴──────────┴──hall ───┘
                                   street                                          ▼ +z */
export const UP = 4;                                                               // the floor above
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
/** the rooms' floors, for the plan on its card */
export const ROOMS = {
  hall: R(-6.7, -4.74, 7.2, 10.6), office: R(-15.2, -4.9, -6.7, 4.6), wait: R(-15.2, 4.6, -4.2, 12.95), corridor: R(-27.55, -7.3, 8.6, -4.9), cream: R(-12.9, -15.9, -8.3, -7.45), green: R(-22.2, -13.5, -13.1, -7.45),
  east: R(7.2, -4.9, 12, 4.3), desks: R(4.2, 5.86, 12, 12.95), way: R(12, 9.88, 22.8, 12.95), stair: R(22.8, 6.2, 33.95, 12.95),
};
/** where he is put when a room is picked from the list: x, y, z, heading (0 = the plan's north, 90 = east), pitch */
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [0, 1.52, 9.3, 0, -4] },
  'sanh': { name: 'Sảnh, bể hoa ly', pose: [-2.35, 1.52, 1.35, 62, -14] },
  'dich-vu': { name: 'Phòng dịch vụ sinh viên', pose: [-7.25, 1.52, -0.4, 246, -8] },
  'hanh-lang': { name: 'Hành lang tầng trệt', pose: [2.6, 1.52, -6.1, 270, -3] },
  'phong-kem': { name: 'Phòng tường kem', pose: [-9.7, 1.52, -8.6, 346, -7] },
  'phong-xanh': { name: 'Phòng tường xanh', pose: [-13.72, 1.52, -10.42, 273, -7] },
  'cau-thang': { name: 'Sảnh cầu thang', pose: [23.7, 1.52, 9.0, 92, -4] },
  'cang-tin': { name: 'Căng tin (tầng 2)', pose: [9.0, 5.52, 5.6, 108, -6] },
  'hanh-lang-tren': { name: 'Hành lang lớp học (tầng 2)', pose: [7.5, 5.52, 5.6, 270, -3] },
  'phong-225': { name: 'Phòng 225', pose: [7.7, 5.52, 7.9, 254, -9] },
};
/** what answers a touch: x, y, z, how near; [phase] where a thing is there in one of them only */
export const DOTS = {
  'cua-truong': [0, 1.25, 12.3, 0.6], 'hoa-ly': [0.02, 1.12, -1.42, 0.5], 'bang-chao': [1.75, 1.55, -4.62, 0.5], 'mo-hinh': [-0.45, 0.98, -4.2, 0.4], 'tranh': [-0.6, 1.6, -4.95, 0.6], 'quay': [-10.0, 1.3, 1.35, 0.5],
  'phong-kem': [-11.2, 1.75, -15.2, 0.6], 'phong-xanh': [-21.7, 1.7, -9.9, 0.7], 'cau-thang': [29.2, 1.3, 11.6, 0.5], 'phong-225': [-0.9, 5.7, 10.1, 0.7], 'cang-tin': [22.4, 5.7, 10.6, 0.6], 'hanh-lang': [-8.7, 5.6, 5.6, 0.6],
};
/** the height of what he stands on at (x, z), his feet at y: the ground floor, the steps before the door, the stair in two flights, the floor above */
export function floor(x, z, y) {
  if (x >= 29.4 && z >= 11 && y < 3.6) return x < 31.8 ? 1.46 * Math.min(1, Math.max(0, (x - 29.4) / 2.4 + 0.06)) : 1.46;
  if (x >= 32.3 && z >= 6.95 && z < 11 && y > 0.9) return Math.min(UP, 1.46 + 2.54 * Math.min(1, (11 - z) / 4.05 + 0.04));
  if (y > 2.9) return UP;
  return z > 14.2 ? -0.16 * Math.min(5, Math.ceil((z - 14.2) / 0.33)) : 0;
}
