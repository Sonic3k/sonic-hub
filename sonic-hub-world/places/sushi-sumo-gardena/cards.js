/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ ba tấm ảnh và một đoạn quay 9 giây anh chụp ở quầy tối 16/4/2022, từ 19:31:49 tới 19:32:15. Ba tấm ảnh và bốn khung hình của đoạn quay tính chung một lúc ra chỗ anh ngồi và chỗ từng món.'],
  ['p', 'Băng chuyền chạy 8,2 cm một giây, mỗi món cách nhau chừng 14 cm. Hai mươi ba món đi qua theo đúng thứ tự trong ảnh. Tính theo băng chuyền thì ba tấm ảnh chụp trước đoạn quay 17,8, 11,7 và 8,3 giây, khớp với giờ máy ảnh ghi.'],
  ['p', 'Chỉ có một chỗ ngồi: nhìn quanh được, không đi lại. Phần nào ảnh không thấy thì để tối, không thêm gì.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Đây là quán nào: tên theo áo nhân viên trong ảnh; địa chỉ theo một danh bạ, và khớp với thành phố in trên giấy ở quầy.', 'Thước đo: coi chai sake cao 24 cm, chai nước tương 14,4 cm.', 'Quầy cao bao nhiêu so với sàn.', 'Hết hai mươi ba món thì vòng lại từ đầu, vì không ảnh nào thấy cả băng chuyền.', 'Món trắng trên một chiếc đĩa không nhìn rõ là gì.', 'Lối ra: đặt trong chỗ tối, bên tay phải.']],
  ['p', 'Khách và nhân viên không dựng. Nhãn chai, giấy và ảnh trên tường để trơn.'],
] };
export const sayYear = () => '16/4/2022, 19:32';
export function card(id) {
  const c = {
    bang: ['Băng chuyền', ['Chạy từ góc bên trái qua trước mặt rồi sang phải. Gyoza đi qua nhiều nhất, năm đĩa trong hai mươi ba món. Xen giữa là cốc ống hút, chai xà phòng và hũ gừng đỏ có kẹp.', 'Thứ tự và tốc độ theo ba tấm ảnh và đoạn quay.']],
    ban: ['Trên bàn', ['Đĩa hồng có con tôm sốt cam, chai nước tương nắp xanh, cốc nước đá xanh và chai sake.', 'Theo ảnh và đoạn quay. Nhãn chai để trơn.']],
    dia: ['Chồng đĩa', ['Ba chồng đĩa không đứng bên trong băng chuyền, cạnh một túi bạc còn dán kín.', 'Đếm được mười một chiếc ở chồng gần nhất.']],
    'ben-kia': ['Bên kia quầy', ['Chậu rửa, khay salad, rồi băng chuyền vòng ở phía xa. Bức tường sau cùng dán kín ảnh nhỏ, ở đây để trống.', 'Theo ba tấm ảnh.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không chụp tới cửa quán. Chấm này đặt đoán ở chỗ tối bên tay phải.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
