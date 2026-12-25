"""What the quarters are measured on, fetched and unpacked into osm/ beside this (git does not keep it):

    python3 source.py            # the open map, nine boxes (once each, a pause between) → osm.pkl
    node squares.mjs             # the city's own squares there, out of ../../world/city → squares.json
    python3 source.py blocks     # the blocks between the city's roadways: the park's, Thiền Quang's → blocks.pkl

Map data © OpenStreetMap contributors, ODbL. crowns.json and pale.json (kept here) are measurements off the aerial picture of 19/6/2012: the trees' crowns [x, z, radius] and the outlines of pale paving, in the region's metres."""
import os, pickle, subprocess, sys, time, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; OUT = os.environ.get('KHU_SRC', HERE + 'osm/'); LAT = [21.004, 21.0125, 21.021, 21.0295]; LON = [105.836, 105.842, 105.848, 105.854]
def fetch():
    os.makedirs(OUT, exist_ok=True)
    for i in range(3):
        for j in range(3):
            f = f'{OUT}m_{i}_{j}.osm'
            if os.path.exists(f) and os.path.getsize(f) > 1000: continue
            subprocess.run(['curl', '-sSf', '-o', f, f'https://api.openstreetmap.org/api/0.6/map?bbox={LON[j]},{LAT[i]},{LON[j + 1]},{LAT[i + 1]}'], check=True); time.sleep(4)
def read():
    N, W, R = {}, {}, {}
    for i in range(3):
        for j in range(3):
            for e in ET.parse(f'{OUT}m_{i}_{j}.osm').getroot():
                t = {c.get('k'): c.get('v') for c in e if c.tag == 'tag'}
                if e.tag == 'node': N[int(e.get('id'))] = (float(e.get('lat')), float(e.get('lon')), t)
                elif e.tag == 'way': W[int(e.get('id'))] = ([int(c.get('ref')) for c in e if c.tag == 'nd'], t)
                elif e.tag == 'relation': R[int(e.get('id'))] = ([(c.get('type'), int(c.get('ref')), c.get('role')) for c in e if c.tag == 'member'], t)
    pickle.dump((N, W, R), open(OUT + 'osm.pkl', 'wb')); print(len(N), 'nodes', len(W), 'ways', len(R), 'relations')
def blocks():
    from lay import box, city, parts, unary_union, Point
    G = {}
    for i in range(15, 20):
        for j in range(-1, 9):
            for ty, _, g in city(f'{i}_{j}'): G.setdefault(ty, []).append(g)
    U = {ty: unary_union(g) for ty, g in G.items()}; P = parts(box(3000, -150, 4000, 1600).difference(U[0].buffer(.05)), 50); at = lambda x, z: max((p for p in P if p.buffer(1).contains(Point(x, z))), key=lambda p: p.area)
    pickle.dump((U, at(3507, 32), at(3498, 785)), open(OUT + 'blocks.pkl', 'wb')); print({k: round(v.area) for k, v in U.items()})
if __name__ == '__main__': blocks() if 'blocks' in sys.argv else (fetch(), read())
