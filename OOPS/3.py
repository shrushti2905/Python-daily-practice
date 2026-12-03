# Create a Bank class to perform deposit, withdrawal and display balance using encapsulation.

class Bank:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def display(self):
        print("Balance:", self.__balance)

b1 = Bank(5000)
b1.deposit(1000)
b1.withdraw(2000)
b1.display()