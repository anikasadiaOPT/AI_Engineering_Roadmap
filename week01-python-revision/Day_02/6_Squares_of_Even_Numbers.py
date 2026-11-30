# make a list of the squares of the even numbers from 1 to 20 using one line.

squares = [x**2 for x in range(1,21) if x % 2 ==0]
print("Squares of even numbers from 1 to 20:", squares)