/* The paints, in three boxes, six to a row. The first box has the names that everybody knows, the second those of clothes
   and rooms, a family of colours to a row, the third the strange ones. A hex that the common references agree on, moved only
   as far as it takes to tell the names apart; how it is said, where that is not plain; and one true thing about the name.
   What goes with each is drawn in 35-sketches.js. */
const BOXES = [
  { key: 'basic', rows: ['first', 'everyday', 'screens', 'light', 'heard'] },
  { key: 'dress', rows: ['reds', 'oranges', 'pinks', 'purples', 'blues', 'greens', 'field', 'cloth'] },
  { key: 'rare', rows: ['earths', 'oldblues', 'coppers', 'scarlets', 'odd', 'oddest'] },
];
const PAINTS = [], ROWS = {};
{
  const row = (key, list) => { ROWS[key] = list.map(([id, name, hex, say, tale]) => { const box = BOXES.findIndex(b => b.rows.includes(key)); PAINTS.push({ id, name, hex, say, tale, box, row: key }); return id; }); };
  row('first', [
    ['red', 'Red', '#d9202a', '', 'After black and white, red is the first colour almost every language gives a name to.'],
    ['orange', 'Orange', '#f58220', '', 'The fruit came first. Before it reached England, people there just said “yellow-red”.'],
    ['yellow', 'Yellow', '#ffd91a', '', 'Yolk and yellow grew out of the same old word.'],
    ['green', 'Green', '#2e9b3a', '', 'Green, grass and grow are one family of words.'],
    ['blue', 'Blue', '#1f5fd0', '', 'Many languages have one word for blue and green together.'],
    ['purple', 'Purple', '#86278f', '', 'Its dye was once so dear that emperors kept it for themselves.'],
  ]);
  row('everyday', [
    ['pink', 'Pink', '#f59ab5', '', 'Named after a flower, the pink, whose petals look cut with zigzag scissors.'],
    ['brown', 'Brown', '#7b4b2c', '', 'The word bear probably began as “the brown one”.'],
    ['black', 'Black', '#0c0c0e', '', 'From an old word for burnt.'],
    ['white', 'White', '#fbfbf8', '', 'Wheat is its sister word: the white grain.'],
    ['grey', 'Grey', '#8c8f92', '', 'Grey with an e in England, gray with an a in America.'],
    ['gold', 'Gold', '#e6b422', '', 'Gold and yellow share a root that meant to shine.'],
  ]);
  row('screens', [
    ['cyan', 'Cyan', '#00d4ee', 'SY-an', 'Greek for dark blue. One of the four inks in a printer, with magenta, yellow and black.'],
    ['magenta', 'Magenta', '#cc0e7c', 'muh-JEN-tuh', 'A dye named for the battle of Magenta, in Italy, in 1859.'],
    ['lime', 'Lime', '#8fe01a', '', 'The fruit. Sharper than green.'],
    ['violet', 'Violet', '#7a4ec7', 'VY-uh-lit', 'A small woodland flower. Bluer than purple.'],
    ['turquoise', 'Turquoise', '#3ccfc0', 'TUR-kwoyz', 'French for “Turkish”. The stone came from Persia, by way of Turkey.'],
    ['silver', 'Silver', '#c2c6cb', '', 'The metal. Only one English word rhymes with it: chilver, a ewe lamb.'],
  ]);
  row('light', [
    ['navy', 'Navy', '#1b2a55', 'NAY-vee', 'The coats of British naval officers, since 1748.'],
    ['skyblue', 'Sky Blue', '#87ceeb', '', 'A clear sky by day. It pales towards the edge, and is bluest when you stand with the sun at your back.'],
    ['maroon', 'Maroon', '#6e1a1a', 'muh-ROON', 'From marron, French for chestnut. There is brown in it.'],
    ['rose', 'Rose', '#e0607c', '', 'The flower. In French, its name is simply the word for pink.'],
    ['forest', 'Forest Green', '#1f5c2c', '', 'Pine woods from a distance. American marines have dressed in it since 1912.'],
    ['mint', 'Mint', '#98e8c4', '', 'The herb, though the colour is paler and milkier than any of its leaves.'],
  ]);
  row('heard', [
    ['teal', 'Teal', '#00757a', 'teel', 'A small duck. The stripe past its eye is this colour.'],
    ['olive', 'Olive', '#72701f', 'OL-iv', 'The ones picked before they turn black.'],
    ['cream', 'Cream', '#fff1c4', '', 'What rises to the top of the milk.'],
    ['beige', 'Beige', '#decba4', 'bayzh', 'French for wool as it comes off the sheep, never dyed.'],
    ['tan', 'Tan', '#d1b189', '', 'Crushed oak bark is called tan. It turns hides into leather, and leaves them this colour.'],
    ['peach', 'Peach', '#ffc59b', '', 'The Romans said “Persian apple”. Peach is what is left of “Persian”.'],
  ]);
  row('reds', [
    ['burgundy', 'Burgundy', '#7a1230', 'BUR-gun-dee', 'The red wine of Burgundy, in France. There is purple in it.'],
    ['wine', 'Wine', '#723539', '', 'Red wine, that is. French and German call the same colour bordeaux.'],
    ['crimson', 'Crimson', '#c8143c', 'KRIM-zun', 'From kermes, a tiny insect that was crushed for dye.'],
    ['scarlet', 'Scarlet', '#f42a1e', 'SKAR-lit', 'It was a cloth before it was a colour: the dearest wool there was.'],
    ['brick', 'Brick Red', '#aa3829', '', 'Clay goes into the kiln grey or brown. The iron in it turns this red in the heat.'],
    ['raspberry', 'Raspberry', '#b5174e', 'RAZ-berry', 'The berry. To blow a raspberry is to stick out your tongue and make a rude noise.'],
  ]);
  row('oranges', [
    ['rust', 'Rust', '#bd4a14', '', 'Iron left out in the rain.'],
    ['terracotta', 'Terracotta', '#cf6e4e', 'terr-uh-KOT-uh', 'Italian for baked earth.'],
    ['burntorange', 'Burnt Orange', '#d25a00', '', 'Orange on its way to brown, which is only a dark orange itself.'],
    ['tangerine', 'Tangerine', '#fb8642', 'tan-juh-REEN', 'The small orange that was shipped from Tangier, in Morocco.'],
    ['apricot', 'Apricot', '#f6bb81', 'AY-pri-kot', 'From the Latin for “early ripe”, by way of Greek, Arabic and the languages of Spain.'],
    ['copper', 'Copper', '#b87333', '', 'Named after Cyprus, where the Romans dug it up. The Statue of Liberty was this colour when new.'],
  ]);
  row('pinks', [
    ['blush', 'Blush', '#ebb8b0', '', 'What a cheek does when it is paid a compliment.'],
    ['dustyrose', 'Dusty Rose', '#c58a8c', '', 'Rose with some grey in it, as if the dust had settled. Also sold as old rose.'],
    ['hotpink', 'Hot Pink', '#ff4aa2', '', 'In 1937 the designer Elsa Schiaparelli put her scent in a box of it, and called it shocking.'],
    ['salmon', 'Salmon', '#f69284', 'SAM-un', 'The fish gets its pink from the shrimps it eats. The l is silent.'],
    ['coral', 'Coral', '#ff6442', 'KOR-ul', 'Red coral from the Mediterranean, worn as beads for luck.'],
    ['fuchsia', 'Fuchsia', '#de22b8', 'FYOO-shuh', 'A flower named after Dr Fuchs. That is why the s comes after the ch.'],
  ]);
  row('purples', [
    ['lavender', 'Lavender', '#ae9fe6', 'LAV-in-der', 'The flower in the linen cupboard. It leans to blue.'],
    ['lilac', 'Lilac', '#d0a4d2', 'LY-luk', 'From the Persian for bluish, although it leans to pink.'],
    ['mauve', 'Mauve', '#a9759a', 'mohv', 'French for mallow. In 1856 a boy of eighteen, after a cure for malaria, made the dye: a much stronger purple.'],
    ['plum', 'Plum', '#74335f', '', 'The skin of a ripe one.'],
    ['orchid', 'Orchid', '#cc70d0', 'OR-kid', 'The flower, named in Greek for its two round roots: the word meant testicle.'],
    ['eggplant', 'Eggplant', '#45193f', '', 'At first the name was only for a white kind, the shape and size of an egg.'],
  ]);
  row('blues', [
    ['royalblue', 'Royal Blue', '#2b48d8', '', 'The story goes that a mill in Somerset made it for a dress for Queen Charlotte, and won the prize.'],
    ['babyblue', 'Baby Blue', '#a9d6f5', '', 'In 1918 an American trade paper advised blue for girls, and pink for boys.'],
    ['denim', 'Denim', '#41679a', 'DEN-im', 'Serge de Nîmes: cloth from Nîmes, in France.'],
    ['indigo', 'Indigo', '#3a2a8c', 'IN-dig-oh', 'Greek for “the Indian stuff”. It still dyes jeans.'],
    ['steelblue', 'Steel Blue', '#4a7fae', '', 'Polished steel goes blue at about 300 °C. The hands of fine watches are made that way.'],
    ['midnight', 'Midnight Blue', '#16163f', '', 'By lamplight it looks blacker than black. That is why some dinner jackets are made in it.'],
  ]);
  row('greens', [
    ['sage', 'Sage', '#9baa86', 'sayj', 'The herb. A green with dust on it.'],
    ['emerald', 'Emerald', '#0aa06e', 'EM-uh-ruld', 'The stone. Cleopatra could not get enough of them.'],
    ['jade', 'Jade', '#47af8f', '', 'Spanish for “stone of the side”. Held there, it was thought to cure the kidneys.'],
    ['seafoam', 'Seafoam', '#80d4b8', '', 'Foam is white. This is the water just under it, where the wave breaks.'],
    ['pistachio', 'Pistachio', '#93c572', 'pi-STASH-ee-oh', 'The nut. It is chlorophyll that makes it green, as in a leaf.'],
    ['moss', 'Moss', '#7f8f4d', '', 'A plant without roots. It drinks through its leaves.'],
  ]);
  row('field', [
    ['sand', 'Sand', '#dbc489', '', 'Most sand is quartz, as clear as glass. A little rust on the grains gives it this colour.'],
    ['khaki', 'Khaki', '#a99c6f', 'KAH-kee', 'Urdu for dusty. Soldiers in India dyed their white uniforms the colour of the road.'],
    ['mustard', 'Mustard', '#c79a1b', 'MUSS-terd', 'Crushed seeds and vinegar. Duller than gold.'],
    ['caramel', 'Caramel', '#af6f09', 'KARR-uh-mel', 'Sugar, heated until it turns brown. The chewy sweets have milk and butter in them too.'],
    ['chocolate', 'Chocolate', '#4a2a1a', 'CHOK-lit', 'For most of its history it was a drink. Fry’s of Bristol sold an early bar for eating in 1847.'],
    ['armygreen', 'Army Green', '#4b5320', '', 'Armies once dressed in bright red and blue. Then rifles began to hit from further off.'],
  ]);
  row('cloth', [
    ['ivory', 'Ivory', '#fffceb', 'EYE-vuh-ree', 'Elephant tusk: a white with a little warmth in it.'],
    ['champagne', 'Champagne', '#f6e3c5', 'sham-PAYN', 'The wine, from the part of France that gave it its name. Its bubbles were first thought a fault.'],
    ['camel', 'Camel', '#c19a6b', '', 'The animal, by way of the coat woven from its hair.'],
    ['taupe', 'Taupe', '#8a7a6e', 'tohp', 'French for mole. Look at the fur: brown and grey at once.'],
    ['slate', 'Slate', '#64757f', '', 'The stone of roofs and of school writing boards. Wipe it and you have a clean slate.'],
    ['charcoal', 'Charcoal', '#3b4147', 'CHAR-kohl', 'Wood burnt without air. Softer than black.'],
  ]);
  row('earths', [
    ['ochre', 'Ochre', '#c98430', 'OH-ker', 'Earth with iron in it. People were grinding it a hundred thousand years ago.'],
    ['sienna', 'Sienna', '#a5492b', 'see-EN-uh', 'The earth of Siena, in Italy. Roast it and it goes red.'],
    ['umber', 'Umber', '#6b5b49', 'UM-ber', 'Probably from ombra, shadow, like umbrella. Painters used it for shadows.'],
    ['sepia', 'Sepia', '#5b3f2b', 'SEE-pee-uh', 'Greek for cuttlefish. Its ink was for writing and drawing.'],
    ['russet', 'Russet', '#7d3a1e', 'RUSS-it', 'Rough country cloth first, then the rough brown apple.'],
    ['tawny', 'Tawny', '#b9652c', 'TAW-nee', 'The same word as tanned. Leather, lions and one kind of owl.'],
  ]);
  row('oldblues', [
    ['cobalt', 'Cobalt', '#0047ab', 'KOH-bawlt', 'From kobold, the goblin miners blamed for the ore that made them ill.'],
    ['cerulean', 'Cerulean', '#1588c4', 'suh-ROO-lee-un', 'From a Latin word for the blue of the sky.'],
    ['azure', 'Azure', '#2c8cff', 'AZH-er', 'From the Persian for lapis lazuli. On the way west the first l was taken for “the” and dropped.'],
    ['ultramarine', 'Ultramarine', '#2a2bc0', 'ul-truh-muh-REEN', '“Beyond the sea”. The stone came from Afghanistan: overland first, then by ship to Venice.'],
    ['prussian', 'Prussian Blue', '#0b3350', 'PRUSH-un', 'Made by mistake in Berlin, around 1706, by a man who wanted red. It is in Hokusai’s great wave.'],
    ['periwinkle', 'Periwinkle', '#9da3f0', 'PERR-ee-wink-ul', 'A creeping flower, halfway between blue and violet.'],
  ]);
  row('coppers', [
    ['viridian', 'Viridian', '#3f826d', 'vuh-RID-ee-un', 'Latin for green. A cold one, patented in Paris in 1859.'],
    ['celadon', 'Celadon', '#abcfae', 'SEL-uh-don', 'A shepherd in a French novel who wore pale green ribbons. Then the glaze on Chinese pots.'],
    ['verdigris', 'Verdigris', '#55afa6', 'VUR-dih-gree', '“Green of Greece”. It is what copper does outdoors. The Statue of Liberty was brown once.'],
    ['malachite', 'Malachite', '#1b6d43', 'MAL-uh-kite', 'A banded green stone, named after the leaf of the mallow.'],
    ['chartreuse', 'Chartreuse', '#ddf01b', 'shar-TROOZ', 'A liqueur that French monks make from 130 plants.'],
    ['eaudenil', 'Eau de Nil', '#d5e3b6', 'oh duh NEEL', 'French for “water of the Nile”.'],
  ]);
  row('scarlets', [
    ['vermilion', 'Vermilion', '#da4d28', 'ver-MIL-yun', 'Latin for “little worm”, after the insect that gave red.'],
    ['carmine', 'Carmine', '#940822', 'KAR-mine', 'Cochineal: insects off a cactus, some 70,000 of them to the pound.'],
    ['cerise', 'Cerise', '#de3163', 'suh-REEZ', 'French for cherry.'],
    ['madder', 'Madder', '#b94a4c', 'MAD-er', 'A root. It dyed the coats of the British redcoats.'],
    ['coquelicot', 'Coquelicot', '#ff5012', 'KOHK-lee-koh', 'French for poppy, after the crest of a cock. In 1798 Jane Austen wrote it would be all the fashion.'],
    ['amaranth', 'Amaranth', '#982b59', 'AM-uh-ranth', 'Greek for “never fades”. The flower keeps its colour when dried.'],
  ]);
  row('odd', [
    ['puce', 'Puce', '#844f56', 'pyooss', 'French for flea. Perhaps for the stain that its bite leaves behind.'],
    ['gamboge', 'Gamboge', '#ee9b0c', 'gam-BOHZH', 'The resin of a tree from Cambodia, which is where the name comes from too.'],
    ['isabelline', 'Isabelline', '#eae0d0', 'iz-uh-BEL-in', 'The story goes that Archduchess Isabella kept her shift on until Ostend fell. It took three years.'],
    ['caput', 'Caput Mortuum', '#5a2a27', 'KAP-ut MOR-choo-um', 'Latin for “dead head”: what alchemists called the dregs in the pot.'],
    ['heliotrope', 'Heliotrope', '#d873f5', 'HEE-lee-uh-trope', 'Greek for “turns to the sun”.'],
    ['glaucous', 'Glaucous', '#91a3b0', 'GLAW-kuss', 'The dusty bloom on a grape.'],
  ]);
  row('oddest', [
    ['eigengrau', 'Eigengrau', '#16161d', 'EYE-gun-grow, as in growl', 'German for “own grey”: what you see in total darkness, eyes open or shut. Never quite black.'],
    ['cosmic', 'Cosmic Latte', '#fff8e7', '', 'The average colour of the universe. First announced as turquoise, because of a bug.'],
    ['mountbatten', 'Mountbatten Pink', '#997a8d', 'mount-BAT-un', 'Lord Mountbatten had his warships painted in it, to vanish at dawn and dusk.'],
    ['falu', 'Falu Red', '#913c2d', 'FAH-loo', 'Paint from the copper mine at Falun. Swedish cottages still wear it.'],
    ['payne', 'Payne’s Grey', '#4f6072', 'paynz', 'After William Payne, who painted in watercolour. Softer than black for a storm.'],
    ['tyrian', 'Tyrian Purple', '#5f0f3c', 'TIRR-ee-un', 'From the sea snails of Tyre. Twelve thousand of them made less than a gram and a half.'],
  ]);
}
const paintOf = id => PAINTS.find(p => p.id === id);
if (typeof module !== 'undefined') module.exports = { BOXES, PAINTS, ROWS, paintOf };
