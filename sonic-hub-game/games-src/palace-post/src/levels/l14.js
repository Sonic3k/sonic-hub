export default { n: 14, name: "The Lift Keep", theme: 'iron', ground: "keep", wall: "keep", fluid: "lava", pace: 1.45, strips: [`
width 83
start 1 3
b 21 6 M
e ember 8 3
e ember 12.5 4 at=0.3
e ember 17 4 at=0.6
e helm 51 0
e thorn 64 0
e tortp 66 8
pipe up 58 9 base=8 shut=1
letter 65 9
o 61 8 3
g 0 4 3
g 4 5 2
g 5 6 1
g 6 7 0
g 10 12 0
g 14 16 1
g 19 24 3
g 24 40 0
w 26 33 4 8
w 35 36 4 8
w 37 38 4 8
w 39 40 4 8
w 41 42 4 8
g 40 83 0
w 45 72 12 99
spk 46 47 12 d
spk 70 71 12 d
w 44 54 4 8
w 54 62 6 8
w 62 72 4 8
spk 46 47 8
spk 69 70 8
spk 45 46 4 d
spk 70 71 4 d
spk 46 47 0
spk 69 70 0
spk 74 75 0
pipe p1 57 3 to=up
w 73 79 4 7
spk 74 75 7`, `
width 83
chk 24 3
letter 41 9
e ember 10 5
e ember 14.5 6 at=0.25
e ember 19 5 at=0.5
e ember 27 5 at=0.7
e helm 45 0
e thorn 43 3
e tortp 47 7
e ember 62.5 4 at=0.4
g 0 1 0
g 1 5 3
b 8 2 !!
b 12 6 !!!
b 16 2 !!
g 22 26 3
g 29 40 0
w 29 30 2 7
w 30 31 5 7
w 31 35 6 7
w 36 52 6 7
w 40 41 7 8
w 31 52 2 3
g 40 62 0
spk 57 59 0
g 64 69 3
lift 72 -4 15 v=-2 n=2 spike=d
g 77 81 0`, `
width 83
chk 60
letter 38 8
e ember 22.5 5
e ember 33.5 3 at=0.3
e ember 42.7 3 at=0.6
e ember 47.7 3 at=0.1
e helm 63 0
e ember 67.5 4 at=0.5
g 0 5 0
spk 4 5 0
g 5 9 3
lift 11 -4 15 v=2 n=2 spike=u
g 15 22 0
spk 18 19 0
g 24 28 4
g 28 33 0
g 35 38 0
g 39 42 0
w 31 34 3 4
w 36 39 3 4
w 40 43 3 4
w 32 35 6 7
w 37 40 6 7
w 42 44 6 7
w 45 48 3 4
w 46 49 6 7
g 44 47 0
g 49 54 0
g 54 59 3
g 59 66 0
g 70 83 0
spk 73 74 0
b 73 1 H
spk 76 77 0
b 76 1 H`, `
width 84
b 17 3 ###
out 54.5
exit walk
g 0 5 0
hover 7.8 3
g 11 22 0
g 22 27 7
g 27 29 6
spk 27 29 6
g 29 30 5
g 30 31 4
spk 30 31 4
g 31 33 3
e ember 35 5
g 36 38 3
e ember 39 6
g 41 42 3
e ember 43 5
g 45 53 3
e crow 48 3
w 45 54 9 99
g 53 54 2
g 54 55 1
g 55 83 0 ground
box 15 66 3
sign 77.3 palace`] };
