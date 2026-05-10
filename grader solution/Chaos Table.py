ally = {}
enemy = {}

def ene(A,B):
    if A in ally:
        for c in ally[A]:
            if c in enemy:
                if B in enemy[c]:
                    return True
    if B in ally:
        for c in ally[B]:
            if c in enemy:
                if A in enemy[c]:
                    return True
    if A in enemy:
        if B in enemy[A]:
            return True
    if B in enemy:
        if A in enemy[B]:
            return True
        
    return False    
        
        
t = input().strip()

while t!= 'End':
    x = t.split()
    if x[0] == 'Ally':
        for e in x[1:]:
            ally[e] = x[1:]
            ally[e].remove(e)
            
    elif x[0] == 'Enemy':
          for e in x[1:]:
            enemy[e] = x[1:]
            enemy[e].remove(e)
            
    if x[0] == 'Table':
        check = True
        table = x[1:]
        table.append(x[1])
        for i in range(0,len(table)-1):
            if ene(table[i],table[i+1]):
                check = False
                break
        if check == True:
            print('Okay')
        elif check == False :
            print('No')
    
    t = input()
    
    

    
