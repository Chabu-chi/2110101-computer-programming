import numpy as np
def read_data():
    
    w = [float(e) for e in input().split()]
    weight = np.array(w)
    n = int(input())
    data = np.ndarray((n, 4), int)
    for i in range(n):
        data[i] = [int(e) for e in input().split()]
    return weight, data

def report_lower_than_mean(w, d):
    total = np.dot(d[:,1:],w)
    mean = np.mean(total)
    lower = d[:,0][total<mean]
    if len(lower) ==0:
        print('None')
    else:
        print(', '.join(np.array(lower, dtype = str)))
exec(input().strip())