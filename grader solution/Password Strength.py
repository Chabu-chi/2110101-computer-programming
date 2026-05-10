def no_lowercase(t): 
    for e in t:
        if "a"<=e<="z":
            return False
    return True

def no_uppercase(t):
    for e in t:
        if "A"<=e<="Z":
            return False
    return True

def no_number(t):
    for e in t:
        if "1"<=e<="9":
            return False
    return True

def no_symbol(t):
    for e in t:
        if not ("1"<=e<="9" or "A"<=e<="Z" or "a"<=e<="z"):
            return False
    return True
            
def character_repetition(t):
    for i in range(0,len(t)-3):
        if t[i:i+4].lower() == 4*t[i].lower():
            return True
    return False

def number_sequence(t):
    for i in range(0,len(t)-3):
        if t[i:i+4] in "01234567890":
            return True
        elif t[i:i+4] in "09876543210":
            return True
    return False
        
                
def letter_sequence(t):
    for i in range(0,len(t)-3):
        txt = "abcdefghijklmnopqrstuvwxyz"
        if t[i:i+4].lower() in txt :
            return True
        elif t[i:i+4].lower() in txt[::-1]:
            return True
    return False

def keyboard_pattern(t):
    l1 = "!@#$%^&*()_+"
    l2 = "qwertyuiop"
    l3 = "asdfghjkl"
    l4 = "zxcvbnm"
    
    for i in range(0,len(t)-3):
        if t[i:i+4].lower() in l1 or t[i:i+4].lower() in l2 or t[i:i+4].lower() in l3 or t[i:i+4].lower() in l4:
            return True
        elif t[i:i+4].lower() in l1[::-1] or t[i:i+4].lower() in l2[::-1] or t[i:i+4].lower() in l3[::-1] or t[i:i+4].lower() in l4[::-1]:
            return True
    return False
        
#-----------------------------
    
passw = input().strip()
errors = []
if len(passw) < 8:
    errors.append("Less than 8 characters")
if no_lowercase(passw):
    errors.append("No lowercase letters")
if no_uppercase(passw):
    errors.append("No uppercase letters")
if no_number(passw):
    errors.append("No numbers")
if no_symbol(passw):
    errors.append("No symbols")
if character_repetition(passw):
    errors.append("Character repetition")
if number_sequence(passw):
    errors.append("Number sequence")
if letter_sequence(passw):
    errors.append("Letter sequence")
if keyboard_pattern(passw):
    errors.append("Keyboard pattern")
if len(errors) == 0:
    print("OK")
else:
    for v in errors:
        print(v)