fname = input().strip()
k = int(input())
ruler = ''
for i in range(k//10) :
    ruler += '-'*9 + str(i+1) # เพิ่มรอบละ 9 ขีด ตามด้วยตัวเลข

if k%10 != 0 :
    ruler += '-'*( k%10 ) # เพิ่มที่เหลือ (ถ้ามี)
print(ruler)

f = open(fname , 'r')
t = ''
for l in f:
    t += l.strip('\n')+'.'
f.close()
out = ''
i = 0

while True:
    out = t[i:i+k]
    while out[0] == '.':
        i += 1
        out = t[i:i+k]
    if i+k >= len(t):
        print(t[i:].strip('.'))
        break
    
    if out[-1] == '.':
        print(out.strip('.'))
        i = i+len(out)
    
    elif t[i+k] != '.':
        while out[-1] != '.' :
            out = out[:-1]
            
        print(out.strip('.'))
        i = i+len(out)
    else:
        print(out.strip('.'))
        i = i+len(out)
            
            
        
            
