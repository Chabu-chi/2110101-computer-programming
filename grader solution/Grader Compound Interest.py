d,p,n,mi = input().split()
p =int(p)
n = int(n)
mi = int(mi)

bd,bm,by = d.split("/")
bm = int(bm)

for k in range(1,n+1): #mounth in row
    if mi == bm:
        bm += 12
        if k%4==1:
            i = 2/100*1/12*p
            p += i
        elif k%4==2:
            i = 3/100*1/12*p
            p += i
        elif k%4==3:
            i = 4/100*1/12*p
            p += i
        elif k%4==0:
            i = 5/100*1/12*p
            p += i
    else:
        if k%4==1:
            i = 1/100*1/12*p
            p += i
        elif k%4==2:
            i = 2/100*1/12*p
            p += i
        elif k%4==3:
            i = 3/100*1/12*p
            p += i
        elif k%4==0:
            i = 4/100*1/12*p
            p += i
    mi+=1
    
print(round(p,2))
    