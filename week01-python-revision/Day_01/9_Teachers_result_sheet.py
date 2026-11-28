# You are building a tool for a teacher. 
# Take marks for 5 subjects. 
# If a mark is below 0 or above 100, 
# keep asking until it is valid. 
# Print each grade (A+ at 80 or above, A at 70-79, 
# B at 60-69, C at 50-59, F below 50), 
# the total and the average. Print FAIL
#  if any subject is below 40, otherwise PASS.

total =0
avg = 0
marks = []
while(len(marks)<5):
    mark = float(input(f"Enter marks for student{len(marks)+1}:"))
    if(mark>=0 or mark<=100):
        marks.append(mark)
        if(mark>=80 and mark<=100): 
            print("Grade: A+; PASS")
        elif(mark>=70 and mark<80):
            print("Grade: A; PASS")
        elif(mark>=60 and mark<70):
            print("Grade: B; PASS")
        elif(mark<=50 and mark>0):
            print("Fail")
        else:
            print("Invalid")

for i in marks:
    total += i
avg = total / len(marks)
print(f"Total: {total}, Average: {avg}")

