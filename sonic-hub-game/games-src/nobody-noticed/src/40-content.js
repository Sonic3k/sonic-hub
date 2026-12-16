/* The museum: its rooms, its pictures, what each one lost, and what people say in front of them.

   A picture's `losses` are where paint came off: the middle and the reach of each (in the picture's own pixels), and
   `of`, what is painted there, as a visitor would call it. `to` is the colour that was there (worked out from the
   picture itself by tools/measure.py, which writes it here). `tubes` are the paints laid out for it; every loss can be
   matched with those. */
const ROOMS = [
  { key: 'morning', name: 'The Morning Room', wall: '#87a08c', deep: '#5c7766', frame: ['gilt', 'walnut', 'white', 'gilt'] },
  { key: 'long', name: 'The Long Gallery', wall: '#b4705c', deep: '#84483a', frame: ['gilt', 'black', 'white', 'walnut'] },
  { key: 'blue', name: 'The Blue Room', wall: '#4d7296', deep: '#304f70', frame: ['walnut', 'gilt', 'white', 'gilt'] },
];
/** how many of a room's pictures must be back on the wall before the next room opens */
const ROOM_NEEDS = 3;

const PICTURES = [
  { key: 'lemons', room: 'morning', title: 'Lemons on a Blue Cloth', w: 1250, h: 1000, tubes: ['white', 'yellow', 'ochre', 'cerulean', 'ultra'],
    losses: [{ x: 524, y: 938, rx: 62, ry: 46, of: 'the cloth', to: '#3d709f' }, { x: 1150, y: 128, rx: 76, ry: 82, of: 'the wall', to: '#bca783' }, { x: 206, y: 838, rx: 58, ry: 50, of: 'that lemon', to: '#f4cf35' }],
    says: ['Somebody should eat those before they turn.', 'I had a jug like that. The cat had it, rather.'] },
  { key: 'ferry', room: 'morning', title: 'The Last Ferry', w: 1250, h: 1000, tubes: ['white', 'yellow', 'ochre', 'red', 'ultra'],
    losses: [{ x: 250, y: 96, rx: 88, ry: 66, of: 'the sky', to: '#7b769e' }, { x: 1010, y: 352, rx: 92, ry: 50, of: 'the pink in the sky', to: '#e9b79f' }, { x: 1120, y: 506, rx: 74, ry: 44, of: 'the light over the sea', to: '#fad6a7' }, { x: 392, y: 818, rx: 90, ry: 50, of: 'the sea', to: '#b99091' }],
    says: ['I missed that one, once. Best evening I ever had.', 'You can tell the soup is already finished on board.'] },
  { key: 'barn', room: 'morning', title: 'The Red Barn, August', w: 1250, h: 1000, tubes: ['white', 'yellow', 'ochre', 'red', 'cerulean', 'ultra', 'black'],
    losses: [{ x: 660, y: 92, rx: 90, ry: 62, of: 'the sky', to: '#468bc7' }, { x: 852, y: 561, rx: 92, ry: 25, of: 'the barn', to: '#8d3931' }, { x: 560, y: 752, rx: 88, ry: 50, of: 'the field', to: '#d7a946' }, { x: 812, y: 392, rx: 78, ry: 34, of: 'the roof', to: '#69737c' }],
    says: ['That is a nine-bale afternoon if ever I saw one.', 'You can smell it, can’t you? No? Just me.'] },
  { key: 'halt', room: 'morning', title: 'Snow at the Halt', w: 1000, h: 1250, tubes: ['white', 'sienna', 'cerulean', 'ultra', 'black'],
    losses: [{ x: 660, y: 120, rx: 84, ry: 70, of: 'the sky', to: '#9cacc4' }, { x: 850, y: 980, rx: 86, ry: 84, of: 'the shadow on the snow', to: '#b7c4dd' }, { x: 822, y: 700, rx: 64, ry: 52, of: 'the brickwork', to: '#894937' }, { x: 120, y: 1150, rx: 70, ry: 56, of: 'the snow', to: '#d2d9e7' }],
    says: ['He has the stove going in there. Look at him.', 'Nothing is coming, and he is delighted about it.'] },

  { key: 'glass', room: 'long', title: 'Greenhouse, Noon', w: 1000, h: 1250, tubes: ['white', 'yellow', 'red', 'cerulean', 'viridian', 'black'],
    losses: [{ x: 66, y: 256, rx: 56, ry: 58, of: 'the glass', to: '#cee8e8' }, { x: 78, y: 1186, rx: 60, ry: 50, of: 'the big leaf', to: '#1d5137' }, { x: 298, y: 1210, rx: 58, ry: 30, of: 'the floor', to: '#ae5739' }, { x: 628, y: 1066, rx: 46, ry: 40, of: 'the watering can', to: '#6b9095' }],
    says: ['Put the can down where you can find it, I always say.', 'It is warmer on this side of the room. I checked.'] },
  { key: 'pool', room: 'long', title: 'The Pool in October', w: 1100, h: 1100, tubes: ['white', 'ochre', 'umber', 'cerulean', 'viridian'],
    losses: [{ x: 716, y: 530, rx: 64, ry: 54, of: 'the water', to: '#41acb4' }, { x: 544, y: 428, rx: 76, ry: 52, of: 'the deep end', to: '#237485' }, { x: 620, y: 1044, rx: 80, ry: 36, of: 'the paving', to: '#d6bd9a' }, { x: 690, y: 196, rx: 70, ry: 38, of: 'the shade on the paving', to: '#bca892' }],
    says: ['One more swim, they said. Nobody did.', 'Who is going to fish all those out?'] },
  { key: 'umbrella', room: 'long', title: 'One Red Umbrella', w: 1000, h: 1250, tubes: ['white', 'yellow', 'red', 'cerulean', 'black'],
    losses: [{ x: 520, y: 130, rx: 90, ry: 78, of: 'the sky', to: '#9da8ad' }, { x: 412, y: 738, rx: 50, ry: 24, of: 'the umbrella', to: '#da4130' }, { x: 900, y: 1006, rx: 84, ry: 46, of: 'the wet pavement', to: '#99a1a4' }, { x: 500, y: 590, rx: 42, ry: 56, of: 'the mist', to: '#b9b9ad' }],
    says: ['She is early. People who carry red umbrellas always are.', 'I left mine on the tram.'] },
  { key: 'cat', room: 'long', title: 'The Cat Has the Window', w: 1000, h: 1250, tubes: ['white', 'yellow', 'ochre', 'red', 'rose', 'black'],
    losses: [{ x: 58, y: 590, rx: 50, ry: 62, of: 'the wallpaper', to: '#7e404e' }, { x: 478, y: 688, rx: 42, ry: 52, of: 'the cat', to: '#de8c3d' }, { x: 244, y: 236, rx: 46, ry: 60, of: 'the curtain', to: '#f4e4c4' }, { x: 330, y: 1000, rx: 84, ry: 46, of: 'the dark under the window', to: '#5f333c' }, { x: 574, y: 1124, rx: 66, ry: 18, of: 'the sun on the table', to: '#dcb179' }],
    says: ['That is not his window. That has never stopped one.', 'There is a bird. I can’t see it, but look at the ears.'] },

  { key: 'boats', room: 'blue', title: 'Boats, Asleep', w: 1250, h: 1000, tubes: ['white', 'yellow', 'ochre', 'red', 'cerulean', 'ultra'],
    losses: [{ x: 412, y: 904, rx: 84, ry: 27, of: 'the blue boat', to: '#2b5f92' }, { x: 1058, y: 871, rx: 84, ry: 25, of: 'the yellow boat', to: '#e0a92f' }, { x: 142, y: 918, rx: 80, ry: 46, of: 'the water', to: '#70a5af' }, { x: 640, y: 456, rx: 88, ry: 11, of: 'the quay', to: '#c8b69c' }, { x: 294, y: 684, rx: 60, ry: 18, of: 'the red boat', to: '#c1402f' }],
    says: ['They go out at four. Don’t wake them.', 'I would live in the yellow one. The house, not the boat.'] },
  { key: 'tram', room: 'blue', title: 'Night Tram', w: 1000, h: 1250, tubes: ['white', 'yellow', 'ochre', 'rose', 'ultra', 'viridian', 'black'],
    losses: [{ x: 500, y: 150, rx: 90, ry: 84, of: 'the night sky', to: '#252e59' }, { x: 410, y: 838, rx: 46, ry: 30, of: 'the tram’s green', to: '#809d80' }, { x: 190, y: 964, rx: 78, ry: 28, of: 'the street', to: '#31345a' }, { x: 408, y: 650, rx: 34, ry: 50, of: 'the light inside', to: '#fde3a5' }],
    says: ['Number four. It never came when I was cold.', 'They are not talking, those two. They will by the terminus.'] },
  { key: 'hut', room: 'blue', title: 'Above the Hut', w: 1000, h: 1250, tubes: ['white', 'ochre', 'rose', 'cerulean', 'ultra', 'black'],
    losses: [{ x: 830, y: 160, rx: 86, ry: 72, of: 'the night', to: '#364a7f' }, { x: 610, y: 486, rx: 78, ry: 46, of: 'the mountain', to: '#7b86b4' }, { x: 86, y: 500, rx: 64, ry: 30, of: 'the last of the light', to: '#c39aa0' }, { x: 250, y: 806, rx: 84, ry: 32, of: 'the far hills', to: '#3b537e' }, { x: 640, y: 1090, rx: 70, ry: 40, of: 'the dark slope', to: '#223c57' }],
    says: ['Somebody is up. Somebody is always up.', 'Three hours’ walk, and the last one is the good one.'] },
  { key: 'orchard', room: 'blue', title: 'The Orchard Ladder', w: 1000, h: 1250, tubes: ['white', 'yellow', 'sienna', 'cerulean', 'ultra', 'viridian', 'black'],
    losses: [{ x: 130, y: 70, rx: 84, ry: 54, of: 'the sky', to: '#89bad8' }, { x: 480, y: 978, rx: 84, ry: 46, of: 'the grass', to: '#5d843c' }, { x: 656, y: 880, rx: 30, ry: 78, of: 'the trunk', to: '#5d4736' }, { x: 880, y: 800, rx: 78, ry: 34, of: 'the far field', to: '#94b357' }],
    says: ['She has gone in for her tea and left her hat.', 'The good ones are always at the top.'] },
];

