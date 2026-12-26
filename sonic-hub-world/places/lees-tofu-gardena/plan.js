/* Lee's Tofu, 1743 W Redondo Beach Blvd, Gardena, 17/4/2022, 19:56: measured in December 2026 in two of his six pictures of the table (EVIDENCE.md). Metres. His telephone was at x 0, z 0, 32 cm over the table;
   heading 0 looks across the table (−z), +x to his right. Scale: the table taken as 30 by 24 inches; the printed sheet before him is then 14 inches wide, the steel bowls 12 cm.
   NOT SEEN: the room. His pictures look down on the table: past its edges there is a strip of floor, and those who sat with him. It is left dark (engine/eatery.js: darkness). */
export const EYE = [0, 1.07, 0];
export const TABLE = { x0: -0.236, x1: 0.526, z0: -0.529, z1: 0.081, h: 0.75 }, NEXT = { x0: -1.020, x1: -0.258, z0: -0.566, z1: 0.044 };
export const PLAN = [{ x0: -1.6, z0: -1.7, x1: 1.5, z1: 0.7 }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [...EYE, 2, -60] },
  'noi-dau-phu': { name: 'Nồi đậu phụ', pose: [0.03, 1.02, 0.03, 356, -62] },
};
