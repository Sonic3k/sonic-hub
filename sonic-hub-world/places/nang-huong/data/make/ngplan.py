"""The lane into 583 Nguyễn Trãi, the compound behind it and its two towers, as measured on street pictures of 10/2014, 2/2017 and 6/2019 (looked at and measured on, none of them kept):
the towers' fronts, the kerbs, the islands and the steps come out of ten pictures of one drive (crossings miss by 1-4 cm); the lane's axis, the gate and the last house from two of them;
the shops at its mouth from two pictures across the street, 24-30 m off. In between nobody took a picture: those houses are drawn in the manner of what shows at both ends.
Metres. The compound's axes: a along tower CT1's front (146 degrees), o out from it over the court (236 degrees), y up from the street. The lane's own: x from the gate out to the street, z to the right of one walking out."""
import numpy as np, math
G0 = -13.4; FC = (536.37, 5890.80); RY = -28.536                                   # where a = o = 0 lies in the region's metres, and how the compound is turned in it
GATE = (-39.2, 2.9); LRY = 165.14                                                    # the lane's gate in the compound, and how the lane is turned there
_c, _s = math.cos(math.radians(RY)), math.sin(math.radians(RY)); _lc, _ls = math.cos(math.radians(LRY)), math.sin(math.radians(LRY))
def region(a, o): return (FC[0] + a * _c + o * _s, FC[1] - a * _s + o * _c)
def yard(x, z): return (GATE[0] + x * _lc + z * _ls, GATE[1] - x * _ls + z * _lc)   # lane → compound
def lane2region(x, z): return region(*yard(x, z))
def tolane(a, o): d = (a - GATE[0], o - GATE[1]); return (d[0] * _lc - d[1] * _ls, d[0] * _ls + d[1] * _lc)
SK = .3226                                                                           # the street runs aslant across the lane's mouth
def front(z, back=0.): return 48.1 + SK * z - back                                   # where the shops' line stands, x of the lane at z
HW = 3.0                                                                             # half the lane between its fronts
# CT1: length along a, its parts' depths, storeys
ST = 3.40; Y1 = 14.3; N = 15                                                         # a storey; the first floor of flats over its three storeys of offices; how many
A0, A1 = -25.9, 25.9; OF = -3.35; OB = -19.75                                        # the ends' faces (their front stands back), the back
MID = (-18.6, 18.6)                                                                  # the middle, its front at o = 0
BAYS = (-14.4, -7.2, 0., 7.2, 14.4); BW = 5.1                                        # the podium's windows
FLAT = 5                                                                             # his storey of flats, counted from nought
def flat2yard(X, Z): return (X - 25.63, Z - 15.72)                                   # the flat's own metres → the compound's
FLOOR = Y1 + FLAT * ST                                                               # its floor over the street
# the ground
KE = 6.75; KW = 20.75                                                                # the kerbs before the two towers
ISL_B = (-9.1, 4.4, 11.95, 15.5); ISL_C = (15.1, 28.4, 11.95, 15.6)
CT2 = (-2.6, 23.8, 28.3, 53.3); PORT = (3.76, 15.46)
PALMS = ((-6.6, 13.75), (-2.4, 13.75), (1.4, 13.75), (17.6, 13.8), (21.7, 13.8), (25.6, 13.8), (-18.9, 13.4), (-24.0, 12.7), (-27.9, 11.9))
LAMPS = ((-4.6, 13.75), (19.7, 13.8), (-25.9, 12.4))
TREES = ((-10.7, 5.4), (-4.6, 5.5), (5.6, 5.4), (12.0, 5.4), (19.6, 5.4), (-2.6, 21.9), (21.5, 22.2), (-8.6, 30.2), (-29.0, -1.2), (-31.5, -9.5))

# spots from which an eye is judged (how far it opens there toward each side): name → compound metres
EYES = {**{f'ngo{x}': yard(x, 0.) for x in (1, 8, 16, 24, 32, 40, 46)}, 'mieng': yard(52.5, -.5), 'mat1': yard(front(9.5) + 2.2, 9.5), 'mat2': yard(front(-11.) + 2.2, -11.), 'cong': (-34., 5.), 'san1': (-22., 7.6), 'san2': (-9., 9.2), 'san3': (6., 9.2), 'san4': (20., 9.2), 'san5': (33.5, 8.), 'san6': (-12., 18.4), 'san7': (3., 18.4), 'san8': (20., 18.4), 'bai1': (-24., 28.), 'bai2': (-11.6, 38.), 'ct2': (9.6, 23.8), 'dong': (34.5, 32.), 'dong2': (34.5, 50.), 'bac': (34., -14.), 'sau': (0., -23.4), 'dau': (-32.6, -15.), 'he': (-15.8, 3.6), 'sanh': (-15.85, -3.4), 'cua': (0., 4.4)}
