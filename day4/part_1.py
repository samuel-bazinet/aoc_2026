from itertools import product

instructions = 0

options = 'roygbv'

def build_sub(string: str, length: int) -> list[str]:
    # honstely not too sure how this works... should look into it at some point :) just saving some coding time
    pools = [options if c == '?' else [c] for c in string[:length]]
    return [''.join(comb) for comb in product(*pools)]
    

def find_repeated_string(string: str, length: int) -> int:
    # this is all me tho, no research guiding me
    sub_build = build_sub(string, length)
    for sub in sub_build:
        found = True
        for i, c in enumerate(string):
            if c == "?":
                continue
            elif c != sub[i%length]:
                found = False
                break
        if found:
            return length
    
    return find_repeated_string(string, length + 1)

with open('input.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        line = line.strip()
        instructions += find_repeated_string(line, 1)
        
print(instructions)
