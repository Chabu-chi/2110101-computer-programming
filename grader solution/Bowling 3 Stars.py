result = input().strip()
target = int(input().strip())

total_score = 0
i = 0
for f in range(1,11):
    f_score = 0
    t = result[i:i+3]
    if t == 'XXX': #XXX
        f_score = 30
        i += 1
    elif t[:2] == 'XX' :# XX?
        f_score = 20+int(t[2])
        i += 1
    elif t[0]== 'X' and t[2] == '/': # X?/
        f_score = 20
        i += 1
    elif t[0] == 'X'  :# X??
        f_score = 10 + int(t[1])+int(t[2])
        i += 1
    elif t[1:3] == '/X': # ?/X
        f_score = 20
        i += 2
    elif t[1] == '/': # ?/?
        f_score = 10+int(t[2])
        i += 2
    else: #??
        f_score = int(t[0])+int(t[1])
        i+=2
    total_score += f_score
    if f == target:
        total_score = f_score
        break
print(total_score)
