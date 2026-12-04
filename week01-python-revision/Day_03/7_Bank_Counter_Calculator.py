def add(a,b):
    try:
        a = float(a)
        b = float(b)
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return None
    return a + b

def substract(a,b):
    try:
        a = float(a)
        b = float(b)
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return None
    return a - b

def multiply(a,b):
    try:
        a = float(a)
        b = float(b)
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return None
    return a * b

def divide(a,b):
    try:
        a = float(a)
        b = float(b)
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return None
    if b == 0:
        print("Cannot divide by zero.")
        return None
    return a / b
def power(a,b):
    try:
        a = float(a)
        b = float(b)
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return None
    return a ** b

def get_number(prompt):
    while True:
        num = input(prompt)
        try:
            return float(num)
        except ValueError:
            print("Invalid input. Please enter a number.")

def show_menu():
    print("\nSelect operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter choice (1-6): ")
        if choice == '6':
            print("Exiting the calculator. Goodbye!")
            break
        if choice not in ['1','2','3','4','5']:
            print("Invalid choice. Please select a valid operation.")
            continue
        else:
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            if choice == '1':
                result = add(num1, num2)
                operation = "Addition"
            elif choice == '2':
                result = substract(num1, num2)
                operation = "Subtraction"
            elif choice == '3':
                result = multiply(num1, num2)
                operation = "Multiplication"
            elif choice == '4':
                result = divide(num1, num2)
                operation = "Division"
            elif choice == '5':
                result = power(num1, num2)
                operation = "Power"

            if result is not None:
                print(f"{operation} result: {result}")


if __name__ == "__main__":
    main()