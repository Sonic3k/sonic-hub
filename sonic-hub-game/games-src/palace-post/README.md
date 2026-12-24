# Palace Post

A platform game. A letter has to reach number 22, The Palace, and there are twenty-one levels between it and the door:
a palm coast, jetties, mountain tops, a road over the clouds, a valley that walks into the sea, the sea floor,
toadstools, a wood, two keeps, and then seven floors of the palace itself.

The levels were drawn in a notebook by a boy who had been playing the platform games of his day and thought there ought
to be one more. Each level here follows one spread of it: the same gaps, blocks, pipes, lifts, doors and enemies in the
same places, moved, added to or thinned out only where a jump could not be made or a stretch was easier or harder than
its turn on the road. The drawings say what is there and where it goes; how it looks, who lives in it and what it is called are this
game's own.

- **Him**: runs, jumps (higher at a run), swims, climbs, goes down pipes and through doors. A bun makes him big, airmail
  gives him paper planes to throw, a leaf lets him glide, a shield takes one knock, a star takes all of them.
- **What things do**: `?` parcels hold something, bricks break when he is big, `!` parcels fall from under him and come
  back, a parcel with a house on it rises while he stands on it and one with the house upside down sinks, `P` turns
  bricks into coins for ten seconds.
- **The post**: every level ends at the box of the next number. Three letters are lost in each. A post on the way is
  where he comes back to.

The portal serves it at `/games/palace-post` (`../../public/games/palace-post.html`). Everything is in that one page.
Players and how far they are is kept by `sonic-hub-game-api`.

## Run it

```
npm install                  once: three.js, the typefaces, esbuild
npm run build                puts the page together where the portal serves it from
npm test                     the rules, the levels as written, the served page
python3 tools/play.py        plays it in a real browser: signs in, falls, finishes level 1, reads the last page, tries a phone
                             (needs Playwright; CHROME=… names a browser)
node tools/map.mjs 7         a level drawn in letters (node tools/map.mjs 7 60 120 for a part of it)
node tools/solve.mjs [7 …]   plays levels to their end by looking ahead, and says where it got stuck
node tools/holes.mjs [7 …]   looks for places he can get into and not out of
node tools/measure.mjs [7 …] how hard levels are: a player with clumsy hands goes through them, and its falls are counted
node tools/demo.mjs          after the rules or level 1 change: records what the first page plays
```

What is built is committed, as the portal's other games are: after changing anything here, `npm run build`, and
`npm test` says so if it was forgotten.

## What is where

```
src/sim/     the game with nothing to look at: const.js the numbers, compile.js how a level is written, world.js the grid,
             the platforms and what happens in a tick, hero.js him, foes.js everybody else, boss.js the last one. It runs
             the same in the page and in Node, sixty times a second
src/levels/  the twenty-one levels, an instruction a line; what the instructions are is at the top of compile.js
src/view/    what is seen of it: gfx.js the picture and its light, mats.js the paint, land.js, sky.js and flora.js the
             country, places.js what only some places have, blocks.js, hero.js, critters.js, fx.js dust and sparks,
             themes.js the light of every level, atlas.js the map, stage.js puts a level together and follows it
src/app/     input.js keys, gamepad and thumbs, audio.js the sounds and the tunes, main.js the way between the screens
tools/       solver.mjs and bot.mjs are the two players the tools above use
```

A square of the grid is one unit of the 3D scene, and only the picture has any depth: the rules are flat.

To change a level, edit its lines and look at it with `tools/map.mjs`. `npm test` checks that its doors lead somewhere and
its letters are not in a wall; `tools/solve.mjs` that it can be finished; `tools/measure.mjs` that it still has its
place on the road, which gets harder in waves: each keep is a crest, and what comes after it is a rest.

The page draws with three.js (MIT License). The typefaces are Caprasimo and Be Vietnam Pro, both under the SIL Open Font
License 1.1. The figures, the places, the sounds and the tunes are this game's own, and are all made in the page: there
are no picture or sound files.
