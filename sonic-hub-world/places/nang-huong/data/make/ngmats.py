"""What stands out of doors wears"""
from nhmats import M, _t, _w
_o = lambda m, t, c='#ffffff', r=.9, **k: dict(map=m, color=c, tile=list(t), rough=r, **k)
_p = lambda m, **k: dict(map=m, color='#ffffff', tile=[1, 1], clamp=True, rough=.45, **k)
M.update(
 stucco=dict(map='stucco', nmap='oldpaint_n', color='#ffffff', tile=[4.2, 4.2], rough=.92, nk=.2), asphalt=_o('asph', (3., 3.), '#dcd9d4', .95), paving=_o('yardpave', (2.4, 2.4)), yard=_o('yardpave', (2.4, 2.4), '#d2cfca'), pinkpave=_o('pinkpave', (2.4, 2.4)), lanecon=_o('lanecon', (4., 4.), '#e0d6c6', r=.93), kerbst=dict(map='concrete', nmap='concrete_n', color='#cfcbc2', tile=[1.2, 1.2], rough=.9, nk=.5),
 podium=_o('podium', (3.6, 2.4), r=.34), dgranite=_o('podium', (3.6, 2.4), '#77716d', .22), stepst=_o('stepst', (1.2, .6), r=.4), ctwall=dict(map='stucco', color='#ffffff', tile=[5.1, 5.1], rough=.9),
 pierc=dict(map='stucco', nmap='concrete_n', color='#c3c0b5', tile=[5.2, 5.2], rough=.95, nk=.25), girder=dict(map='stucco', nmap='concrete_n', color='#c9c6bb', tile=[6.4, 6.4], rough=.95, nk=.2),
 lobbyw=dict(map='stucco', color='#fbf4e2', tile=[5.1, 5.1], rough=.85), lobbytile=_o('tile_', (.6, .6), '#e9dcc4', .3), lobbyfl=_o('tile_', (1.2, 1.2), '#cfc6b8', .22), lobbylit=dict(color='#ffffff', emi=(.95, 1, 1), lamp='lobby', rough=.4), liftled=dict(color='#ff3a1e', emi=(1, .16, .06), lamp='led', rough=.5),
 ctcream=dict(map='stucco', color='#f3efe8', tile=[5.1, 5.1], rough=.9), ctpink=dict(map='stucco', color='#e6c4ab', tile=[5.1, 5.1], rough=.9), ctpale=dict(map='stucco', color='#efdccf', tile=[5.1, 5.1], rough=.9),
 clay=dict(map='clay', nmap='clay_n', color='#ffc9ac', tile=[1.2, 1.2], rough=.85, nk=.9), tin=dict(map='tin', nmap='tin_n', color='#ffffff', tile=[.76, .76], rough=.5, nk=.8), wins=_p('ngwin'), winlit=dict(map='ngwin', emap='ngwin', emi=(1, 1, 1), lamp='panes', color='#ffffff', tile=[1, 1], clamp=True, rough=.4),
 backs=_p('ngback'), backlit=dict(map='ngback', emap='ngback', emi=(1, .86, .62), lamp='backs', color='#ffffff', tile=[1, 1], clamp=True, rough=.5),
 signs=_p('ngsign'), signlit=dict(map='ngsign', emap='ngsign', emi=(1, 1, 1), lamp='board', color='#ffffff', tile=[1, 1], clamp=True, rough=.4), goods=_p('nggoods'), street_=dict(color='#ffffff', emi=(1, .72, .36), lamp='street', rough=.4), shoplit=dict(color='#ffffff', emi=(.95, 1, 1), lamp='shop', rough=.4),
 rails=dict(map='rails', color='#ffffff', tile=[1, 1], rough=.5, two=True, alpha='cut'), railx=dict(map='railx', color='#ffffff', tile=[1, 1], rough=.5, two=True, alpha='cut'),
 seethru=dict(color='#8fa6a4', rough=.05, opacity=.34, gflag=2, shine=1), carglass=dict(color='#10161a', rough=.06), poin=dict(color='#ffffff', rough=.6, two=True, thin=.3), concst=dict(map='concrete', nmap='concrete_n', color='#aaa59a', tile=[1.6, 1.6], rough=.95, nk=.7), white_=dict(color='#e9e8e2', rough=.8))
