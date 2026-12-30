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
    if on('plants'): import plants; plants.build(g)
    return g
