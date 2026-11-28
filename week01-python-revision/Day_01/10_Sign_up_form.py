#A website needs a password checker. 
# Write check_password(pw) that returns
#  Weak, Medium or Strong. 
# Give 1 point each for length 8 or more, 
# a digit, an uppercase letter and a special character 
# (!@#$%). 0-1 points is Weak, 2-3 is Medium, 4 is Strong.

#"abc" -> Weak | "hello123" -> Medium | "Hello@2026" -> Strong

def check_password(pw):
    point = 0
    if(len(pw)>=8):
        point += 1
    if(any(chr.isdigit() for chr in pw)):
        point += 1
    if(any(chr.isupper() for chr in pw)):
        point += 1
    if(any(chr in "!@#$%" for chr in pw)):
        point += 1
    if(point<=1):
        return "Weak"
    elif(point<=3):
        return "Medium"
    elif(point==4):
        return "Strong"

password = input("Enter your password: ")
pwd = check_password(password)
print(f"Your password strength is: {pwd}")