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
- LEAD_FROM=left, LEAD_MAX 1.6: a one-way roadway's lane line is led across a joint to the SAME lane's line on the next
  way, lanes counted from the median (the left edge of the leftmost through lane) — a lane added or dropped is added at
  the kerb side; through lanes run straight (the conductor, 9/12). Round 7 counted from the outer kerb, limit 1.2 m.
- INSET_LEAD: a left edge line where the next way's median stands further in is led over to it on this way's side only
  (never onto the median). Bench: Artesia 2 → 0, on raised 0.
- NOSE_LINES (nose_lines): where a two-way street opens into a divided pair round a median's nose (or the pair closes),
  the two-way's double yellow PARTS: each of its lines runs in one smooth curve (over NOSE_Z 20 m, GUESSED — CA MUTCD
  3B.10 / Fig. 3B-15 from memory) into the left edge line of its own roadway; what was painted in that zone before
  (stubs, the fan) is taken away. One rule for every such place (counted in streets' audit).

## 2. Piers (world.py ground_free)
- Cause: a column's footing was tested free of the streets' outlines by PIER_FOOT/2 = 1.2 m as an octagon (0.92 of
  that across its flats), while the standing audit wants its face (radius 0.8) 0.45 m clear of a roadway (1.25 m).
- Rule: PIER_EDGE 1.5 m from the middle to anything a car is driven on (street strips, gutters, the crossings' paving,
  service ways and aisles), a true circle; the bents move across / along to free ground as before (place_piers).
