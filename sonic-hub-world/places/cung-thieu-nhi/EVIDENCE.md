# Cung Thiếu nhi Hà Nội, 1999–2014 — what it rests on

Built in December 2026. One state: the house as it stood until the works that began in the middle of November 2015. Metres: x east along the corridor, z south, y up from the third floor. The plan is drawn at the head of `plan.js`.

## Sources

| What | What it gave |
|---|---|
| His own journal in the hub | the summer of 1999: over from the grandmother's house to the palace, drawing first, then table tennis |
| tapchikientruc.com.vn, *Cung Thiếu nhi Hà Nội, một di sản kiến trúc hiện đại…* | designed in 1974, finished in 1976, architect Lê Văn Lân; the plan of the second floor, the site plan, a section |
| tiasang.com.vn/nhung-duong-net-kien-truc-hien-dai-cua-ha-noi-sau-chien-tranh-5123781.html | the screen of pierced concrete, the open ground floor, the stairs from the yard |
| vietnamplus.vn/…-post1144027.vnp, dantri.com.vn, daidoanket.vn, kenh14.vn | rooms, corridors and stairs from inside; the works of 2015; drawing classes in a row along the third floor, lessons on the tiled terrace of the second |
| Dated pictures of others (Flickr 2005, 2006), to look at only | the yard, the merry-go-round, the gate and the colours before 2015 |
| OpenStreetMap | the outlines of the main house, the theatre and the villa |

## Built

The yard, the gate, the main house, the theatre, the villa, the flights up to the terrace of the second floor (`palace()` in `places/ha-noi/data/bo-ho/make/fronts.py`); inside, the hall behind the terrace door, the stair behind the pierced screen, the corridor of the third floor, one drawing room, one room for table tennis.

## What is guessed

- **What stood in the rooms in 1999.** That there was a drawing class and table tennis he wrote down; easels, still life, benches, tables, boards, cups are of the kind such rooms had. That both lay on this corridor is a guess.
- Which doors were open; the other rooms stay shut. The number and width of the bays follow the published plan, their depth the outline on the map.
- The machines in the yard: their kinds from the pictures of 2005 and 2006, their places by eye.
- 2000–2004 is built as the pictures of 2005 show it.

## Shapes and light

`data/make/cung.py`, `pics_cung.py`, `bake_cung.py`, `solids_cung.py`; read by `engine/rooms.js`. What shows through the windows are pictures taken of the city itself (`places/ha-noi`). `node places/cung-thieu-nhi/checks.mjs` walks from the terrace door to both rooms.
