def add_poly(p1, p2):
    x1 = {}
    for e in p1:
        x1[e[1]] = e[0]
        
    x2 = {}
    for e in p2:
        x2[e[1]] = e[0]

    for ex in x1:
        if ex in x2:
            x2[ex] += x1[ex]
        else:
            x2[ex] = x1[ex]
    out = []
    for e in sorted(x2)[::-1]:
        if x2[e] != 0:
            out.append((x2[e],e))
    return out
        
def mult_poly(p1, p2):
    x1 = {}
    for e in p1:
        x1[e[1]] = e[0]
        
    x2 = {}
    for e in p2:
        x2[e[1]] = e[0]
    result = {}
    
    for e1 in sorted(x1):
        for e2 in sorted(x2):
            c = x1[e1]*x2[e2]
            n = e1+e2
            if n not in result:
                result[n] = c
            else:
                result[n] += c
    out = []
    for e in sorted(result)[::-1]:
        if result[e] != 0:
            out.append((result[e],e))
    return out
for i in range(3):
    exec(input().strip())     