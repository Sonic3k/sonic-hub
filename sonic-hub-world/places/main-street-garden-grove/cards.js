/* What this place says: what is real and what is guessed, and the one card. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Nhà cửa đứng đúng chỗ theo bản đồ OpenStreetMap; hàng cây theo ảnh chụp từ trên cao của chính phủ Mỹ. Cột đèn, chậu cây, chỗ anh đứng tính từ ảnh của anh.'],
  ['p', 'Ngày 5/12/2021 dựng theo mười lăm tấm ảnh. Ngày 9/10/2021 chỉ có hai tấm ở hiên quán trà. Ngày 23/12/2022 dựng theo một đoạn quay.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Mặt tiền các nhà, trừ góc nhà trắng, quán trà, nhà có ban công bên kia phố.', 'Cây và cột đèn ở phần phố anh không chụp.', 'Từng chiếc xe đỗ, trừ xe đỏ ngày 5/12/2021 và chiếc xe cổ màu bạc ngày 23/12/2022.', 'Chiều cao các nhà.']],
  ['p', 'Khách không dựng. Biển hiệu để trống.'],
] };
export function card(id) {
  return id === 'ra-ngoai' ? { title: 'Lối ra', body: [['p', 'Lối vào bãi xe phía sau phố.'], ['p', 'Muốn đi nơi khác thì bấm Đi đâu.', 'dim']] } : null;
}
