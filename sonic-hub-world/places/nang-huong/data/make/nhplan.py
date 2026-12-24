"""The flat as measured (nh/hall.py, rooms.py, balc.py: turns of the cameras from straight lines, places from points seen in
several photographs; the scale from the developer's floor plan, 8.29 m across the hall). Metres: x from the glass on the street's
side to the front door, z from the bedrooms' wall to the sofa's wall, y up from the hall's floor."""
import numpy as np
class D:
    H = 2.56; H2 = 2.71; T = .12
    HALL = (0, 0, 7.28, 8.29); PIER = (0, 4.105, .472, 4.814); PIL = (6.78, 4.104, 7.28, 4.876); WCX = 4.62; WCZ = 1.70
    GD = (.13, 3.91, .0, 2.084); GL = (4.962, 8.10, .0, 2.084); SILL = .12                          # the two glass walls (z0, z1, y0, y1), on a wooden step
    D1 = (2.515, 3.335, 0, 2.08); D2 = (3.72, 4.545, 0, 2.08); DW = (.835, 1.505, 0, 2.08); DP = (3.665, 4.485, 0, 2.08); DF = (5.0, 6.36, 0, 2.185)   # doors: corner room, second room, WC, parents, front
    RD = (.60, .55, 4.07, 3.45); RL = (.64, 5.44, 4.09, 7.67); RF = (4.76, 5.45, 6.63, 7.68); LIP = .055; COVE = .13                                # the ceiling's recesses: dining, living, by the front door
    CR = (-.14, -3.79, 3.46, -.17); SR = (3.58, -3.79, 7.13, -.17); PR = (-.14, 8.46, 5.10, 12.25); CL = (5.22, 8.46, 7.28, 9.98); WC = (4.74, 0, 7.28, 1.58)
    WCR = (1.18, 2.72, .66, 2.03); WSR = (4.50, 6.04, .66, 2.03); WPR = (1.45, 3.0, .68, 2.03)      # windows: corner room and second room (north-east), parents (south-west)
    PAS = (8.95, 9.72, 0, 2.03); PLOW = 4.0                                                         # the parents' passage; where their low ceiling ends
    BO = -1.29; BL = (4.45, 8.70); BD = (-.10, 4.35); BF = -.03; PAR = .70; RAIL = 1.175; BC = 2.78; MUR = 2.12         # balconies: outer edge, their two stretches of z, floor, parapet, rail, ceiling, height of the stone
    KF = 5.15                                                                                       # where the kitchen's granite floor begins
PH = ('trong', 'moi', 'he14', 'n16', 'n19', 'n23')
NORTH = 55.8                                                                                        # the way of -z, degrees east of north
