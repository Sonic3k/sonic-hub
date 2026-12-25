"""python3 plots.py : the ground of every plot, and what is left of the city's houses that a plot's edge runs through → ../out/plots.js (places/ha-noi/buildings/plots.js)"""
import json, rings, stsets, cuts, lieugiai as L
f = lambda r: [round(float(v), 1) for p in r for v in p]
if __name__ == '__main__':
    R = dict(NBN=f(rings.NBN), NBN03=f(rings.NBN03), DC=f(rings.DC), X=f(stsets.rings_('X')[0]), **{k: f(stsets.rings_(k)[0]) for k in L.RG})
    R['VC'] = f([L.LGF.pt(*p) for p in ((-60., -27.5), (-13., -16.7), (12., -9.7), (49., .6), (52., -10.), (40., -75.), (-60., -75.))])      # where Văn Cao was not yet: nobody drives north of Đội Cấn
    o = '/* The ground of the school, of Đội Cấn before it and of Liễu Giai, plot by plot (the region\'s metres, [x, z, x, z, …]).\n   Written by data/nbn/make/plots.py: not by hand. */\n' + ''.join(f"export const {'P' + k if k[0].isdigit() else k} = {json.dumps(v)};\n" for k, v in R.items())
    c = cuts.cuts(); json.dump([q for v in c.values() for q in v], open('/home/claude/nbn/out/cuts.json', 'w'))
    o += "/** what is left of the city's own houses that a plot's edge runs through: [x, z of the house's first corner, [x, z, …] what is left, [what each side is]] */\nexport const CUT = {\n" + ''.join(f"  {k}: {json.dumps(v)},\n" for k, v in c.items()) + '};\n'; open('/home/claude/nbn/out/plots.js', 'w').write(o)
