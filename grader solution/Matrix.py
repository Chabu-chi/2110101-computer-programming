def read_matrix():
    m = []
    nrows = int(input())
    for k in range(nrows):
        x = input().split()
        r = []
        for e in x:
            r.append( float(e) )
        m.append(r)
    return m

def mult_c(c, A):
    c = float(c)
    for e in A:
        for j in range(0,len(e)):
            e[j] = c*e[j]
    return A

def mult(A, B):
    C = []
    
    for i in range(0,len(A)): #row of A 1st Dimension
        r  =[]
        for j in range(0,len(B[0])): # column of B 2nd Dimension
            sum1 = 0
            
            for k in range(0,len(A[0])): #column of A + #row of B
                sum1 += A[i][k]*B[k][j]
                
            r.append(sum1)
        C.append(r)
        
    return C
exec(input().strip())