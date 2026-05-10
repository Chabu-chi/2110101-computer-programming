def gcd(a,b):
    while b != 0:
        a,b = b, a%b
    return a

def is_coprime(a, b, c):
    m = gcd(a,b)
    n = gcd(a,c)
    if gcd(m,n) == 1:
        return True
    return False

def primitive_Pythagorean_triples(max_len):
    m =2
    n =1
    triple = []
    while m**2+1<= max_len:
        while m>n :
            a = m**2-n**2
            b = 2*m*n
            c = m**2+n**2
            if is_coprime(a, b, c) and (c<=max_len):
                k = [a,b,c]
                k.sort()
                k.insert(0,c)
                triple.append(k)
            n+=1
        m+=1
        n=1
    triple.sort()
    for e in triple:
        e.pop(0)
    return triple
exec(input().strip())