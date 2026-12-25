/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'fpt-detech',
  title: 'Trường ĐH FPT, toà Detech',
  sub: 'bên trong trường',
  kind: 'Trường học',
  where: 'Toà nhà Detech, 8 Tôn Thất Thuyết, Hà Nội',
  years: { from: 2008, to: 2012, start: 2009 },
  /* two stretches of days: what his pictures show of the first two years, and of the last one. The border is the day the street outside changes (places/ha-noi/buildings/detech/plan.js: STAGES) */
  start: '2009',
  phases: [
    { id: '2009', from: '2008-04-01', to: '2011-06-30', tick: '2009', label: '2008–2011', name: '2008 – 2011' },
    { id: '2012', from: '2011-07-01', to: '2012-12-31', tick: '2012', label: '2011–2012', name: '2011 – 2012' },
  ],
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng sớm xiên qua cửa sổ cầu thang' },
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng xiên cuối hành lang, đèn trần vẫn bật' },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'ngoài phố tối, trong trường còn đèn' },
  ],
  intro: 'Trường Đại học FPT ở toà Detech, dựng từ ảnh anh chụp trong trường năm 2009, 2010 và 2012: sảnh có bể ca rô và bình hoa ly, phòng dịch vụ sinh viên sau vách kính, cầu thang phía sau nhà, căng tin dài 31 m trên tầng 2, phòng học. Bấm giai đoạn để đổi: 2009 có lớp học và bàn căng tin kê ngang, 2012 có buổi bảo vệ đồ án và bàn kê dọc tường.',
  blurb: 'Sảnh gạch xương cá có bể ca rô, bình hoa ly và bồn cây; vách kính ba sọc cam, xanh lá, xanh dương; cầu thang đá phía sau nhà, căng tin tường cam dài 31 m, phòng tường xanh, phòng 225. Hai giai đoạn: 2008–2011 và 2011–2012.',
  aria: 'Bên trong trường Đại học FPT ở toà nhà Detech, dựng 3D.',
  plan: Object.values(ROOMS),
};
