/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'tea-station-gardena',
  title: 'Tea Station · Gardena',
  sub: 'quán trà',
  kind: 'Quán trà',
  where: '1610 W Redondo Beach Blvd, Gardena, California',
  years: { from: 2019, to: 2019, start: 2019 },
  /* Sonic Hub names moments on Vietnam's clock; the region's pages read it 14 hours behind all the year (in winter California's stood 15) */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ ngồi',
  hours: [{ id: 'toi', from: 0, clock: '18:24', label: 'Tối', name: 'Tối 28/12/2019, 18:24', say: 'mấy hôm sau Giáng sinh, quán còn treo tất đỏ và dây đèn' }],
  intro: 'Bàn trong quán trà Tea Station tối 28/12/2019, dựng từ tấm ảnh anh chụp qua cốc trà. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Quán trà Tea Station ở Gardena tối 28/12/2019: kệ hũ trà vàng, tất đỏ và dây đèn Giáng sinh, cốc trà trên bàn.',
  aria: 'Bàn trong quán trà Tea Station ở Gardena tối 28/12/2019, dựng 3D.',
  plan: PLAN,
};
