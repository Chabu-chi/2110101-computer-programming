def knows(R,x,y):
    if y in R[x]:
        return True
    return False

def is_celeb(R,x):
    for k in R:
        if x not in R[k] and R[k] != set() :
            return False
        if k == x:
            if  R[k] != {x} and R[k] != set() :
                return False 
    return True
            
def find_celeb(R):
    for k in R:
        if is_celeb(R,k):
            return k
    return None
    
def read_relations() :
    R = dict()
    while True:
        d = input().split()
        if len(d) == 1 : break
        if d[0] in R:
            R[d[0]].add(d[1])
            if d[1] not in R:
                R[d[1]] = {d[1]}
        else:
            R[d[0]] = {d[1]}
            if d[1] not in R:
                R[d[1]] = {d[1]}
    return R


def main():
    R = read_relations()
    c = find_celeb(R)
    if c == None :
        print('Not Found')
    else:
        print(c)
exec(input().strip())
        
