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
        elif amount > self.balance:
            print("Insufficient funds or invalid amount.")
        else:
            self.balance -= amount
            self.history.append(f"Withdrew: {amount}")
            print(f"Withdrew: {amount}. New balance: {self.balance}")

    def __str__(self):
        return f"Bank Account of {self.owner} with balance: {self.balance}"


bank_acc = Bank_Account("Alice", 1000)
deposit = bank_acc.deposit(-500)
withdraw = bank_acc.withdraw(200)
print(bank_acc)
bank_acc.deposit(-50)     
bank_acc.withdraw(0)      
bank_acc.withdraw(5000)   
bank_acc.deposit(500)
print(bank_acc.history)