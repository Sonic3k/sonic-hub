/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'kem-trang-tien',
  title: 'Kem Tràng Tiền',
  sub: '35 phố Tràng Tiền',
  kind: 'Quán',
  where: '35 Tràng Tiền, Hoàn Kiếm, Hà Nội',
  years: { from: 2008, to: 2018, start: 2013 },
  start: 'k2013',
  /* what the boards and the hall looked like, by the pictures that carry a date (EVIDENCE.md); a boundary is the first picture of the new look */
  phases: [
    { id: 'k2008', from: '2008-01-01', to: '2009-12-31', tick: '2008', label: '2008–2009', name: 'Biển chữ nhiều màu', say: 'tường tôn trắng, cột xanh, đèn lồng đỏ' },
    { id: 'k2010', from: '2010-01-01', to: '2012-02-29', tick: '2010', label: '2010–đầu 2012', name: 'Sọc vàng xanh', say: 'thêm quầy kem ốc quế bên hông' },
    { id: 'k2013', from: '2012-03-01', to: '2015-12-31', tick: '2013', label: '3/2012–2015', name: 'Biển xanh lá', say: 'biển lớn trên mái hiên, kệ xếp hộp kem xanh' },
    { id: 'k2017', from: '2016-01-01', to: '2018-12-31', tick: '2017', label: '2016–2018', name: 'Biển đỏ và xanh', say: 'những năm có phố đi bộ cuối tuần' },
  ],
  hours: [
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'trời còn sáng ngoài phố, trong nhà đã bật đèn', clock: [18, 5] },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'biển hộp sáng đèn', clock: [21, 0] },
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'ánh sáng rọi qua mấy tấm lợp trong', clock: [7, 45] },
  ],
  intro: 'Phóng xe thẳng vào trong, dựng xe rồi xếp hàng mua kem: nhà để xe mái tôn phía sau 35 Tràng Tiền, dựng theo ảnh từ 2008 tới 2018. Bấm từng mốc để xem biển hiệu và quầy kem đổi qua các năm.',
  blurb: 'Mái hiên phố Tràng Tiền, lối vào dưới căn nhà cũ, dãy nhà tôn dài để xe máy, quầy kem ở cuối và quầy ốc quế bên hông. Biển hiệu đổi dần, từ tấm biển chữ nhiều màu tới biển đỏ và xanh.',
  aria: 'Kem Tràng Tiền, 35 Tràng Tiền, Hà Nội, dựng 3D.',
  plan: Object.values(ROOMS),
};
