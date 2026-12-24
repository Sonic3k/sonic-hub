# How Văn Miếu is made

Everything the page fetches of the temple is made here and written to `places/ha-noi/world/b/`. The scripts expect to lie in `/home/claude/vm/make` (their paths say so), beside `/home/claude/vm/rt` (the tracer: `places/van-bao-507/data/rt`,
Embree 4, OIDN), and `pip install embreex oidn mapbox_earcut shapely opencv-python-headless pillow pycairo scikit-image fast-simplification`.

| script | what |
|---|---|
| `vmtex.py`, `vmtex2.py` | the pictures walls, roofs, tiles, boards and cloth wear, all drawn, → `tex/`; the Han letters with an open font (LXGW WenKai TC) |
| `hat.py` | the grain of what is fired, cut or plastered (pores, grit, hairlines, knocked-off edges), laid over those pictures; their mean stays, and with it the light that was traced with them |
| `hoavan.py`, `hoavan2.py` | carvings drawn as ridges with a rounded back, turned into gold on lacquer, openwork, stone: whole sheets of them (altars, shrines, boards, couplets, robes, steles, porcelain, flowers), and `CELL`: what lies where on a sheet |
| `khac.py`, `hinh.py` | carving: fields of distance added and cut away, turned into triangles, thinned; the statues, cranes, tortoises, the dragons of the ridges, the beasts of the pillars |
| `vmats.py` | the materials: picture, size of its tile, gloss |
| `kit.py`, `tk.py` | shapes laid down one by one; the parts a Vietnamese temple is put together from (roofs with raised corners, brackets, dragons, rails, steles on tortoises), on the temple's own axes |
| `temple.py`, `site_.py` | the buildings; the whole ground: `core` (all the years), `hoc` (the last court from 10/2000), `dung` (while it was built) |
| `noi.py` | what stands in the halls, and the steles: three sets of their own, fetched when he is near (`do_`, `hocdo`, `biada`), and the four bronzes of 2003 (`hoctuong`) |
| `thunoi.py` | a picture traced straight from the makers, before anything is baked |
| `vuon.py`, `bay.py`, `he.py`, `rao.py`, `xe.py` | the garden and the lake by their years; what was set out in the courts and on feast days; the pavements up to the walls; the metro's hoarding; parked cars |
| `cay.py`, `cay.json`, `canh.py`, `sq.py` | the trees; the houses and trees round it as they shade it, read from the city's own squares |
| `bake.py <set> <hours> <spp>` | one set (`PHONG`: the rooms whose lacquer, gold and bronze return what stands round them), its light traced among all that stands round it that year → `<set>.glow`, `<set>-<hour>.glow`, `.webp`; `chain.sh <sets>` one after another; `chinh.py` multiplies light already traced |
| `vien.py` | the texels beside a strong edge on a page of light (a strip of sun on the floor of a dark hall): cleaning leaves them black or teal, here they take the dark behind them. `bake.py` does it to every page it writes |
| `matnhin.py <hours>` | how far an eye opens in each room (`EYES`, `TOI` in `bake.py`) reckoned anew and written into the heads of `vm-<hour>.glow`, the light left as it is |
| `pho.py` | the light of the streets as the city reckons it, and their lamps: a pavement goes on over the temple's edge without a step |
| `walk.c`, `walk.py` | the net he walks on, read off the shapes, a layer a set → `vm-di.bin` |
| `xuat.py` | what is ready → `world/b/`, with the pictures, the net, the trees |
| `matpho.py`, `pho2.py`, `fronts_.py` | panoramas laid flat on the fronts of the four streets (only to look at); the houses one by one → `places/ha-noi/fronts.js` |
| `lap_.py` | small houses by dice where the map has none, east of the lake → `places/ha-noi/fill.js` |

A picture that is only drawn finer (`vmtex.py <name>`), or laid at another scale (`python3 bake.py vm sang 1 --shapes`), needs no new light. To change a shape: the maker, `python3 bake.py <its set> sang,chieu,toi 26` (vm: 25 minutes on two cores, vm-hoc 8, the others 1 to 4), `python3 walk.py` if he could bump into it, `python3 xuat.py`, `node build.mjs`, `node places/ha-noi/checks-van-mieu.mjs`.
