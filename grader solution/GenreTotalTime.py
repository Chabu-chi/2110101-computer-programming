n = int(input())
music = {}
for _ in range(n):
    x,y,g,t = input().split(',')
    g = g.strip()
    m,s = t.split(':')
    m = int(m)*60
    s = int(s)
    if g not in music:
        music[g] = m+s
    else:
        music[g] += m+s
out = []
for k,v in music.items():
    t = str(v//60)+':'+str(100+v%60)[-2:]
    out.append([-v,k,t])
out.sort()
if len(out) >= 3:
    for i in range(3):
        print(' --> '.join(out[i][1:]))
else:
    for i in range(len(out)):
        print(' --> '.join(out[i][1:]))
    