# The streets of Hà Nội: how they are made

The page draws the city out of numbers: footprints, heights, streets, trees, in squares of 200 m (`world/ha-noi/city/sq/`, 4 x 4 of
them a file). `engine/city/work.js` makes houses of them in a Worker, by the rules in `places/ha-noi/rules.js`, from the parts of a
kit (`kit.*`). These scripts write the numbers and the kit. They ran in `/home/claude/hn/make` beside the estate's own
(`places/van-bao-507/data/make`: `kit.py`, `mats.py`, `glowpack.py`, the path tracer in `data/rt`); the paths in them say so.

## What it rests on

| what | from | leave to use |
|---|---|---|
| streets, alleys, names, water, parks, single trees | OpenStreetMap, 20.950-21.100 N, 105.740-105.890 E, December 2026 (`capture.py`, `base.py`) | © OpenStreetMap contributors, ODbL |
| footprints of 424,351 houses | Overture Maps 2026-12: Google Open Buildings, Microsoft ML Buildings, OpenStreetMap | CC BY 4.0, ODbL, ODbL |
| how high everything stood in the middle of 2016, every 2 m | Google Open Buildings 2.5D Temporal | CC BY 4.0 |

The heights end at 99 m. The city stands as of **June 2013**; the footprints and heights are later: what was built since then has to be taken
out by name (`YEARS` below), and what has been pulled down since is missing.

## In what order

```
python3 roads.py        # the map's ways → smooth middle lines with widths and kinds; Vạn Bảo laid on the street as the estate has it → out/roads.pkl
python3 houses.py       # footprints + heights → out/houses.npz;  python3 fill.py: houses the heights show and no footprint has → houses2.npz
python3 giveway.py      # (in the estate's make) which ground stays the estate's → out/estate.pkl
python3 fronts.py       # what stands along every way, on both sides, every few metres → out/fronts.pkl
python3 lots.py         # rows cut into the narrow lots they are, each with its height; which side looks on a street, an alley, a neighbour; what kind of house → out/lots.pkl
python3 seen.py         # which houses show from any street at all (c/seen.c) → out/seen.npy
python3 tiles.py ../cityall -7600,-7600,7600,7600      # the squares: ground (roadway, walks, alleys, medians, water, green), houses, ways, trees, poles
python3 pack.py ../cityall ../city                      # the same, written small (10 cm; steps from corner to corner)
python3 far.py          # the city beyond the squares: roofscape of 50 m, towers → kit/far.bin
python3 kitbake.py      # the kit: every part's picture from straight before it, and its shapes with their light;  --pics: the pictures only
python3 boards.py; python3 groundtex.py; python3 trees.py; ../web2/pack.sh    # boards, ground, trees; all laid into city/
```

A whole run takes some 25 minutes on two cores, the kit another ten the first time (its parts are kept in `kit/part/`).
`frame.py` turns latitude and longitude into the region's metres and back (`ll2f`, `f2ll`).

## What the scripts guess

- **Which face a house has.** The map gives an outline and a height, no picture. A kind (`lots.py`: tube house, block of flats, office, school or office
  of state, shed, tower, old quarter, temple) comes from size, height, the ground it stands on and the map's own words; its face, paint and shop
  are thrown like dice by `rules.js`, the same every time. A street of its own habits has a row in `rows.js`, with what says so.
- **Lots.** A footprint that spans several houses is cut into lots of 3.7 to 4.7 m along its street, each as high as the net of heights has it there.
- **Trees.** The streets known for a kind have it (`stands.py`: `SPECIES`); the rest is drawn by the width of the pavement.
- **Boards** say what is sold and nothing else: no shop's name, no telephone.
