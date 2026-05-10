def get_repeat_count(data,pattern):
    c_list =[]
    i= 0
    while i<len(data):
        count = 0
        ch = data[i:i+int(2*len(pattern))]
        if ch == 2*pattern :
            count = 2
            k = 2
            while True :
                if data[i+(k)*len(pattern):i+(k+1)*len(pattern)]== pattern:
                    count +=1
                    k+=1
                else :
                    i = i+(k+1)*len(pattern)-1
                    break
        i+=1
        c_list.append(count)
    return sum(c_list)

p = input()
n = int(input())
for _ in range(n):
    s = get_repeat_count(input(),p)
    print(s)