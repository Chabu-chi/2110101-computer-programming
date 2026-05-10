def row_number(t, e):
    for k in range(len(t)):
        if e in t[k]:
            return k
        
def flatten(t):
    m = row_number(t,0)
    t[m].remove(0)
    out = []
    for e in t:
        for j in e:
            out.append(j)
    return out

def inversions(x):
    ans = 0
    for i in range(len(x)-1):
        for j in range(i,len(x)):
            if x[i]>x[j]:
                ans+=1
    return ans

def solvable(t):
    k = row_number(t, 0)
    n = len(t)
    x = flatten(t)
    m = inversions(x)
    
    if  n%2 ==1:
        if m%2 ==0 :
            return True
    else:
        if m%2 == 1 and k%2 == 0:
            return True
        elif m%2 == 0 and k%2 ==1:
            return True
    return False
            
        
exec(input().strip())          