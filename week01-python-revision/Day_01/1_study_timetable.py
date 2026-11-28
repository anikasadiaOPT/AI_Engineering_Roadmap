# Ask for a number and print its table from 1 to 10 (7 x 3 = 21).

timetable = input("Enter your study timetable: ")

for i in range(1,11):
    time = i * int(timetable)
    print(f"{timetable} * {i} = {time}")