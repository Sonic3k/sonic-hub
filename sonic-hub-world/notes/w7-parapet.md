# w7-parapet (round 7, worker `parapet`, 3/12/2026 from 22:53 VN; branch ai/w7-parapet from main 81d9db8)

Brief /home/claude/esa/w7/parapet-brief.md. Scratch /home/claude/esa/w7/parapet (aud.py / aud1.py: the audit and the
rule run on a world's written tiles; bake0.log = the audit alone, bake1.log… = the rule; before/ = the tree at the
before bake with the old tilework.js, built, for the pictures; pics/).

## The fault, the cause
His words: "where two ramps part there is a wall now but no parapet". A deck leaves out its parapet (bits 0/1) on a side
another deck joins (world.py structure()). Round 6 (walls_closing_fill) closed the FILL where the edge is not in another
deck's fill (bits 26/27) — but drew no rail there, and left out bridge spans. So along the gore's new wall the deck's
edge dropped 6.6 m with no rail, e.g. (2428, −400). Ends of pieces: where a narrower deck meets a wider one at a merge
or a parting, the wider's end cross-section reaches past the narrower decks' edges, its corners open to the drop.

## 1. The audit (world.py edges_audit, corridor_audit; index.json edge_audit, edge_open, ends_open)
- An edge: every side of every piece as the page draws it, each half metre, FILL_SEAM (0.2 m) outside the edge: what
  lies there (beside()): another deck's surface at −KERB_UP … +DEPTH of it (joined, or its side closes it) — or the
  highest lower deck, else the ground 0. Open = the drop is more than KERB_UP (0.15 m, a kerb) and the side has neither
  a parapet (bits at both ends) nor a rail (RAIL_L/RAIL_R). Places: within 20 m one. Not counted: in a cut (its own
  walls and barriers: the cuts' audit), a deck hidden in a wider one.
- An end: first/last cross-section of a piece, 0.3 m beyond it, five points across (±0.8, ±0.4, 0 of its half
  widths), the deck more than KERB_UP up: open if any point drops. At the data's edge = a point 5 m round it is outside
  the box and the blocks built (counted apart).
- The corridor: within 60 m of esa-att, att-anza-1a/b/c, 2a/b/c (points every 2 m).
- BEFORE (bake0, code 1st commit, index.json only changed): open edge 2947.0 m in 209 places, of them on the corridor
  75 places, 1027.2 m. Ends open not at the data's edge 19 (corridor 5), at the data's edge 9.
