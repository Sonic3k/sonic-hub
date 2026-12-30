# The landmarks

`places/ha-noi/buildings/moc-ba-dinh` stands them in the city; here is what makes their shapes and their light (`places/ha-noi/world/b/`: `cb*`, `nt*`, `bn*`, `qt*`, `ls*`, `qh*`, `nl*`), over the
school's helpers (`places/phan-dinh-phung/data/make`: `sk.py`, `smats.py`, `glowpack.py`) and the flat's kit and tracer.

| set | what | outline | faces and heights | when |
|---|---|---|---|---|
| `cb`, `cb-lau` | the citadel's north gate, 1805, and the pavilion on it | map | seen from the street in 1/2017: the arch in its frame of dressed stone, the tablet, two holes shot in 1882, the balustrade; the pavilion mostly guessed under its two roofs | no pavilion on 30/3/2000, there on 5/11/2002 |
| `nt` | the church of Cửa Bắc, 1931 | map, with its tower and lantern | the street side seen in 1/2017 through the trees; heights by the angle they were seen at: ridge 21 m, lantern 32 m (± 2 m), bell tower 38 m (± 4 m, its head guessed); the north side is plain, no picture of it | the same in all years |
| `bn`, `bn-nau`, `bn-trang`, `bn-kem` | the water tower at Hàng Đậu, 1894: eighteen bays, three storeys of windows | map | seen in 1/2017; walls to 17.5 m by angle, top 21 m (map) | its roof brown until 9/2/2010, white on 19/6/2012, cream from 3/11/2013 (from the air) |
| `qt`, `qt-tuong` | the front of the Quán Thánh temple: four pillars, the gate with the bell over it, the openwork wall | map | the wall seen in 1/2017; gate and pillars seen from afar, their detail guessed | the same in all years |
| `ls` | the monument in Bắc Sơn, on the block between the street's two roadways | from the air: the platform and its steps, the beds, the wall along Hoàng Diệu, each to half a metre, on the map's block | seen in 1/2017 from the street, 96 m off | the same in all years |
| `nl` | Nhà thờ Lớn, 1886, with its nine steps, the light railing at their foot, the gates on either side, and the garden with Our Lady before it | map: the church and the garden's oval; its axis turned by half a degree to stand as Google's picture has it | the front solved from four photographs at once (29/8/2010, 9/2013, two of 1 and 2/2017): every line of it to 0.3 m, towers 31.3 m over the street, the cross 25.4, the clock 19.75, the rose 12.45; the towers' own sides like their front; the long body from one photograph taken from a tall house and the map (roofs ± 1.5 m), the low parts behind it guessed; the garden's balls, beds and mast from 1/2017, Our Lady's figure from photographs, much simplified | the same in all years, its stone black with soot as in all four |
| `nl-hoa` | nine white boxes of flowers along the street | 1/2017 | seen in 1/2017 | since when is a guess: from 2014 here |
| `qh-cu`, `qh-xay`, `qh` | the hall of Ba Đình; the National Assembly going up; done | from the air; map | the hall: a plain block, its face guessed; the new house seen over the monument in 1/2017, heights from the map | the hall stands on 24/5/2004 and was pulled down in 2008; the new house was begun on 12/10/2009, raw to its roof on 3/11/2013, opened on 20/10/2014. 2012: a guess |
| `an-cu`, `an-moi` | the English school's house at the head of Vạn Bảo (2 Vạn Bảo): white with bands of rose tiles and its boards on the old fence; orange with a red-brown head, a hoarding with boards | the front solved from pictures of 30/5/2009, 11/10/2014 and 10/3/2018, footprint from the map | five storeys, the round corner of glass, the stair tower; what its boards say is made up (no name, no number) | white on 9/2/2010, orange on 19/6/2012: the change is laid at the turn of 2011 to 2012, a guess |
| `anr-cu`, `anr-moi` | its low parts round the yard and the fence on Kim Mã's side | the same | the same; the vehicles in the yard are a guess | as above |
| `dsq` | the forsaken embassy on the other corner: raw blocks with slits, high walls, rusty gates of bars, the wall that bends round into Vạn Bảo | the map; 1/12/2010, 11/10/2014, 10/3/2018 | what is seen from the street; the inside is not made | the same in all years |

```
python3 moctex.py                                                    # the pictures only they wear
python3 moc_see.py out.jpg 'cb+cb-lau:0,2.4,24,0,8,62'               # a quick look, in the thing's own axes
python3 moc_bake.py <sets> sang,chieu,toi 64 <folder> 96             # the light, with the street's lamps near by night (from /tmp/squares.json: ../make/squares.mjs)
python3 moc_ship.py <folder> <repo>/sonic-hub-world/places/ha-noi/world/b [scale set,set,…]    # with sets named, only those are packed; the pictures they share with others are written again too: git checkout those that did not change
```
