# Writes places/south-bay/hueoi.json: the plan of the centre of shops on Inglewood Ave (Vons, Phở Huế Ơi) that hueoi.js
# builds. Everything the map gives is taken from the map (outlines, aisles, which unit is which); what a picture has
# shown is written in by hand below with its source; the rest is laid out by rule and marked GUESSED.
#   cd places/south-bay/data && python3 hueoi_plan.py [out.json]      (default ../hueoi.json; needs node, to read ../../pho-hue-oi/plan.js)
import json, math, sys, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'hueoi.json')
MAP = 'OpenStreetMap'
G = 'GUESSED'
FLYER = 'the centre\'s leasing flyer ("Redondo Beach Plaza", LoopNet; text only)'
def h32(*a): return int(hashlib.md5('|'.join(map(str, a)).encode()).hexdigest()[:8], 16)

# ── the buildings (outlines: the map's ways, to 5 cm) ──
blocks = [
  dict(id='row4051', name='4051 Inglewood Ave', way='307097966', rect=[3053.3, 3184.4, 3093.0, 3203.3], eave=3.45, top=6.3, wall='#d9c6a2', trim='#d99a86', roof='#c9a27e', tile='#cfa47c',
       bay=dict(x0=3068.4, x1=3078.1, out=0.9, top=8.0),
       fronts=[dict(side='s', a=3053.3, b=3093.0, line=3203.3, depth=2.4, walkOut=1.4, band=5.3, pink=[5.05, 5.3], teal=[3.0, 3.6], mansard=1.0, block=1.5,
         pierAt=[[3053.3, 3054.9], [3060.1, 3061.9, 'full'], [3067.0, 3068.4], [3078.1, 3079.5], [3085.6, 3087.0], [3091.6, 3093.0]],
         units=[
         dict(a=3053.3, b=3062.9, glass=[3055.1, 3062.9], edges=[3055.1275, 3055.5455, 3056.8725, 3057.8275, 3059.4715, 3061.0015, 3062.8725], leaf=0.9, sill=0.1, door=3057.35, name='Phở Huế Ơi', sign='PHỞ HUẾ ƠI', sub='VIETNAMESE KITCHEN', letters=True, open=True, suite='101', id='pho-hue-oi'),
         dict(a=3062.9, b=3068.4, name='Tiệm cắt tóc', sign='HAIR SALON', door=3065.6, red=True),
         dict(a=3068.4, b=3078.1, name='Açaí Republic', sign='AÇAÍ REPUBLIC', door=3073.2),
         dict(a=3078.1, b=3082.6, name='Baskin-Robbins', sign='BASKIN-ROBBINS', door=3080.3),
         dict(a=3082.6, b=3093.0, name='The Flame Broiler', sign='THE FLAME BROILER', door=3086.4)])],
       src=MAP + ': outline (way 307097966), five shop nodes along its south side (101 Pho Hue Oi at x 3058.3, the west end; 102 a disused hairdresser; 103 Açaí Republic; 104 Baskin-Robbins; 105 The Flame Broiler). ' + FLYER + ': suites 4051-1 Pho Hue Oi 1,314 sq ft, -2 1,248, -3 Acai Republic 836, -4 Baskin Robbins 827, -5 Flame Broiler 2,100. '
           + "The conductor's survey (BOARD, 30/11: satellite of 29/11/2026, Street View 3/2022 from a panorama in the lot at (3051.6, 3211.8), ±0.3 m): an arcade — piers and the wall above them on z 3203.3, the glass set back to z 3200.9 under a tan soffit at about 3.0 m; unit 101 is the WEST END unit, its glass from x 3055.1 to the party wall at 3062.9 in dark bronze frames, from the west a light of 0.4 m, one of 1.4 m, the door (one glass leaf of about 0.9 m, its middle at x 3057.3, a red neon OPEN and the suite number 101 in the transom), lights of 1.4, 1.3 and 1.6 m (their frames as the worker pho fits them, BOARD 30/11 10:25); the SW corner a pier forward to the arcade's line, x 3053.3…3054.9, a paler cream panel up to the parapet on a base of split-face tan block about 1.5 m high, a diamond of teal glass tile at about 3.6 m; a pier of the same block at x 3060.1…3061.9 (block to its full height: the stone-faced pier of his IMG_7779, pho); over the arcade a band of teal glass tile y 3.0…3.6, then the tan wall with the name in grey letters about 0.6 m high over a grey bar with VIETNAMESE KITCHEN in red, some 4.3 m long, centred on the unit at about y 4.6, a salmon-pink band under the eave, a mansard of pale clay barrel tile, the parapet at about 6.3 m; the other units, west to east, a hairdresser's (red sign), the arched taller bay (Açaí Republic, x 3068…3078, hip-roofed), an ice-cream shop, a grill, with the same stucco, band, mansard and block piers. "
           + G + ': the widths of units 102–105 (from the flyer\'s areas at the row\'s depth and the map\'s nodes), the piers east of 3062 (spaced as the two seen), the teal band east of unit 101, the hairdresser\'s name (none known: "HAIR SALON"), the bay\'s height, every height not given above'),
  dict(id='vons', name='Vons · 4001 Inglewood Ave', way='132911359',
       outline=[[2972.1, 3277.5], [3043.7, 3277.8], [3043.7, 3283.5], [3053.8, 3283.5], [3054.5, 3350.3], [3029.9, 3350.6], [3029.9, 3361.3], [3000.3, 3361.2], [3000.3, 3367.8], [2993.3, 3367.8], [2985.1, 3363.1], [2985.0, 3357.3], [2980.1, 3357.3], [2963.3, 3345.0], [2963.4, 3339.0], [2957.5, 3339.0], [2957.8, 3285.1], [2960.6, 3285.1], [2960.6, 3278.8], [2972.1, 3278.8]],
       eave=4.2, top=8.2, wall='#e2d5bb', trim='#7d4a36', roof='#a4563c',
       tower=dict(x0=3002.0, x1=3026.0, z0=3277.6, z1=3286.0, top=11.0),
       fronts=[dict(side='n', a=2972.1, b=3043.7, depth=5.0, piers=5.97, stone=False, mansard=1.6, units=[
         dict(a=2972.1, b=2984.0, name='The Salvation Army', sign='THE SALVATION ARMY', door=2976.5, wide=True),
         dict(a=2984.0, b=2989.0, name="Joe's Postal Center", sign='POSTAL CENTER', door=2986.6),
         dict(a=2989.0, b=3032.0, name='Vons', sign='VONS', door=3012.0, wide=True),
         dict(a=3032.0, b=3043.7, name='369 Ramen & Poke', sign='369 RAMEN & POKE', door=3037.9)])],
       src=MAP + ': outline (way 132911359, supermarket), the shops\' nodes along its north side. ' + FLYER + ': Vons 62,109 sq ft, Salvation Army 19,251 (the west part), Joe\'s Postal Center 951, 369 Ramen 1,398 (the east end). His two pictures of 1/10/2022 were taken inside it (the fruit). ' + G + ': heights, colours, the entrance, the covered walk\'s depth, where one shop\'s front ends and the next begins'),
  dict(id='row3901', name='3901 Inglewood Ave', way='132911360', rect=[3053.8, 3276.2, 3075.7, 3354.5], eave=3.6, top=6.2, wall='#dccdb0', trim='#7d4a36', roof='#a4563c',
       fronts=[dict(side='e', a=3280.0, b=3354.5, depth=4.0, piers=5.32, stone=False, mansard=1.5, units=[
         dict(a=3280.0, b=3334.0, name='Petco', sign='PETCO', door=3306.3, wide=True),
         dict(a=3334.0, b=3345.5, name='Mashawi Grill', sign='MASHAWI GRILL', door=3339.9),
         dict(a=3345.5, b=3354.5, name='(cửa hàng)', sign='', door=3350.0)])],
       boards=[dict(side='n', at=3062.0, y=4.6, w=6.0, words='PETCO'), dict(side='n', at=3071.85, y=6.6, w=3.6, h=0.45, words='3901')],
       tower=dict(x0=3068.0, x1=3075.7, z0=3276.2, z1=3283.0, top=10.0, diamond=[3071.85, 5.3]), tileTint='#9eab98',
       nendSrc="the conductor's survey (2) (BOARD 30/11 11:55, Street View 2025): the row's north end stands at the way in's south side, a taller tan tower with the number 3901 and a teal diamond, a grey-green tile mansard. GUESSED: the tower's size and height; NOT BUILT: the cream pier with its diamond on a block base, the white wall with a red stripe and the teal band under it",
       src=MAP + ': outline (way 132911360), two shop nodes. ' + FLYER + ': Petco 12,676 sq ft (most of the row), Mashawi Grill 1,007. His IMG_7779: the pet shop\'s sign on the north end, seen across the lot. ' + G + ': everything else'),
  dict(id='marine2700', name='2700 Marine Ave', way='443437886', rect=[2955.6, 3145.3, 2973.3, 3183.9], eave=3.5, top=5.6, wall='#dccdb0', trim='#7d4a36', roof='#a4563c',
       fronts=[dict(side='e', a=3145.3, b=3183.9, depth=2.0, piers=4.82, stone=False, mansard=1.5, units=[
         dict(a=3145.3, b=3157.6, name='(trống)', sign='', door=3151.0),
         dict(a=3157.6, b=3169.9, name='The Dental Spot', sign='THE DENTAL SPOT', door=3164.4),
         dict(a=3169.9, b=3175.6, name='Maui Teriyaki', sign='MAUI TERIYAKI', door=3171.6),
         dict(a=3175.6, b=3183.9, name='Best Nails', sign='BEST NAILS', door=3180.3)])],
       src=MAP + ': outline (way 443437886, retail, 4 units), four shop nodes along its east side. ' + FLYER + ': 2700-9 2,043 sq ft (to let), -5 Dental Spot 2,051, -3 Maui Teriyaki 934, -1 Best Nails 1,264: at those sizes the covered walk is about 2 m deep. ' + G + ': everything else'),
  dict(id='fuel', name='Trạm xăng', way='307097968', rect=[3065.6, 3148.7, 3075.7, 3170.1], eave=3.4, top=4.3, wall='#ecebe6', trim='#5c6168', roof='#8a8880', flat=True,
       fronts=[dict(side='e', a=3151.0, b=3168.0, depth=0.0, piers=0, stone=False, mansard=0, units=[dict(a=3151.0, b=3168.0, name='Trạm xăng', sign='ARCO', door=3159.5)])],
       src=MAP + ': outline (way 307097968) and the fuel node. ' + G + ': everything else'),
  dict(id='recycling', name='Recycling', way='443437643', outline=[[3034.0, 3393.0], [3030.9, 3396.8], [3025.1, 3392.2], [3028.2, 3388.4]], eave=3.0, top=3.2, wall='#c9cdd0', trim='#5c6168', roof='#8a8880', flat=True, fronts=[],
       src=MAP + ': outline (way 443437643, a recycling centre). ' + G + ': everything else'),
  dict(id='burger', name='In-N-Out Burger · 3801 Inglewood Ave', way='238276903', rect=[3060.1, 3393.8, 3075.3, 3417.2], eave=3.6, top=5.0, wall='#f1eee6', trim='#8a8880', roof='#a4563c',
       fronts=[dict(side='e', a=3396.0, b=3415.0, depth=0.0, piers=0, stone=False, mansard=1.2, units=[dict(a=3396.0, b=3415.0, name='In-N-Out Burger', sign='IN-N-OUT BURGER', door=3404.0)])],
       src=MAP + ': outline (way 238276903, simplified to its box), the drive-through lane round it (not driven). ' + G + ': everything else; none of the chain\'s own look'),
]
for b in blocks:
    if 'rect' in b: x0, z0, x1, z1 = b['rect']; b['outline'] = [[x0, z0], [x1, z0], [x1, z1], [x0, z1]]
