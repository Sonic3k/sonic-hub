export default { n: 19, name: "Nothing Below", theme: 'hall5', ground: "panel", wall: "panel", thin: "plank", fluid: "void", fluidY: -4, main: 226, strips: [`
width 83
start 3
b 12 3 ?M
g 0 18 0
o 9 3 4
in 18.0
w 18 35 13 99
down 22 2 2
down 27 3 1
b 31 4 ####
b 33 8 ?
rail 39 5 49 5 t=6
win 27.8 5.5
win 38.6 5.7
o 43 6 4
rail 57 1 57 12 t=6 at=0.62
letter 57 14
b 63 9 O
b 63 4 ##/##
b 69 5 ######
e snailp 72 6
up 76 6 3
win 50.4 5.5
win 61.6 5.5`, `
width 83
rail 24 5 29 5 t=4.4
chk 37
lift 3 -4 15 v=-2 n=2
o 6 9 2
lift 10 -4 15 v=2 n=2
b 16 7 ####/####
e pot 19 9
b 18 11 P
orb 23 13 23 5
b 23 14 B
o 26 6 4
b 28 13 ##
e snailp 28 14
w 29 35 13 18
orb 31 13 31 2
out 34.4
g 34 50 0
b 41 3 BBB
win 13.1 6.7
win 24.7 6.7
e pot 45 0
e pot 47 0
in 50.7
rail 56 8 62 8 at=0.5
rail 56 4 62 4
rail 55 1 62 1 t=4.6
b 60 6 O
b 60 2 L
b 67 10 ####
door a 68 11 to=x
b 76 6 ##/##
letter 76 10
win 63.5 5.7
win 74.5 5.5`, `
width 60
chk 2 3
exit walk
t 1 8 3
e snailp 5 3
b 8 6 ##
door b 9 7 to=y
orb 14 13 14 3
b 17 3 ##
w 17 22 12 99
w 24 29 12 99
t 22 24 12
lift 22 -4 15 v=2 n=2
lift 29 -4 15 v=-2 n=2
t 29 31 3
w 35 37 6 7
e snailp 35 7
letter 40 10
down 42 5 1
g 48 59 2
win 49.1 4.7
box 20 51 4`, `
width 24
zone salon 0 24 -3 16
w 0 1 0 16
w 23 24 0 16
g 0 24 0
w 0 24 15 16
w 1 8 10 12
door x 2 12 to=a
o 6 12 2
b 1 3 S
o 9 6 6
o 8 5 8
o 7 4 10
w 7 16 0 3
door y 19 0 to=b
win 5.0 5.4
win 17.6 5.4`] };
