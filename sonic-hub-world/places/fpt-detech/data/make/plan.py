"""The school's inside in numbers: metres, x east along the front, z south towards the street, y up from the ground floor. Nought is the middle of the front of the
checkered basin in the hall: 32.4 m along the front and 13.2 m behind it (places/ha-noi/buildings/detech/plan.js: u = 32.4 + x, v = z − 13.2, the floor 0.95 over the
roadway). MEASURED: the hall, the head of the corridor and the yellow door off it (nine pictures of 28 April 2009, their cameras and the sizes solved together), the stair
hall (one of 22 April 2009); the scale is that of floor tiles of 60 cm. The rest of the plan is GUESSED: each room is drawn to its pictures, where it lies in the building nobody noted, save
that 225 is on the first floor up."""
H = 3.14; UP = 4.0; X0, X1, Z0, Z1 = -27.55, 33.95, -17.55, 12.95                    # the outer walls' inner faces
NORTH = -18.5                                                                        # the plan's north lies 18.5° to the west of true north
class L:                                                                             # the hall
    BACK = -4.74; FRONT = 10.6; NICHE = -3.84; WG, EG = -6.7, 7.2; TILE = 4.7
    BASIN = (-1.2, -2.93, 1.2, 0, .417); W1 = (-4.54, .07, -2.98, 2.15); W2 = (-4.54, -3.8, -3.02, -1.13); E1 = (2.98, .09, 4.48, 2.28); E2 = (2.98, -3.8, 4.5, -1.09); BED = .626
    PW, PE = (-4.21, -3.27), (3.22, 4.34); QE = (3.12, 2.74, 4.22, 3.78); QW = (-4.22, 2.74, -3.12, 3.78); SKY1 = (-3.27, -3.7, 3.22, 1.12); SKY2 = (-1.17, 3.0, 1.0, 9.2)
class S:                                                                             # the students' office behind the glass on the west
    R = (-15.2, -4.9, -6.7, 4.6)
class C:                                                                             # the corridor behind the hall
    Z = (-7.3, -4.9); X = (X0, 8.6)
class E:                                                                             # what lies east of the hall
    X = 12.0; SOFA = (-4.74, -.3); DESK = (-.3, 3.3); WAY = (4.3, 5.86); OFF = (3.1, 5.86, 12.0, 12.95); P2 = (12.0, 13.7); P3 = (9.88, 12.95); GD = 22.8
class T:                                                                             # the stair hall
    X = (22.8, 33.95); Z = (6.2, 12.95); FAR = 29.4; F1 = (29.4, 11.0, 31.8, 12.5); LAND = 1.46; F2 = (32.3, 6.95, 33.95, 11.0)
class R1: X = (-12.9, -8.3); Z = (-15.9, -7.45); DOOR = -9.55                        # the cream room of 22 April 2009: its door stands behind the glass in two pictures of the hall (measured); 4.6 m across by them
class R2: X = (-22.2, -13.1); Z = (-13.5, -7.45); DOOR = -21.2                       # the green room: 4 February 2010; the defence of 28 August 2012
class U:                                                                             # the floor above
    HEAD = (22.8, 4.4, 33.95, 12.95); CAN = (8.2, -.6, 22.65, 12.95); COR = (-9.0, 4.4, 8.05, 6.8); A = (-1.2, 6.95, 8.05, 12.95); H = 3.1; DOOR = -.1
