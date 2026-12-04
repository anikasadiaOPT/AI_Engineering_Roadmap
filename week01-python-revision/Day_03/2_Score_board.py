# write min_max(scores) that returns both the lowest and highest score. Unpack them into two variables.
def min_max(scores):
    return min(scores), max(scores)

scores = [85, 92, 78, 96, 88]
lowest, highest = min_max(scores)
print(f"Lowest score: {lowest}, Highest score: {highest}")