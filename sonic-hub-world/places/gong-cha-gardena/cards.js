/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ hai tấm ảnh anh chụp chiều 5/4/2022, lúc 18:18, cách nhau mười một giây.'],
  ['p', 'Nắng trên sàn là nắng của đúng phút đó: mặt trời ở chính tây, cao 11 độ. Bóng ghế và bóng khung cửa đổ đúng chỗ như trong ảnh.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi gạch lát sàn là loại 60 × 60 cm.', 'Mặt trước quán: ảnh không thấy, vị trí khung cửa suy từ bóng đổ trên sàn.', 'Phía sau quầy, và bức tường sau lưng anh.', 'Lối ra: đặt ở cửa suy ra từ bóng đổ.']],
  ['p', 'Khách và nhân viên không dựng. Bảng giá, giấy dán và dấu hiệu của quán để trống; tên quán viết bằng chữ thường.'],
] };
export const sayYear = () => '5/4/2022, 18:18';
export function card(id) {
  const c = {
    hoa: ['Bức tường hoa hồng', ['Hoa giấy hồng, đỏ sẫm và tím nhạt trong khung trắng, tên quán gắn ở giữa.', 'Theo ảnh 5/4/2022.']],
    nang: ['Vệt nắng trên sàn', ['Những vạch dài là bóng của mấy chiếc ghế đỏ và khung cửa, nắng từ hướng tây.', 'Theo ảnh lúc 18:18.']],
    quay: ['Quầy', ['Quầy ốp gỗ xám mặt trắng, góc quầy bo tròn; trước quầy là khối trắng mang tên quán.', 'Theo ảnh 5/4/2022.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không thấy cửa. Vị trí suy từ bóng hai khung cửa đổ trên sàn.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
