t = input().strip()
car = {}
while t != 'q':
    x = t.split(',')
    if x[1].strip() in car:
        car[x[1].strip()].append(x[0].strip())
    else:
        car[x[1].strip()] = [x[0].strip()]
    t = input().strip()
for k,v in car.items():
    print(k+': '+', '.join(v))
    