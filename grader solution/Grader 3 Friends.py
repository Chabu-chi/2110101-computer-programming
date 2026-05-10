def read_friends():
    dat = []
    N = int(input())
    for i in range(N):
        dat.append(tuple(input().strip().split()))
    return dat
def count_friends(data, names):
    r_data = set(data)
    friend = {}
    for e in r_data:
        n1 = e[0]
        n2 = e[1]
        if n1 not in friend:
            friend[n1] = [n2]
        else:
            friend[n1].append(n2)
        if n2 not in friend:
            friend[n2] = [n1]
        else:
            friend[n2].append(n1)
    
    out = []
    for n in names:
        if n in friend:
            out.append((n,len(set(friend[n]))))
        else:
            out.append((n,0))
    return sorted(out)
exec(input().strip())