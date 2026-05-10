n,m,k = [int(e) for e in input().split()]
fac = {}

for _ in range(n):
    x = input().split()
    fac[x[0]] = x[1]
    
must_go = {}

for _ in range(m):
    x = input().split()
    must_go[x[0]] = set()
    for e in x[1:]:
        must_go[x[0]].add(fac[e])
        
for _ in range(k):
    x = input().split()
    result = must_go[x[0]]
    for e in x[1:]:
        result = result.intersection(must_go[e])
    if result == set():
        print('None')
    else:
        out = sorted(result)
        print(' '.join(out))