/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ năm tấm ảnh anh chụp ở bàn trưa 10/5/2021, từ 13:21 tới 13:24.'],
  ['p', 'Chỉ có một chỗ ngồi: nhìn quanh được, không đi lại. Phần nào ảnh không thấy thì để tối.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi tờ giấy lót là 14 × 10 inch.', 'Bức tường cuối phòng cách bao xa, và bàn ghế sát tường ấy.', 'Món ăn trên bàn phía trước: ảnh chỉ thấy một phần, xếp cho hợp.', 'Lối ra: đặt ở lối đi bên phải.']],
  ['p', 'Khách không dựng. Chữ trên giấy lót, trên tấm quảng cáo và trên bình nước để trống.'],
] };
export const sayYear = () => '10/5/2021, 13:23';
export function card(id) {
  const c = {
    noi: ['Nồi đậu phụ hầm', ['Đậu phụ non, thịt và bí ngòi trong nước cay đỏ, nồi đất đen đặt trên đế.', 'Theo ảnh lúc 13:23.']],
    com: ['Bát đá cơm gạo tím', ['Cơm nấu với gạo tím trong bát đá, vớt một phần ra bát thép. Lúc 13:24 anh đã rót nước vào bát đá.', 'Theo ảnh lúc 13:21–13:24.']],
    'mon-kem': ['Món kèm', ['Kim chi, dưa chuột trộn cay, giá đỗ, miến, đậu phụ rán, và một đĩa nước chấm.', 'Theo ảnh lúc 13:23.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không thấy cửa quán. Chấm này đặt đoán ở lối đi bên phải.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
