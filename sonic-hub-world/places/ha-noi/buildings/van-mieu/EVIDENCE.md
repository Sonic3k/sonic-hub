# Văn Miếu – Quốc Tử Giám, 2000–2018: what rests on what

The temple with Vườn Giám and Hồ Văn, and the four streets round it. Nothing here is a photograph: every picture a wall or a roof wears was drawn (`data/make/vmtex.py`, `vmtex2.py`). Photographs,
panoramas and views from the air were looked at and measured; none is in the repository. Coordinates: metres on the temple's own axes, u east and v north of the middle of the great gate (`axes` in `index.js`).

## Where things stand, how big they are

| what | from |
|---|---|
| the walls, courts, wells, halls in plan | OpenStreetMap, laid over views from the air of 2000–2021 (some thirty dates), turned 6.9° |
| the great gate, the four pillars, Khuê Văn Các | photographs of 1999–2018 laid beside the model from the same spot; the gate's upper floor is .497 of its width in them, .517 in the model; its height .90 and .897 |
| the stele houses: eight, and two pavilions between; 82 steles, 41 on either side | counted in panoramas of 3/2018; built 1994 (RFA). The lines cut into each stone are not copied |
| the halls inside (Đại Bái, Thượng Điện, Tiền đường, Hậu đường and its upper floor) | panoramas taken inside in 3/2018. Statues and altars are plain shapes in the right place and colour. How many steps the two stairs have: guessed |
| trees: 323 | crowns in the views from the air, trunks in panoramas; kinds by their look. They stand the same all the years |

## What changed, and when

`index.js` has the sets and their dates. A change between two pictures is put between them; whose day is known says so.

| what | from when | what says so |
|---|---|---|
| Thái Học: a building site | up to 9/2000 | begun 1999, finished 2000 (VietnamPlus post1146246, Tuổi Trẻ 327456); the view from the air of 30/3/2000 has foundations and scaffolding. The site's details: guessed |
| Vườn Giám: a pond in the shape of a star, no pavilion | 2000 | from the air, 30/3/2000 |
| … the pond dry, an octagonal pavilion | 2001–2006 | from the air, 5/11/2002 |
| … a round bed, two ponds with rocks | 2007–2008 | from the air, 13/10/2008 |
| … the bed clipped as a star | 2009 on | from the air, 22/6/2009 and every one after |
| Hồ Văn: earth banks, wild | up to 2006 | from the air, 2000–2002; Nhân Dân 741233, Văn Hóa 85980, Đại Đoàn Kết 10243421 |
| … a stone bank, two lawns | 2007–2016 | from the air, 10/2008 to 8/12/2016 |
| … paved all round | 2017 on | from the air, 29/5/2017 |
| the great court: a block of stone with clay figures | up to 2006 | a photograph of 4/2005 |
| … three big jars, two cranes clipped of shrubs | 2007–2010 | photographs of 8 and 10/2007 |
| … a bronze urn between the cranes | 2011–2014 | photographs of 1/2012 to 8/2014 |
| … empty but for boards and easels | 2015 on | photographs of 2017, panoramas of 3/2018 |
| red ropes and carpet before the stele houses | 2011–2014 | photographs of 12/2011; VietNamNet 145371 |
| wooden lattice rails, the roofs laid anew | 2015 on | VietnamPlus post303929 (1/2015); photographs of 9/2015 |
| calligraphers along the wall on Phố Văn Miếu | each New Year up to 2013 | photographs of 3/2/2011; VnExpress 2942297, 3147588, Tuổi Trẻ 591675, Thanh Tra 22/1/2014. For the years before 2011: guessed to have been the same |
| … round Hồ Văn | each New Year from 2014 | the same papers |
| the book of flowers before the gate | New Year 2013 | photographs of 15/2/2013 |
| cars parked aslant along the wall | 2007 on | panoramas of 10/2014 and 10/2018; the first year is guessed |
| the metro's hoarding on Phố Quốc Tử Giám | 5/2018 on | Street View of 10/2018; not there on 20/3/2018; the month is guessed |

## The streets

- **The houses across the street**, 142 of them, one by one: `../../fronts.js` (its head says how it is read), made by `data/make/fronts_.py`. Panoramas of 9–10/2014, 1–7/2017, 3 and 10/2018 were laid flat on each front
  (`matpho.py`): storeys, paint, windows, the head, what is sold. No shop's name is kept. What a front was before 2014 no picture at hand shows house by house: the first years' are guessed.
- **The block east of Hồ Văn** has no house at all in the map the region is made from; the views from the air show it packed with small ones. 418 stand in for them, by dice, along lanes of two metres (`../../fill.js`, `data/make/lap_.py`): every single one is guessed.
- **The pavements** from the city's own up to the walls (`data/make/he.py`) carry on the tiles the city has in each street.
- **What drives by** follows the year (`engine/city/traffic.js`: `YEARS`): bicycles and motorbikes by Hà Nội's own count of trips (HAIDEP, JICA 2007: 1995 and 2005), 2018 off the pictures; no helmets before 15/12/2007, the day of the law.
- Trees, poles, lamps, crossings along the streets are those of the city's June 2013, all the years.

## Light

Traced with everything round it (`data/make/bake.py`), at the three hours of the region, on the scale of the city's own (`places/ha-noi/hours.js`), so that a pavement goes on over the seam without a step. The light that falls on the trees is
reckoned from how close they stand (`data/make/xuat.py`).
