# Ten streets, front by front, from 2000 to 2017

Phan Đình Phùng, Quán Thánh, Cửa Bắc and Hoàng Diệu, and round his home Vạn Bảo, Vạn Phúc, Đội Cấn (from Vạn Bảo to ngõ 294), Liễu Giai and Kim Mã are not guessed by kind as the rest of the city is: every house and wall along
them that a picture shows is written down here, one file a street, with the years it stood. `make/drawn.py` lays them into the city's
squares (`world/ha-noi/city/drawn.json`), and the page's worker builds them in place of what the city had guessed there
(`engine/city/work.js`: `drawing`, `redrawn`, `asWritten`).

The first four are fronts only: the ground, the kerbs and what stands on the walks are the city's own there. Trần Nhân Tông along Thống Nhất park came later and has a paragraph of its own at the end. In the five round his home **all of it** is measured: the ground by its sorts, kerbs, mouths of lanes, painted lines, the green in the
middle, trees, poles, lamps, signs, where motorbikes and cars stand. They are the pattern for the next streets: see *A street from its pictures* below.

## What the first four were read from

None of these pictures is kept in the repository.

- **All-round pictures of the four streets** (Google, 1 and 4/2017 for all of them, 9 and 10/2014 for three): the fronts were laid out straight at the houses' own
  distance from the street's middle, and widths, floors, heights, colours and what is at a house's foot read off them metre by metre.
- **Pictures from the air** (Google Earth, historical imagery: 30/3/2000, 5/11/2002, 24/5/2004, 13/10/2008 for the north-east only, 22/6/2009, 9/2/2010, 19/6/2012 for the eastern half,
  3/11/2013 but for the south-east, 1/6/2017), the streets laid out straight from above, a row a day: which roof is there on which day.
- **The city's own data** (../README.md): where the building line runs, how deep the lots are.

## How sure (the first four)

| what | how sure |
|---|---|
| where a house begins and ends along the street | ± 0.5 m from its neighbours; on the map ± 3 m, up to 7 m where only the pictures of 2014 show it (their places are noted less well) |
| how far it stands back from the street's middle | ± 3 m: the city's building line, but for the school's walls and what is next to them on Phan Đình Phùng, which were measured (± 0.7 m) |
| floors, colours, shop or gate or door, balconies, shutters, roofs, of 2014 and 2017 | seen; the nearest part of the kit stands for each |
| heights | ± 1 m to five floors, ± 3 m above |
| that a house had another before it, and roughly how high and under what roof | seen from the air |
| the face of a house that was gone before 2014 | guessed: a plain one of its height |
| the year in which one took the other's place | between two days of the list above; the middle of the gap, or the year a works site shows |
| what the shops sold | by trade at most; no name and no telephone is copied |
| the stretches named `keep` | no picture was found: the city's own guess stays |

## The file

One line a thing, `s` in metres along the street's middle from the end named at the head of the file, the sides by their distance from it:

```
side south 11.7                                   the side of the street the lines after it are on, and how far its fronts stand from the middle
961-969    1/8    #d9c48a g_house+g_folding u_shut    t_hip   -2010 r=clay
969-972.7  4/16   #c9bfa6 g_glass       u_balus       t_balus b=glass
wall 213-232 w_screen #ddc27c @13                  gate 232-236 w_gate #ddc27c @13
```

