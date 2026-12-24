export default { n: 20, name: "Candle Halls", theme: 'hall6', ground: "panel", wall: "panel", thin: "plank", fluid: "void", fluidY: -4, pace: 1.42, main: 309, strips: [`
width 82
start 1 3
letter 42 12
g 0 8 3
door a 5 3 to=z
b 7 6 C
b 12 3 BB
g 8 9 3
g 9 10 2
g 10 11 1
g 11 18 0
e slime 16 0
lift 21 -4 15 v=-2 n=2
g 25 38 5
e snail 27 5
b 29 8 OO
e wick 33 5
e wick 35 5
o 36 8 3
lift 39 -4 15 v=2 n=2
w 41 44 6 9
o 41 10 3
g 41 50 2
e slime 45 2
w 44 50 6 99
t 50 52 7
w 52 57 7 99
w 57 62 6 99
down 62 6 1
g 52 57 2
e snail 55 2
g 57 63 2
e slime 60 2
g 67 74 2
door b 68 2 to=x
e slime 72 2
b 73 5 M
b 74 8 ?
g 74 82 1
e snailp 79 1`, `
width 82
chk 20
letter 53 6
g 0 6 2
e wslime 4 3
orb 7 9 7 -1
g 10 16 4
e snail 14 4
b 11 7 ?O?
g 16 32 0
door c 17 0 to=d
e slime 22 0
e slime 25 0
door d 28 0 to=c
o 20 3 3
g 35 36 0
g 36 37 1
g 37 38 2
g 38 45 3
w 38 45 9 99
o 38 3 3
e wslime 41 5
g 45 46 2
g 46 47 1
g 47 48 0
down 44 5 1
orb 50 8 50 -1
b 52 0 ####/.##.
door e 53 2 to=f
orb 57 8 57 -1
w 64 70 9 99
g 61 63 0
g 63 63 1
g 63 64 2
g 64 69 3
door f 68 3 to=e
t 69 78 2
b 73 5 *
g 78 82 2
e wick 79 2`, `
width 82
chk 49
g 0 3 2
g 3 4 2
g 4 5 1
g 5 9 0
e snailp 7 0
o 5 4 3
lift 12 -4 15 v=-2 n=2
g 16 22 5
e wick 19 5
g 22 23 5
g 23 24 5
g 24 25 4
g 25 46 3
w 25 44 8 99
down 29 7 1
down 38 7 1
door g 27 3 to=h
e wslime 32 6
door h 37 3 to=g
e wslime 41 6
g 46 47 3
g 47 48 2
g 48 49 1
g 49 54 0
e snailp 51 0
orb 56 9 56 0
b 59 4 ??
g 59 65 1
e slime 62 1
g 65 72 1
e snail 67 1
g 72 82 3
e wick 75 3
e slime 79 3
o 76 6 3`, `
width 63
chk 29 2
letter 43 12
exit walk
g 0 4 3
door i 2 3 to=j
orb 6 9 6 0
w 9 16 9 99
g 9 15 0
e snail 12 0
b 10 3 ?M?
orb 17 10 17 0
g 18 30 2
door j 19 2 to=i
e wick 23 2
e wick 26 2
down 25 4 1
w 31 38 10 99
t 38 41 9
g 31 38 4
e wslime 33 5
t 38 41 4
b 37 7 ?
e snailp 40 4
g 41 45 9
e wick 42 9
g 49 51 3
g 51 52 2
g 52 53 1
g 53 63 0
box 21 58 3
win 14.2 6.0
win 26.9 6.0
win 36.3 6.0
win 47.5 5.6
win 60.0 5.2`, `
width 19
zone salon 0 19 -3 13
w 0 1 0 13
w 18 19 0 13
g 0 19 0
w 0 19 12 13
door x 2 8 to=b
t 1 14 8
o 9 9 5
t 5 18 5
o 5 6 9
t 1 13 3
o 5 3 8
door y 2 0 to=b
o 9 0 4`, `
width 16
zone salon 0 16 -3 10
w 0 1 0 10
w 15 16 0 10
g 0 16 0
w 0 16 9 10
door z 3 0 to=a
win 11.0 3.2
b 8 3 L
o 11 0 3`] };
