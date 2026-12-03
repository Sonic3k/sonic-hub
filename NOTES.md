# NOTES — worker median (round 5, started 1/12/2026 19:40)

(keep current: what stands, what is in progress, what you learned)

## Setup
- Scratch: /home/claude/esa/median/ (work/ = copies of round-4 tools with my paths; layout_in.pkl captured from this branch).
- Items: M1 median opens only where a way crosses the middle; M2 lot in the middle; M3 no bed on a crosswalk; M4 look at five former signals; M5 pointed corners.

## Progress
- (19:50) read brief; capturing layout inputs.
- M1 (done in tree, baking/checking): `WAYX` in layout() = pairs of points joined by a way across a divided road's middle
  (path search ≤ PAIRW over any ground way not of that road: streets, links/ramps at grade, the other divided road's
  roadways; also the V point where both roadways meet with a street through it). `j['across']`. Openings (a)/(b) only
  at way-across ends; a crossing without one ("blind") is paved as the union of its own fills (no median fill); the
  "extra" openings count a blind crossing's piece only if it covers both median kerbs. Audit 'crossings whose middle
  is opened with no way across' 12 → 0 (base had 94 by the crude count before the way-across search was right).
  Side effects (all checked: ways join from the OUTER side): El Segundo (2016,728), Diamond (1536,7862), Marine
  (2418,3122), Hawthorne (3908,302), Rosecrans (2354,2339), Hawthorne (3936,4196) openings shrink to the way across.
  no_holes(): splitting through the centroid can miss the hole → recursion; now falls back to a point inside the hole.
  Routes unchanged (routediff). Before pictures /home/claude/esa/median/m1-before, list sheet-m1.json.
  Conductor (BOARD 19:55): no satellite tonight; keep the rule; Inglewood (3110,4806) (3111,5013) (3112,5220)
  (3113,5426) and Artesia (3030,5533) are NOT SEEN — list them in the report.
- Audits added for M2/M3 (before numbers from the M1 bake): parked cars on a planted bed 541; m2 of planted bed
  inside a mapped lot 21713.6; marked crosswalks with a bed or kerb across them 16.
- WIP for M2+M3: /home/claude/esa/median/streets-m3wip.py (M1 + audits + M3 rule + M2 cut by lots). Restore it over
  streets.py after M1 is committed.
- M1 COMMITTED 2f48934, pushed. Checks ROUTES=att-anza-2b: 161/162, the only failure the known jerk at 7941 m.
  sites.py: 0.00 m moved at all four sites. Routes: no key differs. After pictures m1-after/, mosaics m1b*/m1a*.png.
- M2+M3 in tree (not committed yet): M3 = layout rule (marked crosswalk across a median as laid opens it
  XW/2+1.2 each side, both roadways, stub < STUB 8 m joined) + roadway_first cut of crosswalk gaps (XW/2+1.2) from
  every median/island outline it makes (gap paved as STREET poly src 'xw', stubs < 8 m dropped). Audit 16 → 0.
  M2 = lots (map amenity=parking surface areas) + their aisles (hw) + stall rows (hw+5.1 one side, where ≥30% in the
  lot) cut medians in roadway_first (kerbed, rounded); median trees in a lot dropped; lot cars never on a bed
  (world.py bed()). Audits: bed in lot 21713.6 → 0; cars on bed 541 → 181 (before the stall rows) → ? (baking).
- M4 before pictures m234-before/ (lists sheet-m4.json): Edgemere×Henrietta all-way stop OK; Harkness×Ripley outside
  the tiles; Artesia×Phelan stop lines at 13.5 m (out of frame, wider view queued); El Segundo east slip end (2478,720)
  yellow lines cross in an X past the median's nose (look closer); west (662,734): limit line is for the signal ahead at x≈690 (map: signal faces forward).
- M2+M3+M4 COMMITTED 4945b36, pushed. Audits all 0; STOP 2228→2232 (Phelan: limit line/STOP past a short way's end
  now via road_at). Lot cars kept off a bed: 85. sites.py 0.00 m. Routes unchanged.
- M4 left: El Segundo east slip end (2478,720) yellow X (each roadway's left-edge yellow follows the map's V and
  they cross). A rule "two yellow lines never cross" found 292 such crossings world-wide (list:
  /home/claude/esa/median/yellow-crossings.json) of many kinds — taken out, too broad to cut blind; next round.
- M5 not started.
- Checks running: ROUTES=att-anza-2b,att-hueoi,att-anza-2a,anza-hueoi → /tmp/median-chk2.log.
- Checks on 4945b36 (ROUTES=att-anza-2b,att-hueoi,att-anza-2a,anza-hueoi): 208/210; the 2 failures are the known
  jerk at 7941 m (att-anza-2a, -2b). All my checks and the streets' own pass. STOPPED here (M5 not started).

## streets (round 6, 2/12/2026 from 11:22; branch ai/w6-streets from de89d57)

