p1 = input()
p2 = input()
p3 = input()

t1 =''
t2 = ''

f1 = open(p1,'r')
for l1 in f1:
    t1 += l1
f1.close()

f2 = open(p2,'r')
for l2 in f2:
    t2 += l2
f2.close()

f3 = open(p3,'r')

for l3 in f3:
    l3 = l3.strip('\n')
    l3 = l3.split(',')
    x = t1.find(l3[0])
    x1 = t1.find('\n',x+1)
    y = t2.find(l3[1])
    y1 = t2.find('\n',y+1)
    num = t1[x+2:x1]
    prof = t2[y+2:y1]
    if x == -1 or y == -1:
        print('record error')
    else:
        print(num+','+prof)
        

f3.close()