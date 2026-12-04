
with open('input.txt', 'r') as file:
    lines = file.readlines()
    barcode = ''
    for line in lines:
        line = line.strip()
        barcode += line
    
    for length in range(1, len(barcode)):
        sub = list(barcode[:length])
        found = True
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            elif c != sub[i%length]:
                if sub[i%length] == '?':
                    sub[i%length] = c
                    continue
                found = False
                break
        if found:
            print(length)
            break
            
