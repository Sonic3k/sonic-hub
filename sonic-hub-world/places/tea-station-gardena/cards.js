/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ tấm ảnh anh chụp qua cốc trà tối 28/12/2019, lúc 18:24.'],
  ['p', 'Chỉ có một chỗ ngồi: nhìn quanh được, không đi lại. Phần nào ảnh không thấy thì để tối.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi mặt bàn cao 75 cm, cốc trà cao 17 cm.', 'Cạnh bàn phía anh ngồi.', 'Bàn ghế ở giữa quán: ảnh chỉ thấy vài bàn, xếp cho hợp.', 'Lối ra: đặt ở phía cửa kính bên phải.']],
  ['p', 'Khách và nhân viên không dựng. Hình in trên cốc, nhãn hũ trà và giấy dán để trống; tên quán viết bằng chữ thường.'],
] };
export const sayYear = () => '28/12/2019, 18:24';
export function card(id) {
  const c = {
    coc: ['Cốc trà', ['Cốc trà đá màu hổ phách, lớp bọt trắng ở trên, dải xanh quanh thân cốc, ống hút xanh.', 'Theo ảnh lúc 18:24.']],
    hu: ['Kệ hũ trà', ['Mười sáu hũ thiếc vàng dán nhãn xanh, bức tranh lụa ở giữa, hai chiếc tất Giáng sinh treo hai bên.', 'Theo ảnh 28/12/2019.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không thấy cửa quán. Chấm này đặt đoán ở phía cửa kính.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
