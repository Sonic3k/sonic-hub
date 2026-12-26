/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'gong-cha-gardena',
  title: 'Gong Cha · Gardena',
  sub: 'quán trà',
  kind: 'Quán trà',
  where: '18203 S Western Ave, Gardena, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  spots: 'Chỗ đứng',
  hours: [{ id: 'chieu', from: 0, clock: '18:18', label: 'Chiều', name: 'Chiều 5/4/2022, 18:18', say: 'lúc nắng chiều chiếu thẳng vào quán' }],
  intro: 'Quán trà Gong Cha trên S Western Ave chiều 5/4/2022, dựng từ hai tấm ảnh anh chụp lúc nắng xuống thấp chiếu thẳng vào cửa.',
  blurb: 'Quán trà Gong Cha ở Gardena chiều 5/4/2022: bức tường hoa hồng, ghế sắt đỏ, vệt nắng dài trên sàn đá.',
  aria: 'Quán trà Gong Cha ở Gardena chiều 5/4/2022, dựng 3D.',
  plan: PLAN,
};
