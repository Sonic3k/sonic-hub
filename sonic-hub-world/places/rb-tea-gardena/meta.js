/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'rb-tea-gardena',
  title: 'R&B Tea · Gardena',
  sub: 'quán trà',
  kind: 'Quán trà',
  where: '1847 W Redondo Beach Blvd, Gardena, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  spots: 'Chỗ đứng',
  hours: [{ id: 'trua', from: 0, clock: '13:36', label: 'Trưa', name: 'Trưa 6/4/2022, 13:36', say: 'lúc anh vào quán' }],
  intro: 'Quán trà R&B Tea trưa 6/4/2022, dựng từ hai tấm ảnh anh chụp lúc vừa bước vào.',
  blurb: 'Quán trà R&B Tea ở Gardena trưa 6/4/2022: tường lá xanh, trần đen, kệ gỗ dọc cửa kính, chậu lan trắng.',
  aria: 'Quán trà R&B Tea ở Gardena trưa 6/4/2022, dựng 3D.',
  plan: PLAN,
};
