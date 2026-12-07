# Create an ATM class with a private balance.
# Create methods to deposit, withdraw and check balance.

class ATM:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Balance:", self.__balance)

a = ATM(10000)
a.deposit(2000)
a.withdraw(3000)
a.check_balance()