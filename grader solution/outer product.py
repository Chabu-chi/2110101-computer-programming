import numpy as np

def mult_table(nrows, ncols):
    row = np.arange(nrows)+1
    col = np.arange(ncols)+1
    return row.reshape(nrows,1)*col
    
exec(input().strip())