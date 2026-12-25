"""python3 pho.py: the houses across the streets round the park, the lake and the station, one by one → places/ha-noi/khu/pho.js (the same rows as places/ha-noi/fronts.js, whose head says how one reads)
Read off panoramas from the street laid flat on each front (only looked at, none kept): September and October 2014 (Nguyễn Du, Trần Bình Trọng, Lê Duẩn's east side, Trần Hưng Đạo), January and February 2017, October 2018 and June 2019
(all of them; the houses of Lê Duẩn's west side over the railway). What changed between two of them changes here in the middle. What a front was before 2014 no picture at hand shows house by house: there a house of three upper floors and
more stands a floor or two lower until some year from 2003 to 2008, a glazed shop is one of folding leaves until then, both thrown by dice: a guess. Where trees or a bus hid a front it is not listed: the city's own dice have it.
A house is named by the city's own numbers (squares.json): the square's two and its place in it. No name of a shop is kept."""
import json, os, random, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.environ.get('KHU_SRC', os.path.join(HERE, 'osm'))
D = '2016'                                                                      # between the pictures of 9–10/2014 and those of 1–2/2017
SPEC = 'kinh,kinh,kinh,kinh,kinh,kinh,kinh,glass'                               # Lê Duẩn from the station on: spectacles, shop beside shop
WOOD, LAMP = 'go,go,go,go,go,work', 'den,den,den,den,den,den,den,den,den,den,den,den,den,den,den,den,den,den,den,den,glass'  # its other side, behind the railway: furniture, lamps
T = {
 # ── Phố Nguyễn Du, the north side, west to east: over the lake ──
 '16.0.70': [('', '4 #dc8fa6 u_french g_glass t_rail glass')], '16.0.69': [('', '4 #dc8fa6 u_french g_glass t_rail glass')], '16.0.68': [('', '4 #dc8fa6 u_french g_glass t_rail glass')],      # the pink corner with white doors
 '16.0.67': [('', '3 #e3cf9a u_board/u_iron/u_arch g_glass t_tile glass')], '16.0.66': [('', '2 #ddc68f u_win g_sheet t_parapet -')],
 '16.0.63': [('', '3 #8fb8d4 o_band o_lobby t_parapet - 2 office')], '16.0.62': [('', '3 #8fb8d4 o_band o_lobby t_parapet - 2 office')],                                                           # a blue office behind its yard
 '16.0.61': [('', '0 #b9c9d0 - g_gate t_parapet -')], '16.0.60': [('', '1 #cfc6b0 u_alu g_house t_parapet -')], '16.0.59': [('', '0 #c9c4b6 - g_gate t_parapet -')],
 '16.0.58': [('', '0 #a9a08c - g_sheet t_hip -'), ('2017', '0 #8c7a62 - g_cafe t_hip cafe')],
 '16.0.139': [('', '0 #a9b38a,#c9c2ad,#3f8f5f,#b9b38f,#c4b48c - g_shop,g_pho,g_glass,g_shop,g_folding t_tin pho,shop'), ('2017-06', '0 #efece2 - g_cafe,g_gate,g_cafe,g_cafe t_tile cafe')],    # low shops and a bank; then a white eating house in a garden
 '16.0.56': [('', '0 #3f8f5f - g_glass t_parapet glass'), ('2017-06', '0 #efece2 - g_cafe t_tile cafe')], '16.0.55': [('', '2 #b6c88c u_shut g_folding t_tin shop'), ('2017-06', '1 #f0eee6 u_shut g_cafe t_tile cafe')],
 '16.0.54': [('', '2 #b6c88c u_shut g_folding t_tin shop'), ('2017-06', '2 #f0eee6 u_shut g_cafe t_tile cafe')], '16.0.53': [('', '1 #cfc7b4 u_shut g_cafe t_tile cafe')],
 '16.0.52': [('', '0 #b5ad98 - g_cafe,g_pho,g_cafe t_hip cafe 0 old'), ('2012', '7 #8f9a90 b_net b_foot b_top - 9 site'), ('2015', '7 #d9cfbb u_blue o_lobby t_parapet - 2 glass')],               # under a banyan a café; its site; the hotel
 '16.0.51': [('', '4 #b08f72 o_band o_lobby t_parapet - 2 office')], '16.0.50': [('', '5 #b08f72 o_band o_lobby t_parapet - 2 office')],
 '17.0.52': [('2012', '1 #f1ecdc u_arch g_glass t_parapet - 10 hall')], '17.0.51': [('2012', '1 #f1ecdc u_arch g_glass t_parapet - 10 hall')],                                                       # a hall of white pointed arches
 '17.0.49': [('', '1 #e4decb u_shut g_gate t_tile -'), ('2018', '0 #4f8a63 - g_sheet t_hip -')], '17.0.50': [('', '1 #e4decb u_shut g_gate t_tile -'), ('2018', '0 #4f8a63 - g_sheet t_hip -')],
 '17.0.44': [('', '2 #d6cdb6 u_win g_house t_parapet -')], '17.0.47': [('', '2 #ece6d4 u_alu,u_balus,u_balus,u_balus,u_balus,u_alu,u_alu g_house,g_house,g_gate t_parapet -')],
 # ── Phố Trần Bình Trọng, the west side; Phố Quang Trung, the east side; Phố Trần Nhân Tông, west of the lake ──
 '16.0.155': [('', '4 #d8a645 i_state i_state t_parapet - 4 bureau')], '16.0.12': [('', '2 #b9b5aa u_bare g_cafe t_tin cafe')], '16.0.11': [('', '2 #a9b0b2 u_bare g_cafe t_parapet cafe')], '16.0.10': [('', '1 #a99b86 u_cage2 g_gate t_tin - 0 old')],
 '16.0.9': [('', '2 #c9bb96 u_alu g_glass t_parapet glass 2 office')],                                                                                                                              # a clinic
 '18.1.31': [('', '3 #d9d4c8 u_balus g_glass t_rail glass')], '18.1.30': [('', '3 #d5d0c4 u_balus g_glass t_rail glass')], '18.1.29': [('', '3 #e6e2d8 u_arch g_shop,g_shop,g_tin t_balus work')],      # arches and balustrades over wickerwork
 '18.1.28': [('', '2 #cfc7b4 u_win g_glass t_tin glass'), (D, '3 #45454a u_glass/u_glass/u_board g_glass t_parapet glass')], '18.1.27': [('', '2 #cfc7b4 u_win g_glass t_tin glass'), (D, '3 #45454a u_glass/u_glass/u_board g_glass t_parapet glass')],
 '15.2.48': [('', '2 #cfc7b4 u_win g_pho t_tin pho')], '15.2.47': [('', '5 #c9cdcc u_glass g_glass t_parapet glass')], '15.2.46': [('', '4 #ece8de u_balus g_glass t_tile glass')], '15.2.45': [('', '3 #ded8c8 u_inox/u_balus g_glass t_tin glass')],
 '15.2.44': [('', '5 #d8cbbd u_alu/u_win g_glass t_parapet glass')], '16.2.4': [('', '5 #d8cbbd u_alu/u_win g_glass t_parapet glass')], '16.2.3': [('', '4 #d8cbbd u_alu/u_win g_glass t_parapet glass')], '16.2.2': [('', '3 #cfdcd6 u_tin/u_win/u_bare g_cafe t_tin cafe')],
 # ── Phố Nguyễn Đình Chiểu, across from the park, north to south ──
 '18.2.74': [('', '1 #d6d2c8 u_win g_roller t_parapet work')], '18.2.72': [('', '2 #cfd5d2 u_alu/u_blue g_shop t_parapet shop')], '18.2.71': [('', '2 #a9c9d0 u_blue g_glass t_rail glass')], '18.2.70': [('', '1 #d8c39a u_cage g_shop t_tin shop')],
 '18.2.69': [('', '1 #b9b1a0 u_tin g_pho t_tin work')], '18.2.68': [('', '2 #b39a90 u_win g_roller t_parapet work')], '18.2.67': [('', '2 #c9d4b4 u_win g_shop t_tin shop')], '18.2.79': [('', '3 #c4d3b0 u_board/u_alu g_shop t_parapet work')],
 '18.2.66': [('', '3 #dfe3e6 u_shut g_pho t_tin work')], '18.2.80': [('', '4 #cbb99a u_cage g_roller t_tin shop')], '18.2.65': [('', '4 #e0d6c2 u_inox g_house t_rail -')],
 '18.2.101': [('', '0 #c9c2b2 - g_gate t_parapet -')], '18.2.100': [('', '2 #f0efec u_alu g_glass t_parapet glass')], '18.2.99': [('', '2 #cbbd9f u_balus g_cafe t_rail cafe')], '18.2.98': [('', '3 #e8e4da u_french g_cafe t_parapet cafe')], '18.2.97': [('', '4 #eae4d4 u_balus g_house t_balus -')],
 '19.3.173': [('', '2 #eceae4 u_win g_gate t_ped -')], '19.3.170': [('', '2 #e9e7e1 u_win,u_alu g_gate,g_house,g_shop t_parapet shop')], '19.3.168': [('', '2 #cfc9bb u_win g_shop t_tin shop')], '19.3.169': [('', '1 #c9c2b2 u_win g_shop t_parapet shop')], '19.3.167': [('', '1 #e6e2d8 u_win g_pho t_tin cafe')],
 '19.3.165': [('', '2 #8f9a7c u_tin g_gate t_tin -')], '19.3.166': [('', '3 #c7c3ba u_cage/u_tin g_house t_tin -')], '19.4.74': [('', '3 #d9d3c4 u_balus g_shop t_rail shop'), (D, '4 #6a9a78 u_balus g_cafe t_rail cafe')],                         # green from top to bottom, plants on every sill
 '19.4.73': [('', '2 #dfba7c u_balus g_roller2 t_tin -')], '19.4.72': [('', '3 #dcb778 u_balus g_folding t_rail shop')], '19.4.71': [('', '3 #dfd8cb u_iron g_glass t_rail glass')], '19.4.69': [('', '4 #d8d6d2 u_alu g_roller t_rail work')],
 '19.4.70': [('', '1 #cfa877,#b9a890,#c7b9a2 u_deco,u_win,u_balus g_folding,g_shop,g_glass t_tile shop')], '19.4.10': [('', '2 #d9d3c4 u_win g_folding,g_house,g_shop t_tin shop'), ('2018', '3 #f0efeb u_alu,u_alu,u_french g_folding,g_house,g_glass t_ped glass')],
 '19.4.11': [('', '2 #ece9e0 u_french g_gate t_ped -')], '19.4.17': [('', '0 #8a9a70 - g_gate t_tile -')], '19.4.18': [('', '2 #e3dfd2 u_alu g_shop t_rail shop')], '19.4.19': [('', '2 #b1aea6 u_bare g_sheet t_tin -')], '19.4.20': [('', '4 #cfd0cc u_inox/u_cage g_sheet t_rail -')],
 '19.4.21': [('', '3 #eeece4 u_arch/u_glass g_cafe t_balus cafe')], '19.4.76': [('', '4 #e2e0da u_glass/u_alu g_gate t_rail -')], '19.4.77': [('', '1 #cfc7b4 u_win g_shop t_tin shop'), (D, '2 #5a463a u_wood/u_glass g_cafe t_rail cafe')],                  # a café behind dark slats
 '19.4.142': [('', '3 #e0cf9f u_balus,u_french g_cafe t_balus cafe')], '19.4.138': [('', '0 #d8b76a - g_pho,g_gate t_tile pho')], '19.4.137': [('', '0 #d9bf85 - g_gate t_tile -')], '19.4.136': [('', '0 #d9bf85 - g_house t_tile -')], '19.4.135': [('', '0 #d9bf85 - g_gate t_tile -')],      # the yard of the tower
 '19.4.122': [('', '3 #cfc0a0 u_balus/u_iron g_house t_balus -')], '19.4.121': [('', '2 #cfc7b4 u_cage g_house t_tin -'), ('2016', '4 #71777a u_blue g_roller2 t_parapet -')], '19.4.120': [('', '2 #d5cbb0 u_cage g_house t_tin -'), ('2016', '4 #e6e5e0 u_alu g_roller2 t_tin -')],      # (the corner where the old street ended)
 '19.4.119': [('', '3 #8f8b80 u_cage/u_cage/u_balus g_house t_balus -')], '19.4.118': [('', '3 #a9a08c u_balus/u_cage g_house t_tin -')], '19.4.117': [('', '2 #dfe3e6 u_win/u_balus g_house t_rail -')], '19.4.116': [('', '3 #c5cfa4 u_deco,u_iron g_glass,g_shop t_tin shop')], '19.4.115': [('', '2 #b9b2a4 u_bare g_roller t_parapet -')],
 '19.5.0': [('', '3 #b4bcc2 u_alu g_shop t_tin shop')], '19.5.82': [('', '3 #b4bcc2 u_alu g_shop t_tin shop')], '19.5.81': [('', '3 #e7d3ab u_balus g_glass t_balus glass')], '19.5.80': [('', '3 #d9cfbd u_iron g_glass t_parapet glass')], '19.5.79': [('', '3 #c3c7c9 u_alu g_shop t_tin shop')],
 '19.5.78': [('', '6 #c9c8c0 u_inox g_glass t_tin glass')], '19.5.77': [('', '1 #c8c4a8 u_tin g_shop t_tin shop'), ('2016', '0 #b8a890 - g_sheet t_hip -')], '19.5.76': [('', '1 #c8c4a8 u_win g_roller t_tin work'), ('2016', '0 #b8a890 - g_sheet t_hip -')],
 '19.5.75': [('', '1 #cfc7b4 u_win g_shop t_tin shop'), ('2016', '0 #a89a86 - g_sheet t_parapet -')], '19.5.66': [('', '2 #b9a89c u_tin g_sheet t_tin -')], '19.5.65': [('', '3 #eef0ee u_alu g_house t_rail -')],
 '19.5.36': [('', '0 #a9bdae - g_sheet t_hip - 5 shed'), ('2012-05', '3 #8f9a90 b_net b_foot b_top - 9 site'), ('2013-08', '3 #c9c6c0 k_win k_door t_flat - 1 flats')],      # (sheds under green tin, rubble in June 2012, a school by November 2013)
 '19.5.63': [('', '2 #cfcecb u_win g_sheet t_tin -')], '19.5.62': [('', '2 #cfcecb u_win g_sheet t_tin -')], '19.5.61': [('', '2 #cfcecb u_win g_sheet t_tin -')], '19.5.60': [('', '2 #a9b09a u_cage g_sheet t_tin -')],
 '19.5.59': [('', '1 #d8cfae u_bare g_house t_parapet -')], '19.5.58': [('', '3 #b5aa96 u_cage2,u_cage g_house t_tin -')], '19.5.46': [('', '4 #d5c9a2 u_bare g_shop t_parapet -')], '19.5.57': [('', '4 #8fb3bb u_win g_house t_tin -')], '19.5.48': [('', '4 #a3a19b u_bare g_sheet t_parapet -')],
 '19.5.56': [('', '3 #d9d6cc u_win g_sheet t_tin -')], '19.5.55': [('', '2 #a5a39c u_bare g_sheet t_tin -')], '19.5.54': [('', '3 #c9bfae u_cage,u_balus g_sheet t_tin -')], '19.5.52': [('', '3 #e3dfd6 u_win g_house t_tin -')], '19.5.53': [('', '2 #c4a98f u_iron g_sheet t_tin -')], '19.5.89': [('', '4 #a3a5a6 u_bare g_sheet t_parapet -')],
 '19.5.90': [('', '2 #c4c2bc u_glass,u_alu,u_alu g_sheet t_parapet -')],
 # ── Đường Lê Duẩn, the east side from the station south: spectacles ──
 '14.-1.144': [('', '2 #dcd8cc u_win g_glass t_tin kinh'), (D, '1 #45454a u_board g_glass t_tin kinh')], '14.-1.143': [('', '2 #d8cfb6 u_win g_glass t_tin kinh'), ('2014-05', '4 #8f9a90 b_net b_foot b_top - 9 site'), ('2015-06', '4 #dcc49c u_alu g_hotel t_rail hotel')],
 '14.-1.140': [('', '1 #c9c2b0 u_win g_glass t_tin kinh')], '14.-1.142': [('', '2 #e6e2d8 u_win g_glass t_parapet kinh')], '14.0.5': [('', '3 #bfc98f u_win g_glass t_parapet kinh')],
 '14.0.6': [('', '2 #c7b08a u_wood/u_win g_glass t_rail kinh'), ('2017', '4 #b9b4aa b_frame g_sheet t_rail -')], '14.0.7': [('', '1 #c9c2b0 u_cage g_glass t_tin kinh'), ('2017', '4 #b9b4aa b_frame g_sheet t_rail -')],
 '14.0.8': [('', '1 #c9c2b0 u_board g_roller t_parapet work'), (D, '1 #dcc9a4 u_board g_shop t_parapet hotel,shop')], '14.0.10': [('', '2 #e9dcc0 u_balus,u_arch,u_arch g_house,g_glass,g_glass t_neo ' + SPEC + ' 0 neo')],
 '14.0.29': [('', '1 #cfc7b4 u_win g_glass t_tin kinh')], '14.0.28': [('', '2 #c9bd9c u_cage2 g_glass t_tin kinh')], '14.0.16': [('', '1 #b9604f u_board g_glass t_tin kinh')], '14.0.17': [('', '0 #d9b98a - g_glass t_tin kinh')], '14.0.30': [('', '0 #cfc7b4 - g_glass t_tin kinh')],
 '14.0.31': [('', '0 #d8cfb8 - g_shop,g_gate,g_gate t_tin shop')], '14.0.145': [('', '1 #c9d4dc u_board g_glass t_tin kinh')], '14.0.100': [('', '1 #a08a76 u_win g_glass t_tin kinh')], '14.0.99': [('', '1 #cfd4d0 u_tin g_glass t_tin kinh')], '14.0.98': [('', '1 #c9c2b0 u_win g_glass t_tin kinh')],
 '14.0.97': [('', '1 #b98a78,#b9b4aa,#cbb894 u_tin,u_tin,u_alu g_glass,g_shop,g_glass t_tin ' + SPEC)], '14.0.64': [('', '1 #cbb894,#cfd3cc,#cfd3cc u_alu,u_tin,u_tin g_glass t_tin ' + SPEC)], '14.0.96': [('', '0 #b9604f - g_glass t_tin kinh')], '14.0.65': [('', '1 #cfc7b4 u_win g_shop t_tin shop')],
 '14.0.95': [('', '1 #cbb074 u_win g_glass t_tin kinh')], '14.0.94': [('', '1 #cfc7b4 u_win g_shop t_tin shop')], '14.0.93': [('', '1 #c9c2b0 u_cage g_glass t_tin kinh')], '14.0.92': [('', '0 #c9c2b0 - g_shop t_tin shop')], '14.0.91': [('', '2 #e0c274 i_win g_gate t_tile - 0 old')], '14.0.90': [('', '0 #c9c2b0 - g_glass t_tin kinh')],
 '14.0.72': [('', '0 #cfc7b4 - g_glass t_tin kinh')], '14.0.73': [('', '1 #d9d6cc u_alu g_glass t_tin kinh')],
 '14.1.102': [('', '1 #d9b56a u_balus g_shop t_tile shop')], '14.1.101': [('', '1 #d9b56a u_balus g_shop t_tile shop')], '14.1.100': [('', '1 #dcb868 u_balus g_glass t_tile kinh')], '14.1.99': [('', '1 #d9b46a u_balus g_roller t_tile shop')], '14.1.98': [('', '1 #cfc7b4 u_balus g_shop t_tile shop')], '14.1.97': [('', '1 #dcb35c u_win g_folding t_tile work')],      # one long row of two yellow floors under tiles
 '14.1.96': [('', '4 #dfdcd4 u_balus g_glass t_rail kinh')], '14.1.95': [('', '3 #d9d6cc u_cage g_glass t_rail kinh')], '14.1.94': [('', '2 #8f8a7c u_bare g_glass t_tin kinh')], '14.1.93': [('', '2 #8f8a7c u_bare g_glass t_tin kinh')], '14.1.92': [('', '2 #8f8a7c u_bare g_shop t_tin shop')], '14.1.91': [('', '3 #e4e6e6 u_glass g_glass t_tin kinh')],
 '15.1.47': [('', '2 #d9b98c u_win g_shop t_tin shop')], '15.1.46': [('', '1 #c0b090 u_win g_glass t_tin kinh')], '15.1.48': [('', '2 #a39d92,#a9a498,#c9c7c2 u_win,u_balus,u_alu g_glass,g_lattice,g_glass t_tin ' + SPEC)],
 '15.1.45': [('', '1 #dcd8cc u_win g_shop t_tile shop')], '15.1.44': [('', '1 #dcd8cc u_win g_glass t_tile kinh')], '15.1.43': [('', '1 #dcd8cc u_win g_glass t_tile kinh')], '15.1.41': [('', '1 #b98a7a u_win g_glass t_tin kinh')], '15.1.40': [('', '2 #e0c896 u_balus,u_win g_folding,g_sheet t_rail shop')],
 '15.1.197': [('', '1 #c9bd9c u_cage g_glass t_tin ' + SPEC)], '15.1.196': [('', '2 #d8b878 u_win g_glass t_tin kinh')], '15.1.195': [('', '2 #b7a99a u_cage,u_tin g_shop t_tin shop')], '15.1.194': [('', '2 #d8b878 u_cage2 g_shop t_tin shop')], '15.1.193': [('', '2 #cfd0c8 u_blue/u_win g_folding t_tin shop')],
 '15.1.190': [('', '2 #cfc7b4 u_win g_shop t_tin shop'), ('2010', '2 #d8453c u_glass g_glass t_parapet pho')], '15.1.189': [('', '2 #cfc7b4 u_win g_shop t_tin shop'), ('2010', '2 #d8453c u_glass g_glass t_parapet pho')],                      # the red corner: chickens
 '15.1.184': [('', '2 #c9ccc8 u_glass/u_win g_glass t_parapet kinh')], '15.1.185': [('', '2 #b9c9d4 u_balus g_shop t_rail shop')], '15.2.23': [('', '1 #d9c08a u_win g_pho t_tile pho')], '15.2.22': [('', '2 #d9b98c u_win g_glass t_tile kinh')],
 '15.2.24': [('', '2 #d9c08a u_win g_shop,g_roller t_tile shop'), (D, '2 #9aa0a4 u_glass g_glass t_parapet glass')], '15.2.21': [('', '4 #dcc06a u_alu g_glass t_parapet glass'), (D, '4 #c9a45c u_glass g_glass t_parapet glass')], '15.2.40': [('', '1 #a8967c u_win g_roller t_tile work'), (D, '3 #e3e6e8 u_glass g_glass t_parapet glass')],
 # ── Đường Lê Duẩn, across from the station, north of Trần Hưng Đạo ──
 '13.-2.132': [('', '1 #dcc07a u_shut g_roller t_tile work')], '13.-2.131': [('', '2 #d9d0bc u_balus g_shop t_tile shop')], '13.-2.130': [('', '1 #c9b9a0 u_win g_shop t_tile shop')], '13.-2.129': [('', '4 #d9d6cf u_board/u_alu g_glass t_rail glass')], '13.-2.128': [('', '2 #d3a84e u_win g_cafe t_tile cafe')],
 '13.-2.127': [('', '2 #d9b05a u_alu,u_balus g_cafe,g_shop t_tile cafe,shop 0 old')], '13.-2.126': [('', '3 #c9c2b0 u_cage g_shop t_tin shop')], '13.-2.125': [('', '3 #c0b288 u_win g_shop t_tin shop')], '13.-2.123': [('', '7 #c9bda8 o_band o_lobby t_parapet - 2 office')],
 '13.-2.124': [('', '2 #e6dfce u_arch g_roller t_parapet shop 0 neo'), ('2015', '2 #e6d9b8 u_arch g_cafe,g_glass,g_cafe,g_glass,g_cafe t_parapet cafe 0 neo')],                                    # pale, arched windows; its shutters down, then a café
 '13.-2.172': [('', '1 #e6dfce u_win g_roller2 t_parapet -')], '13.-2.166': [('', '1 #cfd8d0 u_win g_shop t_parapet shop')], '13.-2.170': [('', '1 #d9c08a u_win g_shop t_tile shop'), (D, '2 #6a7a78 u_board/u_win g_cafe t_parapet cafe')], '13.-2.167': [('', '3 #b9a58c u_tin/u_win g_shop t_tin shop')], '13.-2.181': [('', '1 #a39d92 u_cage g_pho t_tin pho')],
 '13.-1.28': [('', '1 #cfa65c u_alu g_shop t_rail shop')], '13.-1.27': [('2006', '4 #9fb0b0 u_glass g_glass t_parapet glass 2 glass')], '13.-1.26': [('2006', '5 #9fb0b0 u_glass g_glass t_parapet glass 2 glass')],                                 # a round corner of glass
 '13.-1.25': [('', '3 #d8bf8a u_cage/u_balus g_roller t_tin hotel')], '13.-1.24': [('', '3 #e0cfa4 u_balus/u_iron g_roller t_rail hotel')], '13.-1.23': [('', '2 #dfe1de u_balus g_shop t_ped shop')],
 # ── Phố Trần Hưng Đạo, its mouth: what the trees let one see ──
 '14.-1.32': [('', '1 #d9cfae,#cfa45c u_win g_sheet t_tile -')], '14.-1.31': [('', '5 #f0efe9 u_balus g_glass t_balus glass')], '14.-1.30': [('', '5 #f0efe9 u_balus g_glass t_balus glass')], '14.-1.29': [('', '5 #f0efe9 u_balus g_glass t_balus glass')], '14.-1.28': [('', '5 #f0efe9 u_balus g_glass t_tile glass')],
 '14.-1.170': [('', '2 #d9dcdc u_glass g_glass t_parapet glass')], '14.-1.171': [('', '2 #d9dcdc u_glass g_glass t_parapet glass')], '14.-1.172': [('', '1 #dca45c u_french g_glass t_tile glass')], '14.-1.177': [('', '2 #eef0ee u_win g_glass t_parapet glass')], '14.-1.178': [('', '2 #eef0ee u_win g_glass t_parapet glass')],
 '14.-1.184': [('', '4 #eeece6 u_win g_glass t_parapet glass')], '14.-1.183': [('', '3 #dfe1de u_balus g_glass,g_shop t_rail glass')],
 # ── Đường Lê Duẩn, the west side, over the railway, north to south ──
 '15.2.20': [('', '4 #c9d6da u_glass g_glass t_rail glass')], '15.2.19': [('', '3 #a9c4c0 u_tin/u_win g_shop t_tin shop')], '15.2.18': [('', '2 #cfc7b4 u_win g_shop t_tin shop')], '15.2.16': [('', '1 #cf6a4a u_win g_glass t_parapet glass')], '15.2.14': [('', '0 #d9c08a - g_shop t_tin shop')], '15.2.13': [('', '1 #d8b98a u_win g_shop t_tile shop')],
 '15.2.135': [('', '2 #cfc7b4 u_cage g_glass t_tin glass')], '15.2.136': [('', '4 #e0ddd4 u_french g_glass t_balus glass')], '15.2.137': [('', '4 #e0ddd4 u_french g_glass t_balus glass')], '15.2.138': [('', '2 #c9c2b0 u_win g_cafe t_tin work')],
 '15.2.128': [('', '1 #c9c2b0 u_win g_pho t_tin pho')], '15.2.127': [('', '3 #e0a94e u_arch g_shop t_ped work')], '15.2.126': [('', '1 #a86a5a u_board g_shop t_tin work')], '15.2.125': [('', '1 #a86a5a u_board g_shop t_tin work')], '15.2.124': [('', '1 #9ab07a u_board g_shop t_tin shop')],
 '15.2.123': [('', '2 #cfc7b4 u_cage g_shop t_tin shop'), ('2013', '3 #5a4a4c u_board/u_board/u_glass g_glass t_parapet glass')], '15.2.120': [('', '2 #cfc7b4 u_cage g_shop t_tin shop'), ('2013', '3 #5a4a4c u_board/u_board/u_glass g_glass t_parapet glass')], '15.2.119': [('', '2 #cfc7b4 u_cage g_shop t_tin shop'), ('2013', '3 #6a4a4c u_board/u_glass g_glass t_parapet glass')],
 '15.2.118': [('', '3 #d8a45c u_balus/u_cage g_shop t_tin shop')], '15.2.116': [('', '3 #dfe1de u_french g_glass t_rail glass')], '15.2.115': [('', '3 #9ab4c9 u_cage/u_win g_shop t_tin shop')], '15.2.114': [('', '1 #dcc48f u_arch g_glass t_tile glass')], '15.2.113': [('', '3 #e6e6e2 u_glass g_shop t_parapet shop')], '15.2.112': [('', '3 #eceae4 u_french g_glass t_balus glass')], '15.2.111': [('', '3 #dcd2bc u_cage/u_balus g_glass t_ped glass')],
 '15.2.110': [('', '3 #8f8a7c u_glass/u_cage g_glass t_rail glass')], '15.2.109': [('', '3 #b4705a u_balus/u_win g_shop t_rail work')], '15.2.108': [('', '3 #dcae7c u_shut g_shop t_rail work')], '15.2.156': [('', '2 #e0b04e u_balus g_glass t_tin glass')], '15.2.98': [('', '3 #6f8f86 u_glass g_glass t_tin glass')], '15.2.96': [('', '2 #b9a88c u_balus g_shop t_rail work')], '15.2.97': [('', '2 #a8a59c u_tin g_roller t_tin work')],
 '15.3.1': [('', '3 #cfd0c8 u_cage g_lattice t_tin -')], '15.3.2': [('', '2 #a9b9bc u_tin/u_bare g_lattice,g_gate t_tin -')], '15.3.3': [('', '1 #d9d0ba u_win g_folding,g_roller2 t_parapet shop')], '15.3.4': [('', '1 #2f6fa8 u_board g_roller,g_sheet t_parapet glass')],
 '15.3.15': [('', '2 #8f4a44 u_tin/u_glass g_roller t_tin ' + WOOD)], '15.3.16': [('', '3 #5f7f70 u_glass/u_glass/u_tin g_glass t_tin ' + LAMP)], '15.3.17': [('', '3 #4f7f60 u_glass/u_glass/u_tin g_glass t_tin ' + LAMP)], '15.3.18': [('', '3 #cfc48c u_board/u_balus g_glass t_rail ' + LAMP)], '15.3.19': [('', '3 #e0cfa0 u_board/u_arch g_glass t_tin ' + LAMP)],      # lamps and crystal
 '15.3.20': [('', '3 #cbb89a u_board/u_balus g_glass t_rail ' + LAMP)], '15.3.21': [('', '3 #cbb89a u_board/u_balus g_shop t_rail ' + LAMP)], '15.3.22': [('', '2 #c9c7c2 u_board/u_tin g_glass t_tin ' + LAMP)], '15.3.23': [('', '2 #c9d4d4 u_tin g_shop t_tin ' + WOOD)], '15.3.24': [('', '2 #c9d4d4 u_tin g_folding t_tin ' + WOOD)],
 '15.3.25': [('', '2 #d9d0ba u_cage g_shop t_tin ' + WOOD)], '15.3.26': [('', '2 #cfd8dc u_win g_shop t_tin ' + WOOD)], '15.3.27': [('', '2 #cfc7b4 u_tin g_shop t_tin ' + WOOD)], '15.3.28': [('', '2 #cfc7b4 u_tin g_shop t_tin ' + WOOD)], '15.3.29': [('', '1 #a9a59c u_tin g_shop t_tin ' + WOOD)], '15.3.30': [('', '1 #a9a59c u_tin g_shop t_tin ' + WOOD)],
 '15.3.31': [('', '1 #b9604f u_board g_shop t_tin ' + WOOD)], '15.3.32': [('', '2 #8f8478 u_board/u_cage g_shop t_tin ' + WOOD)], '15.3.33': [('', '3 #c98a6a u_board/u_win/u_tin g_shop t_tin ' + WOOD)],
 '16.3.49': [('', '2 #a9b4b8 u_bare/u_tin g_shop,g_roller t_tin ' + WOOD)], '16.3.52': [('', '2 #a9b4b8 u_bare g_shop t_tin ' + WOOD)], '16.3.51': [('', '2 #c0b288 u_bare g_shop t_tin ' + WOOD)], '16.3.53': [('', '2 #7a4a4c u_board g_shop t_tin ' + WOOD)], '16.3.55': [('', '1 #b9b0a4 u_board g_shop t_tin ' + WOOD)],
 '16.3.54': [('', '3 #e6dcc4 u_balus g_roller t_tin shop')], '16.3.56': [('', '3 #e6dcc4 u_shut/u_arch g_glass t_neo shop')], '16.3.57': [('', '2 #8f8478 u_tin g_shop t_tin ' + WOOD)], '16.3.58': [('', '1 #8f8478 u_tin g_shop t_tin ' + WOOD)], '16.3.59': [('', '2 #b9b4aa u_board/u_deco g_shop t_tin ' + WOOD)], '16.3.60': [('', '2 #cfcac0 u_board/u_deco g_glass t_tin glass')],
 '16.4.12': [('', '4 #9a5a50 u_board/u_cage g_shop t_tin ' + WOOD)], '16.4.13': [('', '3 #d9c89c u_cage/u_balus g_shop t_tin shop')], '16.4.17': [('', '2 #cfcac0,#c9c2b0,#b9b4aa,#d9d4c8,#c9c0b0,#a9a59c,#cfcac0 u_win,u_cage,u_balus,u_alu g_folding,g_roller,g_house,g_shop t_tin,t_tin,t_rail ' + WOOD + ' 0 old')],
 '16.4.18': [('', '1 #d9c08a u_win g_shop t_tin ' + WOOD)],
}
# below Phố Vân Hồ 3 there was no street before 2018 (thong_nhat.py: own_new): what looks on it now were the backs of houses at the edge of the park
PARKED = {f'19.4.{n}' for n in range(115, 121)} | {f'19.5.{n}' for n in (0, 36, 45, 46, 48, *range(52, 64), 65, 66, 68, 73, *range(75, 83), 89, 90)} | {'20.5.60'}; STREET_2018 = '2018'
def backed(i, s):
    """a front as it was while only the park lay before it: a wall with a window or none where there is a door now"""
    q = s.split(' ')
    if q[3][:2] in ('b_', 'k_') or len(q) > 6: return s
    q[3] = ['u_bare', 'u_win', 'u_cage', 'u_bare', 'u_shut'][hash_(i + 'b') % 5]; q[5] = '-'; return ' '.join(q)
