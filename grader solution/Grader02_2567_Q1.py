t = input().split()
p = sorted(t)
lent = len(t)

out = []
m = 1

while True:
    if len(out) == lent:
        break 
    else:
        k = 1+sum(p[:m])
        l = (k % len(t)) -1
        if l < 0:
            l = l+len(t)
        x = t[l]
        out.append(str(x))
        t.pop(l)
        m+=1
        
        
print(' '.join(out))        