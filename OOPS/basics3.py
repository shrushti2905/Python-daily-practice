# Create a BankAccount class with account holder name and balance.
# Create methods to deposit, withdraw and display balance.

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn")
        else:
            print("Insufficient balance")

    def display(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)

a1 = BankAccount("Rahul", 5000)
a1.deposit(1000)
a1.withdraw(2000)
a1.display()