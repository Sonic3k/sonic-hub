/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'nang-huong',
  title: 'Nhà Nàng Hương',
  sub: 'chung cư Nàng Hương · toà CT1',
  kind: 'Nhà',
  where: 'Chung cư Nàng Hương, 583 Nguyễn Trãi, Thanh Xuân, Hà Nội',
  years: { from: 2013, to: 2023, start: 2013 },
  /* what stood in it changed over the years; his pictures say when, in six stretches. The atlas has the same six as the times of the place (atlas/atlas.json): a day picks one */
  phases: [
    { id: 'trong', from: '2013-08-20', to: '2013-11-18', tick: '8/2013', label: '20/8/2013', name: 'Lúc nhận nhà', say: 'nhà trống, còn vách nan và rèm của chủ cũ' },
    { id: 'moi', from: '2013-11-19', to: '2014-06-30', tick: '11/2013', label: '11/2013–6/2014', name: 'Mới chuyển vào', say: 'tường xanh mới sơn, sofa mới, Tết đầu tiên' },
    { id: 'he14', from: '2014-07-01', to: '2015-03-09', tick: 'hè 2014', label: '7/2014–đầu 2015', name: 'Hè 2014', say: 'ban công đầy hoa, tivi mới' },
    { id: 'n16', from: '2015-03-10', to: '2017-01-08', tick: '2016', label: '2015–2016', name: '2015–2016', say: 'tượng Di Lặc trên quầy bar, mâm cơm trải giữa nhà' },
    { id: 'n19', from: '2017-01-09', to: '2023-02-11', tick: '2019', label: '2017–2019', name: 'Sau đợt sửa 1/2017', say: 'vách tivi mới, bàn thờ sang góc cửa, tranh phong cảnh' },
    { id: 'n23', from: '2023-02-12', to: '2023-02-28', tick: '2/2023', label: '12/2/2023', name: 'Lúc nhà đã dọn', say: 'nhà đã dọn sạch, đồ gỗ vẫn còn' },
  ],
  start: 'moi',
  /* the Hà Nội world's three hours, same ids and hours (he walks in from that world with its hour) */
  hours: [
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng cuối ngày vào thẳng hai ban công' },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'đèn hắt trần, phố lên đèn' },
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng sớm vào hai phòng ngủ phía đông bắc' },
  ],
  intro: 'Căn hộ của gia đình ở toà CT1 Nàng Hương, dựng lại ở sáu thời điểm theo ảnh chụp trong nhà: lúc nhận nhà trống tháng 8/2013, mới chuyển vào cuối 2013, hè 2014, 2015–2016, sau đợt sửa đầu 2017, và tháng 2/2023 khi nhà đã dọn. Vào cửa là gian lớn: phòng khách bên trái có sofa chữ L, bếp và quầy bar bên phải, vách nan gỗ ngăn chỗ ăn; hai ban công nhìn ra Nguyễn Trãi. Đi tới cửa chính là xuống sảnh toà nhà.',
  blurb: 'Căn hộ ở toà CT1 qua sáu thời điểm từ 2013 tới 2023: vách nan gỗ, sofa chữ L, quầy bar, phòng có đàn piano, ban công hoa dừa cạn với bức tường đá hình nốt nhạc nhìn ra Nguyễn Trãi. Ra cửa là xuống sân, đi bộ hết ngõ 583 ra phố.',
  aria: 'Căn hộ ở toà CT1 chung cư Nàng Hương, 583 Nguyễn Trãi, Hà Nội, những năm 2013–2023, dựng 3D.',
  /* its rooms as rectangles on the ground (metres), drawn on its card */
  plan: [ROOMS.hall, ROOMS.corner, ROOMS.second, ROOMS.wc, ROOMS.parents, ROOMS.closet, ROOMS.garden, ROOMS.working],
};
