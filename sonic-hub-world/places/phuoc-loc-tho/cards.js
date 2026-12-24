/* What this place says: what is real and what is guessed, and the one card. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Mặt bằng theo bản đồ OpenStreetMap và ảnh chụp từ trên cao của chính phủ Mỹ. Mặt tiền, cổng và chỗ anh đứng tính từ ảnh của anh.'],
  ['p', 'Ngày 29/8/2015 chỉ có ba tấm chụp sân này, đều từ trong xe. Ngày 30/1/2022 có 37 tấm, hầu hết chụp hoa.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Xe trong bãi: đậu đúng ô, từng chiếc là đoán.', 'Lều chợ hoa: hai dãy tính được chỗ, ba dãy còn lại đoán theo hướng nắng.', 'Từng chậu, từng xô hoa: đúng loại, chỗ đặt là đoán.', 'Nhà bên kia đường: đúng chỗ, dựng trơn.']],
  ['p', 'Khách không dựng. Biển hiệu để trống, chỉ giữ tên Phước Lộc Thọ. Bên trong toà nhà và các tượng thờ không dựng.'],
] };
export function card(id) {
  return id === 'ra-ngoai' ? { title: 'Lối ra', body: [['p', 'Lối xe ra đường Bolsa.'], ['p', 'Muốn đi nơi khác thì bấm Đi đâu.', 'dim']] } : null;
}