canopy = dict(rect=[3085.3, 3150.7, 3094.2, 3167.2], under=4.6, top=5.5, posts=[[3087.0, 3153.2], [3092.5, 3153.2], [3087.0, 3164.7], [3092.5, 3164.7]], pumps=[[3089.75, 3154.8], [3089.75, 3159.0], [3089.75, 3163.2]],
              src=MAP + ': outline (way 307097967, a roof). ' + G + ': its posts and pumps')

# ── the lot: aisles from the map; the rows of stalls along them by rule ──
aisles = {
  '307097975': [[2985.2, 3154.5], [3001.5, 3154.7], [3022.2, 3155.1], [3046.0, 3155.4]],
  '307097970': [[3022.2, 3155.1], [3023.2, 3266.9]],
  '307097973': [[3002.6, 3267.3], [3001.5, 3154.7]],
  '307097978': [[2985.0, 3190.1], [2964.8, 3190.2], [2964.5, 3268.0], [2984.4, 3267.7]],
  '307097971': [[3062.0, 3214.7], [3062.1, 3266.1]],
  '307097981': [[3045.9, 3214.8], [3062.0, 3214.7], [3082.5, 3214.6], [3082.8, 3265.8], [3083.3, 3360.5], [3083.4, 3370.9]],
  '1319120224': [[3083.4, 3370.9], [3083.6, 3383.3], [3083.8, 3393.4], [3084.3, 3427.1], [3082.0, 3435.6]],
  '307097972': [[3064.3, 3383.4], [3074.1, 3383.3], [3083.6, 3383.3]],
}
drives = {
  '307097969': [[2985.5, 3126.4], [2985.2, 3154.5], [2985.0, 3190.1], [2984.4, 3267.7], [3002.6, 3267.3], [3023.2, 3266.9], [3045.9, 3266.5], [3062.1, 3266.1], [3082.8, 3265.8], [3089.4, 3265.6], [3093.8, 3265.5], [3111.1, 3265.2]],
  '307097977': [[3046.2, 3127.1], [3046.0, 3155.4], [3045.9, 3214.8], [3045.9, 3266.5]],
  '307097974': [[3111.6, 3360.2], [3096.7, 3360.5], [3083.3, 3360.5], [3050.6, 3360.7], [3048.9, 3361.1], [3047.6, 3362.1], [3040.1, 3368.5], [3016.8, 3368.9]],
}
HALF, DEPTH, WIDE = 3.75, 5.5, 2.75          # half an aisle, a stall's depth, its width (24 ft aisle + 18 ft stalls of 9 ft): the rule; a picture corrects it
solid = [b['rect'] if 'rect' in b else [min(p[0] for p in b['outline']), min(p[1] for p in b['outline']), max(p[0] for p in b['outline']), max(p[1] for p in b['outline'])] for b in blocks] + [canopy['rect']]
LOT = [[2954.6, 3143.3], [3095.6, 3143.3], [3095.6, 3184.6], [3092.5, 3184.6], [3092.4, 3371.0], [3092.0, 3434.8], [3086.6, 3442.7], [3053.4, 3417.7], [2954.2, 3342.7]]
def inside(poly, x, z):
    ins = False
    for (x0, z0), (x1, z1) in zip(poly, poly[1:] + poly[:1]):
        if (z0 > z) != (z1 > z) and x < x0 + (z - z0) / (z1 - z0) * (x1 - x0): ins = not ins
    return ins
