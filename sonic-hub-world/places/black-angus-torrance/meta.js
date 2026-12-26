/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'black-angus-torrance',
  title: 'Black Angus Steakhouse · Torrance',
  sub: 'quán bít tết',
  kind: 'Quán ăn',
  where: '3405 W Carson St, Torrance, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ ngồi',
  /* one evening in five looks at the table, by the clock of his pictures */
  hours: [
    { id: 'h1759', from: 0, clock: '17:59', label: '17:59', name: 'Tối 28/5/2022, 17:59', say: 'lúc vừa ngồi vào bàn' },
    { id: 'h1802', from: 18, clock: '18:02', label: '18:02', name: 'Tối 28/5/2022, 18:02', say: 'lúc bánh mì vừa ra' },
    { id: 'h1806', from: 18.08, clock: '18:06', label: '18:06', name: 'Tối 28/5/2022, 18:06', say: 'lúc đĩa rau vừa ra' },
    { id: 'h1827', from: 18.3, clock: '18:27', label: '18:27', name: 'Tối 28/5/2022, 18:27', say: 'lúc đĩa bít tết vừa ra' },
    { id: 'h1900', from: 18.8, clock: '19:00', label: '19:00', name: 'Tối 28/5/2022, 19:00', say: 'lúc bánh ngọt vừa ra' },
  ],
  intro: 'Bàn ăn ở Black Angus Steakhouse tối 28/5/2022, dựng từ mười chín tấm ảnh anh chụp trên bàn: bánh mì, rau, bít tết, bánh ngọt. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Bàn ăn ở Black Angus Steakhouse, Torrance, tối 28/5/2022: bánh mì lúc 18:02, đĩa rau, đĩa bít tết với nấm và khoai nướng, bánh ngọt lúc 19:00.',
  aria: 'Bàn ăn trong quán Black Angus Steakhouse ở Torrance tối 28/5/2022, dựng 3D.',
  plan: PLAN,
};
