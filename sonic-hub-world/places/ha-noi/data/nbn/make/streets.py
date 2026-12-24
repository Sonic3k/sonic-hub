"""the sets of the two streets: what each holds, its ring, its page"""
import doican, crossing as L, rings; from common import *
def draw(k, SG, what, era):
    if what == 'dc': (doican.shapes14 if era == '14' else doican.shapes98)(k, SG); return
    with L.LGF.at(k):
        for w in what.split('+'):
            if w in ('f1', 'f2'): getattr(L, w + '_98' if era == '98' else w)(k, SG, era)
            else: getattr(L, w)(k, SG, era)
