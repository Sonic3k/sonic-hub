"""What the park wears: colour, how rough, which picture. cut: a card whose picture is cut out; sway: how far the wind moves it"""
P = lambda c='#ffffff', r=.7, **k: dict(color=c, rough=r, **k)
T = lambda m, c, t, r=.85, **k: dict(map=m, color=c, tile=list(t) if isinstance(t, (list, tuple)) else [t, t], rough=r, **k)
C = lambda m, c='#ffffff', r=.8, **k: {**dict(map=m, color=c, rough=r, alpha='cut', two=True, clamp=True, leaf=True), **k}
WIND = [.012, .006, .012, .6]
M = dict(
 # the ground
 grass=T('co', '#ffffff', 2.0, .95), straw=dict(map='rom', color='#ffffff', rough=.97, alpha='blend', clamp=True, offset=1), earth=dict(map='dat-tran', color='#ffffff', rough=.97, alpha='blend', clamp=True, offset=1), mulch=T('la-kho', '#ffffff', 2.0, .97), paving=T('lat', '#d9cfc2', 6.1, .9), pavedfar=T('lat', '#cfc6b8', 6.1, .92), slab=T('san', '#ffffff', 1.4, .9), verge=T('ria', '#ffffff', 4., .97), asphalt=T('nhua', '#f2f0ee', 2., .92), bank=T('bo', '#ffffff', 5., .97), sand=T('cat', '#ffffff', 4., .97), kerb=P('#b9b1a4', .9), line=P('#dcd9d0', .85), rubber=T('cao-su', '#ffffff', 1.5, .95), rubber2=T('cao-su-2', '#ffffff', 1.5, .95),
 # the houses
 stucco=T('vua', '#ffffff', 4., .92), stuccod=T('vua-min', '#d9cbb0', 3., .92), stuccob=P('#cbae86', .92), stuccow=P('#ebe7de', .92), stuccof=T('vua-min', '#f2ece2', 3., .92), cream=T('vua-min', '#ffffff', 3., .92), tilecap=P('#c9b28e', .9), tiles=T('ngoi', '#ffffff', 2.0, .88), roofing=P('#b7b1a5', .95), eave=P('#5b4a38', .8), sash=P('#3a342c', .6), pane=P('#0f1518', .12), dark=P('#17181a', .7), door=P('#4a3a2c', .6), metal=P('#8f9396', .5, metal=.2), front=dict(map='mat-nha', color='#ffffff', tile=[12., 9.], rough=.85), shopfar=dict(map='mat-quan', color='#ffffff', tile=[12., 9.], rough=.85), landfar=P('#8d8874', .97), roofred=T('ngoi', '#f0e6dc', 3.0, .9),
 # things
 cast=T('be-tong', '#ffffff', 1.2, .85), dome=P('#2b3942', .28, metal=.25), domein=P('#15191c', .7), black=P('#1b1c1e', .5), iron=P('#26241f', .5), flat=P('#9a9ea0', .55, metal=.1), zinc=P('#8f979b', .42, metal=.3), net=dict(map='luoi-b40', color='#ffffff', rough=.55, tile=[.24, .24], alpha='cut', two=True), postc=P('#b7ad9b', .85), postw=P('#e6e2d8', .7), acorn=P('#eeeee6', .3), glass=P('#d8d2bc', .25), plate=P('#d9dcd9', .5), boardb=P('#26364a', .5), boardw=P('#dfe2e0', .5), rock=P('#6f5a47', .95), meter=P('#3b4043', .5), timber=P('#2a211b', .92), blue=P('#1f4f9c', .45), sail=P('#d3c5a4', .5), red=P('#a5281f', .5), tinroof=P('#8b8b84', .6), awning=P('#2456b8', .8), alu=P('#c9ccce', .5), grate=dict(map='luoi-gang', color='#ffffff', rough=.7, clamp=True), lid=dict(map='nap-gang', color='#ffffff', rough=.7, alpha='cut', clamp=True), stake=P('#8b6b48', .85), sawn=P('#a48a68', .9),
 gull=P('#eceae4', .85), gully=P('#8a7f72', .9), gullw=P('#5f564c', .9), slate=P('#62686e', .85), bill=P('#d9b23c', .6), leg=P('#c08f7a', .7),
 carpaint=P('#ffffff', .22, metal=.0), carglass=P('#0c1013', .08), cartrim=P('#191a1b', .6), carlight=P('#d9dcdc', .15), carwheel=P('#55595c', .4, metal=.3), cartail=P('#6b1512', .3),
 # what grows
 bough=C('canh', '#ffffff', sway=WIND), tuft=C('la', '#ffffff', sway=WIND), frond=C('canh', '#ffffff', sway=[.010, .005, .010, .7]), trunk=T('than-co', '#ffffff', [1., 1.], .92), datebark=T('than-cha-la', '#ffffff', 1.2, .95), bark2=T('than-xam', '#ffffff', [1., 1.], .9), strap=P('#ffffff', .6, two=True),
)
