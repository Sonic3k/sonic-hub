# w8-lines2 — round 8, worker `lines2` (from 9/12 23:48 VN; branch ai/w8-lines from main 687f1464)

Brief /home/claude/esa/w8/lines2-brief.md. Scratch /home/claude/esa/w8/lines2 (b*/ j*/: bench runs; world*/: whole
bakes into scratch; near.py, jumps.py, pic.py, probe.py: tools; cache2/: the bench's cache for this tree's heights.py).

## 0. What main's corridor jumps are (jumps.py on main's tiles: type, size sideways)
| place | hits | what |
|---|---|---|
| Hawthorne Blvd (3933–3941, 4402) | 6 | white lane lines: a 4-lane way goes on as a 5-lane way (map), 1.35 m apart counted from the median, 1.7 m from the kerb — over round 7's lead limit (1.2) |
| Inglewood Ave's pair beginning (3118–3122, 5999) | 4 | yellow: the two roadways' left edges stop at the point; short pieces past it 1.3–1.5 m aside; the two-way's double yellow fans out (crossing itself) 10–17 m south |
| T's: Inglewood (3111.7, 4634.7), (3109, 3966.5); Hawthorne (3922, 6422.6) | 2 each | yellow left edge 0.16–0.36 m: a way of 8–10 m between a T and a pocket is shorter than its 12 m taper — the taper does not reach the way's other end, the edge stands off the next way's there |
| Artesia Blvd (3080.6, 5529) | 2 | yellow left edge 0.77 m: the next way's median stands 0.76 m in (r['inset']) — the edge line stepped with it |
| Hawthorne Blvd at 190th St (3839, 7113) | 2 | white solid lines at a bend in a crossing's approach |
| Atwood Way (896.7, −581.1) | 2 | white broken 0.30 m |
| Mariposa, Maple, Atwood, Lawndale ×2, (3011.6, 8657) | 9 | NOT a step: a two-way left-turn lane (solid + broken yellow) meets a double yellow; the broken line goes on as a solid at its own place; the audit pairs the new solid with the OTHER solid's end, 0.22 m aside — asked (NEED-CONDUCTOR 10/12), audit unchanged |

The bench (obench.py) does NOT see 4402, 3966 and the join as the whole bake does (0 jumps where the bake has 6, 16, 4:
the lanes of a pair roadway are narrowed over its whole chain of ways, which a ±450 m box holds only in part). Those
are judged on whole bakes only.

## 1. Rules (streets.py; each with an env switch for the bench's baseline)
- TAPER_FIT: a way's tapers are fitted inside it (both in proportion where both ends taper) — its edges are the halfway
  places at BOTH its ends. Bench: j4634 jumps 2 → 0, j6422 2 → 0.
