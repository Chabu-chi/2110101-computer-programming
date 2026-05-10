txt = input().strip()
sum1 = 0
i = 0
k = 0
while i < len(txt):
    if txt[i]=="+":
        sum1 += int(txt[k:i])
        k = i
    elif txt[i]=="-" and i!=0:
        sum1 += int(txt[k:i])
        k = i
    i +=1
sum1 += int(txt[k:])
print(sum1)