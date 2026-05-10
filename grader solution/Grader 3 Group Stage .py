n = int(input())

t_n = {}
for _ in range(n):
    team,nat = input().split()
    t_n[team] = nat
    
    
t = input().strip()
while t != 'q':
    check = True
    x = t.split()
    nat = []
    for e in x: # e is input team
        if e not in t_n:
            check = False
            break 
        else:
            if t_n[e] not in nat:
                nat.append(t_n[e])
            else:
                check = False
                break
    if check == True :
        print('OK')
    else:
        print('Not OK')
    t = input().strip()
            
            