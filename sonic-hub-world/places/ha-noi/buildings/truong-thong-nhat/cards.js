/* What the dots at the school say: what stands there, by which picture, what is a guess. No name and no face of anybody. [id, metres on the school's axes (index.js), over the lane, how wide] */
const p = t => ['p', t], src = t => ['p', t, 'src'], AIR = 'ảnh từ trên không các năm 2000, 2002, 2008, 2010, 2012 và 2017';
export const DOTS = [['tn-cong', 15.9, -5.4, 1.5, 0.5], ['tn-san-khau', -2.2, 6.4, 1.5, 0.6], ['tn-lop-bac', -8.2, -9.4, 1.45, 0.5], ['tn-lop-nam', -10.6, 26.3, 1.45, 0.5], ['tn-trong', 9.3, -9.2, 1.35, 0.45], ['tn-xe', 14.2, 6.6, 1.2, 0.45], ['tn-vuon', -35.2, 9.2, 1.4, 0.6], ['tn-san-khau-moi', -11.8, -4.6, 1.5, 0.5]];
const OLD = {
  'tn-cong': ['Cổng trường, ngõ 210 Đội Cấn', p('Từ Đội Cấn đi vào, rẽ phải rồi rẽ trái theo bức tường nhà xưởng là tới. Qua cổng, phòng bảo vệ bên trái, trước mặt là cả cái sân.'), src('Tường, cổng và phòng bảo vệ đứng theo ' + AIR + ', đối lại với ảnh chụp dọc ngõ năm 2018. Cổng những năm 2001 tới 2005 chưa thấy trong tấm ảnh nào: màu vôi, cánh sắt và chữ trên biển là đoán.')],
  'tn-san-khau': ['Sân khấu', p('Bục xây liền trước nhà hai tầng, mặt lát gạch hoa, trên tường hàng chữ "Tiên học lễ, hậu học văn", hai bên là hai bảng thi đua. Ngày tổng kết thì căng phông xanh: anh đứng chụp ảnh lớp ở đây các năm 2002, 2003 và 2005.'), src('Theo bảy tấm ảnh lớp của anh. Khổ bục, cửa sổ, ban công, hàng chữ đo ngay trên ảnh. Muốn thấy phông thì chọn cuối tháng 5 của ba năm ấy.')],
  'tn-lop-bac': ['Dãy phòng học phía bắc', p('Nhà một tầng mái bằng, tường vôi vàng cam, hàng cột hiên đầu quét trắng, trên cửa mỗi lớp có tấm biển đen ghi số phòng và hai lớp học chung sáng chiều.'), src('Theo ảnh lớp năm 2004 và 2005. Biển P.16 lớp 8B, lớp 7A và lớp 7B đọc được trong ảnh; các biển khác, trong đó có 7G, 8G, 9G của anh, là đoán, nên phòng nào của lớp anh thì chưa biết. Bàn ghế và bảng bên trong cũng là đoán.')],
  'tn-lop-nam': ['Dãy phòng học phía nam', p('Vẫn kiểu nhà một tầng ấy, quay mặt lên phía bắc, dài gần hết sân.'), src('Mái và chiều dài theo ảnh từ trên không năm 2000 và 2002. Mặt trước chưa có ảnh nào chụp thẳng, làm theo dãy phía bắc; bên trong là đoán.')],
  'tn-trong': ['Trống trường', p('Cái trống đặt cuối hiên, cạnh lối từ cổng vào.'), src('Chỗ đặt trống là đoán, chưa thấy trong ảnh.')],
  'tn-xe': ['Nhà để xe', p('Mái tôn dựa tường ngõ, xe đạp của học sinh dựng thành hàng.'), src('Mái tôn ở chỗ này thấy trong ảnh từ trên không; xe là đoán.')],
  'tn-vuon': ['Vườn cây sau sân', p('Nửa phía tây của trường là đất trống dưới xà cừ và muồng, ra tới bờ mương.'), src('Tán cây theo ảnh từ trên không năm 2000 và 2002; từng cây loại gì, cao bao nhiêu là đoán.')],
};
const LATER = {
  'tn-cong': ['Cổng trường, ngõ 210 Đội Cấn', p('Trường đã xây lại sau những năm anh học. Lối vào giờ hẹp hơn, bên cạnh là bảng thông báo.'), src('Theo ảnh chụp dọc ngõ tháng 9/2018.')],
  'tn-san-khau': ['Nhà hai tầng cũ', p('Bục cũ còn đó, nhà lợp thêm mái tôn. Sân khấu dùng hằng ngày đã chuyển sang trước dãy nhà ba tầng.'), src('Mái theo ảnh từ trên không từ năm 2008; mặt nhà sau 2008 chưa có ảnh nào chụp gần, giữ như trước.')],
  'tn-san-khau-moi': ['Sân khấu trước dãy ba tầng', p('Bục dưới mái tôn, cột cờ dựng bên cạnh. Sau lưng là dãy phòng học ba tầng dài gần sáu chục mét.'), src('Chỗ đứng theo ảnh từ trên không từ 10/2008. Mặt nhà và phông là đoán. Dãy cũ phá năm nào thì không rõ: ảnh lớp tháng 5/2005 còn thấy, ảnh 10/2008 đã là nhà mới; ở đây lấy giữa năm 2006.')],
  'tn-xe': ['Nhà để xe', p('Mái tôn dựa tường ngõ.'), src('Thấy trong ' + AIR + '.')],
  'tn-vuon': ['Vườn cây sau sân', p('Xà cừ và muồng ở nửa phía tây của trường.'), src('Theo ảnh từ trên không các năm 2008 tới 2017; loại cây là đoán theo tán.')],
};
export const card = (id, { date } = {}) => { const q = (!date || date < '2006-07' ? OLD : LATER)[id]; return q ? { title: q[0], body: q.slice(1) } : null; };
