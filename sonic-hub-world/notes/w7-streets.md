# w7-streets — round 7, worker `streets` (8/12 from 19:44 VN; branch ai/w7-streets from ai/w7 9148800)

Brief /home/claude/esa/w7/streets-brief.md. Scratch /home/claude/esa/w7/streets (probe.py / probe2.py: the bake run up
to the streets' layout and its audits, NOA=1 without the stretch rule; proto.py, rule_a.py: the rule tried offline on
the road records; l7.py: the tiles' audits on a world folder; cor.py: corridor counts).

## The audits (index.json `street_audit`: {kind: {map, corridor, at (corridor places, x z)}}, and `stretch rule`)
- From the road records after the layout (streets.py `stretch_audit`): kerb steps > 0.3 m between two ways of one
  street away from a crossing (not counted: two measured widths, a real change of lanes on both sides); lanes
  narrower than 2.7 m or wider than 4.5 m; driven lanes whose middle is not inside their paving; trees or palms of a
  median or an island whose bed is gone (`bedless`: a spot of `medians` no raised outline holds).
- From the tiles (lines7.py = the survey's tools/w7_lines.py made part of the bake, + planted things): loose end,
  jump, off paving, on raised, crossing; planted on a carriageway (a tree or palm on street or crossing paving, no
  raised strip under it).
- Corridor: 60 m round esa-att, att-anza-1a…2c (as the survey's).

## Where the kerb of a stretch can be read (for `poles`)
- Tiles `k` kind 3 (walk) and 5 (apron): their LEFT edge is the kerb face, as before (README TILE). Kind 6/7 halves of a
  median: left edge = its kerb. `w` outlines: their kerb runs. Nothing changed in kind; the kerb now lies at the
  stretch's width (`hw` = w/2 of the stretch either side of the map's line).

## A. One width per stretch (streets.py stretch_ways / stretch_widths / lane_split; world.py before `hw`)
- Cause: world.py make_roads lays each way `lanes × LANE` wide about the map's line; the map gives a way with a turn
  pocket one lane more than its neighbours → the kerb bulged 1.7 m each side at every pocket (survey C1: 63 jumps on
  the routes' streets; whole map 835 steps > 0.3 m away from a crossing, 119 in the corridor — probe of this code
  without the rule).
- Rule: a stretch = the ways of one street (name, class, one-way or not) that go on one into the next where nothing
  else meets them, or across a crossing where their through lanes (lane_split: left-only inner lanes and the middle
  lane are the middle; right-only outer lanes the right pockets) are the same both sides and the width differs by two
  lanes at most. Its width: a measured one it holds (WIDTHS, the hotel place's streets: `seen`, the nearest along it;
  those ways untouched), else the widest way's (`map` where the way has `width`, else `guess`). A narrower two-way way
  gets the lanes it lacks painted: a missing right-turn lane as a shoulder 's' (solid white edge line), the rest as a
  flush median 'm' in the middle (two double yellows; next to a middle lane one yellow). A one-way roadway keeps its
  lanes where they were: half its room painted at its left ('m', yellow edge) and half at its right ('s', white edge)
  (r['mw'], r['sw']). A quiet street's narrower way gets parking strips (≥ 1.8 m) or only wider lanes (no lines).
- Bake 1 (one-way roadways laid with the pocket lane painted at the left): Inglewood Ave's southbound roadway, where
  the divided road begins at s 7595 of att-anza-1a, put its through lanes 1.7 m further from the two-way street's lanes;
  13 routes held (side jerk 3.5–4.0 at 29 km/h). Hence the halves rule for one-way roadways (lanes unmoved).
- Standards read: MUTCD 2009 (= CA MUTCD 2014 Part 3) 3B.03 ¶03, ¶06; 3B.04 ¶25; 3B.06 ¶03–04; Figure 3B-7 (TWLTL).
  Caltrans Standard Plans A20A–D / A24A–E: NOT read (drawings); line widths as before.

## B. Islands (streets.py ISLE, own_skip in roadway_first)
- Cause (survey A3): roadway_first cut every band lying on a roadway; an island lies on its own street's paving and
  only a divided road's median was exempt (own_pair) — Maple's 7 islands were cut away whole, 13 palms left in the lane.
- Rule: a band that is an island's half (ISLE) is not cut by its own street's paving (as a median by its two
  roadways); what is planted on it stands on it. Audits: `trees or palms of a median or an island whose bed is gone`
  (a `medians` spot no raised outline holds within 5 cm), `planted on a carriageway` (tiles: tree/palm on street or
  crossing paving, 0.3 m in, no raised strip within 5 cm).

## E. The railway across a street at grade (streets.py, after the bands)
- The map's railway=level_crossing nodes on a street (33 on the map): per approach a stop line 15 ft (+0.75 m half
  track) from the node, two 24-in transverse lines 50 ft apart beginning 50 ft before the stop line, the RXR legend
  in each arriving lane between them: X 20 ft long, 16-in lines, 8 ft across with the R's, R's 6 ft high (MUTCD 2009
  Figures 8B-6, 8B-7 example 1, read in the figures' descriptions). The R's stroke 30 cm and width 0.6 m: from
  memory, not read. No gates or lamps (not done).
