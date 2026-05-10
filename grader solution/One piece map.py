n = int(input())
path = {}
for _ in range(n):
    x = input().split()
    path[x[0]] = (x[1],int(x[2]))

n = int(input())

for _ in range(n):
    check = True
    init,final = input().split()
    if init in path:
        ne_is = path[init][0]
        d = path[init][1]
    else:
        check = False
        
    while check == True:
        if final == ne_is :
            
            break
        elif ne_is == init:
            check = False
            break 
        else:
            if ne_is not in path:
                check = False
                break
            else:
                d += path[ne_is][1]
                ne_is = path[ne_is][0]
    
    if check == True:
        print(d)
    else:
        print('Route not found')
    