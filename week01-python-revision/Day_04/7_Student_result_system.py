class Student:
    def __init__(self,name,marks=[]):
        self.name = name
        self.marks = marks
    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)
    
    def grade(self):
        self.avg = self.average()
        if self.avg >= 80 and self.avg <= 100:
            return "A+"
        elif self.avg >= 70 and self.avg < 80:
            return "A"
        elif self.avg >= 60 and self.avg < 70:
            return "B"
        elif self.avg >= 50 and self.avg < 60:
            return "C"
        elif self.avg >= 40 and self.avg < 50:
            return "D"
        else:
            return "F"
    def has_passed(self):
        return bool(self.marks) and all(m >= 40 for m in self.marks)

students = [
    Student("Alice", [85, 90, 78]),
    Student("Bob", [55, 60, 65]),
    Student("Charlie", [35, 40, 45]),
    Student("David", [90, 95, 92])
]

for s in students:
    print(f"{s.name} - Average: {s.average():.2f}, Grade: {s.grade()}, Passed: {s.has_passed()}")

topper = max(students, key=lambda s: s.average())
print(f"Topper: {topper.name} with {topper.average():.2f}")