import numpy as np
def peak_indexes(x):
    dx1 = x[1:-1] - x[:-2] # x - l
    dx2 = x[1:-1] - x[2:] # x - r
    y1 = dx1>0
    y2 = dx2>0
    ans = y1&y2
    out = np.arange(1,len(x)-1)[ans]
    return out

def main():
    d = np.array([float(e) for e in input().split()])
    pos = peak_indexes(np.array(d))
    if len(pos) > 0:
        print(", ".join([str(e) for e in pos]))
    else:
        print("No peaks")
        
exec(input().strip())
