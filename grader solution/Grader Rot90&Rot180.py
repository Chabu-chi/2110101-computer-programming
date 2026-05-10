n = int(input())
txt =[]
for _ in range(0,n):
    t = input()
    tl = len(t)
    txt.append(t)
    
order = input().strip()
if order == "rot90": #rot90
    s =""
    for j in txt[::-1]:
        s+=j
    for i in range(tl):
        print(s[i::tl])
else: #rot180
    for e in txt[::-1]:
        print(e[::-1])