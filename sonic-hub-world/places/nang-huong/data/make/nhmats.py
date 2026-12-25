"""What everything wears: the older flat's table (van-bao-507/data/make/mats.py) and this one's own cloths, stones and woods"""
from mats import M as _M, W
M = {k: dict(v) for k, v in _M.items()}
_t = lambda m, t, r=.42, c='#ffffff', n=True, nk=.5, **k: dict(map=m, color=c, tile=list(t), rough=r, **(dict(nmap=m + '_n', nk=nk) if n else {}), **k)
_w = lambda m, t, r=.32, c='#ffffff', **k: dict(map=m, color=c, tile=list(t), rough=r, **k)
_c = lambda m, t, **k: dict(map=m, nmap='weave_n', color='#ffffff', tile=list(t), rough=.92, nk=.3, **k)
from plants import MATS as _P
M.update(**_P)
M.update(
 redw=_w('joinery', (1.2, .6), .30, '#ff9c7f'),
 crag=dict(map='concrete', nmap='concrete_n', color='#b9b0a0', tile=[.35, .35], rough=.95, nk=1.4),
 soil=dict(map='concrete', nmap='concrete_n', color='#5a4a3c', tile=[.6, .6], rough=1., nk=1.2), fb=dict(color='#2a3aff', emi=(.12, .22, 1.), lamp='fairy', rough=.4), fv=dict(color='#a03aff', emi=(.75, .2, 1.), lamp='fairy', rough=.4), fg=dict(color='#2aff7a', emi=(.1, 1., .4), lamp='fairy', rough=.4), blade=dict(color='#ffffff', rough=.45, two=True, thin=.3),
 boards=_t('boards', (1.62, .92), .15, '#f2b99a', nk=.35, shine=.8), wallw=dict(color='#ece9df', nmap='paint_n', tile=[.6, .6], rough=.84, nk=.35), green=dict(color='#c8dfc2', nmap='paint_n', tile=[.6, .6], rough=.84, nk=.35), greyw=dict(color='#d3d3d9', nmap='paint_n', tile=[.6, .6], rough=.84, nk=.35), ceilw=dict(color='#f0efe9', nmap='paint_n', tile=[.9, .9], rough=.9, nk=.2), outw=dict(color='#b9c4a8', nmap='paint_n', tile=[.6, .6], rough=.9, nk=.4),
 sky=dict(map='skypaper', color='#ffffff', tile=[1.1, 1.1], rough=.8), skirt=_w('joinery', (1.6, .6), .3, '#c69587'),
 join=_w('joinery', (1.6, .6), .3, '#faddc7'), joind=_w('joinery', (1.6, .6), .3, '#d8beb5'), cabw=_w('cabinet', (1., .5), .26, '#dfe1c1'), walnut=_w('walnut', (1.4, .5), .3, '#e2c7b9'), altarw=_w('altarwood', (1., .5), .22, '#c9be98'), dinew=_w('diningwood', (1., .5), .26, '#d8b496'), yboard=_w('yellowboard', (1.6, .8), .4), bookw=_w('bookcase', (1., .5), .3, '#c5ab69'), bedw=_w('bedwood', (1.4, .5), .26, '#ecffff'), bedp=_w('bookcase', (1.6, .6), .32, '#b19f71'), darkw=_w('joinery', (1.6, .6), .28, '#89685b'), deskw=_w('diningwood', (1.4, .5), .26, '#a8745a'),
 greentile=_t('greentile', (.4, .4), .12, nk=.7), greyg=_w('greygranite', (.8, .8), .14), blackg=dict(map='granite', color='#a8a8aa', tile=[.3, .3], rough=.07), bathfl=_w('bathfloor', (.6, .6), .3), walltop=_t('walltop', (.5, .5), .16, nk=.4), wallfoot=_w('wallfoot', (.5, .5), .2), bathband=_w('bathband', (.4, .1), .25), terrac=_t('terracotta', (.62, .62), .5, '#d8b8ac', nk=.5),
 mural=_t('mural', (1, 1), .85, clamp=True, nk=.9), muralside=_t('muralside', (1, 1), .85, clamp=True, nk=.9), parapet=_t('parapet', (1, 1), .8, clamp=True, nk=.8), oldslate=_t('oldslate', (1.3, 1.3), .85, nk=.9), kerb=_t('stone', (1.1, 1.1), .8, '#8a8c90', nk=.7),
 stripes=_c('stripes', (.38, .38), two=True, thin=.22), stripesv=_c('stripes', (.38, .38), two=True, thin=.22), oldcur=_c('oldcurtain', (.7, .7), two=True, thin=.5), oldtop=_c('cloth', (.3, .3), two=True, thin=.12) | dict(color='#7c7672'),
 leather2=dict(color='#a5967c', rough=.38, nmap='paint_n', tile=[.12, .12], nk=.35), leatherd=dict(color='#a8957a', rough=.42), leathbr=dict(color='#5a3226', rough=.34, nmap='paint_n', tile=[.12, .12], nk=.35),
 rug=dict(map='rug', color='#ffffff', tile=[1, 1], clamp=True, rough=.95, nmap='weave_n', nk=.2), purple=_c('purplesheet', (1.6, 1.6)), grids=_c('gridsheet', (.55, .55)), checkq=_c('checkquilt', (.6, .6)), pianoc=_c('pianocloth', (.80, .62)) | dict(color='#c8b0b0'),
 upvc=dict(color='#eef0ef', rough=.32), whitedoor=dict(color='#ece9dc', rough=.4), cove=dict(color='#ffffff', rough=.6, emi=(1, 1, 1), lamp='cove'), spot=dict(color='#ffffff', rough=.5, emi=(1, .96, .88), lamp='spot'), hoodl=dict(color='#ffffff', rough=.5, emi=(1, .8, .5), lamp='hood'), tubew=dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp='tubew'), glassd=dict(color='#dfeae8', rough=.03, opacity=.08, gflag=2, shine=1), smoke=dict(color='#0b0e0d', rough=.04), rail=dict(color='#c9ccce', rough=.16, metal=1.),
 greenedge=dict(color='#9fd8c4', rough=.04, opacity=.28, gflag=2, shine=1, two=True), down=dict(color='#ffffff', rough=.5, emi=(1, .85, .6), lamp='down'),
 leafcloth=_c('leafcloth', (1.2, 1.2)) | dict(color='#c9d1c6'), lotuscut=dict(map='lotuscut', color='#ffffff', tile=[1, 1], clamp=True, rough=.3, two=True, alpha='cut'), chairdk=_w('sofa', (1.2, .6), .32, '#8a665c'), pl2=dict(color='#ffffff', rough=.38, two=True), shadew=dict(color='#eceae2', rough=.35), tvshow=dict(map='tvshow', color='#000000', emap='tvshow', emi=(1, 1, 1), lamp='screen', tile=[1, 1], clamp=True, rough=.12), calend=dict(map='calend', color='#ffffff', tile=[1, 1], clamp=True, rough=.5, two=True), lotuspic=dict(map='lotuspic', color='#ffffff', tile=[1, 1], clamp=True, rough=.4), lakepic=dict(map='lakepic', color='#ffffff', tile=[1, 1], clamp=True, rough=.4),
 blackglass=dict(color='#0c1210', rough=.04), silver=dict(color='#b4b8ba', rough=.3, metal=.75), silverd=dict(color='#8f9496', rough=.36, metal=.6), greyf=dict(color='#9aa0a3', rough=.34, metal=.55),
)
# (the woods' colours were weighed against sixteen of his pictures at once, each picture's white taken out: the page drawn from where the picture was taken, wood by wood)
M['leafy1'] = dict(M['leafy'])
M['dilac'] = dict(M['dilac'], color='#f6c2ba')          # (in the pictures of this flat his wood is a deeper brown than under the flash of 2009)
SHOWN = dict(M)                    # … and as the page draws it: this cloth and these leaves are two sheets back to back, each with its own light, and are seen from one side each (or they fight for the same place)
for _n in ('stripes', 'stripesv', 'oldcur', 'oldtop', 'leafy1'): SHOWN[_n] = {k: v for k, v in M[_n].items() if k != 'two'}
