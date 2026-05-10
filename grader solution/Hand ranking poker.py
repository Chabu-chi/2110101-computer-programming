n = int(input())
i = 0
c = ['C','H','D','S']
c_l = ["A","2",'3','4','5','6','7','8','9','X','J','Q','K','A']
str_list =[]
str_list.append(c_l[4::-1])
for k in range(1,len(c_l)-4):
    str_list.append(c_l[k+4:k-1:-1])

while i<n:
    check_flush = {'C' : 0, 'H' : 0, 'D':0 , 'S': 0 }
    check1 = False
    check2 = False
    check_str = []
    txt = input()[1:-1].split("|")
    for e in txt:
        check_flush[e[1]] +=1
        check_str.append(e[0])
    if check_str in str_list:
        check1 = True
    if 5 in list(check_flush.values()):
        check2 = True
    if check1 ==True and check2 == True and check_str == str_list[-1]:
        print("Royal Straight Flush")
    elif check1 ==True and check2 == True :
        print("Straight Flush")
    elif check1 == True :
        print("Straight")
    elif check2 == True :
        print("Flush")
    else:
        print("None")
    i +=1