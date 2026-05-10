s = "AAabaAA"
a = "Aa"
b = "Aaa"
t = s
end = (t.lower()).find(a.lower())
t = t[ :end]+ b + t[end+len(a):]
while a.lower() in t[end+len(b):].lower():
    end = end+len(b)+(t[end+len(b):].lower()).find(a.lower())
    t = t[ :end]+ b + t[end+len(a):]


