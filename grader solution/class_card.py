class Card:
    def __init__(self, value, suit):
        self.v = value
        self.s = suit
    def __str__(self):
        return '('+str(self.v)+' '+str(self.s)+')'
    
    def getScore(self):
        v = self.v
        if v == 'A':
            return 1
        elif v in 'JQK':
            return 10
        else:
            return int(v)


    def sum(self, other):
        v = Card.getScore(self)+ Card.getScore(other)
        return v%10

    def __lt__(self, rhs):
        val = '345678910JQKA2'
        suit = 'clubdiamondheartspade'
        v_s = val.find(self.v)
        v_r = val.find(rhs.v)
        s_s = suit.find(self.s)
        s_r = suit.find(rhs.s)
        
        if (v_s,s_s) >= (v_r,s_r) :
            return False
        
        return True
n = int(input())    
cards = []
for i in range(n):
    value, suit = input().split()
    cards.append(Card(value, suit))
for i in range(n):
    print(cards[i].getScore())
print("----------")
for i in range(n-1):
    print(Card.sum(cards[i], cards[i+1]))
print("----------")
cards.sort()
for i in range(n):
    print(cards[i])