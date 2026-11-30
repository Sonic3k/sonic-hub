/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'pho-hue-oi',
  title: 'Phở Huế Ơi',
  sub: 'quán phở ở Redondo Beach',
  kind: 'Quán ăn',
  where: '4051 Inglewood Ave, Redondo Beach, California',
  /* his years in the South Bay; it opens on the year of the photographs */
  years: { from: 2019, to: 2022, start: 2021 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* the three hours of the South Bay world (the same ids and hours: a place entered from the world keeps its hour) */
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 11:00', name: 'Sáng, 11:00', say: 'quán vừa mở, nắng còn ở phía đông' },
    { id: 'chieu', from: 16, label: 'Chiều 14:40', name: 'Chiều 14/8/2021, 14:40', say: 'lúc anh ngồi ở bàn này chờ phở' },
    { id: 'toi', from: 20, label: 'Tối 20:00', name: 'Tối, 20:00', say: 'đèn bật, ngoài bãi xe đã tối' },
  ],
  intro: 'Phòng ăn của quán Phở Huế Ơi trong khu cửa hàng có Vons trên Inglewood Ave. Dựng từ 27 tấm ảnh anh chụp chiều 14/8/2021 ở một bàn sát băng ghế đỏ: bức tường ốp gỗ cũ có tên quán, bàn ghế, đồ trên bàn, dãy kính nhìn ra bãi xe. Những chỗ ảnh không chụp tới là đoán, ghi rõ ở mục Thật và đoán.',
  blurb: 'Quán phở anh hay ghé ở Redondo Beach: tường gỗ cũ nhiều màu, băng ghế đỏ, bàn vân gỗ xám, rổ thìa đũa và khay tương ớt, kính nhìn ra bãi xe và mấy chiếc ô đỏ ngoài hiên.',
  aria: 'Phòng ăn quán Phở Huế Ơi ở Redondo Beach, dựng 3D.',
  plan: PLAN,
};
