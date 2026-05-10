import numpy as np

def eq(A, B, p):
    x = A-B
    x = x==0
    k = int(x.sum())
    l = A.shape
    lnx = 1
    for e in l:
        lnx *=e
    eff = k / lnx *100
    if eff >= p:
        return True
    return False
        
def closest_point_indexes(points, p):
    d = (points - p)**2
    x = np.sum(d,axis=1)
    mx = np.min(x)
    out = x==mx
    return np.arange(len(d))[out]

def number_of_inversions(A):
    inv = 0
    i =0
    while i<len(A):
        x = A[:-1-i]
        r = A[i+1:]
        ans = x -r
        out = ans>0
        inv += np.sum(out)
        i +=1
    return inv
exec(input().strip())