A house: from-to, floors above the ground one / metres to the eaves, colour, ground floor (a part of the kit for each bay, along the street), upper floors (from the
second up, the last for all above it; `+` between bays), top; then, where needed, `@from-to` its depth, `2004-` `-2010` `2011-2012` its years, `r=` its roof, `around`: it stands free and
has a face on every side (and a real roof with four slopes), `b=` what its boards sell. `clear`: what the city guessed there goes and nothing comes (`@100`: as far as that from the street's middle; `temples`: but those; `walk`: the walk goes as far as that). `dry 296-402 @48-72`: the map's
water there is of later years, a lawn lies in its place. `turn=40`: it stands round the corner, on another street, its front turned by so many degrees away from this one. The walk goes to the front of whatever stands there. `tree 535 cau-vua 12 @20`.
The parts and their names: `make/mods.py`.

A front is read from its own street, by the metre. At a corner that is not enough: `drawn.py` ends a house or a wall where another street's roadway or building line begins, and says by how much.

`python3 make/drawn.py` after any change here, and whenever the squares are packed anew. It says which houses stand in each other or on a roadway.

## The five round his home

| file | what | pictures |
|---|---|---|
| `van-bao.txt` | Phố Vạn Bảo from Vạn Phúc (Kim Mã's side) north to Đội Cấn | Google's all-round pictures of 4/2017; his own of 2009 to 2014 |
| `van-phuc.txt` | Phố Vạn Phúc from Liễu Giai to Kim Mã | 4/2017 |
| `doi-can.txt`, `doi-can-tay.txt` | Đội Cấn from Vạn Bảo to Liễu Giai, and on to the school's lane | 4/2017; the mouth of the lane and the open ground beside it: also 10/2014, and from the air 2010 to 2014 |
| `lieu-giai.txt` | Liễu Giai from Đội Cấn to its bend before Kim Mã | 4/2017; what stood there before 2015: 10/2014 (../../nbn) |
| `nga-tu-lieu-giai.txt`, `nga-tu-kim-ma.txt` | its two crossings, each in a frame of its own, corner by corner | 4/2017, and from the air 13/6/2013 |
| `kim-ma.txt` | Kim Mã from Nguyễn Thái Học's end to Cầu Giấy | 1 and 4/2017; 10/2018 west of 1935 |

`middles.json`: the line each is measured along, a point every four metres; it was fitted to the places the pictures were taken from, not to the map. The city stands in June 2013 when one comes; so what the air shows of that month goes before
what the street shows of 2017 (the flyover's building site and its hoardings, the raw frames of towers, the market's one long blue shed), each with its years.

**Known**: where kerbs, fronts, corners, trees, poles and lamps are, to 0.3 m along the kerb and 0.5 to 1 m at the fronts; floors, colours, openings, awnings, what kind of shop, in 4/2017.
**Guessed**: that a house looked in 2013 as it did in 2017, where no older picture says otherwise; which shops there were before 2015 (only their kind is given anyway); the colour of the sheets round the flyover's site; the green in the middle of Liễu Giai
before 2013 beyond what his pictures of 2010 show; the belt in the middle of Kim Mã before 2016; Kim Mã's northern edge from 1935 to 2352, which stood behind the metro's hoarding; trees that stand behind walls; the corner with the pierced screens before 2017;
that the market house on Đội Cấn was finished in 2013. No shop's name, no telephone number, no trade mark was copied.

## A street from its pictures

1. **The line.** The places the pictures were taken from, smoothed; a second one where the street has two roadways or a crossing has a middle of its own. The pictures' frame lies 1.8 m east and 1.2 m north of the city's: `middles.json` is already in the city's.
2. **The ground.** Every picture laid flat on the road (the camera stands 2.86 m over it, not the 2.5 it is said to; found by matching some 2,300 points between neighbouring pictures), the best of them for each spot put together into one strip as from straight above:
   kerbs, tiles, painted lines, beds, the feet of poles and trunks are read off it. A picture from the air of the year wanted, laid along the same line, says what was different then.
3. **The fronts.** Each side laid out upright at the fronts' own distance: from-to, floors, heights, colours, what is at the foot. A corner or anything that stands askew: the same edge looked for in three to five pictures, the rays brought together (`turn=`, `ring=`).
4. **Beside each other.** The page's own view from the very spot of a picture, next to that picture, every 20 to 40 metres and both ways; by day and evening; then the base year and an early one. What differs is changed in the lines, not in the page.
5. **A part that is missing** is added to the kit once (`make/mods.py`, `make/st_kit.py`, `make/trees.py`) and then serves the whole city.

## What the five have besides houses and walls

`s:v` is a place: metres along the street's line, metres to its right (left with a minus). A run of places is a line, or a strip where each has two distances (`40:-2.7:5.8`: from 2.7 left to 5.8 right).

| line | what it lays |
|---|---|
| `lay <sort> s:v:v …` | a strip of ground: `road` `walk` `alley` `belt` `green` `tiles` (small pink) `stars` (the pavers of Liễu Giai's middle) `site` (under roof or slab) `works` (a building site's bare earth) `blocks` (red, six-sided). `lay walk front 34 612`: from front to front |
| `area <sort> s:v …` | a piece of ground by its corners. Years after `lay` or `area` (`area 2014- belt …`): on top of what lies there in all years |
| `mouth right 154-161.4 to=60 r=4` | where a lane comes in: as wide, its asphalt so far in, its corners so round; `alley`: paved as one |
| `line dash .12 s:v …`, `crosses s:v …` | painted lines; crosses of ochre tiles in the walk |
| `way s:v:v …`, `move s:v s:v`, `path half s:v …`, `halt 2013-2013 s:v …` | the map's ways the traffic follows: how wide its roadway is here, a knot moved, a way laid, a way nobody drove in those years |
| `rail` `hedge` `shrubs` `rim` (a hedge a foot high) `kerb` (red and white) `bed` (red leaves) `trans` (a transformer between two poles) | what runs along a line |
| `poles s:v …`, `lamps two s:v …` | concrete poles with their cables, in the order they are wired; lamps: `arm` `two` `globe` `mast` |
| `tree 45.6 bang-non 7 @2 2016-`, `felled 33-48 v:v`, `round s v r` | a tree: kind, height, distance; where the city's own go; a ring round a trunk |
| `cars 32-42 34.6 0 step=5.4 p=.7`, `bikes …` | rows of what is parked: from-to, distance, which way it looks, how close, how full |
| `thing <shape> s:v:heading …`, `names s:v Phố_X@90 …` | signs, boxes, barriers of the street's own kit; a post with the streets' names |
| `quiet s:v …` | within this the city puts no railings between roadways |
| `bare s:v …` | the same, and none of the crossings the map has there: only what is written here |
| `zebra 210.3-213.5 -4:7` | a crossing of white bars: from-to along the street, from edge to edge of the roadway |

For houses and walls besides what is said above: `ring=s:v,s:v,…` its outline corner by corner, the two ends of its front first (the round tower); `stay` a wall that is meant to stand in a roadway; `r=blue`, `r=green` roofs of sheet.

## Trần Nhân Tông

`tran-nhan-tong.txt`: from Lê Duẩn to Quang Trung and Nguyễn Đình Chiểu, read as the five were (26/9/2014, January and February 2017, October 2018, 2019; from the air on twenty-one days from 30/3/2000 to 28/7/2017). Its fronts, verge trees, poles, lamps, lines, shelters and parked cars are here; its ground, the
forecourt of the park's main gate, the garden strip and the walk by Thiền Quang lake lie in the park's own quarter, which knows more surfaces and every year from 1998 to 2018: `../../khu/tran_nhan_tong.py` reads the kerbs out of this file, so that they are written down once. How sure: `../../khu/EVIDENCE.md`.

`python3 make/drawn.py --only=tran-nhan-tong` lays this one street anew and leaves the squares of all others as they are in `drawn.json`.
