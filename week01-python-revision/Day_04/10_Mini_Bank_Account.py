class Bank_Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid")
            return 
        
        self.balance += amount
        self.history.append(f"Deposited: {amount}")
        print(f"Deposited: {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Cannot withdraw a negative amount.")
            return False    
        if amount > self.balance:
            print("Insufficient funds or invalid amount.")
            return False
        else:
            self.balance -= amount
            self.history.append(f"Withdrew: {amount}")
            print(f"Withdrew: {amount}. New balance: {self.balance}")
            return True
    def __str__(self):
        return f"Bank Account of {self.owner} with balance: {self.balance}"

class Bank:
    def __init__(self):
        self.accounts = {}
    def open_account(self, name, amount):
        if name in self.accounts:
            print(f"Account already exists.")
        else:
            self.accounts[name] = Bank_Account(name, amount)
            print(f"Account opened for {name} with initial balance: {amount}")


    def get(self, name):
        return self.accounts.get(name, None)
    
    def transfer(self, from_name, to_name, amount):
        sender = self.accounts.get(from_name)
        receiver = self.accounts.get(to_name)
        if sender is None:
            return
        if receiver is None:
            return
        if amount<=0:
            return
        if sender.withdraw(amount):          # take money out first
            receiver.deposit(amount)         # put it in only if that worked
            print(f"Transferred {amount} from {from_name} to {to_name}.")

    def get_number(prompt):
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Please enter a number.")

    def main():
        bank = Bank()
        while True:
            choice = input("Choose an option between 1 ,2, 3: ")
            if choice == "1":
                name = input("Enter account name: ")
                amount = Bank.get_number("Enter initial deposit amount: ")
                bank.open_account(name, amount)
            elif choice == "2":
                from_name = input("Enter sender's account name: ")
                to_name = input("Enter receiver's account name: ")
                amount = Bank.get_number("Enter transfer amount: ")
                bank.transfer(from_name, to_name, amount)
            elif choice == "3":
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    Bank.main()   
            