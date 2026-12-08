result = ''

with open('input.txt', 'r') as file:
    lines = file.readlines()
    seed = lines[0].strip().split(' ')[-1]
    start = int(lines[1].strip().split(' ')[-1]) - 1 # need to drop by 1 to account for 0 indexing
    length = int(lines[2].strip().split(' ')[-1])
    total_length = start + length
    
    index = 0
    
    password = list(seed)
    
    while len(password) < total_length:
        if index == 0:
            password.extend(password[0])
        else:
            password.extend(password[2*index:index-1:-1])
        index += 1
        
    result = ''.join(password[start:start+length])
    print(result)