# w7-paint (round 7, worker `paint`, 8/12/2026 from 23:37 VN; branch ai/w7-paint from ai/w7-freeway 3fe60ea "TERMINALS THERE")

Brief /home/claude/esa/w7/paint-brief.md. Scratch /home/claude/esa/w7/paint (try.py: the rule on the tiles as baked,
plot.py: a picture from above of decks, the page's lines and the bake's paint; trysigns.py; mklist.py → pics.json;
bakeN.log; pics/).

## The fault (survey REPORT.md B, kinds 2 and 11; SEEN.md A, D, F)
No paint at any entrance or exit: no dotted line, no channelizing line, no neutral area, no chevron; the freeway's solid
edge line straight across every ramp's mouth; a ramp's lines across its freeway's lanes where the ramp (laid on the
map's middle line) lies inside the freeway's deck (SEEN.md A: the yellow stub at att-anza s ≈ 1010); no freeway sign.
Cause: tilework.js draws per deck piece its own edges and lane lines only; nothing knows about terminals.

## What was read (federal MUTCD 2009 Part 3 = CA MUTCD 2014 Part 3 without CA's changes; mutcd.fhwa.dot.gov)
- 3A.05 colours (read): white between lanes of one direction and at the right edge; yellow at the left edge of
  divided highways, one-way roads and ramps.
- 3A.06 (read): normal line 4–6 in (ours 0.15 m, as the page); wide line ≥ twice normal (ours 0.30 m); dotted lane
  line 3 ft / 9 ft; dotted extension in a taper 2 ft / 2–6 ft (we take 6 ft); an extension at least as wide as the
  line it extends.
- 3B.04 ¶06–¶10, ¶17 (read): dotted white line between a through lane and a deceleration / acceleration lane; at an
  entrance from the theoretical gore at least half way to the taper's end.
- 3B.05 (read): channelizing line = wide or double solid white.
- Fig. 3B-8 B (tapered exit) and 3B-9 C (tapered entrance), read in their long descriptions: dotted extension of the
  edge line along the taper; wide solid white channelizing lines from the theoretical gore to the physical gore along
  the through lane and the ramp's edge; optional white chevrons in the neutral area.
- 3B.24 ¶02, ¶05 (read): chevrons white between traffic of one direction, "the point of each chevron facing toward
  approaching traffic", ≥ 12 in wide at ≥ 45 mph; spacing by engineering judgment → ours 9 m, arms at 45° (GUESSED).
- NOT read: CA MUTCD's own changes to Part 3; Caltrans Standard Plans A20A–D, A24A (drawings); CA MUTCD 2D.46 and
  Chapter 2E (sign sizes) — every size of the signs is GUESSED.

