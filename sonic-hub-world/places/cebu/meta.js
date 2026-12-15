/* What the site needs to know about this world before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'cebu',
  engine: 'world',                      // run by engine/world/app.js: the ground comes as the eye moves
  title: 'Cebu',
  sub: 'IT Park · 2020–2021',
  kind: 'Vùng',
  where: 'Cebu City, Philippines',
  /* his stay: he flew in on 19/11/2020 (his pictures from the plane, the room that evening; those of October and of
     14–15/11 are of Manila); he left on 6/3/2021 (in the lift with his luggage, then at the airport). It opens in 2021, as he asked for it */
  years: { from: 2020, to: 2021, start: 2021 },
  /* Sonic Hub names moments on Vietnam's clock; Cebu's stands an hour ahead of it */
  tz: 1,
  /* three hours of his days there: a morning, the walk in IT Park at half past five (his pictures of 5/3/2021,
     17:27–17:42), the evening (the lights, the cranes on Avida Riala: his pictures from the window at night) */
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng sớm từ phía đông, trời ẩm, nhiều mây trắng' },
    { id: 'chieu', from: 16, label: 'Chiều 17:30', name: 'Chiều, 17:30', say: 'nắng xuống thấp phía tây, đi dạo trong IT Park' },
    { id: 'toi', from: 18, label: 'Tối 19:30', name: 'Tối, 19:30', say: 'đèn đường, đèn các toà, đèn chợ Sugbo Mercado' },
  ],
  intro: 'Cebu IT Park năm 2020–2021, nơi anh ở và làm việc đợt onsite: căn studio tầng 23 tháp 2 Avida Towers Cebu, chỗ làm ở tầng trệt toà eBloc 3, chợ đêm Sugbo Mercado ngay dưới nhà, The Pyramid, Central Bloc. Đi bộ được khắp khu IT Park và các con phố quanh nó, trên mạng đường thật của OpenStreetMap; chạm chấm sáng ở cửa sảnh tháp 2 để lên phòng.',
  blurb: 'Khu Cebu IT Park những tháng cuối 2020 đầu 2021: tháp Avida với dải tường màu đất nung, chợ Sugbo Mercado với cổng bóng đèn, các toà văn phòng, hàng cọ trên dải phân cách; vào cửa sảnh tháp 2 là lên căn studio của anh, nhìn ra cửa sổ thấy Avida Riala đang lên, núi Cebu phía xa.',
  aria: 'Đi bộ trong Cebu IT Park, Philippines, dựng 3D, những năm 2020–2021: Avida Towers Cebu, eBloc 3, Sugbo Mercado.',
  plan: null,
};
