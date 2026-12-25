"""The school's inside in numbers: metres, x east along the front, z south towards the street, y up from the ground floor. Nought is the middle of the front of the
checkered basin in the hall: 13.2 m behind the front (places/ha-noi/buildings/detech/plan.js: u = 32.4 + x, v = z − 13.2, the floor 0.95 over the roadway).
MEASURED (../EVIDENCE.md), the ruler being floor and ceiling tiles of 60 cm: the hall, the head of the corridor, the yellow door off it; the stair hall and the stair; the canteen
from the crossing to its far end; the straight corridor east of the hall. Where the stair stands: in the square block behind the hall (pictures from the air). The rest of the plan is GUESSED."""
H = 3.14; UP = 4.0; X0, X1, Z0, Z1 = -32.2, 39.3, -17.55, 12.95                     # the outer walls' inner faces
NORTH = 8.8                                                                          # the plan's north lies 8.8° to the east of the compass's: the front faces 188.8°
class L:                                                                             # the hall
    BACK = -4.74; FRONT = 10.6; NICHE = -3.84; WG, EG = -6.7, 7.2; TILE = 4.7
    BASIN = (-1.2, -2.93, 1.2, 0, .417); W1 = (-4.54, .07, -2.98, 2.15); W2 = (-4.54, -3.8, -3.02, -1.13); E1 = (2.98, .09, 4.48, 2.28); E2 = (2.98, -3.8, 4.5, -1.09); BED = .626
    PW, PE = (-4.21, -3.27), (3.22, 4.34); QE = (3.12, 2.74, 4.22, 3.78); QW = (-4.22, 2.74, -3.12, 3.78); SKY1 = (-3.27, -3.7, 3.22, 1.12); SKY2 = (-1.17, 3.0, 1.0, 9.2)
class S:                                                                             # the students' office behind the glass on the west
    R = (-15.2, -4.9, -6.7, 4.6)
class C:                                                                             # the corridor behind the hall
    Z = (-7.3, -4.9); X = (X0, 14.2)
class E:                                                                             # what lies east of the hall; its corridor runs straight to a pair of glass doors (a round picture of May 2022)
    X = 12.0; SOFA = (-4.74, -.3); DESK = (-.3, 3.3); WAY = (3.85, 5.86); OFF = (3.1, 5.86, 12.0, 12.95); END = 25.2; BACK = 27.8
class N:                                                                             # from that corridor north to the doors of the stair hall
    X = (11.8, 14.2); P = (8.5, -23.66, 14.2, -20.96)
class T:                                                                             # the stair hall in the wing's west end, the stair in its block: three flights of nine steps round a core
    X = (3.8, 8.5); Z = (-26.7, -16.6); FAR = 1.9; STEP = (4.2, -19.49); EAST = 11.65; DOOR = (-23.07, -21.42); OUT = (-26.1, -24.5); XS = (-2.85, -1.2, 1.3); ZS = (-23.66, -22.0, -19.56, -17.9); N = 9
class R1: X = (-12.9, -8.3); Z = (-15.9, -7.45); DOOR = -9.55                        # the cream room of 22 April 2009: its door stands behind the glass in two pictures of the hall (measured); 4.6 m across by them
class R2: X = (-22.2, -13.1); Z = (-13.5, -7.45); DOOR = -21.2                       # the green room: 4 February 2010; the defence of 28 August 2012
class U:                                                                             # the floor above
    H = 2.9; COR = (X0, 4.0, 3.2, 5.6); A = (-5.7, 5.75, 3.55, 11.75); DOOR = -4.6     # the corridor of the classrooms, 225 (six metres deep by its pictures: a metre short of the front) and its door
    LOB = (1.9, -23.66, 8.2, -17.9); NC = (3.8, -35.7, 5.4); EX = (5.7, -26.0, 7.9)     # the stair's head; the passage north to a window; the recess under the EXIT sign
    CW, CS, CN, CE, END = 2.94, 4.6, 3.35, 9.86, -17.75                                # the canteen: its west wall (middle, south, north), its east wall, its north end
    WA = ((-4.7, -1.3), (-.7, 2.7)); WC = ((5.28, 5.86), (6.08, 8.32), (8.54, 9.12)); WP = ((-34.4, -31.8), (-30.2, -27.6))      # windows: 225, the canteen's on the street, the passage's on the yard (these guessed)
    DOOR2 = (4.3, 4.95, 6.35, 6.92); W2 = (-12.78, -8.15); E2 = (-4.7, -2.45); E1 = (3.6, 5.9); NE = (8.2, -27.3, 14.4, -11.0)
