n = int(input())
coupon = {}
valid_coupon = {}
for _ in range(n):
    x = input().split()
    coupon[int(x[1])] = [x[0],3]

s = int(input())
m_s = s
use_coupon ={}

for k,v in coupon.items():
    if s>=k:
        valid_coupon[k] = v
        
for k in sorted(valid_coupon)[::-1]:
    if s>3*k:
        use_coupon[coupon[k][0]] = 3
        s = int(s- 3*k)
    else :
        u_n = s//k
        s = int(s- (k*u_n))
        if u_n != 0:
            use_coupon[coupon[k][0]] =  u_n
            
if use_coupon == {}:
    print('> '+str(m_s)+' '+str(m_s-s)+' '+str(s))
    print('No coupon')
else:
    print('> '+str(m_s)+' '+str(m_s-s)+' '+str(s))
    for e in sorted(use_coupon):
        if use_coupon[e] != 0:
            print(e,use_coupon[e])
    
  
       