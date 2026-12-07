from z3 import *

s = Solver()

with open('input.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        line = line.strip().split(' ')
        # use z3 lol
        if 'at' in line:
            position = line[-1].split(',')
            x = Real(line[0]+"_x")
            y = Real(line[0]+"_y")
            s.add(x == int(position[0]))
            s.add(y == int(position[1]))
        elif 'between' in line:
            a = line[-3]
            a_x = Real(a+'_x')
            a_y = Real(a+'_y')
            b = line[-1]
            b_x = Real(b+'_x')
            b_y = Real(b+'_y')
            x = Real(line[0]+"_x")
            y = Real(line[0]+"_y")
            s.add(x == (a_x+b_x)/2)
            s.add(y == (a_y+b_y)/2)
        else:
            diff = line[2].split(',')
            x = Real(line[0]+"_x")
            y = Real(line[0]+"_y")
            b_x = Real(line[-1]+"_x")
            b_y = Real(line[-1]+"_y")
            s.add(x == b_x+int(diff[0]))
            s.add(y == b_y+int(diff[1]))

if s.check() == sat:
    model = s.model()
    X_x, X_y = Reals('X_x X_y')
    print(f'{model[X_x]},{model[X_y]}')     
else:
    print("ERROR")
# basically go backwards
