# w7-lights — "the route AT&T → hotel sometimes runs a red light" (round 7, worker `lights`, 3/12 22:49 VN)

Branch `ai/w7-lights` from main 81d9db8. Brief /home/claude/esa/w7/lights-brief.md. Scratch /home/claude/esa/w7/lights
(trace.mjs, trace2.mjs: the time series at one light; one.mjs: the red sweep of a few routes; compare.mjs: the motion
before/after; old/ and new*/: the driving code before and after, for the side-by-side runs).

## 1. The cause (shown before anything was changed)

`att-esa`, the light at 1694.2 m (signal 51281, group 0: from Lairport St, turning right into E Mariposa Ave; the
street's limit 15.6 m/s, the turn's cap at the line 7.18 m/s). Start clock 12 s (`node trace2.mjs … att-esa.json 12
1694.2`); t is the world clock, d the distance to the line, T the old rule's time to the line, U the yellow left − 0.2:

| t (s) | light | d (m) | v (m/s) | a (m/s²) | old rule: T vs U | stopping needs |
|---|---|---|---|---|---|---|
| 288.70 | Y (3.5 left) | 28.89 | 11.36 | −1.58 | 3.18 < 3.30 → go | 2.26 m/s² |
| 289.50 | Y | 20.34 | 10.10 | −1.56 | 2.42 < 2.50 → go | 2.55 |
| 290.50 | Y | 11.05 | 8.55 | −1.54 | 1.48 < 1.50 → go | 3.41 |
| 290.75 | Y | 8.97 | 8.16 | −1.54 | 1.25 = 1.25 → go | 3.87 |
| 290.80 | Y | 8.57 | 8.08 | −1.71 | 1.20 > 1.20 → HALT | 3.97 |
| 291.40 | Y | 4.21 | 6.40 | −3.60 (hardest) | HALT | 5.31 |
| 292.20 | **R** | 0.31 | 3.52 | −3.60 | (red: stop) | — |
| 292.55 | R | −0.67 | 2.26 | −3.52 | nose 0.6 past the line on red — counted | — |
| 292.65… | R | −0.87 | 1.92 | | d < −0.5: the red no longer holds it; it rolls on, on red | |

So it is the DECISION, not the light's timing and not something after it:
- the old rule weighed go/stop afresh at every step; its time to the line assumed the car's speed falls evenly to the
  turn's cap at the line, but the car slows earlier (it aims at the cap 0.8 s ahead), so the estimate ran short by a
  little more each step; the margin (0.11 s at the yellow's start) was used up 8.6 m before the line;
- then it took the go back — at 8.1 m/s, 8.6 m out, where stopping needs 4.0 m/s² and the car brakes at most 3.6 —
  and came over the line 0.3 s into the red at 2.3 m/s; past 0.5 m the red no longer held it and it drove on.
- At the yellow's start it could have stopped at 2.26 m/s² — an ordinary stop.
The same arrival time for all 8 failing clocks (12…40 s): the car waits at an earlier light (13158 / 50518) and leaves
it on its green, so every clock of that band meets 51281 at the same phase.

The light's timing: every signal here has a 3.5 s yellow (engine/world/signals.js). California MUTCD (2014 rev 8a,
4D.26 ¶14–14c, read) sets the minimum yellow from Table 4D-102(CA) by the approach speed (posted + 7 mph where no
speed survey); the table's figures (35 mph 3.6 s, 40 mph 3.9 s, 45 mph 4.3 s) are from memory, not read — the table is
an image in the PDF. So 3.5 s is short of the table for approaches posted 30 mph and more. It is NOT the cause here
(the car met the yellow at 41 km/h and could have stopped gently) and it is not changed: see "left".

## 2. The rule (engine/world/drive.js)

