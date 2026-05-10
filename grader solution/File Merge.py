
n1,n2 = input().split()
out1 = []

f1 = open(n1,"r")
f2 = open(n2,"r")
for l1 in f1:
    std ,s = l1.split()
    std_m = std[-2:]+std
    out1.append([std_m,std,s])
for l2 in f2:
    std ,s = l2.split()
    std_m = std[-2:]+std
    out1.append([std_m,std,s])
out1.sort()
for e in out1:
    out = e[1:]
    print(" ".join(out))