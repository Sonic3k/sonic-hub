/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'shin-sen-gumi-gardena',
  title: 'Shin-Sen-Gumi Ramen · Gardena',
  sub: 'quán mì ramen',
  kind: 'Quán ăn',
  where: '2015 W Redondo Beach Blvd, Gardena, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ ngồi',
  hours: [{ id: 'toi', from: 0, clock: '19:23', label: 'Tối', name: 'Tối 11/4/2022, 19:23', say: 'lúc mì vừa ra' }],
  intro: 'Bàn ăn trong quán ramen Shin-Sen-Gumi tối 11/4/2022, dựng từ bảy tấm ảnh anh chụp quanh bàn. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Bàn ăn ở quán ramen Shin-Sen-Gumi, Gardena, tối 11/4/2022: bát mì, vách gỗ, giàn nan tre, đèn rọi trên trần.',
  aria: 'Bàn ăn trong quán ramen Shin-Sen-Gumi ở Gardena tối 11/4/2022, dựng 3D.',
  plan: PLAN,
};