A yellow is decided ONCE, when the car first sees it within its sight (140 m): it stops if it can stand still before
the line braking at an ordinary rate, A_YELLOW = 3.0 m/s² (ITE's 10 ft/s², the rate behind Table 4D-102(CA); from
memory, not read), counted with the foot's push growing at the drive's own 3.4 m/s³ (stopRoom); else it goes on and
from then on does not slow below the speed that has the nose over the line before the red ((d + 0.6) / (yellow left
− 0.3), never more than it has) — and a red does not stop a car that has gone on. The decision is forgotten when the
light is green again. Red, not gone on: it stays behind the line while its nose is not 0.6 m past it (the checks'
own measure, now named NOSE; it was 0.5, so a car standing 0.5–0.6 m past drove off on red). CVC 21453 (red), 21452
(yellow). Nothing in it knows a route, a light or a clock.

(A first version decided by v²/2d ≤ 3.0 without the foot's ramp: the sweep found esa-att at 231 m and anza-hueoi /
anza-esa-inglewood at 309 m from one clock each — decided stop at 2.8 m/s², the ramp made it 0.54 m past, then the
0.5 m threshold let it go on red. Both mended by the two parts above, not by a number.)

## 3. The gate

`tools/route-feel.mjs` `reds()`: a drive is a function of its start clock alone (no random; the signals repeat every
64 s), and where the car STANDS — the route's start, a stop sign, a parking structure's gate — it forgets how it came
(it leaves standing, the same way whenever it got there). So each route is driven in runs from each such place to the
next, each run from start clocks every `red.step` = 0.5 s over the whole 64 s cycle (128 clocks): every light is met at
every phase its run can bring it to, whatever came before (the run from the route's start is exactly the page's whole
drive from that clock). Same drive.js, same test as the whole drive's (nose `red.line` = 0.6 m past the line while
the light is red). A route with a crossing is held; the reason names the line, the signal, the run, the first clock,
the speed and how many of the 128 clocks. `index.json` `feel.<id>.reds` keeps the list. Limits in
`tools/route-feel.json` `red` {line, step}; checks.mjs's red check of a driven route reads `red.line` from there.

(numbers: below)

## Numbers

THE COUNT BEFORE (the old drive.js, the gate's sweep; scratch bake0-before.log, a copy of the tree with the old
drive.js baked into /home/claude/esa/w7/lights/before-world): of ALL 52 built routes × 128 start clocks per run,
2 routes, 2 lines —
- att-esa 1694 m (signal 51281/0; the run from the gate at 551 m; 59 of 128 clocks; up to 8.2 km/h over the line);
- esa-gardena-2112 1101 m (signal 51501/1; the run from 0 m; 1 of 128 clocks, from clock 3 s; 8.5 km/h) — a route
  already held for its wheel and side jerk.
The bake then held 9 (att-esa newly, for the red). Offered 44 alone, the same sweep: 1 route (att-esa).
THE COUNT AFTER: the 44 offered at 0.5 s (fine-new3-0.5.json) 0, and at 0.1 s (640 clocks a run,
fine-new3-0.05.json: the finer step costs 529 s, not for the bake) 0. The bake's: below.

