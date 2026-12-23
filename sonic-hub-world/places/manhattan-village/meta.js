/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'manhattan-village',
  title: 'Manhattan Village',
  sub: 'Manhattan Beach',
  kind: 'Trung tâm mua sắm',
  where: '3200 N Sepulveda Blvd, Manhattan Beach, California',
  spots: 'Chỗ đứng',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  hours: [{ id: 'chieu', from: 0, clock: '15:37', label: 'Chiều', name: 'Chiều 18/9/2022, 15:37', say: '15:37' }],
  intro: 'Dựng từ bảy tấm ảnh anh chụp ngày 18/9/2022, từ 15:36 tới 15:38. Biển hiệu để trống.',
  blurb: 'Dựng từ bảy tấm ảnh anh chụp ngày 18/9/2022.',
  aria: 'Manhattan Village ngày 18/9/2022, dựng 3D.',
  plan: PLAN,
};
