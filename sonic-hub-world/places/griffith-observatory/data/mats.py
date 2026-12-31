"""What the place wears: colour, how rough, which picture. cut: a card whose picture is cut out; sway: how far the wind moves it"""
import numpy as np
P = lambda c='#ffffff', r=.7, **k: dict(color=c, rough=r, **k)
T = lambda m, c, t, r=.85, **k: dict(map=m, color=c, tile=list(t) if isinstance(t, (list, tuple)) else [t, t], rough=r, **k)
C = lambda m, c='#ffffff', r=.8, **k: {**dict(map=m, color=c, rough=r, alpha='cut', two=True, clamp=True, leaf=True), **k}
WIND = [.012, .006, .012, .6]
M = dict(
 # the building
 wall=T('tuong', '#f5f1e8', 2.0, .80), wall54=T('tuong-ranh', '#f5f1e8', [2.16, 2.16], .80), wall45=T('tuong-ranh', '#f5f1e8', [2.16, 1.80], .80), key=T('khoa', '#f5f1e8', [.385, .37], .80), teeth=T('rang', '#f5f1e8', [.556, .15], .80), white=P('#f5f1e8', .78), cope=T('mui-tuong', '#c3bbad', 2.6, .9), walli=T('tuong', '#d9dad6', 2.0, .82),
 window=dict(map='luoi-cua', color='#ffffff', rough=.45, clamp=True), bronze=P('#5e6c5d', .55, metal=.2), bronzed=P('#323a34', .5, metal=.2), door=P('#2f4a3e', .5), leaf=P('#2d2723', .42), grille1=dict(map='luoi-cua', color='#ffffff', rough=.5, clamp=True), glass=P('#10161a', .12),
 sheet=dict(map='dong-tam', color='#f6ead8', rough=.40, metal=.33, clamp=True), seam=P('#3b362e', .6, metal=.1), skin=T('dong-vom', '#dcd6d0', 1.0, .55, metal=.15), belt=P('#4e4744', .5, metal=.15), patina=T('dong-xanh', '#ffffff', 1.4, .62), patinad=P('#2f4238', .6), lead=P('#b3a593', .36, metal=.45), leadd=P('#5e554b', .5, metal=.2), skylight=P('#a3b0a8', .24),
 roofing=T('lat', '#d9d5cb', 6.1, .9), step=P('#cfcac0', .88), louvre=P('#33312e', .5), louvred=P('#5d5a54', .5), lampg=P('#cfd8cf', .3), lampb=P('#4f7565', .55),
 slot=P('#77756f', .9), slotl=P('#b4b1a8', .9), cusp=P('#8c867c', .9), cuspl=P('#cbc8c0', .9), plate=P('#a3b9bf', .45), flash=P('#3a3a44', .55), iron=P('#93a68d', .55), jar=P('#cfd3b4', .22), jard=P('#8f9678', .25), flutes=dict(map='mang', color='#f5f1e8', rough=.8, clamp=True), dishf=P('#e9e6de', .45),
 # the ground
 paving=T('lat', '#f6f4ee', 6.1, .9), old=T('nen-cu', '#ffffff', [4.0, 4.2], .92), asphalt=T('nhua', '#ffffff', 2., .95), kerb=P('#c3bdb0', .9), red=P('#8f3a33', .85), grass=T('co', '#ffffff', 1.6, .95), turf=T('co-moi', '#ffffff', 2.24, .95), soil=T('dat-doi', '#ffffff', 3., .97), soild=T('dat-doi', '#8a7358', 3., .97), trail=T('dat-doi', '#f0d9b4', 4., .97), cabin=P('#6f8a72', .5), panes=P('#8fa5b8', .24), slope=T('dat-doi', '#ffffff', 5., .97),
 hill=dict(map='doi', color='#a3a6bb', rough=1., clamp=True), letter=P('#f4f4f2', .9), mastm=P('#9a9da0', .8), mastr=P('#a8574c', .8),
 **{n: dict(map=n, color='#d6d8dc', rough=1., alpha='blend', clamp=True) for n in ('gan-1', 'gan-2', 'xa-1', 'xa-2', 'xa-3')},
 # things
 stone=T('tuong', '#f6f2ea', 2.0, .75), post=P('#b9b4a8', .85), globe=P('#f3f3ee', .25), metal=P('#a5a9ac', .42, metal=.25), black=P('#26272a', .5), scope=P('#a7abac', .28, metal=.5), blue=P('#2c4f9a', .6), green=P('#2e4d40', .6), orange=P('#e8562a', .6), band=P('#eeeeea', .5), yellow=P('#e6c21f', .55), canvas=P('#2c3f63', .8), tent=P('#2c3f63', .8), tentp=P('#eeeeea', .5), tentk=P('#26272a', .5), tentb=P('#5a4a3c', .7), brown=P('#5a4a3c', .7), rail=P('#4b4640', .5),
 net=dict(map='luoi-b40', color='#ffffff', rough=.6, tile=[.24, .24], alpha='cut', two=True), netb=dict(map='luoi-den', color='#ffffff', rough=.6, tile=[.20, .20], alpha='cut', two=True), brass=P('#8c6a3c', .35, metal=.4), dial=P('#4a5250', .4, metal=.3),
 # what grows
 box=T('hoang-duong', '#97a06c', .64, .85), boxs=T('hoang-duong', '#7f8a5a', .64, .88), twig=C('canh-la', '#e9efd2', sway=WIND), skinf=T('tan-la', '#c9d2ae', .8, .9, nmap='tan-la-n', nk=.9), skinb=T('tan-la', '#c6cfae', 1.5, .85, nmap='tan-la-n', nk=.9), skins=T('tan-la', '#dcdcd2', .9, .92, nmap='tan-la-n', nk=.9), stand=C('cay', '#e8e6da', .95), bushes=C('bui', '#e8e6da', .95), spire=C('bach', '#eef0e2', .92), bark=P('#6f6353', .95), flame=C('hoa-lua', '#ffffff', sway=WIND), boxtip=C('hoang-duong-mep', '#97a06c', clamp=False), carpaint=P('#ffffff', .3), carglass=P('#12161a', .1), cartrim=P('#1c1d1f', .6), carwheel=P('#2a2b2e', .5), carlight=P('#d8dade', .2), cartail=P('#7c1a1a', .3), agave=P('#7f9a72', .6),
)
# (what the light on the building, the lawns and all that stands on them asks for: colours as his pictures have them, brought to one exposure, over that light)
WHITES = ('cope', 'wall', 'wall54', 'wall45', 'key', 'teeth', 'white', 'stone', 'globe', 'tentp', 'band', 'lampg', 'glass', 'carglass', 'letter', 'slot', 'slotl', 'cusp', 'cuspl', 'plate', 'flash', 'iron', 'jar', 'jard', 'dishf', 'flutes')
GREY = dict({k: (.88, .88, .88) for k in ('wall', 'walli', 'wall54', 'wall45', 'key', 'teeth', 'white', 'flutes')}, window=(.70, .70, .68), grille1=(.70, .70, .68), belt=(.62, .60, .60), seam=(.5, .5, .5), skin=(1.08, 1.0, 1.16), sheet=(.66, .72, .86), roofing=(.36, .36, .38), old=(.58, .57, .55), trail=(.78, .53, .48), grass=(.41, .43, .41), turf=(.41, .46, .42), asphalt=(.41, .44, .47), paving=(.49, .50, .50))
def near():
    """the materials of what is lit ray by ray"""
    lin = lambda v: np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4); srgb = lambda v: np.where(v <= .0031308, v * 12.92, 1.055 * v ** (1 / 2.4) - .055); Q = {}
    for n, d in M.items(): k = np.array(GREY.get(n, (1., 1., 1.) if n in WHITES else (.47, .47, .47))); c = np.array([int(d.get('color', '#ffffff')[i:i + 2], 16) for i in (1, 3, 5)]) / 255.; Q[n] = dict(d, color='#%02x%02x%02x' % tuple(int(round(float(v) * 255)) for v in np.clip(srgb(lin(c) * k), 0, 1)))
    return Q
