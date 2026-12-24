"""the streets' sets for bake.py: what each draws, its ring, whose shade falls on it"""
import signs, sboards, numpy as np; from common import M
_a = {}
def atlas():
    if not _a: SG = signs.Atlas('b_pho', 4096); sboards.boards(SG); SG.pack(); M.update(SG.mat()); _a['x'] = SG
    return _a['x']
def st(what, era):
    def f(k): import streets; streets.draw(k, atlas(), what, era)
    return f
def rings_(*n):
    import lieugiai as L, crossing
    o = []
    for i in n: g = crossing.ringx() if i == 'X' else L.P_(L.RG[i]); o.append(np.array(L.LGF.back(g).exterior.coords)[:-1])
    return o
def register(reg):
    import rings
    reg('dc14', st('dc', '14'), [rings.DC, rings.NBN], sc=1.0, dirt=.7); reg('dc98', st('dc', '98'), [rings.DC, rings.NBN], sc=1.0, low=.62, dirt=.8)
    for e in ('98', '10', '14'):
        l = .62 if e == '98' else 1.; f = '98' if e == '98' else '10'; q = lambda n: '' if f == '10' else '_98'
        reg('x' + e, st('x', e), rings_('X', '1W', '1E', '1M'), sc=1., low=l, dirt=.5, others=[('f1', f)])
        reg('m1' + e, st('m1', e), rings_('1M', '1W', '1E', 'X', '2W', '2E'), sc=1., low=l, dirt=.4, others=[('f1', f)], W=1024)
    for e in ('98', '10'):
        l = .62 if e == '98' else 1.
        reg('f1' + e, st('f1', e), rings_('1W', '1E', '1M', 'X'), sc=1., low=l, dirt=.6, others=[('m1', e)]); reg('f2' + e, st('f2', e), rings_('2W', '2E', '2M', '1W', '1E'), sc=1., low=l, dirt=.65, others=[('m2', e)]); reg('m2' + e, st('m2', e), rings_('2M', '2W', '2E'), sc=1., low=l, dirt=.4, others=[('f2', e)], W=1024)
        reg('f3' + e, st('f3', e), rings_('3W', '3E', '3M'), sc=1., low=l, dirt=.55, others=[('m3', e)]); reg('m3' + e, st('m3', e), rings_('3M', '3W', '3E'), sc=1., low=l, dirt=.4, others=[('f3', e)], W=1024)
    reg('m314', st('m3', '14'), rings_('3M14', '3W', '3E'), sc=1., dirt=.45, others=[('f3', '10')], W=1024); reg('fly14', st('fly', '14'), rings_('FLY', '3W', '3E', '3M'), sc=1., dirt=.45, W=1024, near=40)
