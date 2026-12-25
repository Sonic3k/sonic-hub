# Line 98

Lines 98 by its own rules: nine squares by nine, balls of seven colours, five of a colour in a line are yours, three more
come up after every move that takes nothing. It is one page that needs nothing beside it, and the portal serves it at
`/games/line-98` (`../../public/games/line-98.html`).

The board is one thing on a table by a window, and everything about the game is told by that thing:

- **The band.** Every line taken is laid round the board as a piece of its colour, as long as its points. Half way round
  is what the player usually makes, all the way round is the best they ever made (100 until they have made more).
- **The light.** A game begins in the morning. The sun goes down as the band comes to half way, the lamp is lit, and the
  sun comes up again as the best is passed. Nothing on the screen has to say how a game is going.
- **The back of the board.** Whatever is not the game is written there: who plays, the games played, the settings, the
  rules. The board turns over to show it. When a game ends its band comes off the board, is pulled straight and lies down
  among the bands of the games before it.
- **A move stays where it happens.** Picking a ball marks that ball and nothing else; pointing at a square puts small, still
  marks on the way there; the rest of the board is left alone. Every square of the way is a note, so every move is a run of
  its own. What is grand is kept for what is rare (see *How much is too much*).

The board can be made of eight things, changed at any moment without touching the game, or by itself with every new one
(a setting):

| | the balls | moving | a line taken |
|---|---|---|---|
| Glass | marbles in a walnut board; the sun goes through them and throws their colour on the wood | roll, and rock in their cup | flies to the band and is laid in as a rod of glass |
| Billiards | pool balls on green cloth | roll as a real one turns, and stop with the number up | a pocket opens under each; they run back under the table to the trough |
| Stone | jasper, tiger's eye, amber, malachite, lapis, charoite and howlite on marble | roll heavily | light comes up in the cracks, each breaks, and its pieces go into the brass |
| Ink | drops in a white dish; two of one colour side by side run together | draw out along the way and quiver | each opens into a cloud, and the colour runs down the gutter |
| Wool | pompoms on a knitted blanket | hop, and squash as they land | each comes undone, its thread pulled away and wound on at the edge |
| Planets | seven worlds on a chart of the sky | glide, and leave dust | fall in on themselves, and what is left goes off to the rings |
| Neon | rings of tube over a wet street | the ring opens, its light runs along the way and closes to a ring again | flare and burn out, and the light jumps to the tube round the board |
| 98 | the first program: grey squares, sixteen colours, the counter in green | from square to square, as it did | gone in five pictures |

**The rules are the same in every look**: there is one `engine/rules.js`, and no look can reach into it.

Made for playing long and often: the game is written down after every move and taken up again on any device; a move can
be made while the last is still being shown, and what is shown hurries to keep up; a ball can be tapped or drawn; the way
it would take is shown first; one step can be taken back; the keys do everything too (arrows, Enter, Z undo, N new game,
T look, M sound); each colour can be given a sign; the end of a game is cut short by a touch or a key; and while the player
thinks the page draws little, or nothing with the background standing still.

## How much is too much

A game goes on for hours and there is always another one, so how much may happen on the screen goes by how often it does:

| how often | what | how much |
|---|---|---|
| all the time | the leaves' shadows, the stars, the planets turning, the rain | stirs slowly, and can be switched off (*Moving background* in the settings, or the machine's own wish for less motion) |
| at every move | picking, the way there, the roll, the three that come up | stays on the ball and its way, and is told in about half a second; quieter than a line, and not felt in the hand |
| every few moves | a line of five | the look's own ending, on the line and between it and the rim |
| now and then | six and more, two lines at once | the balls round it feel it, each look in its own way (`shock`); in Neon the longer line burns brighter |
| once in a game at most | the best is passed | a light runs once round the rim over everything that was taken and throws off sparks (`Band.lap`), and the sun comes up |

