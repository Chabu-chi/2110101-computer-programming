t = input()
f = open(t , "r")
code = f.readline()
pattern = f.readline()
if code == "T2M\n":
    fn = f.readline()
    while len(fn)!= 0:
        out =''
        for e in fn:
            j = pattern.find('['+e+']')
            j+=3
            k = pattern.find("[",j)
            if j == 2:
                if e != '\n':
                    out = "Invalid : "+fn
                break
            else:
                out += pattern[j:k]+' '
        print(out.strip())
        fn = f.readline()
        
elif code == "M2T\n":
    fn = f.readline()
    while len(fn)!= 0:
        out =''
        j = 0
        k = fn.find(" ",j)
        while k != len(fn) and k!= len(fn)-1 :
            k = fn.find(" ",j)
            if k == -1 and fn[-1] == "\n":
                k = len(fn)-1
            elif k == -1:
                k = len(fn)
            i = pattern.find("]"+fn[j:k]+'[')
            if i == -1:
                if fn[j:k] != '\n':
                    out = "Invalid : "+fn
                break
            else:
                out += pattern[i-1]
            j = k+1
        print(out.strip())
        fn = f.readline()
else:
    print("Invalid code")
    
f.close()