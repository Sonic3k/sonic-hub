/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ mười một tấm ảnh anh chụp trưa 21/8/2022: quầy nước lúc 11:30–11:33, bàn lẩu lúc 11:43–11:44.'],
  ['p', 'Hai chỗ đứng, chọn trong danh sách chỗ đứng nhìn; không đi lại. Phần nào ảnh không thấy thì để tối.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi bếp âm bàn là 33 × 39 cm, máy nước lạnh rộng 41 cm.', 'Quầy nước nằm phía nào so với bàn: không ảnh nào cho biết.', 'Mép bàn bên trái, gầm bàn, ghế ở cuối bàn.', 'Lối ra: đặt ở phía cuối bàn.']],
  ['p', 'Người cùng bàn không dựng. Chữ trên bếp, trên thẻ tên nước, nhãn chai và biển đỏ để trống; chữ "DRINK GARDEN" là tên góc này, viết bằng chữ thường.'],
] };
export const sayYear = () => '21/8/2022, 11:43';
export function card(id) {
  const c = {
    noi: ['Nồi lẩu hai ngăn', ['Một bên nước trong, một bên nước cay, vách lượn ở giữa. Đậu phụ rán, đậu phụ trứng, nấm, súp lơ xanh đang sôi.', 'Theo ảnh lúc 11:43.']],
    thit: ['Khay thịt', ['Khay trắng lốm đốm là thịt ba chỉ thái dải, khay đen là thịt bò thái mỏng.', 'Theo ảnh lúc 11:43.']],
    nuoc: ['Quầy nước', ['Bốn bình nước lạnh: trà nhài, trà ô long, trà sữa nhài, trà ô long chanh leo. Bên trái là cốc và ba hộp thạch.', 'Theo ảnh lúc 11:30–11:33.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không thấy cửa quán. Chấm này đặt đoán ở phía cuối bàn.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
