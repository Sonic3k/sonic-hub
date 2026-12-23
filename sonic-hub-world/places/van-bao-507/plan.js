/* The plan of flat 507. Metres; x runs east, z runs south (its own north is 28° east of the compass's: the evening sun of
   9 June 2013 through the balcony door says so), y up; the origin is the inner north-west corner of the living room, on
   the floor. Measured in December 2026 from the two walk-through videos of 9/6/2013 and the photographs of 2009–2013:
   the camera's place in every frame was worked out together with the rooms' sizes, and the shapes were then drawn from the
   very same spots and laid beside the frames (EVIDENCE.md says how, with what rulers, and what is left as a guess).

          ▲ the gallery runs north from the front door, along the west face of the block: 506, the stair …
        ┌─[door]─┬──────────────────────┬──┬─────────────────────┐
   west │        ╎  LIVING   sofa N     │  │ PARENTS   bed N     │door  balcony
   balc.│        ╎          TV on the E │  │ (niche)             │      in its cage,
        │ [tank] █ water                ├──┤       desk S        │window over the street
        ├────────┼────[ opening ]───────┴D1┴──────────────────────┴──┐
        │washing │ KITCHEN      ┃ his      ║ bookshelf █ piano       │ wide
        ├──[d]───┤ table W      ┃ corner   ║ his sister's            │ window
        │ bath   │ counter E    ┃ bed desk ║ bed · desk              │
        └─[win]──┴──[door]──────┸──[win]═══╩═[win]───────────[win]───┘   ← one straight south face
                 └ LOGGIA ───────┘
*/
export const H = 2.6;                 // floor to ceiling
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
/** each room's floor (inner faces) */
export const ROOMS = {
  living: R(0, 0, 5.5, 2.86), lobby: R(5.5, 1.87, 6.3, 2.86), niche: R(5.62, 0, 6.42, 1.77), parents: R(6.42, 0, 10.25, 2.86), kitchen: R(1.72, 3.0, 4.22, 6.1), big: R(4.36, 3.0, 11.4, 6.1),
  alcove: R(0, 3.0, 1.55, 4.5), bath: R(0, 4.6, 1.55, 6.1), loggia: R(1.72, 6.32, 5.02, 7.4), westBalcony: R(-1.2, 0.1, -0.22, 2.8), cage: R(10.47, 0.08, 11.4, 2.78),
};
/** where each room is entered when picked from the list: x, y, z, heading (0 = north, 90 = east), pitch */
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [0.72, 1.52, 0.62, 128, -5] },
  'phong-khach': { name: 'Phòng khách', pose: [1.05, 1.52, 2.0, 74, -6] },
  'goc-may-tinh': { name: 'Góc máy tính', pose: [5.62, 1.45, 3.86, 268, -17] },
  'phong-lon': { name: 'Phòng lớn', pose: [7.1, 1.52, 3.62, 98, -7] },
  'bep': { name: 'Bếp', pose: [3.05, 1.52, 2.35, 178, -8] },
  'cho-giat': { name: 'Chỗ giặt, nhà tắm', pose: [2.1, 1.52, 3.55, 262, -12] },
  'lo-gia': { name: 'Lô gia', pose: [2.6, 1.52, 6.85, 98, -8] },
  'phong-bo-me': { name: 'Phòng bố mẹ', pose: [6.95, 1.52, 2.4, 62, -9] },
  'ban-cong-dong': { name: 'Ban công phòng bố mẹ', pose: [10.86, 1.52, 0.55, 108, -16] },
  'ban-cong': { name: 'Ban công', pose: [-0.55, 1.52, 1.75, 282, -8] },
};
/** what glows or answers a touch */
export const DOTS = {
  'door507': [0.65, 1.12, 0.16, 0.45], 'fish': [0.89, 1.3, 2.62, 0.45], 'dilac': [5.28, 1.02, 1.6, 0.28], 'tv': [5.2, 0.9, 1.0, 0.36], 'pc': [4.72, 0.95, 3.55, 0.36], 'window': [5.86, 1.55, 6.02, 0.4], 'globe': [6.52, 2.12, 5.05, 0.3],
  'fridge': [2.46, 1.3, 5.25, 0.4], 'piano': [9.8, 0.92, 3.62, 0.5], 'books': [7.55, 1.45, 3.36, 0.5], 'phone': [8.62, 0.66, 0.3, 0.25], 'altar': [5.1, 1.92, 0.3, 0.3], 'wash': [4.2, 1.65, 6.74, 0.4], 'street': [11.36, 1.3, 1.5, 0.4],
};
/** … and where a thing stood in another set of rooms than 2013's: the Buddha by the front door until he moved to the television,
    the silver refrigerator at the near end of the counter; null: not there */
const SILVER = [3.55, 1.12, 3.32], CORNER = [1.69, 0.82, 0.27];
export const DOTS_OF = { 2008: { dilac: null, fridge: SILVER }, 2009: { dilac: CORNER, fridge: SILVER }, 2012: { dilac: CORNER, fridge: SILVER } };
