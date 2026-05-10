def add_poly(p1, p2):
    pol1 = dict()
    for e in p1:
        pol1[e[1]] = e[0]
    pol2 = {}
    for e in p2:
        pol2[e[1]] = e[0]
    for k,v in pol2.items():
        if k in pol1:
            pol1[k] += v
        else:
            pol1[k] = v
    out = list(pol1.keys())
    out.sort(reverse=True )
    ans =[]
    for i in range(len(out)):
        i = out[i]
        c = pol1[i]
        if c != 0:
            ans.append((c,i))
    return ans

def mult_poly(p1, p2):
    pol1 = dict()
    for e in p1:
        pol1[e[1]] = e[0]
    pol2 = {}
    for e in p2:
        pol2[e[1]] = e[0]
    m1 = dict()
    for k1,v1 in pol1.items():
        for k2,v2 in pol2.items():
            x = k1+k2
            c = v1*v2
            if x in m1:
                m1[x] += c
            else:
                m1[x] = c
    out = list(m1.keys())
    out.sort(reverse=True )
    ans =[]
    for i in range(len(out)):
        i = out[i]
        c = m1[i]
        if c != 0:
            ans.append((c,i))
    return ans

for i in range(3):
    exec(input().strip())