import numpy as np
def read_data():
    dat = []
    R = int(input())
    for r in range(R):
        dat.append([int(e) for e in input().strip().split()])
    return dat
def count_peak(data):
    count = 0
    for r in range(1,len(data)-1):
        for c in range(1,len(data)-1):
            x = data[r][c]
            if x > data[r-1][c] and x > data[r+1][c] and x > data[r][c-1] and x > data[r][c+1]:
                count +=1 
    return count
exec(input().strip())