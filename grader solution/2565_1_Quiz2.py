def letter_point(c):
    W  = {"AEILNORSTU" : 1 , "DG":2,"BCMP":3,
          "FHVWY":4,"K":5,"JX":8,"QZ":10}
    for k in W:
        if c in k:
            return W[k]
        
def word_point(w):
    sum = 0
    for i in range(0,len(w)):
        sum = sum + letter_point(w[i])
    return sum

t = input().split()
txt = []
for e in t:
    v = word_point(e)
    txt.append([-v,e,str(v)])
txt.sort()
for d in txt:
    out = d[1:]
    print(" ".join(out))

    