/** How near a visitor can come before they see the repair, by the match: the last of these whose `from` is reached. */
const TIERS = [
  { from: 0, one: 'You can see it from the door.', stamp: 'Seen from the door', who: 'guard' },
  { from: 70, one: 'It shows from across the room.', stamp: 'Seen across the room', who: 'child' },
  { from: 82, one: 'It shows at arm’s length.', stamp: 'Seen at arm’s length', who: 'gent' },
  { from: 90, one: 'You’d have to put your nose to it.', stamp: 'Seen nose to canvas', who: 'critic' },
  { from: 95, one: 'Gone. Nobody will notice.', stamp: 'Nobody noticed', who: 'loupe' },
];
const tierOf = match => { let t = 0; TIERS.forEach((x, i) => { if (match >= x.from) t = i; }); return t; };
/** a picture is as good as the patch that gives it away */
const tierOfAll = matches => tierOf(Math.min(...matches));

/** What is said when the patch is seen. {it}: what is painted there; {off}: how it is wrong. None of these make {it} a subject: some are many things. */
const SEEN = {
  guard: ['Too {off}. {It}. I can see it from here, and I only came in for my sandwich.', '{It}. Far too {off}. Who let you near the paint?'],
  child: ['Mum! Look at {it}! So {off}!', 'Somebody coloured in {it}. And got it too {off}.'],
  gent: ['I have looked at this one for thirty years, and I never saw {it} that {off}.', 'Hm. Somebody has been at {it}. A little too {off}, if you ask me.'],
  critic: ['There. No. Yes: there. {It}. A breath too {off}.', 'Very good. Very nearly. But {it}? A shade too {off}.'],
};
const CLEAN = ['Not a mark on it. And I did look.', 'I was told something had happened to this one. Nonsense.'];
const OWN_SAYS = ['Who painted this? They should do more.', 'Now that one I would have at home.'];
const fillIn = (line, it, off) => line.replace('{it}', it).replace('{It}', it[0].toUpperCase() + it.slice(1)).replace('{off}', off);
/** in a few words under the number: too green, and a bit dark */
const howOff = off => `Too ${off[0]}${off[1] ? `, and a bit ${off[1]}` : ''}.`;
