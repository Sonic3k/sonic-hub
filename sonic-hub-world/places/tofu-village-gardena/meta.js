/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'tofu-village-gardena',
  title: 'Tofu Village · Gardena',
  sub: 'quán đậu phụ hầm',
  kind: 'Quán ăn',
  where: '15128 S Western Ave, Gardena, California',
  years: { from: 2021, to: 2021, start: 2021 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ ngồi',
  hours: [{ id: 'trua', from: 0, clock: '13:23', label: 'Trưa', name: 'Trưa 10/5/2021, 13:23', say: 'lúc nồi đậu phụ vừa ra' }],
  intro: 'Bàn ăn ở quán Tofu Village trưa 10/5/2021, dựng từ năm tấm ảnh anh chụp. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Bàn ăn ở quán Tofu Village, Gardena, trưa 10/5/2021: nồi đậu phụ hầm cay, bát đá cơm gạo tím, sáu đĩa món kèm.',
  aria: 'Bàn ăn trong quán Tofu Village ở Gardena trưa 10/5/2021, dựng 3D.',
  plan: PLAN,
};
