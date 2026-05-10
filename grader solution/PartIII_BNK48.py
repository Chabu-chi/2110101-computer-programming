t = input()

voting = {}
oshi = {}
ota = {}
while True:
    if t == '1':
        out = []
        txt = ''
        for k,v in voting.items():
            out.append([-v,k])
        out.sort()
        for e in out[:3]:
            txt += e[1]+', '
        print(txt.strip(', '))
        break 
    elif t == '2' :
        out = []
        txt = ''
        for k,v in ota.items():
            out.append([-len(v),k])
        out.sort()
        for e in out[:3]:
            txt += e[1]+', '
        print(txt.strip(', '))
        break
    elif t  == '3':
        oshi_bnk = {}
        for name,id_d in oshi.items():
            m = max(id_d.values())
            id_o = []
            for ids in id_d:
                if m == id_d[ids]:
                    id_o.append(ids)
                    
                if ids not in oshi_bnk:
                    oshi_bnk[ids] = []
            id_o.sort()
            
            oshi_bnk[id_o[0]].append(name)
        
        out = []
        txt = ''
        for k,v in oshi_bnk.items():
            out.append([-len(v),k])
        out.sort()
        for e in out[:3]:
            txt += e[1]+', '
        print(txt.strip(', '))            
                
        break
    
    n,i,v = t.split()
    v = int(v)
    
    if i not in voting:
        voting[i] =0
    voting[i] += v
    
    if i not in ota:
        ota[i] = set()
    ota[i].add(n)
    
    
    if n not in oshi:
        oshi[n] = {}
    if i not in oshi[n]:
        oshi[n][i] = 0
    oshi[n][i] += v
    
    t = input().strip()
        
    
    