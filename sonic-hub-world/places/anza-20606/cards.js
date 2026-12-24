/* What this place says: the cards behind the bright dots, the word that goes with a year, and the list of what is
   real and what is guessed. Everything here is read off his photographs (and says which), or marked as a guess. */
import { pcAt, phoneAt } from '../../engine/hub.js';

/* the three hours as moments of a day in the year shown: California time for the words, Vietnam's wall clock (14 hours
   ahead in summer) for Sonic Hub's ?at= — the hub names moments on Vietnam's clock */
const HOUR = { sang: ['9:45 sáng', 9, 45], chieu: ['18:20', 18, 20], toi: ['21:30', 21, 30] };
const pad = n => String(n).padStart(2, '0');
function momentOf(year, hour) {
  const [say, hh, mm] = HOUR[hour] || HOUR.chieu;
  const d = new Date(Date.UTC(year, 5, 15, hh + 14, mm));                  // 15 June of that year, moved to Vietnam's clock
  return { say: `${say} ngày 15/6/${year}`, at: `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}T${pad(d.getUTCHours())}:${pad(d.getUTCMinutes())}` };
}
export const PIANO_FROM = 2021, TET = 2022;

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    ['p', 'Căn số 19 ở 20606 Anza Ave, Torrance — nhà phố hai tầng trong dãy "Anza Townhomes" (xây năm 1963, 26 căn quây quanh một sân có bể bơi). Anh ở đây từ ngày 28/4/2019 tới ngày 30/3/2022.'],
    ['p', 'Căn nhà không có số đo nào: kích thước suy ra từ ảnh anh chụp trong nhà, đối chiếu với khung nhà trên bản đồ (OpenStreetMap). Nhiều nhất là loạt ảnh chụp từ sát sàn khắp nhà chiều 5/2/2022 (usa → 2022.02.05). Rồi ảnh Tết 2022, ảnh ngày đàn về (23/5/2021), ảnh phòng anh 4–12/2021 và 3/2022, và mấy tấm căn phòng trống đêm 30–31/3/2022 trước khi dọn đi.'],
    ['p', 'Thước đo là những thứ có cỡ chuẩn: cửa ra vào 36 × 80 inch, bậc cầu thang 7⅝ inch, trần 8 feet, chiếc đàn 1,33 m. Bề rộng căn 5,95 m tính từ khối nhà trên bản đồ chia bốn căn; sâu 10,1 m theo khối nhà.'],
    ['p', 'Những chỗ đoán:'],
    ['ul', [
      'Căn nào trong khối bốn căn phía tây-nam: đặt là căn thứ hai tính từ tây (ra khỏi cửa nhìn sang tây chỉ còn một cửa đỏ nữa trước dãy nhà phía tây). Cũng có thể là căn thứ ba.',
      'Cửa chính và cửa sổ phòng khách quay về phía bắc, ra sân bể bơi; cửa kính lùa ở phòng ăn quay về phía nam — suy từ nắng trong ảnh, chắc chắn. Kích thước từng phòng lệch chừng 10–30 cm.',
      'Gian nhỏ sau bức tường tivi (cửa đóng): có lẽ là nhà vệ sinh dưới gầm chiếu nghỉ; bên trong không dựng.',
      'Bếp: dãy tủ phía bắc (bếp ga, lò vi sóng) và tủ lạnh theo ảnh; dãy phía nam và chỗ bồn rửa là đoán. Đèn bếp là đoán.',
      'Phòng ngủ phía trước không phải của anh: cửa để đóng, bên trong không dựng.',
      'Nhà tắm theo một tấm ảnh 7/2021; chỗ đặt bồn cầu và đèn gương là đoán. Gian tủ giữa nhà tắm và phòng anh là đoán.',
      'Phòng anh: tính chung từ mười hai tấm ảnh một lúc, thước là bàn máy tính và chiếc bàn đỏ thấp anh tự đo hôm 26/3/2022 — rộng 2,96 m, sâu 3,43 m. Đồ trong phòng theo ngày của ảnh, 28 lúc từ 28/4/2019 tới 31/3/2022; chọn một năm thì hiện lúc cuối của năm đó.',
      'Hai năm đầu theo ảnh các ngày 28/4 (phòng trống), 2/5, 12/5, 23–24/9, 25/12/2019, mấy đoạn quay 3/2020, ảnh 19/7, 9/8 và 9/2020; món nào chưa có ảnh cho thấy đã dọn đi thì vẫn để đó. Nửa đông tủ quần áo chưa ảnh nào thấy. Rèm lay nhẹ là đoán.',
      'Giữa hai ngày có ảnh thì đồ giữ như lần thấy gần nhất. Chữ trên giấy, bìa, màn hình không chép lại; buổi hòa nhạc trên laptop (3/2020) và trận bóng (6/2021) là hình vẽ.',
      'Phòng khách và phòng ăn theo cách bày năm 2021 – đầu 2022, không có thùng đồ của mấy tuần cuối. Cành cây Tết chỉ đặt cho năm 2022.',
      'Ngoài cửa sổ: sân, bể bơi và dãy nhà đối diện chỉ là khối đơn giản; phía sau cửa kính lùa là đoán. Nhà bên kia sân sau dựng theo ảnh chụp qua cửa sổ phòng anh.',
      'Nắng: cùng mặt trời với cả vùng South Bay (sáng từ đông-đông nam, chiều xuống thấp ở phía tây).',
    ]],
  ],
};

