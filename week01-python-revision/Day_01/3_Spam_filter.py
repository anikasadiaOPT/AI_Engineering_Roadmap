#count the vowels in a message. "Welcome to Dhaka" gives 6.

vowels = "aeiouAEIOU"
message = input("Enter a message: ")
for char in message:
    if char in vowels:
        print(char)