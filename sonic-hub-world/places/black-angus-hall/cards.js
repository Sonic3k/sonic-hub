/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
const TABLE = '/places/black-angus-torrance?at=2022-05-29T07:59';
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ hai đoạn phim anh quay chiều 28/5/2022: lúc 17:34 anh đứng cạnh tường phía tây, lúc 17:42 anh ngồi ghế sát vách kính.'],
  ['p', 'Tường, quầy, vách, ghế và bàn góc đo được từ cả hai chỗ, sai nhiều nhất 10 cm.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi điện thoại cao 1,57 m lúc anh đứng.', 'Quầy bar và phòng ăn phía sau: đúng hướng nhìn, còn xa gần là ước lượng.', 'Lối vào từ ngoài đường: không thấy trong phim, để tối.', 'Sau quầy, và phần quầy bị người che.']],
  ['p', 'Khách và nhân viên không dựng. Chữ trên biển, bảng phấn và hình trong tranh để trống.'],
] };
export const sayYear = () => '28/5/2022, 17:34–17:42';
export function card(id) {
  const c = {
    quay: ['Quầy đón khách', ['Mặt quầy ốp ván nẹp dọc, đèn vàng hắt từ dưới mặt đá đen. Trên tường: cửa đỏ, mâm gỗ tròn, bảng phấn, hai tấm tranh.', 'Theo phim lúc 17:34 và 17:42.']],
    tranh: ['Khung tranh lớn', ['Khung gỗ sẫm, nền đỏ, trong tranh là một sợi dây thừng quăng trên nền tối.', 'Theo phim lúc 17:42.']],
    ghe: ['Dãy ghế đỏ', ['Đệm đỏ, tay vịn gỗ sồi, vải đen dệt hoa văn nhỏ. Lúc 17:42 anh ngồi ghế đôi bên trái, quay lưng vào vách kính.', 'Theo phim lúc 17:42.']],
    'quay-bar': ['Quầy bar', ['Sau vách kính: kệ rượu ba tầng, mấy cái tivi treo cao, dãy đèn nhỏ.', 'Theo phim lúc 17:34 và 17:42; xa gần là ước lượng.']],
    'vao-ban': ['Vào bàn', ['Lối đi cạnh bục gỗ dẫn vào phòng ăn. Lúc 17:59 anh đã ngồi vào bàn.', ['a', 'Bàn ăn lúc 17:59', TABLE, 'here']]],
    'ra-ngoai': ['Lối ra', ['Phim không quay lối vào. Chấm này đặt đoán ở góc tây nam.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (Array.isArray(t) ? t : i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
export const table = () => TABLE;
