
acc = 2026

with open('practice.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        line = line.strip().split(' ')[2:]
        op = None
        if len(line) == 7:
            cond = int(line[-1])
            if line[-2] == '>':
                if line[1] == '+':
                    val = int(line[2])
                    op = lambda x: x + val if x > cond  else x
                else:
                    val = int(line[0])
                    op = lambda x: val - x if x > cond  else x
            else:
                if line[1] == '+':
                    val = int(line[2])
                    op = lambda x: x + val if x < cond  else x
                else:
                    val = int(line[0])
                    op = lambda x: val - x if x < cond  else x
        else:
            if line[1] == '+':
                val = int(line[2])
                op = lambda x: x + val
            else:
                val = int(line[0])
                op = lambda x: val - x
        acc = op(acc)
    print(acc)

            
                    
