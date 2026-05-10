sn = "XRYGWBPK"
score_ = "1234567"
sc1 = []
sc2 = []
check = True
while check == True :
    score = 0
    t = input().strip()
    if t[-1] == "K" and len(t) ==2:
        check = False #Stop in next frame
    
    if t[0] == "1": # Player 1
        if t[1] == "R": # Red Ball
            score += 1
            score += int(sn.find(t[2]))
        else: # Not Red Ball
            score += int(sn.find(t[1]))
        sc1.append(score)
    
    else: # Player 2
        if t[1] == "R": # Red Ball
            score += 1
            score += int(sn.find(t[2]))
        else: # Not Red Ball
            score += int(sn.find(t[1]))
        sc2.append(score)
        
s1 = sum(sc1)
s2 = sum(sc2)
if s1 == s2:
    print(s1,s2)
    print("Tie")
elif s1 > s2:
    print(s1,s2)
    print("Player 1 wins")
else:
    print(s1,s2)
    print("Player 2 wins")