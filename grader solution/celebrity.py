def knows(R,x,y):
    return y in R[x] 
        

def is_celeb(R,x):
    if R[x] == set() or R[x] == {x}:
        for k in R:
            if x not in R[k] and k != x:
                return False
        return True
    return False 

def find_celeb(R):
    for p in R:
        if is_celeb(R,p):
            return p
    return None

def read_relations() :
    R = dict()
    name = set()
    while True:
        d = input().split()
        if len(d) == 1 : break
        name.add(d[1])
        if d[0] in R:
            R[d[0]].add(d[1])
        else:
            R[d[0]] = {d[1]}
    for e in name:
        if e not in R:
            R[e] = set()
    return R

def main():
    R = read_relations()
    c = find_celeb(R)
    if c == None :
        print('Not Found')
    else:
        print(c)
exec(input().strip()) # do not remove this line
    