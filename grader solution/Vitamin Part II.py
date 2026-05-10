n = int(input())
v = []
u = []

for _ in range(n):
    t = input().split()
    x = list(t)
    u.append(t)
    for i in range(1,len(x)):
         x[i] = float(x[i])
    v.append(x)
    
c = input().split()
if c[0] == "show":
    for e in u:
        print(" ".join(e))
        
elif c[0] == "get":
    target = c[1]
    found = False
    for e in u:
        if target in e:
            print(" ".join(e))
            found = True
            break
    if found == False :
        print(target+" not found")
        
elif c[0] == "avg":
    i = int(c[1])
    sum = 0
    for e in v:
        sum+= e[i]
    out = sum/n
    print(round(out,4))
    
elif c[0] == "max":
    i = int(c[1])
    for e in v:
        e.insert(0,-e[i])
    v.sort()
    ans = v[0]
    out = ans[1]+" "+str(ans[i+1])
    print(out)
    
elif c[0] == "sort":
    i = int(c[1])
    for e in v:
        e.insert(0,e[i])
    v.sort()
    out = ""
    for e in v:
        out += e[1]+" "
    print(out.strip())