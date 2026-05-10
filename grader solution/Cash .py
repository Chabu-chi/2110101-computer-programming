def total(pocket):
    total = 0
    for k,v in pocket.items():
        total += int(k)*int(v)
    return total

def take(pocket, money_in):
    for k,v in money_in.items():
        if k in pocket:
            pocket[k] +=v
        else:
            pocket[k] = v
    
    
def pay(pocket, amt):
    p = total(pocket)
    if amt>p:
        return {} 
    else:
        inv ={}
        n1 = amt//100
        if 100 not in pocket:
            n1 = 0
        elif n1>0 and n1< pocket[100] :
            inv[100] = n1
            pocket[100] -=n1
        elif n1>0:
            n1 = pocket[100]
            inv[100] = n1
            pocket[100] -=n1
            
            
        n2 = (amt-n1*100)//50
        if 50 not in pocket:
            n2 =0
        elif n2>0 and n1< pocket[50] :
            inv[50] = n2
            pocket[50] -=n2
        elif n2>0:
            n2 = pocket[50]
            inv[50] = n2
            pocket[50] -=n2
            
        n3 = (amt-n1*100-n2*50)//10
        if 10 not in pocket:
            n3 = 0
        elif n3>0 and n3< pocket[10] :
            inv[10] = n3
            pocket[10] -=n3
        elif n3>0:
            n3 = pocket[10]
            inv[10] = n3
            pocket[10] -=n3
            
        n4 = (amt-n1*100-n2*50-n3*10)//5
        if 5 not in pocket:
            n4 =0 
        elif n4>0 and n4< pocket[5] :
            inv[5] = n4
            pocket[5] -=n4
        elif n4>0:
            n4 = pocket[5]
            inv[5] = n4
            pocket[5] -=n4
            
        n5 = (amt-n1*100-n2*50-n3*10-n4*5)//1
        if 1 not in pocket:
            n5 = 0
        elif n5>0 and n5 < pocket[1] :
            inv[1] = n5
            pocket[1] -=n5
        elif n5>0:
            n5 = pocket[1]
            inv[1] = n5
            pocket[1] -=n5
            
        return inv
exec(input().strip())