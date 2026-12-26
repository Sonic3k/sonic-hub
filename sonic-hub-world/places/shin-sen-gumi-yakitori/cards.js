/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ tấm ảnh anh chụp khay cơm trưa 6/5/2021, lúc 13:24. Tấm thứ hai, lúc 13:40, chụp tờ giấy dán trên bàn: nhờ nó mà biết bàn sơn xám, đặt ngoài trời.'],
  ['p', 'Ảnh chỉ thấy mặt bàn: phố và mặt tiền quán không thấy, nên quanh bàn để tối. Nhìn quanh được, không đi lại.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi bát canh rộng 12 cm.', 'Chiều dài bàn, và chân bàn.', 'Lối ra: đặt ở góc bàn.']],
  ['p', 'Chữ trên vỏ đũa và trên tờ giấy dán để trống.'],
] };
export const sayYear = () => '6/5/2021, 13:24';
export function card(id) {
  const c = {
    'cot-let': ['Cốt lết chiên xù', ['Miếng thịt tẩm bột chiên, cắt bảy lát, rưới nước sốt nâu và rắc vừng, bên dưới là bắp cải thái sợi.', 'Theo ảnh lúc 13:24.']],
    canh: ['Canh miso', ['Bát sơn mài đỏ, hành lá thả quanh mép. Khay còn có bát cơm, bát xa lát sốt cam và đĩa khoai tây trộn.', 'Theo ảnh lúc 13:24.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không thấy phố và quán. Chấm này chỉ để đi ra.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
