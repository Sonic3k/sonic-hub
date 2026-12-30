"""What the place wears: colour, how rough, which picture. cut: a card whose picture is cut out; sway: how far the wind moves it"""
P = lambda c='#ffffff', r=.7, **k: dict(color=c, rough=r, **k)
T = lambda m, c, t, r=.85, **k: dict(map=m, color=c, tile=list(t) if isinstance(t, (list, tuple)) else [t, t], rough=r, **k)
C = lambda m, c='#ffffff', r=.8, **k: {**dict(map=m, color=c, rough=r, alpha='cut', two=True, clamp=True, leaf=True), **k}
WIND = [.012, .006, .012, .6]
M = dict(
 # the building
 wall=T('tuong', '#eceae4', 2.0, .80), wall54=T('tuong-ranh', '#eceae4', [2.16, 2.16], .80), wall45=T('tuong-ranh', '#eceae4', [2.16, 1.80], .80), key=T('khoa', '#eceae4', [.385, .37], .80), teeth=T('rang', '#eceae4', [.556, .15], .80), white=P('#eceae4', .78),
 window=dict(map='luoi-cua', color='#ffffff', rough=.5, clamp=True), bronze=P('#5e6c5d', .55, metal=.2), bronzed=P('#323a34', .5, metal=.2), door=P('#2f4a3e', .5), glass=P('#10161a', .12),
 sheet=dict(map='dong-tam', color='#ffffff', rough=.38, metal=.25, clamp=True), skin=T('dong-vom', '#ffffff', 1.0, .46, metal=.25), belt=P('#3d3c33', .5, metal=.2), patina=T('dong-xanh', '#ffffff', 1.4, .62), patinad=P('#2f4238', .6), lead=P('#8b7f70', .55), leadd=P('#4d463e', .6), skylight=P('#a9b4b6', .22),
 roofing=T('lat', '#d9d5cb', 6.1, .9), step=P('#cfcac0', .88), louvre=P('#3a3a38', .6), lampg=P('#cfd8cf', .3), lampb=P('#4f7565', .55),
 # the ground
 paving=T('lat', '#ffffff', 6.1, .9), asphalt=T('nhua', '#ffffff', 2., .95), kerb=P('#c3bdb0', .9), red=P('#8f3a33', .85), grass=T('co', '#ffffff', 1.6, .95), turf=T('co-moi', '#ffffff', 2.24, .95), soil=T('dat-doi', '#ffffff', 3., .97), soild=T('dat-doi', '#8a7358', 3., .97), slope=T('dat-doi', '#ffffff', 5., .97),
 hill=dict(map='doi', color='#ffffff', rough=1., clamp=True), letter=P('#f4f4f2', .9), mastm=P('#9a9da0', .8), mastr=P('#a8574c', .8),
 **{n: dict(map=n, color='#ffffff', rough=1., alpha='blend', clamp=True) for n in ('gan-1', 'gan-2', 'xa-1', 'xa-2', 'xa-3')},
 # things
 stone=T('tuong', '#efece4', 2.0, .75), post=P('#b9b4a8', .85), globe=P('#f3f3ee', .25), metal=P('#7c8084', .45, metal=.4), black=P('#26272a', .5), scope=P('#8f9496', .35, metal=.3), blue=P('#2c4f9a', .6), green=P('#2e4d40', .6), orange=P('#e8562a', .6), band=P('#eeeeea', .5), yellow=P('#e6c21f', .55), canvas=P('#2c3f63', .8), brown=P('#5a4a3c', .7), rail=P('#4b4640', .5),
 net=dict(map='luoi-b40', color='#ffffff', rough=.6, tile=[.24, .24], alpha='cut', two=True), netb=dict(map='luoi-den', color='#ffffff', rough=.6, tile=[.20, .20], alpha='cut', two=True), brass=P('#8c6a3c', .35, metal=.4), dial=P('#4a5250', .4, metal=.3),
 # what grows
 box=T('hoang-duong', '#c9d08a', .64, .85), boxs=T('hoang-duong', '#a8b070', .64, .88), twig=C('canh-la', '#e9efd2', sway=WIND), oleander=C('truc-dao', '#ffffff', sway=WIND), mass=C('la-xa', '#e8ecd6', sway=WIND), stand=C('cay-xa', '#ebe7d0', .95), cypress=T('hoang-duong', '#5f7a44', .9, .9), bark=P('#6f6353', .95), flame=C('hoa-lua', '#ffffff', sway=WIND), boxtip=C('hoang-duong-mep', '#c9d08a', clamp=False), carpaint=P('#ffffff', .3), carglass=P('#12161a', .1), cartrim=P('#1c1d1f', .6), carwheel=P('#2a2b2e', .5), carlight=P('#d8dade', .2), cartail=P('#7c1a1a', .3), agave=P('#7f9a72', .6),
)
