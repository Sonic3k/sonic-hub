/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'cau-thang-3',
  title: 'Nhà ở cầu thang 3',
  sub: 'nhà 222C · tháng 9/2010',
  kind: 'Nhà',
  where: 'Nhà 222C, ngõ 260 Đội Cấn, Hà Nội',
  /* one evening: 12 September 2010 */
  years: { from: 2010, to: 2010, start: 2010 },
  hours: [
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'đèn tuýp bật, bánh bày trên chiếu báo', clock: [21, 0] },
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'trời nhá nhem, đèn vừa bật', clock: [18, 5] },
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'sáng từ phía lô gia hắt vào', clock: [7, 45] },
  ],
  intro: 'Căn nhà bày như tối 12/9/2010, dựng lại từ ảnh anh chụp ở đó từ 2008 tới 2010. Tường, tủ, sàn đo theo ảnh; chỗ ảnh không chụp tới thì ghi ở mục "Thật và đoán". Đi tới cửa sắt là xuống cầu thang.',
  /* for the list of places */
  blurb: 'Căn hộ ở cầu thang 3 nhà 222C, bày như tối 12/9/2010: tủ tường có tivi, hai cây đàn phím, phản trải chiếu, bánh sinh nhật trên mấy tờ báo trải sàn, phòng trong, lô gia. Cửa mở ra ngõ trước nhà.',
  aria: 'Căn nhà ở cầu thang 3 nhà 222C tối 12/9/2010, dựng 3D.',
  /* its rooms as rectangles on the ground (metres; x east, z south) */
  plan: [ROOMS.hall, ROOMS.living, ROOMS.back, ROOMS.loggia],
};
