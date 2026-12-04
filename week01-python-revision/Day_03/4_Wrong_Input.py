# ask for a number and type "abc" on purpose. Catch the ValueError and print a friendly message.

try:
    num = int(input("Please enter a number: "))
except ValueError:
    print("That's not a valid number. Please try again.")   