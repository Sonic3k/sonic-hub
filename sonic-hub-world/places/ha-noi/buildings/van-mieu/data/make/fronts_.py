"""python3 fronts_.py: the houses across the streets round the temple, one by one → places/ha-noi/fronts.js
Read off panoramas laid flat on each front (matpho.py): 9–10/2014 (all four streets), 1–7/2017 (Tôn Đức Thắng, Nguyễn Thái Học, the north end of Văn Miếu), 3 and 10/2018 (all but the east of Quốc Tử Giám). What a front was before
2014 no picture at hand shows house by house: there a house of three upper floors and more stands a floor or two lower in the first years, its shop behind folding leaves, thrown by dice: a guess, marked `~`"""
import sys, json, random; sys.path.insert(0, '/home/claude/vm/make')
from matpho import fronts
import numpy as np
D = '2016'                                                                      # between the pictures of 10/2014 and those of 2017
T = {
 # ── Phố Văn Miếu, the east side, north to south ──
 '10.3.123': [('', '2 #cbb98c u_win g_folding t_parapet work'), (D, '4 #e6ddcd u_french/u_alu o_lobby t_balus -')],            # an old office with blue boards, then one new house of stone and glass over three plots
 '10.3.122': [('', '2 #cbb98c u_win g_folding t_parapet work'), (D, '4 #e6ddcd u_french/u_alu o_lobby t_balus -')],
 '10.3.112': [('', '2 #c8b487 u_win g_folding t_hip work'), (D, '4 #e6ddcd u_french/u_alu o_lobby t_balus -')],
 '10.3.109': [('', '2 #b9cfd6 u_arch/u_iron g_glass t_rail glass')],
 '10.2.117': [('', '2 #c8bfa8 u_bare/u_win g_shop t_hip shop')],
 '10.2.60': [('', '1 #93a6b4 u_win g_shop t_tin shop'), (D, '1 #d6cb94 u_win g_glass t_parapet glass')],
 '10.2.61': [('', '1 #ebe8df u_arch g_glass t_neo glass')],
 '10.2.62': [('', '2 #ece9e0 u_french/u_arch g_hotel t_balus hotel')],
 '10.2.63': [('', '3 #b4604f u_tile/u_alu g_cafe t_rail cafe')],
 '10.2.64': [('', '2 #deddd0 u_win/u_cage g_shop t_tin shop'), (D, '2 #2f8f62 u_board/u_alu g_glass t_rail glass')],
 '10.2.65': [('', '2 #97634e u_win g_cafe t_tin cafe')],
 '10.2.66': [('', '2 #bfa687 u_balus g_pho t_tin pho')],
 '10.2.67': [('', '2 #b98f74 u_win g_cafe t_tin cafe')],
 '10.2.68': [('', '1 #cabb95 u_cage g_shop t_tin shop')],
 '10.2.69': [('', '2 #a9ab98 u_tin/u_win g_cafe t_tin cafe')],
 '10.2.107': [('', '1 #d2cdbd u_shut g_folding,g_shop,g_roller t_hip work'), ('2017', '1 #e2c063 u_shut g_shop,g_glass,g_house t_hip glass')],   # the long house of two floors under a flat roof: grey-white, then its ground floor yellow
 '10.2.106': [('', '1 #d2cdbd u_shut g_folding t_hip work'), ('2017', '1 #e8bf4a u_shut g_cafe t_hip cafe')],
 '10.2.105': [('', '1 #d2cdbd u_shut g_sheet t_hip -'), ('2017', '1 #e8bf4a u_shut g_cafe t_hip cafe')],
 '10.2.104': [('', '1 #cfc8b6 u_shut g_folding t_hip work'), ('2017', '2 #adb554 u_balus g_cafe t_tin cafe')],
 '10.2.103': [('', '1 #a98a62 u_balus g_hotel t_tile hotel'), ('2017', '1 #adb554 u_balus g_glass t_rail glass')],
 '10.2.102': [('', '1 #c9bfa6 u_alu g_shop t_tin shop'), ('2017', '2 #7c3f3c u_glass g_glass t_rail glass')],
 '10.2.101': [('', '1 #d6d2c4 u_cage g_folding t_tin work'), ('2017', '2 #a5b052 u_shut g_glass t_ped glass')],
 '10.2.100': [('', '2 #dcd8cb u_arch/u_win g_glass t_rail glass'), ('2017', '2 #b4ba5c u_glass/u_arch g_glass t_rail glass')],             # the round corner, pale, then lime green
 '10.2.99': [('', '3 #e0cc9a u_win/u_cage g_shop t_tin shop')],
 '10.2.78': [('', '3 #dfd9c9 u_alu g_glass t_rail glass')],
 '10.2.98': [('', '4 #cdc2bf u_french g_glass t_parapet glass')],
 '10.2.79': [('', '3 #cdc2bf u_french g_glass t_balus glass')],
 '10.2.97': [('', '1 #e9cf62 u_balus g_glass t_rail glass')],
 '10.2.96': [('', '0 #8fc0d2 - g_gate t_parapet -')],
 '10.2.83': [('', '1 #c6c3b8 u_deco g_cafe t_balus cafe')],
 '10.2.93': [('', '1 #a9cdb6 u_balus g_cafe t_hip cafe'), (D, '1 #c3c0b5 u_deco g_cafe t_balus cafe')],
 '10.2.90': [('', '1 #a5cdb4 u_balus g_shop t_neo shop'), (D, '1 #b9b7ae u_alu g_cafe t_tin cafe')],
 '10.2.91': [('', '2 #ddd6c6 u_wood/u_iron g_cafe t_tin cafe')],
 '10.2.94': [('', '3 #e2e5e6 o_band g_glass t_parapet glass')],
 '10.2.95': [('', '3 #e2e5e6 o_band g_glass t_parapet glass')],
 '10.1.51': [('', '1 #e2e5e6 o_band g_glass t_parapet glass')],
 '10.1.50': [('', '3 #eceeee o_pier o_lobby t_parapet -')],
 '10.1.49': [('', '3 #eceeee o_pier o_lobby t_parapet -')],
 # ── Phố Quốc Tử Giám, the south side, east to west ──
 '11.1.75': [('', '3 #e6d49a u_arch/u_iron g_roller t_neo work')],
 '11.1.76': [('', '3 #b7ae98 u_cage/u_bare g_folding t_tin work')],
 '11.1.77': [('', '3 #d9c9a0 u_win g_shop t_tin shop')],
 '11.1.78': [('', '2 #dfd3b0 u_balus g_glass t_rail glass')],
 '10.1.35': [('', '3 #d3bd92 u_balus/u_win g_shop t_hip shop')],
 '10.1.34': [('', '4 #d9a94a u_iron g_glass t_rail glass')],
 '10.1.31': [('', '2 #c9c2ad,#b9b5a4,#d8cba0,#cfd2cd,#d9dcd8,#cfc3a6,#b49a74,#c99a58,#c2b28c u_cage,u_tin/u_win,u_balus,u_win,u_shut/u_ped,u_cage2,u_bare/u_tin,u_tin,u_win g_roller,g_shop,g_shop,g_glass,g_house,g_shop,g_roller,g_pho,g_folding t_tin,t_rail,t_tin,t_parapet,t_ped,t_tin,t_tin,t_hip,t_tin shop,work')],
 '10.1.30': [('', '2 #6fa89e,#56687e u_glass,u_blue g_glass,g_cafe t_parapet,t_rail glass,cafe')],
 '10.1.29': [('', '2 #cfcabb,#e2ddcf,#e0dccf u_bare/u_tin,u_french,u_arch g_pho,g_glass,g_glass t_tin,t_ped,t_ped pho,glass')],
 '10.1.28': [('', '2 #dfe0d8,#d5d8cf,#e4e6e0 u_alu,u_balus,u_iron g_pho,g_shop,g_glass t_tin,t_rail,t_rail pho,shop')],
 '10.1.7': [('', '1 #b8bdbd u_alu g_cafe t_tin cafe')],
 '10.1.6': [('', '1 #cdbf9a u_win g_shop t_tin shop'), ('2013', '1 #57493f u_wood g_glass t_parapet glass')],                        # behind a screen of dark slats
 '10.1.5': [('', '1 #c9c0a4 u_cage g_shop t_tin shop'), ('2013', '1 #57493f u_wood g_glass t_parapet glass')],
 '10.1.4': [('', '2 #dcd6c4 u_alu g_shop t_tin shop')],
 '10.1.3': [('', '3 #cfc7b2 u_balus g_shop t_rail shop')],
 '10.1.2': [('', '2 #8f755d u_tin g_pho t_tin pho')],
 '10.1.1': [('', '2 #8f7e69 u_tin g_pho t_tin pho')],
 '10.1.0': [('', '2 #d9c08a u_balus/u_cage g_glass t_tin glass')],
 '9.1.221': [('', '2 #e3c04e u_win g_shop t_tin shop')],
 '9.1.213': [('', '1 #b6d0cc,#d9cfa8 u_win,u_cage g_shop,g_folding t_tin shop')],
 '9.1.212': [('', '2 #b08a5a u_win g_shop t_tin shop')],
 '9.1.211': [('', '2 #c9c2ae u_bare g_roller t_tin work')],
 '9.1.210': [('', '2 #e8d9a0,#d9cfae u_win,u_cage g_shop,g_pho t_tin,t_rail shop,pho')],
 # ── Phố Tôn Đức Thắng, the west side, south to north ──
 '9.1.111': [('', '- #eceae4 u_board/u_alu g_glass t_rail glass')],
 '9.1.107': [('', '- #eceae4 u_board/u_alu g_glass t_rail glass')],
 '9.1.110': [('', '2 #f0efe9 u_arch/u_board g_glass t_parapet glass')],
 '9.1.67': [('', '2 #dfe0d8,#cfe3df u_balus,u_blue g_folding,g_glass t_tin,t_parapet work,glass')],
 '9.1.65': [('', '3 #cfe6e2,#7fa493 u_blue,u_alu g_glass t_parapet,t_rail glass')],
 '9.1.63': [('', '1 #7fa493,#c7b489 u_alu,u_balus g_glass,g_shop t_rail,t_tin glass,shop')],
 '9.1.62': [('', '3 #e6e6e0 u_iron/u_balus g_shop t_tin shop')],
 '9.1.61': [('', '2 #d99a55 u_board/u_cage g_glass t_balus glass')],
 '9.1.60': [('', '3 #dfe0da u_french g_glass t_neo glass')],
 '9.1.59': [('', '1 #c9bf9a u_board g_shop t_tin shop')],
 '9.1.58': [('', '1 #c9bf9a u_board g_shop t_tin shop')],
 '9.1.57': [('', '1 #c2b285 u_win g_shop t_tin shop')],
 '9.1.19': [('', '3 #ecd79a u_arch/u_blue,u_blue,u_arch/u_blue g_glass t_neo,t_parapet,t_neo glass')],
 '9.1.18': [('', '3 #ecd79a u_blue,u_arch/u_french g_glass t_parapet,t_neo glass')],
 '9.1.17': [('', '3 #7a4a3a u_wood g_pho t_tile pho')],
 '9.1.16': [('', '3 #d8d4c8 u_alu/u_balus g_glass t_tin glass')],
 '9.1.15': [('', '3 #eef0ef u_alu g_glass t_parapet glass')],
 '9.1.14': [('', '2 #e2c45e u_cage/u_win g_shop t_tin shop')],
 '9.1.13': [('', '2 #e6c85c u_win g_glass t_rail glass')],
 '9.2.104': [('', '3 #e6c85c u_win g_glass t_tin glass')],
 '9.2.103': [('', '3 #e3c14f u_win g_pho t_tin pho')],
 '9.2.102': [('', '2 #c9c7b8 u_cage2 g_shop t_tin shop')],
 '9.2.101': [('', '2 #c8bda6 u_win/u_cage g_shop t_tin shop')],
 '9.2.100': [('', '2 #b9bcbc u_alu g_glass t_tin glass')],
 '9.2.99': [('', '2 #d4d6d8 u_french g_glass t_tin glass')],
 '9.2.98': [('', '3 #cfc39f u_inox/u_iron g_glass t_ped glass')],
 '9.2.97': [('', '1 #8a4f45 u_board g_pho t_parapet pho'), ('2018', '1 #9fb6c6 u_blue g_glass t_parapet glass')],
 '9.2.96': [('', '1 #6a463c u_board g_pho t_rail pho')],
 '9.2.95': [('', '4 #dcc489 u_alu g_glass t_parapet hotel')],
 '9.2.94': [('', '2 #d8cda8 u_balus/u_iron g_shop t_rail shop')],
 '9.2.93': [('', '1 #d9d4c2 u_win g_shop t_tin shop')],
 '9.2.92': [('', '1 #d9cf9f u_balus g_glass t_tin glass')],
 '9.2.91': [('', '3 #dfe3e6 u_win g_shop t_rail shop')],
 '9.2.90': [('', '3 #dfe3e6 u_win g_shop t_rail shop')],
 '9.2.89': [('', '1 #a89f8a u_win g_folding t_tin work'), (D, '3 #b9d3e3 u_glass g_glass t_parapet glass')],                                  # low, dark behind its tree; then a house of blue glass
 '9.2.87': [('', '1 #dcb24c u_shut g_shop t_tile shop')],
 '9.2.88': [('', '1 #dcb24c u_shut g_pho t_tile pho')],
 '9.2.85': [('', '1 #c8ab5e u_balus g_pho t_tile pho')],
 '9.2.64': [('', '1 #e4e2da u_cage2,u_alu g_shop t_tile,t_tin shop')],
 '9.2.63': [('', '1 #c9b98a u_tin g_glass t_tin glass')],
 '9.2.60': [('', '1 #c9b98a u_tin g_glass t_tin glass')],
 '9.2.61': [('', '1 #cfcabc u_win g_glass t_tin glass')],
 '9.2.62': [('', '2 #c9c6bb u_win g_glass t_rail glass')],
 '9.2.147': [('', '3 #6fb3a6 u_glass g_glass t_parapet glass')],
 '9.2.44': [('', '3 #d9c9a4 u_arch g_shop t_hip shop')],
 '9.2.43': [('', '3 #cfcabb u_alu/u_balus g_shop t_tin shop')],
 '9.2.42': [('', '2 #dcdcd2 u_balus g_glass t_tin glass')],
 '9.2.41': [('', '3 #e9eaec u_blue g_glass t_parapet glass')],
 '9.2.40': [('', '3 #e6e3da u_blue/u_alu g_glass t_parapet glass')],
 '9.2.39': [('', '2 #d9c9a0 u_balus g_cafe t_tin cafe'), (D, '3 #6fb4b4 u_iron g_glass t_tin glass')],                                       # a tea house's balcony, then four narrow floors in turquoise
 '9.2.38': [('', '1 #c9c5ae u_balus g_shop t_tin shop')],
 '9.2.37': [('', '4 #a9b5b8 u_glass g_roller t_parapet work')],
 '9.2.36': [('', '1 #c5c2ae u_balus g_roller t_rail work')],
 '9.2.35': [('', '1 #e6e2d8 u_board g_glass t_parapet glass')],
 '9.2.34': [('', '2 #e6e2d8 u_board/u_win g_glass t_parapet glass')],
 '9.3.59': [('', '2 #8a8676 u_win g_shop t_tin shop')],
 '9.3.58': [('', '2 #8f8b7a u_cage g_shop t_tin shop')],
 '9.3.57': [('', '2 #c9c6a8 u_cage g_pho t_tin pho')],
 '9.3.56': [('', '2 #e6d08c u_win g_shop t_tin shop'), (D, '1 #59636a u_glass g_glass t_rail glass')],
 '9.3.55': [('', '2 #e2cf9a u_balus g_pho t_rail pho'), (D, '5 #b9bcbd u_alu o_lobby t_parapet -')],                                          # two cream houses, then a grey one of seven floors
 '9.3.54': [('', '2 #e6d3a0 u_cage g_pho t_tin pho'), (D, '5 #b9bcbd u_alu o_lobby t_parapet -')],
 '9.3.124': [('', '1 #c9a25a u_win g_folding t_tile work'), (D, '1 #b8443c u_board g_shop t_rail glass')],
 '9.3.123': [('', '0 #c9a25a - g_folding t_tin work'), (D, '1 #b8443c u_board g_shop t_rail glass')],
 '9.3.126': [('', '2 #d9d0b8 u_iron g_shop t_tin shop')],
 '9.3.122': [('', '2 #cfd8c4 u_iron/u_arch g_glass t_rail glass')],
 '9.3.121': [('', '2 #e0d2b2 u_french g_shop t_neo glass')],
 '9.3.131': [('', '2 #d9cba6,#5b2c34 u_balus,u_board g_shop,g_glass t_tin glass')],
 '9.3.120': [('', '3 #7f9ab4 u_board/u_win g_glass t_tin glass')],
 '9.3.119': [('', '1 #2f3b38 u_board g_glass t_parapet glass')],
 '9.3.115': [('', '4 #d8cfc0 u_french/u_alu o_lobby t_parapet -')],
 '9.3.116': [('', '4 #d8cfc0 u_french/u_alu o_lobby t_parapet -')],
 # ── Phố Nguyễn Thái Học, the north side, west to east ──
 '9.3.16': [('', '1 #e9cf96 - - - - 3 villa'), (D, '1 #ecd0ae - - - - 3 villa')],                                                              # an office of the French years: two floors, green shutters, a tiled roof; ochre, then pink-cream
 '9.3.31': [('', '1 #cfd6cf u_balus g_shop t_tin shop'), (D, '2 #3f4c48 u_board/u_tin g_glass t_tin glass')],
 '9.3.30': [('', '1 #e9e7e0 u_arch g_glass t_rail glass')],
 '10.3.195': [('', '1 #b9cf6a u_shut g_glass t_parapet glass'), (D, '1 #dfe0cf u_shut g_glass t_parapet glass')],
 '10.3.196': [('', '2 #e3cdb9 i_win g_house t_balus -')],
 '10.3.47': [('', '1 #e9d98f u_shut g_glass t_hip glass')],
 '10.3.46': [('', '1 #e9d98f u_shut g_shop t_hip shop')],
 '10.3.24': [('', '1 #e9ebe8 - - - - 3 villa')], '10.3.25': [('', '2 #e9ebe8 - - - - 3 villa')], '10.3.26': [('', '2 #e9ebe8 - - - - 3 villa')],   # white villas with dark shutters behind their railings
}
OLDER = dict(u_french='u_balus', u_glass='u_win', u_blue='u_win', u_alu='u_cage', u_iron='u_cage2', u_inox='u_cage', u_tile='u_bare', u_board='u_win', u_arch='u_arch', o_band='u_win', o_pier='u_win'); WORN = ['#c8ba94', '#b9ad92', '#cbb074', '#a9b49c', '#b3a68c', '#c6b89c', '#bba380', '#c0b288', '#cfc7b4']
def older(i, s):
    """what stood there in the first years, by dice (a guess): None where nothing calls for it"""
    r = random.Random(hash_(i)); q = s.split(' ');
    if len(q) > 6 or q[0] == '-' or q[3] in ('-', 'o_lobby', 'g_hotel'): return None
    n = int(q[0]); up = '/'.join(OLDER.get(u, u) for u in q[2].replace(',', '/').split('/')[:2]) if q[2] != '-' else '-'
    if n < 3 and q[3].split(',')[0] != 'g_glass': return None
    m = n - (1 if n < 4 else 2) if n >= 3 else n; year = r.choice(['2003', '2004', '2006', '2007', '2008'] if n >= 3 else ['2003', '2005', '2006'])
    return year, f"{m} {r.choice(WORN)} {up} {r.choice(['g_folding', 'g_shop', 'g_shop', 'g_roller'])} {r.choice(['t_tin', 't_parapet', 't_tin', 't_hip'])} {r.choice(['shop', 'work'])}"
