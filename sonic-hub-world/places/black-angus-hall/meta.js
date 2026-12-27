/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'black-angus-hall',
  title: 'Black Angus Steakhouse · Torrance',
  sub: 'sảnh chờ',
  kind: 'Quán ăn',
  where: '3405 W Carson St, Torrance, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  spots: 'Chỗ đứng',
  hours: [{ id: 'chieu', from: 0, clock: '17:34', label: 'Chiều', name: 'Chiều 28/5/2022, 17:34', say: 'lúc chờ xếp bàn' }],
  intro: 'Sảnh chờ của Black Angus Steakhouse chiều 28/5/2022, dựng từ hai đoạn phim anh quay lúc 17:34 và 17:42: quầy đón khách, dãy ghế đỏ, vách kính và quầy bar. Đi qua cạnh bục gỗ là vào bàn ăn.',
  blurb: 'Sảnh chờ của Black Angus Steakhouse, Torrance, chiều 28/5/2022: tường ván thô, quầy đón khách, dãy ghế đỏ, quầy bar sau vách kính.',
  aria: 'Sảnh chờ của quán Black Angus Steakhouse ở Torrance chiều 28/5/2022, dựng 3D.',
  plan: PLAN,
};
