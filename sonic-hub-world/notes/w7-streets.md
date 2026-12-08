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
