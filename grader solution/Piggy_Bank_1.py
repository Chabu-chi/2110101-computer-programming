class piggybank:
    def __init__(self):
        self.c1 = int()
        self.c2 = int()
        self.c5 = int()
        self.c10 = int()
    
    def add1(self, n):
        self.c1 += n
    
    def add2(self, n):
        self.c2 += n
    
    def add5(self, n):
        self.c5 +=n

    def add10(self, n):
        self.c10 +=n
        
    def __int__(self):
        t = self.c1+2*self.c2+5*self.c5+10*self.c10
        return t
    
    def __lt__(self, rhs):
        l = piggybank.__int__(self)
        r = piggybank.__int__(rhs)
        if l<r:
            return True
        return False
    
    def __str__(self):
        txt = '{1:'+str(self.c1)+', 2:'+str(self.c2)+', 5:'+str(self.c5)+', 10:'+str(self.c10)+'}'
        return txt
cmd1 = input().split(';')
cmd2 = input().split(';')
p1 = piggybank(); p2 = piggybank()
for c in cmd1: eval(c)
for c in cmd2: eval(c)