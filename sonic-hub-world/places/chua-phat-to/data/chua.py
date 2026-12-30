"""The temple's forecourt at 905 Orange Ave, Long Beach, on the first evening of Tết, 1/2/2022: all of its shapes."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../south-bay/data/att')]
from kit import Kit
def made(parts=None):
    import temple, altar, court
    g = Kit(lm=26); g.step = .5; on = lambda n: parts is None or n in parts; C = altar.Candles()
    if on('temple'): temple.build(g)
    if on('altar'): altar.build(g, C)
    if on('court'): court.build(g)
    if on('round'): import round_; round_.build(g)
    g.flames = C.at; return g
