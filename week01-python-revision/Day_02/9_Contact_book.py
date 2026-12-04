# Store contacts as {"Rahim": {"phone": "017...", "email": "..."}}.
#  Build a menu loop with add, search, update, delete, list all and exit. 
# Searching for a missing name must not crash.

contacts = {}

def add_contact():
    name = input("Enter name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return
    if name in contacts:
        print(f"Contact '{name}' already exists.")
        return
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    print(f"Contact '{name}' added successfully.")

def serach_contact():
    name = input("Enter name to search: ").strip()
    info = contacts.get(name)
    if info is None:
        print("Contact not found.")
    else:
        print(f"Name: {name}, Phone: {info['phone']} , Email: {info['email']} ")

def update_contact():
    name = input("Name to update: ").strip()
    if name not in contacts:
        print("Contact not found.")
        return
    phone = input("New phone (Enter to keep old):").strip()
    email = input("New email (Enter to keep old):").strip()
    if phone != "":
        contacts[name]["phone"] = phone
    if email != "":
        contacts[name]["email"] = email
    print(f"{name} updated.")

def delete_contact():
    name = input("Enter name to delete:").strip()
    if name in contacts:
        del contacts[name]
        print(f"{name} deleted")
    else:
        print(f"{name} not found.")

def list_contacts():
    if not contacts:
        print("No contacts yet.")
        return
    for name, info in contacts.item():
        print(f"{name} | Phone: {info['phone']} | Email: {info['email']}")


def main():
    while True:
        print("\n1. Add  2. Search  3. Update  4. Delete  5. List all  6. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            serach_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            list_contacts()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
    

if __name__ == "__main__":
    main()
