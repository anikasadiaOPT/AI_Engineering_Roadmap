import json
FILE = "students.json"

def load_students(): 
    try:
        with open(FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"Error: The file '{FILE}' is not a valid JSON file.")
        return []
def save_students(students): 
    with open(FILE, 'w') as f:
        json.dump(students, f, indent=2)
    
save_students([{"name": "Test", "marks": [1, 2]}])
print(load_students())   
def add_student(students): 
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    if any(student['name'].lower() == name.lower() for student in students):
        print(f"Student '{name}' already exists.")
        return
    marks = []
    while True:
        mark_input = input("Enter mark (or 'done' to finish): ").strip()
        if mark_input.lower() == 'done':
            break
        try:
            mark = float(mark_input)
            if 0 <= mark <= 100:
                marks.append(mark)
            else:
                print("Mark must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")
        if marks:
            students.append({"name": name, "marks": marks})
        save_students(students)
        break
def show_averages(students): 
    if not students:
        print("No students available.")
        return
    for student in students:
        average = sum(student['marks']) / len(student['marks']) if student['marks'] else 0
        print(f"{student['name']}: Average = {average:.2f}")
def show_topper(students): 
    if not students:
        print("No students available.")
        return
    topper = max(students, key = lambda s: sum(s['marks'])/len(s['marks']) if s['marks'] else 0)
    print(f"Topper: {topper['name']} with average = {sum(topper['marks'])/len(topper['marks']):.2f}")
def main(): 
    students = load_students()
    while True:
        print("\n1. Add student")
        print("2. Show averages")
        print("3. Show topper")
        print("4. Exit")
        choice = input("Choose: ").strip()
        students = load_students()
        if choice == '1':
            add_student(students)
        elif choice == '2':
            show_averages(students)
        elif choice == '3':
            show_topper(students)
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()