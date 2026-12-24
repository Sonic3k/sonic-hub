/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ ba tấm ảnh anh chụp chiều 14/1/2022: mặt tiền lúc 15:16, rồi hai tấm trong quán lúc 15:19.'],
  ['p', 'Hai tấm trong quán chụp cách nhau 4,6 giây, từ cùng một chỗ ngồi: một tấm nhìn vào cuối quán, một tấm ngoái ra cửa sổ. Tính riêng từng tấm thì trần cao bằng nhau, và bức tường giữa hai gian nằm cùng một chỗ.'],
  ['p', 'Trong quán chỉ có một chỗ ngồi: nhìn quanh được, không đi lại. Phần nào ảnh không thấy thì để tối, không thêm gì.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi gạch vàng chân quầy là loại 15 cm, cửa quán cao 2,13 m.', 'Số nhà 15703 theo danh bạ; ảnh chỉ thấy số 15701 ở góc nhà bên cạnh.', 'Mặt bàn của anh rộng tới đâu về phía anh ngồi: ảnh chỉ thấy mép xa.', 'Quang cảnh sau cửa kính: ảnh bị loá, chỉ vẽ mờ.', 'Lối ra: đặt trong chỗ tối, phía cửa.', 'Chiếc xe đỗ trước quán: xe không hãng, biển để trống; đỗ cách lề bao xa là đặt.', 'Hè rộng 2,7 m, bãi xe thấp hơn hè 15 cm: đọc từ mép lề trong ảnh, có thể lệch vài tấc.']],
  ['p', 'Khách và nhân viên không dựng. Biển nhà bên cạnh, bảng số bàn, giấy dán, màn hình và dấu hiệu của quán để trống; tên quán viết bằng chữ thường.'],
] };
export const sayYear = () => '14/1/2022, 15:19';
export function card(id) {
  const c = {
    ban: ['Dãy bàn', ['Bàn gỗ ghép, ghế gỗ nệm da màu kem, băng ghế nệm đen chạy dọc tường gạch tới cuối quán.', 'Theo ảnh lúc 15:19.']],
    quay: ['Quầy', ['Quầy ốp gỗ xám, chân gạch vàng, đầu quầy cắt chéo. Trên quầy có cốc, máy tính tiền và khay lưới; bên cạnh là một xe đẩy nhỏ.', 'Theo ảnh lúc 15:19. Màn hình để tối.']],
    tranh: ['Bức chạm', ['Một bức chạm màu vàng trong khung gỗ, treo trên thảm cỏ giả. Hình chạm ở đây chỉ gợi lại, không chép.', 'Theo ảnh lúc 15:19.']],
    ke: ['Tường kệ ống nước', ['Kệ gỗ đỡ bằng ống nước trên tường xám đậm, dưới là tên quán bằng chữ gỗ.', 'Theo ảnh lúc 15:19.']],
    'ra-ngoai': ['Lối ra', ['Cửa quán nằm phía cửa sổ. Trong ảnh chụp từ chỗ ngồi không thấy cửa, nên chấm này đặt đoán ở chỗ tối.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
