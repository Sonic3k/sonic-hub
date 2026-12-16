# Nobody Noticed

The roof leaked and the pictures lost pieces of their paint. Squeeze the tubes, work the colour on the slab with a
knife, hold it up against the picture and paint the piece back in. Then the doors open, and a visitor walks up until
they see the repair. The better the match, the nearer they get.

- **The museum**: rooms of pictures, each with its own losses and its own few tubes. A room opens when enough of the
  one before it is back on the wall.
- **The night shift**: crate after crate, any corner of any picture, whatever tubes are lying about, and a bar that
  rises. Three repairs that show and the shift is over. Every third that passes, a tube for the pocket.
- **Something of your own**: a photograph is painted over with the game's own brush, loses a few pieces, and is put
  right. It never leaves the device.

The portal serves it at `/games/nobody-noticed` (`../../public/games/nobody-noticed.html`), with its pictures beside it
in `../../public/games/nobody-noticed-art/`. Players and what they have done are kept by `sonic-hub-game-api`.

## Run it

```
npm install                  once: the typefaces the page carries
npm run build                puts the page together where the portal serves it from
npm test                     the paint, the slab, the museum's content, the served page
python3 tools/play.py        plays it in a real browser: mends a picture, hangs it, starts a shift
                             (ENGINE=webkit plays it in WebKit, as on an iPhone)
python3 art/render.py        draws the pictures and the pieces again
                             (these three need Playwright; CHROME=… names a browser)
python3 tools/measure.py     after a picture or a loss changes: reads off the colours that are missing
```

What is built is committed, as the portal's other games are: after changing anything here, `npm run build`, and
`npm test` says so if it was forgotten.

## What is where

```
src/00-paint.js      pigments and how they mix (Kubelka and Munk over sixteen bands of light), the difference between
                     two colours (CIEDE2000) and the match out of 100, the recipe for a colour, the advice of the glass
src/10-slab.js       the paint on the slab: a grid of cells, each holding so much of each tube; the tube, the knife,
                     the rag. The knife makes and loses nothing, so a heap stirred through has the colour of what was
                     squeezed out
src/20-gloss.js      draws the slab with light on it (WebGL 2). A flat place shows exactly the paint's colour. Where
                     there is no WebGL 2, Matt in 60-bench.js draws the same paint plainly
src/30-brushwork.js  goes over a plain picture in brush strokes: the pictures were made with it, and the page runs the
                     same file over the player's photograph
src/40-content.js    the rooms, the pictures and their losses, the verdicts, what the visitors say
src/50-picture.js    a picture with bare places, the dab held up in one, the paint put back, the camera
src/60-bench.js      the bench: squeeze, stir, paint in, keep or wipe off
src/70-museum.js     the rooms · src/80-walk.js the visitor and the report · src/90-app.js players, saves, the night
                     shift, a picture of one's own
art/                 how the pictures are drawn: scenes-*.js (kit.js is what they are drawn with), pieces.js for the
                     visitors, frames, tubes and tools, make.html and render.py to make them
```

A loss is painted back with the picture's own brushwork shifted by the difference between the player's colour and the
one that was there. Right is therefore invisible, and wrong is wrong by exactly as much as the mixture was.

To add a picture: draw it in `art/scenes-*.js`, render it, give it a room, tubes and losses in `src/40-content.js`, run
`tools/measure.py`, and `npm test` says whether its tubes can make every colour it lost.

The typefaces are Corben, Overlock and Courier Prime, all under the SIL Open Font License 1.1. The pictures, the
visitors and everything else drawn are this game's own.
