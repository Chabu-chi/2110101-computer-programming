n = int(input())

name = {}
gr = {}
t = {}
f = {}
for _ in range(n):
    x =[str(e) for e in input().split()]
    name[x[0]] = x
    if x[1] not in gr:
        gr[x[1]] = {x[0]}
    else:
        gr[x[1]].add(x[0])
    if x[2] not in t:
        t[x[2]] = {x[0]}
    else:
        t[x[2]].add(x[0])
    if x[3] not in f:
        f[x[3]] = {x[0]}
    else:
        f[x[3]].add(x[0])


target = input().split()
c = [gr,t,f]
out = []
if len(target) == 1 :
    l_name = []
    tar = target[0]
    for c1 in c:
        if tar in c1:
            l_name = c1[tar]
            break # find condition
    
    for n in l_name:
        out.append(name[n])
elif len(target) == 2 :
    n1 = set()
    n2 = set()
    for c1 in c:
        if target[0] in c1:
            n1 = c1[target[0]]
            break
    for c2 in c:
        if target[1] in c2:
            n2 = c2[target[1]]
            break
    l_name = n1&n2
    for n in l_name:
        out.append(name[n])
elif len(target) == 3 :
    n1 = set()
    n2 = set()
    n3 = set()
    for c1 in c:
        if target[0] in c1:
            n1 = c1[target[0]]
            break
    for c2 in c:
        if target[1] in c2:
            n2 = c2[target[1]]
            break
    for c3 in c:
        if target[2] in c3:
            n3 = c3[target[2]]
    l_name = n1&n2&n3
    for n in l_name:
        out.append(name[n])

out.sort()
if len(out) == 0:
    print('Not Found')
else:
    for e in out:
        print(' '.join(e))
    
    