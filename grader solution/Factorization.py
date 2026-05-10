def factor(N):
    ans = []
    t = N
    for k in range(2,N+1):
        i = 0
        if t>=k:
            if t%k==0:
                while t%k == 0:
                    t = t//k
                    i +=1
                ans.append([k,i])
        else:
            break
    return ans
exec(input().strip())