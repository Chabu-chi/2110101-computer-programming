class piggybank:
    def __init__(self):
        self.coins = {}
        self.n = 0
        
    def add(self, v, n):
        if self.n + n > 100:
            return False
        else:
            self.n += n
            if v not in self.coins:
                self.coins[float(v)]= 0
            self.coins[float(v)] += n
            return True
    def __float__(self):
        total = 0.0
        for k,v in self.coins.items():
            total += k*v
        return float(total)
    
    def __str__(self):
        txt = '{'
        for k in sorted(self.coins):
            txt += str(k)+':'+str(self.coins[k])+', '
        
        txt = txt.strip(', ')+'}'
        return txt
cmd1 = input().split(';')
cmd2 = input().split(';')
p1 = piggybank(); p2 = piggybank()
for c in cmd1: eval(c)
for c in cmd2: eval(c)