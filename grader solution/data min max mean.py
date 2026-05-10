data, y = input().split()

y = y[-2:]
fn  = open(data, "r" )
score = []

for line in fn:
    stid, s = line.split()
    if stid[:2] == y:
        score.append(float(s))
if len(score)==0:
    print("No data")
else:
    mean = sum(score)/len(score)
    score.sort()
    out = [str(min(score)),str(max(score)),str(mean)]
    print(" ".join(out))
fn.close()
