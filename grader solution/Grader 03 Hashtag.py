clip = {}
t = input().strip()
total  = set()
while t != 'q':
    x = t.split()
    clip[x[0]] = x[1:]
    t = input().strip()
        
wat = input().split()


for c in wat:
    if c in clip:
        total = total.union(clip[c])
    

    
same = {}
for k,v in clip.items():
    if k not in wat and k in clip:
        s = len(set(v)&total)
        if s not in same:
            same[s] = [k]
        else:
            same[s].append(k)

if len(same) == 1 and list(same.keys()) == [0] :   
    print('No suggested clip')
else:
    m = max(same.keys())
    out = sorted(same[m])
    print(' '.join(out)) 
    