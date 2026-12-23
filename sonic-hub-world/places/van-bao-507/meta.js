/* What the site needs to know about this place before any of it is built: its name, its years, its hours, its rooms
   on a plan. Read by the build (to write the page and the list of places) and by the place itself. Data only. */
import { ROOMS } from './plan.js';

export default {
  id: 'van-bao-507',
  title: 'Nhà Vạn Bảo',
  sub: 'căn 507 · tầng 5',
  kind: 'Nhà',
  where: 'Khu tập thể Vạn Bảo, Hà Nội',
  /* the years it can be seen in, and the one it opens on */
  years: { from: 2005, to: 2013, start: 2013 },
  /* the hours of the day it can be seen at; `from` is the hour of the clock each begins at (for ?at=…) */
  hours: [
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng xiên qua cửa ban công', clock: [18, 5] },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'đèn bật, màn hình sáng', clock: [21, 0] },
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng sớm vào phía phố', clock: [7, 45] },
  ],
  intro: 'Dựng lại từ hai video quay nhà tháng 6/2013 và ảnh chụp ở nhà từ 2008. Kéo thanh năm để xem đồ đạc từng thời; máy tính và điện thoại đổi đúng ngày tháng ghi ở mục Máy tính. Đi tới cửa là ra hành lang.',
  /* for the list of places */
  blurb: 'Căn hộ tập thể tầng 5, cuối hành lang: phòng khách có bể cá và tượng Di Lặc, góc máy tính, phòng có đàn piano, bếp, lô gia. Đồ đạc, tivi, máy tính đổi theo năm; cửa nhà mở ra hành lang khu tập thể.',
  aria: 'Căn 507 dựng 3D.',
  /* its rooms as rectangles on the ground (real metres; x east, z south), drawn as the plan on its card */
  plan: [ROOMS.living, ROOMS.lobby, ROOMS.niche, ROOMS.parents, ROOMS.kitchen, ROOMS.big, ROOMS.alcove, ROOMS.bath, ROOMS.loggia, ROOMS.westBalcony, ROOMS.cage],
};