THE BAKE'S TIME: the routes' feel step 20 s before (final's bake4.log, one drive each from clock 0) → 149 s with the
sweep (52 routes; bake0-before.log); the whole bake ≈ 120 s to build + the routes (≈ 4 min) + 149 s.
Why 0.5 s is enough, and how it was checked: a failing phase band is as wide as the time a car's arrival can shift
without changing its decision; the two narrowest found while making the rule were 1 clock of 128 (esa-gardena-2112
before; amie-esa-hawthorne with the rule's first version), and the 0.1 s sweep of the 44 finds nothing the 0.5 s one
misses.

WHAT ELSE MOVED (compare.mjs: every offered route from 16 start clocks 0, 4 … 60 s, old drive.js vs new; table in
/home/claude/esa/w7/lights/table-old-new3.md). feel()'s measures from clock 0 (what the bake keeps and the checks
read): the same in every digit for all 44 routes but hueoi-esa's speed over the street's, 0.033 → 0.038 m/s (limit
0.6). Over 16 clocks, totals of the 44 (per drive, summed): red waits 272.31 → 272.81, pedal changes 1612.5 → 1612.38,
seconds braking harder than 2.5 m/s² 32.81 → 32.24, the drive's time 37641.9 → 37667.0 s; the hardest braking of any
drive 3.60 both. Worse in some measure, 6 routes:
- att-esa: red waits 0.88 → 1.38 a drive and 16 s longer on average — it now stops at 51281 where it ran the red;
  hard braking 1.39 → 0.94 s.
- hueoi-att, esa-hueoi, hueoi-esa: red waits +0.06 / +0.07 / +0.12 a drive (a yellow it went through, it now stops
  for: it could at 3.0 m/s²), time +2.3 / +2.6 / +3.9 s.
- amie-att-hawthorne (from clock 24 at 472 m) and esa-hueoi (clock 20 at 7779 m): the hardest braking 2.63 → 3.60
  m/s², one drive in 16 each: a yellow first seen 25 m out at 10.7 m/s — a stop the rule finds ordinary (≈ 2.7 m/s²
  with the ramp) — but the drive's controller (unchanged) brakes front-loaded, up to its 3.6, then eases; the same
  controller already braked at 3.6 on 6 of the 44 routes (now 8). No limit is touched (the foot's jerk 3.40 everywhere, as
  before).
- amie-esa-hawthorne: hard braking 1.83 → 1.91 s a drive (the same kind).

THE BAKE (bake1.log, this tree, 52 osm files): routes' feel 134 s for 52 routes (sweep included). Route audit:
`routes over a line on red from some start clock (of all built)` 0, `lines crossed …` 0; held 8 — the same 8, with
the same reasons, as main's; offered 44 — the same 44. The world against main: only `index.json` (`feel` gains
`reds` per route, `route_audit` new; two routes' clock-0 measures move in the third decimal: anza-esa-hawthorne over
0.025 → 0.026, lean 1.931 → 1.933, wheel 358.2 → 358.3°/s; hueoi-esa over 0.033 → 0.038, lean 1.942 → 1.948, wheel
353.0 → 352.7°/s). Tiles, route files, routes.json, places.json, esa-el-segundo-2015/streets.js byte-identical.
The signals' data unchanged (the cause was the decision, not the timing).

## The browser (this tree, 4e0f87f, `node build.mjs` first; logs /home/claude/esa/w7/lights/chk-*.log)
- `PART=routes ROUTES=att-esa,esa-att`: all 63 passed. att-esa 329 s, waited at 1 red light, never over a line on red;
  esa-att 319 s, 0 red, never over a line on red.
- `PART=routes ROUTES=gardena-2112-anza-sau-nha,amie-esa-hawthorne` (the offered routes that meet the most lights,
  21 and 20; amie-esa-hawthorne is also where the rule's second version went over a line at 45 mph): all 58 passed;
  each waited at 10 red lights, never over a line on red.
- the whole file, `ROUTES=att-hueoi`: all 264 passed (the bake's-measure check: 44 offered, 8 held, each says why).
  The doors' "built in the dark", run beside other heavy jobs: esa 5365 ms, anza 3064 ms, pho-hue-oi 7144 ms (< 9000).

## Left, most important first
1. The yellow is 3.5 s at every signal; CA MUTCD Table 4D-102(CA) asks more for approaches posted 30 mph and up (the
   figures from memory, not read). Not the cause; written to NEED-CONDUCTOR.md as a decision.
2. The drive's controller brakes front-loaded for a late stop (up to its 3.6 m/s², then eases): two drives in 16 now
   reach 3.6 where they reached 2.6 (above). A stop at a constant rate would be gentler; not changed (it moves every
   route's stops).
3. The hand-built hotel page's own cars (esa-el-segundo-2015/town.js) have their own yellow rule; not looked at.
