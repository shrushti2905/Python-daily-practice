# Create a calculator to divide two numbers.
# Handle ZeroDivisionError and ValueError using exception handling.

try:
    a = int("20")
    b = int("0")

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Enter valid numbers")

finally:
    print("Calculator Closed")