/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'avida-cebu-t2',
  title: 'Căn studio tầng 23, Avida Towers Cebu',
  sub: 'tháp 2 · Cebu IT Park',
  kind: 'Nhà',
  where: 'Avida Towers Cebu, Tower 2, I. Villa St, Cebu IT Park, Philippines',
  /* he came in on 19/11/2020 (his pictures from the plane, the room that evening) and left on 6/3/2021 (in the lift with
     his luggage at 11:02, at the airport at 13:37); it opens in 2021 as the world does */
  years: { from: 2020, to: 2021, start: 2021 },
  /* what stood in the room changed over the stay; his pictures say when, in four stretches: the evening he came (IMG_4521 to IMG_4527, 18:58 to 19:01), the first days (20 to 25/11), December and
     January (6/12 to 27/1), the last weeks (28/1 to 5/3). The atlas has the same four as the times of the place (atlas/atlas.json): a day picks one. `hours`: the evening he came had no morning */
  phases: [
    { id: 'toi-dau', from: '2020-11-19', to: '2020-11-19', tick: '19/11', label: 'tối 19/11/2020', name: 'Tối mới đến', say: 'giường trải sẵn, vali còn dựng cạnh bàn', hours: ['toi'], why: '18:58 tối 19/11/2020 anh mới vào căn này' },
    { id: 'ngay-dau', from: '2020-11-20', to: '2020-11-30', tick: 'cuối 11', label: '20–30/11/2020', name: 'Những ngày đầu', say: 'chăn gối như sáng 22/11, hai chiếc laptop thay nhau trên bàn' },
    { id: 'nam-moi', from: '2020-12-01', to: '2021-01-27', tick: '12–1', label: '12/2020–1/2021', name: 'Qua năm mới', say: 'cà phê trước laptop, cờ vua lúc 2 giờ sáng' },
    { id: 'cuoi', from: '2021-01-28', to: '2021-03-06', tick: '2–3', label: '28/1–6/3/2021', name: 'Những tuần cuối', say: 'đồ phơi trước cửa sổ, bàn trắng đầy đồ' },
  ],
  /* Cebu's clock stood an hour ahead of Vietnam's */
  tz: 1,
  /* the Cebu world's three hours, same ids and hours (he walks in from that world with its hour) */
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'trời sáng ngoài cửa sổ, nắng sớm lên các mái nhà' },
    { id: 'chieu', from: 16, label: 'Chiều 17:30', name: 'Chiều, 17:30', say: 'nắng chiều phía sau toà, mây hồng ngoài cửa sổ' },
    { id: 'toi', from: 18, label: 'Tối 19:30', name: 'Tối, 19:30', say: 'đèn mây tre trên trần, thành phố lên đèn, đèn đỏ trên cần cẩu' },
  ],
  intro: 'Căn studio của anh trên tầng 23 tháp 2 Avida Towers Cebu, từ 19/11/2020 tới 6/3/2021, dựng lại ở bốn giai đoạn: tối mới đến, những ngày đầu, quanh năm mới, những tuần cuối. Vào cửa là hành lang ngắn dọc tường phải, rồi bếp chữ L tủ trắng, tủ quần áo gỗ tối, giường đầu quay về tường trái, kệ gỗ sát cửa sổ; bên tường phải là bàn trắng thấp dưới cái tivi gắn tường và chiếc bàn bầu dục đen anh ngồi làm việc. Cửa sổ nhìn ra hướng bắc-đông bắc: Lahug, Apas dưới tán cây, Avida Riala đang lên, núi Cebu ở xa. Từng món đặt theo ảnh của chính những ngày đó.',
  blurb: 'Căn hộ studio trên tầng 23 nhìn xuống Cebu, ở bốn giai đoạn từ tối mới đến tới những tuần cuối: giường đầu quay vào tường, đèn sáu chao đan, bàn bầu dục đen với laptop và hai loa, bếp chữ L ở cuối phòng, cửa sổ lớn rèm be nhìn ra thành phố và hai cần cẩu của Avida Riala.',
  aria: 'Căn studio tầng 23 tháp 2 Avida Towers Cebu, Philippines, những năm 2020–2021, dựng 3D.',
  /* its rooms as rectangles on the ground (metres; x to the right of the window, z into the room), drawn on its card */
  plan: ROOMS,
};
