# Vạn Bảo – Ba Đình: what it rests on

The quarter round flat 507: block K4 and its stairs, the lanes and the four big streets, the two schools. Written
29–30 November 2026, when the place was first built. For the flat itself see `../van-bao-507/EVIDENCE.md`.

## How far back can it be seen

| Years | What there is to go on | What the place shows |
|---|---|---|
| before 2002 | nothing dated: the map of 2026, what is known of when the big buildings went up (Daewoo Hotel 1996; the estate blocks of the 1970s–80s) | the map's buildings that carry no later date, as a guess for those years |
| 20/8/2002 | **the oldest aerial picture there is** (Esri Wayback, GeoEye, 1 m a pixel): blocks, streets, open ground; not windows | the layout is checked against it where it differs from 2013 (`data/city.py`, `LATER`, `ERA_GREEN`) |
| 2004 | the flat was rebuilt in the summer of 2004, between his grades 8 and 9 (album 8G 2003–04, 9G 2004–05) | the flat before that is not built; before 2005 the flat shows 2005 |
| 2009–2013 | his photographs in the flat (2009–2013), the 2013 videos of the flat and the stairs | the flat, the gallery, the stairs |
| 13/6/2013 | aerial picture (Pléiades, 0.5 m) | K4's footprint and green roof, the lane along the gallery, the villas across it |
| 2014 | his photographs of the lane to Nguyễn Bá Ngọc (IMG_4959–4970) | the lane's mouth on Đội Cấn and the school gate |
| 2026 | OpenStreetMap; Microsoft's machine-traced roofs (Global ML Building Footprints, ODbL) | every street and lane; the houses' outlines |

So: the streets can be trusted back to 2002 for their layout (where the map of 2026 differs, they are put back as the
two pictures have them: `PAST_*` below); the houses' places and the trees are from the pictures, the houses' faces
generic for every year; the flat
from 2005; nothing before 2002 is more than the present map with what was built later taken away. His school years —
primary at Nguyễn Bá Ngọc about 1996–2001, middle school at Thống Nhất about 2001–2005, counted back from the album
names — fall mostly before the oldest picture.

## The frame

The flat's drawing turned 103.73° and lifted 13.4 m (`../van-bao-507/frame.js`). From K4's outline on the map
(OSM way 1292544279, 72.1 × 11.4 m) and the videos: the end wall with the loggia and the big room's window faces WNW
(at 3:06 of MVI_3109 the evening sun comes straight in through the loggia), the gallery runs along the NNE side.
In the drawing's frame the map's outline is x −0.3…11.1, z −64.5…7.6; the flat's own drawing has its street side at
11.4 and its end wall at 7.3–7.5: within 0.3 m.

Since this frame, the flat's sun is worked out (`engine/sun.js`) for 15 June at 6:45, 18:05 and 21:00. It used to
come from the drawing's west — the gallery side, NNE — where the evening sun never is.

## Block K4 (`k4.js`)

- Footprint, five floors 3.2 m apart on a 0.6 m plinth: the map and the flat.
- The gallery: cement tiles, a balustrade of concrete fins with a rail, columns every 3.3 m, yellow wall over an
  ochre dado, doors with shutters, windows with red shutters and iron grilles, numbers over the doors (506 by the
  stairs): MVI_3109 and MVI_3110.
- The stair hall: let into the balustrade 8.4–11.6 m from 507's door, as the flat draws it. Two flights a floor with
  a half landing; a concrete strip up the middle of each flight for wheeling a bicycle; solid parapets with rounded
  tops; tall fins on the outer wall: MVI_3110, 1:36–2:58. The ground floor: four steps down from floor 1 and a passage
  out of the hall's south end to the lane (2:55–2:58).
