/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ bảy tấm ảnh anh chụp quanh bàn tối 11/4/2022, từ 19:23 tới 19:26.'],
  ['p', 'Chỉ có một chỗ ngồi: nhìn quanh được, không đi lại. Phần nào ảnh không thấy thì để tối.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi trần là loại tấm 60 × 120 cm, bàn rộng 60 cm.', 'Băng ghế bên phía anh ngồi, và gầm bàn.', 'Bàn ghế ở phòng trong: ảnh chỉ thấy thấp thoáng, xếp cho hợp.', 'Lối ra: đặt ở phía phòng trong.']],
  ['p', 'Người cùng bàn, khách và nhân viên không dựng. Chữ trên bát, biển đèn và giấy dán để trống.'],
] };
export const sayYear = () => '11/4/2022, 19:23';
export function card(id) {
  const c = {
    mi: ['Bát ramen', ['Nước xương hầm, sợi mì mảnh, thịt heo thái lát, nửa quả trứng, hành lá.', 'Theo ảnh lúc 19:23.']],
    nan: ['Giàn nan gỗ', ['Nan ngang và nan dọc đan thành ô vuông, treo trên đầu bàn, ngăn chỗ ngồi với phòng trong.', 'Theo ảnh 11/4/2022.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không thấy cửa quán. Chấm này đặt đoán ở phía phòng trong.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
