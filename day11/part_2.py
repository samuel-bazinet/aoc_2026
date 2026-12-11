
G = '>'
L = '<'

with open('input.txt', 'r') as file:
    lines = file.readlines()
    ops = []
    for line in lines:
        line = line.strip().split(' ')[2:]
        op = None
        if len(line) == 7:
            cond = int(line[-1])
            if line[-2] == '>':
                if line[1] == '+':
                    val = int(line[2])
                    op = (lambda x, val=val: x - val, G, cond)
                    assert(op[0](0) == -val)
                else:
                    val = int(line[0])
                    op = (lambda x, val=val: val - x, G, cond)
                    assert(op[0](0) == val)
            else:
                if line[1] == '+':
                    val = int(line[2])
                    op = (lambda x, val=val: x - val, L, cond)
                    assert(op[0](0) == -val)
                else:
                    val = int(line[0])
                    op = (lambda x, val=val: val - x, L, cond)
                    assert(op[0](0) == val)
        else:
            if line[1] == '+':
                val = int(line[2])
                op = (lambda x, val=val: x - val,)
            else:
                val = int(line[0])
                op = (lambda x, val=val: val - x,)
        ops.append(op)
    
    def get_possible(initial: int, func_id: int) -> int:
        global ops
        if func_id < 0:
            return 1
        op = ops[func_id]
        ret_val = 0
        if len(op) == 1:
            ret_val += get_possible(op[0](initial), func_id - 1)
        else:
            possible = op[0](initial)
            if op[1] == G:
                if possible > op[2]:
                    ret_val += get_possible(possible, func_id - 1)
                if initial <= op[2]:
                    # This would be a passthrough
                    ret_val += get_possible(initial, func_id - 1)
            elif op[1] == L:
                if possible < op[2]:
                    ret_val += get_possible(possible, func_id - 1)
                if initial >= op[2]:
                    # This would be a passthrough
                    ret_val += get_possible(initial, func_id - 1)
        return ret_val
    
    # go through the ops backwards and find all the possible ways to get the same result
    
    ranges = [[2026, 2027]]
    for op in ops[::-1]:
        # print(ranges)
        if len(op) == 1:
            # non-destructive, move ranges
            for r in ranges:
                r[0] = op[0](r[0])
                r[1] = op[0](r[1])
                if r[0] > r[1]:
                    r[0], r[1] = r[1]+1, r[0]+1
                
        else:
            new_ranges = []
            for r in ranges:
                add_new = False
                add_old = False
                r0 = op[0](r[0])
                r1 = op[0](r[1])
                if r0 > r1:
                    r0, r1 = r1+1, r0+1
                # print(r0, r1, op[1], op[2])
                if op[1] == G:
                    # range needs to be greater
                    if op[2] in range(r0, r1) and op[2]+1 != r1:
                        # partial range
                        r0 = op[2] + 1
                        add_new = True
                    elif r0 > op[2]:
                        # range fully fine
                        add_new = True
                    if op[2] in range(r[0], r[1]):
                        # partial range
                        r[1] = op[2] + 1
                        add_old = True
                    elif r[1]-1 <= op[2]:
                        # range fully fine
                        add_old = True
                else:
                    # range needs to be smaller
                    if op[2] in range(r0, r1) and op[2] != r0:
                        # partial range
                        r1 = op[2]
                        add_new = True
                    elif r1-1 < op[2]:
                        # range fully fine
                        add_new = True
                    if op[2] in range(r[0], r[1]):
                        # partial range
                        r[0] = op[2]
                        add_old = True
                    elif r[0] >= op[2]:
                        # range fully fine
                        add_old = True
                if add_new and add_old:
                    if r1 in range(r[0], r[1]):
                        # print('merge')
                        new_ranges.append([r0, r[1]])
                    elif r[1] in range(r0, r1):
                        # print('merge')
                        new_ranges.append([r[0], r1])
                    else:
                        new_ranges.append([r[0], r[1]])
                        new_ranges.append([r0, r1])
                elif add_new:
                    new_ranges.append([r0, r1])
                elif add_old:
                    new_ranges.append([r[0], r[1]])
                        
                            
            ranges = new_ranges
                    
        
    
    #result = get_possible(2026, len(ops)-1)
    result = 0
    for r in ranges:
        result += r[1]-r[0]
    print(result)
            
                    
