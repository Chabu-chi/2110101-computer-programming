search = input().strip().lower()
n = int(input())

txt  = ''
t = ''
for _ in range(n):
    x = input()
    t += x+ ' '
    txt += x+'\n'
    

t = t.lower()
i = 0
s = t.find(search,i)
f = s + len(search)

while s != -1:
    t = t.lower()
    t = t[:s]+'<found>'+t[s:f]+'</found>'+t[f:]
    txt = txt[:s]+'<found>'+txt[s:f]+'</found>'+txt[f:] 
    i = len(t[:s]+'<found>'+t[s:f]+'</found>')
    s = t.find(search,i)
    f = s + len(search)
    
print(txt)