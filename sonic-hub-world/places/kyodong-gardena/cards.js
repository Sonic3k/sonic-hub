/* What this place says: the cards behind the bright dots, and what is real and what is guessed. */
export const notes = { title: 'Chỗ nào là thật, chỗ nào là đoán', body: [
  ['p', 'Dựng từ hai tấm ảnh anh chụp khay ăn: 2/5/2021 lúc 14:28 và 27/5/2021 lúc 18:59.'],
  ['p', 'Ảnh chỉ thấy mặt bàn: không biết phòng ăn ra sao, nên quanh bàn để tối. Nhìn quanh được, không đi lại.'],
  ['p', 'Những chỗ đoán:'],
  ['ul', ['Thước đo: coi khay là 16 × 12 inch.', 'Hai lần ngồi cùng một kiểu bàn: vân gỗ giống nhau, bàn nào thì không biết.', 'Lối ra: đặt ở góc bàn.']],
  ['p', 'Chữ trên vỏ đũa để trống, chỉ vẽ thành vạch.'],
] };
export const sayYear = () => '2/5 và 27/5/2021';
export function card(id, w) {
  const second = w?.phase === '2021-05-27', c = {
    mon: second ? ['Mì tương đen', ['Sợi mì to dưới lớp tương đen lẫn thịt và hành, trên rắc dưa chuột thái sợi.', 'Theo ảnh 27/5/2021, 18:59.']] : ['Hộp cơm', ['Cơm trắng, một chiếc há cảo rán, bò xào súp lơ xanh với hành tây.', 'Theo ảnh 2/5/2021, 14:28.']],
    'cu-cai': ['Củ cải vàng', ['Củ cải muối vàng thái nửa vòng, đĩa trắng.', second ? 'Theo ảnh 27/5/2021.' : 'Theo ảnh 2/5/2021.']],
    'ra-ngoai': ['Lối ra', ['Ảnh không thấy phòng ăn và cửa quán. Chấm này chỉ để đi ra.', 'Muốn đi nơi khác thì bấm Đi đâu.']],
  }[id];
  return c ? { title: c[0], body: c[1].map((t, i, a) => (i === a.length - 1 ? ['p', t, 'dim'] : ['p', t])) } : null;
}