- The roof is green from above in 2013 and 2025.
- **Guesses**: the street side (a window a bay, cages on some), the far end, the tanks on the roof, which side of
  the hall each flight runs on (as the flat draws it; one view in the clip looks the other way round), any other stair
  hall along the block (none drawn), the stair head's place (a stretch of the clip suggests it is nearer 507's door
  than the flat draws it; both scenes keep the flat's place so that they meet).

## The streets (`data/city.py` → `world/`)

- Every street, lane and alley: OpenStreetMap (2026). Widths by kind; the few known widths in `WIDTH`.
- **The streets as they were** (`PAST_*`), where the map of 2026 has them otherwise — read off the pictures of
  20/8/2002 and 13/6/2013, each street straightened across into a ruler (kerbs, median edges and painted centre lines
  read to about a metre; the page's checks read the same widths back off the ground it builds):
  - Liễu Giai: a median of 11–11.5 m kerb to kerb between carriageways of 14–15 m (rulers at z −250 and −100; walks
    about 5 m); narrowed to 4 m in July–October 2021 (Nhân Dân 16/7/2021; VietnamNet: Liễu Giai and Văn Cao among the
    12 streets whose medians went "from 11.5m to 4m"). South of Đào Tấn about 9 m (2002).
  - The flyover Nguyễn Chí Thanh – Kim Mã – Liễu Giai: begun 6/2/2013, opened October 2013 (VOV; VnEconomy). Left out;
    the Daewoo crossing is paved across as in 2002 (`PAVE`, `OPEN_BOXES`: no median through it).
  - Kim Mã between Liễu Giai and Vạn Bảo: the map has a fenced metro site and a one-lane track; in 2002 and 2013 one
    two-way carriageway, 16–23 m (19 m drawn), its centre line from z 437 at the Daewoo crossing to 408 at x −120,
    a belt of big trees along its north side. East of Vạn Bảo the map's dual carriageway matches 2013.
  - Đào Tấn east of Liễu Giai: the map's dual carriageway runs through that belt of trees (it is there in 2025, not in
    2013): its eastbound half is left out, the other moved onto the 9 m lane the 2013 picture has along the belt's
    north edge. The least certain of these: the 2013 picture shows that lane only in pieces under the trees.
  - Ways the map has as "under construction" for the metro (parts of Kim Mã, Vạn Phúc) are drawn as the streets they were.
- Houses: the map's where it has them (about 900 here); elsewhere Microsoft's footprints, traced by machine from
  aerial pictures (Global ML Building Footprints, 2026-02, © Microsoft, ODbL; `ms/footprints.json`): about 11,000,
  a row of tube houses traced as one cut into houses 3.4–5.6 m wide. A roof that hangs over a lane is cut back to the
  lane's edge on the side where most of it stands (about 4,500 cut, 200 small ones left out); in front of a school
  gate the ground is kept clear. Their floors, fronts and signs are made up, and flagged so: three to seven floors as
  his clips of 2013 and photographs of 2014 show the lanes round K4 and ngõ 294 (3: 12 %, 4: 30 %, 5: 32 %, 6: 18 %,
  7: 8 %; under 20 m² two or three). Blocks of flats, towers and schools have windows all round, tube houses a front
  and party walls. The made-up rows (`FILL`) are off since the footprints came in.
- **How a house is built** (`engine/cells/citywork.js`), the ways of building those clips and photographs show: each
  tube house its own paint; every storey over the shop a balcony with a balustrade of turned balusters, or iron rails,
  or windows over a ledge, or a cage of bars; air conditioners hung beside the windows; side walls of raw concrete
  where they stand over the next house; on the roof a terrace, the stair's hut under a pyramid of red, green or blue
  tiles, a pavilion on posts, the steel tanks, or the bars of a floor begun and left. Estate blocks: grey or blue-grey
  render with its panels' joints, small hoods over the windows, cages and rooms built out over the street.
