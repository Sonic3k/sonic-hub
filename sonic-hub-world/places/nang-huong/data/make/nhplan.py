"""The flat as measured (nh/hall.py, rooms.py, balc.py: turns of the cameras from straight lines, places from points seen in
several photographs; the scale from the developer's floor plan, 8.29 m across the hall). The doors, the bathroom, the kitchen's
ceiling, the parents' room with its closet, the bedrooms' height and all that came in 2017 were measured again from two films of
2/2023, frame by frame against the walls already known. Metres: x from the glass on the street's side to the front door, z from
the bedrooms' wall to the sofa's wall, y up from the hall's floor."""
import numpy as np
class D:
    H = 2.56; H2 = 2.71; T = .12
    HALL = (0, 0, 7.28, 8.29); PIER = (0, 4.105, .472, 4.814); PIL = (6.78, 4.104, 7.28, 4.876); WCX = 4.62; WCZ = 1.70
    GD = (.13, 3.91, .0, 2.084); GL = (4.945, 8.13, .0, 2.084); SILL = .145                         # the two glass walls (z0, z1, y0, y1), on a wooden step
    D1 = (2.49, 3.24, 0, 2.07); D2 = (3.73, 4.47, 0, 2.07); DW = (.71, 1.385, 0, 2.07); DP = (3.715, 4.475, 0, 2.07); DF = (5.0, 6.36, 0, 2.185)   # openings: corner room, second room, WC, parents, front (the boards round them reach 7 cm further)
    RD = (.55, .50, 4.05, 3.45); RL = (.62, 5.45, 4.09, 7.66); RF = (4.76, 5.45, 6.63, 7.68); LIP = .055; COVE = .13                                # the ceiling's recesses: dining, living, by the front door
    KC = (4.62, 1.70, 7.28, 4.104); KH = 2.745; KP = (5.03, 2.42, 6.42, 3.63, 2.625)                # over the kitchen the ceiling is higher, a plate hangs under it (x0, z0, x1, z1, its foot)
    CR = (-.14, -3.79, 3.46, -.17); SR = (3.58, -3.79, 7.13, -.17); BH = 3.05; PR = (-.14, 8.46, 5.36, 12.42); CL = (5.48, 8.46, 6.88, 9.71); WC = (4.74, 0, 7.23, 1.58); WP = (6.70, .605)      # rooms; the bedrooms' height; the closet passage; the WC and the pier in its far corner
    WCR = (1.14, 2.70, .70, 2.03); WSR = (4.565, 6.17, .72, 2.12); WPR = (1.485, 2.98, .72, 2.06)     # windows: corner room and second room (north-east), parents (south-west)
    PAS = (8.50, 9.67, 0, 2.05); PLOW = 3.955                                                       # the parents' passage; where their low ceiling ends
    GP = (5.59, 6.23, 0, 2.30)                                                                      # the frosted glass door in the passage's side
    NK = (5.42, 6.645, 6.745); NP = (5.08, 5.18, 7.48)                                                # from 2017: the wall by the front door (its end, its two faces), the lotus board before the altar (its two faces, its free end)
    TV = dict(x1=2.69, zb=3.98, zf=4.43, top=1.82, base=.54); LV = (2.69, 2.765, 3.52, 4.42)        # from 2017: the television unit, the leaf board at its end
    TC = (5.31, 4.11, 6.78, 4.876)                                                                  # from 2017: the tall cupboard between kitchen and front door
    BO = -1.29; BL = (4.45, 8.70); BD = (-.10, 4.35); BF = -.03; PAR = .70; RAIL = 1.175; BC = 2.78; MUR = 2.12         # balconies: outer edge, their two stretches of z, floor, parapet, rail, ceiling, height of the stone
    KF, KL = 5.13, 5.285                                                                             # where the kitchen's stone begins: till 2016 (4/7/2014), and after the boards were laid anew (9/1/2017, 12/2/2023)
PH = ('trong', 'moi', 'he14', 'n16', 'n19', 'n23')
NORTH = 55.8                                                                                        # the way of -z, degrees east of north
