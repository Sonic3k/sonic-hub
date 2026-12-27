/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ mười chín tấm ảnh anh chụp trên bàn tối 28/5/2022, từ 17:59 tới 19:00. Mỗi giờ trong danh sách là một món.'],
  ['p', 'Chỉ có một chỗ ngồi: nhìn quanh được, không đi lại. Phần nào ảnh không thấy thì để tối.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi lọ muối cao 11,7 cm.', 'Phòng ăn phía sau: chỉ có một tấm ảnh, bị nhòe; ghế băng xếp cho hợp.', 'Đĩa bít tết và đĩa bánh: đúng chỗ trên bàn, nhưng xoay hướng nào là đoán.', 'Lối ra: đặt ở lối đi bên trái phòng.']],
  ['p', 'Người cùng bàn và khách không dựng. Chữ trên tờ quảng cáo và hình trong ba khung tranh để trống.'],
] };
export const sayYear = () => '28/5/2022, 17:59–19:00';
export function card(id, w) {
  const h = w?.hour, dish = { h1759: ['Đĩa trống', ['Đĩa và khăn đen cuộn dao dĩa, lúc chưa có món.', 'Theo ảnh lúc 17:59.']], h1806: ['Đĩa rau', ['Rau xanh và rau tím, sốt trắng, bánh mì nướng thái hạt lựu, một quả cà chua bi.', 'Theo ảnh lúc 18:06.']], h1827: ['Bít tết', ['Miếng bò nướng phủ nấm, kèm củ khoai nướng bổ đôi có kem chua và hành lá.', 'Theo ảnh lúc 18:27.']], h1900: ['Bánh phô mai', ['Miếng bánh phô mai rưới sốt đỏ, trên có mấy lá bạc hà.', 'Theo ảnh lúc 18:59–19:00.']] };
  const c = {
    dia: dish[h] || dish.h1759,
    'banh-mi': ['Bánh mì', ['Ổ bánh mì nâu rắc yến mạch, cốc bơ bằng thép.', 'Theo ảnh lúc 18:02–18:06.']],
    tuong: ['Cuối phòng', ['Tường ván gỗ, ba khung tranh dưới đèn rọi, trần dầm gỗ.', 'Theo ảnh lúc 17:59; ảnh nhòe nên chỉ dựng dáng.']],
    'ra-ngoai': ['Lối ra', ['Chấm này đặt đoán ở lối đi bên trái: ảnh chụp ở bàn không thấy lối ra sảnh.', ['a', 'Sảnh chờ lúc 17:42', '/places/black-angus-hall?at=2022-05-29T07:42', 'here'], 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (Array.isArray(t) ? t : i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
