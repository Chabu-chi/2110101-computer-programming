p1 = 'col.py'
p2 = 'ly.py'

f = open(p1,'r')
colour = []
for l in f:
    x = (l.strip('\n')).split()
    for e in x:
        colour.append(e.lower())
f.close()

f = open(p2,'r')
out = ''

for l in f:
    out += l

for e in colour:
    i = 0
    s = (out.lower()).find(e,i)
    while True:
        if s!= -1:
            f = s+len(e)
            out = out[:s]+'<'+str(e)+'>'+out[s:f]+'</>'+out[f:]
            i = s+len('<'+str(e)+'>'+out[s:f]+'</>')+1
            s = (out.lower()).find(e,i) 
        else:
            break 
print(out)