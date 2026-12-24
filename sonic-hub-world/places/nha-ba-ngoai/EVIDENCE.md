# The grandmother's house on Cầu Gỗ — what it rests on

Built in December 2026 from family pictures of 1993–2018 in the hub. **This page and this repository are public**: the number of the house, names of the family and the pictures' own numbers stay out of both.

Metres: x east, z away from the street, y up; the origin in the middle of the long room's front wall, inside, on the floor. The plan is drawn at the head of `plan.js`.

## What the pictures show

The house lies behind the shops of the street: a passage beside a shop, a small yard under the open sky, a long room behind four leaves of dark wood with frosted glass and white scrolls, the stair, a kitchen, two rooms above.

| Phase | From pictures of | What stands there |
|---|---|---|
| 1993–1997 | the middle of the nineties, several Tết | blue-black cloth sofa, black lacquer table with mother-of-pearl, a tall carved mirror, grey cement tiles, a folding table in the middle |
| 1998–2003 | Tết 1999, 2002 | the wall painted with a garden of tulips, the altar cabinet in the middle of the back wall, a motorbike before the painting; the first computer of the house (his own journal: 1999–2000) |
| 2004–2007 | 2004, 2005 | the front half an office: desks, computers |
| 2008–2009 | 2008, Tết 2009 | carved chairs with round *thọ* medallions, a glass table under lace, a light wooden counter with helmets |
| January–October 2010 | spring 2010 | fresh walls, the painting gone, the stair opened to the room, a television under it |
| November 2010–2014 | Tết 2011–2013, 2013 | white floor tiles, peach branches, a new kitchen |
| 2015–2018 | 2015–2018 | the same rooms, a rockery and hanging pots in the yard; the bedroom of 2018 |

The page starts in 2008. A boundary is the first picture that shows the change, or the year's end where none does. The rooms are built as of the pictures up to 2013; later ones only add what is plainly new.

## What is guessed

- The size of the long room (3.4 × 8.2 m) and of what lies behind it: worked out from tiles, doors and furniture of known size; the passage and the yard only from the way light and walls run in the pictures.
- The front of the house on the street is not theirs and is drawn as one of the street's shops.
- The rooms above before 2018 (furniture put in after a few pictures of 2000–2005), the kitchen before 2013, whatever stood outside the frames.
- In 1999 the dining table stands a little further back than the pictures would have it, so that one can walk past the computer.

## Shapes and light

`data/make/house_make.py` (shapes), `pics.py` (every picture they wear is drawn there), `bake_house.py` (`python3 bake_house.py out phases hours`), `solids_house.py`; read by `engine/rooms.js`. `node places/nha-ba-ngoai/checks.mjs` walks from the street to the upper floor in every phase.
