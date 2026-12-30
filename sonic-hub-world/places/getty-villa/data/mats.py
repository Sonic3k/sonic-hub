"""What the place wears: colour, how rough, which picture. cut: a card whose picture is cut out; sway: how far the wind moves it"""
P = lambda c='#ffffff', r=.7, **k: dict(color=c, rough=r, **k)
T = lambda m, c, t, r=.85, **k: dict(map=m, color=c, tile=list(t) if isinstance(t, (list, tuple)) else [t, t], rough=r, **k)
C = lambda m, c='#ffffff', r=.75, **k: {**dict(map=m, color=c, rough=r, alpha='cut', two=True, clamp=True, leaf=True), **k}
WIND = [.008, .005, .008, .7]
M = dict(
 # the garden
 box=T('hoang-duong', '#dcd9a4', .64, .85, nmap='hoang-duong-n', nk=.9), boxs=T('hoang-duong', '#b2b384', .64, .88, nmap='hoang-duong-n', nk=.9), boxtip=C('hoang-duong-mep', '#d6d5c8', clamp=False), path=T('da-rua', '#ffffff', 1.2, .92), gravel=T('soi-trang', '#ffffff', 1.0, .92, nmap='soi-trang-n', nk=.8), soil=T('dat-kho', '#ffffff', 2.4, .96), kerb=P('#a59c8c', .9),
 poolfloor=T('ho-can', '#ffffff', 8., .62), poolwall=T('ho-thanh', '#ffffff', [4., .8], .6), marble=T('cam-thach', '#ffffff', 2., .42), slot=P('#2a2622', .8), poolpipe=P('#a9cfe2', .6),
 twig=C('canh-la', sway=WIND), herb=C('cay-thap'), grape=C('la-nho', sway=WIND), bark=P('#8b8378', .92), barkd=P('#5d5146', .95), vinewood=P('#6a5a48', .95), terracotta=P('#5f2f28', .8), greywood=P('#7d766c', .92), trunk=T('than-co', '#ffffff', [1.6, 1.0], .95, nmap='than-co-n', nk=1.0), frond=C('la-co', sway=[.030, .018, .030, .5]), fruit=P('#a83a26', .5), grapes=P('#2c2438', .45),
 stonebench=T('vua', '#cdb68e', 1.0, .85, nmap='vua-n', nk=.5), roundfloor=dict(map='san-tron', color='#ffffff', rough=.55, clamp=True), paleslab=T('cam-thach', '#e9ddcb', 2., .6), rock=T('travertin', '#e6d3bd', .9, .95, nmap='travertin-n', nk=1.0),
 bronze=P('#26282b', .34, metal=.35), bronzebase=P('#1d1e20', .4), post=P('#e6e4de', .6), plaque=P('#3a3633', .45), signb=P('#2b2d30', .5), paper=P('#e9e7df', .8), lampm=P('#5a4436', .5),
 herbball=P('#26401d', .95), stalk=P('#a7ad6a', .6), stub=T('than-co', '#ffffff', [1.6, 1.0], .95, two=True),
 # the walks
 column=P('#e8e4da', .62), columnr=P('#5a1f1f', .55), white=P('#e8e4da', .7), cream=T('vua', '#e4dac6', 1.0, .9), creamw=T('vua', '#ece6d8', 1.0, .9), band=P('#823c3a', .8), base=P('#232327', .6), roofm=T('ngoi-do', '#ffffff', [4.64, 1.52], .88), roofd=P('#7a3524', .9), antefix=P('#b05c4a', .85), ridge=P('#3e3a38', .7),
 redfloor=T('nen-do', '#ffffff', 1., .16), key=T('gach-hoi-van', '#ffffff', [2.4, .30], .5), square=dict(map='o-san', color='#ffffff', rough=.4, alpha='cut', clamp=True), wallg=dict(map='tuong-hoa', color='#ffffff', rough=.8), walls=dict(map='tuong-da', color='#ffffff', rough=.8), wallp=dict(map='tuong-hien', color='#ffffff', rough=.8), wallcol=dict(map='cot-ve', color='#ffffff', rough=.75), lattice=dict(map='song-da', color='#ffffff', rough=.7, alpha='cut', two=True, clamp=True), latticeb=dict(map='song-vom', color='#ffffff', rough=.7, alpha='cut', two=True, clamp=True), latticec=dict(map='song-vay', color='#ffffff', rough=.7, alpha='cut', two=True, clamp=True), gable=P('#4b4a34', .85), yellowf=P('#bf8a2c', .8), yellowd=P('#8a5a22', .8),
 peach=P('#cdb09c', .85), mauve=P('#7d5a62', .85), sand=T('vua', '#b9a37c', 1.0, .9), sandl=P('#d8ccb0', .9), stonecol=T('vua', '#c2a67c', 1.0, .85, nmap='vua-n', nk=.5), courtlight=dict(color='#ffffff', rough=.9, emi=(.95, .97, 1.), emik=1., lamp='court'),
 coffer=T('trung-luoi', '#ffffff', [.5, .09], .6), cofferin=P('#d9d6cc', .85), flower=dict(map='hoa-tran', color='#ffffff', rough=.45, alpha='cut', two=True, clamp=True), beam=P('#e9e5da', .8), iron=P('#2a2422', .5, metal=.3), lanternglass=P('#f0e8d0', .3, opacity=.55), glassd=P('#1f2428', .12), doorb=P('#231c18', .4), greenwall=P('#94a58c', .85),
 plain8=P('#ffffff', .85), plain6=P('#ffffff', .6), plain4=P('#ffffff', .42),
 # round about
 mass=C('la-xa', '#f2f2ea'), sett=P('#9a9690', .95), asphalt=P('#6f6d6a', .95), hill=T('doi-bui', '#ffffff', 40., 1.), slope=T('doi-bui', '#cfc6a4', 26., .98), sea=P('#8b98a3', .35), plasterf=P('#d9cfbd', .95),
)
