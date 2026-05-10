n = int(input())
bidd = {}
bid_p = {}
member = []
for _ in range(n):
    x = input().split()
    p = x[2] #product
    b = x[1] #bidd
    if b not in member:
        member.append(b)

    if x[0] == 'B':
        if (b,p) not in bidd:
            bidd[(b,p)] = x[1:]
        else:
            del bidd[(b,p)]
            bidd[(b,p)] = x[1:]
            
        
    elif x[0] == 'W' and (b,p) in bidd :
        del bidd[(b,p)]
        
        
        

for k,v in bidd.items(): # k is (b,p)  v is [b,p,num]
    p = k[1]
    b = k[0]
    if v != []:
        if p not in bid_p:
            od = 1
            bid_p[p] =  [[-int(v[2]),od,b]]
        else:
            od = 1+len(bid_p[p])
            bid_p[p].append([-int(v[2]),od,b])
            
    
result = {}
for p in sorted(bid_p):
    winner = sorted(bid_p[p])[0]
    b = winner[-1]
    if b not in result:
        result[b] = [-winner[0],[p]]
    else:
        result[b][0] -= winner[0]
        result[b][1].append(p)
    
    
for e in sorted(member):
    if e in result:
        print(e+': $'+str(result[e][0])+' -> '+' '.join(result[e][1]))
    else:
        print(e+': $0')