- **The houses his photographs show** (`KNOWN`): each frame's pose found, the model looked at from the same pose, and
  each house in the frame built as the frame shows it — floors, paint, every storey, the roof, which way its front
  looks; where the frame puts a front elsewhere than the traced footprint, the frame's outline replaces it. So far
  three frames of MVI_3109 (9 June 2013, 18:05): from the parents' balcony at 216° (the terrace house with its green
  and red pavilions, the yellow house of seven floors, the box of six with its hut and rebar, the cream house with the
  red pyramid on steel), down on ngõ 3 Vạn Phúc at 283° (five fronts), and from the stair at the fifth floor at 321°
  (the two estate blocks where the tower of 2016 stands, and the lower one in front). Where the same frames show no
  tree over the roofs, the trees the 2013 picture gives there are left out (`CLEAR`: 37). Open: from the balcony at
  216° the model puts Lotte Center (topped out July 2013) right of the box, where the frame shows sky.
- **Trees**: every crown in the picture of 13/6/2013 (`data/trees.py` → `trees/crowns.json`: about 11,000, mean
  radius 4 m), where it stood and as wide as it was; a trunk under a crown that hangs over a roadway stands at the
  roadway's edge. Kinds where they are written down: Kim Mã old xà cừ along the median and bằng lăng beside (Tiền
  Phong; Hanoi Times lists Kim Mã and Đào Tấn among Hanoi's bằng lăng streets); Đội Cấn xà cừ (VnExpress); Liễu Giai
  bằng lăng — inferred from Văn Cao, the same axis, photographed purple in June (VnExpress), no source of its own.
  Elsewhere the common trees of Hanoi's quarters in turn (sấu, bàng, bằng lăng; xà cừ for the widest crowns); in the
  school yards phượng and bằng lăng ("bằng lăng được trồng phổ biến tại nhiều trường học, cùng với hoa phượng đỏ").
  Mid-June: bằng lăng and phượng in flower.
- Across ngõ 34 from the gallery the made-up houses are mostly villas of two or three floors under red tiles
  (`STYLES`): the 2013 clip looks down on such villas there; the map has no house at all.
- At 3:06 of MVI_3109 (June 2013, about 18:05) the evening sun comes straight in at 507's loggia. So whatever stood
  in its path stood below the line from the sun (bearing 292.5°, 6.5° up) to the loggia and the big room's window:
  houses whose height the map does not give, made up or not, are kept below that line, roof huts included
  (`SUN_LINE`; 9 houses). The page's checks cast rays from the loggia towards the sun and find nothing in the way.
- Built after 2012 and left out: Dolce, Golden Armor, Lancaster, Metropolis, Capital Place and others in `LATER`;
  the office block by ngõ 19 Liễu Giai (OSM 698273211), not in the picture of 13/6/2013, and the footprint traced
  over it; in its place the estate blocks the stair's frame shows (`KNOWN`).
- Lotte Center, by its dates (no picture of each year): work began in October 2009; 2010 and 2011 a fenced pit with
  its cranes, nothing above the fence; its 19th storey in the first week of June 2012 (VIR, 13/6/2012) — the page
  shows mid-June, so nineteen floors over the podium; the 30th by September 2012; topped out July 2013; opened
  2 September 2014. The scaffolded shapes are a likeness. Checked by the page (`towerTop`).

## The schools (`schools.js`)

- **Nguyễn Bá Ngọc** (18 ngõ 294 Đội Cấn, by the đình of Kim Mã Thượng): the gate — two yellow posts under a green
  board with the school's name at the end of the lane — and the two white posts at the lane's mouth on Đội Cấn are
  from his 2014 photographs. The school building and the đình: the map and the traced roofs. The trees of the yard:
  the crowns of 2013 (their kinds a guess). Its floors, the flag, the wall: guesses.
- **Thống Nhất** (42 ngõ 210 Đội Cấn; on the 2026 map the second site of THCS Ngọc Hà): the grounds and the three
  buildings are the map's; the trees are the crowns of 2013; the gate's place on the lane and its colours, the trees'
  kinds: guesses (no photograph).
