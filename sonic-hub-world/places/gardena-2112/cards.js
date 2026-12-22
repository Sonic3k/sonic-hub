/* What this place says: the cards behind the bright dots, and what is real and what is guessed. Read off his photographs and clips (each says which). */
import { pcAt, phoneAt } from '../../engine/hub.js';
const HOUR = { sang: ['9:45', 9, 45], chieu: ['15:05', 15, 5], toi: ['21:30', 21, 30] }, pad = n => String(n).padStart(2, '0');
function momentOf(date, hour) { const [say, h, m] = HOUR[hour] || HOUR.chieu, [y, mo, d] = date.slice(0, 10).split('-').map(Number), t = new Date(Date.UTC(y, mo - 1, d, h + 14, m)); return { say: `${say} ngày ${d}/${mo}/${y}`, at: `${t.getUTCFullYear()}-${pad(t.getUTCMonth() + 1)}-${pad(t.getUTCDate())}T${pad(t.getUTCHours())}:${pad(t.getUTCMinutes())}` }; }
const LIVED = '2022-05-29';

export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Phòng của anh ở 2112 W 157th St, Gardena, từ 30/3 tới 29/12/2022. Chỉ có căn phòng: phần còn lại của nhà, phòng tắm và lối đi ngoài cửa không dựng, trừ một mảng tường nhìn thấy khi cửa mở.'],
  ['p', 'Tính chung từ sáu tấm ảnh một lúc (9/4, 29/4, 29/5 và 30/5/2022), thước là bàn máy tính và bàn đỏ thấp anh tự đo hôm 26/3/2022: rộng 3,42 m, dài 3,66 m, cao 2,59 m. Cửa sổ quay hướng tây, suy từ vệt nắng lúc 15:07 ngày 30/5.'],
  ['p', 'Đồ trong phòng theo ngày của ảnh: thảm cũ (31/3), sàn ván trơ (9/4), sàn mới với hai tấm đệm (29/4), rồi phòng anh ở từ 29/5; thùng hàng 7/10, áo treo sau cửa 4/12, trận bóng 18/12.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Nhà bên kia sân cách bao xa (đặt 3,5 m), cao bao nhiêu.', 'Hướng tây lệch chừng 15°.', 'Đồ hồi 31/3 và cái bàn đỏ hồi 29/4–28/5 đặt bằng mắt, lệch chừng 20–30 cm.', 'Sàn ván để trơ tới khi nào: sàn mới thấy lần đầu hôm 29/4.', 'Từ tháng 6 tới tháng 12 không có ảnh rộng cả phòng: đồ giữ như hôm 30/5, trừ những thứ các đoạn quay đàn cho thấy.', 'Phần tủ quần áo khuất sau cánh gương.', 'Chữ trên giấy, bìa, màn hình không chép lại; trận bóng là hình vẽ.']],
] };
export const sayYear = () => '30/3 – 29/12/2022';

export function card(id, { hour = 'chieu', date = '2022-05-30', extra } = {}) {
  const lived = date >= LIVED;
  switch (id) {
    case 'ra-ngoai': return { title: 'Cửa phòng', body: [['p', 'Cửa mở vào phòng, áp sát bức tường có tủ. Bên ngoài là lối đi trong nhà, không dựng.'], ['p', 'Đang ở trong vùng South Bay thì chạm vào đây là ra lề đường W 157th St.', 'dim']] };
    case 'desk': { if (!lived) return { title: 'Chỗ đặt bàn', body: [['p', 'Bàn máy tính kê vào góc này từ cuối tháng 5/2022; lúc này anh dùng chiếc bàn đỏ thấp.']] }; const m = momentOf(date, hour); return { title: 'Bàn máy tính', body: [['p', 'Vẫn chiếc bàn đen mang từ Anza sang, 1,06 × 0,76 m, kê ở góc cạnh cửa sổ: màn hình, hai laptop, loa, tấm lót chuột đỏ, ghế lưới xoay. Đèn cây đứng sau đầu đàn.'], ['p', 'Theo ảnh 29/5, 30/5 và 18/12/2022. Màn hình là hình vẽ phỏng theo.', 'dim'], ['a', `Mở máy tính lúc ${m.say}`, pcAt(m.at)], ['a', `Mở điện thoại lúc ${m.say}`, phoneAt(m.at)]] }; }
    case 'piano': return lived ? { title: 'Đàn piano', body: [['p', 'Chiếc đàn điện đen mang từ Anza sang, kê sát tường, đầu cao chạm dưới mép bàn. Từ tháng 7 trên giá có quyển vở gáy xoắn mở sẵn.'], ['p', extra ? 'Mỗi lần chạm là một hợp âm.' : 'Theo ảnh 29–30/5/2022 và các đoạn quay tới 4/12/2022.', 'dim']] } : { title: 'Chỗ kê đàn', body: [['p', 'Đàn kê vào đây từ cuối tháng 5/2022.']] };
    case 'bed': return lived ? { title: 'Giường', body: [['p', 'Đệm đôi đặt thẳng xuống sàn, ga trắng chấm nhỏ, gối xanh, gối ôm vàng in hoa, chăn lông.'], ['p', 'Theo ảnh 30/5/2022.', 'dim']] } : { title: 'Góc này', body: [['p', date < '2022-04-09T12' ? 'Mấy hôm đầu có hai tấm đệm trên thảm cũ.' : date < '2022-04-29' ? 'Hôm 9/4 thảm đã bóc, còn một mảnh để ngồi.' : 'Hai tấm đệm trên sàn mới, trước khi có đồ mang từ Anza sang.'], ['p', 'Theo ảnh và đoạn quay 31/3, 9/4 và 29/4/2022.', 'dim']] };
    case 'table': return { title: lived ? 'Bàn đỏ thấp' : 'Góc phòng', body: [['p', lived ? 'Chiếc bàn đỏ viền vàng mang từ Anza sang, 1,19 × 0,80 m, trên có đèn bàn đen; bên dưới là đầu tấm thảm tập xanh.' : 'Hồi đầu góc này là chỗ để máy và đồ mới chuyển tới.'], ['p', 'Theo ảnh 31/3, 29/4 và 29–30/5/2022.', 'dim']] };
    case 'fan': return { title: 'Quạt trần', body: [['p', 'Quạt năm cánh có đèn, hai dây kéo nối dài bằng dây ni lông xanh và vàng. Tối 9/4 nó quay.'], ['p', 'Theo ảnh 9/4, 29/4 và 30/5/2022.', 'dim']] };
    case 'closet': return { title: 'Tủ quần áo', body: [['p', 'Khoang nhỏ sau phòng: bên này tủ cửa gương lùa, bên kia cửa phòng tắm (đóng, không dựng), một thanh sắt gác ngang lối vào.'], ['p', 'Theo ảnh 9/4 và đoạn quay 29/5/2022.', 'dim']] };
    default: return null;
  }
}
