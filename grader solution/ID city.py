n = int(input())
i_c = {}
c_i = {}
for _ in range(n):
    t = input().strip().split(':')
    ids = t[0].strip()
    city = []
    
    for e in t[1].split(','):
        e = e.strip()
        city.append(e)
            
    i_c[ids] = city
    
    
    
target = input().strip()
t_city = i_c[target]
same = []
for k,v in i_c.items():
    if k != target:
        for ci in v:
            if ci in t_city:
                same.append(k)
                break
    
if len(same) == 0:
    print('Not Found')
else:
    for e in same:
        print(e)
    
    

