t = input().lower()
n = int(input())
t1 = ''
txt = ''
for _ in range(n):
    x = input()
    txt += x + '\n'
    t1 += x + ' '
    
txt = txt.strip('\n')
t1 = t1.lower()
i = 0
s = t1.find(t,i)
f = s+len(t)

while s!=-1:
    
    t1 = t1[:s]+'<found>'+t1[s:f]+'</found>'+t1[f:]
    txt = txt[:s]+'<found>'+txt[s:f]+'</found>'+txt[f:]
    
    i = s+len('<found>'+t1[s:f]+'</found>')
    s = t1.find(t,i)
    f = s+len(t)
    
print(txt)