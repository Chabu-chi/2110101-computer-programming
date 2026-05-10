def sets(A):
    out = []
    for e in A:
        if e not in out:
            out.append(e)
    return out
def intersect(x,y): # x = list of sets
    out = []
    for e in x:
        if e in y :
            out.append(e)
    return sets(out)
def union(x,y):
    out = []
    for e in x:
        if e not in out:
            out.append(e)
    for e in y:
        if e not in out:
            out.append(e)
        
    return sets(out)

n = int(input())
all_set = []
if n != 0:
    u = [int(e) for e in input().split()]
    i = list(u)
    u = sets(u)
    i = sets(i)
else:
    u = []
    i = []
for _ in range(n-1):
    b = [int(e) for e in input().split()]
    u = union(u,b)
    i = intersect(i,b)
print(len(u))
print(len(i))