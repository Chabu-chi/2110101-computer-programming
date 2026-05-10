def f1(a,b,c):
  e = [a,b,c]
  f = []
  for k in e:
    if k>0:
      f.append(k)
  return int(min(f))
  
def f2(a,b,c):
  e = [a,b,c]
  f = []
  for k in e:
    if k<0:
      f.append(k)
  return int(max(f))

def f3(a,b,c):
  sum = a+b+c
  sum = abs(sum)
  num = str(sum)
  return int(num[0])

def f4(a,b,c):
  sum = a+b+c
  sum = abs(sum)
  num = str(sum)
  return int(num[-1])

def main():
  s1,s2,a,b,c = [int(e) for e in input().split()]
  if s1 ==0 and s2 ==0 :
    print(f1(a,b,c))
  elif s1 ==0 and s2 ==1:
    print(f2(a,b,c))
  elif s1 ==0 and s2 ==0:
    print(f3(a,b,c))
  elif s1 == 1 and s2 ==1:
    print(f4(a,b,c))
  else:
    print("Error")
    
exec(input().strip())