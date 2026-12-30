"""Griffith Observatory and its hill as they were on 19/9/2015: all of the place's shapes."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../south-bay/data/att')]
import numpy as np; from kit import Kit, hexlin; import mats
ALIAS, KEEP = {}, set()
def made(parts=None):
    """parts: names of the pieces (obs | ground things plants), all of them when none is named"""
    g = Kit(lm=9); g.step = .9; on = lambda n: parts is None or n in parts
    if on('obs'): import obs; obs.build(g)
    if on('ground'): import ground; ground.build(g)
    if on('things'): import things; things.build(g)
    if on('east'): import east; east.build(g)
    if on('green'): import green; green.site(g)
    return g
def around():
    """the hills, what grows on the slopes, the rings of picture beyond (a file of its own: its light is reckoned, not followed)"""
    g = Kit(lm=0); import hills, green; at = dict(net=g.nv); hills.net(g); at['under'] = g.nv; hills.under(g); at['grown'] = g.nv; green.slopes(g); at['sign'] = g.nv; hills.sign(g); at['rings'] = g.nv; hills.rings(g); at['end'] = g.nv; g.quad([-1, -280, 30], [0, -280, 30], [0, -280, 31], [-1, -280, 31], 'slope', lm=4); return g, at          # (one small sheet deep under the hill: the packer wants something for its page of light)