def segd(p, a, b):
    ax, az = a; bx, bz = b; L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9; t = max(0, min(1, ((p[0] - ax) * (bx - ax) + (p[1] - az) * (bz - az)) / L2))
    return math.hypot(ax + (bx - ax) * t - p[0], az + (bz - az) * t - p[1])
ways = [(k, v) for k, v in list(aisles.items()) + list(drives.items())]
def free(x, z, own, pad=0.3):
    if not inside(LOT, x, z): return False
    if any(r[0] - pad < x < r[2] + pad and r[1] - pad < z < r[3] + pad for r in solid): return False
    for k, line in ways:
        if k == own: continue
        if any(segd((x, z), a, b) < HALF - 0.4 for a, b in zip(line, line[1:])): return False
    return True
rows = []                                    # each: where its first stall's middle is, the step to the next, how many, which way the noses point (radians as a route's: atan2(dz, dx))
for aid, line in aisles.items():
    for a, b in zip(line, line[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); rt = (-u[1], u[0])
        for side in (1, -1):
            run = []; d = HALF + WIDE / 2 if True else 0
            n = int((L - 2 * 1.0) // WIDE); d0 = (L - n * WIDE) / 2 + WIDE / 2
            for k in range(n):
                d = d0 + k * WIDE; cx = a[0] + u[0] * d + rt[0] * side * (HALF + DEPTH / 2); cz = a[1] + u[1] * d + rt[1] * side * (HALF + DEPTH / 2)
                hx = a[0] + u[0] * d + rt[0] * side * (HALF + DEPTH - 0.3); hz = a[1] + u[1] * d + rt[1] * side * (HALF + DEPTH - 0.3)
                ok = free(cx, cz, aid) and free(hx, hz, aid) and all(segd((cx, cz), p, q) > HALF + 0.2 for p, q in zip(line, line[1:]) if (p, q) != (a, b))
                if ok: run.append((cx, cz))
                elif run: rows.append((aid, run, u, rt, side)); run = []
            if run: rows.append((aid, run, u, rt, side))
out_rows = []
for aid, run, u, rt, side in rows:
    if len(run) < 2: continue
    out_rows.append(dict(aisle=aid, at=[round(run[0][0], 2), round(run[0][1], 2)], step=[round(u[0] * WIDE, 3), round(u[1] * WIDE, 3)], n=len(run), nose=round(math.atan2(rt[1] * side, rt[0] * side), 4), depth=DEPTH, width=WIDE))
# stalls of two rows that overlap (two aisles too near each other): the later row gives way
taken = set(); keep = []
for r in out_rows:
    cells = [(round((r['at'][0] + r['step'][0] * k) / 1.6), round((r['at'][1] + r['step'][1] * k) / 1.6)) for k in range(r['n'])]
    if sum(c in taken for c in cells) > 0.3 * len(cells): continue
    taken |= set(cells); keep.append(r)
out_rows = keep
# ── the front of Phở Huế Ơi: ONE set of numbers for this site and for the place behind its door — read from the place's
#    own plan (places/pho-hue-oi/plan.js: FRONT, DOOR, DOOR_WORLD, WORLD, OUT.piers, OUT.umbrellas) ──
import subprocess, os
_MOD = os.path.normpath(os.path.join(HERE, '..', '..', '..'))                     # (the module: places/pho-hue-oi/plan.js is read from it)
PHO = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', "const m = await import('./places/pho-hue-oi/plan.js'); console.log(JSON.stringify({ F: m.FRONT, D: m.DOOR, DW: m.DOOR_WORLD, W: m.WORLD, G: m.GLASS_Z, piers: m.OUT.piers, umb: m.OUT.umbrellas }))"], cwd=_MOD))
_wx = PHO['W']['x']; _m = PHO['F']['mull']; _L = PHO['F']['lights']
EDGES = sorted({round(_wx + v, 4) for l in _L for v in (l[0] - _m / 2, l[1] + _m / 2)})        # the frames' middles, west to east (the door's jambs among them)
PSRC = 'the worker pho\'s plan (places/pho-hue-oi/plan.js, read by this script): '
u101 = blocks[0]['fronts'][0]['units'][0]
u101.update(glass=[round(_wx + PHO['F']['x0'], 3), round(EDGES[-1], 3)], edges=EDGES, leaf=round(PHO['D']['x1'] - PHO['D']['x0'], 3), sill=PHO['F']['sill'], transom=PHO['F']['transom'], head=PHO['F']['head'],
            door=round(PHO['DW']['x'], 3), src=PSRC + 'the lights, the door and its leaf, the sill, transom and head heights, as that place draws them')
_pi = [[round(_wx + p['x0'], 2), round(_wx + p['x1'], 2)] for p in PHO['piers']]
blocks[0]['fronts'][0]['pierAt'][:3] = [_pi[0], _pi[1] + ['full'], _pi[2]]          # (… and the third, on the party line of 102 and 103: GUESSED, as that plan says)          # (the corner pier; the pier on the party line, x 3061.9…3063.7 — pho's measure from his IMG_7779, BOARD 11:40)
blocks[0]['src'] += ' The pier between units 101 and 102 stands on their party line, x 3061.9…3063.7 (' + PSRC + 'OUT.piers; BOARD 11:40); the third (x 3067.5…3069.3) is GUESSED by the same reasoning, on the party line of 102 and 103 (x 3068.4), and read from that plan too.'
DOOR = round(PHO['DW']['x'], 3); GLASS = PHO['G']

# ── the lot, as the conductor saw it (BOARD 30/11 11:55, "SEEN for hueoi (2)": satellite of 30/11/2026 at 13.9 px/m,
#    ±0.3 m; Street View 2025 from Inglewood Ave) over the rule's rows ──
SV = "the conductor's survey (BOARD 30/11 03:50: satellite of 29/11/2026, Street View 3/2022)"
SV2 = "the conductor's survey (2) (BOARD 30/11 11:55: satellite of 30/11/2026, Street View 2025)"
COLS_END = 3257.6                                       # the three columns run unbroken from their north heads to here
out_rows = [r for r in out_rows if not (r['aisle'] == '307097981' and abs(r['nose'] + math.pi / 2) < 0.1 and 3203 < r['at'][1] < 3212)]
out_rows = [r for r in out_rows if not (r['aisle'] == '307097981' and abs(r['step'][0]) < 0.5 and r['at'][0] > 3086 and r['at'][1] < 3260)]
out_rows = [r for r in out_rows if not (abs(r['step'][1]) < 0.5 and 3060 < r['at'][0] < 3093 and 3212 < r['at'][1] < 3226)]   # (no row across the middle column's north head: its island is there)
out_rows = [r for r in out_rows if not (3070 < r['at'][0] < 3082 and 3268 < r['at'][1] < 3278)]   # (none on the corner of the row at 3901: its planter)   # (the east column: laid below as seen)
def clip_columns(rows):                                 # the columns before the row at 4051 end at z 3257.6: the cross aisle and the way in lie south of them
    out = []
    for r in rows:
        if abs(r['step'][0]) > 0.5 or not (3040 < r['at'][0] < 3093) or r['at'][1] > 3262: out.append(r); continue
        cells = [(r['at'][0] + r['step'][0] * k, r['at'][1] + r['step'][1] * k) for k in range(r['n'])]
        north = 3220.2 if 3060 < r['at'][0] < 3080 else 0.0      # (the middle column begins behind its island)
        keep_ = [c for c in cells if c[1] + 1.38 <= COLS_END and c[1] - 1.38 >= north]
        if len(keep_) >= 2: out.append(dict(r, at=[round(keep_[0][0], 2), round(keep_[0][1], 2)], n=len(keep_), src=SV2 + ': the column runs unbroken to z 3257.6'))
    return out
out_rows = clip_columns(out_rows)
FRONT = dict(aisle='307097981', at=[3055.49, 3207.4], step=[2.78, 0.0], n=9, nose=round(-math.pi / 2, 4), depth=5.4, width=2.78,
             src=SV2 + ': from the west NINE stalls x 3054.1…3079.1 (lines every 2.78 m), nose in to the building\'s walk, z 3204.7…3210.1')
ACCESS = dict(hatch=[3079.1, 3080.6], stall=[3080.6, 3083.3], z=[3204.7, 3210.1], src=SV2 + ': a hatched strip x 3079.1…3080.6, then ONE accessible stall x 3080.6…3083.3')
EAST = dict(aisle='307097981', at=[3086.75, 3213.38], step=[0.0, 2.75], n=15, nose=0.0, depth=4.3, width=2.75,
            src=SV2 + ': one row nose EAST against the lot\'s east kerb, x 3084.6…3088.9, from z 3212 to 3256, stall lines every 2.75 m')
VONS = dict(aisle='307097969', at=[2976.0, 3273.1], step=[2.75, 0.0], n=27, nose=round(math.pi / 2, 4), depth=5.0, width=2.75,
            src=SV2 + ': head-in stalls before Vons, z 3270.6…3275.6, south of the cross aisle. GUESSED: from where to where along the front (x 2974.6…3049)')
def after_mouth(r):                                     # (the column along the row at 3901 begins south of the way in's mouth)
    if not (r['at'][0] > 3080 and 3262 < r['at'][1] < 3280 and abs(r['step'][0]) < 0.5): return r
    cells = [(r['at'][0] + r['step'][0] * k, r['at'][1] + r['step'][1] * k) for k in range(r['n'])]; keep_ = [c for c in cells if c[1] - 1.38 >= WAYIN['z1'] + 0.4]
    return dict(r, at=[round(keep_[0][0], 2), round(keep_[0][1], 2)], n=len(keep_))
out_rows = [FRONT, EAST, VONS] + [r for r in out_rows if not (r['at'][1] > 3268 and r['at'][0] < 3080 and abs(r['step'][1]) < 0.5)]
WAYIN = dict(x0=3046.0, x1=3092.5, z0=3258.8, z1=3271.3, throat=[3260.5, 3270.0], aisle=[3261.0, 3270.0], lanein=3262.5,
             arrows=[[3088.0, 3265.5, 'left'], [3088.0, 3269.2, 'right']], stops=[[3061.7, 3258.0], [3080.7, 3258.0]],
             src=SV2 + ': the way in is a concrete apron whose mouth at the kerb line is z 3258.8…3271.3 (throat z 3260.5…3270), into the cross aisle z 3261…3270 that runs west across the lot between the columns\' south heads and the stalls before Vons; arrows for cars leaving at x 3088, z 3265.5 (left) and 3269.2 (right): the north half one lane in, the south half two out; STOP painted on each aisle between the columns at z 3258, for cars coming south. GUESSED: where the STOPs stand across their aisles')
out_rows = [after_mouth(r) for r in out_rows]

# ── beds and islands ──
beds = [dict(rect=[3088.9, 3211.6, 3096.0, 3256.2], kind='mulch', hedge=True, shrubs=False, red=False, src=SV2 + ': a planted strip between the lot\'s east kerb (x 3088.9) and the public walk: a low clipped hedge on mulch, small many-stemmed trees. It reaches here to the tiles\' walk (x 3096): the real walk lies at x 3092.5…3095.5, with a right-turn lane of the street where the tiles have their walk (not built)'),
        dict(rect=[3092.6, 3187.0, 3096.0, 3203.5], kind='mulch', hedge=True, shrubs=False, red=False, src=G + ': the strip on north of the bed by the row at 4051'),
        dict(rect=[3092.6, 3271.3, 3096.0, 3356.0], kind='lawn', src=G + ': a planted strip south of the way in'),
        dict(rect=[3083.3, 3203.5, 3092.6, 3211.6], kind='mulch', red=True, src=SV2 + ': the planted bed from x 3083.3 to the public walk, z 3203.5…3211.6 (mulch, shrubs)'),
        dict(rect=[3083.9, 3256.2, 3090.0, 3259.0], kind='mulch', red=True, oval=True, src=SV2 + ': an oval planted island at the east column\'s south head, shrubs, red kerb'),
        dict(rect=[3063.7, 3217.7, 3076.3, 3220.2], kind='mulch', red=True, oval=True, shrubs=False, src=SV2 + ': an oval island at the middle column\'s north head (a tree at its west end, mulch, red kerb)'),
        dict(rect=[3044.0, 3217.7, 3050.5, 3223.0], kind='mulch', red=True, shrubs=False, src=SV2 + ': an island at the west column\'s north head, something small and grey on it (not read: a box)'),
        dict(rect=[3071.4, 3229.8, 3073.2, 3231.6], kind='mulch', red=True, oval=True, shrubs=False, src=SV2 + ': a small round island on the middle column\'s line at z 3230.7'),
        dict(rect=[3048.8, 3186.0, 3051.0, 3203.0], kind='mulch', hedge=True, src=SV + ': west of the walk along the restaurant\'s west side a planted island with a clipped hedge, a pale-trunked tree and a green transformer box. GUESSED: its size (not seen from the street, BOARD 11:55)'),
        dict(rect=[3044.4, 3199.6, 3049.4, 3205.2], kind='mulch', red=True, shrubs=False, src=SV2 + ': the corner island west of the front row, a big tree at about (3046.8, 3203.7). GUESSED: its outline'),
        dict(rect=[3076.0, 3271.6, 3081.0, 3275.2], kind='mulch', hedge=True, red=False, block=True, src=SV2 + ': at the corner of the row at 3901 by the way in a block planter with a low clipped hedge. GUESSED: where exactly'),
        dict(rect=[2990.5, 3138.6, 3041.5, 3143.3], kind='lawn', src=G + ': a planted strip between the lot and Marine\'s walk'),
        dict(rect=[3051.0, 3138.6, 3060.0, 3143.3], kind='lawn', src=G)]
for b in beds: b.setdefault('red', False)
solid_beds = [b['rect'] for b in beds]
trees = [['round', 3065.2, 3219.0, 7.0, 3.0, 'bed'], ['round', 3072.3, 3244.0, 6.6, 2.8, 'bed'], ['round', 3072.3, 3248.0, 6.2, 2.6, 'bed'], ['fig', 3046.8, 3203.7, 9.0, 4.2, 'bed'],
         ['gum', 3049.9, 3192.0, 9.0, 2.6, 'bed']]          # (seen: the middle island's, the two on the middle column's line, the corner island's big one; GUESSED: the pale one west of the restaurant is a gum)
for b in beds[:1]:                                          # small many-stemmed trees down the strip by Inglewood (GUESSED: how many, where)
    z = b['rect'][1] + 4.0
    while z < b['rect'][3] - 2: hh = h32('strip', round(z)); trees.append(['round', 3092.7, round(z, 1), round(3.6 + hh % 12 / 10.0, 1), round(1.5 + (hh >> 8) % 6 / 10.0, 1), 'strip']); z += 9.0
for r in out_rows:                           # elsewhere a tree in a small bed at either end of a row (GUESSED), not before the row at 4051
    if 3040 < r['at'][0] < 3093 and r['at'][1] < 3272: continue
    for k in (-1, r['n']):
        x = r['at'][0] + r['step'][0] * (k - 0.1 if k < 0 else k + 0.1) ; z = r['at'][1] + r['step'][1] * (k - 0.1 if k < 0 else k + 0.1)
        if not inside(LOT, x, z) or any(q[0] - 1 < x < q[2] + 1 and q[1] - 1 < z < q[3] + 1 for q in solid + solid_beds): continue
        if any(segd((x, z), a, b) < HALF + 0.3 for kk, line in ways for a, b in zip(line, line[1:])): continue
        if WAYIN['x0'] - 1 < x < WAYIN['x1'] + 1 and WAYIN['z0'] - 1 < z < WAYIN['z1'] + 1: continue
        if any(math.hypot(x - t[1], z - t[2]) < 4.0 for t in trees): continue
        hh = h32('tree', round(x), round(z)); trees.append(['round', round(x, 1), round(z, 1), round(5.5 + hh % 20 / 10.0, 1), round(2.3 + (hh >> 8) % 10 / 10.0, 1), 'island'])
lamps = []
for aid in ('307097970', '307097973'):
    (ax, az), (bx, bz) = aisles[aid][0], aisles[aid][-1]
    for t in (0.2, 0.5, 0.8): lamps.append([round(ax + (bx - ax) * t + 10.3, 1), round(az + (bz - az) * t, 1)])
lamps += [[3070.0, 3212.0], [3072.3, 3238.0], [3089.5, 3300.0], [3089.5, 3340.0], [2975.0, 3230.0], [3070.0, 3375.0], [3079.0, 3276.0]]   # (seen: the lamp on the middle column's line at (3070, 3212); the tall one on a concrete foot at the corner of the row at 3901 (where: GUESSED); the rest GUESSED)

# the last metres into the lot, which the map has no way for: in the northbound left-turn pocket (x 3112.9) to its limit
# line at z ≈ 3274, then a quarter circle of 11.9 m to the left into the north half of the throat (z 3262.5), west to the
# lot's edge and on to x 3086 (SV2: the conductor gives this arc)
_R, _cx, _cz = 11.9, 3112.9 - 11.9, WAYIN['lanein'] + 11.9
TAIL = [[3112.9, 3290.0], [3112.9, 3282.0], [3112.9, _cz]] + [[round(_cx + _R * math.cos(math.radians(t)), 2), round(_cz - _R * math.sin(math.radians(t)), 2)] for t in range(10, 91, 10)] + [[3093.0, WAYIN['lanein']], [3086.0, WAYIN['lanein']]]

# his stall: the one nearest the restaurant's door in the row before the building's front (GUESSED: no picture of his shows where he parked)
k = min(range(FRONT['n']), key=lambda k: abs(FRONT['at'][0] + FRONT['step'][0] * k - DOOR))
px, pz = FRONT['at'][0] + FRONT['step'][0] * k, FRONT['at'][1]
park = dict(x=round(px, 2), z=round(pz, 2), a=FRONT['nose'], eye=[round(px + 2.2, 2), round(pz + 5.1, 2)], src=G + ': the stall nearest the restaurant\'s door in the row before the building\'s walk, nose to the building; no picture of his shows where he parked. He stands behind it in the aisle, a little to its right')
plan = dict(
  note=("The centre of shops on the west side of Inglewood Ave south of Marine Ave, Redondo Beach (\"Redondo Beach Plaza\") — Vons at 4001, the row at 4051 with Phở Huế Ơi, the row at 3901, the row at 2700 Marine Ave, "
        "the filling station on the corner, the burger restaurant at 3801 — in the world's metres (x east, z south), as the South Bay world builds it by hand (hueoi.js). Written by a script "
        "(places/south-bay/data/hueoi_plan.py) from OpenStreetMap (every outline, the aisles, which shop is which), the centre's leasing flyer (LoopNet: the suites and their sizes), one picture of his (IMG_7779, 14/8/2021: the view out of Phở Huế Ơi's glass), "
        "the conductor's survey on the board (30/11/2026: satellite of 29/11/2026 and Street View of 3/2022 — the row at 4051 and its arcade, the restaurant's front, the stalls and islands before it, the way in at W 152nd St) and rules. "
        "Heights other than the row's, colours other than the row's, the other buildings' fronts, the rows of stalls away from the row at 4051, most trees and lamps, the signs by the street, where he parked are GUESSED, item by item (src). "
        "Names of shops are plain words in a plain face: no logo, no trade dress."),
  ways=[b['way'] for b in blocks] + ['307097967'],
  aisles=sorted(aisles), box=[2950.0, 3136.0, 3100.0, 3446.0],
  lot=dict(outline=LOT, src=MAP + ': the landuse and parking outlines (ways 238276904, 1319120229, 1319120228) and the corner lot of the filling station, as one paved ground'),
  blocks=blocks, canopy=canopy, aisleLines=aisles, drives=drives, wayIn=WAYIN, access=ACCESS,
  rows=out_rows, rowsSrc=G + ': stalls 2.75 m by 5.5 m square to both sides of every aisle the map has (24 ft aisles), where no building, drive or other aisle is in the way; the row before the building at 4051 and where the columns stop for the way in: ' + SV,
  beds=beds, trees=trees, treesSrc=G + ': one at either end of a row of stalls, a row down the strip along Inglewood Ave; the island\'s by the row at 4051 and the pale one west of the restaurant: ' + SV, lamps=lamps, lampsSrc=G + '; the one in the narrow island: ' + SV,
  patio=dict(tables=[[3055.7, 3201.95], [3058.6, 3201.95]], umbrellas=[[round(_wx + u[0], 2), round(PHO['W']['z'] + u[1], 2)] for u in PHO['umb']],
             src=SV + ': tables and stacked chairs under the arcade before the glass (pho, BOARD 10:25: two black tables at x ≈ 3055.7 and 3058.4, z ≈ 3201.9, SV 3/2022). The two shut red umbrellas: ' + PSRC + 'OUT.umbrellas, before the pier on the party line (his IMG_7779/7780, 14/8/2021). GUESSED: the chairs, the second table 0.2 m east of pho\'s'),
  west=dict(walk=[3051.0, 3184.4, 3053.3, 3204.7], awning=[3051.7, 3191.4, 3052.9, 3197.9], door=3194.6, enclosure=[3051.3, 3199.6, 3052.6, 3201.6], bin=[3052.3, 3203.9], transformer=[3049.9, 3200.0],
            src=SV + ': along the unit\'s west side a walk, a red fabric awning over a side door or patio (x 3051.7…3052.9, z 3191.4…3197.9), a low grey enclosure by the corner, a round concrete litter bin on the walk at the corner, a green transformer box in the island. GUESSED: the side door, the enclosure\'s and the box\'s size'),
  signs=[dict(kind='pylon', at=[3094.5, 3257.0], h=6.0, w=2.4, face='ew', words=['VONS|red'], src=SV2 + ': a pylon on the north side of the way in\'s mouth, about (3094.5, 3257) ±4 m, a white board with VONS in plain red capitals at its top and smaller panels under it (not read: left blank). GUESSED: its height and width'),
         dict(kind='price', at=[3095.0, 3146.5], h=6.0, w=2.4, face='ew', words=['ARCO', 'XĂNG'], src=G + ': the filling station\'s board at the corner')],
  doors=[dict(id='pho-hue-oi', door=[DOOR, 1.5, round(GLASS + 0.15, 2)], out=PHO['DW']['out'], src=PSRC + 'DOOR_WORLD (the leaf\'s middle in the glass at z 3200.9; the dot 0.15 m outside it; where he stands coming out)')],
  walk=dict(area=[[3046.5, 3204.7, 3088.9, 3270.0], [3053.5, 3201.1, 3093.0, 3204.7], [3051.2, 3184.6, 3053.3, 3204.7], [2986.0, 3268.5, 3092.4, 3277.4], [3076.0, 3270.0, 3092.4, 3356.0]],
            src='the lot between the row at 4051 and the cross aisle before Vons (to the east kerb, x 3088.9), the arcade before that row (to 0.2 m off its glass), the walk along the restaurant\'s west side, the walks before Vons and the row at 3901'),
  arrive=dict(b=[3111.0, 3265.5], tail=TAIL, signal=[3112.9, 3274.0], ramp=[3093.6, 3597.0],
              src=SV2 + ": northbound Inglewood Ave has two through lanes and a left-turn pocket into the centre with a protected left (a left-turn head on the mast arm from the east side), one signal with W 152nd St, whose mouth is offset north (z 3228…3246); the northbound limit line is a thick white line at z ≈ 3274. The car waits there on red (a signal point: the map's crossing is at W 152nd St's node, 36 m north, and its own limit line lies there), turns left into the north half of the throat and the page fades at the mouth. The map has no way there: the last metres are drawn (tail). GUESSED that he took this way in"),
  park=park)
json.dump(plan, open(OUT, 'w'), indent=1, ensure_ascii=False)
print(OUT, len(out_rows), 'rows,', sum(r['n'] for r in out_rows), 'stalls,', len(trees), 'trees,', len(lamps), 'lamps')