OLDER = dict(u_french='u_balus', u_glass='u_win', u_blue='u_win', u_alu='u_cage', u_iron='u_cage2', u_inox='u_cage', u_tile='u_bare', u_board='u_win', u_arch='u_arch', o_band='u_win', o_pier='u_win', b_frame='u_win'); WORN = ['#c8ba94', '#b9ad92', '#cbb074', '#a9b49c', '#b3a68c', '#c6b89c', '#bba380', '#c0b288', '#cfc7b4']
def hash_(s):
    h = 5381
    for c in s: h = (h * 33 ^ ord(c)) & 0xffffffff
    return h
def older(i, s):
    """what stood there in the first years, by dice (a guess): None where nothing calls for it"""
    r = random.Random(hash_(i)); q = s.split(' ')
    if len(q) > 6 or q[0] == '-' or q[3] in ('-', 'o_lobby', 'g_hotel', 'g_gate'): return None
    n = int(q[0]); up = '/'.join(OLDER.get(u, u) for u in q[2].replace(',', '/').split('/')[:2]) if q[2] != '-' else '-'
    if n < 3 and q[3].split(',')[0] != 'g_glass': return None
    m = n - (1 if n < 4 else 2) if n >= 3 else n; year = r.choice(['2003', '2004', '2006', '2007', '2008'] if n >= 3 else ['2003', '2005', '2006'])
    return year, f"{m} {r.choice(WORN)} {up} {r.choice(['g_folding', 'g_shop', 'g_shop', 'g_roller'])} {r.choice(['t_tin', 't_parapet', 't_tin', 't_hip'])} {'kinh,kinh,shop' if 'kinh' in q[5] else 'go,go,shop' if 'go' in q[5] else r.choice(['shop', 'work'])}"
