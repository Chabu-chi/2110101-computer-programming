fname = input().strip()
k = int(input())
ruler = ''
for i in range(k//10) :
    ruler += '-'*9 + str(i+1) # เพิ่มรอบละ 9 ขีด ตามด้วยตัวเลข
if k%10 != 0 :
    ruler += '-'*( k%10 ) # เพิ่มที่เหลือ (ถ้ามี)
print(ruler)

f = open(fname,'r')


t = []
txt = ''
for l in f:
    x = l.strip('\n')
    for e in x.split('.'):
        if e.strip('.') != '':
            t.append(e.strip('.'))

    txt += x+'.'

out = ''
i = 0
for w in t:
    if len(w) > k:
        if len(out) != 0:
            print(out.strip('.'))
        out = ''
        i = i+len(w)+1
        print(w)
    else:
        s = txt.find(w,i)
        f = s+len(w)
        out += txt[i:f]
        if len(out.strip('.')) > k:
            print(f_out.strip('.'))
            out = txt[i:f]
        elif len(out.strip('.')) == k:
            print(out.strip('.'))
            out = ''
        f_out = out
        i = f

print(out.strip('.'))