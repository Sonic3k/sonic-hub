/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'momo-paradise-torrance',
  title: 'Mo-Mo-Paradise · Torrance',
  sub: 'quán lẩu',
  kind: 'Quán ăn',
  where: '21641 S Western Ave, Torrance, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ đứng nhìn',
  hours: [{ id: 'trua', from: 0, clock: '11:43', label: 'Trưa', name: 'Trưa 21/8/2022, 11:43', say: 'lúc nồi lẩu vừa sôi' }],
  intro: 'Bàn lẩu và quầy nước ở Mo-Mo-Paradise trưa 21/8/2022, dựng từ mười một tấm ảnh anh chụp. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Bàn lẩu ở Mo-Mo-Paradise, Torrance, trưa 21/8/2022: nồi hai ngăn đang sôi, khay thịt, đĩa nấm kim châm, và quầy nước.',
  aria: 'Bàn lẩu và quầy nước trong quán Mo-Mo-Paradise ở Torrance trưa 21/8/2022, dựng 3D.',
  plan: PLAN,
};
