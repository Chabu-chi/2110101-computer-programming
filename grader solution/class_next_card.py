class Card:
    def __init__(self, value, suit):
        self.v = value
        self.s = suit
        
    def __str__(self):
        return '('+str(self.v)+' '+str(self.s)+')'
    
    def next1(self):
        v = self.v
        s = self.s
        value = '345678910JQKA23'
        suit = ['club','diamond','heart','spade']
        if s == 'spade':
            v = value[value.find(v)+1]
            if v == '1':
                v = '10'
            elif v == '0':
                v = 'J'
            s = 'club'
        else:
            i = suit.index(s)+1
            s = suit[i]
        return Card(v,s)
    def next2(self):
        r = self.next1()
        self.v = r.v
        self.s = r.s
n = int(input())
cards = []
for i in range(n):
    value, suit = input().split()
    cards.append(Card(value, suit))
for i in range(n):
    print(cards[i].next1())
print("----------")
for i in range(n):
    print(cards[i])
print("----------")
for i in range(n):
    cards[i].next2()
    cards[i].next2()
    print(cards[i])