# The ice-cream hall at 35 Tràng Tiền, 2008–2018 — what it rests on

Built in December 2026. Metres: x to the left as one walks in, z into the hall, y up; the origin in the middle of the front, on the floor. The plan is drawn at the head of `plan.js`.

## Sources

| What | What it gave |
|---|---|
| His own pictures of the hall and of the street before it, 2012 | the green boards, the queue |
| Dated pictures of others (Flickr 2008, 2009, 2010, 2012–2018), to look at only | the hall, the counter, the cone stall at the side, the front, phase by phase |
| tuoitre.vn/doc-dao-kem-trang-tien-385824.htm (2010) | motorbikes ridden straight in, eating astride |
| znews.vn/phong-cach-viet-nam-la-an-tren-xe-may-post526309.html (2014) | the hall full of motorbikes, its walls and roof |
| vnexpress.net/ky-uc-hieu-kem-35-trang-tien-qua-ong-kinh-nguoi-khach-nhat-5120659.html | the front in 2008 and in the 2010s |
| 24hmoney.vn, baophapluat.vn (2020) | the company bought in 2008; the great refit is of May–June 2020, so it is not shown |
| OpenStreetMap | the plot |

## The phases

| Phase | Shown by | What |
|---|---|---|
| 2008–2009 | pictures of 2008 and 2009 | letters of many colours on white, blue posts, white ribbed steel walls, red lanterns, a room with tables behind white lattice |
| 2010–February 2012 | June 2010 and after | yellow and green stripes at the front; the side open, with a stall for cones and vines over it |
| March 2012–2015 | March 2012 (his), 2014, September 2015 | lime-green boards with maroon letters, the ice creams drawn on them, boxes stacked behind the counter |
| 2016–2018 | 2016, 2017–2018 | the board in red and green; the queue of the weekends on foot |

A boundary is the first picture of the new look, not the day it was put up.

## What is guessed

The hall's measures (from the plot, the motorbikes and the floor tiles), what lies behind the counter, the room behind the pillars at the side since 2010, the houses across the street as they show from inside, the hour's lamps.
Boards carry the hall's own words in plain letters; no logo, no packaging, nobody's face.

## Shapes and light

`data/make/kem.py`, `pics_kem.py`, `bake_kem.py` (`python3 bake_kem.py out phases hours`), `solids_kem.py`; read by `engine/rooms.js`. Its front on the street is `kem()` in `places/ha-noi/data/bo-ho/make/fronts.py`, which shows, in the opening, a picture taken of this hall in each phase. `node places/kem-trang-tien/checks.mjs`.
