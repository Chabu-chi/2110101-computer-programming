def first_fit(L,e):
    check = False
    for k in L:
        if sum(k) + e <=100:
            k.append(e)
            check = True
            break
    if check == False:
        L.append([e])
    
def best_fit(L, e):
    b = []
    for k in L:
        if sum(k) + e <=100:
            b.append([sum(k),k])
    b.sort()
    
    if b == []:
        L.append([e])
    else:
        for m in L:
            if m == b[-1][1]:
                m.append(e)
                break
            
def partition_FF(D):
    out = []
    for e in D:
        first_fit(out,e)
    return out
    
def partition_BF(D):
    out = []
    for e in D:
        best_fit(out,e)
    return out

exec(input().strip())
    
            