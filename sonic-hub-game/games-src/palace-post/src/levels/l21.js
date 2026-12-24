export default { n: 21, name: "The Last Floor", theme: 'hall7', ground: "panel", wall: "panel", thin: "plank", fluid: "void", fluidY: -4, pace: 1.42, main: 330, strips: [`
width 82
start 1.5 1
letter 61 13
chk 67 1
g 0 5 1
g 8 14 0
e snailp 10 0
g 14 15 1
g 15 16 2
g 16 17 3
g 17 18 4
g 18 23 5
e wslime 17 6
e wslime 23 8
o 19 7 3
g 23 28 6
orb 29 11 29 0
w 31 37 7 99
w 37 39 8 99
w 39 40 9 99
w 40 40 10 99
w 40 41 11 99
w 41 42 11 99
g 31 38 0
door a 33 0 to=b
e snailp 36 0
down 34 3 1
win 9.1 3.9
win 39.7 3.9
lift 43 -4 15 v=2 n=2
down 48 4 1
lift 51 -4 15 v=-2 n=2
win 54.6 4.4
g 57 59 9
g 59 60 8
g 60 61 7
g 61 62 6
door b 57 9 to=a
b 61 10 U
orb 63 11 63 0
w 65 79 6 99
o 70 5 3
o 76 5 2
g 65 82 1
e slime 70 1
e slime 72 1
e slime 77 1`, `
width 82
chk 42 2
g 0 2 2
g 2 3 3
g 3 4 4
g 4 5 5
g 5 6 5
g 6 7 6
g 7 8 7
g 8 12 8
e wick 5 5
e wick 8 8
door c 10 8 to=z
t 12 17 8
e wick 14 8
lift 14 -4 15 v=2 n=2
b 17 7 ??
down 19 7 1
b 17 3 ???
w 20 22 3 99
w 22 23 4 99
w 23 24 4 99
g 15 25 0
o 16 4 1
o 16 2 1
e slime 20 0
orb 26 11 26 0
w 30 31 10 99
orb 30 9
g 28 34 3
b 30 5 OOO
orb 35 11 35 0
b 39 5 BBB
g 37 40 2
g 40 51 2
e snail 41 2
e slime 47 2
lift 52 -4 15 v=-2 n=2
w 54 57 6 7
o 54 7 3
b 55 9 S
w 57 59 6 99
w 59 60 7 99
w 60 76 8 99
g 54 59 2
e snailp 56 2
g 60 76 3
e snail 63 3
beam 65 3 8
beam 71 3 8
o 67 6 3
door d 68 3 to=e
orb 77 12 77 -1
b 79 3 O
g 79 83 0`, `
width 82
chk 72 3
letter 29 11
g 0 3 1
b 6 1 ##
door e 6 2 to=f
rail 10 4 22 4 t=7
b 13 7 S
rail 20 7 31 7 t=6.4
o 20 10 3
b 28 7 O
w 37 42 10 99
w 37 42 6 7
door f 38 7 to=g
e wick 40 7
w 37 42 2 3
door g 38 3 to=e
e wick 41 3
w 47 50 10 99
w 54 59 11 99
t 42 47 7
w 47 50 6 7
t 50 54 7
g 54 59 7
e snailp 55 7
lift 44 -4 15 v=-2 n=2
t 42 46 3
g 46 49 3
t 49 54 3
e wick 49 3
orb 52 12 52 1
down 63 3 1
b 70 6 ?
g 69 76 3
e snailp 71 3
g 77 83 5
e wslime 78 7`, `
width 84
chk 56
exit hold
g 0 6 1
e wslime 3 3
o 8 5 2
lift 11.6 -4 15 v=-2 n=2
g 17 22 5
door h 18 5 to=q
g 22 23 4
g 23 24 3
w 17 23 9 99
down 19 8 1
w 23 24 8 99
w 24 25 7 99
w 25 26 6 99
w 26 45 5 99
b 27 4 BBB
g 25 33 0
e snailp 28 0
g 35 45 0
e snail 39 0
win 34.3 2.4
o 45 4 3
w 48 55 6 99
g 48 55 1
beam 51 1 6
g 55 83 0
b 57 3 M
win 48.7 2.7
win 61.3 2.5
win 74.8 2.5
door i 60 0 to=h
e king 68 0 from=-6 to=7
o 67 4 3
box 22 77 3`, `
width 16
zone salon 0 16 -3 10
w 0 1 0 10
w 15 16 0 10
g 0 16 0
w 0 16 9 10
door z 3 0 to=c
win 11.0 3.2
b 8 3 M
o 11 0 2`, `
width 16
zone salon 0 16 -3 10
w 0 1 0 10
w 15 16 0 10
g 0 16 0
w 0 16 9 10
door q 3 0 to=h
win 11.0 3.2
b 8 3 M
b 11 3 S
letter 12 0`] };
