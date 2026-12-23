/* What this place says: what is real and what is guessed, and the one card. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Mặt đất, vách đá và đảo Catalina theo số đo độ cao của Cục Địa chất Mỹ. Đường mòn, sân đá, nhà và cây cọ theo bản đồ OpenStreetMap.'],
  ['p', 'Chỗ anh đứng tính từ ảnh: tháp cao 20 m, mặt trời, đảo Catalina. Sai chừng vài mét.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Bụi cây: đúng vùng, từng bụi là đoán.', 'Màu vách đá theo ảnh, từng vết nứt là đoán.', 'Nhà bên sân đá: ảnh chỉ có mặt phía tây, các mặt khác dựng trơn.', 'Hoàng hôn: tính theo ngày. Hai hôm đó anh không chụp hoàng hôn ở đây.', 'Các nhà cạnh hải đăng: ảnh không thấy rõ, không dựng.']],
  ['p', 'Khách không dựng. Bảng thông tin để trống.'],
] };
export function card(id) {
  return id === 'ra-ngoai' ? { title: 'Lối ra', body: [['p', 'Bản đồ vẽ bãi xe ở phía sau, qua ngả này. Ảnh không chụp tới.'], ['p', 'Muốn đi nơi khác thì bấm Đi đâu.', 'dim']] } : null;
}
