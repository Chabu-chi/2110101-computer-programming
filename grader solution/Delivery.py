def invalid_y(y):
    if y < 2558 :
        return True
    return False
def invalid_m(m):
    if 1<=m<=12:
        return False
    return True
def invalid_d(d,m,y):
    m_list = [0,31,28,31,30,31,30,31,31,30,31,30,31]
    if y%400 ==0 or (y%4==0 and y%100!=0):
        m_list[2] = 29
    if 1<=d<=m_list[m]:
        return False
    return True
def invalid_t(t):
    tp = ["E","Q","N","F"]
    if t in tp:
        return False
    return True
out = []
txt = input()
while txt != "END":
    n,t,d,m,y = txt.split()
    y = int(y)
    cy = y-543
    m = int(m)
    d = int(d)
    
    if invalid_y(y):
        print("Error:"+" "+txt+" "+"--> Invalid year")
    elif invalid_m(m):
        print("Error:"+" "+txt+" "+"--> Invalid month")
    elif invalid_d(d,m,cy):
        print("Error:"+" "+txt+" "+"--> Invalid date")
    elif invalid_t(t):
        print("Error:"+" "+txt+" "+"--> Invalid delivery type")
    else:
        if t =='E':
            de_d = 1
        elif t=='Q':
            de_d = 3
        elif t =='N':
            de_d = 7
        elif t == 'F':
            de_d = 14
            
        m_list = [0,31,28,31,30,31,30,31,31,30,31,30,31]
        if cy%400 ==0 or (cy%4==0 and cy%100!=0):
            m_list[2] = 29
            
        deli_d = d+de_d
        
        if deli_d > m_list[m]:
            deli_d -= m_list[m]
            m +=1
        if m>12:
            m -=12
            y +=1
        
        result = [y,m,deli_d,n]
        out.append(result)
    txt = input()
    
out.sort()
for e in out:
    print(e[3]+": delivered on "+str(e[2])+"/"+str(e[1])+"/"+str(e[0]))