export default { n: 10, name: "The Fire Keep", theme: 'fire', ground: "keep", wall: "keep", fluid: "lava", pace: 1.35, strips: [`
width 83
start 1 0
letter 38 11
e ember 12 4 at=0.4
e thorn 68 3
g 0 9 0
pipe p1 3 2 shut=1
b 11 -1 !!
g 14 20 0
e pot 19 0
o 11 4 2
o 16 4 2
w 20 24 8 99
spk 20 24 8 d
e ember 22 4
g 24 31 3
e tort 28 3
b 26 6 #####
pipe p2 26 8 base=7 shut=1
g 32 34 3
b 35 9 #
b 41 9 #
b 44 3 ?M?
b 47 6 ##
pipe p3 47 10 base=7 to=p9
g 39 51 0
e pot 47 0
e ember 52 3
g 54 55 0
g 55 62 3
e helm 58 3
b 60 5 BB
g 62 64 0
spk 62 64 0
g 64 75 3
pipe p4 64 4 base=3 shut=1
pipe p5 67 6 base=3 shut=1
e tortp 71 3
w 75 80 9 99
spk 75 80 9 d
e ember 76 5
g 78 83 2
e pot 81 2
o 62 9 2`, `
width 83
b 13 1 !!
b 17 0 !!
g 80 83 0
chk 37
e ember 16 4 at=0.3
e ember 51 3 at=0.6
e thorn 62 2
g 0 7 4
b 3 7 P
e pot 3 4
pipe p6 5 7 base=4 to=p2
g 7 8 3
spk 7 8 3
g 8 9 2
spk 8 9 2
g 9 10 1
spk 9 10 1
o 13 6 3
g 22 29 0
pipe p7 25 3 to=p8
w 27 29 0 99
g 31 38 0
pipe p8 31 2 base=0 shut=1
e tortp 35 0
g 38 40 3
g 40 46 2
e helm 40 2
e helm 43 2
b 42 5 HH
b 48 -1 !!
b 52 -1 !!
g 56 65 2
e tort 58 2
pipe p9 60 3 base=2 shut=1
e pot 64 2
g 65 66 -1
spk 65 66 -1
g 66 75 1
pipe p10 66 3 base=1 shut=1
e pot 71 1
e pot 72 1
o 72 4 3
e ember 77 4`, `
width 83
chk 81
letter 23 10
e thorn 47 0
e ember 38.5 4 at=0.5
g 0 9 0
spk 3 4 0
pipe p11 4 4 to=p13
pipe p12 7 2 base=0 shut=1
spk 8 9 0
e ember 10 4
g 13 16 0
b 14 1 N
e ember 18 5
b 20 6 #
b 25 6 #
w 21 25 5 7
spk 21 25 5 d
e tort 23 7
g 20 36 0
b 20 0 #
b 29 7 BBB
o 29 6 3
b 30 0 BBP
pipe p13 33 4 base=0 shut=1
g 38 40 0
o 40 3 2
o 12 10 3
g 40 56 0
e helm 40 0
b 44 3 ##
pipe p14 44 6 base=4 to=p15
spk 50 53 0
e ember 57 3
g 59 64 0
pipe p15 59 1 base=0 shut=1
pipe p16 61 3 to=p17
b 78 3 ##
pipe p17 78 5 base=4 shut=1
g 78 83 0
e pot 81 0`, `
width 83
letter 66 7
exit door 78.75
e helm 53 0
g 0 7 0
e tortp 3 0
o 2 3 3
g 8 14 3
pipe p18 10 6 base=3 to=p19
w 12 14 0 99
g 14 23 0
pipe p19 14 1 shut=1
b 21 3 ??
e ember 25 3
g 28 40 0
e helm 31 0
b 34 3 U
e pot 36 0
e pot 38 0
b 38 3 ##
pipe p20 38 5 base=4 to=p21
g 40 47 0
e tortp 43 0
o 44 2 2
w 47 50 0 99
g 49 63 0
pipe p21 50 1 shut=1
e crow 59 0
o 61 3 3
e ember 66 4
g 68 83 3
box 11 75 6
door exit 78 3 big`] };
