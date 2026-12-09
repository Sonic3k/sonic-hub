# w8-lines3 — round 8, worker `lines3` (10/12 from 03:35 VN; branch ai/w8-lines3 from ai/w8-lines b50ead62)

Brief /home/claude/esa/w8/lines3-brief.md. Scratch /home/claude/esa/w8/lines3 (b*/: bench runs; world*/: whole bakes;
geo.py: the map's ways near a point; plan.py: the seen pairs' plan without a build; close.py: the count of close map
pairs; mkpics.py → pics.json: the pictures' list; before/, after/: pictures).

## 1. The seen pairs laid (G1, G5) — rule
- Data (kerb_widths.json `pairs`): `lay` added to the pairs whose `holds` was seen (G1, G5): the crossing street the hold
  is measured from, hold_m, taper_m (G1: 35 m, seen: 60 → 95 m south of the stop line; G5: none → 1:20 GUESSED),
  hold_m_by (G1 SB: 180 m — SEEN I1 "southbound three lanes as in G1" at least 180 m south). G1's NB widths put in
  SEEN's order from the median out (left-turn 3.2, 3.0 — lines2 had them swapped).
- world.py seen_pair_plan: each roadway's line near the seen point (its one-way ways one into the next), the crossing's
  node on it, the stretch from there out to STOP_OFF (10 m, GUESSED: the map's line → the stop line) + the hold; the
  ways are cut where the hold ends (to a joint of the map's ways within SEEN_SNAP 8 m: no cut). make_roads: a way whose
  middle lies in a seen stretch takes the seen roadway's width and lanes (L left-turn, T through, R right-turn, K a
  kerbside strip behind a solid line = 's'), its lanes at the seen widths (r['lws'], fitted to the width: lane_edges).
- streets.py layout: a seen roadway's outer kerb lies at the MIDDLE between the map's two lines (D, the median of the
  line-to-line distances along the way) + kerb_to_kerb / 2, its width in from there: sh = (K − D)/2 − w/2; no inset; it
  takes no part in the "pockets short of room" narrowing of its chain (its lanes are seen). Where the stretch ends
  between two ways (not at a crossing) the seen way keeps its edges to the joint and the next way takes the change over
  the seen taper or 1:20, and its lane lines are led to the seen lines (counted from the through lanes' outer edge at
  their seen widths) over that taper, up to SEEN_LEAD_MAX 4 m (GUESSED), never at a crossing. stretch_audit: a kerb
  change there is counted apart, 'kerb steps at a seen widening'.
- The seen roadway is laid AFTER its chain's room (round 7's "pockets short of room": lanes narrowed over the whole
  roadway, its ways one into the next across crossings) is reckoned with the map's way, so that the rest of the street
  is exactly as before (bake 1 took the seen ways out of that reckoning: Inglewood's chain was narrowed less and twelve
  routes were held). So the "short of room" list (79 / 7) is unchanged: it still names G1's and G5's chains.
- lay.roadways (only those laid) and lay.off (a pair not laid, with why). SEEN_PAIRS=0: off.
- A mapped crosswalk (footway=crossing) now ends at a roadway's LAID edges (line + sh ± hw), not at its map line ± hw
  (laid_in): with a roadway laid off its line (round 7's pockets, the seen pairs) it reached past the outer kerb onto the
  corner (bench: G1 (3840.4, 7173), G5 (3100, 5514–5517)). Map-wide (bake 2/3): off paving 153 / 28 → 109 / 19, on
  raised 52 / 8 → 31 / 3, crossing 25 / 4 → 23 / 2, loose end 70 / 10 → 69 / 10.

## 1b. Bench (obench.py, scratch b0–b4; within 150 m, lines loose/jump/off/raised/crossing)
| spot | b0 (base) | b1 | b2 (+ lines led to the seen lines) | b3 (+ crosswalk) |
|---|---|---|---|---|
| g1 (3830, 7185) | kerb 4 · 0/6/2/1/0 | 3 (+1 seen) · 0/12/3/0/0 | 3 · 0/6/3/0/0 | 3 · 0/6/0/0/0 |
| g5 (3106, 5470) | kerb 4 · 0/0/0/0/0 | 2 (+2 seen) · 0/0/2/1/0 | 2 · 0/0/2/1/0 | 2 · 0/0/0/0/0 |
- g1's 6 jumps left are not G1's: (3839, 7113) ×2 is the SOUTHBOUND approach NORTH of W 190th St (G2's place: no extent
  seen, not laid), the rest outside the corridor. Routes through every spot: pass.

## 1c. Whole bakes (scratch world1–5; index.json street_audit map / corridor)
| audit | base b50ead62 | bake 1 (G1 both, G5) | bake 3 (G1 NB, G5; laid after the chain; crosswalk) | bake 4 DELIVERED (G1 NB; crosswalk) |
|---|---|---|---|---|
| jump | 213 / 10 | 215 / 12 (G1 SB's end (3802, 7345) ×2) | 213 / 10 | 213 / 10 |
| kerb steps | 147 / 17 | 144 / 14 + seen 3 / 3 | 144 / 14 + seen 3 / 3 | 146 / 16 + seen 1 / 1 (3822.7, 7227.8) |
| off paving | 153 / 28 | 156 / 31 | 109 / 19 | 109 / 19 |
| on raised | 52 / 8 | 51 / 7 | 31 / 3 | 32 / 4 |
| crossing | 25 / 4 | 25 / 4 | 23 / 2 | 23 / 2 |
| short of room | 79 / 7 | 79 / 7 | 79 / 7 | 79 / 7 |
| held | 6 | 18: + twelve south on Inglewood Ave, "a wheel meets a median" at (3110, 3959) | 18, the same | the same 6 (46 offered) |
- G1 SB not laid (kerb_widths.json lay.not_laid): its 6.9 m kerb lane (a bus pad) is wider than a lane may be, and as a
  strip it leaves two lanes where the map's four go on — the lines jumped at the stretch's end.
- G5 not laid (lay.off): with it, the twelve routes south on Inglewood Ave are held at (3110, 3959), 1.5 km north of the
  stretch, where the pair begins south of Manhattan Beach Blvd — in bake 3 too, with the chain as before; cause not
  traced (most likely the routes' lane plan choosing a lane for G5's approach early, at the median's nose).


## 2. H2 — the map's pair that is paint: DATA, not laid
- kerb_widths.json `painted_pairs`: H2 (the stretch a–b, 20.7 m, double yellow, lanes as seen, the 12 m island).
- Not laid: the layout lays a one-way roadway at ONE offset from its map line along each way; over the 26 m before the
  join (z 5999 → 6025) the map's two lines converge from 8 m apart into one node, so kerbs and lines laid from them
  follow them, not the middle. It needs the stretch's ways re-drawn along the middle line (a rule for a way's
  geometry, and the join node shared by both roadways) — not done tonight.
- The COUNT asked (close.py on the map, lanes × 3.4 + 0.8 per roadway as the layout guesses): 1353 one-way ways of a
  pair; 131 whose two lines lie closer than the two roadways need (they overlap); 293 closer than two roadways and a
  1.2 m median. Nothing changed by it.

- Bake 4 also: loose end 70 / 10 → 69 / 10; lanes out of width 5 / 0; type change 37 / 8; standing 0 / 0 / 0 (piers too);
  frontage's audits as before (a corridor building or two of a kind moved by the walks). Bake 5 (scratch): this code with
  SEEN_PAIRS=0 — the crosswalk rule alone: every audit as bake 4 but kerb steps 147 / 17 and no seen widening, i.e. G1
  itself takes the kerb step (3825.3, 7197.0) off (counted apart now at the taper's start, (3822.7, 7227.8)); all the
  lines' gains are the crosswalk rule's.

## 3. G6 — data, not laid
- kerb_widths.json `approaches` G6 (lines2's): a two-way street whose WEST kerb moves out in two steps (18.4 → 20.9 → 24.7
  m) before Manhattan Beach Blvd. Not laid: a two-way way is laid symmetric about its map line (one edge cannot move
  alone), the steps' places are not seen (only three points), and the map's approach (398204299, 79 m) is today laid at
  F's 18 m (kerb_widths `widths`, 33.888) — which G6 shows is the mid-block width, not the approach's. Needs: cuts at the
  steps (to be seen), sh for a two-way way. The 'short of room' (3118.3, 3951.1) is the pair SOUTH of the crossing.

## 4. Left, most important first
1. G5: laid, it holds the twelve routes south on Inglewood Ave at (3110, 3959) (bakes 1, 3) — trace with a bench spot
   there whose short routes include att-anza-1a (the bench listed only northbound routes within 14 m).
2. G1 SB: the 6.9 m kerb lane with its bus pad needs a rule (a lane wider than 4.5 m, or a pad strip without a line).
3. H2: the stretch's ways re-drawn along the middle of the map's two lines (one node shared at the join).
4. The 'short of room' list still names the seen chains (G1, G5): the chain's narrowing is reckoned with the map's ways
   on purpose (else the rest of the street moves); a stretch unit between real changes would free it.
5. The 2 corridor jumps at (3839, 7113) are G2's (SB approach north of W 190th St): G2's extent to be seen.

## 5. Pictures (scratch before/ = base b50ead62, after/ = bake 4; pics.json: h 62 from above, driver's eye 45 m before)
- G1 from above: before, the NB approach's east kerb bulged and a wide planted median stood between the roadways;
  after, the NB roadway is laid 23.4 m with its seven lanes (two left arrows at the median, a right arrow at the kerb),
  the median a narrow raised strip (2.35 m seen), the east kerb nearly straight. The SB roadway is as before (4 lanes,
  not laid). The driver's eye (att-anza-2a, southbound into the crossing) shows no visible change.
- G5, G6: as before but the crosswalks' ends (not laid). H2: as before — a raised median 40 m long narrowing to a nose,
  the yellows fanning past it, where reality has one roadway with a double yellow and a 12 m island: still wrong.

## 6. Browser on bake 4 (dist built 05:04)
- PART=routes ROUTES=att-anza-1a,att-anza-2a,esa-att: 81/81 PASS (scratch chk-routes4.log).
- Whole file ROUTES=att-hueoi: 269/269 PASS (chk-all4.log; the door's "built in the dark" passed beside another job:
  esa 4229 ms, anza 408, hue-oi 1083 — not read again alone, it passed).
