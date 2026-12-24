export default { n: 16, name: "Hall of Doors", theme: 'hall2', ground: "panel", wall: "panel", thin: "plank", fluid: "void", fluidY: -4, pace: 1.2, main: 306, strips: [`
width 83
start 1 3
e slime 29 3
e wslime 41.5 3
e wslime 59 4
g 0 4 3
g 4 5 2
g 5 6 1
g 6 12 0
g 14 17 0
g 17 18 1
g 18 19 2
g 19 34 3
e slime 20 3
e slime 22 3
e slime 24 3
w 19 35 8 99
o 25 7 4
g 34 35 2
g 35 36 2
g 36 37 1
g 37 39 0
win 7.3 2.7
win 16.1 3.1
win 27.8 3.6
win 37.6 4.0
g 44 45 1
g 45 54 4
door a 46 4 to=x
e snail 50 4
door b 52 4 to=y
w 45 54 9 99
g 54 57 3
g 62 75 0
e slime 67 0
b 66 3 B?B?B
b 68 7 M
g 75 83 4
e snail 79 4
w 76 83 9 99`, `
width 83
chk 39
letter 64 10
e wslime 51 6
e slime 34 2
e slime 12 1
w 0 10 7 99
g 0 5 3
e slime 4 3
g 5 8 2
door c 6 2 to=d
g 8 10 1
t 10 23 1
e snail 16 1
e snail 17 1
b 23 5 *B
g 23 38 2
e wslime 31 4
e wslime 35 4
g 38 45 0
door d 41 0 to=c
w 45 58 9 99
rail 45 4 56 4 t=6.4
o 47 8 8
t 62 67 9
o 62 9 2
o 65 9 2
g 62 67 0
rail 68 0 68 11 t=6.6
g 71 77 5
e snailp 74 5
win 64.8 3.8
win 78.9 3.9
g 77 83 2`, `
width 83
chk 40 3
letter 71 11
e slime 57 1
e slime 15 0
e slime 67 1
g 0 9 2
e slime 4 2
e slime 5 2
e slime 7 2
g 9 18 0
door e 12 0 to=f
win 3.3 4.9
win 14.2 5.0
b 16 6 ##
b 16 9 U
lift 21 -4 15 v=-2 n=2
g 25 29 3
g 29 38 4
e snail 32 4
e snail 36 4
b 38 7 C
w 29 38 9 99
win 25.4 5.1
win 36.7 5.1
g 38 42 3
lift 46 -4 15 v=-2 n=2
lift 51 -4 15 v=2 n=2
b 48 6 S
w 53 59 5 99
w 59 60 6 99
w 60 61 7 99
w 61 66 8 99
g 52 65 1
door f 56 1 to=e
e wslime 62 2
b 62 3 OO
g 65 70 1
g 70 74 2
g 74 83 3
b 68 6 BBBB
e wslime 71 4
b 71 9 P
e snailp 80 3`, `
width 57
exit walk
e wslime 12.5 5
e slime 29 3
e snail 38 0
g 0 3 3
b 4 3 #
up 8 3 1
up 10 3 1
g 15 20 3
g 20 26 2
e slime 23 2
g 26 31 3
g 35 43 0
door g 36 0 to=z
e wslime 41 2
w 15 17 7 99
w 17 19 11 99
w 19 43 7 99
b 17 7 ??
win 17.3 4.5
win 27.5 4.5
win 38.7 4.4
g 44 57 3
box 17 52 6
win 49.8 3.7`, `
width 25
zone salon 0 25 -3 12
w 0 1 0 12
w 24 25 0 12
g 0 25 0
w 0 25 11 12
w 1 20 5 7
door x 2 7 to=a
o 10 8 5
o 19 8 3
door y 2 0 to=b
o 6 0 3
o 13 0 3
o 18 0 1
o 13 1 4
letter 17 0
win 8.5 9.4
win 17.0 9.5
win 8.5 2.4
win 17.4 2.5`, `
width 16
zone salon 0 16 -3 10
w 0 1 0 10
w 15 16 0 10
g 0 16 0
w 0 16 9 10
door z 3 0 to=g
win 11.0 3.2
b 8 3 M
o 6 0 1
o 10 0 1`] };
