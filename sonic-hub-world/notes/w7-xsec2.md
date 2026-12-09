# w7-xsec2 (round 7, worker `xsec2`, 9/12/2026 from 12:03 VN; branch ai/w7-xsec2 from ai/w7-int a983bab7)

Brief /home/claude/esa/w7/xsec2-brief.md. Scratch /home/claude/esa/w7/xsec2. Goal: XSEC_ON=1 holds no more routes than OFF
(the Gardena seven), no audit worse; then ON the default.

## 1. The bench at the route's real speed (bench.py, tools/bench-feel.mjs)
- Cause: a short route started from rest; at S12 it came to the merge at 38 km/h where the whole route is at 45
  (sideways jerk grows with v³: 2.24 against 4.1 m/s³) — the bench passed what the bake failed.
- Now: bench-feel.mjs drives the WHOLE reference route (the file of BENCH_REF_ROUTES, else the last bake's) from its
  start as the bake does, takes its speed at the point nearest the short route's start, and begins the short route
  there AT that speed (drive.js jump(0), then v; the sideways push's previous value is the one the wheel there gives).
  Each row's `feel.v0` says the speed it began at.
- The old construction is kept behind switches for the proof only: XSEC_BELL=1 (xsec's bell), XSEC_REFLECT=0 (without
  its variant (c), the reflection past the node). The bench's cache key carries them.
- Proof (12:20, scratch p1/p1b/p2): xsec's rule as delivered (bell + (c)), reference = whole bake t5 (same rule):
  #34 Inglewood Ave entrance north (node (2854.1, 3304.5); brief's "#40"): a wheel meets a parapet 48 times at
  (2843.3, 3276.1), the line 1.81 m off the paving — t5: 48 times at (2843.4, 3276.2), 1.81 m: the same.
  #40 the I-105 entrance (node (1521.4, −876.7); brief's "#46"): 4.19 m/s³ at 65 km/h — t5 4.77 at 65 (−12 %).
  S12 (#1): 2.88 at 50 km/h — t5 3.15 at 52 (−9 %).
  Bell WITHOUT (c) against bake-final3 (S12 4.0–4.1 at 45–46): the bench gave 2.25 at 38 km/h — NOT reproduced: the
  short route took the connector's other lane (the lane hint, read off final3's line, picks the nearest lane of
  THIS build: final3's code is not this tree's — merged since; the short route lies 3.6 m left of the whole one at
  −100 m and runs straight into the outer lane, the whole one merges from the lane beside over 200 m). So the speed
  is now right; the lane is right only where the reference bake was made by the same code. Hence the bench is proved
  again against a whole bake of THIS code with the new construction (n1, §3).
