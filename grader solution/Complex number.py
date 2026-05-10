class Complex:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        
    def __str__(self):
        i = self.a
        j = self.b
        if i != 0 and j != 0:
            if j == 1:
                return str(i)+'+'+'i'
            elif j == -1:
                return str(i)+'-'+'i'
            else:
                if j>0:
                    return str(i)+'+'+str(j)+'i'
                else:
                    return str(i)+str(j)+'i'
        elif i == 0 and j != 0:
            if j == 1:
                return 'i'
            elif j == -1:
                return '-'+'i'
            else:
                return str(j)+'i'
            
        elif  j == 0 :
            return str(i)
        
        

    def __add__(self,rhs):
        i = self.a+rhs.a
        j = self.b+rhs.b
        return Complex(i,j)
    
    def __mul__(self,rhs):
        i = (self.a * rhs.a) - (self.b * rhs.b)
        j = self.b * rhs.a
        j += self.a* rhs.b
        return Complex(i,j)
    
    def __truediv__(self,rhs):
        f = rhs.a**2 + rhs.b**2
        q1 = self.a*rhs.a + self.b*rhs.b
        q2 = -1*self.a*rhs.b + self.b*rhs.a
        i = q1/f
        j = q2/f
        return Complex(i,j)
t, a, b, c, d = [int(x) for x in input().split()]
c1 = Complex(a,b)
c2 = Complex(c,d)
if t == 1 : print(c1)
elif t == 2 : print(c2)
elif t == 3 : print(c1+c2)
elif t == 4 : print(c1*c2)
else : print(c1/c2)