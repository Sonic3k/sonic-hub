/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'shin-sen-gumi-yakitori',
  title: 'Shin-Sen-Gumi Yakitori · Gardena',
  sub: 'quán đồ nướng Nhật',
  kind: 'Quán ăn',
  where: '18517 S Western Ave, Gardena, California',
  years: { from: 2021, to: 2021, start: 2021 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ ngồi',
  hours: [{ id: 'trua', from: 0, clock: '13:24', label: 'Trưa', name: 'Trưa 6/5/2021, 13:24', say: 'bữa trưa ở bàn ngoài trời' }],
  intro: 'Khay cơm trưa ở bàn ngoài trời của quán Shin-Sen-Gumi Yakitori, 6/5/2021, dựng từ tấm ảnh anh chụp. Ảnh chỉ thấy mặt bàn nên quanh đó để tối.',
  blurb: 'Khay cơm trưa ở quán Shin-Sen-Gumi Yakitori, Gardena, 6/5/2021: cốt lết chiên xù, cơm, canh miso, xa lát, khoai tây nghiền.',
  aria: 'Khay cơm trưa trên bàn ngoài trời của quán Shin-Sen-Gumi Yakitori ở Gardena trưa 6/5/2021, dựng 3D.',
  plan: PLAN,
};