def hash_(s): h = 5381; [h := (h * 33 ^ ord(c)) & 0xffffffff for c in s]; return h
def main():
    F = {f"{f['sq'][0]}.{-f['sq'][1]}.{f['n']}": f for f in fronts(1600, -800, 2400, 200)}; rows = []; miss = []
    for i, L in T.items():
        if i not in F: miss.append(i); continue
        L = list(L); o = older(i, L[0][1])
        if o and (len(L) == 1 or o[0] < L[1][0]): L = [('', o[1])] + [(o[0], L[0][1])] + L[1:]
        st = []
        for d, s in L:
            q = s.split(' '); st.append([d, '-' if q[0] == '-' else int(q[0])] + q[1:6] + ([int(q[6]), q[7]] if len(q) > 6 else []))
        rows.append([round(float(F[i]['c'][0]), 1), round(float(F[i]['c'][1]), 1), *st])
    src = '''/* The houses across the streets round Văn Miếu, one by one: what a front was from which day on. Not a row (rows.js: a street's habits) and not a building of its own: the city's own parts, chosen by hand.

     [x, z, [from, storeys over the ground floor, '#paint', 'upper floors', 'ground floor', 'head', 'what its boards sell', kind, style], …]

   x, z: the middle of the house's corners in the region's metres (engine/city/work.js: known). from '': always. '-': as the dice have it, or as high as the map has it. Floors are parted by a stroke, from the first up; bays of one front,
   each its own, by a comma. kind, style: rules.js. Made by buildings/van-mieu/data/make/fronts_.py: there every house has its line, and what was seen.

   src: panoramas from the street, laid flat on each front: 9–10/2014 (all four streets), 1–7/2017 (Tôn Đức Thắng, Nguyễn Thái Học, the north end of Văn Miếu), 3 and 10/2018 (all but the east of Quốc Tử Giám). What changed between two of
   them changes here in the middle. What a front was before 2014 no picture at hand shows house by house: a house of three upper floors or more stands a floor or two lower until some year from 2003 to 2008, a glazed shop is one of
   folding leaves until then, both thrown by dice: guessed. No name of a shop is kept. */
export const FRONTS = [
'''
    src += ''.join('  ' + json.dumps(r, separators=(', ', ': '), ensure_ascii=False).replace('"', "'") + ',\n' for r in rows) + '];\n'
    src += '''
/* What of the ground there is known by itself. LAID: a pavement laid anew: the map's pavements of the sort `own` whose middle lies in the box wear the tiles of the sort `as` from that day on. DIVIDED: what parts two roadways there,
   in the place of what the map's reader threw */
export const LAID = [
  { box: [1880, -520, 1927, 10], own: 4, as: 1, from: '2017-06', src: 'Tôn Đức Thắng, the west pavement: dark bricks in the panoramas of 4/2017, pale slabs of stone in those of 10/2018' },
];
export const DIVIDED = [
  { box: [1890, -520, 1950, 10], as: 'rail', src: 'Tôn Đức Thắng: white railings on posts between the roadways in the panoramas of 10/2014' },
];
'''
    open('/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/fronts.js', 'w').write(src); print(len(rows), 'houses;', 'not found', miss)
if __name__ == '__main__': main()
