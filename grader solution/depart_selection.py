n = int(input())
dept = {}
for _ in range(n):
    x = input().split()
    dept[x[0]] = int(x[1])
      
m = int(input())
stu = {}
for _ in range(m):
    x = input().split()
    x[1] = float(x[1])
    stu[(x[1],x[0])] = x[2:]

select = []
for e in sorted(stu)[::-1]:
    d = stu[e]
    for dep in d:
        if dept[dep] > 0:
            select.append([e[1],dep])
            dept[dep] -=1
            break
        
for name in sorted(select):
    print(' '.join(name))