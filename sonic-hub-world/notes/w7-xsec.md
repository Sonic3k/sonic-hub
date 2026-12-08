# w7-xsec (round 7, worker `xsec`, 9/12/2026 from 00:58 VN; branch ai/w7-xsec from ai/w7-freeway 1408981 "bake 10")

Brief /home/claude/esa/w7/xsec-brief.md. Scratch /home/claude/esa/w7/xsec (bench outputs b-*/, bake logs, cache/).

## 1. The bench (data/bench.py, tools/bench-feel.mjs)
- One terminal (index.json `terminals` number, or `@x,z`, or `routes` / `all`): world.py's own build() over a box of
  ±750 m about its node, the heights the WHOLE map's height system gives (solved once, cached by the rule's files and
  XSEC_ON), ground_with_cuts; every route of the last bake through the node made again as a short route (620 m before,
  320 m after, between the map's nodes on the route's own ways) with route(); in the zone (±250 m along the route
  from the node): the bake's wheels / parapet / pavement audits, and the drive with drive.js (bench-feel.mjs, the
  limits of route-feel.json); a picture from above. One process a terminal.
- The switch: `XSEC_ON=1` in the environment turns the cross-section rule on as `freeway` left it (xsec.ON → SHIFTS,
  TABLE; world.DECK_TAPER 50) — for the bench and for a bake, no edit.
