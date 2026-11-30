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
  years: { from: 2005, to: 2012, start: 2007 },
  /* the hours of the day it can be seen at; `from` is the hour of the clock each begins at (for ?at=…) */
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 6:45', name: 'Sáng, 6:45', say: 'nắng sớm phía cuối dãy nhà' },
    { id: 'chieu', from: 12, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng xiên vào lô gia và cửa sổ phòng lớn' },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'đèn bật, màn hình sáng' },
  ],
  hour: 'chieu',                       // the hour it opens on
  intro: 'Dựng lại từ hai video quay nhà tháng 6/2013 và ảnh chụp ở nhà 2009–2013 trong kho Sonic Hub. Máy tính và điện thoại đổi theo năm, đúng ngày tháng ghi ở mục Máy tính.',
  /* for the list of places */
  blurb: 'Căn hộ tập thể tầng 5, cuối hành lang: phòng khách có bể cá và tượng Di Lặc, góc máy tính, phòng có đàn piano, bếp, lô gia. Máy tính, điện thoại, tivi đổi theo năm.',
  aria: 'Căn 507 dựng 3D.',
  /* its rooms as rectangles on the ground (real metres; x east, z south), drawn as the plan on its card */
  plan: [ROOMS.living, ROOMS.lobby, ROOMS.niche, ROOMS.parents, ROOMS.kitchen, ROOMS.big, ROOMS.alcove, ROOMS.bath, ROOMS.loggia, ROOMS.westBalcony, ROOMS.cage],
};