Why so: players do best, and play longest, with a middling amount of effects, and worse with none or with very many
([Kao 2020](https://doi.org/10.1016/j.entcom.2020.100359)); effects that come with success make a player feel able and curious,
the same effects made bigger do not ([Kao and others 2024](https://doi.org/10.1145/3613904.3642656)); and the more often a
movement is met, the shorter and quieter it should be ([Nielsen Norman Group](https://www.nngroup.com/articles/animation-duration/),
[Apple](https://developer.apple.com/design/human-interface-guidelines/motion), and for what is felt in the hand
[Android](https://developer.android.com/develop/ui/views/haptics/haptics-principles)).

`tools/comfort.py` holds every look to that, by measuring its pictures: that a move changes nothing round it; that nothing comes
near what [WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) calls flashing too much
(what moves by itself can be stopped, as [2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide) asks); that a move
is not waited for; that the table never outshines the board by more than the 3 to 1 of EN 12464-1 and IES RP-1; and that seven
hundred moves on end leave nothing behind. Those limits say what does harm, not what tires an eye. Someone who plays and finds
something tiring is right, whatever the numbers say: that is how the light that once lay over the whole board at every pick went.

## Run it

```
npm run build                         puts the page together where the portal serves it from
npm test                              the rules, then the page as built
```

Nothing has to be installed for either. What is built is committed, as the portal's other games are: after changing
anything here, `npm run build`, and `npm test` says so if it was forgotten.

The tools play and look at it in a real browser (Playwright for Python; `CHROME=…` names the browser):

```
python3 tools/play.py                 plays it by hand and holds what is seen to the rules (--touch, --fast, --looks …)
python3 tools/saves.py --api <url>    two machines at one list of players, against a save service of your own
python3 tools/still.py glass --day .5 --out a.jpg      one picture: any look, hour, window, number of balls
python3 tools/strip.py …              a movement as a strip of pictures
python3 tools/comfort.py              that it is easy to play for hours: still, flash, time, eyes, rest, long (one word or more, --looks …)
python3 tools/colours.py              how far apart the seven colours are, in every look and at every hour
node tools/sounds.js                  every look's sounds as wav files, and how loud they are
sh tools/type.sh · python3 tools/chips.py      make game/type and game/chips again
```

## What is where

```
engine/rules.js        the rules, as the program plays them; the page and the tests both run this one file
engine/rules.test.js   each rule of docs/RULES.md, and whole games played at random
docs/RULES.md          the rules in words, and where in the program each was read
game/shell.html        the page · game/style.css how it is laid out and lettered
game/glsl/             main.glsl how a picture is put together · lib.glsl what every look has at hand · one file a look
game/src/              00 numbers, turning, what is kept · 10 the graphics card · 15 what a look is · 20 the light of the
                       day · 25 where things are · 30 the clock · 50 the balls · 54 the band · 56 how a line goes ·
                       58a–58h the eight looks: how each moves and sounds · 60 the scene · 62 the marks on a ball's way ·
                       65 sound · 68 players and games · 70 what is written on the table · 75 the back of the board ·
                       80 the game · 85 hands and keys · 90 what ties it together · 99 what the tools hold it by
game/type, game/chips  the letters of the looks, cut down to the signs the game writes, and the pictures on their buttons
```

A picture is made in this order: the sun that comes in by the window (coarsely, once for everything), the light the balls
throw round them, the table and the board (what they are made of is worked out once for a window's size and kept, and lit
anew for each picture), the band, the shadows, the balls. `tools/still.py` shows any moment of it. When pictures come too
slowly the game draws them with fewer dots by itself; what a look says of its shadows (`shadow`, `byLamp`) keeps each of them
no larger than it has to be, which is what costs most when the board is full.

## A new look

One file in `game/glsl` and one in `game/src/58…`. The first says how the table, the board, a ball, its shadow and the
band are drawn, in parts that begin with `//# name`; `glass.glsl` has them all with their remarks. The second calls
`look({...})` with its seven colours in the order every look has them (red, orange, yellow, green, blue, violet, pale), its
letters, how its balls move and go, and how it sounds. Then `tools/chips.py` for its button, and `tools/colours.py`: the
two nearest colours should stay 15 or more apart at every hour; and `tools/comfort.py`.

## The rules

Read from the program itself: Lines 98 version 4.2 of 08/1998 (the hub's package `lines98`), its help file and its code,
held against version 5.0 of 02/2004. `docs/RULES.md` has them in full. In short, what other tellings often get wrong:

- a game starts with **five** balls, and the three to come already have their squares;
- a line is worth **(balls − 4) × balls**: 5, 12, 21, 32, 45. Two lines that cross are one count, the shared ball once;
- a line made by the balls that come up is taken and counted too;
- the game is over when **fewer than three** squares are free after a move that took nothing: the last squares stay empty;
- a board left with nothing on it gets its three balls at once;
- **one** step can be taken back.

## Its pictures on the shelf

`../../scripts/capture_covers.py line-98` takes them.
