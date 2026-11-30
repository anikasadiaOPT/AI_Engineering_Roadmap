# marks = [72, 45, 88, 91, 60, 33, 78],marks = [72, 45, 88, 91, 60, 33, 78]. 
# Print the highest, lowest, average, 
# the sorted list, the marks above average 
# and how many students failed (below 40).

marks = [72, 45, 88, 91, 60, 33, 78]
highest = max(marks)
lowest = min(marks)
average = round(sum(marks) / len(marks), 2)
sorted = marks.sort()
fail = 0
passed = 0
for i in range(len(marks)):
    if marks[i] < 40:
        fail += 1
    elif marks[i] >= 40:
        passed += 1

print("Highest mark:", highest)
print("Lowest mark:", lowest)
print("Average mark:", average)
print("Number of students who failed:", fail)
print("Number of students who passed:", passed)

