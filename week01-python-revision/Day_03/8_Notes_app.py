import json
filename = "week01-python-revision/Day_03/notes.txt"

def load_notes():
    try:
        with open(filename, 'r') as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []
def save_notes(notes):
    with open(filename, 'w') as f:
        for note in notes:
            f.write(note + "\n")

def show_notes(notes):
    if not notes:
        print("No notes available.")
    else:
        for number, note in enumerate(notes, start = 1):
            print(f"{number}. {note}")

def main():
    notes = load_notes()
    while True:
        print("\n1. Add note")
        print("2. List notes")
        print("3. Delete note")
        print("4. Exit")
        choice = input("Choose: ").strip()

        if choice == '1':
            text = input("Enter your text: ").strip()
            if text:
                notes.append(text)
                save_notes(notes)
                print("Note Saved.")
        elif choice == '2':
            show_notes(notes)
        elif choice == '3':
            show_notes(notes)
            if notes:
                try:
                    index = int(input("Delete which number? ").strip())
                except ValueError:
                    print("Please enter a number.")
                    continue
                    if 1 <= index <= len(notes):
                        removed = notes.pop(index - 1)
                        save_notes(notes)
                        print(f"Removed note: {removed}")
                    else:
                        print("Invalid number.")
        elif choice == "4":
            print("Goodbye!")
            break
        else: 
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()