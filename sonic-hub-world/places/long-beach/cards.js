/* What this place says: what is real and what is guessed, and the one card. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Mặt đất theo số đo độ cao của Cục Địa chất Mỹ. Lối đi, hải đăng, ghế, cây, cầu và con tàu Queen Mary theo bản đồ OpenStreetMap.'],
  ['p', 'Pháo hoa đọc từng quả từ ba đoạn anh quay lúc 0:01, 0:03 và 0:19, chiếu nối nhau rồi lặp lại. Chỗ bắn cách anh chừng 1,2 km, tính từ lúc thấy sáng tới lúc nghe nổ.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Đèn bên kia bờ: đúng hướng theo ảnh, xa gần là đoán.', 'Đèn dọc lối đi: đoán cách nhau 30 m.', 'Cửa sổ sáng của các toà nhà là đoán.', 'Màu đèn trên hải đăng: ảnh cho thấy có đổi, ở đây để đứng yên.', 'Đèn trên cầu đêm 1/1/2020: ảnh không chụp tới, để tối.']],
  ['p', 'Khách không dựng. Chữ trên ghế đá để trống.'],
] };
export function card(id) {
  return id === 'ra-ngoai' ? { title: 'Lối ra', body: [['p', 'Bản đồ vẽ bãi xe ở phía này.'], ['p', 'Muốn đi nơi khác thì bấm Đi đâu.', 'dim']] } : null;
}
