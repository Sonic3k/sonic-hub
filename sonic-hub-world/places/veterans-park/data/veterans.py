"""Veterans Park as it was on the evening of 22/8/2021: all of the place's shapes."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../south-bay/data/att')]
import numpy as np; from kit import Kit
def made(parts=None):
    """parts: names of the pieces (ground house things green), all of them when none is named"""
    g = Kit(lm=9); g.step = .9; on = lambda n: parts is None or n in parts
    if on('ground'): import ground; ground.build(g)
    if on('house'): import house; house.build(g)
    if on('things'): import things; things.build(g)
    if on('green'): import green; green.build(g)
    return g
