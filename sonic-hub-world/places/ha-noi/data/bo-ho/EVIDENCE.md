# Hồ Gươm and the streets round it, 2000–2018 — what they rest on

Built in December 2026. The rest of Hà Nội stands as of June 2013 (`../city/README.md`); round the lake what is shown follows the day.
Metres of the region: x east, z south, both turned 27.3°; the street lies at y = −13.4.

## Sources

| What | What it gave |
|---|---|
| OpenStreetMap (ODbL), the city's own squares | the lake, its shore, lawns, paths, trees, every plot and street; the outline of the round house from an old state of the map |
| His own pictures round the lake: Tết 2002, 2003, 2004–2006, New Year's Day 2010, June 2010, Tết 2011, September 2011, 2012–2018 | paving, lamps, seats, railings, the flower street, what hung on the houses; he knows which |
| Street View of 2014, 2017 and 2018, to look at and to measure with only | the fronts house by house (`fronts.txt`), the landmarks' storeys and bays |
| Pictures other people dated (Flickr, newspapers), to look at only | the round house and its signs year by year, the long house before and after, the fountain, the store |

Nothing of theirs is in this repository: every picture the shapes wear is drawn by `make/pics_*.py`.

## What changed, and when

| Day | What | From |
|---|---|---|
| 1991–1993 | the round house, *Hàm Cá Mập*, six storeys (pulled down in 2025) | nhandan.vn, vietbao.vn |
| 2000–2002 | the old department store at Tràng Tiền–Hàng Bài rebuilt, opened as Tràng Tiền Plaza in 2002; shut 4/2011, open again 6/4/2013 | tienphong.vn, baophapluat.vn, vneconomy.vn |
| about 2003 | pale hexagons north of the lake give way to red blocks | his pictures of Tết 2002 and of 2003 |
| 7/10/2004 | the statue of Lý Thái Tổ and its garden | hanoitimes.vn |
| 15/12/2007 | helmets on every motorbike | the law of that day |
| 2009 | the long house at the head of Lê Thái Tổ rebuilt in white; a storey more by 2013 | dated pictures |
| 31/12/2009–3/1/2010 | the street of flowers along Đinh Tiên Hoàng: tram, Long Biên bridge, jars, Khuê Văn Các, hats, phoenixes, drum, village, the dragon tower before the statue | his pictures; vnexpress.net/ron-ra-le-hoi-pho-hoa-ha-noi-2126172.html, vneconomy.vn/ha-noi-sap-co-le-hoi-hoa-lan-hai.htm |
| 15/4–14/5/2010 | blue stone laid over some 170 m of the walk along Đinh Tiên Hoàng, then stopped; everything else keeps its many kinds of block until 2020 | vnexpress.net/lem-nhem-via-he-ho-guom-2165037.html, vnexpress.net/ha-noi-chinh-trang-ho-guom-4088040.html |
| 1–10/10/2010 | the thousand years of the city: a stage, balloons over the lake, a turtle of glazed tiles on the bank | vnexpress.net/ha-noi-long-lay-don-chao-dai-le-2176382.html |
| 4–12/2011 | the white raft under blue sheets beside the tower, the year the old turtle was looked after | his picture of September 2011 |
| from 1/9/2016 | the streets round the lake given to those on foot from 19:00 on Friday to 24:00 on Sunday | plo.vn/…-post402956.html, baodauthau.vn/…-post17031.html |

`fronts.json` changes on five stretches of years, ending with 2004, 2009, 2013, 2015 and today; what was made by hand carries its own days (`since`, `until`).

## What is guessed

- **The fronts before 2010.** No picture shows them house by house. `make/fronts_by_day.py` keeps a front that looks old, puts an earlier, lower house where
  today's is plainly newer, repaints, and gives the shops the trades each street was known for. What is known of one is written behind it in `fronts.txt` (`y04`, `y09`).
- Fronts marked `?` in `fronts.txt` were only measured, not read. Boards say what is sold, never a name or a telephone.
- **Where things stand along the bank**: that there were such seats, lamps, bins, hoops, bus stops, cyclos and photographers' boards is seen; how many and at which step is not. So with the
  years 2003/2004 for the seats and lamps, 2007 for the bins.
- **The days of the festivals**: which pieces there were is known, their order along the street, their size and who stood by are not. For October 2010 the lights across the street and the stage's shape are guessed.
- How many bicycles still rode in 2000–2004 (`MIX_2000` in `engine/city/traffic.js`), and that traffic and strollers are otherwise those of 2013.
- The roofs behind the fronts and everything on the back of a house.

## How it is made

`make/` holds python that writes shapes with the light their own parts leave them (`VBMAKE`: the kit, `places/van-bao-507/data/make`); the city gives them its light when the page loads them
(`engine/city/shapes.js`). In turn: `extract.py` (lake.json) · `mend.py` (the squares round the lake) · `ground.py` · `temple.py`, `square.py`, `big.py`, `fronts.py`, `furniture.py`, `events.py`,
each with its `pics_*.py` · `solids.py` (what stops him → `bo-ho/solids.js`) · `strolls.py` (where people stroll, which streets are closed on the days on foot → `on-foot.json`,
`world/city/strolls.json`; run it before `events.py`'s walking street and again after) · `fronts_by_day.py` (`fronts.txt` → `world/city/fronts.json`). The sets go to `world/b/` with the pictures they wear.

`node places/ha-noi/checks-lake.mjs` walks through it: every spot, the bridge, the walls, the doors, the days on foot, what a frame costs.
