for i in range(1, 51):
    if (i % 3 == 0 and i % 5 == 0):
        print("FizzBuzz")
    elif (i % 3 == 0):
        print("Fizz")
    elif (i % 5 == 0):
        print("Buzz")
    else:
        print(i)

def check_password(pw):
    point = 0
    if(len(pw)>=8):
        point +=1
    if(any(i.isdigit() for i in pw)):
        point+=1
    if(any(i.isupper() for i in pw)):
        point+=1
    if(any(i in "!@#$%" for i in pw)):
        point += 1
    if(point<=1):
        return "Weak"
    elif(point<=3):
        return "Medium"
    elif(point==4):
        return "Strong"
    else:
        return "Invalid"

password = input("Enter your password: ")
check = check_password(password)
print(f"Your password strength is: {check}")
    