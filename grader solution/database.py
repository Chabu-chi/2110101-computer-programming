p1 = input()
p2 = input()
p3 = input()

course = {}
f1 = open( p1 , 'r')
for l1 in f1:
    x = l1.strip().split(',')
    course[x[0]] = x[1]
f1.close()

teacher = {}
f2 = open( p2 , 'r')
for l2 in f2:
    x = l2.strip().split(',')
    teacher[x[0]] = x[1]
f2.close()

f3 = open(p3 , 'r')
for l3 in f3:
    x = l3.strip().split(',')
    if x[0] not in course  or x[1] not in teacher:
        print('record error')
    else:
        print(course[x[0]]+','+teacher[x[1]])