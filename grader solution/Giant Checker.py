pos = input().strip()

row = ''
col = ''

if len(pos) <= 3 :
    row = pos[0]
    col = pos[1:].strip()
    
else:
    r = pos.find('row')
    sr = pos.find('=',r)
    c = pos.find('col')
    sc = pos.find('=',c)
    
    if r<c:
        row = pos[sr+1:c].strip()
        row = row.strip(',')
        col = pos[sc+1:]
    else:
        col = pos[sc+1:r].strip()
        col = col.strip(',')
        row = pos[sr+1:]
        
row = row.strip()
col = col.strip()

valid_row = True
valid_col = True

if not row.isalpha() or len(row) != 1:
    valid_row = False
if col.isnumeric()   :
    if not 1 <= int(col) <= 52:
        valid_col = False
else:
    valid_col = False
    
# output

if valid_col == False and valid_row == False:
    print('Invalid row and column')
elif valid_col == False:
    print('Invalid column')
elif valid_row == False:
    print('Invalid row')
else:
    r = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'.find(row)
    if r%2 == int(col)%2 :
        print('Black')
    else:
        print('White')
