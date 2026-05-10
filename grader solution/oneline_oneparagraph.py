f = open('text2.txt','r')

txt = ''
print('-'*50)
for l in f:
    t = (l.strip('\n')).split('_')
    for e in t:
        f_txt = txt
        txt += e+'_'
        if len(txt.strip('_')) > 50 :
            print(f_txt.strip('_'))
            txt = e+'_'
        elif len(txt.strip('_')) == 50:
            print(txt.strip('_'))
            txt = ''

print(txt.strip('_'))