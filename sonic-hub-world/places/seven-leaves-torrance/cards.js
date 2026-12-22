/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
import { OPEN } from './things.js';
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ sáu tấm ảnh anh chụp trong quán: hai tấm ngày 12/7/2020 (15:38), hai tấm ngày 25/7/2020 (20:14), hai tấm ngày 9/5/2021 (17:26). Năm tấm tính chung một lúc ra kích thước phòng và chỗ anh đứng.'],
  ['p', 'Thước đo là lưới trần, coi như loại tấm 2 × 4 feet thông dụng. Tính ra cửa rộng 0,91 m và hàng gạch cao 6,6 cm, đều hợp với cỡ thường gặp.'],
  ['p', 'Không có trong ảnh nên để tường xám trơn, không thêm gì: quầy, cửa ra vào, mặt trước, bức tường đối diện kệ sách. Người đi cũng dừng ở chỗ ảnh dừng.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Đây là quán nào: ly và một tấm bảng nhỏ trong ảnh cho biết tên quán và Torrance; số nhà lấy từ danh bạ của thành phố.', 'Quán xếp ghế xuống từ ngày nào: ảnh đầu tiên có người ngồi là 9/5/2021.', 'Buổi tối năm 2021: không có ảnh, lấy ánh đèn của tối 25/7/2020.', 'Hai khoang kệ sát tường gạch năm 2021, và hàng kệ dưới cùng.', 'Lối ra: đặt ở bức tường trơn. Lúc vào thì đứng chỗ anh chụp tấm ảnh đầu tiên, lùi lại nửa mét cho khỏi vướng ghế năm 2021.', 'Tranh ly trên tường là hình vẽ lại, bỏ tên và chữ.']],
] };
export const sayYear = y => (y === 2020 ? 'tháng 7/2020 · ghế úp trên bàn' : 'tháng 5/2021 · quán mở lại chỗ ngồi');

export function card(id, { date = '2021-05-09' } = {}) {
  const open = date >= OPEN, c = { ke: ['Kệ sách', ['Chín khoang, bảy hàng, gỗ sáng màu, cao gần tới đèn. Trong kệ có sách để nằm và để đứng, vài chậu cây nhỏ, một bình cà phê.', open ? 'Theo ảnh 9/5/2021.' : 'Theo ảnh 12/7 và 25/7/2020.']],
    bang: ['Tường gạch', ['Tấm tranh lớn vẽ các loại đồ uống, bên trái là một tấm nhỏ hơn. Ở đây vẽ lại, không có tên quán hay chữ.', 'Theo ảnh 12/7/2020.']],
    ban: ['Bàn dài', open ? ['Ghế đã xếp xuống quanh hai chiếc bàn, trên bàn có mấy tấm giấy nhắc giữ khoảng cách.', 'Theo ảnh 9/5/2021. Cả hai bàn lúc này kê sát tường gạch.'] : ['Ghế úp hết lên bàn: quán chỉ bán mang đi. Còn vài chiếc để dưới đất.', 'Theo ảnh 12/7 và 25/7/2020.']],
    tranh: ['Ba bức tranh', ['Ba bức tranh cây lá khung đen trên tường xám, cạnh cánh cửa đóng.', 'Theo ảnh 9/5/2021; hai tấm năm 2020 không chụp tới tường này.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không chụp tới cửa quán. Chấm này đặt đoán ở bức tường trơn, phía mặt trước quán.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
    'cho-ngoi': ['Bàn phía trong', open ? ['Anh ngồi bên này bàn, ly trà để trước mặt, nhìn sang kệ sách.', 'Theo hai tấm ảnh 17:26 ngày 9/5/2021.'] : ['Bàn thứ hai cũng úp ghế, cuối bàn có một chiếc máy in trắng.', 'Theo ảnh 25/7/2020.']] }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
