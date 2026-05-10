n = int(input())
txt= []
t_m = []
for _ in range(n):
    txt.append(input())
    
for k in txt:
    t =[]
    i = 0
    if len(k)!= 0 :
        while (k[i] == "." and k[i+1] == "." and i < len(k)-1):
            t.append(".")
            i +=2
            if k[i].isalpha() or k[i].isnumeric():
                break
    for j in range(i,len(k)):
        t.append(k[j])   
    print("".join(t))
    