def main():
    S = json.load(open(os.path.join(SRC, 'squares.json'))); rows, miss = [], []
    def middle(i):
        a, b, n = i.split('.'); t = S.get(f'{a}_{b}'); n = int(n)
        if not t or n >= len(t['hn']): return None
        k = sum(t['hn'][:n]); P = np.array(t['hp'][2 * k:2 * (k + t['hn'][n])], float).reshape(-1, 2) / 100; return P.mean(0) + [200 * int(a), 200 * int(b)]
    for i, L in T.items():
        c = middle(i)
        if c is None: miss.append(i); continue
        o = older(i, L[0][1]) if L[0][0] == '' else None
        if o and (len(L) == 1 or o[0] < L[1][0]): L = [('', o[1]), (o[0], L[0][1])] + L[1:]
        if i in PARKED: L = [(d, backed(i, s)) for d, s in L if d < STREET_2018] + [(STREET_2018, L[-1][1])]
        st = []
        for d, s in L: q = s.split(' '); st.append([d, '-' if q[0] == '-' else int(q[0])] + q[1:6] + ([int(q[6]), q[7]] if len(q) > 6 else []))
        rows.append([round(float(c[0]), 1), round(float(c[1]), 1), *st])
    head = '''/* The houses across the streets round Thống Nhất park, Thiền Quang lake and Hà Nội station, one by one: what a front was from which day on. Rows as in places/ha-noi/fronts.js (its head says how one reads).

   Made by data/khu/pho.py: there every house has its line. src: panoramas from the street, laid flat on each front, 9–10/2014, 1–2/2017, 10/2018, 6/2019. Before 2014 no picture at hand shows them house by house: lower, with other
   shops, until some year from 2003 to 2008, thrown by dice: guessed. Below Phố Vân Hồ 3 they turn from backs into fronts when the street came. No name of a shop is kept. */
export const PHO = [
'''
    open(os.path.join(HERE, '../../khu/pho.js'), 'w', encoding='utf-8').write(head + ''.join('  ' + json.dumps(r, separators=(', ', ': '), ensure_ascii=False).replace('"', "'") + ',\n' for r in rows) + '];\n'); print(len(rows), 'houses; not found:', miss)
if __name__ == '__main__': main()
