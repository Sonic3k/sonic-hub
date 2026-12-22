/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'seven-leaves-torrance',
  title: '7 Leaves Cafe · Torrance',
  sub: 'quán trà ở Torrance',
  kind: 'Quán trà',
  where: '18547 S Western Ave, Torrance, California',
  years: { from: 2020, to: 2021, start: 2021 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PDT) stood 14 hours behind */
  tz: -14,
  /* (clock: between his two afternoons, for the world he goes out into) only the hours his pictures have: 15:38 and 20:14 in July 2020, 17:26 in May 2021. No picture shows a morning */
  hours: [
    { id: 'chieu', from: 5, clock: '16:30', label: 'Chiều', name: 'Chiều', say: 'ánh ngày từ phía trước quán' },
    { id: 'toi', from: 20, label: 'Tối', name: 'Tối', say: 'đèn chụp và đèn trần đều bật' },
  ],
  intro: 'Phòng ngồi của một quán trà ở Torrance, dựng từ sáu tấm ảnh anh chụp: 12/7 và 25/7/2020, lúc ghế còn úp trên bàn, và 9/5/2021, lúc quán đã mở lại chỗ ngồi. Ảnh chỉ thấy một phần quán; quầy, cửa ra vào và mặt trước không có trong ảnh nên để tường trơn.',
  blurb: 'Tường gạch, bức tường kệ gỗ đầy sách, hai chiếc bàn dài, đèn chụp vải: tháng 7/2020 ghế úp trên bàn, tháng 5/2021 có khách ngồi lại.',
  aria: 'Phòng ngồi của một quán trà ở Torrance, dựng 3D.',
  plan: PLAN,
};