- LEAD_FROM (tried 'left', the median side, LEAD_MAX 1.6 — bake 1 took Hawthorne (3937, 4402) 6 → 0). Then SEEN.md H
  (the conductor, 10/12 00:22): a lane gained before a crossing is a POCKET AT THE MEDIAN; through lanes counted from
  the KERB. So LEAD_FROM back to 'right' (round 7's), LEAD_MAX 1.2, and:
- POCKET_ADDED: a pair roadway's way of ≤ POCKET_LEN_MAX 100 m (GUESSED) that gains 1–2 lanes from the way before it
  between crossings (that joint no crossing), ends at a crossing, and whose map says no turns but 'through': the lanes
  it gains are left-turn lanes at its left — laid as every pocket (sh, the median's nose). Where the median has no room
  for it, the lanes stay as mapped (counted). Hawthorne Blvd at 162nd St (3937, 4402): 6 jumps → 0 with the through
  lines straight on. (Without the joint and length limits it also took a 295 m way of 33rd St and the far side of a
  crossing on Hawthorne at 4718 / 5004: off paving and on raised up — bakes 2–6.)
- Edge lead (INSET_LEAD): a left edge line whose next way's left edge line lies further right at the joint (its median
  standing further in, r['inset'], or a step left at a crossing the line runs on through) is led over to it on this
  way's side only — never onto the median. Artesia (3080.6, 5529): 2 → 0.
- TAPER_STEEP 0.2: a taper is fitted into a short way only if no steeper than 1:5 (a bulge of metres over a few metres
  bent the yellow edge onto Hawthorne's median at 190th St (3846.6, 7110.2): on raised +1 in bakes 1–5).
- NOSE_LINES (nose_lines): where a two-way street opens into a divided pair round a median's nose (or the pair closes),
  the two-way's double yellow PARTS: each of its lines runs in one smooth curve (over NOSE_Z 20 m, GUESSED — CA MUTCD
  3B.10 / Fig. 3B-15 from memory) into the left edge line of its own roadway; what was painted in that zone before
  (stubs, the fan) is taken away. One rule for every such place (counted in streets' audit).

## 2. Piers (world.py ground_free)
- Cause: a column's footing was tested free of the streets' outlines by PIER_FOOT/2 = 1.2 m as an octagon (0.92 of
  that across its flats), while the standing audit wants its face (radius 0.8) 0.45 m clear of a roadway (1.25 m).
- Rule: PIER_EDGE 1.5 m from the middle to anything a car is driven on (street strips, gutters, the crossings' paving,
  service ways and aisles), a true circle; the bents move across / along to free ground as before (place_piers).

## 3. Whole bakes (into scratch world dirs; index.json street_audit, whole map / corridor)
| audit | main 687f1464 | b1 | b2 | b5 | b6 | b7 |
|---|---|---|---|---|---|---|
| jump (as counted before) | 395 / 32 | 303 / 22 | 238 / 18 | 242 / 18 | 242 / 18 | 244 / 18 |
| jump (type changes apart) | — | — | 201 / 10 | 205 / 10 | 205 / 10 | 207 / 10 |
| type change | (37 / 8 of the above) | — | 37 / 8 | 37 / 8 | 37 / 8 | 37 / 8 |
| kerb steps | 147 / 17 | 147 / 17 | 148 / 17 | 147 / 17 | 147 / 17 | 147 / 17 |
| loose end | 70 / 10 | 70 / 10 | 69 / 9 | 70 / 10 | 70 / 10 | 70 / 10 |
| off paving | 153 / 28 | 152 / 28 | 155 / 29 | 154 / 28 | 154 / 28 | 153 / 28 |
| on raised | 52 / 8 | 53 / 8 | 56 / 10 | 54 / 8 | 54 / 8 | 52 / 8 |
| crossing | 26 / 4 | 25 / 4 | 25 / 4 | 26 / 4 | 26 / 4 | 27 / 4 |
| short of room | 79 / 7 | 79 / 7 | 80 / 7 | 79 / 7 | 79 / 7 | 79 / 7 |
| pier column EDGE (rail) | 33 / 14 (14 / 9) | 0 / 0 (0 / 0) | same | same | same | same |
| held | 6 | the same 6 | same | same | same | same |
- b1: tapers fitted, lines led from the median (1.6), piers. b2: + pockets for gained lanes, edge lead, noses, lead
  from the kerb (1.2), type change apart. b5: pockets only mid-block and with room. b6: + taper no steeper than 1:5.
  b7: + pockets only on ways ≤ 100 m. b8: + a nose's parted lines put back where they would cross a line (b7's +1
  crossing at (2302–2306, −981…−988): the two curves crossed each other there).
- b8 (DELIVERED, in the tree): jump (as counted before) 395 / 32 → jump 213 / 10 + type change 37 / 8 (= 250 / 18);
  kerb steps 147 / 17, loose end 70 / 10, off paving 153 / 28, on raised 52 / 8 — as main; crossing 26 / 4 → 25 / 4;
  short of room 79 / 7; lanes out of width 5 / 0; standing all 0 / 0 / 0 (pier column EDGE 33 / 14 → 0 / 0, rail
  14 / 9 → 0 / 0); held the same six; frontage's audits as main. The noses' rule parted no yellows in b8: both places
  it found would have crossed a line and were put back; 71 pair beginnings it could not find lines to part.
- Main's 395 / 32 jumps held 37 / 8 type changes (a broken yellow going on as a solid at its own place: no step seen;
  the conductor's YES 10/12 00:11).
- Piers: 941 → 932 built; spans longer than 60 m 22 → 23; the longest span 226 → 227 m (a bent that finds no ground
  1.5 m clear of every roadway is not built; its span is carried by the neighbours).

## 4. Left, most important first
1. Corridor jumps left (10): Inglewood Ave's "pair" at (3118–3122, 5999) ×4 — the map's two one-way lines cross each
   other between z 6000 and 6025 and meet at one node; SEEN H3: in reality one two-way roadway (20.7 m) with a double
   yellow, a 12 m island at the stop line — a rule "a mapped pair is paint where there is no room for the strip" is
   next. Hawthorne × 190th St (3839, 7113) ×2: solid lines at the approach's bend where the roadway bulges 3.1 m
   (short of room; the seen widths G1 / I1 would lay it). Atwood Way (896.6–896.9, −581.1) ×2: broken white lines
   jogging 0.30 m at a joint of a two-way street (not traced). Maple Ave (255.2, −443.3), (640.1, −447.0): a double
   yellow becoming a single line (one line ends; the other goes on 0.02 m from it) — not a step, but not a type change.
2. nose_lines (the double yellow parting round a pair's nose) did not find its lines in 71 places and was put back in
   the 2 where it found them: the pair's beginnings need the lane plan of the beginning itself (NOTES gardena).
3. Seen pairs (kerb_widths.json `pairs`, with `holds` from SEEN I): data only, not laid (the conductor 00:53: only if no
   audit or route gets worse — not benched tonight).
4. gardena-2112-att: still held (not looked at again; the pocket rule does not touch Imperial Hwy's join).
5. The bench (obench.py) does not see jumps that come from a roadway's chain-wide narrowing; per-stretch narrowing
   (STRETCH_UNIT) not tried again.

## 5. Browser and pictures on bake 8 (dist built 02:03)
- PART=routes ROUTES=att-anza-1a,att-anza-2a,esa-att: 81/81 PASS (scratch chk-routes8.log).
- Whole file ROUTES=att-hueoi: 269/269 PASS (chk-all8.log; the door's "built in the dark" passed beside other jobs: 3428 ms).
- Pictures: scratch after8/ (the conductor's round-7 list less the tunnel; before = /home/claude/esa/w7/merge/pics/after2,
  i.e. main), side by side in cmp-top.png / cmp-eye.png. Hawthorne at 162nd St (4402) from above: before, the four
  lane lines stepped sideways where the map's fifth lane began; after, the through lines run straight and the fifth lane
  opens at the median as a left-turn pocket (its arrow a left arrow), the median narrowing beside it. Inglewood (4635)
  and Hawthorne (6422): the yellow edge along the median runs on without the small jog. Artesia (5529): no visible
  change from above at 62 m (0.77 m step now led over 30 m). From the driver's eye the four spots look as before — the
  steps were 0.16–1.4 m and far ahead. Still wrong: Inglewood's "pair" at 6000 (two overlapping roadways where reality
  has one with a double yellow), the bulge at Hawthorne × 190th St.
