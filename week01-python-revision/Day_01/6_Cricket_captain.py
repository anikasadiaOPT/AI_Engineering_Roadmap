# three players scored a, b and c. Write max_of_three to return the top score without max()
def max_of_three(a,b,c):
    if a >= b and a >= c:
        return a
    elif b>= a and b>=c:
        return b
    else:
        return c

max = max_of_three(10, 20, 15)
print(f"The top score is: {max}")
