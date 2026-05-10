def f(t,w):
    k = 0
    for e in t:
        if e ==w:
            k +=1
    out = k/len(t)
    return out

def spe(t):
    repeat =[]
    for e in t:
        if e not in repeat:
            repeat.append(e)
    return 1/(len(repeat))

n = int(input())
book = {}
for _ in range(n):
    name = input().strip()
    txt = input().strip().split()
    book[name] = txt
    
s = input().strip()
while s != '-1' :
    out = []
    for k,v in book.items():
        score = f(v,s)*spe(v)
        out.append([score,k])
    out.sort(reverse=True )
    if out[0][0] == 0:
        print('NOT FOUND')
    else:
        print(out[0][1] )
    s = input().strip()   
    