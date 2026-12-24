export default { n: 17, name: "Lift Shafts", theme: 'hall3', ground: "panel", wall: "panel", thin: "plank", fluid: "void", fluidY: -4, pace: 1.25, main: 304, strips: [`
width 82
start 1 3
letter 40 9
b 9 3 M
g 0 5 3
g 5 11 0
door a 7 0 to=x
lift 14 -4 15 v=2 n=2
w 20 27 9 99
g 19 27 5
e snailp 24 5
lift 31 -4 15 v=2 n=2
lift 35 -4 15 v=2 n=2
up 39 4 2
win 5.0 4.3
win 17.5 4.7
win 29.1 4.9
lift 44 -4 15 v=-1.5 n=2
w 50 65 8 99
w 65 66 7 99
w 66 67 6 99
w 67 70 5 99
g 49 58 3
b 51 6 L
b 57 6 BBB
e slime 54 3
e slime 56 3
up 58 2 1
g 59 64 3
e snail 62 3
g 64 82 0
e slime 66 0
down 70 5 1
b 73 2 ??
o 73 8 2
door b 77 0 to=c`, `
width 82
chk 2
letter 56 8
g 0 6 0
e wslime 4 1
w 11 17 9 99
g 11 12 2
g 12 13 3
g 13 17 4
door c 14 4 to=b
rail 21 3 31 3 t=6
b 24 6 O
o 26 6 3
b 30 6 O
rail 37 3 47 3 t=6 at=0.5
b 41 5 U
win 35.3 4.7
o 46 4 3
w 53 57 5 7
door d 54 7 to=f
win 48.1 5.5
o 59 9 2
g 53 59 0
e slime 56 0
g 59 68 3
e snailp 61 3
e snail 65 3
win 60.7 5.3
b 67 6 *
g 71 74 0
g 74 78 1
g 78 82 2
e slime 78 2
o 74 4 2
win 72.5 4.7`, `
width 82
chk 49
g 0 2 2
w 7 23 6 99
w 23 24 7 99
w 24 25 8 99
w 25 27 9 99
w 27 28 10 99
w 28 29 11 99
b 7 4 O
b 9 4 O
b 11 4 O
g 7 13 1
g 13 26 1
e wslime 16 2
e wslime 24 3
g 26 30 1
door e 27 1 to=d
g 30 33 0
g 36 40 3
e snailp 38 3
win 1.8 4.1
w 49 60 7 99
g 40 48 3
e snailp 44 3
door f 46 3 to=e
g 48 59 0
b 53 3 ???
e snail 55 0
down 63 2 1
g 67 74 2
e slime 71 2
b 71 5 L
t 74 76 1
g 76 78 2
t 78 80 1
g 80 82 2
win 65.8 4.1
win 75.4 3.9`, `
width 58
exit walk
g 0 4 3
g 4 8 2
g 8 12 1
g 12 15 0
t 15 19 0
g 19 25 0
t 25 28 0
e slime 17 0
e slime 19 0
e slime 26 0
b 3 5 O
b 7 4 O
b 11 3 O
b 20 3 BCB
g 28 34 3
door g 30 3 to=z
down 37 2 1
win 1.4 4.1
win 14.6 4.3
win 25.5 4.3
win 36.7 4.3
g 41 45 0
g 45 46 1
g 46 47 2
g 47 58 3
w 47 58 8 99
box 18 54 5
win 47.0 4.1`, `
width 23
zone salon 0 23 -3 11
w 0 1 0 11
w 22 23 0 11
g 0 23 0
w 0 23 10 11
o 4 5 7
w 4 11 3 5
o 4 2 7
o 4 1 7
w 13 15 3 4
b 17 3 #
o 15 6 3
door x 2 0 to=a
door y 19 0 to=a
win 5.9 7.1
win 12.3 7.1
win 18.3 6.9`, `
width 16
zone salon 0 16 -3 10
w 0 1 0 10
w 15 16 0 10
g 0 16 0
w 0 16 9 10
door z 3 0 to=g
win 11.0 3.2
b 8 3 M
letter 12 0`] };