/** what opens when a bright dot is touched: { title, body } — body: ['p', text, class?], ['ul', [items]], ['a', text, address] */
export function card(id, { year = 2021, hour = 'chieu', extra, date = null } = {}) {
  const piano = date ? date >= '2021-05-23' : year >= PIANO_FROM;        // (his room goes by the date: things.js)
  switch (id) {
    case 'ra-ngoai': return { title: 'Cửa ra sân', body: [
      ['p', 'Cửa chính quay về phía bắc, mở ra lối đi lát sỏi rửa dọc dãy nhà và sân chung có bể bơi. Bên ngoài: cánh cửa sơn đỏ đất nung gắn số 19 bằng kim loại, đèn lồng treo tường, nút chuông, một bụi cây cắt tròn dưới cửa sổ.'],
      ['p', 'Mặt ngoài theo ảnh chiều 31/3/2022, hôm dọn đi. Đang ở trong vùng South Bay thì chạm vào đây là ra sân.', 'dim'],
    ] };
    case 'tv': return { title: 'Tivi', body: [
      ['p', 'Tivi màn phẳng trên chiếc bàn dài mặt xám viền gỗ nhạt, chân xám, kê sát bức tường giữa nhà — chỗ ngồi xem là bộ sofa dưới cửa sổ.'],
      ['p', 'Theo ảnh 19/7/2021 và loạt ảnh 5/2/2022.', 'dim'],
    ] };
    case 'stair': return { title: 'Cầu thang', body: [
      ['p', 'Một vế thẳng dọc tường đông, lên về phía sau nhà: 14 bậc, mặt bậc bọc thảm xám, không có ván đứng, hai dầm thép trắng, lan can trắng song mảnh. Dưới gầm: tủ ngăn kéo và một thanh treo quần áo.'],
      ['p', 'Đếm bậc trên ảnh 5/2/2022 chụp từ đầu cầu thang. Mỗi bậc cao chừng 19 cm, sâu 25,5 cm — suy ra, không đo.', 'dim'],
    ] };
    case 'table': {
      const b = [['p', 'Bàn ăn gỗ thông bốn ghế tựa thang, thêm một ghế song tiện có đệm ở đầu bàn; quạt trần có đèn ở trên; cửa kính lùa ra sau nhà, che rèm lá dọc, cánh phía đông có song trắng; đồng hồ trên tường tây, dưới là chiếc ghế dài thấp màu sẫm.'],
        ['p', 'Theo ảnh 31/1/2022, 6/2/2022 và 30/3/2022.', 'dim']];
      if (year >= TET) b.splice(1, 0, ['p', 'Tết Nhâm Dần (tháng 2/2022): trên ghế dài có bình thủy tinh cao cắm cành cây khô, treo bao lì xì đỏ.']);
      return { title: 'Bàn ăn', body: b };
    }
    case 'fish': return { title: 'Bể cá', body: [
      ['p', 'Bể cá thủy sinh trên chiếc tủ gỗ nhạt, đứng ở góc bếp nhìn ra bàn ăn.'],
      ['p', 'Theo ảnh Tết 2022 và ảnh 8/2/2022.', 'dim'],
    ] };
    case 'kitchen': return { title: 'Bếp', body: [
      ['p', 'Bếp mở ra phòng ăn: tủ xám cánh phẳng tay nắm thanh, mặt đá tối, dưới một mảng trần hạ; bếp ga đen và lò vi sóng inox ở dãy phía bắc, tủ lạnh trắng ngăn đá trên ở góc đông.'],
      ['p', 'Theo ảnh 6/2/2022 và 8/2/2022 chụp từ bàn ăn. Dãy tủ phía nam và chỗ bồn rửa là đoán.', 'dim'],
    ] };
    case 'front-room': return { title: 'Phòng phía trước', body: [
      ['p', 'Phòng ngủ thứ hai, quay ra sân bể bơi. Không phải phòng của anh: cửa để đóng, bên trong không dựng.'],
    ] };
    case 'desk': {
      const M = momentOf(year, hour), day = date ?? `${year}-12-31`, early = day < '2021-04-25';
      if (day < '2019-05-12') return { title: 'Bàn máy tính', body: [['p', 'Bàn máy tính có trong ảnh từ ngày 12/5/2019; lúc này góc ấy chưa có bàn.']] };
      return { title: 'Bàn máy tính', body: [
        ['p', `Bàn chân chữ A sơn đen kê ở góc phòng, sát tường đông và tường cửa sổ, dài 1,06 m, sâu 0,76 m như anh đo: ${early ? 'laptop giữa hai chiếc loa, tấm lót chuột đen vệt xanh; ghế gỗ sẫm quay lưng về phía giường. Đèn cây đứng ở đầu bàn phía cửa.' : 'màn hình ở góc, laptop, tấm lót chuột đỏ; ghế gỗ sẫm quay lưng về phía giường. Đèn cây đứng giữa bàn và đàn.'}`],
        ['p', `Theo ảnh ${early ? '12/5 và 23–24/9/2019, 3/2020, 7/2020' : '23/5, 7/6, 11/6 và 23/12/2021'}. Màn hình ở đây chỉ là hình vẽ phỏng theo.`, 'dim'],
        ['a', `Mở máy tính lúc ${M.say}`, pcAt(M.at)],
        ['a', `Mở điện thoại lúc ${M.say}`, phoneAt(M.at)],
      ] };
    }
    case 'piano': return piano
      ? { title: 'Đàn piano', body: [['p', 'Đàn piano điện màu đen trên chân gấp, kê dọc tường đông phòng anh, trước đàn là chiếc ghế gỗ sẫm. Đàn về ngày 23/5/2021.'], ['p', extra ? 'Mỗi lần chạm là một hợp âm.' : 'Theo ảnh 23/5/2021.', 'dim']] }
      : { title: 'Chỗ kê đàn', body: [['p', 'Đàn piano về ngày 23/5/2021, kê dọc bức tường này.']] };
    case 'bath': return { title: 'Nhà tắm', body: [
      ['p', 'Bồn tắm có cửa kính lùa bên trái, bên phải là bệ rửa mặt lát gạch trắng, chậu bầu dục, cánh tủ gỗ sồi; giữa là ô cửa sổ kính mờ và thanh treo khăn; sàn gạch màu kem.'],
      ['p', 'Theo ảnh 16/7/2021. Chỗ bồn cầu là đoán.', 'dim'],
    ] };
    default: return null;
  }
}
