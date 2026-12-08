"""Round 7 survey: the map's cache read once into a pickle (ways with tags and world coordinates, nodes with tags).
python3 tools/w7_osm.py <osm dir> <out.pickle>   — world frame as the bake: x east, z south, metres."""
import sys, os, glob, pickle, math
import xml.etree.ElementTree as ET
LAT0, LON0 = 33.92290, -118.39500
KX = math.cos(math.radians(LAT0)) * 111320.0; KZ = 110574.0

def xz(lat, lon): return ((lon - LON0) * KX, (LAT0 - lat) * KZ)

def read(files):
    nodes, ntags, ways, rels = {}, {}, {}, {}
    for f in files:
        for ev, el in ET.iterparse(f):
            if el.tag == 'node':
                i = int(el.get('id')); nodes[i] = xz(float(el.get('lat')), float(el.get('lon')))
                t = {c.get('k'): c.get('v') for c in el if c.tag == 'tag'}
                if t: ntags[i] = t
                el.clear()
            elif el.tag == 'way':
                i = int(el.get('id'))
                ways[i] = ([int(c.get('ref')) for c in el if c.tag == 'nd'], {c.get('k'): c.get('v') for c in el if c.tag == 'tag'})
                el.clear()
            elif el.tag == 'relation':
                i = int(el.get('id'))
                rels[i] = ([(c.get('type'), int(c.get('ref')), c.get('role')) for c in el if c.tag == 'member'],
                           {c.get('k'): c.get('v') for c in el if c.tag == 'tag'})
                el.clear()
    return nodes, ntags, ways, rels

if __name__ == '__main__':
    files = sorted(glob.glob(os.path.join(sys.argv[1], '*.osm*')))
    d = read(files)
    pickle.dump(d, open(sys.argv[2], 'wb'))
    print(len(files), 'files', len(d[0]), 'nodes', len(d[2]), 'ways', len(d[3]), 'relations')
