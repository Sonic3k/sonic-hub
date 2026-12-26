/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'lees-tofu-gardena',
  title: 'Lee\'s Tofu · Gardena',
  sub: 'quán đậu phụ hầm',
  kind: 'Quán ăn',
  where: '1743 W Redondo Beach Blvd, Gardena, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ ngồi',
  hours: [{ id: 'toi', from: 0, clock: '19:56', label: 'Tối', name: 'Tối 17/4/2022, 19:56', say: 'lúc nồi đậu phụ còn sôi' }],
  intro: 'Bàn ăn ở quán Lee\'s Tofu tối 17/4/2022, dựng từ sáu tấm ảnh anh chụp mặt bàn. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Bàn ăn ở quán Lee\'s Tofu, Gardena, tối 17/4/2022: nồi đậu phụ có trứng, hai bát đá cơm trắng, năm đĩa món kèm.',
  aria: 'Bàn ăn trong quán Lee\'s Tofu ở Gardena tối 17/4/2022, dựng 3D.',
  plan: PLAN,
};
