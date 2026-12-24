# Four streets, front by front, from 2000 to 2017

Phan Đình Phùng, Quán Thánh, Cửa Bắc and Hoàng Diệu are not guessed by kind as the rest of the city is: every house and wall along
them that a picture shows is written down here, one file a street, with the years it stood. `make/drawn.py` lays them into the city's
squares (`world/ha-noi/city/drawn.json`), and the page's worker builds them in place of what the city had guessed there
(`engine/city/work.js`: `drawing`, `redrawn`, `asWritten`).

## What it was read from

None of these pictures is kept in the repository.

- **All-round pictures of the four streets** (Google, 1 and 4/2017 for all of them, 9 and 10/2014 for three): the fronts were laid out straight at the houses' own
  distance from the street's middle, and widths, floors, heights, colours and what is at a house's foot read off them metre by metre.
- **Pictures from the air** (Google Earth, historical imagery: 30/3/2000, 5/11/2002, 24/5/2004, 13/10/2008 for the north-east only, 22/6/2009, 9/2/2010, 19/6/2012 for the eastern half,
  3/11/2013 but for the south-east, 1/6/2017), the streets laid out straight from above, a row a day: which roof is there on which day.
- **The city's own data** (../README.md): where the building line runs, how deep the lots are.

## How sure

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
