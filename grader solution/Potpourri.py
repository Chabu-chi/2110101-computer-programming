def convex_polygon_area(p):
    x_list= []
    y_list= []
    for i in range(len(p)):
        x = p[i][0]
        y = p[i][1]
        x_list.append(x)
        y_list.append(y)
    x_list.append(p[0][0])
    y_list.append(p[0][1])
    ans = 0
    for j in range(0,len(p)):
        ans += x_list[j]*y_list[j+1]-x_list[j+1]*y_list[j]
    ans = 1/2 * abs(ans)
    return ans

def is_heterogram(s):
    check =""
    for e in s:
        if e.lower() not in check:
            check += e.lower()
        elif "a"<=e.lower()<="z":
            return False
    return True
    
def replace_ignorecase(s, a, b):
    t = s
    end = (t.lower()).find(a.lower())
    t = t[ :end]+ b + t[end+len(a):]
    while a.lower() in t[end+len(b):].lower():
        end = end+len(b)+(t[end+len(b):].lower()).find(a.lower())
        t = t[ :end]+ b + t[end+len(a):]
    return t

def top3(votes):
    s = {}
    for k,m in votes.items():
        if m in list(s.keys()):
            s[m] += k
        else:      
            s[m] = k
    v_list = list(s.keys())
    v_list.sort()
    most_v = v_list[-3:]       
    ans = []
    a = ""

    for e in most_v[::-1]:
        p = list(s[e])
        p.sort()
        for j in p:
            a += j
    if len(a)<3 :
        for c in range(len(a)):
            ans.append(a[c])
    else:
        for c in range(3):
            ans.append(a[c])
    return ans

for k in range(2):
    exec(input().strip())