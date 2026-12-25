/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'cung-thieu-nhi',
  title: 'Cung Thiếu nhi',
  sub: 'phố Lý Thái Tổ',
  kind: 'Nhà văn hoá',
  where: '36–38 Lý Thái Tổ, Hoàn Kiếm, Hà Nội',
  years: { from: 1999, to: 2014, start: 1999 },
  /* one state: the house as it stood before the works that began in November 2015 (EVIDENCE.md) */
  start: 'c1999',
  phases: [{ id: 'c1999', from: '1999-01-01', to: '2014-12-31', tick: '1999–2014', label: '1999–2014', name: 'Trước đợt sửa năm 2015', say: 'lớp vẽ, phòng bóng bàn trên tầng 3' }],
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng lọt qua tấm chắn nắng hoa bê tông', clock: [7, 45] },
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng xiên cuối ngày, trong lớp đã bật đèn', clock: [18, 5] },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'đèn tuýp dọc hành lang', clock: [21, 0] },
  ],
  intro: 'Khối nhà chính của Cung Thiếu nhi Hà Nội: từ sảnh tầng 2 lên cầu thang sau tấm chắn nắng hoa bê tông, dọc hành lang tầng 3 có lớp vẽ và phòng bóng bàn. Khung nhà dựng theo bản vẽ và ảnh, còn đồ đạc trong lớp thời 1999 là đoán.',
  blurb: 'Cầu thang granito sau tấm chắn nắng hoa bê tông, hành lang dài treo tranh, lớp vẽ quây quanh bình hoa và quả, phòng bóng bàn mấy bàn xanh. Đi từ sân lên bằng lối tầng 2.',
  aria: 'Tầng 3 Cung Thiếu nhi Hà Nội dựng 3D.',
  plan: Object.values(ROOMS),
};
