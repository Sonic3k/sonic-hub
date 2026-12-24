"""The three hours out of doors: the city's own sun and sky (van-bao-507/data/make/light.py), and what burns here at night"""
import sys; sys.path[:0] = ["/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/data/make", "/home/claude/nh/make"]
import light as VL
EXPO = dict(sang=22., chieu=34., toi=60.)                                              # as the city's own sets (flatall.py)
WB = dict(sang=(1.17, .975, .82), chieu=(1., 1., 1.), toi=(1., 1., 1.))                 # what a camera made of the morning's blue out of doors (bake_out.py)
hour = lambda h: VL.hour(h, False)
W_ = lambda k, c=(1., .9, .74): __import__('numpy').array(c) * k
LOBBY = W_(1.15, (.97, 1., .97))                                                        # (the passage's lamps burn all day: it has no window)
LAMPS = dict(sang=dict(lobby=LOBBY), chieu=dict(lobby=LOBBY), toi=dict(lobby=LOBBY, street=W_(7., (1., .80, .52)), shop=W_(3.2, (.95, 1., 1.)), bulbg=W_(3.)))
GLOW = dict(sang=dict(lobby=6, led=1.6), chieu=dict(lobby=6, led=1.6), toi=dict(lobby=5, led=.9, street=8, shop=5, panes=1.0, board=.75, backs=.55))
