import numpy as np

def closest_point_indexes(points, p):
    d = (points - p)**2
    x = np.sum(d,axis=1)
    mx = np.min(x)
    out = x==mx
    return np.arange(len(d))[out]

a = np.array([[9,9],[1,2]])
b = np.array([1,1])
m = closest_point_indexes(a,b)