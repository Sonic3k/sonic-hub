/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ ba tấm ảnh anh chụp cốc trà: một tấm tối 28/12/2019 lúc 18:24, hai tấm tối 9/2/2020 lúc 21:36.'],
  ['p', 'Mỗi tối một bàn: nhìn quanh được, không đi lại. Phần nào ảnh không thấy thì để tối.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi mặt bàn cao 75 cm, cốc trà cao 17 cm. Hai tối cùng một cỡ cốc.', 'Cạnh bàn phía anh ngồi.', 'Bàn ghế ở giữa quán: ảnh chỉ thấy vài bàn, xếp cho hợp.', 'Bàn ngày 9/2/2020 nằm ở cửa kính nào của quán.', 'Bãi đỗ xe ngoài kính: ảnh chỉ thấy qua các khe trong, nên xe và đèn dựng theo màu và vị trí.', 'Lối ra.']],
  ['p', 'Khách và nhân viên không dựng. Hình in trên cốc, nhãn hũ trà và giấy dán để trống; tên quán và chữ "trà" trên kính viết bằng nét thường, dấu hiệu của quán trên kính thay bằng một ô tròn.'],
] };
export const sayYear = () => '28/12/2019 và 9/2/2020';
export function card(id, w) {
  const second = w?.phase === '2020-02-09', c = {
    coc: second ? ['Cốc trà', ['Cốc trà đá màu cam, uống được một phần ba; dải xanh quanh thân cốc, nắp phẳng, ống hút vàng có khớp gập.', 'Theo hai ảnh lúc 21:36.']] : ['Cốc trà', ['Cốc trà đá màu hổ phách, lớp bọt trắng ở trên, dải xanh quanh thân cốc, ống hút xanh.', 'Theo ảnh lúc 18:24.']],
    hu: ['Kệ hũ trà', ['Mười sáu hũ thiếc vàng dán nhãn xanh, bức tranh lụa ở giữa, hai chiếc tất Giáng sinh treo hai bên.', 'Theo ảnh 28/12/2019.']],
    kinh: ['Cửa kính', ['Kính dán phim mờ, chừa trong hai chữ Hán "trà". Qua nét chữ thấy bãi đỗ xe ban đêm; trên mặt kính là bóng đèn trần, kệ hàng và giấy đỏ Tết trong quán.', 'Theo hai ảnh tối 9/2/2020.']],
    'ra-ngoai': ['Lối ra', second ? ['Ảnh không thấy cửa quán. Chấm này chỉ để đi ra.', 'Muốn đi nơi khác thì bấm Đi đâu.'] : ['Ảnh không thấy cửa quán. Chấm này đặt đoán ở phía cửa kính.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
