t = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
list1 =[]
list2 =[]
list3 =[]
list4 =[]
d1 = {}
d2 = {}
d3 = {}
d4 = {}
for e in t[:len(t)//2]:
    list1.append(e)
    list3.append(e.lower())
    
for e in t[len(t)//2:]:
    list2.append(e)
    list4.append(e.lower())
    
for i in range(0,len(list1)):
    d1[list1[i]] = list2[i]
    d2[list2[i]] = list1[i]
    d3[list3[i]] = list4[i]
    d4[list4[i]] = list3[i]
txt = input()
while txt != "end":
    t_list = []
    for j in txt:
        if j in d1:
            t_list.append(d1[j])
        elif j in d2 :
            t_list.append(d2[j])
        elif j in d3 :
            t_list.append(d3[j])
        elif j in d4:
            t_list.append(d4[j])
        else:
            t_list.append(j)
    print("".join(t_list))
    txt = input()
     