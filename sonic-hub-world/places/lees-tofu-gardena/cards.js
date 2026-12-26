/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ sáu tấm ảnh anh chụp mặt bàn tối 17/4/2022, từ 19:56 tới 19:57.'],
  ['p', 'Chỉ có một chỗ ngồi: nhìn quanh được, không đi lại. Ảnh nhìn xuống bàn nên quanh phòng để tối.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi mặt bàn là 30 × 24 inch.', 'Băng ghế bên kia bàn: trong ảnh có người ngồi che khuất.', 'Lối ra: đặt ở lối đi bên phải.']],
  ['p', 'Người cùng bàn không dựng. Chữ trên thực đơn và trên vỏ đũa để trống, chỉ vẽ thành vạch.'],
] };
export const sayYear = () => '17/4/2022, 19:56';
export function card(id) {
  const c = {
    noi: ['Nồi đậu phụ hầm', ['Đậu phụ non trong nước cay, ở giữa có quả trứng, thìa còn cắm trong nồi.', 'Theo ảnh lúc 19:56.']],
    com: ['Bát đá cơm trắng', ['Cơm nấu trong bát đá có đai thép, đặt trên đế đen. Bát thép bên trái để xới cơm ra.', 'Theo ảnh lúc 19:56.']],
    'mon-kem': ['Món kèm', ['Dưa chuột trộn cay, giá đỗ, kim chi, chả cá trộn cay, rong biển.', 'Theo ảnh lúc 19:56. "Chả cá" là đoán theo hình.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không thấy cửa quán. Chấm này đặt đoán ở lối đi bên phải.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
