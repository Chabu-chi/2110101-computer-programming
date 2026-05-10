import numpy as np

def sum_2_rows( M ):
    out = M[::2,:]+M[1::2]
    return out
def sum_left_right( M ):
    out = M[:,:len(M)//2]+M[:,len(M)//2:]
    return out
def sum_upper_lower( M ):
    out = M[:len(M)//2,:]+M[len(M)//2:,:]
    return out
def sum_4_quadrants( M ):
    q1 = M[:len(M)//2,:len(M)//2]
    q2 = M[len(M)//2:,:len(M)//2]
    q3 = M[:len(M)//2,len(M)//2:]
    q4 = M[len(M)//2:,len(M)//2:]
    sum1 = q1+q2+q3+q4
    return sum1
def sum_4_cells( M ):
    q1 = M[::2,::2]
    q2 = M[1::2,::2]
    q3 = M[::2, 1::2]
    q4 = M[1::2,1::2]
    ans = q1+q2+q3+q4
    return ans
def count_leap_years( years ):
    y = years - 543
    a = y%400 == 0
    b = y[~a]%4 == 0
    c = y[~a]%100 != 0
    b = b&c
    ans = sum(b)+sum(a)
    return ans

exec(input().strip())
    
