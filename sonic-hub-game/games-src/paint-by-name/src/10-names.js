/* The paints: 84 of them, in three boxes, six to a row. A hex that the common references agree on, moved only as far as
   it takes to tell the names apart; how it is said, where that is not plain; what it is called in Vietnamese; and one
   true thing about the name, in both languages. What each is named after is drawn in 35-sketches.js. */
const BOXES = [
  { key: 'basic', rows: ['first', 'everyday', 'light'] }, { key: 'dress', rows: ['plain', 'reds', 'pinks', 'purples', 'greens'] }, { key: 'rare', rows: ['earths', 'blues', 'coppers', 'scarlets', 'odd', 'oddest'] },
];
const PAINTS = [], ROWS = {};
{
  const row = (key, list) => { ROWS[key] = list.map(([id, name, hex, say, vi, en, vn]) => { const box = BOXES.findIndex(b => b.rows.includes(key)); PAINTS.push({ id, name, hex, say, vi, box, row: key, tale: { en, vi: vn } }); return id; }); };
  row('first', [
    ['red', 'Red', '#d9202a', '', 'đỏ', 'After black and white, red is the first colour almost every language gives a name to.', 'Sau đen và trắng, đỏ là màu đầu tiên mà hầu như ngôn ngữ nào cũng đặt tên.'],
    ['orange', 'Orange', '#f58220', '', 'cam', 'The fruit came first. Before it reached England, people there just said “yellow-red”.', 'Quả cam có trước. Khi chưa biết quả cam, người Anh gọi màu này là “vàng đỏ”.'],
    ['yellow', 'Yellow', '#ffd91a', '', 'vàng', 'Yolk and yellow grew out of the same old word.', '“Yolk” (lòng đỏ trứng) và “yellow” vốn cùng một gốc từ.'],
    ['green', 'Green', '#2e9b3a', '', 'xanh lá', 'Green, grass and grow are one family of words.', '“Green”, “grass” (cỏ) và “grow” (mọc) là họ hàng của nhau.'],
    ['blue', 'Blue', '#1f5fd0', '', 'xanh dương', 'Many languages have one word for blue and green together. In Vietnamese it is xanh.', 'Nhiều ngôn ngữ gọi chung blue và green bằng một từ. Tiếng Việt cũng vậy: “xanh”.'],
    ['purple', 'Purple', '#86278f', '', 'tím', 'Its dye was once so dear that emperors kept it for themselves.', 'Thuốc nhuộm tím từng đắt đến mức vua chúa giữ riêng cho mình.'],
  ]);
  row('everyday', [
    ['pink', 'Pink', '#f59ab5', '', 'hồng', 'Named after a flower, the pink, whose petals look cut with zigzag scissors.', 'Đặt theo tên một loài hoa cẩm chướng, cánh răng cưa như cắt bằng kéo.'],
    ['brown', 'Brown', '#7b4b2c', '', 'nâu', 'The word bear probably began as “the brown one”.', 'Từ “bear” (con gấu) có lẽ ban đầu chỉ có nghĩa là “con nâu”.'],
    ['black', 'Black', '#17171a', '', 'đen', 'From an old word for burnt.', 'Từ một từ cổ có nghĩa là “cháy”.'],
    ['white', 'White', '#fbfbf8', '', 'trắng', 'Wheat is its sister word: the white grain.', '“Wheat” (lúa mì) là chị em với “white”: thứ hạt màu trắng.'],
    ['grey', 'Grey', '#8c8f92', '', 'xám', 'Grey with an e in England, gray with an a in America.', 'Viết grey có chữ e là kiểu Anh (England), gray có chữ a là kiểu Mỹ (America).'],
    ['gold', 'Gold', '#e6b422', '', 'vàng kim', 'Gold and yellow share a root that meant to shine.', '“Gold” và “yellow” chung một gốc từ, nghĩa là “tỏa sáng”.'],
  ]);
  row('light', [
    ['navy', 'Navy', '#1b2a55', 'NAY-vee', 'xanh than', 'The coats of British naval officers, since 1748.', 'Màu áo sĩ quan hải quân Anh từ năm 1748.'],
    ['skyblue', 'Sky Blue', '#87ceeb', '', 'xanh da trời', 'The sky is deepest straight overhead and pales towards the edge. This is halfway down.', 'Trời đậm nhất ở ngay trên đầu, càng ra chân trời càng nhạt. Đây là quãng giữa.'],
    ['lime', 'Lime', '#8fe01a', '', 'xanh chanh', 'The fruit. Sharper than green.', 'Quả chanh xanh. Màu này “chua” hơn xanh lá.'],
    ['violet', 'Violet', '#7a4ec7', 'VY-uh-lit', 'tím violet', 'A small woodland flower. Bluer than purple.', 'Tên một loài hoa rừng nhỏ. Ngả xanh hơn purple.'],
    ['cream', 'Cream', '#fff1c4', '', 'kem', 'What rises to the top of the milk.', 'Lớp béo nổi lên trên mặt sữa.'],
    ['turquoise', 'Turquoise', '#3ccfc0', 'TUR-kwoyz', 'xanh ngọc lam', 'French for “Turkish”. The stone came from Persia, by way of Turkey.', 'Tiếng Pháp nghĩa là “của Thổ Nhĩ Kỳ”. Đá này từ Ba Tư, đi qua đất Thổ mới tới châu Âu.'],
  ]);
  row('plain', [
    ['beige', 'Beige', '#decba4', 'bayzh', 'be', 'French for wool as it comes off the sheep, never dyed.', 'Tiếng Pháp chỉ len để nguyên màu lông cừu, không nhuộm.'],
    ['camel', 'Camel', '#c19a6b', '', 'nâu lạc đà', 'The animal, by way of the coat woven from its hair.', 'Con lạc đà, và chiếc áo khoác dệt từ lông nó.'],
    ['khaki', 'Khaki', '#a99c6f', 'KAH-kee', 'ka ki', 'Urdu for dusty. Soldiers in India dyed their white uniforms the colour of the road.', 'Tiếng Urdu nghĩa là “bụi bặm”. Lính ở Ấn Độ nhuộm quân phục trắng cho giống màu đường đất.'],
    ['taupe', 'Taupe', '#8a7a6e', 'tohp', 'nâu xám', 'French for mole. Look at the fur: brown and grey at once.', 'Tiếng Pháp là con chuột chũi. Lông nó vừa nâu vừa xám.'],
    ['charcoal', 'Charcoal', '#3b4147', 'CHAR-kohl', 'xám than', 'Wood burnt without air. Softer than black.', 'Than củi. Mềm hơn màu đen.'],
    ['ivory', 'Ivory', '#fffceb', 'EYE-vuh-ree', 'trắng ngà', 'Elephant tusk: a white with a little warmth in it.', 'Ngà voi: trắng có pha chút ấm.'],
  ]);
  row('reds', [
    ['burgundy', 'Burgundy', '#7a1230', 'BUR-gun-dee', 'đỏ rượu vang', 'The red wine of Burgundy, in France. There is purple in it.', 'Rượu vang đỏ vùng Burgundy nước Pháp. Đỏ có pha tím.'],
    ['maroon', 'Maroon', '#6e1a1a', 'muh-ROON', 'đỏ nâu', 'From marron, French for chestnut. There is brown in it.', 'Từ marron, tiếng Pháp là hạt dẻ. Đỏ có pha nâu.'],
    ['crimson', 'Crimson', '#c8143c', 'KRIM-zun', 'đỏ thẫm', 'From kermes, a tiny insect that was crushed for dye.', 'Từ kermes, loài côn trùng bé xíu bị nghiền làm thuốc nhuộm.'],
    ['scarlet', 'Scarlet', '#f5330f', 'SKAR-lit', 'đỏ tươi', 'It was a cloth before it was a colour: the dearest wool there was.', 'Ban đầu là tên một loại vải len đắt tiền, sau mới thành tên màu.'],
    ['rust', 'Rust', '#bd4a14', '', 'gỉ sắt', 'Iron left out in the rain.', 'Sắt để ngoài mưa.'],
    ['terracotta', 'Terracotta', '#cf6e4e', 'terr-uh-KOT-uh', 'đất nung', 'Italian for baked earth.', 'Tiếng Ý nghĩa là “đất nung”.'],
  ]);
  row('pinks', [
    ['blush', 'Blush', '#ebb8b0', '', 'hồng phấn', 'What a cheek does when it is paid a compliment.', 'Màu của má khi được khen.'],
    ['peach', 'Peach', '#ffc59b', '', 'hồng đào', 'The Romans said “Persian apple”. Peach is what is left of “Persian”.', 'Người La Mã gọi là “táo Ba Tư”. Chữ peach là phần còn lại của chữ Persian.'],
    ['salmon', 'Salmon', '#f69284', 'SAM-un', 'hồng cá hồi', 'The fish gets its pink from the shrimps it eats. The l is silent.', 'Cá hồi có thịt hồng là nhờ ăn tôm. Chữ l là âm câm.'],
    ['coral', 'Coral', '#ff6442', 'KOR-ul', 'san hô', 'Red coral from the Mediterranean, worn as beads for luck.', 'San hô đỏ Địa Trung Hải, người ta xâu chuỗi đeo lấy may.'],
    ['fuchsia', 'Fuchsia', '#de22b8', 'FYOO-shuh', 'hồng tím', 'A flower named after Dr Fuchs. That is why the s comes after the ch.', 'Loài hoa mang tên bác sĩ Fuchs, nên chữ s đứng sau ch.'],
    ['magenta', 'Magenta', '#cc0e7c', 'muh-JEN-tuh', 'hồng sẫm', 'A dye named for the battle of Magenta, in Italy, in 1859.', 'Thuốc nhuộm đặt theo trận Magenta ở Ý, năm 1859.'],
  ]);
  row('purples', [
    ['lavender', 'Lavender', '#ae9fe6', 'LAV-in-der', 'tím oải hương', 'The flower in the linen cupboard. It leans to blue.', 'Loài hoa hay để trong tủ quần áo cho thơm. Tím ngả xanh.'],
    ['lilac', 'Lilac', '#d0a4d2', 'LY-luk', 'tím tử đinh hương', 'From the Persian for bluish, although it leans to pink.', 'Từ tiếng Ba Tư nghĩa là “hơi xanh”, vậy mà màu này lại ngả hồng.'],
    ['mauve', 'Mauve', '#a9759a', 'mohv', 'tím cẩm quỳ', 'French for mallow. In 1856 a boy of eighteen was after a cure for malaria and got this dye.', 'Tiếng Pháp là hoa cẩm quỳ. Năm 1856, một cậu 18 tuổi định chế thuốc sốt rét thì ra thuốc nhuộm này.'],
    ['plum', 'Plum', '#74335f', '', 'tím mận', 'The skin of a ripe one.', 'Vỏ quả mận chín.'],
    ['indigo', 'Indigo', '#3a2a8c', 'IN-dig-oh', 'chàm', 'Greek for “the Indian stuff”. It still dyes jeans.', 'Tiếng Hy Lạp nghĩa là “thứ của Ấn Độ”. Quần jean giờ vẫn nhuộm bằng nó.'],
    ['denim', 'Denim', '#41679a', 'DEN-im', 'xanh bò', 'Serge de Nîmes: cloth from Nîmes, in France.', '“Serge de Nîmes”: vải của thành Nîmes, nước Pháp.'],
  ]);
  row('greens', [
    ['teal', 'Teal', '#00757a', 'teel', 'xanh mòng két', 'A small duck. The stripe past its eye is this colour.', 'Tên một loài vịt nhỏ. Vệt chạy qua mắt nó chính là màu này.'],
    ['mint', 'Mint', '#98e8c4', '', 'xanh bạc hà', 'The herb, though really the colour of the sweet.', 'Cây bạc hà, nhưng thật ra là màu của viên kẹo bạc hà.'],
    ['sage', 'Sage', '#9baa86', 'sayj', 'xanh xô thơm', 'The herb. A green with dust on it.', 'Lá xô thơm. Xanh như phủ một lớp bụi.'],
    ['olive', 'Olive', '#72701f', 'OL-iv', 'xanh ô liu', 'The ones picked before they turn black.', 'Quả ô liu hái lúc chưa chín đen.'],
    ['emerald', 'Emerald', '#0aa06e', 'EM-uh-ruld', 'ngọc lục bảo', 'The stone. Cleopatra could not get enough of them.', 'Ngọc lục bảo, thứ đá mà Cleopatra mê.'],
    ['mustard', 'Mustard', '#c79a1b', 'MUSS-terd', 'vàng mù tạt', 'Crushed seeds and vinegar. Duller than gold.', 'Hạt cải nghiền với giấm. Đục hơn vàng kim.'],
  ]);
  row('earths', [
    ['ochre', 'Ochre', '#c98430', 'OH-ker', 'vàng đất', 'Earth with iron in it. People were grinding it a hundred thousand years ago.', 'Đất có lẫn sắt. Con người đã nghiền nó làm màu từ một trăm nghìn năm trước.'],
    ['sienna', 'Sienna', '#a5492b', 'see-EN-uh', 'nâu đất Siena', 'The earth of Siena, in Italy. Roast it and it goes red.', 'Đất vùng Siena nước Ý. Nung lên thì đỏ.'],
    ['umber', 'Umber', '#6b5b49', 'UM-ber', 'nâu bóng râm', 'Probably from ombra, shadow, like umbrella. Painters used it for shadows.', 'Có lẽ từ ombra, “bóng râm”, cùng gốc với umbrella. Họa sĩ dùng nó vẽ bóng.'],
    ['sepia', 'Sepia', '#5b3f2b', 'SEE-pee-uh', 'nâu mực nang', 'Greek for cuttlefish. Its ink was for writing and drawing.', 'Tiếng Hy Lạp là con mực nang. Mực của nó từng dùng để viết và vẽ.'],
    ['russet', 'Russet', '#7d3a1e', 'RUSS-it', 'nâu đỏ', 'Rough country cloth first, then the rough brown apple.', 'Ban đầu là vải thô nhà quê, sau thành tên quả táo vỏ nâu sần.'],
    ['tawny', 'Tawny', '#b9652c', 'TAW-nee', 'nâu vàng', 'The same word as tanned. Leather, lions and one kind of owl.', 'Cùng gốc với tanned (da thuộc). Màu của sư tử và một loài cú.'],
  ]);
  row('blues', [
    ['cobalt', 'Cobalt', '#0047ab', 'KOH-bawlt', 'xanh cô ban', 'From kobold, the goblin miners blamed for the ore that made them ill.', 'Từ kobold, con yêu tinh mà thợ mỏ đổ tội vì thứ quặng làm họ ốm.'],
    ['cerulean', 'Cerulean', '#1588c4', 'suh-ROO-lee-un', 'xanh thiên thanh', 'From a Latin word for the blue of the sky.', 'Từ một chữ Latin chỉ màu xanh của bầu trời.'],
    ['azure', 'Azure', '#2c8cff', 'AZH-er', 'xanh lưu ly', 'From the Persian for lapis lazuli. The French took the first l for “the” and dropped it.', 'Từ tiếng Ba Tư chỉ đá lưu ly. Người Pháp tưởng chữ l đầu là mạo từ nên bỏ mất.'],
    ['ultramarine', 'Ultramarine', '#2a2bc0', 'ul-truh-muh-REEN', 'xanh bên kia biển', '“Beyond the sea”. The stone it was ground from came by ship from Afghanistan.', '“Bên kia biển”. Thứ đá nghiền ra nó đi tàu từ Afghanistan tới.'],
    ['prussian', 'Prussian Blue', '#0b3350', 'PRUSH-un', 'xanh Phổ', 'Made by mistake in Berlin, around 1706, by a man who wanted red. It is in Hokusai’s great wave.', 'Ra đời do nhầm ở Berlin khoảng năm 1706, lúc định làm màu đỏ. Có trong tranh Sóng lừng của Hokusai.'],
    ['periwinkle', 'Periwinkle', '#9da3f0', 'PERR-ee-wink-ul', 'xanh dừa cạn', 'A creeping flower, halfway between blue and violet.', 'Hoa dừa cạn, nằm giữa xanh và tím.'],
  ]);
  row('coppers', [
    ['viridian', 'Viridian', '#3f826d', 'vuh-RID-ee-un', 'xanh lục lạnh', 'Latin for green. A cold one, patented in Paris in 1859.', 'Tiếng Latin là “xanh lục”. Một màu xanh lạnh, có bằng sáng chế ở Paris năm 1859.'],
    ['celadon', 'Celadon', '#abcfae', 'SEL-uh-don', 'xanh men ngọc', 'A shepherd in a French novel who wore pale green ribbons. Then the glaze on Chinese pots.', 'Chàng chăn cừu trong một tiểu thuyết Pháp, hay đeo ruy băng xanh nhạt. Rồi thành tên của men ngọc.'],
    ['verdigris', 'Verdigris', '#55afa6', 'VUR-dih-gree', 'xanh gỉ đồng', '“Green of Greece”. It is what copper does outdoors. The Statue of Liberty was brown once.', '“Xanh Hy Lạp”. Đồng để ngoài trời thì ra màu này. Tượng Nữ thần Tự do từng màu nâu.'],
    ['malachite', 'Malachite', '#0fc75b', 'MAL-uh-kite', 'xanh khổng tước', 'A banded green stone, named after the leaf of the mallow.', 'Đá xanh có vân, đặt theo tên lá cây cẩm quỳ.'],
    ['chartreuse', 'Chartreuse', '#ddf01b', 'shar-TROOZ', 'vàng chanh', 'A liqueur that French monks make from 130 plants.', 'Rượu các thầy tu Pháp ngâm từ 130 loại cây.'],
    ['eaudenil', 'Eau de Nil', '#d5e3b6', 'oh duh NEEL', 'xanh nước sông Nin', 'French for “water of the Nile”.', 'Tiếng Pháp nghĩa là “nước sông Nin”.'],
  ]);
  row('scarlets', [
    ['vermilion', 'Vermilion', '#dd4631', 'ver-MIL-yun', 'đỏ son', 'Latin for “little worm”, after the insect that gave red.', 'Tiếng Latin là “con sâu nhỏ”, gọi theo loài côn trùng cho ra màu đỏ.'],
    ['carmine', 'Carmine', '#940822', 'KAR-mine', 'đỏ yên chi', 'Cochineal: insects off a cactus, some 70,000 of them to the pound.', 'Rệp son bám trên xương rồng, chừng 150 con mới được một gam.'],
    ['cerise', 'Cerise', '#de3163', 'suh-REEZ', 'đỏ anh đào', 'French for cherry.', 'Tiếng Pháp là quả anh đào.'],
    ['madder', 'Madder', '#b94a4c', 'MAD-er', 'đỏ thiến thảo', 'A root. It dyed the coats of the British redcoats.', 'Một loài rễ cây. Áo đỏ của lính Anh ngày xưa nhuộm bằng nó.'],
    ['coquelicot', 'Coquelicot', '#ff5012', 'KOHK-lee-koh', 'đỏ hoa mỹ nhân', 'French for poppy, after the crest of a cock. In 1798 Jane Austen wrote it would be all the fashion.', 'Tiếng Pháp chỉ hoa mỹ nhân, gọi theo mào gà. Mốt của mùa đông 1798, theo Jane Austen.'],
    ['amaranth', 'Amaranth', '#982b59', 'AM-uh-ranth', 'đỏ rau dền', 'Greek for “never fades”. The flower keeps its colour when dried.', 'Tiếng Hy Lạp là “không phai”. Chính là cây rau dền.'],
  ]);
  row('odd', [
    ['puce', 'Puce', '#a15c68', 'pyooss', 'nâu tím bọ chét', 'French for flea. It is the mark one leaves on the sheets.', 'Tiếng Pháp là con bọ chét. Màu này là vết nó để lại trên ga giường.'],
    ['gamboge', 'Gamboge', '#ee9b0c', 'gam-BOHZH', 'vàng nhựa cây', 'The resin of a tree from Cambodia, which is where the name comes from too.', 'Nhựa một loài cây ở Campuchia. Cái tên cũng từ Campuchia mà ra.'],
    ['isabelline', 'Isabelline', '#eae0d0', 'iz-uh-BEL-in', 'trắng ố', 'The story goes that Isabella of Spain would not change her shift until a siege was won. It took three years.', 'Chuyện kể công chúa Isabella thề không thay áo lót cho tới khi hạ được thành. Mất ba năm.'],
    ['caput', 'Caput Mortuum', '#5a2a27', 'KAP-ut MOR-choo-um', 'nâu tím sắt', 'Latin for “dead head”: what alchemists called the dregs in the pot.', 'Tiếng Latin là “đầu người chết”. Giới giả kim gọi cặn đáy nồi như vậy.'],
    ['heliotrope', 'Heliotrope', '#d873f5', 'HEE-lee-uh-trope', 'tím vòi voi', 'Greek for “turns to the sun”.', 'Tiếng Hy Lạp nghĩa là “quay về phía mặt trời”.'],
    ['glaucous', 'Glaucous', '#6e8db8', 'GLAW-kuss', 'xanh phấn nho', 'The dusty bloom on a grape.', 'Lớp phấn mờ trên vỏ quả nho.'],
  ]);
  row('oddest', [
    ['eigengrau', 'Eigengrau', '#16161d', 'EYE-gun-grow', 'xám trong bóng tối', 'German for “own grey”: what you see in the dark with your eyes open.', 'Tiếng Đức là “màu xám của riêng mình”: thứ bạn thấy khi mở mắt trong bóng tối.'],
    ['cosmic', 'Cosmic Latte', '#fff8e7', '', 'màu của vũ trụ', 'The average colour of the universe. First announced as turquoise, because of a bug.', 'Màu trung bình của vũ trụ. Lúc đầu công bố là xanh ngọc, vì phần mềm bị bug.'],
    ['mountbatten', 'Mountbatten Pink', '#997a8d', 'mownt-BAT-un', 'hồng tàu chiến', 'Lord Mountbatten had his warships painted in it, to vanish at dawn and dusk.', 'Huân tước Mountbatten cho sơn tàu chiến màu này để lẩn đi lúc rạng sáng và chập tối.'],
    ['falu', 'Falu Red', '#913c2d', 'FAH-loo', 'đỏ nhà gỗ Thụy Điển', 'Paint from the copper mine at Falun. Swedish cottages still wear it.', 'Sơn làm từ mỏ đồng Falun. Nhà gỗ Thụy Điển giờ vẫn sơn màu này.'],
    ['payne', 'Payne’s Grey', '#4f6072', 'paynz', 'xám mây mưa', 'After William Payne, who painted in watercolour. Softer than black for a storm.', 'Theo tên William Payne, một họa sĩ màu nước. Vẽ mây giông thì dịu hơn màu đen.'],
    ['tyrian', 'Tyrian Purple', '#5f0f3c', 'TIRR-ee-un', 'tía thành Tyre', 'From the sea snails of Tyre. Twelve thousand of them made a gram and a half.', 'Từ ốc biển thành Tyre. Mười hai nghìn con mới được một gam rưỡi.'],
  ]);
}
const paintOf = id => PAINTS.find(p => p.id === id);
if (typeof module !== 'undefined') module.exports = { BOXES, PAINTS, ROWS, paintOf };
