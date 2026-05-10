import numpy as np

def spiral_square(n): # n is a positive odd number
    m = [[0]*n for i in range(n)]
    r = (n)//2
    c = (n)//2
    k = 1
    m[r][c] = k
    k +=1
    for i in range(1,n):
        if i%2 == 0: #r+ c-
            for _ in range(i): #  Left
                c -=1
                m[r][c] = k
                k+=1
            for _ in range(i): # Down
                r +=1
                m[r][c] = k
                k+=1 
        else: #r- c+
            for _ in range(i): # Right
                c +=1
                m[r][c] = k
                k += 1
            for _ in range(i):# Up
                r -=1
                m[r][c] = k
                k +=1
    for c in range(1,n):
        m[-1][c] = k
        k+=1
    
    return m

def print_square(S):
    for i in range(len(S)):
        print(' '.join([(2*' '+str(e))[-3:] for e in S[i]]))
exec(input().strip())     
