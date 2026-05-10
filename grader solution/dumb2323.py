t = [int(e) for e in input().split()] 
lent = len(t)
p = sorted(t)

k = 1
m = 1
out = []
while True :
    if len(out) == len(t):
        break
    
    lent1 = len(t) # lent1 is lent
    
    k += int(p[m-1]) # k is key of D(k)
    
    l = (k % lent1) - 1
    
    if l < 0:
        l += lent1
        
    x = t[l]
    out.append(str(x))
    t.pop(l)
    
    m += 1
    
print(' '.join(out))
    
    
    
    
    
    
    
    
    