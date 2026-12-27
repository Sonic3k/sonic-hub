# Trường THCS Thống Nhất, 42 ngõ 210 Đội Cấn: how it is made

The school he went to from 2001 to 2005, on its own ground behind Đội Cấn, and what it was rebuilt to afterwards (`places/ha-noi/buildings/truong-thong-nhat`). The lane that leads to it, and the short way on over the canal to the Swedish embassy, Núi Trúc and Kim Mã,
are the city's: ten files of `../city/drawn` (its README: *The way through behind his school*). The gate of the embassy (`sq.py`) is made here too, because the way comes out there.

Two times: to June 2006 the school of his years (`tn-xua`, with `tn-xua-lop`, what stands in the class-rooms and under the shed, drawn from close by only), from July 2006 the later one (`tn-nay`). On the closing days of 2002, 2003 and 2005 the blue curtain hangs over the stage (`tn-le02`, `tn-le03`,
`tn-le05`, 18 May to 5 June); from 2010 the sign with the school's name spans the lane's mouth at Đội Cấn (`tn-bien`).

## What it rests on

| what | from |
|---|---|
| where the houses, the walls, the gate, the yard, the trees and the shed stand, in both times | pictures from the air of 30/3/2000, 5/11/2002, 13/10/2008, 9/2/2010, 19/6/2012 and 28/7/2017, laid over the map's outlines: each was moved until its own roofs met those of the next day's picture. A metre either way in 2000 and 2002, half a metre later |
| the stage, the front of the two-storey house behind it, the letters on the wall, the curtains, the flagpole, the yard's slabs and benches | five of his pictures, taken on the three closing days (2002, 2003, 2005): widths and heights measured in them against each other |
| the northern row: its flat roof, its posts with white heads, the doors with two leaves, the barred windows, the plates over the doors; the houses behind it | two pictures of his class before that row, school year 2004 to 2005. On the plates one reads P.16 with 8B, and 7A, 7B |
| the later school from the lane: gate, wall, notice case, the fronts one sees over it | all-round pictures of 9/2018 |
| the sign over the lane's mouth | an all-round picture of 4/2017 |
| the embassy's gate, the guard's box, the poles, the lamps | an all-round picture of 6/2019, distances by heights taken for a man's measure: a metre either way |

The pictures, his and others', were only looked at and measured; none is here. No pupil is named or drawn. All letters and boards are drawn anew.

**Guessed**

- The gate and the sign on it in his years: no picture shows them. The wall's place is known, its wash, the iron leaves and the letters are not.
- Which room was his class's: the plates of 7G, 8G and 9G hang where nothing speaks against it.
- The inside of the class-rooms (desks for four, blackboard, Uncle Hồ's picture, lamps), the drum and its place, the bicycles under the shed, the keeper.
- The southern row's front: its roof is on the pictures from the air, its face is taken from the northern one's.
- What kind each tree is, and how high: bằng lăng and phượng in the yard are seen in his pictures, those of the garden go by their crowns from above.
- When it was rebuilt: the old rows stand in his picture of May 2005, the new ones on the one from the air of 13/10/2008; the middle of 2006 is taken. The two-storey house stayed and got a roof of sheet; how its front looked after 2008 is not known.
- The later school's fronts towards the yard, its stairs (that a bay stands open there is guessed too) and its stage. Its class-rooms are shut.
- That the embassy's gate, box and colours were in 2000 to 2005 as in 2019. Its houses and their tiled roofs are on the pictures of 2000 and 2002.
- Since when the sign spanned the lane's mouth.

## In what order

The scripts ran in `/home/claude/tn/make`, beside the Phan Đình Phùng school's own workshop (`/home/claude/sch`: `../../../phan-dinh-phung/data/README.md`: `sk.py`, `smats.py`, `xedap.py`, and with them `kit.py`, `light.py`, `grime.py`, `glowpack.py` and the tracer of `places/van-bao-507/data`).

```
tntex.py                                      # the pictures only this school wears (→ ../tex/tn_*.webp): its two washes, moss, slabs, tiles, letters, plates, the three curtains
tn_see.py <out> <hour> <spp> <sets> "x,y,z,heading,pitch,fov" …       # quick looks before anything is baked
tn_bake.py <sets> sang,chieu,toi <rays> <rays of a second pass>       # shapes and light (→ ../out): tn-xua, tn-xua-lop, tn-nay (the great ones: three to five minutes for each hour of the day), tn-le02, tn-le03, tn-le05, tn-bien (seconds); --shapes: the shapes alone; --boxes: only where each room lies, for the eye
sq.py <rays>                                  # the embassy's gate
tn_net.py                                     # where one walks in the school, in both times (→ ../out/tn-di.bin); needs libwalk.so of ../../buildings/van-mieu/data/make/walk.c
tn_nen.py <places/ha-noi/world/b>             # leaves and damp on its ground
tn_ship.py <places/ha-noi/world/b>            # all of it into the page's folder, each picture no larger than a wall seen from the yard asks for
```

`tn.py` holds the shapes, in the school's own axes: x its east, z its south, zero the north-west corner of the two-storey house, y 0 the lane; `PLACE` says where that lies in the region and how it is turned. `tn_crown.py` and `tn_town.py`: crowns and the houses round it for the tracer alone, so that the ground gets as
little of the sky as it should; the trees one sees, and the shadow they throw, are the city's (`plants` in `buildings/truong-thong-nhat/index.js`).
