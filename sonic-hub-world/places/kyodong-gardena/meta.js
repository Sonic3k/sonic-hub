/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'kyodong-gardena',
  title: 'KyoDong Noodles · Gardena',
  sub: 'quán mì',
  kind: 'Quán ăn',
  where: '15410 S Western Ave, Gardena, California',
  years: { from: 2021, to: 2021, start: 2021 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ ngồi',
  /* two visits, a tray each, each at its own hour */
  start: '2021-05-02',
  phases: [
    { id: '2021-05-02', from: '2021-05-02', to: '2021-05-26', tick: '2/5', label: '2/5/2021', name: 'Chiều 2/5/2021', say: 'hộp cơm bò xào súp lơ', hours: ['chieu'], why: 'anh ăn lúc 14:28' },
    { id: '2021-05-27', from: '2021-05-27', to: '2021-05-27', tick: '27/5', label: '27/5/2021', name: 'Tối 27/5/2021', say: 'tô mì tương đen', hours: ['toi'], why: 'anh ăn lúc 18:59' },
  ],
  hours: [
    { id: 'chieu', from: 0, clock: '14:28', label: 'Chiều', name: 'Chiều 2/5/2021, 14:28', say: 'hộp cơm bò xào súp lơ' },
    { id: 'toi', from: 17, clock: '18:59', label: 'Tối', name: 'Tối 27/5/2021, 18:59', say: 'tô mì tương đen' },
  ],
  intro: 'Hai khay ăn ở quán KyoDong Noodles, 2/5 và 27/5/2021, mỗi khay dựng từ một tấm ảnh anh chụp. Ảnh chỉ thấy mặt bàn nên quanh đó để tối.',
  blurb: 'Hai lần ghé quán KyoDong Noodles, Gardena, tháng 5/2021: hộp cơm bò xào súp lơ và tô mì tương đen.',
  aria: 'Khay ăn trên bàn quán KyoDong Noodles ở Gardena tháng 5/2021, dựng 3D.',
  plan: PLAN,
};
