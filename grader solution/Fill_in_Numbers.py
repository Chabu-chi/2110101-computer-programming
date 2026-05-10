def pattern1(nrows, ncols):
    m =1
    out = []
    for i in range(nrows):
        r = []
        for j in range(ncols):
            r.append(m)
            m +=1
        out.append(r)
    return out
            
def pattern2(nrows, ncols):
    out = []
    for i in range(nrows):
        r = []
        m = i+1
        for j in range(ncols):
            r.append(m)
            m += nrows
        out.append(r)
    return out

def pattern3( N ):
    out = []
    m =1
    for i in range(N):
        r = []
        for k in range(i):
            r.append(0)
        for j in range(N):
            r.append(m)
            if len(r) == N:
                m +=1
                break
            m +=1
        out.append(r)
    return out

def pattern4( N ):
    out = []
    k = 1
    for i in range(N):
        r = []
        m = k
        for j in range(N):
            if j<i:
                r.append(0)
            else:
                r.append(m)
                m += 2+j
        k += i+1
        out.append(r)
    return out

def pattern5( N ):
    out = []
    k = 1
    for i in range(N):
        r = []
        m = k
        d =0
        for j in range(N):
            if j<i:
                r.append(0)
            else:
                r.append(m)
                m += N-d
                d += 1
        k += +1
        out.append(r)
    return out

def pattern6( N ):
    c = pattern5(N)
    
    for i in range(N//2):
        for j in range(N-1)  :
            if j>i and (i+j)%2 ==1 and i+j !=N//2+N-3:
                c[i][j],c[-(j+1)][-(i+1)] = c[-(j+1)][-(i+1)],c[i][j]
    
                       
    return c
exec(input().strip())  