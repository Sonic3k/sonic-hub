/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'tea-station-gardena',
  title: 'Tea Station · Gardena',
  sub: 'quán trà',
  kind: 'Quán trà',
  where: '1610 W Redondo Beach Blvd, Gardena, California',
  years: { from: 2019, to: 2020, start: 2019 },
  /* Sonic Hub names moments on Vietnam's clock; the region's pages read it 14 hours behind all the year (in winter California's stood 15) */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  spots: 'Chỗ ngồi',
  /* two evenings, each at its own table */
  start: '2019-12-28',
  phases: [
    { id: '2019-12-28', from: '2019-12-28', to: '2020-02-08', tick: '28/12', label: '28/12/2019', name: 'Tối 28/12/2019', say: 'mấy hôm sau Giáng sinh, quán còn treo tất đỏ và dây đèn', hours: ['toi'], why: 'anh ngồi lúc 18:24' },
    { id: '2020-02-09', from: '2020-02-09', to: '2020-02-09', tick: '9/2', label: '9/2/2020', name: 'Tối 9/2/2020', say: 'ngồi cạnh cửa kính', hours: ['muon'], why: 'anh ngồi lúc 21:36' },
  ],
  hours: [
    { id: 'toi', from: 0, clock: '18:24', label: 'Tối 18:24', name: 'Tối 28/12/2019, 18:24', say: 'mấy hôm sau Giáng sinh, quán còn treo tất đỏ và dây đèn' },
    { id: 'muon', from: 20, clock: '21:36', label: 'Tối 21:36', name: 'Tối 9/2/2020, 21:36', say: 'ngồi cạnh cửa kính' },
  ],
  intro: 'Hai tối ở quán trà Tea Station, 28/12/2019 và 9/2/2020, mỗi tối một bàn, dựng từ ảnh anh chụp cốc trà. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Quán trà Tea Station ở Gardena: tối 28/12/2019 trước kệ hũ trà vàng còn treo đồ Giáng sinh, tối 9/2/2020 ở bàn cạnh cửa kính mờ.',
  aria: 'Bàn trong quán trà Tea Station ở Gardena, tối 28/12/2019 và 9/2/2020, dựng 3D.',
  plan: PLAN,
};
