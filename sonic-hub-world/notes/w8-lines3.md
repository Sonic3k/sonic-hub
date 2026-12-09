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
  the seen taper or 1:20. stretch_audit: a kerb change there is counted apart, 'kerb steps at a seen widening'.
- SEEN_PAIRS=0: off (the bench's baseline).

## 2. H2 — the map's pair that is paint: DATA, not laid
- kerb_widths.json `painted_pairs`: H2 (the stretch a–b, 20.7 m, double yellow, lanes as seen, the 12 m island).
- Not laid: the layout lays a one-way roadway at ONE offset from its map line along each way; over the 26 m before the
  join (z 5999 → 6025) the map's two lines converge from 8 m apart into one node, so kerbs and lines laid from them
  follow them, not the middle. It needs the stretch's ways re-drawn along the middle line (a rule for a way's
  geometry, and the join node shared by both roadways) — not done tonight.
- The COUNT asked (close.py on the map, lanes × 3.4 + 0.8 per roadway as the layout guesses): 1353 one-way ways of a
  pair; 131 whose two lines lie closer than the two roadways need (they overlap); 293 closer than two roadways and a
  1.2 m median. Nothing changed by it.
