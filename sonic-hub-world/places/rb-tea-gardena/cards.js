/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ hai tấm ảnh anh chụp trưa 6/4/2022, lúc 13:36, cách nhau chín giây.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi gạch lát sàn là loại 30 × 60 cm.', 'Phía sau lưng anh, và phần cửa kính ngay bên trái: ảnh không thấy, để tường trơn và kéo dài hàng cửa kính.', 'Phía sau quầy: ảnh chỉ thấy tối.', 'Lối ra: đặt ở chỗ không thấy trong ảnh.']],
  ['p', 'Khách và nhân viên không dựng. Bảng giá, giấy dán và dấu hiệu của quán để trống; tên quán viết bằng chữ thường.'],
] };
export const sayYear = () => '6/4/2022, 13:36';
export function card(id) {
  const c = {
    la: ['Bức tường lá', ['Lá xanh trên nền gỗ đen, một vòng tròn vàng và chữ TEA. Hình trong vòng tròn là dấu hiệu của quán nên không vẽ.', 'Theo ảnh 6/4/2022.']],
    lan: ['Chậu lan trắng', ['Đặt trên chiếc bàn đen thấp ngay lối vào, cạnh màn hình gọi món.', 'Theo ảnh 6/4/2022.']],
    quay: ['Quầy', ['Quầy ốp gỗ cũ, mặt trắng, tủ bánh ở cuối, tấm chắn trong treo từ trần.', 'Theo ảnh 6/4/2022.']],
    'ra-ngoai': ['Lối ra', ['Cửa quán nằm sau lưng chỗ anh đứng chụp, ảnh không thấy.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
