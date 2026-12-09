"""Reads every box of the cache (osm/*.osm) into one map: nodes, ways and relations, each once, their points in the
world's metres (x east, z south of the middle of Cebu IT Park). Map data (c) OpenStreetMap contributors, ODbL."""
import os, glob, math, pickle
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__))
LAT0, LON0 = 10.3310, 123.9055
KX = math.cos(math.radians(LAT0)) * 111320.0; KZ = 110574.0
def xz(lat, lon): return ((lon - LON0) * KX, (LAT0 - lat) * KZ)
def latlon(x, z): return (LAT0 - z / KZ, LON0 + x / KX)

class Map:
    def __init__(self): self.nodes = {}; self.ntags = {}; self.ways = {}; self.rels = {}
    def pts(self, wid):
        return [self.nodes[n] for n in self.ways[wid][1] if n in self.nodes]

def load(cache=os.path.join(HERE, 'osm')):
    pk = os.path.join(cache, '_map.pickle'); files = sorted(glob.glob(os.path.join(cache, '*.osm')))
    stamp = [(os.path.basename(f), os.path.getsize(f)) for f in files]
    if os.path.exists(pk):
        with open(pk, 'rb') as f: m, st = pickle.load(f)
        if st == stamp: return m
    m = Map()
    for fn in files:
        for ev, el in ET.iterparse(fn, events=('end',)):
            if el.tag == 'node':
                i = int(el.get('id')); m.nodes[i] = xz(float(el.get('lat')), float(el.get('lon')))
                t = {c.get('k'): c.get('v') for c in el.findall('tag')}
                if t: m.ntags[i] = t
                el.clear()
            elif el.tag == 'way':
                i = int(el.get('id'))
                if i not in m.ways: m.ways[i] = ({c.get('k'): c.get('v') for c in el.findall('tag')}, [int(n.get('ref')) for n in el.findall('nd')])
                el.clear()
            elif el.tag == 'relation':
                i = int(el.get('id'))
                if i not in m.rels: m.rels[i] = ({c.get('k'): c.get('v') for c in el.findall('tag')}, [(x.get('type'), int(x.get('ref')), x.get('role')) for x in el.findall('member')])
                el.clear()
    with open(pk, 'wb') as f: pickle.dump((m, stamp), f)
    return m