## A–C. The rule (data/paint.py, called by world.py after the decks are final; tilework.js draws it)
1. Every deck line (an edge line; a ramp's lane lines) is left out where it lies more than 0.3 m inside ANOTHER road's
   lanes at its height (the other direction of one freeway excepted: that overlap is the cross-section's, `freeway`).
   Deck point bits 51 / 52: no left / right edge line on a segment with either end flagged; a ramp's lane lines left
   out per segment in the tile's `fn` [piece, segment, …] (a bit above 52 would not survive JSON into JS doubles).
2. Each terminal, from its description (rows from the node): taper's end ka = first row whose ramp OUTER lane edge is
   out of the main road's lanes; theoretical gore kb = first row whose ramp near lane edge is (gap ≥ 0); physical nose
   kn = first row with gap ≥ 7.0 m (else the description's last row — counted). Painted:
   - exit: a normal-width dotted extension of the main road's edge line (2 ft / 6 ft) from one row before ka to kb;
     entrance and join: a normal-width dotted lane line (3 ft / 9 ft) from kb down to one row before ka;
   - two wide (0.30 m) solid white channelizing lines from kb to kn, along the main road's lanes' edge and the ramp's;
   - white chevrons (0.30 m strokes, 45°, every 9 m) in the neutral area between them, the point toward the traffic
     that comes (at an exit towards the node, at an entrance away from it);
   - the main road's edge line from kb to kn and the ramp's near edge line from the node to kn give way to them
     (bits 51 / 52); the ramp's own yellow left / white right edge lines go on from the nose as the page draws them.
   Two ramps that join or part are described twice (each as the other's main): painted once — the main the one with
   more lanes, else the one the other lies to the right of.
3. What is left of a flagged edge line (the page leaves out a whole segment) is painted by the bake where it is not on
   another road's lanes and not under the terminal's own lines.
4. The paint is cut to the drawn decks at the terminal's height (what is cut away is counted) and written as triangles
   in each tile's `fp` [colour, x, z (cm), the deck's height (cm)…]; the page draws them 0.4 cm over the deck's lines.

## F. Signs (paint.py `signs`, tiles.js `freewaySigns` / `signFace` — the one place letters are drawn)
- Entrance package at every on-ramp's foot (a motorway_link whose first node is on a street): one post 10 m up the
  ramp (GUESSED) on its right, past its shoulder + 0.45 m + 0.3 m; green FREEWAY ENTRANCE; white panel with the
  route's number and direction word from the map's `destination:ref` (or the ramps it leads to): plain numerals, no
  shield; a white panel with a down-left arrow (SEEN.md A). Post 3.9 m (GUESSED).
- Every exit: one post 1.8 m off the main deck's edge (at the node, else up to 30 m back), its arm over the outer
  lanes, the panel (the ramp's `destination`, abbreviated; its `destination:ref` number; an up-right arrow) with a tab
  "EXIT <junction:ref>"; beside it the next exit's advance panel (the same `ref`, ahead within 5 km) with its distance
  to a quarter mile. Clearance 5.5 m, panel 2.6 m (GUESSED). Gore EXIT panel (with `junction:ref`) on a post 3–25 m
  beyond the nose where a free place is.
- A post's place: no street paving within 0.45 m (a kerb's face), no deck within 1.8 m (a shoulder's edge).

## Audits (index.json `paint`) — before (the tiles of 3fe60ea, the same code with no rule) → bake 1
- edge lines across a ramp's mouth (a freeway's edge line on a ramp's lanes): 3416.7 m → 0
- deck lines on another road's lanes (edge lines; a ramp's lane lines; the other direction of one freeway apart —
  that overlap is `freeway`'s): 4053.1 m → 0
- terminals (69 places: 83 descriptions, 14 two-ramp meetings described twice) with channelizing lines and the neutral
  area: 0 → 63; without: 69 → 6 (fewer than 3 rows: 2; the nose at the theoretical gore: 4 — index.json `paint.not painted`)
- loose ends of lines at terminals (a stretch > 3.0 m with no line along the main road's lane edge from the node, or
  the ramp's from the theoretical gore, to the description's end): 166 → 16 (8 places, `paint.loose ends at`)
- paint off the drawn decks: 0 triangles (cut to the decks: 111.6 m² cut away — where a neutral area runs past the decks'
  paving, mostly gaps between a ramp's and its freeway's shoulders)
- descriptions that stop short of the nose: 34; carried on along the drawn decks: 14; still short: 26 (their neutral
  area ends at the last row) → NEED-CONDUCTOR.md (for `freeway`)
- signs: on-ramps' feet 36, with the entrance package 32, without 4 (no free place for the post: `paint.signs`);
  exits 24, with the overhead panel 22, without 2; gore EXIT panels 1 (17 exits: the gore beyond the nose is deck or
  paving for 25 m — the decks fill the gore)
- D: carpool buffer on 107 deck pieces; E: arrows at 5 lanes of on-ramp feet (14 lanes' turn:lanes not a plain through
  or off the deck)
- Routes: unchanged — 44 offered / 8 held, index.json route_audit and feel identical to 3fe60ea's.

## Bakes
- bake 1 (9/12 00:16–00:32, commit 2689631): as above.
- 47d8ddf: tilework.js — deckBits defined inside makeBuilder (the Worker builds from the function's text; since 3fe60ea
  every tile with a deck failed in the page: `failed` 8–17 tiles round the freeway, empty pictures). All 199 tiles build
  the Worker's way (scratch workertest.mjs).

## Checks
- PART=routes ROUTES=att-anza-1a,att-anza-2a (after 47d8ddf): 65 of 65 PASS (chk-routes2.log). (The run before the
  mend, chk-routes1.log: FAIL "the ground streams without a failure" ×2 and "the wheels are on its decks" — the deck
  tiles failing in the page, not the paint.)

- The whole file (ROUTES=att-hueoi, after a7012d0 and before it): the routes' part passes (35 PASS, 0 FAIL, att-hueoi
  driven, "the ground streams without a failure" PASS), then the browser crashes ("page.evaluate: Target crashed") —
  at checks.mjs 169 (chk-all1, 01:21), 169 (chk-all4), 252 (chk-all5, the plants' block), and with ROUTES=none at 212
  (chk-rest1, the arrivals home). Three other workers' benches and bakes held 3–5 GB of the 8 GB then. Two runs before
  were "NOT READY" (the page not ready in 120 s, the machine loaded; the pictures' run right after was ready). Not
  read to its end: PART=foot and PART=places queued at 02:38 (chk-foot1.log, chk-places1.log) behind other workers' jobs.
  Whether the crash is the machine's or the page's (all deck tiles build now since 47d8ddf: more of the world is held
  than in 3fe60ea's page, where they failed) is NOT known.

### 9/12 after the restart (conductor's message 09:05)
- The whole file (ROUTES=att-hueoi, chk-all6.log, 09:10–09:45, beside one other check and bakes, the machine at 3–5 GB):
  read to its end, NO crash: 262 of 267 PASS, 5 FAIL —
  1. "no face of the streets is inside out" 31 wrong: 19 were paint triangles spanning two decks at two heights (a
     vertex's height from a deck far below) → mended in 7ad0c75 (bake: each deck taken at its own place, a triangle
     steeper than 25° left out and counted; page: the same guard) — node's copy of the check (scratch facecheck.mjs):
     31 → 12; 3fe60ea's own tiles give the same 12 (4_-1, 4_-2), not paint.
  2. a deck running on into another width with a step (10 joints, 1.8–1.9 m), 3. an open cut's side without a wall
     12.1 m, 4. below the ground a wall each side (728 of 2376 points), 5. rays below the ground meeting faces from
     behind (2853) — decks and the tunnel's cut (freeway's xsec / slopes), not paint: the same file on 3fe60ea's tiles
     with the same page (beforetree, chk-base2.log, 10:02–10:21): 261 of 267, the SAME five FAIL with the same numbers
     (12 faces inside out, 10 steps, the cut, 728 points without a wall, 2853 rays) and the paint check (no paint there).
- The page's memory along att-anza-1a driven to its end, every 100 m (scratch memdrive.mjs, 390 × 844):
  before (3fe60ea's tiles, the same page) peak JS heap 50.1 MB, tiles' buffers 85.6 MB, end 27.8 / 64.8 MB;
  after (bake 1) peak heap 49.4 MB, tiles' buffers 85.8 MB, sign faces at most 31 (4.4 MB, canvas + mipmaps) where the
  I-105/I-405 signs are near, end heap 28.6 MB, tiles 64.8 MB, faces 0 — every face let go with its last tile
  (91fed17: one face per distinct words and size, shared; texture and material disposed when the last tile that took
  it goes). So the page holds at most ~4.6 MB more than before, near the signs only.
- Telephone pictures (390 × 844, DPR 2) pics/phone/: phone-package — FREEWAY ENTRANCE / 105 EAST / ↙ readable, the post
  on the island beside the foot, nothing across the lane; phone-inglewood-panel-80m — "Hawthorne Blvd 3/4 MILE",
  "EXIT 42B", "Inglewood Ave ↗" readable; the post beyond the shoulder, the arm 5.5 m over the lanes.

## Pictures (/home/claude/esa/w7/paint/pics; sheet.mjs = tools/w7_sheet.mjs waiting for the squares; before = a copy of
the tree with 3fe60ea's tiles and the mended page, beforetree/)
- before2/, after1/: the survey's spots S05–S16, S23 from above (70 m) and from the eye 60 m before.
- before3/, after2/: centred on each terminal's neutral area; S05-package-eye.
- after3/ → after4/ (letters sized in metres, ef72157): the entrance package and the exit panels close.

## What the pictures show against SEEN.md (looked at)
- A (the first on-ramp): after4/package-close — at the foot's right, on one post: green FREEWAY ENTRANCE, white 105 /
  EAST, white panel with a down-left arrow (SEEN A has the same, plus the no-pedestrians panel: not built). A straight
  arrow painted in each branch near its foot (after2/S05-package-eye far; plot p-S06-baked.png). Where the two branches
  meet: two channelizing lines and chevrons in the wedge, a dotted line on to the end of the taper (p-S06-baked.png,
  after2/S06-gore-70); the yellow stub SEEN A saw at s ≈ 1010 is not in our tiles of 3fe60ea any more (p-S06-before.png).
  The join with I-105 (S07): channelizing lines and chevrons where the ramp's deck meets the freeway's, a dotted lane
  line along the freeway's lane edge (after2/S07-gore-70 vs before3/S07-gore-70).
- D (exit to Inglewood Ave, S16): after2/S16-gore-70 — two wide white lines opening into a long V filled with chevrons,
  ~70 m before the nose, as SEEN D; after2/S16-gore-eye — the dotted extension then the channelizing lines from the
  exit lane; after4/S16-panel-close — one overhead structure, "Hawthorne Blvd 3/4 MILE" and "EXIT 42B · Inglewood Ave ↗"
  (SEEN D: the same two panels; ours on one post with an arm — a cantilever, GUESSED — where SEEN D does not say).
- S23 (exit to Hawthorne Blvd): after2/S23-gore-70 the neutral area with chevrons (carried on along the decks past its
  4-row description); after4/S23-panel-close "Redondo Beach Blvd 3/4 MILE" and "EXIT 42A · Hawthorne Blvd 107 ↗".
- F (the carpool lane's double line): the map's hov:lanes gives it on 107 deck pieces; drawn as one double wide white
  line between lanes 1 and 2 (SEEN F: "set off by a double line").

## Left (most important first)
- The whole browser file read to its end (it crashed; see Checks).
- 26 descriptions still end before the nose (their neutral area ends at the last row) and 6 terminals are not painted:
  descriptions followed along the ramp's chain of ways (`freeway`, NEED-CONDUCTOR.md 9/12 00:05).
- When `freeway` re-lays the carriageways and ramps, the paint follows (it is laid from the description and the drawn
  decks); bake and look again at S07, S12, S16, S23.
- Gore EXIT panels: 1 of 24 — the decks pave the gore past the nose (no place 1.8 m off a shoulder's edge within 25 m).
- Entrance package: the no-pedestrians panel (SEEN A) not built; 4 feet with no free place for the post.
- Sign sizes, clearances, the cantilever, chevron spacing, the carpool line's form, the arrow's size: GUESSED (CA MUTCD
  Part 2, Caltrans A20/A24 not read).
- A telephone (390 × 844) view of the signs was not taken.
