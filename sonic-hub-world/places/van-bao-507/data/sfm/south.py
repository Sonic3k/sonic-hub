from patches import *
S1=vplane((11.61,11.02),(3.84,12.0))
patch('S1n','LOG',181.,((185,207),(1135,210),(1098,455),(238,412)),S1,(180.6,181.4,180.2),64)
# the villa's west wall and its arched window: upright, through the skirt roof's west foot
A_w=vplane((-3.0,13.3),(-2.0,22.)); patch('A_west','LAN',84.5,((585,505),(800,492),(835,690),(585,700)),A_w,(83.8,85.2,86.),64)
# the white house with the green gable, seen from the landing: its north face
W_n=vplane((-5.8,22.7),(-1.0,21.95)); patch('W_north','LAN',84.5,((748,228),(920,215),(940,498),(740,470)),W_n,(83.8,85.2,86.),40)
C_n=vplane((-8.85,20.6),(-4.,20.1)); patch('C_front','LAN',84.5,((925,350),(1100,342),(1105,520),(930,515)),C_n,(83.8,85.2),40); patch('C_roof','LAN',84.5,((925,272),(1040,264),(1092,338),(935,345)),vplane((-8.85,22.),(-4.,21.5)),(83.8,85.2),40)
# the blue house: gable end to the north-east, long side to the north-west
D_f=vplane((-10.74,20.18),(-13.07,17.9)); patch('D_front','LOG',176.,((868,225),(1012,292),(1052,680),(810,560),(805,330)),D_f,(175.6,176.4,175.2),48)
D_s=vplane((-13.07,17.9),(-20.9,20.4)); patch('D_side','LOG',176.,((1012,290),(1190,228),(1225,455),(1060,640)),D_s,(175.6,176.4,175.2),40); patch('D_side2','LAN',64.6,((412,152),(640,145),(690,300),(412,300)),D_s,(64.2,65.0),40)
sheet('south'); save('/home/claude/vb/make/pic/south.pkl')
