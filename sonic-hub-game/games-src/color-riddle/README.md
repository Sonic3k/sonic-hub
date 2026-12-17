# Color Riddle

A game for learning what colours are called. Read a name and pick its paint, or look at a paint and find its name: from
red and blue to verdigris and puce: 114 paints in three tins of watercolour.

- **Everyday**: red, pink, cyan, turquoise, the names that everybody knows. **Wardrobe**: taupe, burgundy, jade, sage,
  the names clothes and paint shops use, a family of colours to a row. **Rare**: verdigris, puce, isabelline, eigengrau.
  Each tin has rows of six pans (five, eight and six rows), and a row is a sitting of about seventeen questions.
- **Both ways round**: from the name to the pan, and from the colour to the label.
- **Harder than that**: four pans that are nearly the same, one of them right; a name printed in another colour's ink;
  a wash that gets stronger drop by drop; a sheet of swatches with the names on already, one of them wrong; six labels
  that came off at once; mixing the paint from memory.
- **Pictures**: nine drawings with names where the numbers would be.
- **What sticks**: every right answer ends with a drawing on the paint, something to remember it by; the first time it is
  met, the story of its name is told as well. The game keeps how well each paint is known and which two are taken for
  each other, sets those two side by side until they are not, and once six are met brings back the ones about to be
  forgotten as *Today's dozen*.

The portal serves it at `/games/color-riddle` (`../../public/games/color-riddle.html`). Everything is
in that one page. Players and what they know are kept by `sonic-hub-game-api`.

## Run it

```
npm install                  once: the typefaces the page carries
npm run build                puts the page together where the portal serves it from
npm test                     the paints, the questions, the memory, the pictures, the served page
python3 tools/play.py        plays it in a real browser: a row to its end, then a picture
                             (needs Playwright; CHROME=… names a browser, ENGINE=webkit plays it in Safari's engine)
tools/sheet.html             all the line drawings on their colours (?from=0&to=48)
```

What is built is committed, as the portal's other games are: after changing anything here, `npm run build`, and
`npm test` says so if it was forgotten.

## What is where

```
src/00-colour.js      how far apart two colours look (CIEDE2000, OKLCH), and the words for the difference
src/05-words.js       what the game says
src/10-names.js       the paints: colour, how the name is said, the line told about it; tins and rows
src/15-memory.js      how well each paint is known, when it is due again, which two are mixed up
src/18-questions.js   makes the questions. Nothing to choose from is ever nearer to another than the eye can part
src/20-wash.js        the paper and the watercolour: pooled at the edge, run with the water, settled in the paper
src/30-things.js      pans, brush, table · src/35-sketches.js, 38-pen.js the line drawings and the pen that makes them
src/40-stage.js       the sheet, the tin, the labels, the brush · src/50-modes.js the ways of asking
src/60-sound.js       the sounds, made as they are played; the names are said by the device's own voice
src/65-round.js       a sitting · src/70-home.js the tins, the chart, a paint looked at closely
src/75-pictures.js    the pictures and the names of their colours · src/80-paintby.js painting them
src/90-app.js         the players, and the way between the screens
```

A wash is drawn so that its middle is the colour itself; only the edge and the blooms are darker or lighter. A paint too
pale for the page (ivory, cosmic latte) is laid over a strip of toned paper.

To add a paint: a line in `src/10-names.js` (rows are six), a drawing in `src/35-sketches.js`. `npm test` says if it is
too near another in its row, or has no drawing. Which tin it goes in is a matter of how many people use the name, not of
how hard the colour is to see; a survey of them, the most used first, is at <https://xkcd.com/color/rgb/>. What a player
knows is kept by paint, so paints and rows can change places without anyone losing anything.

To add a picture: its places in `src/75-pictures.js`, the furthest back first, each with the paint it wants and where its
name stands.

The typefaces are League Spartan and Josefin Sans, both under the SIL Open Font License 1.1. Everything drawn is this
game's own.
