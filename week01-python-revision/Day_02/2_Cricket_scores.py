# find the second-highest score in a list without sorting.
scores = [85, 92, 78, 90, 88]
highest_score = max(scores)
scores.remove(highest_score)
second_highest = max(scores)

print("The second-highest score is:", second_highest)