Scratch /home/claude/esa/streets/ (work/ = layout runner on pickled inputs captured from THIS tree today:
work/layout_in.pkl; `SD=<dir> python3 work/run.py` runs another streets.py — base/ is main's streets.py with the
line tagging only). Tools: work/yxf.py (every yellow contact with the map's facts), work/plot.py (top-down plot of the
layout: `python3 plot.py out.png "label,x,z[,r]" …`), work/tilex.mjs (the check's tile X count on a tiles dir),
work/edgecmp.py (edge metres beside a median or not), work/sites.py, work/routediff.py.

### S1 yellow lines that cross — DONE in streets.py (commits 03ef0b6, 362c7a0, +check/README)
- The 292 of median's list: its test counted any two yellow pieces touching. 223 of them are one line going on from
  the next way's (end to end, in line: 114 centre lines, 91 edges, 18 middle-lane lines) — not crossings. 69 crossed.
- Today's test (touch other than in line: X, T, or end to end at an angle): 85 contacts on main's streets.py:
  edge×edge of one road (the two roadways of a divided road) 53 (50 X, 3 T) · a crossover's centre line × the median's
  edges 29 (15 X, 14 T; 7 places: Grand ×4, El Segundo (1274,720), La Cienega (2304,-1427), Madrona (4641,8773)) ·
  the left edge × the centre line of the way it joins 2 (1 place: Imperial (1679,-881)) · two centre lines meeting
  at a corner with no crossing 1 (Vincent St → El Redondo (908,8724): right).
- Causes: (1) the left edge was painted from the roadway's own r['open'] BEFORE the median's other openings were
  known (another roadway across it, a crosswalk, the OTHER roadway's openings) and ignored a crossing where the
  median does not run through (cutM) — so it ran through openings and into the V where the median had ended;
  (2) where the two roadways meet/overlap (inset fixed per road while the room narrows) the two edges (each 0.35 in
  from its roadway's left) pass each other; (3) a crossover way of its own got a centre line.
- Rules: edges painted after all openings ("open where the median is"); edges_meet() (opposite roadways' edges closer
  than 0.24 → one double line down the middle; past the meeting they end; an edge into its street's centre line ends);
  crossover() → no centre line. Audit 'yellow lines that cross: <kind>' (faults 0), WHERE entries.
- Layout result: 85 → 1 (the corner). Audit diff vs main: only the new keys. Edge m beside a median 79837 → 79423,
  elsewhere 14263 → 8156. Sites 0.00 m. 34 edge lines changed by edges_meet.
- Tiles X test (work/tilex.mjs) on main's tiles: 60 X.
- Bake + pictures: driver /home/claude/esa/streets/drive-s1.sh (log drive-s1.log, bake-s1.log), sheets s1-before/ s1-after/.
- (13:00) S1 BAKED and committed 2af2165: index.json streets: the three fault kinds and 'other' 0, the corner 1;
  tiles X test 0 (60 on main); routes: no key differs (30 files); sites 0.00 m. Pictures: /home/claude/esa/streets/
  s1-before, s1-after; mosaics s1b-V1/s1a-V1 (the V kind: El Segundo slip X (2472,720), Douglas, Inglewood,
  Rosecrans, Prairie, Amie) and s1b-XCR1/s1a-XCR1 (crossovers ×4, Imperial merge, Vincent corner — outside the
  streamed squares, brown). Top-down plots of the layout: k-*.png, cmp-new.png, after-1.png.
- Checks on 2af2165 started 13:45: /home/claude/esa/streets/checks-s1.sh → chk-routes.log, chk-esa-att.log,
  checks-s1.done.
- BOARD 13:15: LOOK request for the Hawthorne Blvd middle lots (S3). Map: 12 lots (7 street_side), 47 parking_aisle,
  no parking_space, no orientation.

### S2 pointed corners — IN PROGRESS (WIP: /home/claude/esa/streets/streets-s2wip.py, not committed)
- 19 'corners left pointed (an arm curves away)' on main = 7 gores + 12 between two streets.
- Cause: at line ~589 `if bent: … continue` left every bent corner pointed; `gore` was computed and never used, and
  the bezier branch for `c['bent']` in the corner builder was dead. Round 5 (816bd70) took the smooth curve out because
  the crossing's OUTLINE still took the arc (fitted to the arm's straight line) → spikes.
- Rule (WIP): bent and gore → pointed (counted); bent between streets → the corner is the smooth curve from kerb to
  kerb, and the outline/fill take that curve (kerb = bez(...) before out.extend). Layout: pointed 19 → 7 (the gores:
  Hawthorne frontage ×3, 33rd St, Imperial (1692,-891), Havemeyer ×2 = a road parting into two of its own name);
  BUT 'corners whose outline crosses itself' 0 → 1 and 'cut straight behind' 0 → 3: to fix before it stands.
- (14:55) Checks on 2af2165 (S1 bake): ROUTES=att-anza-2b,att-hueoi,anza-hueoi PART=routes 78/78
  (chk-routes.log); ROUTES=esa-att whole file 230/231 (chk-esa-att.log): my new check PASS, the streets' rules and
  "the roadway comes first" PASS; the one FAIL is the atlas panel on foot (0.067 s of the world's clock with it shut —
  moment's area, not streets).
- S2 COMMITTED (layout only, not baked): `bent and (gore or max(mA, mB) > 20)` → pointed; otherwise the smooth curve,
  whose kerb is also what the crossing's outline and fill take; where even that folds (Lomax Ln into Ripley at 20°)
  the kerbs run to their meeting point. Result: pointed 19 → 15 = 7 gores (Hawthorne frontage ×3, 33rd St, Imperial
  (1692,-891), Havemeyer ×2) + 8 "the arm has turned away" (Lomax/Ripley, Spreckels/Ripley, Johnston/Dow,
  Ripley/High, Inglewood/137th Pl, Manor/120th ×2, Manhattan Beach/Vail); smooth 4. Plots s2-fix2.png (after),
  pointed-1.png (before); sheet s2-before/ from the S1 tiles. The 8 are NOT at 0: the smooth curve there ran > 20 m
  along a bending arm and left walks cut straight (s2-fix1.png) — a better rule is left.
- Conductor 14:40 item: the walk triangle at (3098.7–3101.1, 3441.6–3444.4), 3.4 m², is in my layout too: a WALK
  outline (roadway_first cut piece, runs [(1,3)]) — the end of Inglewood Ave's west walk band (ends z 3441.7) beside
  the at-grade start of the I-405 on-ramp (motorway_link ri 4023 from (3110.7,3436.1)); no map service way reaches
  it (the drive is world.py DRIVES). Not fixed: no time. Likely cause to test: the ramp is NOKERB and not a STREET band,
  so roadway_first's roadway does not include the ramp's at-grade pavement (only `decks`), and the drive's apron
  does not reach it; the check measures only that roadway, so it cannot see it.

## streets2 (round 6, 2/12/2026 from 15:05; takes over from `streets`; same branch ai/w6-streets, from 20b82cb)

Scratch /home/claude/esa/streets/ (same tools). Items T1 walk on a ramp's foot · T2 bake + checks · T3 pictures ·
T4 the eight pointed corners · T5 Prairie/Amie yellow edges.

### T1 — the walk on the I-405 on-ramp's foot at Inglewood (3100, 3443)
- TESTED (work/t1test.py): the worker before guessed the ramp's at-grade pavement is not roadway. FALSE: ramp ri 4023
  (motorway_link, not a bridge, layer 0) has its STREET band, and roadway_first has it; the tip (3.35 m², kind WALK,
  one kerb run along the ramp's NW edge) lies 0.000 m² on the roadway — it was CUT by the ramp's band.
- Cause: streets.py corner loop `if any(... NOKERB or _link or bridge ...): continue  # a ramp leaves or joins: no
  corner`. At Inglewood × the ramp the legs are N 1873 (corner to 153rd), E 155, S 2898 (next 'straight', kendL 12 /
  kendR 0), ramp 4023 ('straight', kends 0). With no corner between S arm and the ramp (38°) the S arm's west walk
  starts at the node, and the part of it on the far side of the ramp's band (between N arm's kerb line and the ramp's
  edge: where a car turns from Inglewood onto the ramp) is left as walk. Nothing laid the turning room as roadway,
  so "the roadway comes first" (which measures raised things on the roadway AS LAID) could not see it.
- Rule (3ff7d75): a ramp at ground level meets a street with a corner like any other (radius() already gave a link
  10 m); only a freeway's own carriageway (cls motorway) and a deck have none. The rest of the corner rules apply
  unchanged: two one-way arms (a link and a divided road's roadway) are a gore → pointed (WHERE 'pointed' 7 → 95);
  an arm turned away → pointed (8 → 14).
- Audit `ramp_foot` (the kind over the whole map): every turn onto or off a ramp at ground level (B arrives, A leaves,
  same layer, at ground) = the two kerb lanes (middle 1.5 m in from the kerb, as the routes drive), each 6 m past where
  the corner would end, meeting, rounded at 7.3 m (AASHTO passenger car's smallest centreline turning radius), a car's
  width (±0.9 m). Raised things (walk outlines, corners, bands other than street/gutter) under it > 0.1 m² = fault.
  First tries (a fan between the arms; a cubic from points 6 m out) were wrong — the fan counted medians and gore
  walks, the cubic swung into the corner; pictures t1-old-rooms.png, t1-new-left.png.
  Layout: 32 turns looked at; old rule 14 (55.3 m², T1 among them: 0.6 m²) → new 2 (2.0 m²): (3976.8, 10472.7)
  Hawthorne Blvd's one-way roadway → its primary_link slip (hw 2.1, curving within 6 m) 1.7 m²; (3415.1, 8219.9) Del
  Amo's one-way roadway → secondary_link 1630 curving away, 0.3 m² of a median nose. Both: the audit's lane line is
  the arm's straight line at 6 m out, and both links curve within that — likely the audit's geometry, NOT SEEN closer.
- Check: "the roadway comes first" now also needs that count at 0 (and > 0 looked at). With 2 left it will FAIL
  until those two are settled — not weakened.
- Bake T2 started 15:26 (bake-t2.sh → bake-t2.log, build-t2.log, where-t2.txt).
- Bake 1 (3ff7d75: S1+S2+T1) done 15:34, NOT committed (superseded by bake 2). Its checks: routes: no route's line
  moved; `ctl` moved for 8 routes — the signal at the I-405 off-ramp × Inglewood (3110, 3484): SB stop 12.5 m earlier
  (z 3478.8 → 3466.3: hueoi-amie, hueoi-anza-*), NB 3.3 m (amie-hueoi, anza-hueoi, att-hueoi, esa-hueoi; also z 3605 →
  3610) — the off-ramp's corner (link radius 10 m) now sets that arm's mouth and so its limit line. sites.py (20b82cb
  vs 3ff7d75): 0.00 m at all four. held: the same 10 as on main (decks' I-405 north — not streets).
- Audit lanes follow each arm's own curve (in 2d5ea2e): the 2 left → 0 (both gores, untouched by T1/T4: they were
  the audit's straight lines).

### T4 — the eight corners "the arm has turned away" (2d5ea2e)
- Cause (probe work/t4-probe output t4-probe.txt: phi, R, t, sA, mA, offsets for each): reach m = s + t, t =
  R/tan(phi/2); at 43–62° with R 4.5–7.5, t = 10–15 m and the kerb lines meet 9–15 m out (s), so m = 21–29 m; with
  that reach any curving residential arm bends > 2.5 m off its line → 'bent' → S2's 20 m cut → pointed. Two of
  the eight (Johnston/Dow 115°, Ripley/High 58°) have s 25–44 m: a crossing of several map nodes (the ways make a small
  triangle), the arms' points far from where the kerbs meet. So 20 m measured nothing of the standard: the angle does.
- Rule: a bent corner between streets is the circle of the corner's OWN standard radius tangent to both kerbs as
  they really run (kerb_fillet: each kerb offset by R into the land, centre where they cross, touch points = the kerb's
  nearest points to it) — no reach limit. Pointed only: phi < 30°, or the kerbs within 30° of each other where the
  circle touches (sweep > 150°: two streets side by side — a fork), or no circle within 60 m. Gores unchanged.
  (First try took touch points on the offset curve: up to 0.56 m off the circle → spikes; fixed.)
- Layout: 'turned away' 14 (8 + 6 the T1 rule added at links) → circle 12, pointed 6 (forks: Lomax/Ripley,
  Mansel/Kingsdale link, Grant link 20°, Kingsdale link 12.7°; no circle: Johnston/Dow, Ripley/High). The S2 smooth
  4 now take the circle too. Pictures: t4-after-2.png (12 corners, layout), t4-before-3ff.png (same with bake-1 code),
  t4-left.png (the pointed ones). Seen: Ingl/137th, Manor ×2, MB/Vail now round; Maricopa, Lucia round; Prospect a
  small kink (S2's curve was smoother); Mackay/Ripley SE spike and the Prairie-link sliver (4735, 4985) were there in
  bake 1 too — not settled.

### T5 — Prairie Ave (4595, 8190): both yellow edges on one side of the median
- Map: SB way 2638 lanes=6 turn:lanes=left|left|none|none|none|right for the 69 m before Del Amo (lanes=3 before),
  its line where the 3 lanes run; the layout lays 6 lanes (hw 10.6) symmetric about that line → 2.3 m into NB 3726
  (hw 5.5, 13.7 m away); the median and both left edges end inside it.
- Kind counted (work/t5count.py → t5-count.txt): opposite roadways of one divided road laid into each other, lines
  ≥ 3 m apart, ≥ 15 m: 63; 60 of them with turn pockets in one roadway's turn:lanes. Rule wanted: a roadway widened
  for pockets widens toward the pockets' side (left pockets into the median, right into the kerb) — moves lane lines
  and so routes: NOT done. Amie Ave (4125/4126, 4276, 9692) is the other kind: the V where they meet (d 0) — not
  looked at further.

### T2 / T3 — bake 2 (aed3d00: S1 + S2 + T1 + T4), pictures
- Bake 2 16:07–16:17 (bake-t3.sh → bake-t3.log, where-t3.txt, build-t3.log). index.json streets: ramp foot 0 of 32;
  circle 12; pointed: fork 3, 'no circle' 3 (2 of these are sweep-forks: label fixed in streets.py after the bake);
  gores 95; outline crosses itself 0; yellow faults 0; on a roadway 0 m². held: the same 10 as main (decks').
- routediff (routediff-t3.txt): no line moved; ctl as bake 1 (the off-ramp signal on Inglewood). sites.py
  3ff7d75 vs 2d5ea2e: 0.00 m at all four (and 20b82cb vs 3ff7d75: 0.00).
- Sheets: t3-after/ (sheet-t3.json, from bake 2), before = s2-before/ (S1 tiles); mosaics t3a-11/21 (after),
  t3b-11/21 (before). Lucia/Spencer, Lomax/Ripley, Prospect: brown (outside the streamed squares) in both — seen
  only on the layout plots (t4-after-2.png, t4-before-3ff.png). T1: t1-plan-decks.png (before, decks' w10 tiles),
  t1-plan-after.png (after, my tiles: no walk under the turn), t3-after/t1-walk.png, t1-wide.png.
- LOOKED: round now where pointed: Maricopa/Earl SE, Inglewood/137th SW, Manor/120th ×2. Cost at the acute ones:
  the crossing reaches 14–33 m along the through street (Manor: 120th's lines and Manor's STOP begin ~18 m out;
  Mackay and Spreckels: Ripley's centre line and a STOP out of frame). Ripley/High unchanged (floating walk hook,
  'no circle'). T1: no walk under the turn; but between Inglewood's north arm and the ramp lawn meets asphalt with no
  kerb (that corner gets no kerb) — not settled.
- Checks on aed3d00 (bake 2): ROUTES=att-anza-2b,att-hueoi,anza-hueoi PART=routes 78/78 (chk3-routes.log);
  ROUTES=esa-att whole file 231/231 (chk3-esa-att.log) — "the roadway comes first" PASS with 0 of 32 ramp turns;
  the atlas panel check passed this run too.
- STOPPED 17:17. Left, most important first: (1) T5's kind (63 stretches, turn-pocket widening laid symmetric about
  the map's line) — rule written above, not done; (2) the acute-corner cost of T4 (crossing reaching 14–33 m along
  the through street at Spreckels, Mackay, Manor: lines and STOP pushed out) — the conductor to judge, maybe a fork
  threshold higher than 30°; (3) no kerb between Inglewood's north arm and the I-405 on-ramp (lawn meets asphalt);
  (4) Mackay/Ripley SE spike, Prairie-link sliver (4735, 4985), Ripley/High hook, Johnston/Dow fragments (all
  there before); (5) Lucia, Lomax, Prospect never seen from the tiles (outside the streamed squares).
- (18:00) Conductor's word: branch mergeable WITHOUT Gardena. Merged origin/ai/world-core (8bcc595: 40 offered, none
  held) → 7533392. 3defa70: gardena-2112 level 0 + note (point/street/guess kept); blocks.txt b5_3…b8_3 tagged
  `# for gardena-2112` — a block beyond the box is built only for a place at level ≥ 1; foot rule at a baked kerb spot:
  6 m behind the car looking at it, clear of tree/palm/lamp/sign/signal pole by 2 m.
- Bakes queued 18:00: bake7 (tree, conductor osm → w7) = proof 2: must equal the tree's committed world (8bcc595) byte
  for byte; bake8 (snap7 = 3defa70 with Gardena level 1, tree osm → w8) for the p1 retake.
- Gardena summary of held/faults: /home/claude/esa/places/gardena-held.md.
- PROOF 2 DONE (18:47): bake7 of 3defa70 (merged with origin/ai/world-core 8bcc595), conductor's osm → routes/ (40), tiles,
  routes.json, index.json (none held) byte-identical to the committed world of 8bcc595; plus places.json (empty: no
  level-1 place without a spot), committed. bake8 (Gardena at level 1 with the new foot rule) still queued at 18:47.
- (18:53) bake8 (Gardena level 1, foot rule): he [7809.2, 3759.54, 70.3] — 6 m behind the car, looking at it; nearest
  tree/lamp/pole 5.71 m. Held 22 (18 old by the moved heights + the same 4 Gardena). p1 NOT re-taken (dist in use by the
  checks; to do: copy w8 into world/, build, shots.mjs p1, then restore world/ with git checkout).
- Checks running at stop time on the merged branch (dist from the committed world): chk2/places.log (PART=places), then
  chk2/full-esa-att.log (the whole file, ROUTES=esa-att). Not read before the stop.

## heights (round 6, worker `heights`, from 2/12 19:20 VN; branch ai/w6-heights from origin/ai/world-core 8064193)
Scratch /home/claude/esa/heights/. Tools: `srun.py <out.pkl> [hin.pkl] [n]` the system's solve on decks2's pickled
input (5–10 s; with n: the n worst of each broken kind, with what a sample is tied to); `cmp.py a b [hin] [n]` every
road's largest height difference (absent = 0); `pr.py id,… a.pkl b.pkl` profiles side by side; `why.py id,… a b` a
way's crossings and its end nodes' ways; `near.py x z R cls a b`. old.pkl/oldw.pkl = today's solver on hin/hin_wide.

### 1. The wall on the walk at (2306, 736) — DONE, 3fdac17
- Not the abutment of 159601735 (decks2's rule never fired because that abutment's foot is NOT on paving). The wall is
  I-405's own fill wall (tile 4_1 piece 17, right side, segment from the point 2 m before its joint with its bridge
  to the joint). structure() tested the foot on its way's points (6 m); the piece has a point 2 m from the joint
  (squaring) and, merged, the joint inside; the merged joint took 'no wall' (bit 7) from the bridge side only, so that
  segment kept its wall and its foot at the joint, squared as the page squares it, lay 0.3 m into the walk.
- Rule (world.py walls_as_drawn, after merge_pieces): every wall segment and abutment tested again on the cross-section
  tilework.js draws; over paving there is none. Bake: 2 segments left out, 0 abutments; routes unchanged; walls.mjs
  lists no foot on the walk. decks2's five lines removed (folded in).

### 2. The heights as one system — heights_sys.py, behind HEIGHTS=system (heights.solve's first lines)
- unknowns: heights.py's samples (one per node, crossings, ≤ 10 m) + a sample at each ramp foot's edge. Fixed 0:
  nodes where streets meet (heights.py's rule), a ramp's foot across the street's half width (max w/2 of the streets
  at its node, ≤ a third of the ramp), ramp ends at the data's edge (degree-1 nodes of links; GUESSED, 9).
- LP (scipy linprog HiGHS), per part of the graph (union of edges not through a fixed sample, crossings, ties); parts
  with no raised bound stay 0. Rows: |Δh| = t; t − o1 ≤ gentle·d; t − o2 ≤ steepest·d; t − o3 ≤ 15 %·d; second
  difference within κ(d1+d2)/2 + q (κ = 1/v², v 29/20/15 m/s); upper − lower ≥ clearance − x; tie |h − interp| ≤ p.
  Cost: 1·h·length (×10 on a street not a bridge) + 650·t + 200·o1 + 1e5·o2 + 1e7·o3 + 1e6·q + 1e5·x + 1e4·p.
- Ties (one surface): a sample of a ramp or a carriageway whose line is within 45° of a motorway's (same ref for a
  carriageway), decks overlapping by 0.3 m, the two not crossing, and the map's level (layer, bridge) the same.
- First numbers (hin.pkl): solve 7 s, 1 part, optimal. P1 offline: narrow vs wide box 11 roads differ, all within
  140 m of the narrow box's edge x = 5000 (roads beyond it missing in the narrow input) — today's solver: 153 roads,
  7.3 m, up to 5 km away. Broken: clearance 19, steepest grade 58 (15 %: 2), curve 13, ties 101 (≤ 0.31 m, mutual
  ties of the 105/405 carriageways and ramps beside them).

### 2b. State at 20:15 (offline s16 = the tree's heights_sys.py; srun.py, rpo.py, cmp.py)
- Rules added since: crossings over a TUNNEL (tunnel=yes; 3 ways, 34 crossings) need no height (under the ground: the
  world has no ground below 0) — today's solver counted them among its 65 'short'; a bridge's floor (BRIDGE_MIN 5.2)
  only where the gentle grade from the ground AND from a track's ceiling (rail deck 9.0 − 6.7, guessed) allows; the foot
  as world.py's ramp_foot measures it (line within 1 m of the street's edge), capped at the street's width (GUESSED: the
  Inglewood entry runs 100 m along Inglewood Ave's kerb); W_C 2000 per unit of grade change; W_LINK 0.01 (a ramp's
  height counts little: one climb at one grade from foot to freeway); ties: any freeway-class deck over another at one
  level (express lanes over I-405 too), ramp over ramp only where they share a node; every segment within 30 m.
- World.py SYSTEM mode (HEIGHTS=system): ramp_foot takes nothing off (held = a copy, FOOT_INFO h0 = g0 = 0, so the
  let-outs are no-ops); split_by_height does not cut a link within its foot + 15 m (FEET from heights_sys) — a cut
  is a new way and moves the routes' lines (bake2: 18 routes 'leave the pavement by 13.8 m'); no FLAT rule, no pairs
  made level again (ties do it).
- Offline s16: audit clearance 7 · grade over steepest 32 · 15 % 0 · curve 1 · one surface 1 · ground 0; no-room
  places 5: the I-405 knot under the Green Line at (2454, −911) (rail height 9.0 guessed: I-405 must pass under it ≤ 2.3
  and over Imperial Hwy 6.6 within ~100 m), (2468, −763), Hawthorne Blvd's raised street and its ramps (3910, −1223),
  (3927, −1115) (E4: a ramp ending on a street's bridge), (906, −672) Atwood Way. Ramp audits offline: climb-level-climb
  0 (today 30), over 8 % 2 (today 7). P1 offline (s8 rules): narrow = wide to 0.000 m west of x = 4800; within 200 m
  of the narrow box's edge up to 1 m (its input lacks the ramps that join I-405 beyond the edge).
- Bakes (scratch wdN, logs bakeN.log, DECKS_DUMP netN.pkl): bake1 (s9-ish, world.py untouched): decks gaps 3 folds 1
  joined 93 ends-off 6 clear 108/11 steps 5 steep 1; 24 routes held. bake2 (s11): gaps 2 folds 1 joined 41 ends-off 3
  clear 49/9 steps 6 steep 2; 24 held (lines 13.8 m off: foot cuts; parapet at (2970, 3478); slope push 2.0).
  bake3: SYSTEM mode + s16.

### 2c. State at 20:40 — bake4 (wd4: SYSTEM mode, s16 rules, links never cut) holds 0 of 40 routes
- bake4 decks' audits (today's integration → system): gaps 2 → 2 · folds 0 → 0 · joined at two heights 68 → 5 (3 of
  them 3 cm; Hawthorne Blvd's ramp onto its raised street (3900–3912, −1217..−1234) 0.17/0.23 m) · ramp ends off 1 → 1
  ((−481, −930) 0.07 m) · clearances deck/deck 87 → 57 · deck over a way on the ground 31 → 2 · climb-level-climb 29 →
  0 · grades over 8 % 21 → 2 (Hawthorne's ramp 9.4 %, Atwood Way 181892526 9.4 % — both on the no-room list).
- routes: audit holds none; feel.mjs (feel0.log today, feel4.log system, feelsum4.txt): every route's slope push ≤ 1.30
  (today ≤ 1.35), side jerk ≤ 2.61, straight ≤ 0.115 — 0 over a limit. LINES: identical (to the mm) on 30 routes; 10
  routes move up to 1.11 m at (2972, 3523) (Inglewood Ave): today's world CUT the ramps 159864304 and 398204301 there
  by their heights (a cut is a new way to the route builder); the system never cuts a ramp. Cut ways differ between
  today and any new heights (today 29, bake3 17): lines that depend on cuts depend on heights — the routes' part.
- Pictures (/home/claude/esa/heights/pics): ramps-top10.png (the ten ramp chains that change most, today dashed),
  inglewood14.png (the Inglewood entry: foot 15 m level, one 3.2 % climb, crest into I-405), r-*.png (heights along
  routes, today dashed: the system's are straight grades, today's wave).
- s17–s19: clearance where decks at two LAYERS overlap (not joined, not one freeway's two carriageways): offline 58
  broken at 15 places (side-by-side bridge/non-bridge decks with explicit layer 1 vs 0 are ambiguous); bake5 tests it.

### 2d. 20:55 — bake5 (wd5: s19 = the tree's heights_sys.py, overlap clearances) and the wider bake
- bake5: decks gaps 2 · folds 0 · joined 11 (all ≤ 9 cm but Hawthorne's 0.17/0.23) · ends off 1 · clearances 49 / 4
  · climb-level-climb 0 · over 8 % 2. Routes: 0 held; feel5 (feelsum5.txt): 0 over a limit; lines as bake4 (10 routes
  1.11 m at Inglewood, the rest to the mm).
- P1, a REAL bake with the four blocks east (atlas copy with gardena-2112 level 1, scratch tree
  /home/claude/esa/heights/p1, OSM b5_3..b8_3 from /home/claude/wt/atlas/…/osm; DECKS_DUMP netW.pkl): 343 roads more,
  none off the ground; all 441 roads off the ground of the narrow bake have the SAME profile, bit for bit (p1bake.py
  net5.pkl netW.pkl). (Today's solver moved heights 5 km away with these blocks: places' 19 held routes.) bakeW1 died
  writing esa-el-segundo-2015/streets.js (scratch dir missing) before its routes' audit; bakeW2 reruns it.
- P6 on a scratch copy (/home/claude/esa/heights/p6/sonic-hub-world, world = wd5, built): whole checks file
  ROUTES=anza-att-inglewood → p6checks.log. Side views (sheet.mjs, side.json: Inglewood entry, I-405 N → I-105 crest,
  Nash St exit, the 105–405 connector, El Segundo ramps): pics/side-today, pics/side-system.

### 2e. 21:06
- P1 real bake (bakeW2.log, wdW): the 40 old routes all offered; held only gardena-2112-esa (line 1.37 m off the
  pavement at 9052 m) and gardena-2112-anza-spencer-earl (2.71 m at 8409 m) — new routes, streets' faults (places'
  notes list both), not heights. Heights within the old ground bit-identical (above).
- P4 table before → after of every route's largest slope push: /home/claude/esa/heights/push-table.txt (feel0 vs
  feel5): the ten north 1.31–1.35 → 1.13–1.30; the rest ±0.08; most 1.30.
- P5: pics/ramps-top10.png, pics/inglewood14.png, pics/r-*.png, side views pics/side2-system (today's in
  pics/side2-today when its sheet run ends) — looked at: no deck through a deck, no knee, no wave seen.

### 2f. STOP STATE (21:30) — today's solver still the one in use; the system beside it behind HEIGHTS=system
- Last bake of the tree's code: bake7 (wd7, net7.pkl, where7.json). Decks: gaps 2 · folds 0 · joined 10 (≤ 9 cm but
  Hawthorne's raised-street ramp 0.17/0.23 m) · ends off 1 ((−481, −930) 0.07 m, I-105's west end at Imperial Hwy) ·
  clearances deck/deck 52 (tunnels 159557622/159557645 drawn at the ground ~11, Hawthorne Blvd's bridge and ramps ~8,
  the I-405 knot under the Green Line ~10 — rail deck 9.0 m guessed —, the rest side-by-side decks at two layers) /
  over the ground 4 · climb-level-climb 0 · over 8 % 2. Routes: 0 of 40 held; feel7 (push-table.txt) push ≤ 1.30,
  side jerk ≤ 2.61, straight ≤ 0.115.
- P6 on bake5 (p6checks.log, scratch tree p6, ROUTES=anza-att-inglewood, whole file): 244/246. FAIL 1: streets —
  2 corners cross themselves at La Cienega Blvd (2199, 354), (2210, 329), where ramps 539414055/159601730 now lie on
  the ground differently (streets' corner rule meets a new layout; where7.json). FAIL 2: bridges — 1 point of deck
  edge on fill over a walk at (3098, 3457) Inglewood Ave: ramp 398204301 no longer cut there (today's heights cut it).
  Both remain in bake7.
- LINES: 30 routes identical to the mm; 10 (the att-/esa- routes past Inglewood Ave) move 1.11 m at (2972, 3523),
  because today's world cut the Inglewood ramps by their heights and the system's heights do not leave them there.
- NEXT, most important first: (1) the two P6 fails (the Inglewood exit's foot over the walk: hold the walk short of
  the held ramp as for today's held ramps, or cut it as today; the La Cienega corners: streets'); (2) clearances where
  decks at two layers lie side by side (layer 1 bridge beside layer 0) — tell side by side from stacked; (3) the rail
  deck height 9.0 is a guess that makes the I-405 knot impossible (the Green Line flies far higher there); (4) the
  route lines' dependence on cuts (routes' part); (5) then switch: HEIGHTS default system, bake the tree, remove
  heights.py's old solve and world.py's non-SYSTEM foot rules (ramp_foot's cubic, FLAT, pairs made level again).

## heights2 (round 6, worker `heights2`, from 2/12 21:27 VN; branch ai/w6-heights, merged origin/ai/world-core)
Scratch /home/claude/esa/heights2/ (tools/: idx.py index summary, rcmp.py route-file compare, switch_world.py the switch
edit, heights_new.py; srun.py/why_order.py/why2.py/chain.py/air.py offline on decks2's hin.pkl; bakeN.log, wdN, netN.pkl).

### 1. The two browser faults — DONE 6ddd4e4 (bakes wd1, wd2 with HEIGHTS=system)
- a. The deck edge over a walk at (3098, 3457) is the Inglewood Ave ENTRY to I-405 N (758006786 → 159922998, 0.21 m up at
  their joint), not 398204301. Cause: cut_walks_under_fill drew the fill from each way's own 6 m points, its end squared
  to its own last segment; the tiles square a deck end to the joint it shares (structure(): a point 2 m in along the
  joint's vector). Rule: the fill's ends squared to their joints the same way (joint_w & co. moved up, unchanged).
  over_walk 1 → 0.
- b. La Cienega corners: the links across the divided road's middle (159601729, 539414054) were FLAT structures under the
  old solver; on the ground they are street ways, and the crossing merge skipped links → the far end a crossing of its
  own 15 m off. Rule (streets.py): a link on the ground across a divided road's middle joins its two ends into one
  crossing. Corners crossing themselves 2 → 0; 1 crossing joined; route lines/heights bit-identical (ctl indices only).

### 2. The switch (code in the working tree, /home/claude/esa/heights2/switch.patch = its first form) — NOT yet committed
- heights.py: only the numbers, height(), and solve() → heights_sys.solve (FEET, RAILS copied). world.py: SYSTEM gone,
  RAMP_FEET (the per-id list of 3 Inglewood ramps), ramp_foot's cubic, FOOT_INFO/ORIG, the let-outs, FLAT, the pairs made
  level again — all removed; held_far() decides HELD exactly as before (a ramp at grade with a foot; two into one far
  node: neither). The 3 ex-RAMP_FEET ramps are now held by the rule like every other.
- bake3 (the switch alone) was baked into the tree, then the conductor's 22:00 message (TUNNELS) came first: not proven.

### 2b. Tunnels, the track, the order audit (conductor 22:00) — heights_sys.py
- A tunnel (tunnel=yes, 3 ways, layer −1) is ON THE GROUND: its samples fixed at 0; every way crossing it clears it.
  A street on the ground over a tunnel is no constraint (no room below 0, nothing gained by lifting the street — the
  LP had lifted Imperial Hwy 1.1 m): set apart and counted (6), as are ramp feet at grade over one (2).
- Tracks (light rail bridges) are ways of the system: unknowns with their own grade (3 %, most 6 % — GUESSED) and curve
  (25 m/s — GUESSED), a bridge floor like a freeway bridge's, ordered by layer (road over track 8.2, track over road 6.7).
  world.py draws each track in ≤ 10 m pieces at its heights (a tiles 'e' line has one height), piers at their heights.
- ORDER audit (heights: audit: order wrong at a crossing …): the upper's surface less a deck's depth (1.6 m) not over
  the lower's surface = a deck through a deck. Threshold stated before: 0. Offline hin.pkl: 0 (6 before the set-apart rule,
  all streets/feet at grade over the tunnels). Check added to the bridges block.
- Two layers overlapping in plan (OVERS): only where STACKED (one's line over the other's deck); side by side (edges only)
  no constraint, pairs counted. Offline: clearance short where decks overlap 58 → 24.
- Answers: (1) chain 759217280…159557622…759217278 (ramp 2 of top10): 15.1 → 5.2 → 1.9 → 0 at the tunnel → 0 → 6.4; no
  ramp chain stays > 650 m in the air with nothing under it (air.py: none). (2) the chain from (2443, 199) at 13.2 m: no
  crossing of its own (its own crossings are streets at 0 → 6.6); it is 159601735 (layer 1, I-405 N → I-105) whose line
  lies over 159604027's deck (layer 0, at 6.6) at 5 samples — stacked by the map's layers — and FILL keeps the chain up
  to the next stack. Right by the map; LOOK asked on the BOARD.
- Offline P1 (hin vs hin_wide): 6 roads differ, all x > 4880 (the narrow input's edge); P2: 4 parts, all optimal.

### 2c. 22:26 — a92a50f: the switch + tunnels/track/order audit, the tree's world baked from it (bake5)
- Session stopped 22:18 (server), resumed; bake5 (PID 8568) finished: 40 offered, 0 held. Before it, bake4 (same but
  tunnels still at layer −1 for the streets) held 18 routes: a median of La Cienega over the I-405 tunnel ramp
  159557630 (2304, −593) — rule: world.py lays a tunnel on the ground at the ground's layer for the streets (what of
  theirs would lie on its roadway is cut as from any roadway).
- Numbers in the commit message. Order audit 0; set apart 6 streets on the ground over a tunnel + 2 ramp feet.
  climb-level-climb 1 = 759217280→13268340→119963308: 15.1 m over the Green Line (track 6.7–6.9 + 8.2), down, then
  119963308 tied (one surface) to 13266310 at the split, both at the bridge floor 5.2, down to the tunnel portals.
- feel5.keep (feel.mjs on the tree's world): 0 over a limit (push ≤ 1.32, side jerk ≤ 2.32, straight ≤ 0.115).
- Browser (item 3), started 22:24: driver A /home/claude/esa/heights2/longA.sh (whole file ROUTES=anza-att-inglewood →
  arrivals of REST → the hotel scene), driver B long2.sh with cover.py's 6 pieces; logs /tmp/h2-r/*.log. Both restart-
  proof (a finished log is skipped): rerun the same commands (driverA.log / driverB.log have them).

### 2d. 23:30 — 094a9c4: what yields where there is no room (bake7 in the tree)
- The FAILs on a92a50f's world (whole file: the route step 6 cm/0.5 m at att-amie-inglewood 1055 m; piece 2: "slope
  comes and goes gently" 12.5 % on att-hueoi, esa-amie-inglewood) = Atwood Way's entry to I-105 (906, −700): 12.7 %
  grade. Fixed by the yield order (commit message). Routes changed: only the 18 over that entry (y only, ends equal),
  so the arrivals run (61/61 on a92a50f) and the scene (unchanged streets.js) stand.
- Browser runs on a92a50f (bake5) that stand: piece 1 (amie-esa-inglewood, hueoi-att, amie-anza-spencer-earl) 78/78 —
  its routes are bit-identical in bake7; arrivals 61/61; scene passed. Whole file on bake5: 246/247 (the Atwood step)
  → /tmp/h2-r/old-whole-bake5.log.
- On bake7 (started 23:25): driver A /home/claude/esa/heights2/longA2.sh (whole file, then pieces 6 and 5), driver B
  long2.sh pieces 2, 3, 4 (driverB2.log). Logs /tmp/h2-r/.
- Item 4c, written down (not done): the route builder (world.py, the routes' part: "consecutive pieces of one street
  read as one leg") merges pieces of a cut way only when they carry a NAME; links have none, so a ramp cut by height
  ('#0', '#1') is two legs and the line blends between them at the cut — the 10 routes' 1.11 m at Inglewood Ave. To
  make the plan of the map's ways as they are before any cut: merge consecutive pieces of one original way (id before
  '#') as one leg too. Small in code, but it moves every route over a cut link: needs a bake and all pieces re-driven.

### 2e. STOP STATE (00:35) — tree = 094a9c4 code + its bake7 (the world in git); browser on bake7:
- Whole file (ROUTES=anza-att-inglewood): 246/247. The one FAIL: streets, "no corner that crosses itself" = 1, at
  (3942.8, −1223.3) (where8.json, a scratch bake of the same code): Hawthorne Blvd's raised street by I-105, where
  094a9c4's yield order moved 539399990 (2.4 m) and its ramps. Cause not yet found — NEXT, first.
  The bridges checks (no step on a route; the ORDER: 0 wrong, 8 clearance short, 6 + 2 set apart) pass.
- Pieces (PART=routes): all 6 of cover.py pass — 1 (78/78, on bake5; its routes bit-identical in bake7), 2 (78/78),
  3 (65/65), 4 (65/65), 5 (74/74), 6 (76/76) on bake7. Arrivals of the other 24 (61/61) on bake5 — route ends equal in
  bake7. Scene esa-el-segundo-2015: passed on bake5 (its streets.js unchanged since). Logs: /home/claude/esa/heights2/logs.
- feel7: push ≤ 1.32, side jerk ≤ 2.32, straight ≤ 0.115 (0 over a limit).
- Left, most important first: (1) the corner at (3942.8, −1223.3); (2) item 4c (cut ways and the lane plan) as above;
  (3) the LOOK on the BOARD (159601735 over 159604027); (4) Gardena (item 5) not started.
- A scratch bake (wd8, STREETS_WHERE) may still be running at the stop, writing only to /home/claude/esa/heights2/wd8
  (and the same esa-el-segundo-2015/streets.js the tree has); it is not needed.

## corner (round 6, worker `corner`, 3/12 01:25 VN; branch ai/w6-heights from 1ba74bb)
Scratch /home/claude/esa/corner/ (dump.py: the bake up to the streets' layout, the crossing near (3942.8, −1223.3) →
old/new/fixed.json, old = a92a50f's heights_sys.py on the path; dump2.py <tag> <GROUND_PIECE_MIN>: what lies near
169th St × Hawthorne → off.pkl / on.pkl; bake9.log, bake10.log, where9/10.json; browser.sh = the browser chain).

### 1. The corner crossing itself at (3942.8, −1223.3) — DONE 8bd0122
- Cause: 094a9c4's yield order lowered Hawthorne Blvd's way 398780930 (14.4 m, from the raised street by I-105 down to
  the crossing at node 1922406204, (3927.0, −1239.5)) so its height fell under HT_UP 2.0 m before its end;
  split_by_height cut it there and the 2.0 m piece ON THE GROUND became a street arm of that crossing (kerb end 16.5 m
  along a 2 m way), whose corner with the I-105 ramp 398776088 crossed itself. In a92a50f the way was a structure whole,
  its arm 'straight'. A way's being street or structure flipped with a height.
- Rule (world.py split_by_height, every way but a ramp, which already has the stricter rule): no piece on the ground
  shorter than GROUND_PIECE_MIN = 20 m is cut off; it stays with the piece up (which comes down over GROUND_FADE).
  Count 'heights: pieces on the ground too short to cut off, left with the piece up' = 1 (offline on bake7's roads
  the only street piece on the ground under 20 m). The crossing's arms and outline are again a92a50f's (dump: same).
- Bake10 (in the tree): 40 offered, 0 held; corners crossing themselves 1 → 0, cut straight behind 1 → 0 (La Cienega
  both 0; STREETS_WHERE lists neither); decks' audits and heights' audit as 094a9c4 (+ the new count). Route files and
  esa-el-segundo-2015/streets.js unchanged. Tiles changed: 7_9, 7_10 only — now byte-identical to a92a50f's.

### 2. Why tiles 7_9 / 7_10 (169th St × Hawthorne, 6 km off) changed — explained, NOT fixed (next fault of its kind)
- What moved: three paved medians (kind 6 in the tiles' 'w'): (3914.6, 4982.9) 19 points and (3915.4, 4990.8) 28 points:
  the same vertex set, the ring started at another vertex (rotated by 18 and 27), the kerb runs renumbered with it,
  Hausdorff 0.000 m; (3921.0, 5398.1): 0.04 m, area 1.55 → 1.58 m² (its simplify(0.01) from another start). 094a9c4 had
  changed the same three the other way (so did that commit's 7_8/7_9/7_10 changes, probably: not checked for 7_8).
- Traced (dump2, the streets' layout with the rule off = 094a9c4 and on): near 169th St the bands, crossings'
  outlines, crossings and roads' geometry are IDENTICAL; the roads list differs only by 398780930#0/#1 → 398780930, so
  every later road's index ri shifts by one (994831984: 4302 → 4301; 1317292991's med refers to it). The outputs are the
  same rings rotated.
- Cause (one sentence): streets.py roadway_first unions the roadway pieces a median overlaps in the order an STRtree
  built over the WHOLE map's pieces returns them (road_near: `full.query(g)`; likewise lot_near, the crosswalk gaps), so
  one piece fewer anywhere repacks the tree, the union's ring starts at another vertex, and simplify() may keep another
  point — an ORDER dependence: shape unchanged (≤ 4 cm), bytes changed. The step from "query order" to "ring start" is
  inferred from the code and the outputs (rings rotated, inputs equal), not instrumented. GUESSED in that part.
- Fix, written down not made (it would rotate rings all over the map, every tile's bytes, a full re-drive): union the
  pieces in index order (`sorted(...)` round the three query results in roadway_first) — then a change elsewhere
  shifts indices but not their relative order near a median. Prove by two bakes differing far away: tiles equal.

### 3. Browser on bake10 (node build.mjs; logs /tmp/corner-*.log)
- Whole file (ROUTES=anza-att-inglewood): 246/247. The streets' check passes ("no corner that crosses itself", 1959
  crossings). The one FAIL: "door · esa-el-segundo-2015: the place is built in the dark: page black for 12380 ms"
  (limit < 9000), a wall-clock time read while my two layout dumps (dump2.py) ran on both cores. Re-read on a quiet
  machine (ROUTES=none PART=foot): PASS, black 6191 ms; 112 PASS / 0 FAIL counted when the run was left at 02:43 (it
  was still running; see /tmp/corner-foot.log).
- Routes over the changed tiles 7_9/7_10: 12 (the …-hawthorne ones, att-amie, att-anza-2a/2b/2c). Of tonight's six
  pieces, three carry them. Piece amie-att-hawthorne+att-anza-2c: 65/65. Pieces anza-att-hawthorne+att-anza-2a and
  esa-amie-hawthorne+hueoi-anza-emerald+anza-hueoi were NOT re-driven (each takes about 20 min here, past the 02:50 stop).
  They stand on 094a9c4's runs (65/65, 74/74) because the change is three paved medians whose shape is the same within
  4 cm and route files are byte-identical. Re-drive them first if that argument is not enough.
- Arrivals and the scene stand: route ends equal, esa-el-segundo-2015/streets.js unchanged.
- Left: (1) the 2 pieces above; (2) the order dependence in roadway_first (item 2): sorted() and a full re-drive;
  (3) heights2's list (item 4c, the LOOK, Gardena) and the conductor's GROUND BELOW 0.

## tunnel (round 6, worker `tunnel`, 3/12 09:15 VN; branch ai/w6-heights from 4b7347c)
Brief /home/claude/esa/tunnel-brief.md. Scratch /home/claude/esa/tunnel/ (look.py: the tunnels and what crosses them;
ref.py: the first pass alone; prof.py: profiles below 0; base/cuts/ref/cutsW .pkl = offline solves on decks2's hin.pkl).
THE STANDARD: a depressed roadway — a cut-and-cover tunnel with open-cut approaches (a trough between retaining walls)
and a portal at each mouth. Switch while the stages are not whole: `CUTS=1` (heights_sys.CUTS); default = 4b7347c.

### 1. Heights (offline, srun.py on hin.pkl / hin_wide.pkl) — heights_sys.py behind CUTS=1
- Rule: a way tagged tunnel lies below the ground: free below 0 (to −DEEP 30, never binding), each sample COVERED
  (h ≤ −CLEAR = −6.6: a ceiling a deck's depth thick under the ground; no new number), the cover yielding first
  (W_COVER 100 per m short per m of tunnel: below W_XT per sample, above W_G). Ramps leading into a tunnel may lie
  below 0 within the reach of their steepest grade from a tunnel 6.6 m down (Dijkstra along ramps, not through the
  ground): the open cuts. Nothing else below 0 (audit 'below 0 outside a tunnel and its approaches' 0).
- Nothing is lifted or lowered for a tunnel: TWO PASSES — the first without the tunnels' crossings; the second keeps
  every sample over a tunnel where the first laid it (34 samples), then lays the tunnel under it. Pass 1 vs pass 2:
  0 roads differ > 1 cm (ref.py). (One pass lowered Century Fwy 119723656 by 2.9 m vs today, where it cleared a
  tunnel at 0; vs 'no tunnel crossings' one pass differed ≤ 2.8 cm — the two passes make it exact by construction.)
  For that: a sample given off the ground does not split the graph's parts, and a tie / an overlap whose own sample
  is given is still a row of the part its partner is in.
- Numbers (today → CUTS): crossings over a tunnel by a street on the ground set apart 6 → 0 (34 crossings, all
  kept); over a tunnel at grade (a ramp's foot) 2 → 0; order wrong 0 → 0; clearance short 8 → 6 (the two by the
  tunnels gone); grade over steepest 0 → 0; 15 % 0 → 0; curve 5 → 5; one surface 0 → 0; overlap clearance 24 → 24;
  parts 4, all optimal; solve 14 s (2 passes). Lowest −6.7 m; 9 roads below 0: the 3 tunnels and 6 approaches
  (27335873, 398789128, 759217279, 159557642, 159767535, 159557635), each at 8.0 % (their steepest) in the cut.
- No room (cover short, open to the sky — the sag at 20 m/s between an 8 % approach and the level tunnel needs
  length): 159557622 covered 391 of 422 m (start 7 m short ≤ 0.29 m, end 15 m ≤ 0.62 m); 159557630 84 of 114 m
  (start 6 m ≤ 0.30, end 12 m ≤ 0.37); 159557645 518 of 547 m (start 9 m ≤ 0.27, end 10 m ≤ 0.40). The other 8
  no-room places are today's (Hawthorne's raised street, Atwood Way, the overlaps at the knot, …).
- P1 offline (hin vs hin_wide): x < 4000 0.000 m, < 4800 0.008 m (the narrow input's edge, as today's exactly).

### 2. The bake and the page (behind CUTS=1; scratch bakes wd1–wd5, the last = e1014ed's code + the walk audit)
- world.py: a way below the ground is a structure (`off_`: |h| > HT_UP; cut where it goes below −HT_UP; brought
  towards 0, never past it); world.py's "tunnels laid at the ground's layer" not applied; a tunnel's covered stretch
  (h ≤ −CLEAR + 5 mm) carries bit 24, a point is put where the cover begins or ends — its portal, bit 25 (6 portals,
  1010 m covered). A piece's end below the ground is squared to its joint as above it (the walls of two pieces met
  with a wedge open at the joint: rays saw out through it, bake4). `ground_with_cuts` (after build): the open cuts'
  footprint from the tiles' own `f` (deck + 0.4 m walls, GUESSED thickness); each tile it touches gets `h` = its square
  less the cuts as triangles (constrained Delaunay, dm) — as outlines rounded to dm the long notches were not simple
  and the page's ear cutting laid the ground back over the cut (bake3; the check's rays found it); u, a, o differenced,
  buildings/trees/cars in a cut left out, poles moved out to its edge (1 signal pole, (2290.4, −671.3)).
- tilework.js: below −0.05 m a retaining wall each side up to the ground (0) with a barrier on it (0.86 m, coming down
  to nothing at a quarter metre deep, as a parapet); covered: walls to a ceiling 5.0 m over the road (CLEAR − DEPTH),
  walls and ceiling × 0.45 (DARK, GUESSED: no lamps), no parapet; a portal face from the ceiling to the ground.
- Bake5 audits (index.json cuts): open cut 5937 m², 4 tiles opened; surface left 0 m² · things standing 0 · side
  without a wall 0 m · covered without a ceiling 0 m (1010.8 m covered) · a street broken over a covered tunnel 0 m (6
  ways over one) · places' walking ground over a cut 0. Decks' audits as today's but climb-level-climb 3 (today 1).
  40 offered, 0 held. 18 routes change heights only (lines identical to the mm): /home/claude/esa/tunnel/routes-heights.txt
  — on each the changed stretch's steepest 10 m grade 3.0 % → 8.0 % (the cuts), lowest 0.00 → −6.66 m.
- Feel (the page's drive.js offline, sim/feel.mjs): the 18 routes' slope push, side jerk, straight all unchanged
  (push ≤ 1.31). Time series att-hueoi s 2400–2850 (sim/ts.mjs, ts-hueoi.txt; limits stated before: push < 1.5 m/s²,
  grade < 9.8 %): push ≤ 1.12 (the sags at the portals), grade ≤ 8.03 %, lowest −6.66 m; today 0.77 / 2.2 %.
- Bridges block offline (bridges.mjs on bake5): 14/15. The FAIL: rays (d), 63 of 228096, all at s 2800–2804 where the
  cut ends and the eye is 0.3–0.6 m above the ground: horizontal rays at 45° pass under I-405's side deck 4_-1 piece 0
  (kind 0, both sides joined, no wall: on fill with its underside open below the fascia) and see its fill's east wall at
  (2482, −350) from behind — a fault of the surface world, seen from any car on the ground there too; not the cut's.
- Pictures /home/claude/esa/tunnel/pics (sheet1–3; LOOKED AT): mouths from above (the deck ends where the cover begins,
  nothing over the covered part), La Cienega from above (median, lanes, walks unbroken), a cut from the side, the cab
  every 20 m on att-hueoi 2514–2814: down between walls, the portal, the dark box, out into the light.

### 3. The switch removed — 020e0b0 (the tree's world baked from it)
- heights_sys.py / heights.py / world.py: no CUTS/BELOW; the old 'tunnel on the ground' branch, UNDER_STREET and
  world.py's 'tunnels laid at the ground's layer' gone. The set-apart counts stay as audits that count what would be
  left without room (a street on the ground over a tunnel whose clearance is not kept; a ramp's foot at grade): 0.
  Offline the tree's solve = the CUTS solve (0 roads differ). checks.mjs: the tunnel checks run always.
- NOT merged: origin/ai/w6-order — not DONE on the BOARD at 10:45 (its last commit ead1482 "fault A"). Merge it before
  the next bake that is proven.
- Bake (bakeT.log) = bake5's numbers (commit message). Tiles changed vs 4b7347c: 4 cut tiles (4_-2, 4_-1, 5_-2, 5_-3);
  f/q (heights) in 3_-2, 4_-3, 4_-4, 5_-4, 6_-2, 6_-3; and paved medians / crossing outlines reordered or rotated in
  2_4, 3_1, 4_14, 6_8 (w), 6_-1, 6_0 (o), 6_1 (w), 4_-4 (one w): streets.py roadway_first's order dependence (corner's
  NOTES 2: the road list changes — tunnel ways no longer street ways — so the STRtree packs another way), not heights.
- Stage 4 (browser) started 10:48: long.sh drivers A (whole file att-hueoi, pieces 1, 3, 5, the hotel scene) and B
  (pieces 2, 4, 6, arrivals of the 24 others); logs /home/claude/esa/tunnel/logs; rerun the same command to go on.
- The conductor's question (10:55): the dark irregular band east of La Cienega beside 159557630's east mouth (a-mouth-630-e,
  b-cienega-above) is the map's own: highway=service, access=destination, ways 642335329 (18 nodes) and 642335337 —
  drawn as every service way is (tiles `r`, the lighter asphalt at −0.035). Not a leftover of the streets' layout of
  the tunnel (the cuts' audit: 0 m² of surface over a cut). Beside it the map has barrier=retaining_wall 642335273
  and barrier=wall 642335256 — the real cut's walls, which agree with the rule.
- Stage 4 re-ordered at the conductor's word (10:55): on 020e0b0 only the whole file (att-hueoi) and the hotel scene;
  the pieces and arrivals were marked "NOT RUN: deferred" in their logs (driver B's piece 2 had already started and
  runs to its end). The full re-drive follows the merge of ai/w6-order.

### 4. The browser on d11f205 (the merge with ai/w6-order baked; logs /home/claude/esa/tunnel/logs2; drivers long.sh A/B)
- Whole file (ROUTES=att-hueoi): 252/253. Pieces of cover.py: 78/78 (amie-esa-inglewood, hueoi-att, amie-anza-spencer-earl),
  78/78 (esa-amie-inglewood, att-hueoi, esa-att), 65/65 (anza-att-hawthorne, att-anza-2a), 65/65 (amie-att-hawthorne,
  att-anza-2c), 74/74 (esa-amie-hawthorne, hueoi-anza-emerald, anza-hueoi), 76/76 (hueoi-anza-sau-nha, amie-anza-sau-nha,
  anza-amie). Arrivals of the other 24: 61/61. esa-el-segundo-2015: 54/54. Doors in the whole file: black 5.1 / 2.5 /
  3.3 s (limit 9 s) beside the other driver — passed, so not re-read alone.
- The one FAIL (the new check d, also on 020e0b0's bake): 63 of 228096 rays, all at s 2800–2804 of the 18 routes, where
  the cut ends and the eye is 0.3–0.6 m above the ground: a horizontal ray at 45° goes in under I-405's deck 4_-1 #8 at
  (2429, −403) — where that carriageway and the ramp 4_-1 #4 beside it are on fill and each leaves out its wall on the
  side the other joins (bits 0, 1 both clear there), so the space under them is open between the two — and meets the
  fill wall of 4_-1 #7 at (2482, −350) from behind. A fault of the decks on fill at a gore (the surface world, seen
  from any car on the ground there), not of the cut; the rule it asks for (a side's wall left out only where the other
  deck's own outer side has one) is NOT made: it changes the knot's walls and needs a bake and a re-drive.
- Earlier, on 020e0b0: the whole file 252/253 (the same FAIL), piece esa-amie-inglewood+att-hueoi+esa-att 78/78, scene 54/54.
- Left, most important first: (1) the gore's walls above; (2) the conductor's LOOK of the cuts from the cabin on the
  merged bake; (3) the guesses: wall 0.4 m, darkening × 0.45, the ceiling at CLEAR − DEPTH, the cover's weight; (4) the
  climb-level-climb count 1 → 3 in the decks' audits (the approaches: down, level in the tunnel, up — a cut's profile,
  not looked at one by one); (5) Gardena (needs these heights).

## order (round 6, worker `order`, 3/12 09:25 VN; branch ai/w6-order from origin/ai/w6-heights 31a9788)
Brief /home/claude/esa/order-brief.md. Scratch /home/claude/esa/order/ (dump_world.py / dump_world2.py: fault A
instrumented to the streets' layout, off/on.json and off2/on2.json; isle_check.py, isle_dbg*.py: the room between
roadways whole-map vs window; order_world.py: a scratch bake with GPM= / HTUP= set; tdiff.py tiles, wdiff.py walks'
outlines, rdiff.py route lines; p0c/p0d … the scratch bakes and their logs). Code only on the branch, no bake.

### A. The medians by 169th St that turned with a cut 6 km off — instrumented
- Instrumented at the median (3914.6, 4982.9), GROUND_PIECE_MIN 0 against 20 (dump_world.py: every STRtree query
  near it, every union's inputs and its ring's start, the outlines the layout leaves): the whole map's trees differ
  in size (32454/32452, 33971/33969, 81648/81644) and the ids shift by 1–2, but EVERY query near the median returns
  the same things in the SAME order in both runs, and every union there gets the same inputs in the same order. So
  corner's inferred step ("query order → ring start") is NOT what happened there (refuted, not guessed).
- What happened (dump_world2.py): the two paved medians (kind 6, 19 and 28 points) are rooms between roadways that
  run close — roadway_first's last part, which took ONE union of the whole map's roadway of a layer (33973/33971
  pieces, one polygon of 14367/14350 points with 1480 holes: the far way is in it) and closed it with
  buffer(r).buffer(−r). Next to the median, with every input piece equal, that room came out with 50 points against
  47: its outline then left `p − things` with the same points started at another vertex (start (3914.842, 4985.118)
  vs (3914.755, 4985.172)), and simplify kept the same set rotated (or, for the third, another point: 4 cm).
  Mechanism inside GEOS (why a far change moves points of a whole-map buffer: noding/precision of one huge overlay)
  is GUESSED; that the whole-map union/buffer is the step is measured.
- Rule (streets.py, head of the block above polys_of; world.py uses it): wherever the streets' code merges, unions or
  walks what a spatial query returns, it does so in the order of the things themselves (by_thing: their box, then
  their WKB — never a tree over the whole map nor a list position); an outline is made canonical (canon =
  shapely.normalize: where its ring starts) before it is simplified; and the room between roadways is worked out
  window by window (ISLE_CELL 500 m squares, the roadway's pieces within ISLE_MARGIN 200 m), a room laid by the
  window whose square holds its own representative point, one that the window's edge cuts looked at again in a
  window grown round it (audit 'islands between roadways too long for their window (left out)' = 0).
- Every order-dependent place, what it feeds, done:
  | where | query / order | feeds | |
  |---|---|---|---|
  | streets.py medians opened where another roadway crosses (xtree) | set of owners, any() | a bool | order-free |
  | streets.py crosswalk across a median (xtr) | walked in query order; `open` lists grow in the loop | openings, paved gaps (tiles 'o') | FIXED by_thing |
  | streets.py lots by a parking aisle (ltree) | union | an area test | FIXED by_thing |
  | streets.py edges_meet: yellow lines near (tree over all yellow lines) | order of `near` → groups, and which near edge sets the point last | painted lines (tiles 'm') | FIXED by_thing |
  | streets.py yellow_crossings | pairs (a < b) | audit counts, WHERE order | order-free counts; left |
  | streets.py on_bed (btree), m² bed in lots, blocked crosswalks (rtree), ramp_foot (tree) | unions | areas vs thresholds / audit | float-only (≤1e-9 m²); left |
  | streets.py roadway_first on()/over() (tight) | union | areas vs 0.002 m² | float-only; left |
  | streets.py roadway_first road_near (full), lot_near (ltr), crosswalk gaps (gtr ×2) | unions | the medians' and corners' outlines (tiles 'w', 'o') | FIXED by_thing |
  | streets.py out(): the outline's ring start before simplify(0.01) / (0.02) | where an overlay left it | tiles 'w', 'o' | FIXED canon |
  | streets.py islands: things near (ttree) | union | outlines | FIXED by_thing |
  | streets.py islands: ONE union + buffer of the whole map's roadway | whole map | the rooms' outlines | FIXED: windows (the measured cause) |
  | world.py paving taken back from under a raised deck (rtree) | union | tiles 'o' | FIXED by_thing |
  | world.py walks beside a deck on fill (ftree, fill_near) + their outlines | union; ring start | tiles 'w' | FIXED by_thing + canon |
  | world.py ftree/gtree/ttree/wtree len(query) (bridges, piers, walls) | count only | bools | order-free |
  | world.py kerb_spot `set(q['nd']) & nodes` | set iteration | all() | order-free |
- Proof (stated before): p0c (code 01466ee, GROUND_PIECE_MIN 20) against p1b (same code, 0): the TILES ARE
  BYTE-IDENTICAL, all 178 (before the fix the same pair differed in 7_9 and 7_10: corner's bake10 vs 094a9c4).
  routes.json, places.json and every route file identical. index.json differs only in counts of that one crossing
  (roads 3865/3866: the way cut in two; corners 4981/4982; corners cut where they lay on a roadway 275/276; the
  corner crossing itself 0/1 — 8bd0122's fault; medians cut 452/453; m² found on a roadway; the decks' counts
  there). Why no tile differs although the way changes: the crossing at (3927, −1239) lies in tile 7_-3, which this
  bake does not build (no route within 1 km, not round home: `ls p0c/tiles` has 6_-3 and 7_-2, not 7_-3), and a
  thing goes to the tile of its own middle — so the tiles that hold that way's crossing are none.
- Against the tree's world (bake10's tiles, 8bd0122 code): 143 of 178 tiles differ in bytes — 'w' in all 143, 'o'
  in 15: rings started where their own coordinates say. Shapes (wdiff.py, outlines matched within 0.3 m and 5 %):
  2226 → 2219 outlines; changed — the rooms between roadways computed from the roadway near them instead of from
  the whole map's (whose points there were not the exact ones: isle_check.py, e.g. (3967, −888) 51 points whole vs
  53 near): 7 islands reshaped (−1.7 … +3.3 m²: (3368.5, 5829.2) 6.41+0.21 → 7.36, (3109.9, 4422.2) 30.81 → 29.09,
  (3753.5, 5536.6), (2484.2, −779.7), (2459.0, −747.7), (4627.8, 5429.2), (1615.2, 8192.6) 9.8 → 13.1), and 7
  gone: (2382.3, −411.1) a planted island 94 m² with its bed (its room 98.85 m² against 98.92 before: it now fails
  the room's shape test — ≥ 15 m long, ≤ 6.5 m wide, ≥ 0.6 of its rectangle — by a hair), (1207.8, 723.2) 1.5,
  (3967.1, −888.4) 17.4, (1374.1, 2322.4) 7.2, (1379.7, 2323.9) 2.2, (1189.2, 2324.1) 7.8 m² paved; one walk crumb
  0.19 m² at (3913.2, 4690.7) moved 1 cm. Audit 'islands between roadways that run close' 349 → 345, m² 17742 →
  17617. Each was a room at a threshold of the rule; which side it falls is now a matter of the roadway near it.
  LOOK wanted (not asked yet): (2382, −411) — is there a planted island there between two roadways?
- places/esa-el-segundo-2015/streets.js: every bake of this code rewrites it (ring starts); restored after each
  scratch bake; the conductor's bake will change it (bytes; same shapes).

### B. A way cut by its height was two legs to the route builder — the plan made of the map's way
- Cause in the code (world.py route(), "consecutive pieces of one street read as one leg"): pieces were joined into
  one leg only when they carried the same NAME (and ran on within 25°); links have none, so a ramp cut by
  split_by_height ('<id>#0', '#1') was two legs, the line blended between them at the cut. And even a named leg kept
  its pieces as separate segs for the lane plan: each resampled at 2 m from its own start, its lane change placed by
  its own length (d0/d1), lane_plan per piece — so the cut moved a line wherever it fell.
- Rule: pieces cut off one way of the map are one way to whatever makes the lane plan and the routes' lines —
  merged into one leg by the way's id (way_of: the id before '#' or '~'), named or not; and for the lane plan
  (whole_ways) consecutive pieces of a cut BY HEIGHT are joined back into the map's way: its points without the
  node the cut put in ('<id>@<k>', on the way's own line), the first piece's record (same tags), every piece's islands
  ('recs'); heights still read of the pieces. A cut where a known width begins (cut_ways '~', at a map node) is a
  change of the street's plan: its pieces stay segs with their own widths (first tried joined: Spencer St lines
  moved 0.15 m — wrong, undone in fc861d7). The bake's log names, per route, the ways it planned whole.
- Proof as stated: HT_UP — the height cut's threshold (world.py HT_UP 0.15; not "2.0"): p3 HT_UP 0.10 against p0d
  0.15 (same code 84e5497; roads 3863 vs 3865 pieces, structure 64377 vs 64291 m: ways cut in other places): the
  40 routes' pts IDENTICAL to the millimetre; offered 40, held 0; routes' audit all 0 (leaves pavement > 1 m 0,
  slope push > 1.8 m/s² 0, parapet 0, no deck 0, kerb 0). HT_UP 0.5 (p2b): 3898 pieces; held 28 — the slope push
  2.8–3.2 m/s² of the 0.5 m step each piece off the ground fades in over GROUND_FADE (heights, not plan) — and the
  12 offered identical. BUT: at 0.15 and 0.10 no route crosses a way cut by height at all (the log line is absent in
  p0d and p3), so this proof cannot fail here; it holds by construction, it does not test the rule.
- Harsher scratch test (order_world.py TESTCUT=1, p5): every way on the ground ≥ 60 m cut at 0.37 of its length as
  split_by_height cuts (2138 ways; heights unchanged): 39 routes plan cut ways whole (2–36 each); offered 40, held
  0, audit 0. Lines: 10 identical, 30 move at FOUR places only (rdiff2.py): Inglewood Ave (3116, 5450) ≤ 0.196 m over
  ~410 m; (3108, 5490) ≤ 0.015 m over ~100 m; Hawthorne Blvd (3797–3815, 7813–7976) ≤ 0.04–0.2 m; and 3.25 m at
  (3815.6, 7894.9) on anza-att-hawthorne / anza-esa-hawthorne (a lane chosen otherwise, s 1486–2058). GUESSED cause,
  not measured: what the streets' layout makes of a way's END — its lane profile per piece (turn pockets within 45 m
  of an end where the street goes on as another way, streets.py ~1169; islands per piece) — which the lane plan reads
  of the first piece's record. A cut by height falls where a street becomes a structure, which the streets do not lay
  out as a street; a mid-block cut on the ground (only this test makes them) is a different thing. NOT fixed: left.
- Against the tree's present routes (bake10, 8bd0122): p0c/p0d's 40 route files are byte-identical — NO route moves.
  The ten at Inglewood (heights2 4c, 1.11 m) moved between two SOLVERS of heights; with today's heights that ramp is
  no longer cut by its height (no route plans a cut way whole in p0d), so nothing moves now.

### State (stop)
- Branch ai/w6-order (from 31a9788), code + NOTES only; the scratch bakes p0c/p0d (= code), p1b, p3, p5 in
  /home/claude/esa/order. p0c and p0d are byte-identical (tiles, routes, index): the bake is repeatable.
- Left, most important first: (1) the conductor's bake will change 143 tiles' bytes (rings started canonically) and
  the shapes listed under A (7 islands gone, 7 reshaped: LOOK at (2382, −411) first); every route file stays as it
  is; (2) B's harsher test: a mid-block cut still moves lines at four places (guessed: the streets' lane profile at
  a way's end) — only if cuts on the ground ever come; (3) the float-only order dependences listed (areas against
  thresholds) left as they are.

## walls (round 6, worker `walls`, 3/12 12:30 VN; branch ai/w6-heights from 511cd91)
Brief /home/claude/esa/walls-brief.md. Scratch /home/claude/esa/walls/ (openfill.py / openfill2.py: the open sides
counted from a world's tiles, independently of the bake; ends.py: open piece ends; near.py: a tile's deck points near a
place; prof3.py–prof5.py, profiles2.txt: the climb-level-climb chains on tunnel/cuts.pkl; ray.mjs: the first face a
ray meets; pics.json, pics-before (511cd91's world, built in walls/before), pics-after (67bc97b), pics-after3 (b805320);
bake1–3.log; logs (on 67bc97b), logs3 (on b805320); chain3.sh = the proof driver, rerun the same two lines in
chain3A.log/chain3B.log's place to go on).

### 1. The kind, counted before any change (511cd91's tiles, openfill.py)
- A deck on fill leaves out its parapet — and so its wall — on a side another deck joins (structure(): the two are one
  pavement). Right only where its edge lies in the other's fill; where they part (a gore) or one reaches past the other
  the edge is the outside of both fills and nothing closed it. Over the map: 2806.7 m open in 202 places (the gore at
  (2429, −403): 4_-1 #4 R from pt 17 and #8 R, 26 m; I-405 by (2456, −1900) — the median slot between the carriageways,
  4_-4 #0/#10 L; the ramps' gores along I-405 and I-105). Tunnel's proposal (left out only where the other deck's OWN
  outer side has a wall) is not enough: at a gore neither has, and a deck reaching 0.1 m past another (4_-4 #0 by #10)
  needs the wall on the outer edge only. The rule is about where the EDGE lies, below.

### 2. The rule (world.py walls_closing_fill; tilework.js) — commits 67bc97b, b805320
- On the pieces as the page draws them (after merge_pieces): a side segment off the ground, not a bridge's span, with
  no parapet, gets a wall closing its fill (bits 26 left / 27 right of its first point) wherever its edge, FILL_SEAM
  0.2 m outside, is not in another deck on fill at its height (−0.15 … +1.6 m; a bridge's span is no fill). So no wall
  inside a fill two decks share; feet on paving: no wall (walls_as_drawn tests these too), fascia + the fill's underside.
- structure() puts a point where an edge goes into or out of another's fill (fill_beside, the map's lines and deck()
  widths): 229, never in a way's end segment or one at a tile's edge (bake1 without that: 97 deck ends not squared, 13
  routes held for a wheel in the wedge at I-405's joints by (3744, 4058)).
- WALL_UP 0.005 (b805320): the wall wherever the deck is above the ground, not from 0.25 m (the parapet's start): on
  67bc97b the ray check was 63 → 9 rays, all through the 0.13–0.25 m under the low end of 4_-1 #1 at (2393, −424).
- Audits (bake3, index.json `fill_open`, `fill_through`): open at its side 0 m, 0 places (expected 0, stated before);
  walls closing fill 3117 m, of them 189 m within another's fill where two edges cross (≤ ~1 m each); sides closed by
  the underside (foot on paving) 692 m; walls over a lower deck 50 half metres — all at decks already in the decks'
  audits as lying over one another / clearance short (Hawthorne knot 7_-3 (3912, −1233…−1217), (2155, 2524),
  (3965, 4188), (2533, −405)): the step face between two decks 0.15–1.6 m apart. Walks over a deck edge 0; points where a
  wall would stand on paving 1564 → 1667 (the low ends now tested); not squared 2 (as before). openfill2.py at 0.3 m:
  16.9 m in 20 places, each a seam 0.2–0.3 m wide whose far deck's own wall closes it.
- Bake3: 40 offered, 0 held, route files and routes.json byte-identical; cuts' audits all 0. Tiles changed vs 511cd91:
  29 (-1_-3 -2_-2 0_-2 1_-2 3_-2 4_-1 4_-2 4_-3 4_-4 4_0 4_1 4_2 4_3 4_4 4_5 5_-1 5_-2 5_-3 5_6 6_-3 6_6 6_7 7_7 7_8
  8_8 8_9 9_10 9_11 9_9).

### 3. "Ramps that climb, level off and climb again" (decks.py ramp_profiles)
- History: 1 at a92a50f (759217280 at 5.2 m, tied to 13266310 at the split); 2 at 094a9c4 — Atwood Way's entry
  181892526 at (907, −668), from the yield order, not the tunnels; 3 at 020e0b0: 159767536 at (2388, −507).
- 159767536: a chain of 17 links, 2.6 km between two fixed points (6.6 m at (3185, −1061), 0 m at (2026, 728)) through
  the tunnel 159557645: 6.6 → 1.5 level → 0.3 → down 8 % → −6.67 m covered 500 m → up 8 % → 0.3 level → up 2.8 % → 6.6
  → down to 0. The low counted was the climb OUT of the cut (8 % up on a stretch falling overall): a cut's profile.
  True statement: a tunnel's covered stretch is held at its cover — a fixed point, as a node it shares. With it: that
  entry gone; the two sides judged on their own show (3019, −1012) at 1.5 m and (2391, −333) at 0.3 m, each where the
  chain is one surface with another link (759220274; 770931033/770931034) at a split — the same kind as the two kept.
  Bake: 4 (offline on cuts.pkl 5: (2514, −1064) by 159604007, not in the bake's heights).

### 4. Pictures (LOOKED AT)
- pics-before: from the eye of att-hueoi at s 2802 along the ray (45°): a gap between the fill walls, trees seen
  through it, the far wall's top from behind; oblique: the west wall stops and the gore stands open. pics-after(3): the
  wall runs on unbroken; from above the decks unchanged. A parapet does not run along the new walls (the edge of the
  union of two decks at a gore has none: not this fault, left).

### 5. The browser (logs /home/claude/esa/walls/logs3) — STATE at 14:55: DONE
- Whole file (ROUTES=att-hueoi) on b805320's build: 252/253 — the ray check (d) PASS (228096 rays); the one FAIL "no
  face of the streets is inside out" 8 wrong: walls on segments rising out of a cut, one end below the base (bow-tie).
  Fixed in the page (e34e4b6: a wall's foot no lower than its top; scratch inside.mjs 8 → 0). Whole file again on
  e34e4b6's page (built in /home/claude/esa/walls/fixed, the same code and world): 253/253.
- Pieces (PART=routes) — all six pass a changed tile, so none stands on this morning's runs; on b805320's build:
  esa-amie-inglewood+att-hueoi+esa-att 78/78, hueoi-anza-sau-nha+amie-anza-sau-nha+anza-amie 76/76,
  esa-amie-hawthorne+hueoi-anza-emerald+anza-hueoi 74/74, amie-esa-inglewood+hueoi-att+amie-anza-spencer-earl 78/78,
  amie-att-hawthorne+att-anza-2c 65/65, anza-att-hawthorne+att-anza-2a 65/65. e34e4b6 changes only the drawing of
  those 8 wall faces at the cuts' mouths (no route's checks in PART=routes look at them).
- Not re-run: arrivals of the other 24 and the hotel scene: route files, routes.json and esa-el-segundo-2015 unchanged
  since 511cd91 (61/61, 54/54 this morning).
- Left, most important first: (1) a gore's outer edge where the new wall stands has no parapet (the deck's edge drop
  with no rail, e.g. (2428, −400)) — a fault of parapets, not looked into; (2) open piece ends on fill not at the map's
  edge (ends.py: 30 ends, most at the data's edge z −2002 / x 5000, a few partly open at oblique joints) — a kind of its
  own, not counted in the bake; (3) the 50 half metres of wall over a lower deck are the decks' audits' places
  (lying over one another / clearance short); (4) GUESSED: FILL_SEAM 0.2 m, WALL_UP 0.005 m.

## gardena (round 6, worker `gardena`, 3/12 12:30 VN; branch ai/w6-gardena from origin/ai/w6-heights 511cd91)
Brief /home/claude/esa/gardena-brief.md. Scratch /home/claude/esa/gardena/ (osm/: the 48 blocks + b5_3…b8_3; w1, w2:
bakes of this tree with Gardena at level 1; base/ + b0: the same code with the atlas of 511cd91 (Gardena level 0), the
baseline; tools/gdbg.py: a held route's line and legs; sim/: feel.mjs with this tree's drive.js).
- c088ed4 THE LINE: atlas `gardena-2112` level 0 → 1, its `note` dropped, `guess` kept. blocks.txt NOT changed: the
  `# for gardena-2112` after b5_3…b8_3 is what builds them (world.py main(): a block beyond the box, x > 5000, is built
  only when tagged for a place at level ≥ 1; an untagged one — b5_6 — is not built), and fetch.py already fetches them
  (it reads the line before `#`). Dropping the tag would leave the place on no ground.
- w1 (511cd91 code + the line, 52 blocks): kerb spot on West 157th Street, car [7815.23, 3757.37, 90.9°], he
  [7809.2, 3759.54, 70.3°]; 12 new routes made, 10 offered, 2 held ("the line leaves the pavement": gardena-2112-esa
  1.37 m at 9052 m, gardena-2112-anza-spencer-earl 2.71 m at 8409 m). Against the tree's world: all 40 old route LINES
  equal, but every route file differs in `ctl`'s junction numbers; 122 old tiles differ only in `s` (the signal
  poles' junction number), 9_7 (the old east edge in Gardena's row) in everything; 21 tiles new.
- CAUSE (a fault of kind): a crossing's signal number was its index in the bake's list of crossings (streets.py
  `ctl = len(junctions)`), so ground added anywhere renumbers every crossing after it — and the page times a light by
  that number (tiles.js signalState: phase = junction · 17.3 s): adding Gardena re-timed every light of the region.
  RULE (streets.py, world.py): the number written out (`sig`) is taken from the crossing's own map nodes (md5 of the
  least node id, mod 100000); `ctl` stays this file's bookkeeping. Proof: b0 (baseline) vs w2 (Gardena) — running.
- (12:55) b0 (baseline: this code, the atlas of 511cd91, the 52 files) against the tree's committed world: 40 routes
  differ only in `ctl` (the numbers), 123 tiles only in `s`; 9_7 (x 4500–5000, the box's east edge) in c k m o p s y,
  by decimetres and by the trees/palms/cars laid along streets: World reads all 52 files, so a street crossing x 5000
  now runs on past the edge (its clipped line and what is laid from its start move) — even with Gardena at level 0.
- HELD, by kind (dbg1/dbg2.json from tools/gdbg2.py; pictures pics/held-esa.png, pics/held-spencer.png):
  (1) gardena-2112-esa, 1.37 m at 9052 m (2420.3, 718.6): the I-405 N exit 398725393 (3 lanes, hw 5.89) turns LEFT
  across West El Segundo Blvd's middle by the crossover 383087647 (2 lanes, hw 4.06, ~6 m east of the car's left
  lane); the car turns from its left lane and passes 2.1 m outside the crossover and 0.97 m outside the north roadway.
  The lane plan's kind (which lanes of a wider ramp go on into a narrower crossover) — deeper; left, written down.
  (2) gardena-2112-anza-spencer-earl, 2.71 m at 8409 m (3516.2, 8204.2): Del Amo Blvd westbound (two-way 1040461230)
  splits mid-block at x 3538 into one-way roadways (1529205018 north, 1529205017 south); the link 1529205019 to Earl
  St leaves 1529205018 on its LEFT at x 3488; the line swings 4 m north of 1529205018's centre (an S into its right
  lane, then back left to the link). The kind the brief names: the lane plan where a way is split mid-block. Left.
- PROOF (w2 = this tree, 81bded3, Gardena level 1, the 52 files; against b0, the same with Gardena at level 0):
  (a) the 40 old route files BYTE-IDENTICAL; routes.json: the same 40 + 10 new. (b) 177 of the 178 old tiles
  byte-identical; 9_7 differs in `p` (trees and parked cars along West 157th St at z ≈ 3770–3830, x 4840–5000: the
  street now runs on east of x 5000 into built ground, and what is laid along a street is laid from its own start)
  and `k` (one kerb strip's end at the tile's east edge, 1 cm). 21 tiles new: 10_6…17_7 (Gardena's ground and the way
  to it, x 5000–9000) and 1_2, 1_3, 7_-3, 9_5, 9_20 (within 1 km of a new route: the rule that keeps tiles near routes).
  streets.js as b0's. (c) places.json: gardena-2112 `le-duong` on West 157th Street, car [7815.23, 3757.37, 90.9°, 0],
  he [7809.2, 3759.54, 70.3°], walk 30 × 1.7 m, clear 5.71 m; 12 routes by rule (to/from esa, att, amie, anza ×3
  spots one way, hueoi). (d) audit: 10 offered, 2 held (above).
- OVER THE CHECKS' LIMITS (feel.mjs; limits from checks.mjs: wheel < 420°/s, side jerk < 3.0 m/s³, swings < 12/min,
  over < 0.6, lean < 2.4), by kind; pictures pics/over-*.png:
  (1) anza-gardena-2112, wheel 537°/s at 1313 m, 10 km/h, (3803, 8212): the line ties a KNOT at Del Amo Blvd ×
  Hawthorne Blvd — a left turn from Del Amo eastbound onto Hawthorne's northbound roadway (two one-way roadways
  3803/3822 apart, Del Amo itself split into one-ways east of it): turns left–right–left within 100 m and loops. The
  route builder's legs across a divided crossing — deeper; written down, not patched (the audit does not see it: the
  line stays on pavement). The browser's "the wheel is turned, not sawn at" will fail it.
  (2) att-gardena-2112, side jerk 3.64 at 2766 m, 36 km/h (2427.7, −459.2): the S where the 1-lane on-ramp 398789094
  joins 769195624 (to I-405 S); 5 m sideways in ~40 m. (3) gardena-2112-amie, side jerk 3.99 at 7559 m, 55 km/h
  (4589.1, 8157.1): a lane change on Madrona Ave 40 m after Del Amo Blvd. Both: where the lane plan puts an S — the
  lane plan's kind; left.
- feel on w2 (the numbers with the new signal timing; feel-w2.txt): over a limit — anza-gardena-2112 wheel 538°/s
  (the knot); att-gardena-2112 side jerk 3.65; gardena-2112-amie 3.79 at 4651 m, 54 km/h (4674.5, 5284.5): Prairie
  Ave southbound, the line passes from way 308486759 to 398244673 on the curve by I-405 (the S where a divided road's
  ways are joined); esa-gardena-2112 3.15 at 8432 m and hueoi-gardena-2112 3.11 at 2316 m, both at (4740, 3930):
  Manhattan Beach Blvd eastbound across Prairie Ave, where its divided roadways (776424421/776424422) become the one
  way 398233277 — the line steps 3–4 m north through the crossing at 64 km/h. (On w1, with the old timing, the last
  two were 1.66 and 1.66: side jerk depends on the speed there, which depends on the lights.) Within the limits:
  amie-gardena-2112, gardena-2112-anza-emerald, gardena-2112-anza-sau-nha, gardena-2112-att, gardena-2112-hueoi.
  All five kinds are the lane plan's (an S where a road divides or rejoins, or ways are joined on a curve) and the
  knot across a divided crossing: deeper, left, numbers here.
- BROWSER (tree's world = w2 copied in — the same bake, byte for byte; build 13:28): PART=places 37/37 PASS
  (gardena: walk under his feet, the car 0.465 m from the kerb, the walk on 38.8/14.3 m past its ends, never shut in,
  8 ways). ROUTES=esa-gardena-2112,gardena-2112-hueoi PART=routes 55/57: FAIL esa-gardena-2112 "the wheel is turned,
  not sawn at" (side jerk 3.15 at 8432 m, the Manhattan Beach/Prairie step above); FAIL esa-gardena-2112 "the wheels
  keep off the kerbs and the islands" 7628 m (back wheel 0.8): 0.12 m on concrete at (3942.7, 3945.2), Hawthorne
  Blvd northbound 35 m after the I-405 exit joins it — Lawndale's lots in Hawthorne's middle (the kind the brief names
  as deeper; seen by `places` on 2/12 too). gardena-2112-hueoi: all PASS.
- SEEN: sheet/gardena-h80, -h250, -h30 (from above: W 157th St east of the curving street at x ≈ 7790, the kerb spot
  20 m east of that corner, light paved frontage south of the walk); shots/g1 (at Gardena 6/2022, Quanh đây: "2112 W
  157th St · đang ở đây · nhà · sơ bộ", Phở Huế Ơi and Khu AT&T with Lái tới), g2 (standing on the walk 6 m behind
  the car at the kerb, looking along W 157th St east), g3 (at Phở Huế Ơi 6/2022: "2112 W 157th St · nhà · sơ bộ ·
  4,8 km" with Lái tới and Tới ngay).

## feel (round 6, worker `feel`, 3/12 14:05 VN; branch ai/w6-gardena from 747c26b)
Brief /home/claude/esa/feel-brief.md. Scratch /home/claude/esa/feel/ (w1, w2: bakes with Gardena; d11/: route files of
d11f205, what the browser drove this morning; scan*.mjs, proof.py, atl.mjs).
- CAUSE: the routes' audit measured the line (pavement, parapets, decks, wheels) and estimated one motion (the slope's
  push, an upper bound with its own gate 1.8), but not what the checks measure of a DRIVEN route. Five of Gardena's
  ten offered routes were over the checks' own limits and offered.
- RULE: `tools/route-feel.mjs` drives a route by itself with the page's own driving (`engine/world/drive.js`, imported
  as is; the signals moved to `engine/world/signals.js`, pure — tiles.js re-exports them, so drive.js runs off the
  page) from clock 0, 0.05 s a step as the checks step it, and measures what the routes' checks measure (speed over the
  street's, lean, the straights, swings, wheel rate, side jerk, pedals, stops, red lights, lane, the garage's slope,
  the freeways' slope). The limits: `tools/route-feel.json`, the ONE place — checks.mjs reads it (every literal of
  those checks replaced by it; the side jerk's 8 m/s passed into the page), and the tool's `faults()` reads it.
  world.py `feel()` writes the built routes to a temp file and runs `node tools/route-feel.mjs <file>` once (52 routes,
  20 s); no node or a failing tool: SystemExit, the bake stops. A route over a limit is held, the tool's words its
  reason (the measure, the limit, where). `index.json` `feel`: each built route's measures. The bake's own estimate
  of the slope's push is gone (the same kind, now measured with the checks' 1.5).
- A FAULT OF THE CHECKS found on the way: the garage's slope was taken by the id (`/^[a-z]+-att(-|$)/`: a route TO the
  garage); `gardena-2112-att` does not match (digits), so its whole street drive before the gate was counted as the
  garage (2.42° > 2.2: a street's slope). Now by where the gate lies (past half the route: arriving), in the checks and
  the tool alike; for the 17 other garage routes the two rules agree (checked on the tree's world).
- THE TOOL AGAINST THE BROWSER (logs2, d11f205's route files; drive.js and checks.mjs unchanged since):
  esa-att (first of its run, clock ≈ 0): browser 348 s, 40 swings in 315 s = 7.6/min, wheel 334°/s, side jerk 0.23 at
  1023 m 48 km/h, 1008 m straight, wheel 1.3°, body 0.02°, nose 0.27°/s, 0.05 m/s², over 0.03, lean 1.93 — tool, clock
  0: the same in every printed digit (348.9 s). att-hueoi (second of its run: clock = esa-att's 348.9 s + the 200 steps
  after arriving = 358.9): browser 652 s, 78 in 565 s 8.3/min, 304°/s, 1.26 at 2818 m 65 km/h, 855 m, 0.8°, 0.37°/s,
  0.11, over 0.10, lean 1.91, 15.1 m up, 4.59°, push 1.29 at 1515 m 104 km/h — tool at 358.9: 652.2 s and the same
  digits (4.58° vs 4.59°: the tool rounds to 3 places before the degrees); at clock 0 only the arrival time changes
  (627.1 s). anza-hueoi (first of its run): every measure the same (64 in 514 s 7.5, 321°/s, 1.68 at 1779 m 35 km/h,
  1123 m, 0.9°, 0.03°, 0.27, 0.08, over 0.04, lean 1.93, 23 pedals, 3.4) but the time, 626 s vs 627.1 s at clock 0: the
  page's clock had run ≈ 1 s before the route began (a start clock of 0.6–1.6 s gives 626); the motion measures do not
  move. Why they agree: the same code (drive.js imported, not copied), the same step, the same start; what differs is
  the page's clock before the first route and the 1e-6 s steps the checks take to measure a frame's cost (no visible
  effect). Over 16 start clocks (0, 4, … 60 s) the side jerk of the 50 routes moves by ≤ 0.14 m/s³ and the wheel rate by
  ≤ 2°/s; but att-esa runs a red at 1694 m from 8 of those 16 start clocks (from 0 it does not, nor in the browser) — a
  fault of the drive's yellow rule at some phases, NOT made a gate here (left, below).
- PROOF (w1, w2: this code, 969fee2, Gardena at level 1, the 52 files; logs w1.log, w2.log; proof.py → proof-w1.txt):
  (a) all 40 old routes offered (45 offered); the 45 offered route files byte-identical to the tree's world before.
  (b) held 7 of the 12 new: the 2 held before (gardena-2112-esa: the line leaves the pavement by 1.37 m at 9052 m;
  gardena-2112-anza-spencer-earl: 2.71 m at 8409 m) and the five over a limit, each with its measure —
  att-gardena-2112 side jerk 3.65 m/s³ at 2766 m 36 km/h; gardena-2112-amie 3.79 at 4651 m 54 km/h; esa-gardena-2112
  3.15 at 8432 m 64 km/h; hueoi-gardena-2112 3.11 at 2316 m 64 km/h; anza-gardena-2112 wheel 538°/s at 1313 m 10 km/h.
  Offered of the new: amie-gardena-2112, gardena-2112-att, gardena-2112-anza-sau-nha, gardena-2112-anza-emerald,
  gardena-2112-hueoi. index.json routes' audit: 2 off the pavement, 5 over a limit of the checks, 0 others.
  (c) every offered route within the limits (atl.mjs, the new check's logic on w1: 45 measured, 0 over, 0 held
  without why). Extremes of the 45: side jerk 2.33 (att-anza-1c; < 3.0), wheel 361°/s (gardena-2112-att; < 420),
  swings 9.1/min (hueoi-att; < 12), over 0.10 m/s (att-amie-inglewood; < 0.6), lean 1.96 (gardena-2112-anza-sau-nha;
  < 2.4), wheel on a straight 1.83° (hueoi-anza-emerald; < 2), body 0.04° (< 0.05), sideways on a straight 0.115
  (att-hueoi; < 0.12), nose 0.39°/s (< 0.5), straight ≥ 712 m (> 400), push of the foot 3.4 (< 4.5), slope push 1.32
  (anza-att-inglewood; < 1.5), garage 1.66° / 1.20°/s (< 2.2 / 2.5), off the lane 0, red 0, stop signs all full.
  (d) w1 and w2: index.json and routes.json byte-identical — the whole output folders identical (diff -rq: 0).
  streets.js: the bake wrote one that differs from the tree's (char 15590); the tree's copy put back, uncommitted.
- The tree's world = w2 now (uncommitted; the five route files no longer offered moved to /home/claude/esa/feel/stale);
  built (dist) after.
- The table (each offered route by the bake's measure; – : not over the freeways / no garage):
  | route | side jerk m/s³ (<3.0) | wheel °/s (<420) | swings/min (<12) | over m/s (<0.6) | lean m/s² (<2.4) | wheel on straight ° (<2) | foot's jerk (<4.5) | slope push (<1.5) | garage ° (<2.2) |
  |---|---|---|---|---|---|---|---|---|---|
  | esa-att | 0.36 | 334.88 | 7.72 | 0.02 | 1.92 | 1.29 | 3.40 | – | 1.66 |
  | att-esa | 0.39 | 357.96 | 8.00 | 0.03 | 1.94 | 1.43 | 3.40 | – | 1.66 |
  | att-anza-1a | 2.23 | 304.08 | 8.49 | 0.09 | 1.93 | 0.82 | 3.40 | 1.30 | 1.66 |
  | att-anza-1b | 2.29 | 304.07 | 8.76 | 0.10 | 1.93 | 1.71 | 3.40 | 1.30 | 1.66 |
  | att-anza-1c | 2.33 | 300.50 | 8.53 | 0.09 | 1.93 | 1.76 | 3.40 | 1.30 | 1.66 |
  | att-anza-2a | 1.53 | 331.91 | 6.24 | 0.09 | 1.93 | 0.82 | 3.40 | 1.30 | 1.66 |
  | att-anza-2b | 1.53 | 304.72 | 6.67 | 0.08 | 1.93 | 0.82 | 3.40 | 1.30 | 1.66 |
  | att-anza-2c | 1.52 | 304.05 | 6.66 | 0.09 | 1.93 | 0.84 | 3.40 | 1.30 | 1.66 |
  | att-amie | 1.53 | 307.70 | 6.44 | 0.10 | 1.93 | 1.47 | 3.40 | 1.30 | 1.66 |
  | att-hueoi | 1.26 | 303.95 | 8.60 | 0.08 | 1.93 | 0.82 | 3.40 | 1.30 | 1.66 |
  | anza-hueoi | 1.71 | 320.59 | 7.03 | 0.04 | 1.93 | 0.84 | 3.40 | – | – |
  | anza-att-inglewood | 2.01 | 331.86 | 7.82 | 0.04 | 1.95 | 0.81 | 3.40 | 1.32 | 1.66 |
  | anza-att-hawthorne | 1.83 | 325.24 | 6.76 | 0.04 | 1.95 | 1.53 | 3.40 | 1.19 | 1.66 |
  | hueoi-anza-sau-nha | 2.21 | 315.23 | 8.12 | 0.01 | 1.91 | 0.58 | 3.40 | – | – |
  | hueoi-anza-spencer-earl | 2.21 | 286.31 | 8.59 | 0.01 | 1.91 | 1.76 | 3.40 | – | – |
  | hueoi-anza-emerald | 2.20 | 286.30 | 8.19 | 0.01 | 1.91 | 1.83 | 3.40 | – | – |
  | hueoi-att | 2.01 | 335.60 | 9.05 | 0.03 | 1.94 | 0.69 | 3.40 | 1.13 | 1.66 |
  | amie-att-inglewood | 2.02 | 324.78 | 7.50 | 0.03 | 1.94 | 1.17 | 3.40 | 1.15 | 1.66 |
  | amie-att-hawthorne | 1.84 | 319.56 | 7.12 | 0.02 | 1.93 | 0.84 | 3.40 | 1.13 | 1.66 |
  | att-amie-inglewood | 2.26 | 321.58 | 7.69 | 0.10 | 1.93 | 1.41 | 3.40 | 1.30 | 1.66 |
  | esa-anza-inglewood-sau-nha | 2.24 | 318.51 | 8.57 | 0.08 | 1.93 | 1.23 | 3.40 | 1.26 | – |
  | esa-anza-inglewood-spencer-earl | 2.23 | 281.34 | 8.84 | 0.09 | 1.93 | 1.76 | 3.40 | 1.30 | – |
  | esa-anza-inglewood-emerald | 2.27 | 286.60 | 8.61 | 0.08 | 1.94 | 1.79 | 3.40 | 1.28 | – |
  | esa-amie-inglewood | 2.29 | 311.64 | 7.76 | 0.09 | 1.93 | 1.46 | 3.40 | 1.30 | – |
  | anza-esa-inglewood | 2.02 | 355.53 | 7.73 | 0.04 | 1.95 | 1.78 | 3.40 | 1.31 | – |
  | amie-esa-inglewood | 2.02 | 352.64 | 7.41 | 0.03 | 1.94 | 1.57 | 3.40 | 1.21 | – |
  | esa-anza-hawthorne-sau-nha | 1.52 | 330.79 | 6.30 | 0.08 | 1.94 | 1.33 | 3.40 | 1.27 | – |
  | esa-anza-hawthorne-spencer-earl | 1.53 | 286.50 | 6.74 | 0.08 | 1.94 | 1.33 | 3.40 | 1.24 | – |
  | esa-anza-hawthorne-emerald | 1.52 | 286.50 | 6.72 | 0.08 | 1.94 | 1.33 | 3.40 | 1.29 | – |
  | esa-amie-hawthorne | 1.52 | 303.45 | 6.50 | 0.10 | 1.94 | 1.63 | 3.40 | 1.24 | – |
  | anza-esa-hawthorne | 1.84 | 358.21 | 6.72 | 0.03 | 1.93 | 1.69 | 3.40 | 1.24 | – |
  | amie-esa-hawthorne | 1.84 | 350.83 | 6.95 | 0.02 | 1.92 | 1.59 | 3.40 | 1.13 | – |
  | esa-hueoi | 1.26 | 281.32 | 8.74 | 0.09 | 1.93 | 1.23 | 3.40 | 1.25 | – |
  | hueoi-esa | 2.01 | 353.04 | 8.76 | 0.03 | 1.94 | 1.58 | 3.40 | 1.13 | – |
  | anza-amie | 0.16 | 317.15 | 3.27 | 0.03 | 1.94 | 0.96 | 3.40 | – | – |
  | amie-anza-sau-nha | 0.27 | 321.50 | 3.09 | 0 | 1.90 | 1.37 | 3.40 | – | – |
  | amie-anza-spencer-earl | 0.20 | 285.50 | 2.86 | 0.02 | 1.92 | 1.14 | 3.40 | – | – |
  | amie-anza-emerald | 0.20 | 286.29 | 2.72 | 0 | 1.89 | 0.67 | 3.40 | – | – |
  | amie-hueoi | 1.71 | 285.47 | 6.57 | 0.02 | 1.92 | 1.12 | 3.40 | – | – |
  | hueoi-amie | 2.21 | 308.58 | 6.83 | 0.01 | 1.91 | 1.50 | 3.40 | – | – |
  | amie-gardena-2112 | 2.32 | 355.82 | 8.74 | 0.02 | 1.92 | 1.46 | 3.40 | – | – |
  | gardena-2112-att | 1.82 | 360.51 | 7.31 | 0.04 | 1.94 | 1.66 | 3.40 | – | 1.66 |
  | gardena-2112-anza-sau-nha | 2.15 | 315.39 | 6.41 | 0.05 | 1.96 | 1.42 | 3.40 | – | – |
  | gardena-2112-anza-emerald | 1.39 | 289.81 | 6.07 | 0.03 | 1.93 | 1.44 | 3.40 | – | – |
  | gardena-2112-hueoi | 1.38 | 289.78 | 6.56 | 0.02 | 1.93 | 1.42 | 3.40 | – | – |
  max side jerk att-anza-1c 2.331
  max wheel rate gardena-2112-att 360.515
  max swings/min hueoi-att 9.055
- GUESSED: nothing of the limits (all the checks' own, moved, not changed). The measure is ONE drive from clock 0: the
  browser's drive starts at whatever its clock is (≈ 0 for the first route of a run); the scan over 16 start clocks says
  the motion measures hardly move with it (above), but that is a scan of these routes, not a rule.
- LEFT, most important first: (1) att-esa runs a red at 1694 m from 8 of 16 start clocks (drive.js's yellow rule at
  some phases; the browser and the bake, from 0, do not see it) — the measure could be taken over several start
  clocks once that is mended; (2) the five held routes' kinds (gardena NOTES: the S where a road divides or rejoins,
  the knot across a divided crossing at Del Amo × Hawthorne) — the lane plan's, deeper; (3) the new atlas check and the
  checks' garage change driven in the browser only for esa-att; a whole run of the file is the conductor's.
- BROWSER on the tree's world = w2 (build 15:00): ROUTES=esa-att PART=routes 47/47 PASS (held 7 listed, none offered;
  "up to level 3" by the gate's place; the limits from route-feel.json). esa-att there: side jerk 0.37 at 1025 m
  52 km/h, wheel 335°/s, 7.7/min; the bake's: 0.36, 334.9, 7.72 — the page's clock had run before the route (319 s
  to arrive against the bake's from 0), the lights caught at another phase. Log /home/claude/esa/feel/chk-esa-att.log.

## final (round 6, worker `final`, 3/12 15:05 VN; branch ai/w6-heights from 9c904d2 = dd7570d + ccefe77)
Brief /home/claude/esa/final-brief.md. Scratch /home/claude/esa/final/ (bake1.log; cmp.py / cmp2.py: the bake against
dd7570d's world; long.sh = tunnel's driver, paths to final/logs, kind `scene:<place>`; driverA.log / driverB.log hold
the two commands — rerun them as they are after a restart, a finished log is skipped; pics.sh, pics/).
- THE MERGE (conductor's, 9c904d2): conflicts NOTES.md and world.py (FELT beside the walls' constants; index.json
  `feel` beside `fill_open`, `fill_through`), both sides kept; world.py parses.
- THE BAKE (034eb28; 52 osm files): as expected in every number stated before it. 52 built, 45 offered, 7 held —
  off the pavement gardena-2112-esa 1.37 m at 9052 m, gardena-2112-anza-spencer-earl 2.71 m at 8409 m; over a limit
  att-gardena-2112 side jerk 3.65 at 2766 m, gardena-2112-amie 3.79 at 4651 m, esa-gardena-2112 3.15 at 8432 m,
  hueoi-gardena-2112 3.11 at 2316 m, anza-gardena-2112 wheel 538°/s at 1313 m. The 40 old routes: `pts`, `y` and
  their routes.json entries identical to dd7570d's; only `ctl`'s signal number differs (by the crossing's own nodes),
  nothing else. Tiles 178 + 21 = 199: 54 identical, 123 only the signal number in `s`, 9_7 in c k m o p s y (the box's
  east edge: West 157th St runs on past x 5000 — gardena's notes). index.json: cuts all 0, fill_open 0 m / 0 places,
  decks' and heights' audits identical to dd7570d's; counts grow only with the new ground (roads 3858 → 4201 …).
  places.json: gardena-2112 `le-duong`, West 157th Street, car [7815.23, 3757.37, 90.9], he [7809.2, 3759.54, 70.3].
  esa-el-segundo-2015/streets.js: written anew by the bake, differing ONLY in its three signal numbers (531, 1158,
  430 → 76594, 51281, 78556: the same rule) — kept (feel had put the old copy back); the hotel scene's checks drive it.
- PICTURES (/home/claude/esa/final/pics, LOOKED AT): gore/ (walls' list): from the eye of att-hueoi at s 2802 the
  fill wall runs on unbroken; from above (2440, −405) the gore is closed — the same as walls' pics-after3 (c, e, f
  byte-identical; a, b, d the same to the eye). seat/ p_cabin_chieu_2600: in the cut between its walls, the street
  over the tunnel ahead; 2640: inside the tunnel, its ceiling over, the far mouth lit. g2: Gardena 6/2022, on the walk
  behind the Camry at the kerb of W 157th St. g1: at Gardena, "Quanh đây" offers Lái tới to Phở Huế Ơi and Khu AT&T
  (both offered). g3: at Phở Huế Ơi 6/2022 the row "2112 W 157th St · nhà · sơ bộ · 4,8 km · nhà · chưa có tuyến lái
  từ đây" with only "Tới ngay" — no "Lái tới" (hueoi-gardena-2112 is held).
- BROWSER on 034eb28's build (logs /home/claude/esa/final/logs): whole file ROUTES=att-hueoi 264/265 — FAIL "two
  yellow lines never cross": the bake's audit `other: 1` (0 on dd7570d; 1 already on gardena's/feel's w2, which ran
  no whole file). WHERE (STREETS_WHERE bake into /home/claude/esa/final/w2): (5666.0, 3122.3), tile 11_6, Gardena's new
  ground: a middle lane closing into a double line (led(): each side's solid and broken squeezed to 0.12 m from the
  middle) — the solid and its broken laid one on the other over the last 4 m; the audit sees an overlap whose middle
  is 2 m from the lines' ends ('other'). The tiles' X test was 0. RULE (79c3d77, streets.py paint(beside=…), LINE_W
  0.11): the broken line ends where it would lie within a line's width of its solid (MUTCD 3B.03). Bake 29d768e:
  'other' 1 → 0; only `m` of 5 tiles (11_6 7_-3 7_19 8_19 9_19) and the audit changed — route files, routes.json,
  places.json, streets.js byte-identical. Re-driven: the whole file only (the one check that reads painted lines;
  PART=routes/arrivals and the scenes read none) — logs2.
- Pieces on 034eb28: esa-amie-inglewood+gardena-2112-anza-emerald+esa-att 74/74; amie-esa-inglewood+gardena-2112-
  anza-sau-nha+amie-anza-spencer-earl PASS (exit 0); anza-att-hawthorne+anza-att-inglewood PASS; amie-att-hawthorne+
  att-anza-2a PASS; amie-anza-sau-nha+anza-amie PASS; gardena-2112-att+amie-gardena-2112+gardena-2112-hueoi 72/73 —
  FAIL amie-gardena-2112 "the wheels keep off the kerbs and the islands": left wheels (−0.8 m) 0.15 m on a planted
  median ('plain') from 1172 m, 15 points, at (4597.4, 8194 → 8166), Prairie Ave just after the turn from Madrona
  Ave (1151 m): the median half (tile 9_16 k #56, kind 7) begins at z 8195 with its edge at x 4596.7, the path runs
  straight at x 4597.42 — the route's band says the pavement's left edge is 0.89 m off the path there, and the drawn
  median lies 0.17 m over even that. The bake's audit counts wheels on kerbs of DECKS only, so it did not hold it.
  Not mended (no time for a bake + its proof today): REPORTED AS IT STANDS. The rule for its kind, proposed: the
  routes' audit measures the wheels (±0.8 m, as the check) against the ground's kerbs (walks, medians, islands — the
  tiles' strips kinds 3/5/6/7 and corners) and holds a route whose wheel is on one; and the lane plan where a road
  becomes a divided pair mid-block (gardena's kind) keeps a lane's half-width from the median's edge.
- The machine restarted at 16:44: drivers restarted with the same commands (driverA/B/C.log), finished logs skipped.
- (conductor, 16:55: make the rule; stop moved to 18:45.) THE WHEELS' AUDIT (aab901a): the audit already cast the
  check's rays (decks.wheels on Down(ground=True)), but (1) a route with no `y` — every route on the ground — was not
  looked at at all; the page reads it at 0 (drive.js readRoute), now so does the audit; (2) the ground's raised faces
  were the outlines t.w only; now also the streets' strips t.k (walk 0.12, apron 0.04, median halves 6/7/8 0.15) and
  the walks' corners t.c (0.12), as tilework.js lays them (decks.Y_STRIP). The wheels' points, the rise (0.09), the
  ray (1.5 / 1.7) and the check's spacing: tools/route-feel.json `wheels`, read by checks.mjs and decks.py (literals
  replaced, numbers unchanged). Offline on 29d768e's world (/home/claude/esa/final/kerb/test2.log): amie-gardena-2112
  181 points (kind 7 median, from 1169 m, (4596.62, 8194.71), 0.15 m); the 44 others 0.
- Bake a3c0b03 (bake4.log): 44 offered, 8 held — amie-gardena-2112 'a wheel meets a median 181 time(s) (at 1169.0 m
  (4596.6, 8194.7) 0.15 m up …)'; esa-gardena-2112 and att-gardena-2112 gain 'a wheel meets a walk' at (3943.5,
  3946.9) (gardena's browser FAIL of 3/12 on Hawthorne Blvd: the audit and the check agree), gardena-2112-anza-spencer-
  earl 'a corner' at (3530.7, 8206.7). World vs 29d768e: index.json (`held` only), routes.json (amie-gardena-2112 out,
  44 entries identical), routes/amie-gardena-2112.json gone; no tile, no other route file, places.json, streets.js.
  So the pieces stand (they read only tiles and offered route files). Second bake into /home/claude/esa/final/w5.
- NOT FOR TODAY, written down: the deeper cause of amie-gardena-2112's wheel — the lane plan where a road becomes a
  divided pair mid-block: Prairie Ave's planted median begins at z 8195 with its edge 0.7 m from the lane's line
  (the band's left edge 0.89 m) — gardena's kind (Del Amo, Manhattan Beach Blvd).
- A DRIVER MISTAKE: at 16:44 the session (not the machine) stopped; seeing no log move for 45 s I took the runs for
  dead and started the three drivers again — the first ones were alive. Pairs then ran the same job into one log:
  esa-amie-hawthorne+att-anza-2c (both runs: all 62 passed), hueoi-att+att-hueoi+hueoi-anza-emerald (both: all 81
  passed), the arrivals (all 64 passed), the whole file on 29d768e (logs2: 265/265). No FAIL line in any of them;
  the scenes ran once each (esa 54/54, anza 41/41, pho-hue-oi 30/30, van-bao 35/35).
- Second bake (w5) byte-identical to a3c0b03's world (diff -rq: 0). Whole file on a3c0b03's build (logs3): 264/264 —
  "no held route is offered — 8 held, none offered"; places: 40 pairs, 44 offered, 8 held. STATE at 18:00: DONE.
  Left, most important first: (1) the lane plan where a road becomes or stops being a divided pair mid-block (Prairie
  Ave by Del Amo, Manhattan Beach/Prairie, Del Amo × Hawthorne's knot; the 8 held Gardena routes); (2) the audit
  skips the hand-built sites (on_site) — their floors are not the tiles'; (3) att-esa's red at some start clocks
  (feel's note); (4) walls' left items (a gore's outer edge without a parapet; open piece ends).
- (conductor, 3/12 18:25, read from the logs:) logs2 (the whole file on 29d768e) is 264 of 265, not 265/265: the FAIL
  is "door · esa-el-segundo-2015: the place is built in the dark" — black 9853 ms against 9000, wall time measured
  while the pairs of drivers ran the same jobs; alone on a3c0b03 (logs3) 5110 ms. All values in today's logs lie
  between 4854 and 15940 ms: the clock of software drawing under load, no fixed wait. logs3 has 264 checks, one fewer
  than logs2: "on foot · walk-gardena-2112-le-duong: his own car stands in his way" is made only where an offered
  drive ends in the area (checks.mjs `if (a.car)`), and none ends at Gardena since amie-gardena-2112 is held.
