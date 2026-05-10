class roman :
    def __init__(self, r):
        self.r = r
        
    def __str__(self):
        return str(self.r)
        
    def __int__(self):
        A = 'IVXLCDM'
        v = [1,5,10,50,100,500,1000]
        total = []
        for i in range(len(self.r)-1):
            ri = self.r[i]
            r1 = self.r[i+1]
            L = v[A.find(ri)]
            R = v[A.find(r1)]
            if  L < R :
                total.append(-L)
            else:
                total.append(L)
        total.append(v[A.find(self.r[-1])])
        return sum(total)
    def __lt__(self, rhs):
        l = roman.__int__(self)
        r = roman.__int__(rhs)
        if l>r:
            return False
        return True
        
    def __add__(self, rhs):
        l = roman.__int__(self)
        r = roman.__int__(rhs)
        d = l+r
        txt = ''
        
        th = d//1000
        txt += th*'M'
            
        d %= 1000
        h = d//100
        if  h == 9:
            txt += 'CM'
        elif h>=5:
            txt += 'D'
            h -= 5
            txt += h*'C'
        elif h == 4:
            txt += 'CD'
        else:
            txt += h*'C'
        
        d %= 100
        t = d//10
        if t == 9 :
            txt += 'XC'
        elif t>=5:
            txt += 'L'
            t -= 5
            txt += t*'X'
        elif t == 4:
            txt += 'XL'
        else:
            txt += t*'X'
        
        d %= 10
        if d == 9:
            txt += 'IX'
        elif d>=5:
            txt += 'V'
            d -= 5
            txt += d*'I'
        elif d==4:
            txt += 'IV'
        else:
            txt += d*'I'
        
        return roman(txt)
t, r1, r2 = input().split()
a = roman(r1); b = roman(r2)
if t == '1' : print(a < b)
elif t == '2' : print(int(a),int(b))
elif t == '3' : print(str(a),str(b))
elif t == '4' : print(int(a + b))
else : print(str(a + b))        
            
            
        
