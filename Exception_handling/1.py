# Create an ATM program to withdraw money.
# Raise an exception if the balance is insufficient or the amount is invalid.

class ATM:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Invalid amount")

            if amount > self.balance:
                raise Exception("Insufficient Balance")

            self.balance -= amount
            print("Withdrawal Successful")
            print("Remaining Balance:", self.balance)

        except ValueError as e:
            print(e)

        except Exception as e:
            print(e)

a1 = ATM(5000)
a1.withdraw(6000)