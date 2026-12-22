/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'sushi-sumo-gardena',
  title: 'Sushi Sumo · Gardena',
  sub: 'quầy sushi băng chuyền',
  kind: 'Quán ăn',
  where: '1831 W Redondo Beach Blvd, Gardena, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  /* the one evening his pictures have */
  hours: [{ id: 'toi', from: 0, clock: '19:32', label: 'Tối', name: 'Tối 16/4/2022, 19:32', say: 'lúc anh ngồi ở quầy, băng chuyền đang chạy' }],
  intro: 'Một chỗ ngồi ở quầy sushi băng chuyền tối 16/4/2022, dựng từ ba tấm ảnh và một đoạn quay 9 giây của anh. Đĩa chạy qua đúng thứ tự và tốc độ trong đoạn quay. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Ngồi ở quầy gỗ nhìn băng chuyền chạy qua: gyoza, sushi cuộn, đậu edamame, cốc ống hút, hũ gừng đỏ. Trước mặt có chai sake và đĩa tôm trên đĩa hồng.',
  aria: 'Một chỗ ngồi ở quầy sushi băng chuyền tối 16/4/2022, dựng 3D.',
  plan: PLAN,
};
