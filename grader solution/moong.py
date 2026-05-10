told = float(input())
troom = float(input())
dt = float(input())
k1 = int(input())
k2 = int(input())
a = [0.05,0.02,0.01,0.015]
k11 = a[k1-1]
b = [1.5,1,0.8]
k22 = b[k2-1]
k = k11*k22
i = 1
tnew = told - k * (told - troom ) *dt
while abs(tnew - told) > 10**-3 :
    told = tnew
    tnew = told - k * (told * troom ) *dt
    i += 1
print(round(dt*i,2),round(tnew,3))
