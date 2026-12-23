/* What this place says: what is real and what is guessed, and the one card. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ bảy tấm ảnh anh chụp ngày 18/9/2022, từ 15:36 tới 15:38. Bảy tấm đều nhìn về một phía. Năm tấm tính chung một lúc ra kích thước và chỗ anh đứng.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi mắt anh cao 1,52 m.', 'Đoạn giữa, từ 28 tới 44 m, chỉ thấy từ xa: mặt các cửa hàng ở đó dựng trơn.', 'Phía sau chỗ anh đứng chụp tấm đầu: ảnh không chụp tới, để tường trơn.', 'Lối ra: đặt ở bức tường trơn đó.']],
  ['p', 'Khách không dựng. Biển hiệu và tranh để trống. Kệ hàng sau kính là đoán, chỉ vẽ khối trơn.'],
] };
export function card(id) {
  return id === 'ra-ngoai' ? { title: 'Lối ra', body: [['p', 'Ảnh không chụp tới cửa. Chấm này đặt đoán ở bức tường trơn.'], ['p', 'Muốn đi nơi khác thì bấm Đi đâu.', 'dim']] } : null;
}
